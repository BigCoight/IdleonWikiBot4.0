"""What ``--version`` means, in the one place every command asks.

One spelling can carry three different meanings: an archive label to ``images``
and ``sprites``, a directory under ``generated/sections/`` to ``export`` and
``validate``, and a label for the annotator's overrides to ``extract`` and
``logic``, which then read whatever bundle Steam happens to have on disk. The
third writes one build's rules into another build's directory, in the one
directory nothing can regenerate.

So it means one thing: **the build the archive calls that**.
This module is where that resolution happens, and it is deliberately the only
place, because a second answer to "which build is 1.19" is how the first answer
stops binding.

## Two things a command can want, and they are not the same

A command wants either the build's **bundle** -- `extract`, `logic` -- or the
build's **extracted sections** -- `export`, `validate`, `sections`. The archive
holds every bundle and every capture's four derived artefacts. It does **not**
hold raw sections: `generated/sections/<v>/` is regenerable, so a capture never
kept it.

That is why :func:`bundle_for` and :func:`sections_for` are separate functions
rather than one. `bundle_for` can always deliver, from the archive, for all 49
captures. `sections_for` cannot, and where it can rebuild what is missing or
outdated it does -- announced first, in the bordered block below, never behind a
progress bar claiming to be doing something else. Where it cannot, it names the
command that would.

## Bare means the newest capture, and the command says which

Rule 4. Newest by **build order**, not capture order: 48 builds were recovered
and re-captured in one afternoon, so the register runs `1.20b, 1.20, 1.20a,
1.19b ... 1.00` and "the last one" in capture order is `1.00`. `versions.toml`
is written oldest first and `record` appends, so its file order is the build
order -- `Archive.in_build_order` reads it.

## An unknown label warns; it does not refuse

Rule 2, and the warning has to be one somebody sees. :func:`Resolution.report`
prints the ordinary case as one quiet line and the fallback as a bordered block,
because a warning that scrolls past is not a warning -- replacing a refusal with
a line nobody reads is strictly worse than leaving the refusal alone.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path

from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.extract.runner import MANIFEST, extract_bundle
from idleonwikibot.core.extract.source import BundleSource, load_bundle
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import ArchivedVersion, MissingArtefact
from idleonwikibot.core.store.release import format_version
from idleonwikibot.core.store.sweep import before_renumbering
from idleonwikibot.paths import ARCHIVE_ROOT, OLD_ARCHIVE_ROOT

#: How wide the unmissable warning block is drawn. Narrow enough to survive a
#: small terminal, wide enough that it cannot be mistaken for ordinary output.
RULE = 74


class NotExtracted(Exception):
    """The sections are not there and nothing archived can rebuild them.

    Carries the command that would produce them. Narrower than it was: a build
    whose bundle *is* archived is now re-extracted rather than refused, so what
    reaches here is the case where the answer is "that build is gone" rather
    than "run one command".
    """


def add_version(
    parser: argparse.ArgumentParser,
    required: bool = False,
    help: str | None = None,
) -> None:
    """Add ``--version``, spelled and documented the same way everywhere.

    Args:
        required: True only where there is no sensible newest-capture default.
        help: Overrides the standard text for a command where ``--version``
            genuinely means something else. `archive capture` is the only one.
    """
    parser.add_argument(
        "--version",
        required=required,
        help=help
        or (
            "Which build, by the name the archive gives it, e.g. 1.19. Omit to "
            "use the newest capture. A name the archive does not hold warns and "
            "falls back to the installed build."
        ),
    )


@dataclass(frozen=True, slots=True)
class Resolution:
    """Which build a command resolved to, and how it got there.

    The `how` is not decoration. A reader who cannot tell an archived bundle
    from the installed one cannot tell this project's own model changes from
    the game's.
    """

    #: The label this run is operating under.
    label: str
    #: The bundle actually read, when one was.
    source: BundleSource | None = None
    #: The capture it came from, when it came from the archive.
    version: ArchivedVersion | None = None
    #: Set when the label named nothing in the archive and the installed build
    #: was used instead. The message is printed as a block, not a line.
    fell_back: str = ""
    #: Set when no ``--version`` was given and the newest capture was chosen.
    defaulted: bool = False

    def report(self) -> None:
        """Say what was read, before anything is done with it.

        Every `--version` command prints this, which is the whole of Rule 2's
        second half: a command that reads a different build from the one you
        named must say so at the moment it does it, not in a summary afterwards.
        """
        if self.defaulted:
            print(f"no --version given; using the newest capture: {self.label}")
        if self.fell_back:
            warn(self.fell_back)
        if self.source is not None:
            print(f"reading {self.source.origin}  ({self.source.short_hash})")


def warn(message: str) -> None:
    """Print a warning nobody can scroll past without seeing it.

    A bordered block on stderr, because the alternative -- one more line in a
    command that prints two hundred -- is the failure mode Rule 2 was warned
    about by name. `sys.stderr` as well as the border, so it survives a run
    whose stdout is piped somewhere.
    """
    print("!" * RULE, file=sys.stderr)
    for line in message.splitlines():
        print(f"! {line}", file=sys.stderr)
    print("!" * RULE, file=sys.stderr)


def newest(archive: Archive) -> ArchivedVersion:
    """The newest capture in **build** order.

    Raises:
        MissingArtefact: If the archive holds nothing at all. Phrased as the
            absence it is, and naming the command that fills it.
    """
    entries = archive.in_build_order()
    if not entries:
        raise MissingArtefact(
            "The archive holds no captures, so there is no newest one to use.\n"
            "Capture the installed build with:\n"
            "    python -m idleonwikibot update"
        )
    return archive.open(entries[-1])


def archive_for(archive: Archive, label: str, old: Archive | None = None) -> Archive:
    """Which archive a label is looked up in.

    A label only a build from before the renumbering carries -- `O1.81`,
    `2021-04-02` -- is looked up in `old` alone, and every other label in
    `archive` alone; neither falls back to the other. `old` defaults to
    `archive-old/` when `archive` is the project's own archive. A scratch
    archive has no old counterpart unless one is given, and is then the only
    archive asked.
    """
    if not before_renumbering(label):
        return archive
    if old is not None:
        return old
    if archive.root == ARCHIVE_ROOT:
        return Archive(OLD_ARCHIVE_ROOT)
    return archive


def resolve(
    archive: Archive, label: str | None, old: Archive | None = None
) -> tuple[ArchivedVersion | None, Resolution]:
    """Turn a ``--version`` into a capture, or into a stated fallback.

    Returns the capture and a :class:`Resolution` that has not read anything
    yet, so a command wanting only the label pays nothing for a bundle. The
    capture's own ``archive`` is the one it was found in, which for an
    old-series label is `old` (see :func:`archive_for`).

    Raises:
        MissingArtefact: If no label was given and the archive is empty.
    """
    if label is None:
        found = newest(archive)
        return found, Resolution(label=found.label, version=found, defaulted=True)
    archive = archive_for(archive, label, old)
    try:
        found = archive.by_label(label)
    except KeyError:
        known = ", ".join(e.label for e in archive.in_build_order()) or "nothing"
        return None, Resolution(
            label=label,
            fell_back=(
                f"{archive.root} holds no capture called {label!r}, so nothing "
                f"archived can be read for it.\n"
                f"Falling back to whatever build Steam has installed, which may "
                f"be a different one.\n"
                f"The archive holds: {known}"
            ),
        )
    return found, Resolution(label=found.label, version=found)


def bundle_for(
    archive: Archive,
    label: str | None,
    explicit: Path | None = None,
    game_dir: Path | None = None,
    old: Archive | None = None,
) -> Resolution:
    """The bundle a command should parse, and the story of where it came from.

    Three routes, in the order they win:

    1. ``--bundle`` names a file. Always exact, always available, and the escape
       hatch for a build the archive never saw.
    2. ``--version`` names a capture, **or nothing does**. Its archived ``N.js``
       is read -- all 49 captures have one -- so the rules written out belong to
       the build named. With no label that is the newest capture, which is Rule
       4 and what the other five commands already do.
    3. A label the archive does not hold. The installed build, with the fallback
       said out loud.

    **Route 2 is taken when no label is given, and skipping it is the trap.**
    Bare ``logic`` then reads whatever Steam has installed, names the build by
    its bundle hash, and looks for ``generated/sections/<hash>`` -- which nothing
    writes. The error that follows suggests ``extract --version <hash>``, which
    would create that directory and make the mess permanent.

    Raises:
        GameNotFound: If route 3 is taken and there is no Steam install.
        MissingArtefact: If the archive holds no captures at all, or a capture is
            somehow missing its own bundle.
    """
    if explicit is not None:
        source = load_bundle(explicit, game_dir)
        return Resolution(label=label or "", source=source)

    found, resolution = resolve(archive, label, old)
    if found is not None:
        data = _held_in(found, archive).read_bundle(found.entry.sha256)
        source = BundleSource(
            data=data,
            origin=f"the archived bundle for {found.label}",
            sha256=found.entry.sha256,
            build_id=found.entry.steam_build,
        )
        return Resolution(
            label=found.label,
            source=source,
            version=found,
            defaulted=resolution.defaulted,
        )

    installed = load_bundle(None, game_dir)
    return Resolution(
        label=label or "",
        source=installed,
        fell_back=resolution.fell_back,
    )


def _held_in(found: ArchivedVersion, asked: Archive) -> Archive:
    """The archive a capture came out of, which is not always the one asked."""
    return found.archive if found.archive is not None else asked


def _outdated(directory: Path) -> str | None:
    """How a directory of sections is behind, or None when it is not.

    Read from the manifest the extraction writes beside its output, and asked of
    the **format version** -- the counter this project already keeps for exactly
    this question, bumped by the worker whose change moves the shape of what the
    pipeline puts out.

    A directory with no manifest, or one recording no version, is **unknown
    rather than current**: assuming otherwise costs a reader a wrong number,
    where assuming this way costs one extraction.
    """
    manifest = directory / MANIFEST
    if not generated_files.exists(manifest):
        return "records no format version, so nothing here can say what shape it is"
    try:
        found = json.loads(generated_files.read_bytes(manifest))
    except (OSError, json.JSONDecodeError):
        return "has a manifest that cannot be read"
    was, now = found.get("format_version"), format_version()
    if was == now:
        return None
    return f"was extracted at format {was or '(unrecorded)'} and this is format {now}"


def _extract_again(archive: Archive, found: ArchivedVersion, directory: Path) -> None:
    """Rebuild one directory of sections from the capture's archived bundle.

    The pak is passed where the archive has one: without it the numbered assets
    lose their names, and a rebuild that quietly drops them would be a second,
    subtler version of the staleness this exists to end.
    """
    entry = found.entry
    source = BundleSource(
        data=archive.read_bundle(entry.sha256),
        origin=f"the archived bundle for {found.label}",
        sha256=entry.sha256,
        build_id=entry.steam_build,
    )
    pak_path = archive.pak_path(entry.sha256)
    pak = Pak(data=pak_path.read_bytes(), origin=str(pak_path)) if pak_path.is_file() else None
    extract_bundle(source, directory.name, directory.parent, pak=pak)


def sections_for(
    archive: Archive, label: str | None, sections_root: Path, old: Archive | None = None
) -> tuple[Path, Resolution]:
    """Which extracted directory a command should read, and how it was chosen.

    The archive resolves the *name* -- so a typo is caught and a bare command
    gets the newest capture -- but the *input* is still
    ``generated/sections/<label>/``, because raw sections are the one thing a
    capture does not hold.

    **A build is always read at the shape today's code gives it.** A directory
    extracted by different extracting code is rebuilt here before it is handed
    over, because the alternative is what actually happened: a branch that had
    changed a model published a patch note about the game from artefacts made
    before the change, three times in one afternoon, each time with a line
    saying it had read the cache.

    That reverses this function's older rule -- *a run that quietly does a
    different job first is a progress bar lying by omission* -- and keeps the
    half of it that was right. Nothing here is quiet: the rebuild is announced
    in the same block a fallback is announced in, before it starts, saying what
    made the directory and what is being run instead.

    Raises:
        NotExtracted: If the directory is not there and **nothing archived can
            rebuild it**, which is the difference between "this takes a minute"
            and "that build is gone".
        MissingArtefact: If no label was given and the archive is empty.
    """
    found, resolution = resolve(archive, label, old)
    if found is not None:
        archive = _held_in(found, archive)
    directory = sections_root / resolution.label
    held = generated_files.place(directory)
    if held.is_dir():
        if (stale := _outdated(held)) is None:
            return held, resolution
        if found is None or not archive.has_bundle(found.entry.sha256):
            # Nothing to rebuild from, so the old shape is all there is. Said
            # out loud rather than raised: refusing would leave a reader with
            # nothing where they could have had something, clearly labelled.
            warn(
                f"{held} {stale}, and no archived bundle can rebuild it, "
                f"so it is being read as it stands."
            )
            return held, resolution
        warn(
            f"{held} {stale}.\n"
            f"Re-extracting it from the archived bundle first, so this run "
            f"reads the build at the shape today's code gives it."
        )
        _extract_again(archive, found, directory)
        return directory, resolution

    if found is not None and archive.has_bundle(found.entry.sha256):
        raise NotExtracted(
            f"{resolution.label} is captured ({found.entry.short_hash}) but not "
            f"extracted: {directory} is not there.\n"
            f"Its bundle is archived, so one command rebuilds it:\n"
            f"    python -m idleonwikibot extract --version {resolution.label}"
        )
    raise NotExtracted(
        f"No extracted sections at {directory}.\n"
        f"Extract the build first:\n"
        f"    python -m idleonwikibot extract --version {resolution.label}"
    )


__all__ = [
    "NotExtracted",
    "Resolution",
    "add_version",
    "archive_for",
    "bundle_for",
    "newest",
    "resolve",
    "sections_for",
    "warn",
]
