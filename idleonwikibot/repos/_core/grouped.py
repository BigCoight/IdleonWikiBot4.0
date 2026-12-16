"""A repository of another's rows grouped by one of their fields: ``Grouped``.

A table that shows a thing's rows together (a bucket and the rewards it draws) groups them by the
field they share, in the source's order, never by hand: the group row holds the value under ``by`` and
the rows under ``into``, keyed by the value; ``overrides`` join a hand-kept file's rows onto the groups (a
bucket's name), with the file's claim checked on every build.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.field_reads import field_value
from idleonwikibot.models._core.group import group_row
from idleonwikibot.repos._core.base import AnyRepository, Repository
from idleonwikibot.repos._core.combined import with_overrides
from idleonwikibot.repos._core.declared import Declared
from idleonwikibot.repos._core.join import Join, file_joins
from idleonwikibot.repos._core.override_joins import JoinOverride


@dataclass(frozen=True)
class Grouped:
    """``over``'s rows grouped by their field ``by``, each group's rows held under ``into``.

    Reads:
        One repository's rows and the field they are grouped by.
    Gives:
        The declaration a `GroupedRepo` builds from: each value's rows under ``into``.
    Use when:
        A `GroupedRepo` declares what it groups.
    Not when:
        The rows group in the raw section itself (`Section` with ``grouped=True``).
    Example:
        ``grouped = Grouped(ArcadeBucketRewardRepo, by="tier", into="rewards")`` (`ArcadeBucketRepo`).
    """

    over: type[AnyRepository]
    by: str
    into: str


class GroupedRepo[G: Model](Repository[G]):
    """A grouping of another repository's rows (:class:`Grouped`), one row per value, in first-seen order.

    Reads:
        Another repository's rows (its `Grouped`), and override files' tables joined on each group (`Join` with
        ``table=``).
    Gives:
        One ``G`` row per value of the grouping field, in first-seen order, its rows held under ``into``.
    Use when:
        Several rows describe one thing (a bucket's rewards) and the page lists them together.
    Not when:
        Each thing has one row in each table (`Combined`).
    Example:
        ``class ArcadeBucketRepo(GroupedRepo[ArcadeBucketRow]): grouped = Grouped(ArcadeBucketRewardRepo, by="tier",
        into="rewards")``.
    """

    grouped: ClassVar[Grouped]
    #: Override files' tables joined onto each group (`Join` with ``table=``), each checked against the build.
    joins: ClassVar[tuple[Join, ...]] = ()
    overrides: ClassVar[tuple[JoinOverride, ...]] = ()
    over: AnyRepository

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        Declared.wire(cls, cls.grouped.over)
        kept, cls.overrides = file_joins(cls.joins, cls.overrides)
        if kept:
            raise TypeError(f"{cls.__name__}: a grouping joins override files only; a repository is joined in a Combined")

    def build(self) -> None:
        declared = self.grouped
        groups: dict[str, tuple[object, list[Model]]] = {}
        for row in self.over.as_list:
            value = field_value(row, declared.by)
            groups.setdefault(str(value), (value, []))[1].append(row)
        model = self.model_class()
        made = [(key, group_row(model, declared.by, value, declared.into, rows)) for key, (value, rows) in groups.items()]
        if self.overrides:
            name = type(self).__name__
            made = [(key, row) for key, _, row in with_overrides(made, self.overrides, model,
                                                                 lambda broken: self.version.problem(f"{name}: {broken}"))]
        for key, row in made:
            if self.is_row(row):
                self.add(key, row)
