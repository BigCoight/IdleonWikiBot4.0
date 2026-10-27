"""The hash-to-label table: what each archived bundle is called.

The ``sha256`` is the identity and the label is an annotation, so the label lives
here rather than in a directory name. A capture stored at ``archive/<label>/``
makes the label an identity in practice, and there is then no way to rename a
capture and no way to remove one.

So the label lives here instead, keyed by hash, and nothing in ``archive/`` is
named after it. Relabelling edits one line and touches no archived byte.

The table is also the record of the game's own inconsistency, which is why it was
asked for: ``1.19`` and ``1.20`` sit beside ``2.28``, ``2.32`` and ``2.35`` in one
archive, because the numbering ran forwards and then restarted. A hash never has
that problem.

**This is the one file under ``overrides/`` that anything writes.** ``capture``
appends a row when a hash has none, so patch day stays one command; ``archive
relabel`` rewrites one; a human edits it freely thereafter. Writes are made
against the file's *text* rather than by re-serialising the parsed table, because
re-serialising would discard every comment in it -- and in this directory the
comments are half the content.
"""

from __future__ import annotations

import re
import tomllib
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import UTC, datetime
from functools import cache
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.store import labels
from idleonwikibot.core.store.labels import check

#: Where the table lives. Under ``overrides/`` with the other hand-maintained
#: data, and so committed -- which makes it the *safer* home for a label than
#: ``archive/index.json``, since ``archive/`` is gitignored.
VERSIONS_FILE = paths.OVERRIDES_DIR / "archive" / "versions.toml"

#: The array-of-tables key. One row per captured bundle.
TABLE = "version"

#: Matches the ``label = "1.20"`` line of a row, for an in-place relabel.
_LABEL_LINE = re.compile(r'^(\s*label\s*=\s*)"[^"]*"(.*)$')

#: Matches ``sha256 = "..."``, which is what says which row a line is inside.
_SHA_LINE = re.compile(r'^\s*sha256\s*=\s*"([0-9a-fA-F]+)"')

_HEADER = """\
# What each archived bundle is called, keyed by the hash that identifies it.
#
# The game reads its version number from the server, so nothing in the bundle
# says what build it is. The `sha256` is the identity; the label is an
# annotation, and this file is where it lives so that renaming one touches no
# archived byte.
#
# Unlike every other file in this directory, this one is written as well as read:
# `python -m idleonwikibot archive capture` appends a row for a hash it has not seen, and
# `python -m idleonwikibot archive relabel <old> <new>` rewrites one. Everything else here
# is hand-written only. Editing it by hand is still fine and is the intended way
# to correct a label -- the writers only ever touch a single line.
#
# The labels do not sort and are not an ordering: 1.19 is newer than 2.35,
# because the game was renumbered after 2.52. Capture order lives in
# `archive/index.json` and is the only usable one.

"""


class LabelInUse(Exception):
    """Two different bundles want the same label."""


@dataclass(frozen=True, slots=True)
class VersionLabel:
    """One row: which build this hash is, and where it came from."""

    sha256: str
    label: str
    steam_build: str | None = None
    #: The Steam depot manifest this build came from, so it can be fetched
    #: again. The hash says which build this is; the manifest says where to get
    #: it. A capture recorded with only the hash cannot be fetched again.
    manifest: str | None = None

    @property
    def short_hash(self) -> str:
        return self.sha256[:12]


def _or_none(value: object) -> str | None:
    """One optional field of a row, as a string, with `false` meaning nobody knows.

    `false` is written rather than the key being left out, so a row shows every
    field a person could fill in. It has to be read back as None: `str(False)`
    is `"False"`, a five-character truthy string that reads as a real build id
    right up to the moment something tries to use it.
    """
    if value is None or value is False:
        return None
    return str(value)


