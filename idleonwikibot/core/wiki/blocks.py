"""What a page publishes beside its tables: keyed maps and values a module reads by name.

A `Keyed` is a map of rows at the page's top level (``"bonuses": {"+1 Slab": {...}}``); a `Values` is
one block of the page's own values (``_tables.values.values``), each over its own repository or
`Sampled`. Both publish the source's rows as they stand (:func:`core.wiki.row.published`); a row model
is named only to add a column derived for display (`Shown`).

**A block's form is declared**: ``key=`` keys the rows by a field (the field leaves the row),
``group=`` gathers them in lists by a field, ``where=`` keeps the rows whose field holds, ``order=``
sorts them by fields, ``under=`` is the dotted path the block sits at (``harp.notes``), so several
blocks share one key a module reads (``T.values('Caverns', 'values').harp``), and ``names=`` gives a
field the key a module reads it by. A one-row block at ``under=""`` spreads its fields at the root.
"""

from __future__ import annotations

import dataclasses
from collections.abc import Mapping, Sequence
from dataclasses import KW_ONLY, dataclass
from operator import attrgetter
from typing import overload

from pydantic import BaseModel
from pydantic.alias_generators import to_camel

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.row import ShownOf, published
from idleonwikibot.core.wiki.sampled import Sample, Sampled, Series
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject_values import published_value
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.field_reads import field_value, is_model
from idleonwikibot.repos._core.base import AnyRepository, Repository

#: A block's source: a repository class, or a `Sampled` range over stepped rules.
type Rows = type[AnyRepository] | Sampled


def holds(one: BaseModel, path: str) -> bool:
    """Whether ``one``'s field at the dotted ``path`` holds (is truthy); a step that is not a model does not."""
    held: object = one
    for part in path.split("."):
        if not is_model(held):
            return False
        held = field_value(held, part)
    return bool(held)


#: The fields a row must hold to be kept: one, or several that must all hold; each may be a dotted path
#: into a held model (``detail.real``).
type Where = str | tuple[str, ...]


@overload
def rows_from[R: Model](source: Source, rows: type[Repository[R]], where: Where | None = None,
                            order: str | tuple[str, ...] | None = None) -> Sequence[R]: ...
@overload
def rows_from(source: Source, rows: Sampled, where: Where | None = None,
              order: str | tuple[str, ...] | None = None) -> Sequence[Sample | Series]: ...
@overload
def rows_from(source: Source, rows: Rows, where: Where | None = None,
              order: str | tuple[str, ...] | None = None) -> Sequence[Model]: ...
def rows_from[R: Model](source: Source, rows: type[Repository[R]] | Rows, where: Where | None = None,
                            order: str | tuple[str, ...] | None = None) -> Sequence[R] | Sequence[Model]:
    """A declared source's rows: a `Sampled`'s steps or series, else a repository's in its order, typed as
    it holds them; only those whose ``where`` fields all hold (a dotted path reads a held model's field),
    sorted by ``order`` where one is declared (``"-<field>"``: largest first, rows that tie keeping their order)."""
    if isinstance(rows, Sampled):
        sampled: list[Sample] | list[Series] = rows.rows(source)
        steps: list[Sample | Series] = [*sampled]
        return _kept(steps, where, order)
    return _kept([one for _key, one in source.repo(rows).items()], where, order)


def _kept[M: BaseModel](found: Sequence[M], where: Where | None, order: str | tuple[str, ...] | None) -> Sequence[M]:
    if where is not None:
        paths = (where,) if isinstance(where, str) else where
        found = [one for one in found if all(holds(one, path) for path in paths)]
    if order is None:
        return found
    descending = isinstance(order, str) and order.startswith("-")
    fields = (order.removeprefix("-"),) if isinstance(order, str) else order
    return sorted(found, key=attrgetter(*fields), reverse=descending)


