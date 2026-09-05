"""Rebuild an old capture's artefacts from its archived bundle, with today's code.

An archived artefact is what this code produced *at the time*, and it is never
rewritten. That is the honest arrangement and it has one cost: when the models
change, an old capture goes stale against a new one and the diff reports the
model change as the game's. It is not hypothetical -- a field added to the card
model after a capture was archived makes the comparison come back ``CardRepo: +1
~272`` with ``category: null -> Blunder Hills``, where the game changed one card.

The answer is re-derivation, not rewriting: run the pipeline again over the
archived bundle and pak, into a cache **outside** ``archive/``, and compare that.
The archive keeps its record of what was seen; the reader gets an answer about
the game.

Two things this deliberately does not do:

* **It never writes into ``archive/``.** The one directory with no second copy
  holds nothing that can be regenerated.
* **It never happens silently.** It used to never happen unasked either, on the
  reasoning that a report which quietly changes what it means is how the defect
  above went unnoticed for a whole patch cycle. The half of that which was right
  is the *quietly*: `wiki-changes` now re-derives every run, and says so, every
  run. The half that was wrong made an unasked-for comparison the default one,
  and two captures inside a single release -- 1.20 and 1.20d, both at format
  12 -- were compared as each recorded itself, by code months apart.

Re-deriving is not cheap -- it is the whole pipeline over 23.5 MB of JavaScript --
so the result is cached under its bundle hash. **The hash is not the whole key.**
The bundle decides what went into the pipeline and the code decides what came
out, so an entry is served only while what is recorded beside it is what this
code is: the format and renderer versions, and -- because both of those are
assigned at merge and cannot see a model that changed today -- a fingerprint of
the deriving source itself, from `core.derivation`. An entry recording none of
them is not this code's until something says it is: serving it puts an older
renderer's text back into the one comparison that exists to keep it out, and
says ``already re-derived`` while doing it.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from idleonwikibot.core.derivation import deriving
from idleonwikibot.core.export.run import export_all
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.extract.runner import extract_bundle
from idleonwikibot.core.extract.source import BundleSource
from idleonwikibot.core.logic.markdown import write_all
from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.store.archive import Archive, ArchivedVersion, MissingArtefact
from idleonwikibot.core.store.blobs import CACHE_ROOT
from idleonwikibot.core.store.capture import collect
from idleonwikibot.core.store.entry import Artefact, VersionEntry
from idleonwikibot.core.store.release import format_version, renderer_version
from idleonwikibot.repos.version import Version

#: Where re-derived artefacts live. Outside ``archive/`` on purpose.
REDERIVED = CACHE_ROOT / "rederived"

#: Written beside a cached re-derivation, recording the entry the run stamped.
#: Named so that no artefact can ever take the name.
STAMP = "rederived-by.json"

#: Called with one line of progress. Re-deriving takes minutes.
Progress = Callable[[str], None]


def _quiet(_: str) -> None:
    return None


class CannotRederive(Exception):
    """A capture has no archived bundle, so nothing can be rebuilt from it."""


@dataclass(frozen=True)
class Rederived:
    """One capture as today's code would have produced it."""

    version: ArchivedVersion
    #: True if the pipeline ran; False if the cache already held it.
    rebuilt: bool

    @property
    def label(self) -> str:
        return self.version.label


def why_not(archive: Archive, versions: list[ArchivedVersion]) -> str | None:
    """The reason a pair cannot be re-derived, or ``None`` if it can.

    Written as one message about the pair rather than two about the sides,
    because the answer a reader needs is whether the comparison can be made --
    and half a re-derivation is worse than none, since it would compare today's
    code on one side against 2026's on the other while claiming to have fixed
    exactly that.
    """
    lacking = [v.label for v in versions if not archive.has_bundle(v.entry.sha256)]
    if not lacking:
        return None
    return (
        f"{' and '.join(lacking)} has no archived bundle, so it cannot be "
        f"re-derived -- Steam overwrites N.js in place and an old build cannot be "
        f"fetched again. Re-deriving only the other side would compare today's "
        f"code against the old code and claim to have fixed that, so neither was "
        f"re-derived."
    )


