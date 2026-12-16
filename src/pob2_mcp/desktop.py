"""Select a source tree or a verified, headless snapshot of a local desktop install."""

from __future__ import annotations

import hashlib
import os
import re
import stat
import tempfile
from dataclasses import dataclass
from pathlib import Path, PureWindowsPath
from xml.etree import ElementTree as ET

from . import paths

_CLIENT = "Path of Building Community (PoE2)"
_ROOT_FILES = {"GameVersions.lua", "Launch.lua", "LaunchServer.lua"}
_PARTS = {"Classes": "program", "Modules": "program", "Data": "program", "TreeData": "tree", "lua": "runtime"}
_REPAIR = "Verify the desktop PoB2 installation and restart, or set POB_PATH to a trusted source checkout."
_INVALID = (OSError, ET.ParseError, LookupError, ValueError)


class DesktopError(RuntimeError):
    """The requested engine could not be selected safely."""


def _plain(path: Path) -> os.stat_result:
    info = path.lstat()
    if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise DesktopError("Linked PoB2 files are unsupported. " + _REPAIR)
    return info


def _read(path: Path) -> bytes:
    if not stat.S_ISREG(_plain(path).st_mode):
        raise DesktopError("Expected a regular PoB2 file. " + _REPAIR)
    return path.read_bytes()


def _client_path() -> Path | None:
    override = os.environ.get("POB2_DESKTOP_PATH")
    base = override or os.environ.get("APPDATA")
    if not base:
        return None
    directory = Path(base).expanduser()
    if not directory.is_absolute() or directory.drive.startswith("\\") or base.startswith("//"):
        if override:
            raise DesktopError("POB2_DESKTOP_PATH must be an absolute local directory.")
        return None
    return directory if override else directory / _CLIENT


def _number(root: ET.Element) -> str | None:
    versions = root.findall("Version")
    if root.tag != "PoBVersion" or len(versions) != 1:
        return None
    number = versions[0].get("number", "")
    return number if re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", number) else None


def _identity(directory: Path | None) -> tuple[str | None, bytes | None]:
    if directory:
        try:
            _plain(directory)
            manifest = _read(directory / "manifest.xml")
            return _number(ET.fromstring(manifest)), hashlib.sha256(manifest).digest()
        except _INVALID + (DesktopError,):
            pass
    return None, None


def _program(client: Path, root: ET.Element) -> dict[str, bytes]:
    files = {}
    seen = set()
    folders = set()
    for node in root.findall("File"):
        name = node.get("name", "")
        if not name.endswith(".lua"):
            continue
        parts = name.split("/")
        if any(not re.fullmatch(r"[\w.-][\w .-]*", p) or p.endswith((" ", ".")) or PureWindowsPath(p).is_reserved()
               for p in parts):
            raise DesktopError("Unsafe desktop manifest path. " + _REPAIR)
        part = "program" if name in _ROOT_FILES else _PARTS.get(parts[0])
        if not part:
            continue
        if node.get("part") != part or name.casefold() in seen:
            raise DesktopError("Ambiguous desktop manifest. " + _REPAIR)
        seen.add(name.casefold())
        directory = client
        for component in parts[:-1]:
            directory /= component
            if directory not in folders:
                _plain(directory)
                folders.add(directory)
        data = _read(directory / parts[-1])
        expected = node.get("sha1")
        if hashlib.sha1(data).hexdigest() != expected:
            data = data.replace(b"\n", b"\r\n")
            if hashlib.sha1(data).hexdigest() != expected:
                raise DesktopError("Desktop Lua checksum mismatch. " + _REPAIR)
        prefix = "runtime" if part == "runtime" else "src"
        files[f"{prefix}/{name}"] = data
    required = _ROOT_FILES | {"Modules/Main.lua", "Modules/Calcs.lua", "Classes/ConfigTab.lua",
                              "Data/Gems.lua", "lua/xml.lua", "lua/dkjson.lua"}
    if not all(name.casefold() in seen for name in required) or not any(n.startswith("treedata/") and n.endswith("/tree.lua") for n in seen):
        raise DesktopError("Incomplete desktop manifest. " + _REPAIR)
    return files


def _verify(directory: Path, files: dict[str, bytes]) -> None:
    pending = [directory]
    expected = {parent for name in files for parent in (directory / name).parents if parent.is_relative_to(directory)}
    found = set()
    while pending:
        folder = pending.pop()
        if folder not in expected or not stat.S_ISDIR(_plain(folder).st_mode):
            raise DesktopError("Invalid snapshot directory. " + _REPAIR)
        for path in folder.iterdir():
            if stat.S_ISDIR(_plain(path).st_mode):
                pending.append(path)
                continue
            name = path.relative_to(directory).as_posix()
            if name not in files or _read(path) != files[name]:
                raise DesktopError("Modified PoB2 snapshot. Remove the snapshot cache and restart.")
            found.add(name)
    if found != files.keys():
        raise DesktopError("Incomplete PoB2 snapshot. Remove the snapshot cache and restart.")


