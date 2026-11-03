"""What a previous re-derivation left on disk, and whether this code can use it.

``generated/cache/rederived/<bundle hash>/`` holds one directory per capture
that has been rebuilt from its archived bundle: the four artefacts, and a
``rederived-by.json`` recording the code that made them. **The hash is not the
whole key.** The bundle decides what went into the pipeline and the code decides
what came out, so an entry is served only while the format and renderer versions
recorded beside it are the ones this code writes.

Everything here is about the bytes on disk. Which comparison wants them, and
what to run when they are not there, is :mod:`core.store.rederive`; this module
never starts a pipeline, which is what makes it safe to ask from a web request.

Two rules the rest of the project depends on:

* **An entry that records nothing is stale.** Assuming a directory already
  there was made by this code costs a reader a wrong number; assuming it was
  not costs one rebuild. Three unstamped entries once cost 109 changed rules
  against a true 20.
* **An entry no run can serve is removed by the rule that identified it**, and
  never by deleting a directory whole. ``rmtree`` following a junction out of a
  throwaway tree is how this project's archive was destroyed once already, so a
  link anywhere under an entry stops the removal rather than being followed.
* **An entry appears whole or not at all.** A run builds into a sibling of the
  name it wants and takes that name with a rename, which is
  :mod:`core.store.rederived_build`. Nothing here ever sees a half-written one.

**An entry is named by a bundle's short hash and nothing else in the tree is.**
Twelve hex characters hold no dot, so a directory whose name has one belongs to
a run rather than to the cache, and :func:`is_entry` is where every reader asks.
"""

from __future__ import annotations

import json
import os
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import ArchivedVersion
from idleonwikibot.core.store.entry import Artefact, VersionEntry
from idleonwikibot.core.store.fingerprint import code_digest
from idleonwikibot.core.store.release import format_version, renderer_version
from idleonwikibot.paths import GENERATED_ROOT

#: Where re-derived artefacts live. Outside ``archive/`` on purpose: the one
#: directory with no second copy holds nothing that can be regenerated. Under
#: this checkout's own generated folder (its overlay in a worktree), not the
#: shared cache: an entry is replaced when this code stamps it differently, and
#: a branch's code may.
REDERIVED = GENERATED_ROOT / "cache" / "rederived"

#: Written beside a cached re-derivation, recording the entry the run stamped.
#: Named so that no artefact can ever take the name.
STAMP = "rederived-by.json"

#: The stamp's key for the digest of the code that made the entry.
CODE = "code"

#: Called with one line of progress. Both re-deriving and clearing what it
#: replaces are worth saying out loud -- one takes minutes, the other removes
#: a hundred megabytes.
Progress = Callable[[str], None]


def quiet(_: str) -> None:
    """The progress callback for a caller that is not reporting."""


def is_entry(path: Path) -> bool:
    """Whether this is a cache entry rather than some run's workings.

    A link is not one either. Everything here is written by this code into a
    tree it owns, so a link under the cache root is something else's and is not
    counted, served or removed.
    """
    return path.is_dir() and not path.is_symlink() and "." not in path.name


class NotOurs(Exception):
    """The cache holds something this code did not write, so nothing was removed."""


def read(
    archive: Archive, entry: VersionEntry, root: Path = REDERIVED
) -> ArchivedVersion | None:
    """The cached re-derivation of one capture, or ``None``. Never builds one.

    The read-only half of :func:`rederive`, for a caller that cannot spend the
    144 seconds a rebuild costs and must not start one as a side effect of being
    asked a question. It applies the same rule :func:`_stale` does, so a caller
    can never be handed an entry the pipeline would have rejected.
    """
    if not complete(root / entry.short_hash) or stale(root / entry.short_hash):
        return None
    work = root / entry.short_hash
    return ArchivedVersion(stamped_as(entry, work), work, archive)


def read_pair(
    archive: Archive,
    versions: tuple[ArchivedVersion, ArchivedVersion],
    root: Path = REDERIVED,
) -> tuple[ArchivedVersion, ArchivedVersion] | None:
    """Both sides from the cache, or ``None``. Both or neither, as everywhere here."""
    both = [read(archive, one.entry, root) for one in versions]
    if both[0] is None or both[1] is None:
        return None
    return both[0], both[1]


def stamped_as(entry: VersionEntry, work: Path) -> VersionEntry:
    """The register row a re-derivation of this capture carries."""
    return VersionEntry(
        sha256=entry.sha256,
        captured=entry.captured,
        directory=str(work),
        label=entry.label,
        steam_build=entry.steam_build,
        format_version=format_version(),
        renderer_version=renderer_version(),
        sections=entry.sections,
        repositories=entry.repositories,
        assets=entry.assets,
        rules=entry.rules,
        blobs=entry.blobs,
        provenance={
            one.value: f"re-derived {date.today().isoformat()} from the archived "
            f"bundle, format version {format_version()}"
            for one in Artefact
        },
    )


def served(work: Path) -> bool:
    """Whether the cache holds a whole re-derivation this code made."""
    return complete(work) and stale(work) is None


def complete(work: Path) -> bool:
    """Whether the artefacts a re-derivation always writes are there. A partial
    directory is not a hit.

    ``assets.json`` is not among them: it is read from the build's pak, and a
    build archived without one (every early-access build) has none however
    often it is derived.
    """
    return all((work / one.filename).is_file() for one in Artefact if one is not Artefact.ASSETS)


