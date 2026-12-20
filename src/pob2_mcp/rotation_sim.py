"""Chronological use, contact, expiration and resource accounting."""

from collections import defaultdict
from decimal import Decimal
from heapq import heappop, heappush
from math import inf, isfinite

from .rotation_effects import Effects, measured


def _time(value):
    return Decimal(str(value))


class _Mana:
    def __init__(self, reasons):
        self.reasons = reasons
        self.cost = self.deficit = self.recovered = 0
        self.pool = self.balance = self.regen = None

    def configure(self, row):
        pool, regen = row.get("manaPool"), row.get("manaRegen")
        if not measured(pool) or not measured(regen):
            self.reasons.add("unknown_mana_sustain")
        if measured(pool):
            self.pool = pool
            self.balance = pool if self.balance is None else min(self.balance, pool)
        self.regen = regen if measured(regen) else None

    def advance(self, seconds):
        if self.balance is not None and self.regen is not None:
            gain = min(self.pool - self.balance, self.regen * seconds)
            self.balance += gain
            self.recovered += gain

    def spend(self, row):
        self.configure(row)
        cost = row.get("mana")
        if not measured(cost):
            self.reasons.add("unknown_mana_cost")
            return
        self.cost += cost
        if self.balance is not None:
            if cost > self.balance + 1e-9:
                self.deficit += cost - self.balance
                self.reasons.add("mana_deficit")
            self.balance = max(0, self.balance - cost)


class _Fight:
    def __init__(self, plan, raw):
        self.plan = plan
        self.end = _time(plan.duration)
        self.now = Decimal(0)
        self.life = plan.target_life or inf
        self.parts = defaultdict(float)
        self.uses = 0
        self.ready = {}
        self.player_ready = Decimal(0)
        self.events = []
        self.reasons = {"unverified_encounter", "unverified_coverage", *raw.get("reasons", [])}
        self.effects = Effects(self.reasons)
        self.mana = _Mana(self.reasons)
        self.rows = {}
        for row in raw.get("snapshots") or []:
            self.rows[row["action"], row["window"]] = row
            self.reasons.update(row.get("reasons") or [])
        self.windows = [(_time(w.start), _time(w.end)) for w in plan.windows] or [(0, self.end)]

    def schedule(self):
        for index, (start, end) in enumerate(self.windows, 1):
            heappush(self.events, (start, 0, index))
            if end < self.end:
                heappush(self.events, (end, -1, 0))
        period = _time(self.plan.repeat_every or self.plan.duration)
        for index, action in enumerate(self.plan.actions, 1):
            at = _time(action.at)
            while at < self.end:
                heappush(self.events, (at, index, 0))
                at += period
        heappush(self.events, (self.end, -2, 0))

    def use(self, index, action, row):
        self.uses += 1
        self.mana.spend(row)
        if action.source == "player":
            if self.player_ready > self.now:
                self.reasons.add("action_time_conflict")
            duration = row.get("actionTime")
            if measured(duration) and duration > 0:
                self.player_ready = max(self.player_ready, self.now + _time(duration))
            else:
                self.reasons.add("unknown_action_time")
        key = action.source, action.group
        if self.ready.get(key, 0) > self.now:
            self.reasons.add("cooldown_conflict")
        cooldown = row.get("cooldown")
        if measured(cooldown):
            self.ready[key] = self.now + _time(cooldown)
        else:
            self.reasons.add("unknown_cooldown")
        for offset in action.hits:
            when = self.now + _time(offset)
            if when < self.end:
                heappush(self.events, (when, index, 1))

    def contact(self, action, row):
        hit = row.get("hit")
        if measured(hit):
            damage = min(hit, self.life)
            self.parts[action.source + "Hits"] += damage
            self.life -= damage
            if action.cull:
                if not self.plan.target_life:
                    self.reasons.add("missing_cull_target")
                elif self.life <= self.plan.target_life * action.cull:
                    self.parts["cull"] += self.life
                    self.life = 0
        else:
            self.reasons.add("unknown_hit")
        self.effects.consume(action.consume, action.payout_rate, self.plan.target_life)
        for dot in row.get("dots") or []:
            expiry = self.effects.apply(self.now, dot)
            if expiry and expiry < self.end:
                heappush(self.events, (expiry, -2, 0))

    def advance(self, until):
        effects = self.effects
        rates = effects.rates(self.now)
        remaining = float(until - self.now)
        while remaining > 0:
            step = remaining
            if effects.due:
                rates["bloodLoss"] = effects.rate
                step = min(step, effects.due / effects.rate)
            speed = sum(rates.values())
            lethal = speed > 0 and speed * step >= self.life
            if lethal:
                step = self.life / speed
            for kind, rate in rates.items():
                self.parts[kind] += step * rate
            effects.bank += step * rates.get("bleed", 0)
            if effects.due:
                effects.due = 0 if step >= effects.due / effects.rate else effects.due - step * effects.rate
                rates.pop("bloodLoss")
            self.mana.advance(step)
            if lethal:
                self.now += _time(step)
                self.life = 0
                return
            self.life -= speed * step
            remaining -= step
            self.now += _time(step)
        self.now = until

    def run(self):
        self.schedule()
        window = 0
        while self.events and self.life > 0:
            when, index, contact = heappop(self.events)
            if when > self.now:
                if not window:
                    self.reasons.add("downtime_mana_assumed")
                self.advance(when)
            if not self.life or index == -2:
                continue
            if index <= 0:
                window = contact
                if window:
                    self.mana.configure(self.rows.get((1, window), {}))
                continue
            if not window:
                continue
            row = self.rows.get((index, window))
            if row is None:
                self.reasons.add("missing_snapshot")
                continue
            action = self.plan.actions[index - 1]
            if contact:
                self.contact(action, row)
            else:
                self.use(index, action, row)


def run_timeline(plan, raw: dict) -> dict:
    """Return conditional damage through death or the encounter horizon."""
    fight = _Fight(plan, raw)
    fight.run()
    total = sum(fight.parts.values())
    elapsed = float(fight.now)
    if raw.get("omittedGroups"):
        fight.reasons.add("omitted_groups")
    dps = total / elapsed if elapsed else None
    if not elapsed:
        fight.reasons.add("instant_kill")
    elif not isfinite(dps):
        fight.reasons.add("dps_out_of_range")
        dps = None
    return {
        "duration": plan.duration, "totalDamage": total, "dps": dps,
        "timeToKill": elapsed if not fight.life else None, "breakdown": dict(fight.parts),
        "uses": fight.uses, "mana": fight.mana.cost, "manaDeficit": fight.mana.deficit,
        "manaRecovered": fight.mana.recovered, "manaRemaining": fight.mana.balance,
        "complete": False, "reasons": sorted(fight.reasons), "snapshots": raw.get("snapshots") or [],
        "omittedGroups": raw.get("omittedGroups") or [],
        "assumptions": [
            "Seconds, half-open windows. Gaps skip uses and contacts. Existing effects keep ticking.",
            "Uses pay once. Contacts use their own window. Ties follow action order.",
            "Scheduled contacts apply listed ailments. Mixed strongest curves average live snapshots.",
            "Consumption resets accumulated bleed damage. Outstanding payouts share the latest rate.",
            "Cull checks after eligible hits. DPS uses elapsed time through death or duration.",
            "Mana starts full, uses the first action at window start and last known state in gaps.",
            "Player action time spans groups and windows. Conflicts flag uses without removing them.",
        ],
    }
