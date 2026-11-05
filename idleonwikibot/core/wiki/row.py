"""One row of a published table, typed: its fields are the data page's keys, in order.

A subject declares a table's row model (``Table(rows=..., row=...)``) and the data page is
written from it: a misspelt field is a type error, not a key no module reads. A field's name is
the Python spelling of its key (``max_bonus`` publishes ``maxBonus``). **A field at its declared
default is left out** of the row (no items, no history, no note); a field with no default is always
written, None as null. An
:class:`ItemId` is published as the item's name, a :class:`Currency` as its item's name or its own, a curve as ``Module:PerLevel``'s shape.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from contextvars import ContextVar
from typing import Self, TypeIs

from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel
from pydantic.fields import FieldInfo

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.curves import PerLevel, fitted_curve
from idleonwikibot.core.wiki.rule_pricing import written, written_formula
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.currency import Currency
from idleonwikibot.models._core.field_reads import (
    RowParts,
    dumped_as_written,
    field_value,
    held_types,
    is_class,
)
from idleonwikibot.models._core.rule_price import RuleFormula, RulePrice
from idleonwikibot.models._core.types import ItemId

#: The build a row is being written from, for a column the writer reads the build for (a priced rule).
_writing: ContextVar[Source] = ContextVar("writing")


class Row[S: BaseModel = BaseModel](BaseModel):
    """A row of a table a subject publishes, made from ``S``, a View's or a repository's row."""

    model_config = ConfigDict(frozen=True, extra="forbid", alias_generator=to_camel, populate_by_name=True,
                              arbitrary_types_allowed=True, from_attributes=True)

    @classmethod
    def of(cls, one: S, source: Source) -> Self:
        """The row for one of the table's source rows: its fields of the same names, a field of
        rows (one, or a list) made by that row's own ``of``. A row model with a display-only
        column of its own derives it here, from the typed row."""

        def made(name: str, value: object) -> object:
            nested = _nested_row(cls.model_fields[name])
            if nested is None:
                return value
            if _is_entries(value):
                return [nested.of(_source_row(one), source) for one in value]
            return nested.of(_source_row(value), source)

        return cls.model_validate(RowParts(one, cls.model_fields, made), from_attributes=True)

    def published(self, item_name: Callable[[str], str]) -> dict[str, Json]:
        """The row as the data page carries it (:func:`published_model`)."""
        return published_model(self, item_name)


class Shown[S: BaseModel = BaseModel](Row[S]):
    """Columns derived for display over a repository's row (``S``): the row is published as it stands,
    then these fields after it. Its ``of`` derives them from the row; it repeats none of the row's."""


def shown_row(row: object) -> type[Shown] | None:
    """``row`` where it is a row model adding display columns over the source's row (a subclass of
    `Shown`), else None."""
    return row if _is_shown(row) and row is not Shown else None


def published(one: BaseModel, shown: type[Shown] | None, source: Source) -> dict[str, Json]:
    """A source row as the page carries it: as it stands, then a `Shown` row's display columns."""
    _writing.set(source)
    row = published_model(one, source.item_name)
    return row if shown is None else row | shown.of(one, source).published(source.item_name)


def published_model(model: BaseModel, item_name: Callable[[str], str]) -> dict[str, Json]:
    """A model as the data page carries it: its fields by their keys, in field order, each through
    the writer, those at their declared default left out."""
    out: dict[str, Json] = {}
    for name, info in type(model).model_fields.items():
        value = field_value(model, name)
        default: object = info.get_default(call_default_factory=True)
        if info.is_required() or value != default:
            out[info.alias or to_camel(name)] = _published(value, item_name)
    return out


def _nested_row(info: FieldInfo) -> type[Row] | None:
    """The row model a field holds, alone or in a list."""
    for one in held_types(info):
        if _is_row_model(one):
            return one
    return None


def _is_shown(one: object) -> TypeIs[type[Shown]]:
    return is_class(one) and issubclass(one, Shown)


def _is_row_model(one: object) -> TypeIs[type[Row]]:
    return isinstance(one, type) and issubclass(one, Row)


def _is_entries(value: object) -> TypeIs[list[object] | tuple[object, ...]]:
    return isinstance(value, (list, tuple))


def _is_mapping(value: object) -> TypeIs[Mapping[object, object]]:
    return isinstance(value, Mapping)


def _source_row(value: object) -> Model:
    """A nested source row, which a nested row is made from."""
    if not isinstance(value, Model):
        raise TypeError(f"a nested row is made from a row, not {type(value).__name__}")
    return value


def _published(value: object, item_name: Callable[[str], str]) -> Json:
    if isinstance(value, Row):
        return value.published(item_name)
    if isinstance(value, RulePrice):
        return written(value, _writing.get())
    if isinstance(value, RuleFormula):
        return written_formula(value, _writing.get())
    if isinstance(value, LevelCurve):
        drawn = fitted_curve(value)
        return None if drawn is None else _plain(drawn.published())
    if isinstance(value, PerLevel):
        return _plain(value.published())
    if isinstance(value, Model):
        # A game model a row carries whole (a rule's tests) is written as the game's facts write it.
        return _plain(dumped_as_written(value))
    if isinstance(value, ItemId):
        return item_name(value)
    if isinstance(value, Currency):
        return value.published_as(item_name)
    if _is_entries(value):
        return [_published(one, item_name) for one in value]
    return _plain(value)


def _plain(value: object) -> Json:
    """A value as JSON holds it, as the page's writer writes it (a curve as its data).

    Raises:
        TypeError: For a value JSON cannot hold.
    """
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    if isinstance(value, PerLevel):
        return _plain(value.published())
    if _is_mapping(value):
        return {str(key): _plain(one) for key, one in value.items()}
    if _is_entries(value):
        return [_plain(one) for one in value]
    raise TypeError(f"Object of type {type(value).__name__} is not JSON serializable")
