"""Changing the archive's register: recording a capture, registering and relabelling a build, and forgetting one."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING

from idleonwikibot.core.store.archive_store import _Store
from idleonwikibot.core.store.archived_version import ArchivedVersion
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.store.versions import LabelInUse, VersionLabel, VersionTable


class _Edits(_Store):
    """The archive's writes to its register."""

    if TYPE_CHECKING:

        @property
        def versions(self) -> VersionTable: ...

        @property
        def index_path(self) -> Path: ...

        def entries(self) -> list[VersionEntry]: ...

        def signpost(self, sha256: str) -> Path | None: ...

        def by_label(self, label: str) -> ArchivedVersion: ...


    def write(self, entries: list[VersionEntry]) -> None:
        """Replace the register with these entries, in this order.

        Order is capture order and is meaningful, so this writes the list it is
        given rather than sorting. The whole file is rewritten each time: it is a
        few hundred lines, and a partial update to the index of the one
        directory with no second copy is not worth the speed.
        """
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

    def record(self, entry: VersionEntry) -> bool:
        """Put a capture in the register, replacing an earlier one in place.

        Replacing in place rather than appending is what keeps capture order
        meaningful when a version is re-captured: a rebuilt 1.18 is still the
        1.18 that came before 1.19, whatever day the rebuild happened.

        Matched on the hash alone, because the bundle is the identity. Matching
        on the label as well makes the label one, and a re-capture under a new
        name then leaves two entries for a single bundle. Labels live in the
        version table and clash there, where the fix is one line.

        The label is written to that table here rather than by the caller, so
        that a row in the register always has a name. A hash the table already
        knows keeps the name it has: a re-capture must not undo a label somebody
        corrected by hand, which is why the label is not a directory name.

        Returns:
            True if this call named the bundle for the first time.

        Raises:
            LabelConflict: If a different bundle already answers to this label.
        """
        try:
            named = self.versions.record(
                VersionLabel(
                    entry.sha256, entry.label, entry.steam_build, entry.manifest
                )
            )
        except LabelInUse as error:
            raise LabelConflict(str(error)) from error
        self.register(entry)
        self.signpost(entry.sha256)
        return named

    def register(self, entry: VersionEntry) -> None:
        """Put a capture in the register, named or not.

        Separate from :meth:`record` so that **a capture with no label still
        reaches the register.** One that does not is 19 MB of artefacts, bundle
        and pak on disk with no row saying they are there -- invisible to
        `archive list`, to the sweep's resume, and to the naming pass that reads
        the register.

        Being in the register is a fact about what the archive holds. Having a
        name is a fact about what somebody has decided to call it, and the
        second is what `versions.toml` is for.
        """
        entries = self.entries()
        for position, existing in enumerate(entries):
            if existing.sha256 == entry.sha256:
                entries[position] = entry
                break
        else:
            entries.append(entry)
        self.write(entries)

    def relabel(self, old: str, new: str) -> str:
        """Rename one capture, touching no archived byte.

        Returns:
            The short hash of the capture that was renamed.

        Raises:
            KeyError: If nothing is labelled ``old``.
            LabelConflict: If ``new`` already names a different bundle.
        """
        try:
            renamed = self.versions.relabel(old, new)
        except LabelInUse as error:
            raise LabelConflict(str(error)) from error
        self.signpost(renamed.sha256)
        return renamed.short_hash

    def forget(self, label: str, inputs: bool = False) -> ForgetResult:
        """Remove one capture from the register, without a hand-edit.

        The register row and the derived directory both regenerate from the
        archived bundle, which is why they are kept alongside it. The
        bundle and the pak regenerate from nothing at all, so they are left where
        they are and reported, unless ``inputs`` explicitly asks otherwise.

        Args:
            label: Which capture.
            inputs: Also delete the archived bundle and pak. Irreversible.

        Raises:
            KeyError: If nothing is captured under that label.
        """
        version = self.by_label(label)
        entry = version.entry
        result = ForgetResult(label=label, sha256=entry.sha256)

        if version.directory.is_dir():
            for child in sorted(version.directory.rglob("*"), reverse=True):
                if child.is_file():
                    child.unlink()
                else:
                    child.rmdir()
            version.directory.rmdir()
            result.directory = version.directory

        self.write([e for e in self.entries() if e.sha256 != entry.sha256])
        self.versions.forget(entry.sha256)

        for path, kept in (
            (self.bundle_path(entry.sha256), not inputs),
            (self.pak_path(entry.sha256), not inputs),
        ):
            if not path.is_file():
                continue
            if kept:
                result.kept.append(path)
            else:
                path.unlink()
                result.removed.append(path)
        return result


class LabelConflict(Exception):
    """Two different bundles want the same label."""


@dataclass
class ForgetResult:
    """What `archive forget` removed, and what it deliberately did not."""

    label: str
    sha256: str
    directory: Path | None = None
    #: Inputs left in place, because they cannot be made again.
    kept: list[Path] = field(default_factory=list)
    #: Inputs deleted, because ``--inputs`` asked for it.
    removed: list[Path] = field(default_factory=list)

    def render(self) -> str:
        lines = [f"forgot {self.label}  ({self.sha256[:12]})"]
        lines.append("  register entry removed")
        if self.directory is not None:
            lines.append(f"  removed {self.directory}")
        for path in self.removed:
            lines.append(f"  removed {path}  -- this cannot be fetched again")
        for path in self.kept:
            lines.append(f"  kept    {path}")
        if self.kept:
            lines.append(
                "  The inputs are left because nothing can produce them again. "
                "Pass --inputs to delete them too."
            )
        return "\n".join(lines)
