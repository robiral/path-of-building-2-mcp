"""Read-only encounter estimates from Path of Building skill snapshots."""

from mcp_types import ToolAnnotations

from .app import run, server, to_text
from .rotation import RotationPlan, simulate


@server.tool(annotations=ToolAnnotations(readOnlyHint=True))
async def rotation_report(plan: RotationPlan) -> str:
    """Estimate conditional damage over a timed rotation for the current build.
    Use inspect_loadout group indices. Give duration, action times (at) and hit offsets
    (hits) in seconds. repeat_every repeats all actions. Supply absolute, non-overlapping
    windows for joint config changes, leaving gaps for downtime. Without windows the
    current config applies throughout. If hit or ailment chance is unknown or below 100%,
    the ailment is omitted unless you set assume_applications=true on that action to model
    success on every contact. Perforate Drill always assumes successful bleed applications.
    Check reasons and assumptions before reporting DPS. See pob://guides/damage-comparison.
    """
    raw = await run("rotation_snapshots", plan=plan.model_dump(mode="json", exclude_none=True))
    return to_text(simulate(plan, raw))
