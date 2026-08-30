"""What ``--version`` means, in the one place every command asks.

``--version`` used to be spelled one way and mean three different things: an
archive label to ``images`` and ``sprites``, a directory under
``generated/sections/`` to ``export`` and ``validate``, and a label for the
annotator's overrides to ``extract`` and ``logic`` -- which read whatever bundle
Steam happened to have on disk. The third of those wrote one build's rules into
another build's directory once, and that is decision 90's shape in the one
directory nothing can regenerate.

So it means one thing now (decision 172): **the build the archive calls that**.
This module is where that resolution happens, and it is deliberately the only
place, because a second answer to "which build is 1.19" is how the first defect
came back.

## Two things a command can want, and they are not the same

A command wants either the build's **bundle** -- `extract`, `logic` -- or the
build's **extracted sections** -- `export`, `validate`, `sections`. The archive
holds every bundle and every capture's four derived artefacts. It does **not**
hold raw sections: `generated/sections/<v>/` is regenerable, so a capture never
kept it.

That is why :func:`bundle_for` and :func:`sections_for` are separate functions
rather than one. `bundle_for` can always deliver, from the archive, for all 49
captures. `sections_for` cannot, and it says exactly which command rebuilds what
is missing rather than silently spending minutes re-extracting behind a progress
bar that claims to be doing something else (decision 176).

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
import sys
from dataclasses import dataclass
from pathlib import Path

from idleonwikibot.core.extract.source import BundleSource, load_bundle
from idleonwikibot.core.store.archive import Archive, ArchivedVersion, MissingArtefact

#: How wide the unmissable warning block is drawn. Narrow enough to survive a
#: small terminal, wide enough that it cannot be mistaken for ordinary output.
RULE = 74


class NotExtracted(Exception):
    """The build is captured, but its sections were never extracted or were deleted.

    Carries the command that rebuilds them. Raised rather than worked around:
    re-extracting silently would turn a one-second failure into a several-minute
    success at a moment nobody asked for it.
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
    from the installed one cannot tell our own model changes from the game's,
    which is the mistake decision 90 came from.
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


def resolve(archive: Archive, label: str | None) -> tuple[ArchivedVersion | None, Resolution]:
    """Turn a ``--version`` into a capture, or into a stated fallback.

    Returns the capture and a :class:`Resolution` that has not read anything
    yet, so a command wanting only the label pays nothing for a bundle.

    Raises:
        MissingArtefact: If no label was given and the archive is empty.
    """
    if label is None:
        found = newest(archive)
        return found, Resolution(label=found.label, version=found, defaulted=True)
    try:
        found = archive.by_label(label)
    except KeyError:
        known = ", ".join(e.label for e in archive.in_build_order()) or "nothing"
        return None, Resolution(
            label=label,
            fell_back=(
                f"The archive holds no capture called {label!r}, so nothing "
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

    **Route 2 used to be skipped entirely when no label was given**, so bare
    ``logic`` read whatever Steam had installed, named the build by its bundle
    hash, and then looked for ``generated/sections/<hash>`` -- which nothing
    writes. Its error then suggested ``extract --version <hash>``, which would
    have created that directory and made the mess permanent.

    Raises:
        GameNotFound: If route 3 is taken and there is no Steam install.
        MissingArtefact: If the archive holds no captures at all, or a capture is
            somehow missing its own bundle.
    """
    if explicit is not None:
        source = load_bundle(explicit, game_dir)
        return Resolution(label=label or "", source=source)

    found, resolution = resolve(archive, label)
    if found is not None:
        data = archive.read_bundle(found.entry.sha256)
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


def sections_for(
    archive: Archive, label: str | None, sections_root: Path
) -> tuple[Path, Resolution]:
    """Which extracted directory a command should read, and how it was chosen.

    The archive resolves the *name* -- so a typo is caught and a bare command
    gets the newest capture -- but the *input* is still
    ``generated/sections/<label>/``, because raw sections are the one thing a
    capture does not hold. Re-extracting silently was the alternative and it was
    rejected (decision 176): `export` already takes minutes over 150
    repositories, and a run that quietly does a different job first is a
    progress bar lying by omission.

    Raises:
        NotExtracted: If the directory is not there. The message names the
            command that produces it, and says whether the archive can supply
            the bundle to produce it *from* -- which is the difference between
            "run one command" and "that build is gone".
        MissingArtefact: If no label was given and the archive is empty.
    """
    found, resolution = resolve(archive, label)
    directory = sections_root / resolution.label
    if directory.is_dir():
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
    "bundle_for",
    "newest",
    "resolve",
    "sections_for",
    "warn",
]
