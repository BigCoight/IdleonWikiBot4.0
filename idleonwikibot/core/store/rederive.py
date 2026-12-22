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
* **It never happens unasked, and it never happens silently.** The trigger is
  always a command that asked for a comparison -- there is no sweep, no eager
  rebuild of the archive and no background job -- and every run says which of
  the two questions its answer belongs to. A report that quietly changes what it
  means is how the defect above went unnoticed for a whole patch cycle. Printing
  the remedy instead of applying it is the other way to lose the same reader.

**Whether a capture needs re-deriving is asked of today's code, on both
counters, by :func:`behind`.** Not of the other side of the pair: two captures
written at format 12 compare equal to each other and are both old, so comparing
the sides answers a question nobody asked, and 1.20 against 1.20d was read three
ways in one afternoon because of it. An unstamped capture is behind, because
nobody knows what made it.

Re-deriving is not cheap -- it is the whole pipeline over 23.5 MB of JavaScript,
**144.2 s and ~124 MB per capture**, against **0.003 s** to serve one that has
already been built. So it is done once per capture per change of this code, and
:mod:`core.store.rederived_cache` is what a previous run left on disk and
whether this code can use it. This module is the half that decides to run the
pipeline; that one never does, which is what lets a web request ask it.
"""

from __future__ import annotations

import shutil
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

from idleonwikibot.core.export.run import PROBLEMS, export_all
from idleonwikibot.core.extract.runner import extract_bundle
from idleonwikibot.core.extract.source import BundleSource
from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import ArchivedVersion, MissingArtefact
from idleonwikibot.core.store.capture import collect
from idleonwikibot.core.store.entry import UNSTAMPED, Artefact, VersionEntry
from idleonwikibot.core.store.images import archived_pak
from idleonwikibot.core.store.kept_logic import KeptLogic
from idleonwikibot.core.store.rederived_build import BUILDING, beside, swap_in
from idleonwikibot.core.store.rederived_cache import (
    REDERIVED,
    Progress,
    complete,
    quiet,
    served,
    stale,
    stamp,
    stamped_as,
)
from idleonwikibot.core.store.rederived_follow import Heartbeat, follow
from idleonwikibot.core.store.release import format_version, renderer_version
from idleonwikibot.core.store.sweep import before_renumbering
from idleonwikibot.paths import CACHE_ROOT
from idleonwikibot.repos._core.version import Version

#: How long one re-derivation takes, in seconds. **Measured 2026-09-06** on
#: 1.20c at format 15: 144.2 s in total -- extracting 108.1, exporting 11.9,
#: deciphering 24.1 -- writing 124 MB. Serving the same build from the cache
#: afterwards is 0.003 s.
#:
#: It is here so a caller can say how long it will be before it starts, which
#: nothing else in this module can answer: the three stages are so unequal that
#: counting them fills a bar at a rate that has nothing to do with the wait.
#: An estimate, and named as one wherever it is shown.
SECONDS_PER_BUILD = 145


class CannotRederive(Exception):
    """A capture has no archived bundle, so nothing can be rebuilt from it."""


def behind(entry: VersionEntry) -> str | None:
    """Why this capture's artefacts are not what today's code writes, or ``None``.

    **Asked of today's counters, on both of them, and never of the other side of
    a pair.** Two captures written at format 12 compare equal to each other and
    are both old, so a check against the other side calls that pair current and
    re-derives nothing -- which is how 1.20 against 1.20d was read three ways in
    one afternoon. A pair already at the current format and renderer is not
    re-derived at all, which is what the counters are for.

    An unstamped capture is behind. Nobody knows what made it, and assuming it
    matches is the guess this exists to refuse.

    Returns:
        A sentence naming the capture, what wrote it and what this code writes,
        or ``None`` when both counters already agree.
    """
    moved = [
        (name, was, now)
        for name, was, now in (
            ("format", entry.format_version, format_version()),
            ("renderer", entry.renderer_version, renderer_version()),
        )
        if was != now
    ]
    if not moved:
        return None
    was_said = " and ".join(
        f"{name} {'unrecorded' if was == UNSTAMPED else was}" for name, was, _ in moved
    )
    now_said = " and ".join(f"{name} {now}" for name, _, now in moved)
    return f"{entry.label} was written at {was_said}, and this code writes {now_said}"


def needs_rederiving(versions: Iterable[ArchivedVersion]) -> str | None:
    """Why this comparison has to be re-derived, or ``None`` when it does not.

    One message about the pair rather than one per side, because the answer a
    reader needs is whether what they are about to read is about the game. Both
    sides are rebuilt whenever either is behind: one side rebuilt and one served
    as it was recorded is the unlike-for-unlike comparison this exists to end.
    """
    reasons = [why for one in versions if (why := behind(one.entry)) is not None]
    if not reasons:
        return None
    return (
        f"{'; '.join(reasons)} -- so both sides are re-derived from their "
        f"archived bundles, to compare the game rather than our own models"
    )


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
    progress: Progress = quiet,
    rebuild: bool = False,
) -> Rederived:
    """Rebuild one capture's four artefacts from its archived inputs.

    **The entry appears whole or not at all.** The pipeline builds into a
    sibling of the entry's name and the finished directory takes that name with
    a rename, so two runs over one capture -- a terminal ``changelog`` and the
    app, which is the ordinary case rather than a rare one -- produce one run's
    work rather than half of each. It costs both entries' space for as long as
    the swap takes, which is what the alternative buys nothing for.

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
    rebuilt = stamped_as(entry, work)
    if not rebuild and complete(work):
        superseded = stale(work)
        if superseded is None:
            progress(
                f"{entry.label}: already re-derived by format "
                f"{rebuilt.format_version}, renderer {rebuilt.renderer_version}, "
                f"reading the cache"
            )
            return Rederived(ArchivedVersion(rebuilt, work, archive), rebuilt=False)
        reason = superseded
    elif rebuild:
        reason = "rebuilding, as the run asked"
    elif work.is_dir():
        reason = "the cached re-derivation is missing artefacts"
    else:
        reason = "nothing is cached for this build"

    # **Before starting 145 seconds of work, ask whether it is already being
    # done.** A terminal `changelog` and the app share no lock -- the app's is
    # the app's alone -- so both extracting, exporting and deciphering one
    # bundle at once is the ordinary patch-day sequence rather than a rare one.
    # Following is never a refusal and never waits on a run that has stopped;
    # see `store.rederived_follow`.
    if not rebuild and follow(work, entry.label, progress):
        return Rederived(ArchivedVersion(rebuilt, work, archive), rebuilt=False)

    progress(f"{entry.label}: {reason}, rebuilding")
    building = beside(work, BUILDING)
    with Heartbeat(building) as beat:

        def said(step: str) -> None:
            beat.say(step)
            progress(step)

        _run_pipeline(archive, entry, building, said)
    stamp(building, rebuilt)
    gone = swap_in(building, work)
    replaced = f", {gone.render()} of the entry it replaced" if gone.files else ""
    progress(f"{entry.label}: moved into place{replaced}")
    return Rederived(ArchivedVersion(rebuilt, work, archive), rebuilt=True)


