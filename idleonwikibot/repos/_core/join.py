"""A join: one source's rows onto a combined or grouped repository's rows, by key, by field or by position.

The source is a repository, a rule run on each primary row (:mod:`~idleonwikibot.repos._core.rule_joins`) or an
override file's table; :func:`file_joins` hands an override file's join to the overrides machinery
(:mod:`~idleonwikibot.repos._core.override_joins`), where its claim is checked against each build.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field
from typing import Literal, TypeIs

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.field_reads import is_class
from idleonwikibot.models._core.override_row import OverrideFile
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.override_joins import JoinOverride, named_in
from idleonwikibot.repos._core.rule_joins import RuleDeclaration, is_rule


@dataclass(frozen=True)
class Join:
    """A source with one row per thing, joined onto the primary's rows: a repository, a rule run on each
    primary row, or an override file's ``table`` (its rows' fields ``take``, each row naming its row by ``by``;
    its claim, each row naming a row and each row named, is checked on every build).

    Reads:
        One source with one row per thing: a repository, a rule declaration (`Priced`, `Tested`, ...), or an
        override file's ``table``.
    Gives:
        Its fields on the combined row, under ``rename``'s names, or its row whole under ``into``.
    Use when:
        A `Combined` or a `JoinedView` takes a source's fields; a `GroupedRepo` an override file's table.
    Not when:
        The source holds several rows per thing (group them first: `GroupedRepo`), or it is a section (read it into
        a repository first: `Section`).
    Example:
        ``Join(GuildBonusScreenRepo, to="position", drop=("index",))``; ``Join(ArcadeBucketsFile, table="bucket",
        by="tier", take=("name",))``.
    """

    #: The source repository, a rule run on each primary row (its repository made with the combined one), or an
    #: override file.
    source: type[AnyRepository] | RuleDeclaration | type[OverrideFile]
    #: The primary's key for a source row's value, ``{}`` standing for the value.
    key: str = "{}"
    #: The source field holding the value; the source's own key when unset.
    by: str | None = None
    #: What the value names: the primary's key, or its position in the ordered rows.
    to: Literal["key", "position"] = "key"
    #: Field values a source row must hold to join (``{"page": 0}``).
    where: Mapping[str, Json] = field(default_factory=dict[str, Json])
    #: The source's fields left out: those that only repeat the key.
    drop: tuple[str, ...] = ()
    #: Source field -> its name in the combined row, for a name another source holds.
    rename: Mapping[str, str] = field(default_factory=dict[str, str])
    #: The field the source's row is held under whole, in place of its fields one by one.
    into: str | None = None
    #: Whether every primary row has a source row: one without is a problem.
    required: bool = False
    #: The primary row's field naming the source row's key, or a pattern over its fields (``"{repository}|{key}"``),
    #: or with ``to="position"`` a field naming its position in the source's rows; several primary rows may share one.
    on: str | None = None
    #: An override file's table, and the fields of its rows the combined row takes.
    table: str | None = None
    take: tuple[str, ...] = ()

    @property
    def repo(self) -> type[AnyRepository]:
        """The joined repository: the source, or the one made for its rule (:mod:`rule_joins`).

        Raises:
            TypeError: If read before the combined repository made it.
        """
        if is_rule(self.source):
            raise TypeError(f"{self.source.rule} is read before its combined repository made its repository")
        if is_override_file(self.source):
            raise TypeError(f"{self.source.__name__} is an override file: its join is the repository's override")
        return self.source

    def as_override(self, file: type[OverrideFile]) -> JoinOverride:
        """This join of an override file, as the overrides machinery reads it.

        Raises:
            TypeError: It names no table or no field its rows name their row by.
        """
        if self.table is None or self.by is None:
            raise TypeError(f"a join of {file.__name__} names its table= and by=")
        return JoinOverride(file, self.table, by=self.by, fields=self.take, key=self.key, on=self.on, rename=self.rename)

    def field(self) -> str:
        """The field a rule's join fills: ``into``, else the one name it renames to."""
        named = self.into or next(iter(self.rename.values()), None)
        if named is None:
            raise TypeError(f"a joined {self.source!r} names no field (into= or rename=)")
        return named

    def fields(self) -> tuple[str, ...]:
        """The source model's fields the combined row takes, under their source names; none where it is held whole."""
        if self.into is not None:
            return ()
        model = self.repo.model_class()
        return tuple(name for name in model.model_fields if name not in self.drop)

    def named(self, name: str) -> str:
        """``name``'s field in the combined row."""
        return named_in(self.rename, name)

    def matched[T](self, rows: Mapping[str, T], read: Callable[[T, str], object], primary: list[str | None]) -> dict[str, str]:
        """The source key of each of ``rows``, under the primary's key it joins.

        ``primary`` is the primary's keys in its order (``None`` for a
        placeholder). A row whose value names no primary row is returned under
        ``"?<source key>"``, for the caller to report.
        """
        keys = set(filter(None, primary))
        found: dict[str, str] = {}
        for key, row in rows.items():
            if any(read(row, name) != value for name, value in self.where.items()):
                continue
            value = key if self.by is None else read(row, self.by)
            target: str | None = None
            if self.to == "position":
                at = position_of(value)
                target = primary[at] if at is not None and 0 <= at < len(primary) else None
            elif value is not None:
                target = self.key.format(value)
                target = target if target in keys else None
            found[target if target is not None else f"?{key}"] = key
        return found


def position_of(value: object) -> int | None:
    """``value`` as a position, or ``None`` for one that is not a whole number."""
    if not isinstance(value, (int, float, str)):
        return None
    try:
        return int(value) if float(value) == int(value) else None
    except ValueError:
        return None


def is_override_file(source: object) -> TypeIs[type[OverrideFile]]:
    """Whether a join's source is an override file."""
    return is_class(source) and issubclass(source, OverrideFile)


def file_joins(joins: Sequence[Join], overrides: Sequence[JoinOverride]) -> tuple[tuple[Join, ...], tuple[JoinOverride, ...]]:
    """The joins of repositories and rules, and the overrides with each override file's join among them.

    Raises:
        TypeError: An override file's join names no table.
    """
    kept: list[Join] = []
    found = [*overrides]
    for one in joins:
        if not is_override_file(one.source):
            kept.append(one)
            continue
        found.append(one.as_override(one.source))
    return tuple(kept), tuple(found)
