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

**Fetching it** is somebody else's session. Two routes, and the split between
them is who types the password:

- The Steam client's own console (`steam://open/console`) uses the session
  already logged in there. It is a tab inside a GUI window, so it is typed by a
  person and cannot be driven from here.
- `steamcmd`, Valve's own command-line client, authenticates once
  interactively and caches the session. **The maintainer performs that login**;
  afterwards this can invoke it, and no credential is ever seen or typed here.

So a password never reaches this code, `--run` refuses unless `steamcmd` is
already installed and a username is given, and the argv is built rather than
described -- what runs is what is printed.

## What a recovered build has to prove

Three names, and a recovered one must answer to at least two. The `sha256` is
the identity (decision 27), so a hash already in `versions.toml` is proof rather
than resemblance. `RANDOlist` states the version independently
(:mod:`store.stated_version`). A filename is not evidence: `minif/1.21.js` is
somebody's note.
"""

from __future__ import annotations

import os
import pathlib
import shutil
import struct
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path

from idleonwikibot.core.store.labels import next_label

#: Steam's own manifest cache, beside the client rather than inside a library.
#: The library's `steamapps/depotcache` is a different, usually empty directory,
#: and looking in it is why the cache was reported as empty.
DEPOT_CACHE = Path(r"C:/Program Files (x86)/Steam/depotcache")

#: Legends of Idleon: the app, and the depot its content lives in.
APP = "1476970"
DEPOT = "1476971"

#: How far back a sweep goes. The maintainer, 2026-08-28: about a year. Older
#: builds are a different game -- the developer renumbered after 2.52 -- and the
#: changelog has nothing to say across that boundary anyway.
SWEEP_DAYS = 365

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


def within_sweep(
    manifests: list[CachedManifest],
    days: int = SWEEP_DAYS,
    now: datetime | None = None,
) -> list[CachedManifest]:
    """The manifests a sweep should try, oldest first.

    Oldest first is not presentation. It is what makes the labelling sound: a
    build that states `v1.20` is `1.20` when no 1.20 is held yet and `1.20a`
    when one is, and that only follows if builds arrive in the order they were
    made. Sorting the other way would name the hotfix as the release.
    """
    cutoff = (now or datetime.now(UTC)) - timedelta(days=days)
    # Sorted here rather than trusted from the caller. The order is not
    # presentation -- it decides what each build is named -- so the function
    # that promises it is the one that has to guarantee it.
    return sorted((m for m in manifests if m.created >= cutoff), key=lambda m: m.created)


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


def sweep_label(stated: str | None, held: Iterable[str]) -> str | None:
    """What the next build of a sweep should be called, or None to use its hash.

    The stated version gives the release and not the hotfix -- `1.20a`'s bundle
    says `v1.20` -- so on its own it cannot tell one from the other. **The
    sweep's order supplies the rest**: going oldest to newest, the first build
    stating a release *is* that release, and the next one is its `a`.

    Returns None when the build states nothing, because then there is no release
    to count within and a hash is the only honest name.

    Sound only while the sweep is complete and in order. A build Steam has
    pruned is a gap, and the build after it would take the missing one's letter
    -- so a run that could not fetch something says so, and what it labels after
    that is a person's call rather than this function's.
    """
    if stated is None:
        return None
    return next_label(held, stated)


def steamcmd_argv(
    manifest: str,
    username: str,
    steamcmd: str = "steamcmd",
    app: str = APP,
    depot: str = DEPOT,
) -> list[str]:
    """The `steamcmd` invocation that fetches one build.

    No password. `steamcmd` prompts on the first login and caches the session,
    which is the whole reason this can be run unattended afterwards -- and the
    reason the first login belongs to a person rather than to this.
    """
    return [
        steamcmd,
        "+login", username,
        "+download_depot", app, depot, manifest,
        "+quit",
    ]


#: Where `steamcmd` usually ends up on Windows. It ships as a zip with no
#: installer, so it does not put itself on `PATH` and there is no registry key to
#: ask -- unzipping it to `C:\steamcmd` is the convention Valve's own
#: instructions produce, not a rule.
STEAMCMD_PATHS = (
    r"C:\steamcmd\steamcmd.exe",
    r"D:\steamcmd\steamcmd.exe",
    r"C:\Program Files\steamcmd\steamcmd.exe",
    r"C:\Program Files (x86)\steamcmd\steamcmd.exe",
)


#: Where the Steam account name is read from when it is not on the command line.
#: The maintainer, 2026-08-28: the username is not to be in the package
#: anywhere. It is not a secret the way a password is, but it is theirs and not
#: the project's, and a default baked into a file is a value somebody else picks
#: up by cloning. An environment variable belongs to the machine.
STEAM_USER_VAR = "IDLEON_STEAM_USER"


def steam_username(explicit: str | None = None) -> str | None:
    """The Steam account to log in as, or None when nobody has said.

    `--username` first, then the environment. Never a file in this repository
    and never a default: an account name that is wrong fails at Steam, and one
    that belongs to somebody else should not be reachable by cloning.
    """
    return explicit or os.environ.get(STEAM_USER_VAR) or None


def find_steamcmd(extra: str | None = None) -> str | None:
    r"""Where `steamcmd` is, or None when it cannot be found.

    Not installed by this project. It is Valve's own tool, it needs an
    interactive login the first time, and both of those are the maintainer's to
    do -- see this module's docstring for the split.

    `PATH` is asked first and is usually the wrong place to look: steamcmd ships
    as a zip with no installer, so unzipping it leaves nothing on `PATH` and
    `--run` reported it missing when it was sitting in `C:\steamcmd`. So the
    conventional locations are tried too, and `extra` -- `--steamcmd` on the
    command line -- always wins, because a convention is not a rule and somebody
    who put it elsewhere should not have to move it.
    """
    if extra:
        return extra if pathlib.Path(extra).is_file() else None
    found = shutil.which("steamcmd")
    if found:
        return found
    return next((p for p in STEAMCMD_PATHS if pathlib.Path(p).is_file()), None)


#: Where the Steam client puts a console download. Stated rather than guessed at
#: by the caller, because it is not under the game's own library folder and that
#: is the first place a person looks.
DOWNLOAD_PATH = "steamapps/content/app_{app}/depot_{depot}/"