def take_live(archive: Archive, entry: VersionEntry, sections_root: Path, exported_root: Path, root: Path = REDERIVED) -> bool:
    """Make a build's own live folders its re-derivation, where nothing served is cached; whether it did.

    An update has just run every step a re-derivation runs, over the same archived bundle with this code: its
    folders hold what deriving the build again would write. Only the caller can say so, so only an update's
    comparison asks this, once the steps it reads are finished.
    """
    work = root / entry.short_hash
    if served(work) or not archive.has_bundle(entry.sha256):
        return False
    building = beside(work, BUILDING)
    with Heartbeat(building):
        shutil.copytree(sections_root / entry.label, building / "sections" / entry.short_hash)
        collect(
            entry.label, {"sections": sections_root / entry.label, "exported": exported_root / entry.label},
            exported_root, building,
        )
        # The one file of the export a comparison reads as it stands (what no repository could read).
        problems = building / "exported" / entry.short_hash / PROBLEMS
        problems.parent.mkdir(parents=True)
        shutil.copyfile(exported_root / entry.label / PROBLEMS, problems)
    stamp(building, stamped_as(entry, work))
    swap_in(building, work)
    return True


def _run_pipeline(
    archive: Archive, entry: VersionEntry, into: Path, progress: Progress
) -> None:
    """Extract, export and decipher the archived bundle into ``into``.

    **``into`` is where this run builds, which is never where the entry lives.**
    The caller renames the finished directory into place; writing to the entry
    itself would put a second run's files under the first run's stamp, and
    nothing downstream can see that it happened.

    The version directory is named by short hash rather than by label, for the
    same reason the archive's is: a label can change, and a cache keyed on
    something changeable goes stale in a way nobody notices.
    """
    name = entry.short_hash
    sections_root = into / "sections"
    exported_root = into / "exported"
    source = BundleSource(
        data=archive.read_bundle(entry.sha256),
        origin=str(archive.bundle_path(entry.sha256)),
        sha256=entry.sha256,
        build_id=entry.steam_build,
    )
    pak = archived_pak(archive, entry)

    progress(f"{entry.label}: extracting the archived bundle")
    extract_bundle(source, name, sections_root, pak=pak, workers=0)

    progress(f"{entry.label}: exporting")
    export_all(
        Version(name, sections_root),
        exported_root / name,
        workers=0,
        cache=CACHE_ROOT / "export",
        # A build from before the renumbering is years older than the
        # repositories: one that raises there is recorded (and held by the
        # changelog), as `export` does for such a build.
        tolerant=before_renumbering(entry.label),
    )

    progress(f"{entry.label}: deciphering logic")
    KeptLogic(
        name, source.data, sections_root / name, lambda: Decipherer(name, source.data, sections_root)
    ).rules(exported_root / name / "logic")

    into.mkdir(parents=True, exist_ok=True)
    collect(
        name,
        {"sections": sections_root / name, "exported": exported_root / name},
        exported_root,
        into,
    )


def rederive_pair(
    archive: Archive,
    versions: tuple[ArchivedVersion, ArchivedVersion],
    root: Path = REDERIVED,
    progress: Progress = quiet,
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
    # Each side from its own archive: the pair across the renumbering takes its
    # older side from ``archive-old/``.
    for one in versions:
        if (reason := why_not(one.archive or archive, [one])) is not None:
            raise CannotRederive(reason)
    return (
        rederive(versions[0].archive or archive, versions[0].entry, root, progress, rebuild).version,
        rederive(versions[1].archive or archive, versions[1].entry, root, progress, rebuild).version,
    )


def holding(archive: Archive, version: ArchivedVersion, artefact: Artefact) -> ArchivedVersion:
    """The version that holds one artefact: the capture if it holds it, its re-derivation from the bundle if not.

    This is the extract-on-demand path in its smallest form: a capture that is
    missing an artefact but kept its inputs can still answer, and one that kept
    neither says so through the existing :class:`MissingArtefact` message, which
    names the command that writes it.
    """
    if version.holds(artefact):
        return version
    if not archive.has_bundle(version.entry.sha256):
        raise MissingArtefact(
            f"{version.label} has no {artefact.filename} and no archived bundle to "
            f"rebuild one from, so {artefact.describes} cannot be compared.\n"
            f"It is written by:\n    {artefact.produced_by(version.label)}"
        )
    return rederive(archive, version.entry).version
