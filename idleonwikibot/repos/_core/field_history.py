"""A field's earlier values: one row per build that changed it, read from the stored changes.

A build's history is the history the build before it exported, and the one stored change between
the two: one stored change read per build. The build before is the one whose stored change ends at
this build; where it exported no history, its own is worked out the same way, back to the first
build a stored change leads from.
"""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar

from idleonwikibot import paths
from idleonwikibot.core.diff.data import MISSING
from idleonwikibot.core.diff.stored_change import load, root_of, stored_before
from idleonwikibot.core.store import generated_files
from idleonwikibot.models._core.earlier_value import EarlierValue
from idleonwikibot.models._core.exported_data import exported_rows
from idleonwikibot.repos._core.base import AnyRepository, Repository
from idleonwikibot.repos._core.places import folder_of
from idleonwikibot.repos._core.read_inputs import note_file


class FieldHistory(Repository[EarlierValue]):
    """``field``'s earlier values on ``of``'s rows, keyed by row key and build. Declared once per field::

        class ArcadeEffectHistory(FieldHistory):
            place = Place("Arcade")
            of = ArcadeBonusRepo
            field = "effect"
    """

    of: ClassVar[type[AnyRepository]]
    field: ClassVar[str]

    def build(self) -> None:
        root = paths.EXPORTED_ROOT
        pairs: list[tuple[str, str]] = []
        held: list[EarlierValue] | None = None
        label = self.version.own_label()
        while held is None and (before := stored_before(generated_files.place(root_of(root)), label)) is not None:
            pairs.append((before, label))
            held = self._exported(root / before)
            label = before
        found = [*(held or [])]
        for before, after in reversed(pairs):
            found += self._changed(root, before, after)
        for one in found:
            self.add(f"{one.key} {one.build}", one)

    def _exported(self, build: Path) -> list[EarlierValue] | None:
        """The history ``build`` exported, or none where it exported no such file."""
        path = build / "repo" / folder_of(type(self)) / f"{type(self).__name__}.json"
        note_file(path)
        return EarlierValue.exported(exported_rows(generated_files.read_bytes(path))) if generated_files.exists(path) else None

    def _changed(self, root: Path, before: str, after: str) -> list[EarlierValue]:
        """The earlier values the stored change from ``before`` to ``after`` records for ``field``: a value
        one side lacks is a row added or removed, not an earlier value."""
        stored = load(generated_files.place(root_of(root)), before, after)
        if stored is None:
            self.version.problem(f"{type(self).__name__}: no stored change from {before} to {after}")
            return []
        return [EarlierValue.changed(change.key, after, one.before, one.after)
                for diff in stored.diff.repos if diff.name == self.of.__name__
                for change in diff.changed for one in change.fields if one.field == self.field and not one.shape_only
                and MISSING not in (one.before, one.after)]
