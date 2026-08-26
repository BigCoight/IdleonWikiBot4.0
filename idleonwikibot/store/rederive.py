"""Rebuild an old capture's artefacts from its archived bundle, with today's code.

An archived artefact is what our code produced *at the time*, and it is never
rewritten (decision 90). That is the honest arrangement, and it has one cost: when
our own models change, an old capture goes stale against a new one and the diff
reports our change as the game's. Measured, that is not hypothetical -- 1.19 to
1.20 came back ``CardRepo: +1 ~272`` with ``category: null -> Blunder Hills``,
because Task 09 added the field after 1.19 was archived. The game changed one card.

The fix is re-derivation, not rewriting: run the pipeline again over the archived
bundle and pak, into a cache **outside** ``archive/``, and compare that. The
archive keeps its record of what we saw; the reader gets an answer about the game.

Two things this deliberately does not do:

* **It never fires by itself.** A report that silently changes what it means is
  how the defect above went unnoticed for a whole patch cycle. Re-derivation is
  asked for, and the report says it happened.
* **It never writes into ``archive/``.** Regenerable bytes in the one directory
  with no second copy is exactly what decision 50 avoided.

Re-deriving is not cheap -- it is the whole pipeline over 23.5 MB of JavaScript --
so the result is cached under its bundle hash and the second run is a directory
listing.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from idleonwikibot.export.run import export_all
from idleonwikibot.extract.pak import Pak
from idleonwikibot.extract.runner import extract_bundle
from idleonwikibot.extract.source import BundleSource
from idleonwikibot.logic.markdown import write_all
from idleonwikibot.logic.report import Decipherer
from idleonwikibot.repos.version import Version
from idleonwikibot.store.archive import Archive, ArchivedVersion, MissingArtefact
from idleonwikibot.store.blobs import CACHE_ROOT
from idleonwikibot.store.capture import collect
from idleonwikibot.store.entry import Artefact, VersionEntry
from idleonwikibot.store.release import format_version

#: Where re-derived artefacts live. Outside ``archive/`` on purpose.
REDERIVED = CACHE_ROOT / "rederived"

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


def can_rederive(archive: Archive, entry: VersionEntry) -> bool:
    """Whether this capture kept the bundle it would have to be rebuilt from."""
    return archive.has_bundle(entry.sha256)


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
) -> Rederived:
    """Rebuild one capture's four artefacts from its archived inputs.

    Args:
        archive: The archive holding the bundle and pak.
        entry: Which capture.
        root: Where the rebuilt artefacts are cached.
        progress: Called with each step as it starts.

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
    if all((work / one.filename).is_file() for one in Artefact):
        progress(f"{entry.label}: already re-derived, reading the cache")
        return Rederived(ArchivedVersion(rebuilt, work, archive), rebuilt=False)

    _run_pipeline(archive, entry, work, progress)
    return Rederived(ArchivedVersion(rebuilt, work, archive), rebuilt=True)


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
) -> tuple[ArchivedVersion, ArchivedVersion]:
    """Rebuild both sides of a comparison, or neither.

    Raises:
        CannotRederive: If either side has no archived bundle. Both or neither:
            a half-re-derived comparison answers no question at all.
    """
    if (reason := why_not(archive, list(versions))) is not None:
        raise CannotRederive(reason)
    return (
        rederive(archive, versions[0].entry, root, progress).version,
        rederive(archive, versions[1].entry, root, progress).version,
    )


def missing_inputs(archive: Archive, entry: VersionEntry) -> str | None:
    """What a capture would need before it could be re-derived, for `archive list`."""
    if archive.has_bundle(entry.sha256):
        return None
    return "no bundle"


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
