"""The archive on disk: its register, its layout, and reading a capture back.

::

    archive/
      index.json              the register, in capture order
      bundles/<hash>.js.gz    the game's N.js, gzipped 5.5:1
      paks/<hash>.pak         default.pak, stored raw -- it does not compress
      <hash>/                 what this code made of that bundle, at the time
        manifest.json         section inventory
        assets.json           asset list, with content hashes
        rules.json            deciphered logic
        data.json             every keyed repository, merged
      blobs/<aa>/<hash>.png   frozen; see store.blobs

**The inputs are the half that cannot be replaced.** Steam overwrites the bundle
in place and a pak only exists for the build currently installed, so an input not
archived on the day is gone. The derived directory beside it is kept as well,
because it is the record of what this code produced *at the time*: re-deriving it
later from the bundle answers a different question, and a report that cannot tell
the two apart reports a patch that changed one card as having changed 272.

A few captures live under their label rather than their hash. Nothing is moved to
match: a register that records where each capture is does not need them all in
one shape.

Order in ``index.json`` is capture order and nothing sorts it. **Capture order is
when a build was looked at, not when it shipped** -- a recovery run can add fifty
older builds in one afternoon. Which build came before which
is :meth:`Archive.in_build_order`, and it comes off ``overrides/archive/versions.toml``:
the labels do not sort -- ``1.19`` is newer than ``2.35``, because the game was
renumbered -- but that file is written oldest first and appended to, so its file
order is the sequence.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.store import signpost
from idleonwikibot.core.store.archive_edits import _Edits
from idleonwikibot.core.store.archive_store import _Store
from idleonwikibot.core.store.archived_version import ArchivedVersion
from idleonwikibot.core.store.blobs import BlobStore
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.store.versions import (
    VERSIONS_FILE,
    VersionTable,
)
from idleonwikibot.repos._core.read_inputs import note_file

ARCHIVE_ROOT = paths.ARCHIVE_ROOT

#: The register.
INDEX = "index.json"

#: Where the content-addressed images live, relative to the archive root. Frozen:
#: read from, never written to.
BLOBS = "blobs"


def checkout_table(root: Path) -> Path | None:
    """The label table of the checkout whose ``archive/`` ``root`` is, or None.

    The table's place inside a checkout is the project's own
    (``overrides/archive/versions.toml`` under the package), so a root named
    ``archive`` with that file beside it in the parent is a checkout's archive.
    """
    if root.name != paths.ARCHIVE_ROOT.name:
        return None
    table = root.resolve().parent / VERSIONS_FILE.relative_to(paths.REPO_ROOT)
    return table if table.is_file() else None


@dataclass(frozen=True)
class Archive(_Edits, _Store):
    """The archive root, and the register of what is in it."""

    root: Path = ARCHIVE_ROOT
    #: An explicit label table. Almost never given -- see :attr:`versions`.
    version_table: VersionTable | None = None

    @property
    def versions(self) -> VersionTable:
        """Where this archive's labels live.

        The real archive uses the committed table under ``overrides/``, so the
        labels are held somewhere git can protect while ``archive/`` is
        gitignored. That is the point of naming captures by hash: the identity is
        in the archive, the names are in the repository.

        **A scratch archive gets a table of its own, beside it.** A test or a
        throwaway root that shared the project's table could rename a real
        capture, and a capture writes a row without being asked -- so the sharing
        would not even be visible in the calling code.

        **Another checkout's archive reads that checkout's table.** A worktree
        pointed at the main checkout's ``archive/`` finds the labels in the main
        checkout's ``overrides/``, so no build is named by its hash there. A
        root is a checkout's archive when the checkout beside it holds the table.
        """
        if self.version_table is not None:
            return self.version_table
        if self.root == ARCHIVE_ROOT:
            return VersionTable()
        beside = checkout_table(self.root)
        if beside is not None:
            return VersionTable(beside)
        return VersionTable(self.root / "versions.toml")

    @property
    def index_path(self) -> Path:
        return self.root / INDEX

    @property
    def blobs(self) -> BlobStore:
        """The frozen image store. Read from; never added to.

        Its contents are the bytes the pak stored, which are compressed. Read one
        through :func:`store.images.picture_bytes` rather than directly, or the
        `.png` you get back will be a gzip stream.
        """
        return BlobStore(self.root / BLOBS)

    def directory(self, entry: VersionEntry) -> Path:
        return self.root / entry.directory

    def signpost(self, sha256: str) -> Path | None:
        """Refresh the file whose *name* says which build a directory holds.

        A capture's directory is its hash and stays that way, so this is what
        makes the archive browsable: `1.20.md` beside the
        artefacts, renamed when the build is renamed. See :mod:`store.signpost`.

        Returns the file written, or None when the build has no name or no
        directory to leave it in.
        """
        entry = self.find(sha256)
        if entry is None:
            return None
        label = self.versions.label_of(sha256)
        if label is None:
            signpost.clear(self.directory(entry))
            return None
        return signpost.write(self.directory(entry), entry, label)

    # ------------------------------------------------------------------
    # the game's own inputs
    # ------------------------------------------------------------------


    # ------------------------------------------------------------------
    # the register
    # ------------------------------------------------------------------

    def entries(self) -> list[VersionEntry]:
        """Every capture, in capture order, labelled from the version table.

        An absent index is an empty archive, not an error -- that is a fresh
        checkout.

        Raises:
            ValueError: If the index exists but holds no list of versions. The
                one directory with no second copy does not get to be guessed at.
        """
        note_file(self.index_path)
        note_file(self.versions.path)
        if not self.index_path.is_file():
            return []
        payload = json.loads(self.index_path.read_text(encoding="utf-8"))
        versions = payload.get("versions", [])
        if not isinstance(versions, list):
            raise ValueError(f"{self.index_path} has no list of versions.")
        labels = {row.sha256: row.label for row in self.versions.rows()}
        return [
            VersionEntry.from_json(row, labels.get(str(row.get("sha256", ""))))
            for row in versions
        ]

    def in_build_order(self) -> list[VersionEntry]:
        """Every capture, oldest build first, and not in capture order.

        **Capture order is not build order.** It reads as one only while every
        capture is made the day its build ships; a recovery run re-captures fifty
        builds in an afternoon and the register then runs ``1.20b, 1.20, 1.20a,
        1.19b ... 1.00``, where "the one before" is ``1.00`` and a bare
        ``changelog`` compares ``1.00a`` against ``1.00``.

        The labels are not the order either -- ``1.19`` is newer than ``2.35``,
        because the game was renumbered. But ``overrides/archive/versions.toml`` is
        written oldest first and ``record`` appends, so **its file order is the
        build order**, hand-maintained, in the one file that already says what a
        build is called. A capture the table has never named sorts after
        everything it has, in capture order: it has no place in the sequence
        until somebody gives it one.
        """
        place = {row.sha256: index for index, row in enumerate(self.versions.rows())}
        after = len(place)
        return sorted(
            self.entries(),
            key=lambda entry: place.get(entry.sha256, after),
        )


    def is_newest(self, label: str) -> bool:
        """Whether `label` names the newest capture in build order."""
        entries = self.in_build_order()
        return bool(entries) and entries[-1].label == label

    def find(self, sha256: str) -> VersionEntry | None:
        """The capture of this exact bundle, if there is one."""
        return next((e for e in self.entries() if e.sha256 == sha256), None)

    def open(self, entry: VersionEntry) -> ArchivedVersion:
        return ArchivedVersion(entry, self.directory(entry), self)

    def by_label(self, label: str) -> ArchivedVersion:
        """One capture by its label.

        Raises:
            KeyError: If nothing is captured under that label.
        """
        for entry in self.entries():
            if entry.label == label:
                return self.open(entry)
        known = ", ".join(entry.label for entry in self.entries()) or "nothing"
        raise KeyError(f"No capture labelled {label!r}. The archive holds: {known}")

    def last(self, count: int = 2) -> list[ArchivedVersion]:
        """The newest builds, oldest of them first.

        Build order, not capture order -- see :meth:`in_build_order`.
        """
        return [self.open(entry) for entry in self.in_build_order()[-count:]]

    def resolve_pair(
        self, old: str | None, new: str | None
    ) -> tuple[ArchivedVersion, ArchivedVersion]:
        """Which two captures a changelog means, for the CLI and the app alike.

        No arguments is the last two in **build** order -- see
        :meth:`in_build_order` for why that is neither capture order nor label
        order. One argument names the later of the pair and the build before it
        is the earlier, which is the question actually being asked when a single
        version is named. Naming both is always available and always exact.

        Raises:
            ValueError: If the archive does not hold enough captures.
            KeyError: If a named label is not in it.
        """
        if old is not None and new is not None:
            return self.by_label(old), self.by_label(new)

        entries = self.in_build_order()
        if len(entries) < 2:
            raise ValueError(
                f"The archive holds {len(entries)} capture(s) and a changelog "
                f"needs two. Capture a version that is already extracted with:\n"
                f"    python -m idleonwikibot archive capture --version <n>"
            )
        if old is None:
            return self.open(entries[-2]), self.open(entries[-1])

        labels = [entry.label for entry in entries]
        if old not in labels:
            raise KeyError(f"No capture labelled {old!r}. The archive holds: {labels}")
        position = labels.index(old)
        if position == 0:
            raise ValueError(f"{old} is the first capture; nothing precedes it.")
        return self.open(entries[position - 1]), self.open(entries[position])