def _snapshot(client: Path, manifest: bytes, root: ET.Element, version: str) -> Path:
    files = _program(client, root)
    shim = (paths.LUA_DIR / "simple_graphic.lua").read_bytes()
    files["src/_SimpleGraphic.def.lua"] = shim
    files["manifest.xml"] = f'<PoBVersion><Version number="{version}"/></PoBVersion>'.encode()
    home = paths.home_dir()
    cache = home.with_name(home.name + "-engines")
    if cache.is_relative_to(client.resolve()):
        raise DesktopError("Choose a POB2_MCP_HOME outside the desktop installation.")
    cache.mkdir(parents=True, exist_ok=True)
    _plain(cache)
    target = cache / f"{version}-{hashlib.sha256(manifest + shim).hexdigest()}"
    if not target.exists():
        with tempfile.TemporaryDirectory(dir=cache) as temp:
            stage = Path(temp)
            for name, data in files.items():
                path = stage / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
            try:
                stage.rename(target)
            except OSError:
                if not target.exists():
                    raise
    _verify(target, files)
    if _read(client / "manifest.xml") != manifest:
        raise DesktopError("Desktop PoB2 changed during verification. Restart after the update.")
    return target


@dataclass(frozen=True)
class Selection:
    """Engine identity fixed at startup, with a live comparison to the client."""

    root: Path | None
    source: str
    version: str | None
    client: Path | None
    manifest_hash: bytes | None = None

    def report(self) -> dict:
        """Return public version information without exposing filesystem paths."""
        client, digest = _identity(self.client)
        changed = (self.manifest_hash is not None and digest != self.manifest_hash) or (
            self.source == "fallback" and digest is not None
        )
        if not self.version or not client:
            status = "unknown"
            guidance = "Verify the engine manifest and desktop PoB2 version before comparing damage."
        elif self.version != client or changed:
            status = "mismatch"
            guidance = "Use the same PoB2 version on both sides and reimport the code."
        else:
            status = "match"
            guidance = "Compare the same build code, selected skill and combat configuration."
        if changed:
            guidance = "Desktop installation changed. Restart the MCP server and reimport the build."
        elif self.source == "fallback":
            guidance = "Desktop PoB2 was absent at startup. Restart after installing it. " + guidance
        elif self.source == "POB_PATH" and status != "match":
            guidance += " Unset POB_PATH and restart for automatic selection."
        return {
            "engineVersion": self.version, "clientVersion": client, "testedPobRef": paths.POB_TESTED_REF,
            "engineSource": self.source, "status": status, "restartRequired": bool(changed), "guidance": guidance,
        }


def select(pob_root: Path | None = None, *, inspect_only: bool = False) -> Selection:
    """Prefer explicit roots, otherwise verify the installed client or fall back to source."""
    explicit = pob_root is not None or bool(os.environ.get("POB_PATH"))
    try:
        client = _client_path()
    except DesktopError:
        if not explicit:
            raise
        client = None
    if client:
        home = paths.home_dir()
        if home.is_relative_to(client.resolve()) or client.resolve().is_relative_to(home):
            raise DesktopError("Choose a POB2_MCP_HOME outside the desktop installation.")
    if not explicit and client:
        try:
            try:
                _plain(client)
            except FileNotFoundError:
                if os.environ.get("POB2_DESKTOP_PATH"):
                    raise DesktopError("POB2_DESKTOP_PATH does not exist. " + _REPAIR) from None
            else:
                if inspect_only and not (client / "installed.cfg").exists() and not os.environ.get("POB2_DESKTOP_PATH"):
                    return _checkout(pob_root, client, "inspection")
                manifest = _read(client / "manifest.xml")
                root = ET.fromstring(manifest)
                version = _number(root)
                if not version:
                    raise DesktopError("Invalid desktop version. " + _REPAIR)
                snapshot = _snapshot(client, manifest, root, version)
                return Selection(snapshot, "desktop", version, client, hashlib.sha256(manifest).digest())
        except _INVALID:
            raise DesktopError("Cannot verify the desktop installation or snapshot. " + _REPAIR) from None
    source = "explicit" if pob_root else "POB_PATH" if explicit else "fallback"
    return _checkout(pob_root, client, source)


def _checkout(pob_root: Path | None, client: Path | None, source: str) -> Selection:
    checkout = pob_root.resolve() if pob_root else paths.find_pob_root()
    if checkout and paths.is_installed_copy(checkout):
        raise DesktopError("Use POB2_DESKTOP_PATH for a desktop installation.")
    version = (_identity(checkout / "src")[0] or _identity(checkout)[0]) if checkout else None
    return Selection(checkout, source, version, client)
