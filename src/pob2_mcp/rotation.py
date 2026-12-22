"""Bounded rotation input and read-only simulation entry point."""

from decimal import Decimal
from math import ceil
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, FiniteFloat, model_validator

from .rotation_sim import run_timeline

Seconds = Annotated[FiniteFloat, Field(ge=0, le=3600)]
Period = Annotated[FiniteFloat, Field(ge=1e-6, le=3600)]
Fraction = Annotated[FiniteFloat, Field(ge=1e-12, le=1)]
Name = Annotated[str, Field(min_length=1, max_length=128, pattern=r"\S")]
Setting = bool | Annotated[int, Field(ge=-10**12, le=10**12)] | Annotated[
    FiniteFloat, Field(ge=-1e12, le=1e12)
] | Annotated[str, Field(max_length=512)]


class _Input(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")


class Action(_Input):
    """One use with contact offsets in seconds."""

    group: int = Field(ge=1, le=10000)
    weapon_set: int | None = Field(default=None, ge=1, le=3)
    at: Seconds
    hits: list[Seconds] = Field(default_factory=lambda: [0.0], min_length=1, max_length=100)
    drill: bool = False
    assume_applications: bool = False
    cull: Annotated[FiniteFloat, Field(gt=0, lt=1)] | None = None
    consume: Fraction | None = None
    payout_rate: Fraction | None = None
    source: Literal["player", "minion", "trigger"] = "player"


class Window(_Input):
    """Absolute active interval with simultaneous PoB config settings."""

    start: Seconds
    end: Period
    config: dict[Name, Setting] = Field(max_length=64)


class RotationPlan(_Input):
    """Finite encounter with an optional repeated sequence and absolute active windows."""

    duration: Period
    target_life: Annotated[FiniteFloat, Field(ge=1e-6, le=1e18)] | None = None
    repeat_every: Period | None = None
    actions: list[Action] = Field(min_length=1, max_length=64)
    windows: list[Window] = Field(default_factory=list, max_length=32)

    @model_validator(mode="after")
    def validate_schedule(self) -> "RotationPlan":
        """Reject ambiguous intervals and excessive engine or simulation work."""
        previous = 0
        for window in self.windows:
            if not previous <= window.start < window.end <= self.duration:
                raise ValueError("windows must be ordered, nonoverlapping and inside duration")
            previous = window.end
        if len(self.actions) * max(1, len(self.windows)) > 64:
            raise ValueError("at most 64 action/window snapshots")
        period = self.repeat_every or self.duration
        if any(action.at >= min(period, self.duration) for action in self.actions):
            raise ValueError("action must start inside the first cycle and encounter")
        cycles = ceil(Decimal(str(self.duration)) / Decimal(str(period)))
        if cycles * sum(len(a.hits) for a in self.actions) > 2048:
            raise ValueError("at most 2048 scheduled contacts")
        return self


def simulate(plan: RotationPlan, raw: dict) -> dict:
    """Integrate independent PoB snapshots without modifying the build or the snapshots."""
    return run_timeline(plan, raw)
