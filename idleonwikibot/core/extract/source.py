"""Read the game bundle straight out of the Steam install.

The manual alternative is to copy ``N.js`` out of the ``.asar`` by hand, drop it
in
the project root, edit the version in ``pre_parsing.py``, run prettier over it, and
only then parse. Here the bundle is read in place.

``app.asar`` is an Electron archive, not a directory -- the familiar
``app.asar/distBuild/static/game/N.js`` path only exists inside Electron. The
format is simple enough to read directly:

===================  =========================================================
bytes 0-15           four little-endian uint32s; the last is the header length
next *header* bytes  a JSON directory tree of ``{name: {size, offset}}``
then, 4-byte aligned the file contents, at ``8 + header_size + offset``
===================  =========================================================

Note that the shipped ``N.js`` is fully minified, unlike the prettified copies in
a prettifier. That makes no difference: the parser does not care about
whitespace.
"""

from __future__ import annotations

import hashlib
import json
import struct
from dataclasses import dataclass
from pathlib import Path
from typing import Any

#: Legends of Idleon on Steam.
APP_ID = "1476970"

#: Where the game bundle lives inside app.asar.
BUNDLE_PATH = ("distBuild", "static", "game", "N.js")

#: Every name the bundle has shipped under, newest first. Builds up to 2023
#: ship `Z.js` beside nothing else: January 2023's asar holds `Z.js` and
#: October 2023's `N.js`.
BUNDLE_PATHS = (BUNDLE_PATH, ("distBuild", "static", "game", "Z.js"))

_STEAM_FALLBACKS = (
    r"C:\Program Files (x86)\Steam",
    r"C:\Program Files\Steam",
    r"D:\Steam",
)


class GameNotFound(Exception):
    """The Steam install could not be located."""


@dataclass(frozen=True)
class GameInstall:
    """A located Steam install of the game."""

    directory: Path
    build_id: str | None
    last_updated: str | None

    @property
    def asar(self) -> Path:
        return self.directory / "resources" / "app.asar"


@dataclass(frozen=True)
class BundleSource:
    """A bundle read from somewhere, with enough detail to identify it again."""

    data: bytes
    origin: str
    sha256: str
    build_id: str | None = None

    @property
    def short_hash(self) -> str:
        return self.sha256[:12]


# ----------------------------------------------------------------------
# Steam discovery
# ----------------------------------------------------------------------


def _steam_roots() -> list[Path]:
    """Candidate Steam installation roots, most authoritative first."""
    roots: list[Path] = []
    try:
        import winreg

        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam") as key:
            value, _ = winreg.QueryValueEx(key, "SteamPath")
            roots.append(Path(str(value)))
    except (ImportError, OSError):
        # `winreg` does not exist off Windows, and `OpenKey` raises when Steam
        # has never been installed. Both are ordinary here -- the fallback paths
        # below are what the function is really for -- but they are the only two
        # that are, so anything else is left to propagate.
        pass
    roots.extend(Path(candidate) for candidate in _STEAM_FALLBACKS)
    return [root for root in roots if root.is_dir()]


def _library_paths(steam_root: Path) -> list[Path]:
    """Every Steam library folder listed in ``libraryfolders.vdf``.

    The file is Valve's KeyValues format. Only ``"path"`` entries are needed, so
    this reads them rather than implementing the whole format.
    """
    manifest = steam_root / "steamapps" / "libraryfolders.vdf"
    libraries = [steam_root]
    if not manifest.is_file():
        return libraries
    for line in manifest.read_text(encoding="utf-8", errors="replace").splitlines():
        parts = [piece for piece in line.split('"') if piece.strip()]
        if len(parts) == 2 and parts[0] == "path":
            libraries.append(Path(parts[1].replace("\\\\", "\\")))
    return libraries


