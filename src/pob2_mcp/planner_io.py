"""Bounded BuildPlanner JSON and ZIP input."""

import json
from pathlib import Path
from typing import Annotated
from zipfile import BadZipFile, ZipFile

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, field_validator

_MAX_BYTES = 1 << 20
_MAX_ENTRIES = 100
_Id = Annotated[str, StringConstraints(pattern=r"\S")]
_Level = Annotated[int, Field(ge=1, le=100)]


class _Record(BaseModel):
    model_config = ConfigDict(strict=True, hide_input_in_errors=True)
    additional_text: str = ""
    level_interval: list[_Level] = Field(default_factory=list, min_length=2, max_length=2)

    @field_validator("level_interval")
    @classmethod
    def _ordered(cls, levels):
        if levels[0] > levels[1]:
            raise ValueError("Reversed level interval")
        return levels


class _Entry(_Record):
    id: _Id


class _Passive(_Entry):
    weapon_set: int = Field(default=0, ge=0, le=2)


class _Skill(_Entry):
    support_skills: list[_Id | _Entry] = Field(default_factory=list)


class _Slot(_Record):
    inventory_id: _Id
    unique_name: str = ""
    slot_x: int = Field(default=0, ge=0)
    slot_y: int = Field(default=0, ge=0)


class _Build(BaseModel):
    model_config = ConfigDict(strict=True, hide_input_in_errors=True)
    name: str = ""
    ascendancy: _Id = ""
    author: str = ""
    description: str = ""
    link: str = ""
    passives: list[_Passive] = Field(default_factory=list)
    skills: list[_Skill] = Field(default_factory=list)
    inventory_slots: list[_Slot] = Field(default_factory=list)


def _unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate JSON field")
    return obj


def _parse(data: bytes) -> dict:
    if len(data) > _MAX_BYTES:
        raise ValueError("BuildPlanner JSON exceeds 1 MiB")
    try:
        build = json.loads(data.decode("utf-8-sig"), object_pairs_hook=_unique_object)
        json.dumps(build, ensure_ascii=False, allow_nan=False).encode()
    except RecursionError as exc:
        raise ValueError("BuildPlanner JSON nested too deeply") from exc
    parsed = _Build.model_validate(build)
    if not parsed.model_fields_set.intersection(("passives", "skills", "inventory_slots")):
        raise ValueError("Expected BuildPlanner passives, skills or inventory_slots")
    return build


def _archive(archive: ZipFile, variant: str | None) -> dict:
    if len(archive.infolist()) > _MAX_ENTRIES:
        raise ValueError("ZIP exceeds 100 entries")
    variants = []
    for info in archive.infolist():
        name = info.orig_filename
        parts = name.removesuffix("/").split("/")
        if any(p in ("", ".", "..") for p in parts) or any(c in name for c in "\\:\0"):
            raise ValueError("Invalid ZIP member path")
        if name.lower().endswith(".build"):
            if name in variants:
                raise ValueError("Duplicate .build member")
            if info.file_size > _MAX_BYTES:
                raise ValueError("BuildPlanner JSON exceeds 1 MiB")
            variants.append(name)
    if not variants:
        raise ValueError("ZIP contains no .build files")
    if variant is None and len(variants) > 1:
        return {"variants": variants}
    selected = variants[0] if variant is None else variant
    if selected not in variants:
        raise ValueError("Unknown .build variant. Select an exact ZIP member name")
    with archive.open(selected) as member:
        return {"variants": variants, "build": _parse(member.read(_MAX_BYTES + 1))}


def read_planner(source: str, variant: str | None = None) -> dict:
    """Read inline JSON or a resolved .build or ZIP path, listing ambiguous choices."""
    if source.lstrip("\ufeff \r\n\t").startswith("{"):
        data = source.encode()
    else:
        path = Path(source)
        if path.suffix.lower() == ".zip":
            try:
                with ZipFile(path) as archive:
                    return _archive(archive, variant)
            except BadZipFile as exc:
                raise ValueError("Invalid BuildPlanner ZIP") from exc
        if path.suffix.lower() != ".build":
            raise ValueError("Expected BuildPlanner JSON, .build or ZIP path")
        with path.open("rb") as stream:
            data = stream.read(_MAX_BYTES + 1)
    if variant is not None:
        raise ValueError("Only ZIP sources accept a variant")
    return {"variants": [], "build": _parse(data)}
