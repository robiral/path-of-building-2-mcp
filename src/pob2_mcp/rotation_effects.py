"""Application-time damage rates and finite bleed payouts."""

from collections import defaultdict
from dataclasses import dataclass, field
from decimal import Decimal
from heapq import nlargest
from math import isfinite


def measured(value) -> bool:
    """Check a nonnegative engine measurement before including it in arithmetic."""
    return type(value) in (float, int) and 0 <= value <= 1e100 and isfinite(value)


@dataclass(frozen=True)
class _Application:
    end: Decimal
    dps: float
    cap: int
    curve: tuple


@dataclass
class Effects:
    """Maintain live applications and a single rate-limited Blood Loss balance."""

    reasons: set[str]
    live: dict = field(default_factory=lambda: defaultdict(list))
    bank: float = 0
    due: float = 0
    rate: float = 0
    work: int = 0

    def consume(self, fraction, rate, life):
        if fraction is None and rate is None:
            return
        if not (life and fraction and rate):
            self.reasons.add("missing_payout_inputs")
            if fraction:
                self.bank = 0
            return
        if self.due and self.rate != rate * life:
            self.reasons.add("payout_rate_changed")
        self.rate = rate * life
        self.due += self.bank * fraction
        self.bank = 0

    def apply(self, now, dot):
        kind = dot.get("kind")
        dps, duration, cap = (dot.get(key) for key in ("dps", "duration", "cap"))
        if not isinstance(kind, str) or not kind or not measured(dps) or not measured(duration) or not duration:
            self.reasons.add("unknown_dot")
            return None
        if not measured(cap) or cap < 1 or int(cap) != cap:
            self.reasons.add("unknown_dot_cap")
            return None
        curve = dot.get("curve") or []
        if not isinstance(curve, list) or not all(map(measured, curve)):
            self.reasons.add("unknown_curve")
            curve = []
        end = now + Decimal(str(duration))
        self.live[kind.lower()].append(_Application(end, dps, int(cap), tuple(curve)))
        return end

    def _strongest(self, apps):
        strongest = max(a.dps for a in apps)
        curves = [a.curve for a in apps if a.curve]
        count = len(curves)
        if not count:
            return strongest
        if count != len(apps):
            self.reasons.add("mixed_curve_approximation")
        if any(len(curve) < count for curve in curves):
            self.reasons.add("curve_count_unmeasured")
            return strongest
        values = [curve[count - 1] for curve in curves]
        if min(values) != max(values):
            self.reasons.add("mixed_curve_approximation")
        return max(strongest, sum(values) / count)

    def rates(self, now):
        rates = {}
        for kind, applications in self.live.items():
            self.work += len(applications)
            if self.work > 8_000_000:
                raise ValueError("too many overlapping rotation effects")
            apps = self.live[kind] = [a for a in applications if a.end > now]
            if not apps:
                continue
            caps = {a.cap for a in apps}
            if len(caps) > 1:
                self.reasons.add("mixed_dot_caps")
            if kind in {"bleed", "ignite"} or min(caps) == 1:
                rates[kind] = self._strongest(apps)
            else:
                rates[kind] = sum(nlargest(min(caps), (a.dps for a in apps)))
        return rates
