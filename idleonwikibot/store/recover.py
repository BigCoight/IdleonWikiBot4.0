"""Get a lost build back from Steam, or say why it cannot be had.

The archive was destroyed on 2026-08-28 and holds one capture. Decision 85 said
a lost bundle cannot be re-fetched; this is the module that tests that
assumption, because Steam still serves a depot by manifest id to an account
that owns the game.

## Two halves, and only one of them is ours

**Finding the manifest id** is this module's job and needs nothing but the disk.
Steam keeps every manifest it has downloaded under `depotcache/`, named
`<depot>_<gid>.manifest`, and each one carries its depot, its gid, when it was
made and how big the build was. The task brief said the local cache was empty;
measured, Steam's own cache held **667 manifests, two of them for depot
1476971** -- the installed build and one older. That older gid is a lost build's
manifest id, found without asking SteamDB anything.

**Fetching it** is not. `download_depot` runs in the Steam client's own console,
against the session already logged in there -- which is why it is the route this
project points at: nothing is installed, and no credential is typed anywhere new.
A third-party downloader was considered and dropped for exactly that reason.
So this states the command and never runs one; what a person types is the whole
of the fetch, and there is no second path into a download.

## What a recovered build has to prove

Three names, and a recovered one must answer to at least two. The `sha256` is
the identity (decision 27), so a hash already in `versions.toml` is proof rather
than resemblance. `RANDOlist` states the version independently
(:mod:`store.stated_version`). A filename is not evidence: `minif/1.21.js` is
somebody's note.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

#: Steam's own manifest cache, beside the client rather than inside a library.
#: The library's `steamapps/depotcache` is a different, usually empty directory,
#: and looking in it is why the cache was reported as empty.
DEPOT_CACHE = Path(r"C:/Program Files (x86)/Steam/depotcache")

#: Legends of Idleon: the app, and the depot its content lives in.
APP = "1476970"
DEPOT = "1476971"

#: The chunk header of a manifest's metadata section. A manifest file is a run
#: of `<magic:4><length:4><protobuf>` chunks; this is the only one wanted here.
METADATA_MAGIC = 0x1F4812BE


@dataclass(frozen=True, slots=True)
class CachedManifest:
    """One manifest Steam has on disk, and what it says about itself."""

    depot: str
    #: The manifest id, which is what a download is asked for by.
    gid: str
    #: When Steam built it. The only date available without asking SteamDB, and
    #: what distinguishes two manifests of the same depot.
    created: datetime
    #: Bytes the build occupies installed, and how many distinct chunks it took.
    #: Two manifests differing here are certainly different builds.
    size: int
    chunks: int

    @property
    def when(self) -> str:
        return self.created.isoformat(sep=" ", timespec="seconds")


def cached_manifests(depot: str = DEPOT, cache: Path = DEPOT_CACHE) -> list[CachedManifest]:
    """Every manifest for one depot that Steam has already downloaded, oldest first.

    Returns an empty list when the cache is absent, which is a fact about this
    machine rather than an error: a fresh install has downloaded nothing.
    """
    if not cache.is_dir():
        return []
    found = []
    for path in cache.glob(f"{depot}_*.manifest"):
        read = _metadata(path.read_bytes())
        if read is not None:
            found.append(read)
    return sorted(found, key=lambda m: m.created)


def _metadata(raw: bytes) -> CachedManifest | None:
    """The metadata chunk of one manifest, or None when there is not one.

    Only five fields are read and they are read positionally out of the
    protobuf, because the alternative is a generated protobuf dependency for
    five integers. Anything unrecognised is skipped rather than guessed at.
    """
    at = 0
    while at < len(raw) - 8:
        magic, length = struct.unpack_from("<II", raw, at)
        if magic == METADATA_MAGIC:
            fields = _varints(raw[at + 8 : at + 8 + length])
            if not {1, 2, 3, 5, 7} <= fields.keys():
                return None
            return CachedManifest(
                depot=str(fields[1]),
                gid=str(fields[2]),
                created=datetime.fromtimestamp(fields[3], UTC),
                size=fields[5],
                chunks=fields[7],
            )
        at += 1
    return None


def _varints(body: bytes) -> dict[int, int]:
    """The varint fields of a flat protobuf message, by field number.

    Every field this reads is a varint. A field of any other wire type ends the
    read rather than being skipped past: a message shaped differently from the
    one expected is not one to take five numbers out of by position.
    """
    found: dict[int, int] = {}
    i = 0
    while i < len(body):
        key, i = _varint(body, i)
        if key is None:
            return found
        number, wire = key >> 3, key & 7
        if wire != 0:
            return found
        value, i = _varint(body, i)
        if value is None:
            return found
        found[number] = value
    return found


def _varint(body: bytes, i: int) -> tuple[int | None, int]:
    value = shift = 0
    while i < len(body):
        byte = body[i]
        i += 1
        value |= (byte & 0x7F) << shift
        if not byte & 0x80:
            return value, i
        shift += 7
    return None, i


def console_command(manifest: str, app: str = APP, depot: str = DEPOT) -> str:
    """What to type in the Steam client's console to fetch one build.

    One line, built from the same constants the cache is read with, so the
    command shown is about the depot that was actually looked in.
    """
    return f"download_depot {app} {depot} {manifest}"


#: Where the Steam client puts a console download. Stated rather than guessed at
#: by the caller, because it is not under the game's own library folder and that
#: is the first place a person looks.
DOWNLOAD_PATH = "steamapps/content/app_{app}/depot_{depot}/"