@dataclass(frozen=True)
class Keyed[R: Model = Model]:
    """A map of rows by key a page publishes at its top level, where its modules read a row by its
    key rather than draw a table.

    Args:
        rows: The repository or View whose rows it holds.
        key: The row field each is keyed by; the row holds it no more. Several fields key maps within
            maps, the first outermost (a glyph by font, then character). None for a repository of
            one row, published as that row's fields (the two pictures a vial is drawn between).
        group: Rows gathered in lists by ``key`` rather than one row per key (a drop table's drops).
        value: The one field each key holds, published as the key's value rather than a row
            (a screen's font by the screen's name).
        where: Only the rows whose field of this name holds.
        under: The page's key for the map, where it is not the attribute's name (one a `Subject` holds: ``tables``).
        row: A row model adding a display column (`Shown`).
        order: The field (or fields) the rows are ordered by, where it is not the source's order.
        hidden: The row's fields the page does not carry: what tells a row apart in its repository
            and no module reads (the row a bonus is read from).

    Reads:
        A repository or view, its rows typed ``R``, and an optional `Shown` row over them.
    Gives:
        A map of rows by a field at the page's top level (the field leaves the row).
    Use when:
        A module reads rows by name (``{{BonusModifiers|bonuses=...}}``).
    Not when:
        The module draws a table (`Table`) or reads page values (`Values`).
    Example:
        ``bonuses = d.Keyed(bonus_views.BonusListing, key="name", row=BonusShown, hidden=(...))`` (`Bonuses`).
    """

    rows: type[Repository[R]]
    _: KW_ONLY
    key: str | tuple[str, ...] | None
    group: bool = False
    value: str | None = None
    where: str | None = None
    under: str | None = None
    row: ShownOf[R] | None = None
    order: str | tuple[str, ...] | None = None
    hidden: tuple[str, ...] = ()

    def published(self, source: Source) -> dict[str, Json]:
        dropped = {to_camel(one) for one in self.hidden}
        rows = [{name: value for name, value in page_row(one, self.row, source).items() if name not in dropped}
                for one in rows_from(source, self.rows, self.where, self.order)]
        if isinstance(self.key, tuple):
            return _nested(rows, self.key, self.value)
        if self.key is not None:
            return _grouped(rows, self.key) if self.group else _keyed(rows, self.key, self.value)
        if len(rows) != 1:
            raise ValueError(f"{self.rows}: a keyless block publishes one row, not {len(rows)}")
        return rows[0]


@dataclass(frozen=True)
class Values[R: Model = Model]:
    """One block of a page's own values, published once under ``_tables.values.values``.

    Args:
        rows: The repository (or `Sampled`) the block holds.
        key: Rows keyed by this field; ``group``: gathered in lists by this field; neither, a list.
        under: The dotted path the block sits at; the attribute's name, camel-cased, by default.
        row: A row model adding a display column (`Shown`), typed by the block's rows.
        where: Only the rows whose field of this name holds (``made``), or whose fields all hold.
        order: The field (or fields) the rows are ordered by, where it is not the source's order.
        one: The repository holds one row, published as that row's fields (the Harp's rules).
        table: The ``_tables`` entry the block is published in, where a module reads it by that name
            (``T.values('MasterclassDrops', 'drops')``); the block is then that entry's whole ``values``,
            or, where several blocks name it, each sits at its path in them. A table the subject declares
            keeps its rows.
        names: A field's key on the page, where it is not the field's name camel-cased.
        hidden: Fields of the rows the block leaves out (a source field a `Shown` row only reads).
        field: Each row's one field of this name, the block a list of them (a table's column heads).

    Reads:
        A repository or a `Sampled` range, and where the block sits under ``values``.
    Gives:
        One block of the page's own values: a list, a map by ``key=``, lists by ``group=``, or one row (``one=``).
    Use when:
        A module reads a grid or a set of values beside its tables.
    Not when:
        The rows are drawn as a table (`Table`) or read by name at the top level (`Keyed`).
    Example:
        ``well_opals = d.Values(d.Sampled((the_caverns.WellOpalCostRepo,), WELL_OPALS, offset=1),
        under="grids.wellOpals")``.
    """

    rows: type[Repository[R]] | Sampled
    _: KW_ONLY
    key: str | None = None
    group: str | None = None
    under: str | None = None
    row: ShownOf[R] | None = None
    where: Where | None = None
    order: str | tuple[str, ...] | None = None
    one: bool = False
    table: str | None = None
    names: Mapping[str, str] = dataclasses.field(default_factory=dict[str, str])
    hidden: Sequence[str] = ()
    field: str | None = None

    def published(self, source: Source) -> Json:
        rows = ([page_row(one, None, source) for one in rows_from(source, self.rows, self.where, self.order)]
                if isinstance(self.rows, Sampled)  # a sampled range's steps carry no display columns
                else [page_row(one, self.row, source) for one in rows_from(source, self.rows, self.where, self.order)])
        if self.hidden:
            left = {to_camel(name) for name in self.hidden}
            rows = [{name: value for name, value in one.items() if name not in left} for one in rows]
        if self.names:
            keys = {to_camel(name): key for name, key in self.names.items()}
            rows = [{keys.get(name, name): value for name, value in one.items()} for one in rows]
        if self.field is not None:
            column = to_camel(self.field)
            return [one[column] for one in rows]
        if self.one:
            return _only(rows, self.rows)
        if self.key is not None:
            return _keyed(rows, self.key)
        if self.group is not None:
            return _grouped(rows, self.group)
        listed: list[Json] = [*rows]
        return listed