@dataclass(frozen=True)
class VersionTable:
    """The whole table, as a file that is read as TOML and written as text."""

    path: Path = VERSIONS_FILE

    def rows(self) -> list[VersionLabel]:
        """Every row, in file order.

        An absent file is no labels yet, not an error.

        Raises:
            ValueError: If the file exists but holds no rows table, which means it
                has been hand-edited into a shape this cannot read.
        """
        if not self.path.is_file():
            return []
        with self.path.open("rb") as handle:
            payload = tomllib.load(handle)
        rows = payload.get(TABLE, [])
        if not isinstance(rows, list):
            raise ValueError(f"{self.path} has no [[{TABLE}]] rows.")
        return [
            VersionLabel(
                sha256=str(row["sha256"]),
                label=str(row["label"]),
                manifest=_or_none(row.get("manifest")),
                steam_build=_or_none(row.get("steam_build")),
            )
            for row in rows
        ]

    def label_of(self, sha256: str) -> str | None:
        """What this bundle is called, or ``None`` if nothing has named it."""
        return next((r.label for r in self.rows() if r.sha256 == sha256), None)


    def record(self, entry: VersionLabel) -> bool:
        """Add a row for a hash that has none.

        A hash that is already in the table is left exactly as it is, comments and
        all: a re-capture of the same bundle must not silently rename it, because
        the label may well have been corrected by hand since.

        Returns:
            True if a row was appended, False if the hash was already named.

        Raises:
            LabelInUse: If a *different* bundle already holds this label. Two
                builds under one name is what ``relabel`` and ``forget`` exist to
                make fixable, and letting it happen silently would put the
                ambiguity back.
        """
        check(entry.label)
        existing = {row.sha256: row for row in self.rows()}
        if entry.sha256 in existing:
            return False
        clash = next(
            (row for row in existing.values() if row.label == entry.label), None
        )
        if clash is not None:
            raise LabelInUse(
                f"{entry.label!r} already names {clash.short_hash}, not "
                f"{entry.short_hash}. Relabel that one first:\n    "
                f"python -m idleonwikibot archive relabel {entry.label} <another name>"
            )
        if not self.path.is_file():
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.path.write_text(_HEADER, encoding="utf-8")
        text = self.path.read_text(encoding="utf-8")
        if text and not text.endswith("\n"):
            text += "\n"
        build = (
            "steam_build = false"
            if entry.steam_build is None
            else f'steam_build = "{entry.steam_build}"'
        )
        manifest = (
            "manifest = false"
            if entry.manifest is None
            else f'manifest = "{entry.manifest}"'
        )
        # `steam_build = false` rather than omitting the key: an absent key and a
        # build id nobody recorded read the same to tomllib, and a row that shows
        # the field is a row a human can fill in without looking up the format.
        self.path.write_text(
            f"{text}\n[[{TABLE}]]\n"
            f'sha256 = "{entry.sha256}"\n'
            f'label = "{entry.label}"\n'
            f"{build}\n"
            f"{manifest}\n",
            encoding="utf-8",
        )
        return True

    def assign(self, entry: VersionLabel) -> list[str]:
        """Give a label to a hash, taking it off whatever held it before.

        The blunt one. :meth:`record` refuses to rename a hash and refuses to
        move a label, both on purpose: a re-capture must not silently rename a
        build, and two builds under one name is the ambiguity the archive exists
        to prevent. This overrides both, and only one caller should want it.

        That caller is the sweep. A label is a fact about a whole ordered run --
        the first build stating `v1.20` is `1.20` and the next is `1.20a` -- and
        the rows already in the table were assigned one build at a time, with no
        view of what came before. **A complete sweep knows better and wins.**
        Rows for hashes it never fetched are not touched.

        Returns:
            The short hashes this took a name away from, for the run to report.
            Empty when nothing was displaced.
        """
        check(entry.label)
        # A sweep knows the manifest it downloaded; it does not know Steam's
        # build id, which only an installed copy reports. So a build id already
        # recorded for this hash is carried across rather than blanked -- the
        # sweep is authoritative about names, not about facts it never had.
        known = next((row for row in self.rows() if row.sha256 == entry.sha256), None)
        if entry.steam_build is None and known is not None:
            entry = VersionLabel(
                entry.sha256, entry.label, known.steam_build, entry.manifest
            )
        displaced = [
            row.short_hash
            for row in self.rows()
            if row.label == entry.label and row.sha256 != entry.sha256
        ]
        for row in self.rows():
            if row.label == entry.label and row.sha256 != entry.sha256:
                self.forget(row.sha256)
        self.forget(entry.sha256)
        self.record(entry)
        return displaced

    def relabel(self, old: str, new: str) -> VersionLabel:
        """Rename one capture, rewriting a single line of the file.

        Returns:
            The row as it now reads.

        Raises:
            KeyError: If nothing is labelled ``old``.
            LabelInUse: If ``new`` already names a different bundle.
        """
        check(new)
        rows = self.rows()
        target = next((row for row in rows if row.label == old), None)
        if target is None:
            known = ", ".join(row.label for row in rows) or "nothing"
            raise KeyError(f"No capture labelled {old!r}. The table holds: {known}")
        clash = next(
            (r for r in rows if r.label == new and r.sha256 != target.sha256), None
        )
        if clash is not None:
            raise LabelInUse(
                f"{new!r} already names {clash.short_hash}. Pick another name, or "
                f"relabel that capture first."
            )
        self._rewrite_label(target.sha256, new)
        return VersionLabel(target.sha256, new, target.steam_build, target.manifest)

    def forget(self, sha256: str) -> bool:
        """Drop one row, leaving the rest of the file untouched.

        Returns:
            True if a row was removed.
        """
        if not self.path.is_file():
            return False
        kept: list[str] = []
        removed = False
        for block in _blocks(self.path.read_text(encoding="utf-8")):
            if _sha_in(block) == sha256:
                removed = True
                continue
            kept.append(block)
        if removed:
            self.path.write_text("".join(kept), encoding="utf-8")
        return removed

    def arrange(self, published: Mapping[str, datetime]) -> bool:
        """Put the rows in publication order, keeping every row's text.

        The file order is the build order :meth:`Archive.in_build_order` reads,
        and :meth:`record` appends -- so a sweep that names builds older than
        the newest row would otherwise list them as the newest.

        Args:
            published: sha256 -> when the build was published. A row not in it
                keeps its place after the row it follows; rows before every
                dated row stay first.

        Returns:
            True if the order changed.
        """
        if not self.path.is_file():
            return False
        blocks = _blocks(self.path.read_text(encoding="utf-8"))
        earliest = datetime.min.replace(tzinfo=UTC)
        keys: list[datetime] = []
        carried = earliest
        for block in blocks:
            sha = _sha_in(block)
            carried = published.get(sha, carried) if sha is not None else earliest
            keys.append(carried)
        order = sorted(range(len(blocks)), key=lambda index: (keys[index], index))
        if order == list(range(len(blocks))):
            return False
        arranged = "".join(_terminated(blocks[index]) for index in order)
        self.path.write_text(arranged.rstrip("\n") + "\n", encoding="utf-8")
        return True

    def _rewrite_label(self, sha256: str, label: str) -> None:
        """Replace the ``label =`` line of one row and nothing else."""
        blocks = _blocks(self.path.read_text(encoding="utf-8"))
        for position, block in enumerate(blocks):
            if _sha_in(block) != sha256:
                continue
            lines = block.splitlines(keepends=True)
            for index, line in enumerate(lines):
                match = _LABEL_LINE.match(line.rstrip("\n"))
                if match is None:
                    continue
                ending = "\n" if line.endswith("\n") else ""
                lines[index] = f'{match.group(1)}"{label}"{match.group(2)}{ending}'
                break
            blocks[position] = "".join(lines)
        self.path.write_text("".join(blocks), encoding="utf-8")


