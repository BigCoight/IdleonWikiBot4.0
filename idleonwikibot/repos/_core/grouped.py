"""A repository of another's rows grouped by one of their fields: ``Grouped``.

A table that shows a thing's rows together (a bucket and the rewards it draws) groups them by the
field they share, in the source's order, never by hand: the group row holds the value under ``by`` and
the rows under ``into``, keyed by the value.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.field_reads import field_value
from idleonwikibot.models._core.group import group_row
from idleonwikibot.repos._core.base import AnyRepository, Repository
from idleonwikibot.repos._core.declared import Declared


@dataclass(frozen=True)
class Grouped:
    """``over``'s rows grouped by their field ``by``, each group's rows held under ``into``."""

    over: type[AnyRepository]
    by: str
    into: str


class GroupedRepo[G: Model](Repository[G]):
    """A grouping of another repository's rows (:class:`Grouped`), one row per value, in first-seen order."""

    grouped: ClassVar[Grouped]
    over: AnyRepository

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        Declared.wire(cls, cls.grouped.over)

    def build(self) -> None:
        declared = self.grouped
        groups: dict[str, tuple[object, list[Model]]] = {}
        for row in self.over.as_list:
            value = field_value(row, declared.by)
            groups.setdefault(str(value), (value, []))[1].append(row)
        model = self.model_class()
        for key, (value, rows) in groups.items():
            made = group_row(model, declared.by, value, declared.into, rows)
            if self.is_row(made):
                self.add(key, made)
