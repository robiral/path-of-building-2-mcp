"""Reusable validation helpers and synthetic fixtures for gauntlet PoB2 builds."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET

from tests.conftest import lua_exec

REPO_ROOT = Path(__file__).resolve().parent.parent
GAUNTLET_DIR = REPO_ROOT / "docs" / "gauntlet"
LEDGER_PATH = GAUNTLET_DIR / "ledger.json"
BUILDS_DIR = GAUNTLET_DIR / "builds"

EXPECTED_GRADE_AXES = ["leveling_curve", "map_clear_qol", "sustained_boss_dps", "survivability_recovery", "budget_progression", "pob2_accuracy"]
EXPECTED_LEVEL_TABLE = [("L1 Act 1", 0, 1), ("L25 Act 2", 28, 25), ("L45 Act 4", 56, 45), ("L65 Act 6", 88, 65), ("L75 Early Maps", 98, 75), ("L80 Mid Maps", 103, 80), ("L90 Endgame", 113, 90)]
RESIST_STATS = ("FireResist", "ColdResist", "LightningResist", "ChaosResist")
ATTR_CHECKS = (("Str", "ReqStr"), ("Dex", "ReqDex"), ("Int", "ReqInt"))
LEVEL_PREFIX_RE = re.compile(r"^L(\d+)\b")
TRAILING_WS_RE = re.compile(r"[ \t]+$")
FORBIDDEN_REDIRECT_HOST = "vertexaisearch.cloud.google.com"
ALWAYS_FAIL_INVARIANTS = frozenset({"unlock_constraint_violation", "meta_socket_limit_exceeded", "charm_slot_overflow", "unresolved_gem_slot"})
_PER_LOADOUT_INVARIANTS = frozenset({"charm_slot_overflow", "unresolved_gem_slot"})
STRICT_AUDIT_INVARIANTS = frozenset({"orphaned_mechanic", "unsupported_default_attack"})
_INSPECT_INVARIANTS_LUA = "return require('dkjson').encode(POBMCP.auditInvariants.inspect(POBMCP.util.build(), POBMCP.util.env()))"
_UNLOCK_CONSTRAINT_PATH = (8693, 53405, 27373, 16725, 36629, 44659, 54232, 16168, 25374, 45969, 28510, 61438, 42350, 59779)

_BFS_NODES_LUA = """
local s = main.modes.BUILD.spec
local start = s.nodes[s.curClass.startNodeId]
local q, seen, out, i = {start}, {[start.id] = true}, {}, 1
for _, id in ipairs({SEED_IDS}) do
  local n = s.nodes[id]
  if n and not seen[id] then seen[id] = true; q[#q + 1] = n; out[#out + 1] = id end
end
local function okNode(l)
  if not (l.type == 'Normal' or l.type == 'Notable') or l.ascendancyName or l.isMultipleChoiceOption or l.isFreeAllocate or l.unlockConstraint then return false end
  for _, line in ipairs(l.sd or {}) do
    local low = line:lower()
    if low:find('block') or low:find('parr') or low:find('shield') or low:find('blind') or low:find('sand stance') or low:find('broken armour') or low:find('armour break') or low:find('ignite') then return false end
  end
  return true
end
while i <= #q and #out < 113 do
  local n = q[i]; i = i + 1
  for _, l in ipairs(n.linked or {}) do
    if not seen[l.id] and okNode(l) then seen[l.id] = true; q[#q + 1] = l; out[#out + 1] = l.id; if #out >= 113 then break end end
  end
end
return table.concat(out, ',')
"""

_CHECK_ITEMS_LUA = r"""
local json, tab = require('dkjson'), main.modes.BUILD.itemsTab
local errs, counts, ids = {}, {}, {}
for id in pairs(tab.items) do ids[#ids + 1] = id end
table.sort(ids)
local function fail(t, msg) errs[#errs + 1] = t .. ': ' .. msg end
local function checkGear(id, it, tag, rar)
  if not it.crafted or not it.base then return fail(tag, 'rare/magic item must be Crafted: true with valid base') end
  local ilvl, qual = it.itemLevel, it.quality or 0
  if type(ilvl) ~= 'number' or ilvl % 1 ~= 0 or ilvl < 1 or ilvl > 100 then fail(tag, 'invalid itemLevel') end
  if type(qual) ~= 'number' or qual % 1 ~= 0 or qual < 0 or qual > 20 then fail(tag, 'invalid quality') end
  if it.corrupted or it.mirrored or it.sanctified then fail(tag, 'corrupted/mirrored/sanctified disallowed') end
  if #(it.buffModLines or {}) > 0 then fail(tag, 'unexpected buff mods') end
  local choices, pc, sc = {}, 0, 0
  for idx, slots in ipairs({it.prefixes or {}, it.suffixes or {}}) do
    for _, s in ipairs(slots) do
      if s.fractured then fail(tag, 'fractured affix disallowed') end
      if s.modId ~= 'None' then
        if type(s.range) ~= 'number' or s.range < 0 or s.range > 1 then fail(tag, 'invalid roll on ' .. tostring(s.modId)) end
        choices[#choices + 1] = {id = s.modId, roll = s.range}
        if idx == 1 then pc = pc + 1 else sc = sc + 1 end
      end
    end
  end
  counts[tostring(id)] = {p = pc, s = sc}
  local cap = it.type == 'Jewel' and 2 or (rar == 'MAGIC' and 1 or 3)
  if pc > cap or sc > cap or #choices == 0 then fail(tag, string.format('illegal affix count %dP/%dS (cap %d)', pc, sc, cap))
  else
    local spec = {base = it.base.id, item_level = ilvl, rarity = rar:lower(), affixes = choices, variant = it.base.variantList and it.variant}
    local okP, resP = pcall(POBMCP.pools.list, spec)
    if not okP then fail(tag, 'pool check failed: ' .. tostring(type(resP) == 'table' and resP.message or resP))
    else
      local okM, resM = pcall(POBMCP.crafting.make, spec)
      if not okM then fail(tag, 'craft check failed: ' .. tostring(type(resM) == 'table' and resM.message or resM))
      else
        local actual, expected = {}, {}
        for _, m in ipairs(it.explicitModLines or {}) do
          if m.fractured or m.desecrated then fail(tag, 'fractured/desecrated explicit mod') end
          if it:CheckModLineVariant(m) then actual[#actual + 1] = m.line end
        end
        for _, l in ipairs(resM.lines or {}) do expected[#expected + 1] = l end
        table.sort(actual); table.sort(expected)
        if table.concat(actual, '\n') ~= table.concat(expected, '\n') then fail(tag, 'explicit lines mismatch crafted output') end
      end
    end
  end
  local runes = {}
  for _, r in ipairs(it.runes or {}) do if r ~= 'None' then runes[#runes + 1] = r end end
  if #runes > 0 or #(it.runeModLines or {}) > 0 then
    local valid = {}
    for _, vr in ipairs(tab:GetValidRunesForItem(it) or {}) do if vr.slot ~= 'None' then valid[vr.name] = true end end
    if #runes == 0 or #runes > #(it.sockets or {}) then fail(tag, 'invalid rune/socket count') end
    for _, r in ipairs(runes) do if not valid[r] then fail(tag, 'invalid rune ' .. tostring(r)) end end
  end
  for _, m in ipairs(it.enchantModLines or {}) do
    if not ((it.type == 'Amulet' or it.canBeAnointed) and (m.line or ''):match('^Allocates ')) then fail(tag, 'illegal enchant ' .. tostring(m.line)) end
  end
end
for _, id in ipairs(ids) do
  local it = tab.items[id]
  local tag, rar = string.format('item #%s (%s)', tostring(id), tostring(it.name or '?')), (it.rarity or ''):upper()
  local isCharm, isFlask = it.type == 'Charm' or (it.base and it.base.charm), it.type == 'Flask' or (it.base and it.base.flask)
  local isGear = rar ~= 'UNIQUE' and rar ~= 'RELIC' and rar ~= 'NORMAL' and not isFlask and not isCharm
  if not isCharm then
    for _, p in ipairs({{it.implicitModLines, isGear}, {it.explicitModLines, isGear}, {it.runeModLines, true}, {it.enchantModLines, true}}) do
      for _, m in ipairs(p[1] or {}) do
        if m.custom then fail(tag, 'custom mod ' .. tostring(m.line)) end
        if p[2] and m.extra then fail(tag, 'unparsed mod ' .. tostring(m.line)) end
      end
    end
  end
  if not it.corrupted and it.base then
    local sCap = POBMCP.crafting.socketCap(it.base)
    if #(it.sockets or {}) > sCap then fail(tag, string.format('socket count %d exceeds non-corrupted cap %d', #(it.sockets or {}), sCap)) end
  end
  if isGear then checkGear(id, it, tag, rar) end
end
return json.encode({errors = errs, counts = counts})
"""


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _slot_populated(item_set: ET.Element | None, slot_name: str) -> bool:
    slot = item_set.find(f"Slot[@name='{slot_name}']") if item_set is not None else None
    item_id = (slot.get("itemId") or "").strip() if slot is not None else ""
    return bool(item_id) and item_id != "0"


def _populated_weapon_sets(item_set: ET.Element | None) -> list[int]:
    return [1] + ([2] if _slot_populated(item_set, "Weapon 1 Swap") or _slot_populated(item_set, "Weapon 2 Swap") else []) + ([3] if _slot_populated(item_set, "Weapon 1 Set 3") or _slot_populated(item_set, "Weapon 2 Set 3") else [])


def _find_item_set(root: ET.Element, loadout: dict[str, Any]) -> ET.Element | None:
    item_set_id = loadout.get("itemSetId")
    if item_set_id is not None and (found := root.find(f"Items/ItemSet[@id='{item_set_id}']")) is not None:
        return found
    name = loadout.get("name")
    return next((s for s in root.findall("Items/ItemSet") if (s.get("title") or "Default") == name), None)


def _select_endgame_loadout(measured: list[tuple[str, int]]) -> str | None:
    pool = [(n, lvl) for n, lvl in measured if "endgame" in n.lower()] or [(n, lvl) for n, lvl in measured if lvl >= 85]
    return max(pool, key=lambda pair: pair[1])[0] if pool else None


def _validate_items(engine, root: ET.Element, label: str) -> list[str]:
    result = json.loads(lua_exec(engine, _CHECK_ITEMS_LUA).decode())
    errors = [f"{label}: {msg}" for msg in result.get("errors") or []]
    counts = result.get("counts") or {}
    for item_el in root.findall("Items/Item"):
        if (item_id := item_el.get("id")) in counts:
            lines = [ln.strip() for ln in (item_el.text or "").splitlines()]
            raw_p = sum(1 for ln in lines if ln.startswith("Prefix:") and ln != "Prefix: None")
            raw_s = sum(1 for ln in lines if ln.startswith("Suffix:") and ln != "Suffix: None")
            if raw_p != counts[item_id]["p"] or raw_s != counts[item_id]["s"]:
                errors.append(f"{label}: item #{item_id} raw Prefix/Suffix ({raw_p}P/{raw_s}S) != parsed ({counts[item_id]['p']}P/{counts[item_id]['s']}S)")
    return errors


def validate_report_text(report_text: str, label: str) -> list[str]:
    """Validate a gauntlet build markdown report for disallowed redirect links."""
    return [f"{label}: report must not contain {FORBIDDEN_REDIRECT_HOST} redirect URLs"] if FORBIDDEN_REDIRECT_HOST in report_text.lower() else []


def validate_gauntlet_xml(engine, xml_text: str, label: str, *, strict_audit: bool = True) -> list[str]:
    """Validate a consolidated multi-loadout PoB2 XML build against gauntlet invariants."""
    errors: list[str] = []
    if bad_ws := [idx for idx, ln in enumerate(xml_text.splitlines(), 1) if TRAILING_WS_RE.search(ln)]:
        errors.append(f"{label}: trailing whitespace on line(s) {bad_ws[:5]}")
    root = ET.fromstring(xml_text)
    if (build_el := root.find("Build")) is None or build_el.get("characterLevelAutoMode") != "true":
        errors.append(f"{label}: XML <Build> must set characterLevelAutoMode='true'")
    engine.call("build_load_xml", xml=xml_text)
    info = engine.call("build_info")
    if info.get("levelAutoMode") is not True:
        errors.append(f"{label}: build_info levelAutoMode must be True (characterLevelAutoMode='true')")
    if init_warnings := info.get("warnings") or []:
        errors.append(f"{label} [initial load]: PoB2 warnings {init_warnings}")
    errors.extend(_validate_items(engine, root, label))
    loadouts = engine.call("loadout_list").get("loadouts") or []
    if not loadouts:
        return [*errors, f"{label}: no complete loadouts found"]
    endgame_init = next((lo for lo in loadouts if "endgame" in lo["name"].lower()), loadouts[-1])
    for ws in _populated_weapon_sets(_find_item_set(root, endgame_init)):
        engine.call("loadout_select", name=endgame_init["name"], weaponSet=ws)
        if warnings := engine.call("build_info").get("warnings") or []:
            errors.append(f"{label} [{endgame_init['name']} direct] weapon set {ws}: PoB2 warnings {warnings}")
    measured: list[tuple[str, int]] = []
    per_loadout_codes = _PER_LOADOUT_INVARIANTS & ALWAYS_FAIL_INVARIANTS
    per_loadout_reported: set[tuple[str, int, str]] = set()
    for loadout in loadouts:
        name = loadout["name"]
        shared_level = int(engine.call("loadout_select", name=name).get("sharedLevel") or 0)
        measured.append((name, shared_level))
        if (match := LEVEL_PREFIX_RE.match(name)) and shared_level != int(match.group(1)):
            errors.append(f"{label} [{name}]: sharedLevel={shared_level} != expected L{match.group(1)}")
        for ws in _populated_weapon_sets(_find_item_set(root, loadout)):
            engine.call("loadout_select", name=name, weaponSet=ws)
            if warnings := engine.call("build_info").get("warnings") or []:
                errors.append(f"{label} [{name}] weapon set {ws}: PoB2 warnings {warnings}")
            if per_loadout_codes:
                invs = json.loads(lua_exec(engine, _INSPECT_INVARIANTS_LUA))
                for inv in invs if isinstance(invs, list) else ():
                    if (code := inv.get("code")) in per_loadout_codes:
                        per_loadout_reported.add((name, ws, code))
                        errors.append(f"{label} [{name}] weapon set {ws}: auditInvariant {code} ({inv.get('subject', '?')}): {inv.get('summary', '')}")
        engine.call("loadout_select", name=name, weaponSet=1)
    if (endgame_name := _select_endgame_loadout(measured)) is None:
        return [*errors, f"{label}: missing Endgame loadout (name containing 'endgame' or level >= 85)"]
    engine.call("loadout_select", name=endgame_name, weaponSet=1)
    raw_boss = lua_exec(engine, "return (main.modes.BUILD.configTab.input or {}).enemyIsBoss")
    if (enemy_boss := raw_boss.decode() if isinstance(raw_boss, bytes) else raw_boss) != "Pinnacle":
        errors.append(f"{label} [{endgame_name}]: enemyIsBoss={enemy_boss!r} != 'Pinnacle'")
    values = engine.call("calc_stats", stats=[*RESIST_STATS, "SpiritUnreserved", "Str", "Dex", "Int", "ReqStr", "ReqDex", "ReqInt"]).get("values") or {}
    for stat in RESIST_STATS:
        if not _is_number(val := values.get(stat)) or val < 75:
            errors.append(f"{label} [{endgame_name}]: {stat}={val!r} < 75 resist floor")
    if (spirit := values.get("SpiritUnreserved")) is not None and (not _is_number(spirit) or spirit < 0):
        errors.append(f"{label} [{endgame_name}]: SpiritUnreserved={spirit!r} < 0")
    for attr, req_key in ATTR_CHECKS:
        if _is_number(req := values.get(req_key)) and req > 0 and (not _is_number(actual := values.get(attr)) or actual < req):
            errors.append(f"{label} [{endgame_name}]: {attr}={actual!r} < {req_key}={req!r}")
    audit = engine.call("damage_audit")
    if not isinstance(audit.get("engineGaps"), list):
        errors.append(f"{label} [{endgame_name}]: damage_audit missing engineGaps list")
    if not isinstance(invariants := audit.get("auditInvariants"), list):
        errors.append(f"{label} [{endgame_name}]: damage_audit missing auditInvariants list")
    else:
        blocked = ALWAYS_FAIL_INVARIANTS | (STRICT_AUDIT_INVARIANTS if strict_audit else frozenset())
        errors.extend(
            f"{label} [{endgame_name}]: auditInvariant {inv['code']} ({inv.get('subject', '?')}): {inv.get('summary', '')}"
            for inv in invariants
            if inv.get("code") in blocked and (endgame_name, 1, inv.get("code")) not in per_loadout_reported
        )
    return errors


def validate_ledger_build_entry(entry: dict[str, Any], grade_axes: list[str], repo_root: Path) -> list[str]:
    """Validate a single build record inside docs/gauntlet/ledger.json."""
    slug = entry.get("slug", "<missing-slug>")
    required = ("slug", "name", "status", "xmlPath", "reportPath", "primarySkill", "weaponSetup", "researchLinks", "engineGaps", "warningsCount", "versions")
    errors = [f"{slug}: missing required key '{k}'" for k in required if k not in entry]
    if not isinstance(links := entry.get("researchLinks"), list) or not links or not all(isinstance(u, str) and u.startswith(("http://", "https://")) for u in links):
        errors.append(f"{slug}: researchLinks must be a non-empty list of URLs")
    elif any(FORBIDDEN_REDIRECT_HOST in u.lower() for u in links):
        errors.append(f"{slug}: researchLinks must not contain {FORBIDDEN_REDIRECT_HOST} redirect URLs")
    if not isinstance(entry.get("engineGaps"), list):
        errors.append(f"{slug}: engineGaps must be a list")
    if isinstance(wc := entry.get("warningsCount"), bool) or wc != 0:
        errors.append(f"{slug}: warningsCount must be 0, got {wc!r}")
    if not isinstance(versions := entry.get("versions"), dict):
        errors.append(f"{slug}: versions must be an object")
    else:
        for ver in ("v1", "v2", "v3"):
            if not isinstance(vdata := versions.get(ver), dict):
                errors.append(f"{slug}: missing version '{ver}'")
                continue
            if not isinstance(grades := vdata.get("grades"), dict):
                errors.append(f"{slug}.{ver}: missing grades dict")
            else:
                errors.extend(f"{slug}.{ver}.grades.{ax}: invalid score {grades.get(ax)!r}" for ax in (*grade_axes, "overall") if not _is_number(grades.get(ax)) or not (0.0 <= float(grades[ax]) <= 10.0))
            errors.extend(f"{slug}.{ver}: missing metric '{m}'" for m in ("sustainedDps", "burstDps", "life", "es", "maxHits", "resists", "budget") if m not in vdata)
    if entry.get("status") == "completed":
        for field in ("xmlPath", "reportPath"):
            if not isinstance(rel := entry.get(field), str) or not rel.startswith("docs/gauntlet/builds/"):
                errors.append(f"{slug}: {field} must live under docs/gauntlet/builds/, got {rel!r}")
            elif not (target := repo_root / rel).is_file() or target.stat().st_size == 0:
                errors.append(f"{slug}: completed build missing non-empty {rel}")
    return errors


def _build_synthetic_xml(
    engine, *, auto_mode: bool = True, cap_resists: bool = True, bad_swap: bool = False,
    bad_affix: str | None = None, endgame_boss: str | None = None, stale_skills: bool = False,
    audit_defect: str | None = None, support_default: bool = True,
) -> str:
    engine.call("build_new", className="Duelist", ascendancy="Knight", level=90)
    seed_ids = ",".join(str(i) for i in (_UNLOCK_CONSTRAINT_PATH if audit_defect == "unlock_constraint" else ()))
    nodes = lua_exec(engine, _BFS_NODES_LUA.replace("SEED_IDS", seed_ids)).decode().split(",")
    assert len(nodes) == 113
    engine.call("build_set_character", levelAutoMode=auto_mode)
    root = ET.fromstring(engine.call("build_export")["xml"])
    tree, items, skills, config = root.find("Tree"), root.find("Items"), root.find("Skills"), root.find("Config")
    base_spec, base_is, base_ss, base_cs = tree.find("Spec"), items.find("ItemSet"), skills.find("SkillSet"), config.find("ConfigSet")
    for elem in (base_spec, base_is, base_ss, base_cs):
        elem.set("title", "L1 Act 1")
    end_spec, end_is, end_ss, end_cs = (ET.fromstring(ET.tostring(e)) for e in (base_spec, base_is, base_ss, base_cs))
    end_spec.set("title", "L90 Endgame")
    end_spec.set("nodes", f"{base_spec.get('nodes') or ''},{','.join(nodes)}")
    if (url_el := end_spec.find("URL")) is not None:
        end_spec.remove(url_el)
    for elem in (end_is, end_ss, end_cs):
        elem.set("id", "2"); elem.set("title", "L90 Endgame")
    if endgame_boss is not None:
        ET.SubElement(end_cs, "Input", name="enemyIsBoss", string=endgame_boss)
    main_grp = ET.SubElement(end_ss, "Skill", enabled="true")
    ET.SubElement(main_grp, "Gem", skillId="PerforatePlayer", level="1", quality="0", enabled="true")
    if audit_defect == "orphaned":
        ET.SubElement(main_grp, "Gem", skillId="SupportBlindsidePlayer", level="1", quality="0", enabled="true")
    elif audit_defect == "meta_limit":
        meta_grp = ET.SubElement(end_ss, "Skill", enabled="true", includeInFullDPS="false")
        for sid in ("MetaCastOnCritPlayer", "SparkPlayer", "FireballPlayer", "SupportRapidCastingPlayer", "SupportElementalFocusPlayer", "SupportConcentratedAreaPlayer", "SupportControlledDestructionPlayer"):
            ET.SubElement(meta_grp, "Gem", skillId=sid, level="1", quality="0", enabled="true")
    elif audit_defect == "blank_gem":
        ET.SubElement(main_grp, "Gem", nameSpec="", level="1", quality="0", enabled="true")
    elif audit_defect == "blank_gem_campaign":
        camp_grp = ET.SubElement(base_ss, "Skill", enabled="true", includeInFullDPS="false")
        ET.SubElement(camp_grp, "Gem", nameSpec="", level="1", quality="0", enabled="true")
    if support_default:
        def_grp = ET.SubElement(end_ss, "Skill", enabled="true", includeInFullDPS="false", slot="Weapon 1", source="Default Attack", set1="true", set2="false", set3="false")
        ET.SubElement(def_grp, "Gem", gemId="Metadata/Items/Gem/SkillGemPlayerDefault1HSword", skillId="Melee1HSwordPlayer", nameSpec="Sword Slash", level="20", quality="0", enabled="true")
        ET.SubElement(def_grp, "Gem", gemId="Metadata/Items/Gems/SupportGemMartialTempo", skillId="SupportRapidAttacksPlayer", nameSpec="Rapid Attacks I", level="1", quality="0", enabled="true")
    if stale_skills:
        for _ in range(10):
            ET.SubElement(ET.SubElement(end_ss, "Skill", enabled="true", source="Default Attack"), "Gem", skillId="PerforatePlayer", level="1", quality="0", enabled="true")
        for el, attr in ((tree, "activeSpec"), (items, "activeItemSet"), (skills, "activeSkillSet"), (config, "activeConfigSet")):
            el.set(attr, "2")
    tree.append(end_spec); items.append(end_is); skills.append(end_ss); config.append(end_cs)

    def craft(base: str, affixes: list[tuple[str, float]]) -> str:
        return engine.call("craft_item", base=base, item_level=82, rarity="rare", affixes=[{"id": m, "roll": r} for m, r in affixes])["raw"]

    belt_raw = craft("Heavy Belt", [("IncreasedLife10", 0.5), ("IncreasedMana9", 0.5), ("FireResist8", 0.8), ("ColdResist8", 0.8), ("LightningResist8", 0.8)])
    fixture_items = {
        "1": craft("Shortsword", [("LocalIncreasedPhysicalDamagePercent3", 0.5)]).replace("Quality: 0\n", "Quality: 20\nSockets: S\nRune: Greater Iron Rune\n", 1),
        "2": craft("Shortsword", [("LocalIncreasedPhysicalDamagePercent3", 0.6)]),
        "3": craft("Iron Cuirass", [("FireResist8", 0.8), ("ColdResist8", 0.8), ("ChaosResist6", 0.8)]),
        "4": craft("Rusted Greathelm", [("FireResist8", 0.8), ("LightningResist8", 0.8), ("ChaosResist6", 0.8)]),
        "5": craft("Amethyst Ring", [("ColdResist8", 0.8), ("LightningResist8", 0.8), ("ChaosResist6", 0.8)]),
        "6": craft("Machete", [("LocalIncreasedPhysicalDamagePercent3", 0.5)]),
        "7": belt_raw,
        "8": craft("Solar Amulet", [("IncreasedLife8", 0.5), ("FireResist6", 0.5)]).replace("Implicits: 1\n", "Implicits: 2\n{enchant}Allocates Coming Calamity\n", 1),
    }
    if bad_affix == "7affix_crafted":
        seven = craft("Iron Ring", [("IncreasedLife8", 0.5), ("IncreasedMana10", 0.5), ("AddedFireDamage8", 0.5), ("FireResist6", 0.5), ("ColdResist6", 0.5), ("LightningResist6", 0.5)])
        fixture_items["9"] = seven.replace("Suffix: ", "Prefix: {range:0.5}AddedColdDamage8\nSuffix: ", 1)
    elif bad_affix == "7affix_uncrafted":
        fixture_items["9"] = "Rarity: RARE\nIllegal Ring\nIron Ring\n--------\n+90 to maximum Life\n+80 to maximum Mana\nAdds 10 to 20 Fire damage to Attacks\nAdds 10 to 20 Cold damage to Attacks\n+30% to Fire Resistance\n+30% to Cold Resistance\n+30% to Lightning Resistance"
    elif bad_affix == "oor_mana":
        fixture_items["7"] = belt_raw.replace("+115 to maximum Mana", "+140 to maximum Mana")
    elif bad_affix == "2socket_1h_dagger":
        fixture_items["9"] = craft("Glass Shank", [("LocalIncreasedPhysicalDamagePercent3", 0.5)]).replace("Quality: 0\n", "Quality: 20\nSockets: S S\nRune: Greater Iron Rune\nRune: Greater Iron Rune\n", 1)
    if audit_defect == "charm_overflow":
        for cid, cname in (("10", "Thawing Charm"), ("11", "Staunching Charm"), ("12", "Amethyst Charm")):
            fixture_items[cid] = f"Rarity: NORMAL\n{cname}\n"
    elif audit_defect == "charm_overflow_campaign":
        fixture_items["10"] = "Rarity: NORMAL\nThawing Charm\n"
    for item_id, text in fixture_items.items():
        ET.SubElement(items, "Item", id=item_id).text = text
    slots = [("Weapon 1", "1"), ("Weapon 1 Swap", "6" if bad_swap else "2"), ("Amulet", "8")] + ([("Body Armour", "3"), ("Helmet", "4"), ("Ring 1", "5"), ("Belt", "7")] if cap_resists else [])
    if audit_defect == "charm_overflow":
        slots.extend([("Charm 1", "10"), ("Charm 2", "11"), ("Charm 3", "12")])
    for slot, item_id in slots:
        (el if (el := end_is.find(f"Slot[@name='{slot}']")) is not None else ET.SubElement(end_is, "Slot", name=slot)).set("itemId", item_id)
    if audit_defect == "charm_overflow_campaign":
        (el if (el := base_is.find("Slot[@name='Charm 1']")) is not None else ET.SubElement(base_is, "Slot", name="Charm 1")).set("itemId", "10")
    return "\n".join(ln.rstrip(" \t") for ln in ET.tostring(root, encoding="unicode").splitlines())
