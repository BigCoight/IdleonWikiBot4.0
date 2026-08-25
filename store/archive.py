"""The archive on disk: its register, its layout, and reading a capture back.

::

    archive/
      index.json          the register, in capture order
      <label>/
        manifest.json     section inventory
        assets.json       asset list, with content hashes
        rules.json        deciphered logic
        data.json         every keyed repository, merged
      blobs/
        <aa>/<hash>.png

Order in ``index.json`` is capture order and nothing sorts it. The labels are
hand-supplied and do not sort -- ``1.19`` is newer than ``2.35``, because the game
was renumbered -- so the position in the list is the only thing that can say which
capture came last.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from store.blobs import BlobStore
from store.entry import Artefact, VersionEntry

ARCHIVE_ROOT = Path(__file__).resolve().parent.parent / "archive"

#: The register.
INDEX = "index.json"

#: Where the content-addressed images live, relative to the archive root.
BLOBS = "blobs"


class MissingArtefact(FileNotFoundError):
    """A capture does not hold the file a comparison needs."""


class LabelConflict(Exception):
    """Two different bundles want the same label."""


@dataclass(frozen=True)
class ArchivedVersion:
    """One capture, and the artefacts it holds."""

    entry: VersionEntry
    directory: Path

    @property
    def label(self) -> str:
        return self.entry.label

    def path(self, artefact: Artefact) -> Path:
        return self.directory / artefact.filename

    def holds(self, artefact: Artefact) -> bool:
        return self.path(artefact).is_file()

    def read(self, artefact: Artefact) -> Any:
        """One artefact's contents.

        Raises:
            MissingArtefact: If this capture does not hold it. The message names
                the command that writes it, because reporting "no changes" for a
                comparison that could not be made is the failure this whole
                package exists to prevent.
        """
        path = self.path(artefact)
        if not path.is_file():
            raise MissingArtefact(
                f"{self.label} has no {artefact.filename}, so {artefact.describes} "
                f"cannot be compared.\nIt is written by:\n    "
                f"{artefact.produced_by(self.label)}"
            )
        return json.loads(path.read_text(encoding="utf-8"))

    def asset_names(self) -> dict[str, str]:
        """What each asset depicts, from the archived export.

        ``AssetRepo`` is keyed by path and its keyed and ordered exports are
        identical -- 17,936 rows either way on 1.19, none of them placeholders --
        so the merged ``data.json`` carries the names and the ordered export does
        not need archiving as well.

        Absent is fine: the asset diff still runs, it just reads in the game's
        internal names.
        """
        if not self.holds(Artefact.DATA):
            return {}
        rows = self.read(Artefact.DATA).get("Misc/AssetRepo", {})
        if not isinstance(rows, dict):
            return {}
        return {
            key: row["displayName"]
            for key, row in rows.items()
            if isinstance(row, dict) and row.get("displayName")
        }


@dataclass(frozen=True)
class Archive:
    """The archive root, and the register of what is in it."""

    root: Path = ARCHIVE_ROOT

    @property
    def index_path(self) -> Path:
        return self.root / INDEX

    @property
    def blobs(self) -> BlobStore:
        return BlobStore(self.root / BLOBS)

    def directory(self, label: str) -> Path:
        return self.root / label

    # ------------------------------------------------------------------
    # the register
    # ------------------------------------------------------------------

    def entries(self) -> list[VersionEntry]:
        """Every capture, in capture order."""
        if not self.index_path.is_file():
            return []
        payload = json.loads(self.index_path.read_text(encoding="utf-8"))
        versions = payload.get("versions", [])
        if not isinstance(versions, list):
            raise ValueError(f"{self.index_path} has no list of versions.")
        return [VersionEntry.from_json(row) for row in versions]

    def write(self, entries: list[VersionEntry]) -> None:
        self.root.mkdir(parents=True, exist_ok=True)
        self.index_path.write_text(
            json.dumps(
                {"versions": [entry.to_json() for entry in entries]},
                indent=2,
                ensure_ascii=False,
            )
            + "\n",
            encoding="utf-8",
        )

    def find(self, sha256: str) -> VersionEntry | None:
        """The capture of this exact bundle, if there is one."""
        return next((e for e in self.entries() if e.sha256 == sha256), None)

    def by_label(self, label: str) -> ArchivedVersion:
        """One capture by its label.

        Raises:
            KeyError: If nothing is captured under that label.
        """
        for entry in self.entries():
            if entry.label == label:
                return ArchivedVersion(entry, self.directory(label))
        known = ", ".join(entry.label for entry in self.entries()) or "nothing"
        raise KeyError(f"No capture labelled {label!r}. The archive holds: {known}")

    def last(self, count: int = 2) -> list[ArchivedVersion]:
        """The most recently captured versions, oldest of them first."""
        return [
            ArchivedVersion(entry, self.directory(entry.label))
            for entry in self.entries()[-count:]
        ]

    def resolve_pair(
        self, old: str | None, new: str | None
    ) -> tuple[ArchivedVersion, ArchivedVersion]:
        """Which two captures a changelog means, for the CLI and the app alike.

        No arguments is the last two in capture order -- not label order, because
        the labels are hand-supplied and two numbering schemes are already in the
        archive. One argument names the later of the pair and the one captured
        before it is the earlier, which is the question actually being asked when
        a single version is named.

        Raises:
            ValueError: If the archive does not hold enough captures.
            KeyError: If a named label is not in it.
        """
        if old is not None and new is not None:
            return self.by_label(old), self.by_label(new)

        entries = self.entries()
        if len(entries) < 2:
            raise ValueError(
                f"The archive holds {len(entries)} capture(s) and a changelog "
                f"needs two. Capture a version that is already extracted with:\n"
                f"    python -m cli archive capture --version <n>"
            )
        if old is None:
            return self.by_label(entries[-2].label), self.by_label(entries[-1].label)

        labels = [entry.label for entry in entries]
        if old not in labels:
            raise KeyError(f"No capture labelled {old!r}. The archive holds: {labels}")
        position = labels.index(old)
        if position == 0:
            raise ValueError(f"{old} is the first capture; nothing precedes it.")
        return self.by_label(labels[position - 1]), self.by_label(old)

    def record(self, entry: VersionEntry, force: bool = False) -> None:
        """Put a capture in the register, replacing an earlier one in place.

        Replacing in place rather than appending is what keeps capture order
        meaningful when a version is re-captured: a rebuilt 1.18 is still the
        1.18 that came before 1.19, whatever day the rebuild happened.

        Raises:
            LabelConflict: If a different bundle already holds this label and
                ``force`` was not given. Two builds under one label would make
                the directory ambiguous, and the label is what names it.
        """
        entries = self.entries()
        for position, existing in enumerate(entries):
            if existing.sha256 == entry.sha256 or existing.label == entry.label:
                if existing.sha256 != entry.sha256 and not force:
                    raise LabelConflict(
                        f"{entry.label} is already captured from a different "
                        f"bundle ({existing.short_hash}, not {entry.short_hash}). "
                        f"Pass --force to replace it, or use another label."
                    )
                entries[position] = entry
                break
        else:
            entries.append(entry)
        self.write(entries)
