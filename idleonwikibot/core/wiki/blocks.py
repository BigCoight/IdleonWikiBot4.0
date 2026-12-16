"""What a page publishes beside its tables: keyed maps and values a module reads by name.

A `Keyed` is a map of rows at the page's top level (``"bonuses": {"+1 Slab": {...}}``); a `Values` is
one block of the page's own values (``_tables.values.values``), each over its own repository or
`Sampled`. Both publish the source's rows as they stand (:func:`core.wiki.row.published`); a row model
is named only to add a column derived for display (`Shown`).

**A block's form is declared**: ``key=`` keys the rows by a field (the field leaves the row),
``group=`` gathers them in lists by a field, ``where=`` keeps the rows whose field holds, ``order=``
sorts them by fields, and ``under=`` is the dotted path the block sits at (``harp.notes``), so several
blocks share one key a module reads (``T.values('Caverns', 'values').harp``).
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import KW_ONLY, dataclass
from operator import attrgetter
from typing import Never

from pydantic import BaseModel
from pydantic.alias_generators import to_camel

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.row import Shown, published, shown_row
from idleonwikibot.core.wiki.sampled import Sample, Sampled, Series
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject_values import published_value
from idleonwikibot.core.wiki.table import RowOf, Where
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.field_reads import field_value, is_model
from idleonwikibot.repos._core.base import AnyRepository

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


def rows_from(source: Source, rows: Rows, where: Where | None = None,
              order: str | tuple[str, ...] | None = None) -> Sequence[Model]:
    """A declared source's rows: a `Sampled`'s steps or series, else a repository's in its order; only
    those whose ``where`` fields all hold, sorted by ``order`` where one is declared."""
    found: list[Model]
    if isinstance(rows, Sampled):
        sampled: list[Sample] | list[Series] = rows.rows(source)
        found = [*sampled]
    else:
        found = [one for _key, one in source.repo(rows).items()]
    if where is not None:
        paths = (where,) if isinstance(where, str) else where
        found = [one for one in found if all(holds(one, path) for path in paths)]
    return found if order is None else sorted(found, key=attrgetter(*((order,) if isinstance(order, str) else order)))


@dataclass(frozen=True)
class Keyed:
    """A map of rows by key a page publishes at its top level, where its modules read a row by its
    key rather than draw a table.

    Args:
        rows: The repository (or `Sampled`) whose rows it holds.
        key: The row field each is keyed by; the row holds it no more.
        row: A row model adding a display column (`Shown`).
        order: The field (or fields) the rows are ordered by, where it is not the source's order.
    """

    rows: Rows
    _: KW_ONLY
    key: str
    row: type[Shown] | None = None
    order: str | tuple[str, ...] | None = None

    def published(self, source: Source) -> dict[str, Json]:
        return _keyed([_page_row(one, self.row, source) for one in rows_from(source, self.rows, order=self.order)], self.key)


@dataclass(frozen=True)
class Values:
    """One block of a page's own values, published once under ``_tables.values.values``.

    Args:
        rows: The repository (or `Sampled`) the block holds.
        key: Rows keyed by this field; ``group``: gathered in lists by this field; neither, a list.
        under: The dotted path the block sits at; the attribute's name, camel-cased, by default.
        row: A row model adding a display column (`Shown`), typed by the block's rows.
        where: Only the rows whose field of this name holds (``made``), or whose fields all hold.
        order: The field (or fields) the rows are ordered by, where it is not the source's order.
    """

    rows: Rows
    _: KW_ONLY
    key: str | None = None
    group: str | None = None
    under: str | None = None
    row: RowOf[Never] | None = None
    where: Where | None = None
    order: str | tuple[str, ...] | None = None

    def published(self, source: Source) -> Json:
        rows = [_page_row(one, shown_row(self.row), source) for one in rows_from(source, self.rows, self.where, self.order)]
        if self.key is not None:
            return _keyed(rows, self.key)
        if self.group is not None:
            field = to_camel(self.group)
            grouped: dict[str, Json] = {}
            for one in rows:
                held = grouped.setdefault(str(one.pop(field)), [])
                if isinstance(held, list):
                    held.append(one)
            return grouped
        listed: list[Json] = [*rows]
        return listed


def values_table(source: Source, blocks: dict[str, Values], held: Json = None) -> dict[str, Json]:
    """Every `Values` block of a subject, each at its path, as the page's ``values`` table, beside the
    values a declared ``values`` table (``held``) already publishes; a block at a path it holds refuses."""
    kept = held.get("values") if isinstance(held, dict) else None
    out: dict[str, Json] = dict(kept) if isinstance(kept, dict) else {}
    for name, block in blocks.items():
        *parents, last = (block.under or to_camel(name)).split(".")
        at = out
        for one in parents:
            inner = at.setdefault(one, {})
            if not isinstance(inner, dict):
                raise TypeError(f"{name}: {one} is a value, not a block, on this page")
            at = inner
        if last in at:
            raise ValueError(f"{name}: the page's values already hold {block.under or to_camel(name)}")
        at[last] = block.published(source)
    return {"key": "key", "values": out, "rows": [], "fields": []}


def _page_row(one: BaseModel, row: type[Shown] | None, source: Source) -> dict[str, Json]:
    """A row as the page carries it: published, each value as the page writes it (whole numbers whole)."""
    return {name: _page_value(value) for name, value in published(one, row, source).items()}


def _page_value(value: Json) -> Json:
    written: Json = published_value(value)
    return written


def _keyed(rows: list[dict[str, Json]], key: str) -> dict[str, Json]:
    field = to_camel(key)
    return {str(one.pop(field)): one for one in rows}