def values_tables(source: Source, blocks: Mapping[str, Values[Model]]) -> dict[str, Json]:
    """Every `Values` block of a subject as the page's tables: a block naming its table (``table=``) is that
    table's values, the others each sit at its path in the ``values`` table."""
    tables: dict[str, dict[str, Values[Model]]] = {}
    for name, block in blocks.items():
        tables.setdefault(block.table or "values", {})[name] = block
    out: dict[str, Json] = {}
    for table, held in tables.items():
        only = next(iter(held.values()))
        whole = table != "values" and len(held) == 1 and only.under is None
        out[table] = _values_entry(only.published(source) if whole else _placed(source, held))
    return out


def with_values(table: Json, entry: Json, name: str) -> dict[str, Json]:
    """A declared table with a values-only entry's ``values`` where the table's own would sit: before the first
    of `AFTER_VALUES` it holds, else last. Where the table declares values of its own, the blocks' sit beside them.

    Raises:
        ValueError: If a block's path is one the table's own values already hold.
    """
    if not isinstance(table, dict) or not isinstance(entry, dict):
        raise TypeError(f"{name}: a table and its values are each a map")
    held, given = table.get("values"), entry["values"]
    if held is not None:
        if not isinstance(held, dict) or not isinstance(given, dict):
            raise TypeError(f"{name}: the table's values and its blocks' are each a map")
        clash = sorted(set(held) & set(given))
        if clash:
            raise ValueError(f"{name}: the page's values already hold {', '.join(clash)}")
        return {**table, "values": {**held, **given}}
    out: dict[str, Json] = {}
    for key, value in table.items():
        if key in AFTER_VALUES and "values" not in out:
            out["values"] = entry["values"]
        if key != "values":
            out[key] = value
    out.setdefault("values", entry["values"])
    return out


#: A table's keys its writer puts after its own values (``subject_declare``).
AFTER_VALUES = frozenset(("group", "atLevel", "last_row", "tabs", "sections", "head_rows", "highlight", "pageInput",
                          "columns", "rows", "body"))


def _values_entry(values: Json) -> dict[str, Json]:
    """A table of the page holding values only."""
    return {"key": "key", "values": values, "rows": [], "fields": []}


def _placed(source: Source, blocks: Mapping[str, Values[Model]]) -> dict[str, Json]:
    """The blocks each at its path (``under``, else its name camel-cased)."""
    out: dict[str, Json] = {}
    for name, block in blocks.items():
        if block.under == "":
            spread = block.published(source)
            if not isinstance(spread, dict):
                raise TypeError(f"{name}: a block at the root is one row, published as its fields")
            out |= spread
            continue
        *parents, last = (block.under or to_camel(name)).split(".")
        at = out
        for one in parents:
            inner = at.setdefault(one, {})
            if not isinstance(inner, dict):
                raise TypeError(f"{name}: {one} is a value, not a block, on this page")
            at = inner
        at[last] = block.published(source)
    return out


def page_row[R: BaseModel](one: R, row: ShownOf[R] | None, source: Source) -> dict[str, Json]:
    """A row as the page carries it: published, each value as the page writes it (whole numbers whole)."""
    return {name: _page_value(value) for name, value in published(one, row, source).items()}


def _page_value(value: Json) -> Json:
    written: Json = published_value(value)
    return written


def _grouped(rows: list[dict[str, Json]], by: str) -> dict[str, Json]:
    """The rows in lists by their field ``by``, which leaves each row, in first-seen order."""
    field = to_camel(by)
    grouped: dict[str, Json] = {}
    for one in rows:
        held = grouped.setdefault(str(one.pop(field)), [])
        if isinstance(held, list):
            held.append(one)
    return grouped


def _keyed(rows: list[dict[str, Json]], key: str, value: str | None = None) -> dict[str, Json]:
    """The rows by their field ``key``, which leaves each row; each key holding the field ``value`` alone
    where one is named."""
    field = to_camel(key)
    return {str(one.pop(field)): one if value is None else one[to_camel(value)] for one in rows}


def _nested(rows: list[dict[str, Json]], keys: tuple[str, ...], value: str | None) -> dict[str, Json]:
    """The rows in maps within maps, by each of ``keys`` in turn (the first outermost), in first-seen order."""
    *outer, last = (to_camel(one) for one in keys)
    nested: dict[str, Json] = {}
    for one in rows:
        at = nested
        for field in outer:
            inner = at.setdefault(str(one.pop(field)), {})
            if not isinstance(inner, dict):
                raise TypeError(f"{field}: a value, not a map, at {keys}")
            at = inner
        at[str(one.pop(last))] = one if value is None else one[to_camel(value)]
    return nested


def _only(rows: list[dict[str, Json]], source: Rows) -> dict[str, Json]:
    """The one row of a block, published as its fields.

    Raises:
        ValueError: If the source holds another number of rows.
    """
    if len(rows) != 1:
        raise ValueError(f"{source}: a one-row block publishes one row, not {len(rows)}")
    return rows[0]