def rederive(
    archive: Archive,
    entry: VersionEntry,
    root: Path = REDERIVED,
    progress: Progress = _quiet,
    rebuild: bool = False,
) -> Rederived:
    """Rebuild one capture's four artefacts from its archived inputs.

    Args:
        archive: The archive holding the bundle and pak.
        entry: Which capture.
        root: Where the rebuilt artefacts are cached.
        progress: Called with each step as it starts.
        rebuild: Ignore whatever is cached and run the pipeline.

            **The version numbers cannot see a model that changed today.**
            :func:`_stale` compares the format and renderer versions, and both
            are assigned at merge -- so every re-derivation taken on a branch
            that has changed a model is served from a cache built before that
            change, silently and with a line saying it read the cache. That put
            25 pages of `Changelog/1.20` on the wiki carrying the data this task
            had already fixed, including the 173 companions it had shown were 4.

    Raises:
        CannotRederive: If no bundle was archived for this build.
    """
    if not archive.has_bundle(entry.sha256):
        raise CannotRederive(
            f"No bundle archived for {entry.label} ({entry.short_hash}), so there "
            f"is nothing to rebuild from. Steam overwrites N.js in place, so a "
            f"build whose bundle was not archived on the day is gone."
        )

    work = root / entry.short_hash
    rebuilt = VersionEntry(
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
    if rebuild:
        progress(f"{entry.label}: rebuilding, as the run asked")
    elif all((work / one.filename).is_file() for one in Artefact):
        if (stale := _stale(work, rebuilt)) is None:
            progress(
                f"{entry.label}: already re-derived by format "
                f"{rebuilt.format_version}, renderer {rebuilt.renderer_version}, "
                f"reading the cache"
            )
            return Rederived(ArchivedVersion(rebuilt, work, archive), rebuilt=False)
        progress(f"{entry.label}: {stale} -- rebuilding")

    _run_pipeline(archive, entry, work, progress)
    _stamp(work, rebuilt)
    return Rederived(ArchivedVersion(rebuilt, work, archive), rebuilt=True)


def _stale(work: Path, wanted: VersionEntry) -> str | None:
    """Why the cached re-derivation cannot be served, or ``None`` when it can.

    The four files are what *some* run of this pipeline produced, and which run
    is the whole question. A renderer bump changes how every rule is written, so
    serving the older text reports our own rewriting as the game's -- the
    distortion re-derivation exists to remove, reintroduced inside it.

    **An entry that records nothing is stale**, and that is the tempting wrong
    answer: assuming an entry already on disk was made by this code costs a
    reader a wrong number, where assuming it was not costs one rebuild.

    Args:
        work: The cache directory holding the four artefacts.
        wanted: The entry this run would stamp, carrying the two counters that
            have to match.

    Returns:
        A sentence naming what made it and what this is, or ``None`` when both
        counters agree.
    """
    stamp = work / STAMP
    if not stamp.is_file():
        return (
            "the cached re-derivation does not record what made it, so nothing "
            "here can say it was this code"
        )
    found = json.loads(stamp.read_text(encoding="utf-8"))
    was = VersionEntry.from_json(found)
    moved = [
        (name, before, now)
        for name, before, now in (
            ("format", was.format_version, wanted.format_version),
            ("renderer", was.renderer_version, wanted.renderer_version),
        )
        if before != now
    ]
    if moved:
        # Asked first, because where a counter has moved it is the more
        # informative answer: a renderer bump names what changed about the text,
        # where a fingerprint only says that something did.
        made = " and ".join(f"{name} {before}" for name, before, _ in moved)
        current = " and ".join(f"{name} {now}" for name, _, now in moved)
        return f"the cached re-derivation was made by {made}, and this is {current}"
    # And the fingerprint second, because it is the one that can answer on a
    # branch, where both counters are whatever `main` last assigned.
    now = deriving()
    if found.get(DERIVATION) != now:
        return (
            f"the cached re-derivation was made by deriving code "
            f"{found.get(DERIVATION) or '(unrecorded)'}, and this is {now}"
        )
    return None


#: The key in the stamp holding :func:`derivation_fingerprint`.
DERIVATION = "derivedBy"

def _stamp(work: Path, entry: VersionEntry) -> None:
    """Record beside the artefacts which code produced them.

    Written after the pipeline rather than before, so a run that dies part way
    through leaves the half-built directory unstamped and the next run rebuilds
    it rather than serving it.
    """
    recorded = {**entry.to_json(), DERIVATION: deriving()}
    (work / STAMP).write_text(
        json.dumps(recorded, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def _run_pipeline(
    archive: Archive, entry: VersionEntry, work: Path, progress: Progress
) -> None:
    """Extract, export and decipher the archived bundle into ``work``.

    The version directory is named by short hash rather than by label, for the
    same reason the archive's is: a label can change, and a cache keyed on
    something changeable goes stale in a way nobody notices.
    """
    name = entry.short_hash
    sections_root = work / "sections"
    exported_root = work / "exported"
    source = BundleSource(
        data=archive.read_bundle(entry.sha256),
        origin=str(archive.bundle_path(entry.sha256)),
        sha256=entry.sha256,
        build_id=entry.steam_build,
    )
    pak = _archived_pak(archive, entry)

    progress(f"{entry.label}: extracting the archived bundle")
    extract_bundle(source, name, sections_root, pak=pak)

    progress(f"{entry.label}: exporting")
    export_all(Version(name, sections_root), exported_root / name)

    progress(f"{entry.label}: deciphering logic")
    write_all(
        name,
        exported_root / name / "logic",
        Decipherer(name, source.data, sections_root),
    )

    work.mkdir(parents=True, exist_ok=True)
    collect(
        name,
        {"sections": sections_root / name, "exported": exported_root / name},
        exported_root,
        work,
    )


def _archived_pak(archive: Archive, entry: VersionEntry) -> Pak | None:
    """The build's own pak, if it was archived.

    Its absence costs the numbered asset names and every content hash, so a
    re-derivation without one produces an ``assets.json`` that cannot be compared
    for redrawn art. That is a smaller loss than refusing to re-derive the data,
    which is what the exercise is usually for, so it is a gap rather than an error.
    """
    path = archive.pak_path(entry.sha256)
    return Pak(data=path.read_bytes(), origin=str(path)) if path.is_file() else None


def rederive_pair(
    archive: Archive,
    versions: tuple[ArchivedVersion, ArchivedVersion],
    root: Path = REDERIVED,
    progress: Progress = _quiet,
    rebuild: bool = False,
) -> tuple[ArchivedVersion, ArchivedVersion]:
    """Rebuild both sides of a comparison, or neither.

    Args:
        rebuild: Ignore the cache on **both** sides. Both or neither here too:
            one side rebuilt and one served from a cache built by older models
            is the unlike-for-unlike comparison re-derivation exists to end.

    Raises:
        CannotRederive: If either side has no archived bundle. Both or neither:
            a half-re-derived comparison answers no question at all.
    """
    if (reason := why_not(archive, list(versions))) is not None:
        raise CannotRederive(reason)
    return (
        rederive(archive, versions[0].entry, root, progress, rebuild).version,
        rederive(archive, versions[1].entry, root, progress, rebuild).version,
    )


def read_or_rederive(
    archive: Archive, version: ArchivedVersion, artefact: Artefact
) -> object:
    """One artefact, from the capture if it holds it and from the bundle if not.

    This is the extract-on-demand path in its smallest form: a capture that is
    missing an artefact but kept its inputs can still answer, and one that kept
    neither says so through the existing :class:`MissingArtefact` message, which
    names the command that writes it.
    """
    if version.holds(artefact):
        return version.read(artefact)
    if not archive.has_bundle(version.entry.sha256):
        raise MissingArtefact(
            f"{version.label} has no {artefact.filename} and no archived bundle to "
            f"rebuild one from, so {artefact.describes} cannot be compared.\n"
            f"It is written by:\n    {artefact.produced_by(version.label)}"
        )
    return rederive(archive, version.entry).version.read(artefact)