def stale(work: Path) -> str | None:
    """Why the cached re-derivation cannot be served, or ``None`` when it can.

    The four files are what *some* run of this pipeline produced, and which run
    is the whole question. A renderer bump changes how every rule is written, so
    serving the older text reports this project's own rewriting as the game's --
    the
    distortion re-derivation exists to remove, reintroduced inside it.

    **An entry that records nothing is stale**, and that is the tempting wrong
    answer: assuming an entry already on disk was made by this code costs a
    reader a wrong number, where assuming it was not costs one rebuild.

    This is also the authority to delete: an entry that answers this with a
    sentence is one no run can ever serve, so the run that identified it removes
    it rather than leaving it to be counted again next time.

    Args:
        work: The cache directory holding the four artefacts.

    Returns:
        A sentence naming what made it and what this code writes, or ``None``
        when both counters agree.
    """
    stamp = work / STAMP
    if not stamp.is_file():
        return (
            "the cached re-derivation does not record what made it, so nothing "
            "here can say it was this code"
        )
    found = json.loads(stamp.read_text(encoding="utf-8"))
    # The counters are assigned at merge, so they cannot see a model changed
    # since: the code that made the entry is compared too.
    if found.pop(CODE, None) != code_digest():
        return "the cached re-derivation was made by other code than this"
    was = VersionEntry.from_json(found)
    moved = [
        (name, before, now)
        for name, before, now in (
            ("format", was.format_version, format_version()),
            ("renderer", was.renderer_version, renderer_version()),
        )
        if before != now
    ]
    if not moved:
        return None
    made = " and ".join(f"{name} {before}" for name, before, _ in moved)
    current = " and ".join(f"{name} {now}" for name, _, now in moved)
    return f"the cached re-derivation was made by {made}, and this is {current}"


@dataclass(frozen=True)
class Removed:
    """What came out of the cache, in the units a person checks against ``du``."""

    #: The short hashes whose entries went, in the order they were removed.
    entries: list[str]
    files: int
    bytes: int

    def render(self) -> str:
        if not self.files:
            return "removed nothing"
        return f"removed {self.files:,} files, {self.bytes / 1e6:.1f} MB"

    def __add__(self, other: Removed) -> Removed:
        return Removed(
            entries=self.entries + other.entries,
            files=self.files + other.files,
            bytes=self.bytes + other.bytes,
        )


def remove_entry(work: Path) -> Removed:
    """Delete one cache entry, a file at a time, and never the directory whole.

    ``rmtree`` on a path is how this archive was destroyed once already: a
    junction pointed out of a worktree and the recursive delete followed it. So
    this unlinks files it has named and removes only directories it has emptied
    itself, and **a link anywhere under the entry stops the removal** rather than
    being followed.

    Raises:
        NotOurs: If anything under the entry is a symbolic link or junction, or
            if a directory will not empty. Nothing further is removed; what has
            already gone is regenerable, which is the whole point of this tree.
    """
    if work.is_symlink():
        raise NotOurs(f"{work} is a link, not a cache entry; nothing was removed")
    files = 0
    size = 0
    for parent, directories, names in os.walk(work, topdown=False):
        for name in names:
            path = Path(parent) / name
            if path.is_symlink():
                raise NotOurs(
                    f"{path} is a link. The cache holds files this code wrote and "
                    f"nothing else, so this is not ours to delete."
                )
            size += path.stat().st_size
            path.unlink()
            files += 1
        for name in directories:
            path = Path(parent) / name
            if path.is_symlink():
                raise NotOurs(
                    f"{path} is a link. Following one out of a throwaway tree is "
                    f"how the archive was destroyed; nothing further was removed."
                )
            path.rmdir()
    work.rmdir()
    return Removed(entries=[work.name], files=files, bytes=size)


def superseded(root: Path = REDERIVED) -> list[tuple[Path, str]]:
    """Every cache entry no run can serve, with the sentence that says why.

    Reading the cache rather than the archive: an entry whose capture has since
    been forgotten is still bytes on disk that nothing will ever serve, and
    keeping it because its label is gone would be keeping it forever.
    """
    if not root.is_dir():
        return []
    found = []
    for work in sorted(root.iterdir()):
        if not is_entry(work):
            continue
        why = stale(work)
        if why is not None:
            found.append((work, why))
    return found


def remove_superseded(root: Path = REDERIVED, progress: Progress = quiet) -> Removed:
    """Remove every cache entry no run can serve, naming each one as it goes.

    Removing is not re-deriving: it needs no bundle, costs no minutes, and
    rebuilds nothing. Nothing here is lost -- an entry that is removed is one
    the next run would have rebuilt anyway.
    """
    total = Removed(entries=[], files=0, bytes=0)
    for work, why in superseded(root):
        gone = remove_entry(work)
        progress(f"{work.name}: {why} -- {gone.render()}")
        total = total + gone
    return total


def stamp(work: Path, entry: VersionEntry) -> None:
    """Record beside the artefacts which code produced them.

    Written after the pipeline rather than before, so a run that dies part way
    through leaves the half-built directory unstamped and the next run rebuilds
    it rather than serving it.
    """
    (work / STAMP).write_text(
        json.dumps({**entry.to_json(), CODE: code_digest()}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