def _blocks(text: str) -> list[str]:
    """The file split into the preamble and one chunk per ``[[version]]`` row.

    Splitting on the table header rather than parsing keeps every comment
    attached to the row it was written above, which is the point of editing the
    text at all.
    """
    marker = f"[[{TABLE}]]"
    blocks: list[str] = []
    current: list[str] = []
    for line in text.splitlines(keepends=True):
        if line.strip() == marker and current:
            blocks.append("".join(current))
            current = []
        current.append(line)
    if current:
        blocks.append("".join(current))
    return blocks


def _terminated(block: str) -> str:
    """One block ending in a blank line, so it can be moved without merging.

    The last block of a file may end without one, and moved into the middle it
    would run into the header of the row after it.
    """
    if block.endswith("\n\n"):
        return block
    return block.rstrip("\n") + "\n\n"


def _sha_in(block: str) -> str | None:
    for line in block.splitlines():
        match = _SHA_LINE.match(line)
        if match is not None:
            return match.group(1)
    return None


@cache
def _positions() -> dict[str, int]:
    return {row.label: at for at, row in enumerate(VersionTable().rows())}


def build_position(label: str) -> tuple[int, int]:
    """Where a build stands in the order the builds shipped. The renumbering restarted the series at
    ``1.00``, so every old-series build (``O1.91``) and dated one stands before every new-series one;
    within a series, this table's file order is the build order (``Archive.in_build_order``), and a
    label the table does not hold stands after every build it does."""
    held = _positions()
    release = (labels.parse(label) or ("", ""))[0]
    new_series = bool(release) and not release.startswith(labels.OLD_SERIES) and "-" not in release
    return int(new_series), held.get(label, len(held))