def _parse_manifest(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        parts = [piece for piece in line.split('"') if piece.strip()]
        if len(parts) == 2:
            values[parts[0]] = parts[1]
    return values


def find_game(app_id: str = APP_ID) -> GameInstall:
    """Locate the installed game.

    Raises:
        GameNotFound: If no Steam library contains it.
    """
    searched: list[str] = []
    for steam_root in _steam_roots():
        for library in _library_paths(steam_root):
            manifest = library / "steamapps" / f"appmanifest_{app_id}.acf"
            searched.append(str(manifest))
            if not manifest.is_file():
                continue
            values = _parse_manifest(manifest)
            directory = (
                library / "steamapps" / "common" / values.get("installdir", "")
            )
            if not directory.is_dir():
                continue
            return GameInstall(
                directory=directory,
                build_id=values.get("buildid"),
                last_updated=values.get("LastUpdated"),
            )
    raise GameNotFound(
        "Could not find a Steam install of Legends of Idleon (app "
        f"{app_id}). Looked for:\n    "
        + "\n    ".join(searched[:8])
        + "\nPass the game directory with --game-dir, or the bundle itself as an "
        "argument."
    )


# ----------------------------------------------------------------------
# asar
# ----------------------------------------------------------------------


class AsarArchive:
    """Minimal reader for an Electron ``.asar`` archive."""

    def __init__(self, path: Path) -> None:
        self.path = path
        with path.open("rb") as archive:
            _, header_size, _, json_length = struct.unpack("<4I", archive.read(16))
            header = archive.read(json_length)
        self.header: dict[str, Any] = json.loads(header.decode("utf-8"))
        # Contents follow the header, which is padded to a 4-byte boundary.
        self.data_start = 8 + header_size

    def entry(self, *parts: str) -> dict[str, Any]:
        """Look up one file's ``{size, offset}`` record.

        Raises:
            KeyError: If the path is not in the archive.
        """
        node: dict[str, Any] = self.header
        walked: list[str] = []
        for part in parts:
            walked.append(part)
            children = node.get("files")
            if not isinstance(children, dict) or part not in children:
                raise KeyError(
                    f"{'/'.join(walked)} is not in {self.path.name}. The game's "
                    f"layout may have changed."
                )
            node = children[part]
        return node

    def read(self, *parts: str) -> bytes:
        record = self.entry(*parts)
        with self.path.open("rb") as archive:
            archive.seek(self.data_start + int(record["offset"]))
            return archive.read(int(record["size"]))

    def listdir(self, *parts: str) -> list[str]:
        node = self.entry(*parts) if parts else self.header
        children = node.get("files")
        return sorted(children) if isinstance(children, dict) else []


# ----------------------------------------------------------------------
# Loading a bundle
# ----------------------------------------------------------------------


def load_bundle(
    bundle: Path | None = None,
    game_dir: Path | None = None,
) -> BundleSource:
    """Get the game bundle, from a file or from the Steam install.

    Args:
        bundle: An explicit ``N.js`` (or a prettified copy of one). Takes priority.
        game_dir: The game's install directory, skipping Steam discovery.

    Raises:
        GameNotFound: If neither a bundle nor an install could be found.
    """
    if bundle is not None:
        found = _bundle_inside(bundle)
        if found is not None:
            inside, where = found
            # An `app.asar` handed over as the bundle. Read what is in it rather
            # than the container: hashing the container produces a sha256 that
            # is not the build's identity, and since the identity is what the
            # archive keys on, the capture files a real build under a name
            # nothing else will ever agree with -- and the build is then
            # reported as unrecorded when it is already held.
            return BundleSource(
                data=inside,
                origin=f"{bundle}!/{'/'.join(where)}",
                sha256=_digest(inside),
            )
        data = bundle.read_bytes()
        return BundleSource(
            data=data, origin=str(bundle), sha256=_digest(data)
        )

    install = (
        GameInstall(directory=game_dir, build_id=None, last_updated=None)
        if game_dir is not None
        else find_game()
    )
    if not install.asar.is_file():
        raise GameNotFound(f"No app.asar at {install.asar}")

    data, where = _read_bundle(AsarArchive(install.asar), install.asar)
    return BundleSource(
        data=data,
        origin=f"{install.asar}!/{'/'.join(where)}",
        sha256=_digest(data),
        build_id=install.build_id,
    )


def _bundle_inside(path: Path) -> tuple[bytes, tuple[str, ...]] | None:
    """The bundle out of an asar, and where it was, or None when this file is
    not an asar.

    Recognised by shape rather than by suffix. A file named `app.asar` that is
    really a bundle should still be read as one, and a bundle someone renamed
    should not be taken apart -- the name is the least reliable thing about
    either.
    """
    with path.open("rb") as handle:
        head = handle.read(16)
    if len(head) < 16:
        return None
    _, _, _, json_length = struct.unpack("<4I", head)
    # An asar opens with four little-endian sizes and then its JSON header. A
    # minified bundle read the same way gives a length that is nonsense, so an
    # implausible one is the tell.
    if not 0 < json_length < 100_000_000 or json_length > path.stat().st_size:
        return None
    try:
        archive = AsarArchive(path)
    except (UnicodeDecodeError, json.JSONDecodeError, struct.error):
        return None
    return _read_bundle(archive, path)


def _read_bundle(archive: AsarArchive, path: Path) -> tuple[bytes, tuple[str, ...]]:
    """The first of :data:`BUNDLE_PATHS` the asar holds, and which it was.

    Raises:
        GameNotFound: If it holds none of them. Reading the asar itself as the
            bundle instead would file a container's hash as a build.
    """
    for where in BUNDLE_PATHS:
        try:
            return archive.read(*where), where
        except KeyError:
            continue
    names = " or ".join(where[-1] for where in BUNDLE_PATHS)
    raise GameNotFound(f"{path} is an asar holding no {names}")


def _digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()
