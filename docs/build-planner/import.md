# Import a PoE2 BuildPlanner guide

Use `import_planner` with a local UTF-8 JSON `.build` file, a ZIP of guides or a JSON object encoded as a string. Paths are relative to the server's starting directory unless absolute. A successful import replaces the active in-memory build. Keep your current `export_build()` code if you want to return to it. The importer leaves the source files and saved builds alone.

## Select a stage

For a ZIP with multiple guides, the first call returns only `variants`. Copy an exact member name, including any folder and the extension. A single guide loads immediately. The server reads members without extracting them. The limits are 100 archive entries and 1 MiB per guide.

```python
import_planner(source="guides.zip")
result = import_planner(source="guides.zip", variant="campaign/finish.build",
                        level=65, main_skill="Perforate")
load_build(source=result["code"])
build_info()
inspect_loadout()
get_stats(stats=["TotalDPS"])
```

For a standalone guide, use `import_planner(source="stage.build", level=55)`. The shortcut `load_build(source="stage.build")` also accepts inline JSON and uses the default level and skill selection. For example, this minimal guide creates a socket group and equips a sword.

```json
{
  "source": "{\"ascendancy\":\"Duelist1\",\"skills\":[{\"id\":\"Metadata/Items/Gems/SkillGemPerforate\"}],\"inventory_slots\":[{\"inventory_id\":\"Weapon1\",\"additional_text\":\"Bastard Sword\"}]}"
}
```

Supply a level from 1 to 100. Otherwise the importer looks for a level in the guide title or filename, estimates a campaign level from the act, or assumes 90. Check `assumptions` for the choice. The first enabled imported skill is the default. Use its name or game ID to choose another. An unavailable explicit choice fails before replacing the active build.

## Read the report before sharing

The returned `code` is a PoB2 share code. **The build Notes include the source guide**, including any author, links and free text. Review them before sharing. Loading the code returns normal build information. Keep the import report for its detailed mappings and losses.

- `info` describes the active build. Check the selected skill, warnings and passive budget. An enabled group can still lack a usable weapon. Check damage after reload.
- `mappings` and `losses` use one-based source positions. Support index `2.3` means the third support of the second active. For each of `passives`, `actives`, `supports` and `items`, the mapped count plus its `Missing` count accounts for the source entries.
- `Duelist1` resolves to Duelist / Master at Arms in the pinned engine. Passive string IDs resolve to native nodes with shared or weapon-set allocation. Shared allocations take precedence over duplicates. Check connectivity, attribute choices, progression intervals and available points manually.
- Supports can be ID strings or objects with an `id`. Missing, incompatible and duplicate-family supports are reported. Persistent skills start disabled pending a Spirit check. Without usable hints, active gems use their minimum tier, supports use level 1 and quality defaults to zero.
- Gear comes from recognized bases, parsed modifier lines and database uniques. Rolls, implicits and requirements need review. For some unavailable Greatsword hints the importer can equip an estimated two-handed sword. The original remains in `losses.items` and the replacement appears in `warnings` and Notes. Equipped count equals `counts.items + counts.itemsEstimated`. Adding estimates to source totals would count those entries twice.

Treat damage as a calculation for the reconstructed build. It does not establish that every item is obtainable or that the guide is optimized.
