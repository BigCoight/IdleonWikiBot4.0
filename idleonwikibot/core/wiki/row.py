"""One row of a published table, typed: its fields are the data page's keys, in order.

A subject declares a table's row model (``Table(rows=..., row=...)``) and the data page is
written from it: a misspelt field is a type error, not a key no module reads. A field's name is
the Python spelling of its key (``max_bonus`` publishes ``maxBonus``). **A field at its declared
default is left out** of the row (no items, no history, no note); a field with no default is always
written, None as null; a field marked `WRITTEN` is written at its default too. An
:class:`ItemId` is published as the item's name, a :class:`MonsterId` as the monster's, a :class:`QuestKey` with its NPC's page title, a :class:`Currency` as its item's name or its own, a curve as ``Module:PerLevel``'s shape (a counted one with its counter and offset inside it), a map
of values each through the writer.
"""

from __future__ import annotations

from collections.abc import Callable, Collection
from contextvars import ContextVar
from typing import ClassVar, Protocol, Self, TypeIs, runtime_checkable

from pydantic import BaseModel, ConfigDict, JsonValue, PrivateAttr
from pydantic.alias_generators import to_camel
from pydantic.fields import FieldInfo

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.curves import Figure, PerLevel, fitted_curve
from idleonwikibot.core.wiki.rule_pricing import written, written_formula
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.counted_curve import CountedCurve
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.currency import Currency
from idleonwikibot.models._core.field_reads import (
    RowParts,
    dumped_as_written,
    field_value,
    held_types,
    is_items,
    is_list,
    is_map,
)
from idleonwikibot.models._core.rule_price import RuleFormula, RulePrice
from idleonwikibot.models._core.types import ItemId, MonsterId, QuestKey

#: The packages holding row models (``models/``, a Combined's row beside it in ``repos/``, a view's in ``views/``),
#: as against the facts' records.
ROW_MODELS = ("idleonwikibot.models.", "idleonwikibot.repos.", "idleonwikibot.views.")

#: A field the page writes even at its default, as null (``Field(default=None, json_schema_extra=WRITTEN)``): a joined
#: column, which defaults to None, that the page carries on every row.
WRITTEN: dict[str, JsonValue] = {"written": True}

#: The build a row is being written from, for a column the writer reads the build for (a priced rule).
_writing: ContextVar[Source] = ContextVar("writing")


class Row[S: BaseModel = BaseModel](BaseModel):
    """A row of a table a subject publishes, made from ``S``, a View's or a repository's row."""

    model_config = ConfigDict(frozen=True, extra="forbid", alias_generator=to_camel, populate_by_name=True,
                              arbitrary_types_allowed=True, from_attributes=True)
    #: Whether the row adds display columns over its source's row (`Shown`) rather than replacing it.
    shown: ClassVar[bool] = False

    @classmethod
    def of(cls, one: S, source: Source, **given: object) -> Self:
        """The row for one of the table's source rows: its fields of the same names, a field of
        rows (one, or a list) made by that row's own ``of``. A row model with a display-only
        column of its own derives it here, from the typed row, and hands it in ``given``."""

        def made(name: str, value: object) -> object:
            nested = _nested_row(cls.model_fields[name])
            if nested is None:
                return value
            if is_list(value):
                return [nested.of(_source_row(one), source) for one in value]
            return nested.of(_source_row(value), source)

        return cls.model_validate(RowParts(one, cls.model_fields, made, given), from_attributes=True)

    @classmethod
    def columns(cls) -> frozenset[str]:
        """The page's columns the row writes, by their keys."""
        return frozenset(info.alias or to_camel(name) for name, info in cls.model_fields.items())

    def published(self, item_name: Callable[[str], str], written: Collection[str] = ()) -> dict[str, Json]:
        """The row as the data page carries it (:func:`published_model`)."""
        return published_model(self, item_name, written)


class Shown[S: BaseModel = BaseModel](Row[S]):
    """Columns derived for display over a repository's or a view's row ``S``: the row is published as it
    stands, then these fields after it. Its ``of`` derives them from the typed row; it repeats none of the row's.

    Reads:
        A table's or block's typed source row ``S``.
    Gives:
        The source row as it stands, then the display columns the `Shown` row declares (owning those names).
    Use when:
        A page needs a column the row does not hold: words a page writes, a spaced text, a label.
    Not when:
        The column is game data (a field of the repository's model) or a join (`Join`, `JoinedView`).
    Example:
        ``class BonusShown(d.Shown[BonusListingRow]): name: str; text: str = ""`` (`Bonuses`).
    """

    shown: ClassVar[bool] = True
    #: The source row the columns are derived over, published before them.
    _source: S | None = PrivateAttr(default=None)

    @classmethod
    def of(cls, one: S, source: Source, **given: object) -> Self:
        row = super().of(one, source, **given)
        row._source = one
        return row

    def source_row(self) -> BaseModel | None:
        """The source row the columns are derived over; None for a row made without one."""
        return self._source

    def published(self, item_name: Callable[[str], str], written: Collection[str] = ()) -> dict[str, Json]:
        """The source row as it stands, then the display columns; a column the row declares is its own, so the
        source row's of that name is not carried, even where this row leaves it out at its default. A `Shown`
        row nested in another (a monster's drops) is published so too."""
        own = published_model(self, item_name, written)
        if self._source is None:
            return own
        owned = self.columns()
        return {name: value for name, value in published_model(self._source, item_name, written).items()
                if name not in owned} | own



class Published(Protocol):
    """A row model's row as a table publishes it (`Row`)."""

    def published(self, item_name: Callable[[str], str], written: Collection[str] = ()) -> dict[str, Json]: ...


class ShownOf[R](Protocol):
    """A `Shown` row model over rows ``R``: the page's columns it owns, and its row over each of ``R``."""

    def columns(self) -> frozenset[str]: ...

    def of(self, one: R, source: Source, /) -> Published: ...


def published[R: BaseModel](one: R, shown: ShownOf[R] | None, source: Source,
                            written: Collection[str] = ()) -> dict[str, Json]:
    """A source row as the page carries it: as it stands, then a `Shown` row's display columns (`Shown.published`);
    the fields ``written`` names written at their default too."""
    _writing.set(source)
    if shown is None:
        return published_model(one, source.item_name, written)
    return shown.of(one, source).published(source.item_name, written)


def published_model(model: BaseModel, item_name: Callable[[str], str], written: Collection[str] = ()) -> dict[str, Json]:
    """A model as the data page carries it: its fields by their keys, in field order, each through
    the writer, those at their declared default or excluded (``Field(exclude=True)``) left out (but those
    ``written`` names, a page's module reading the key on every row), then its derived values."""
    out: dict[str, Json] = {}
    for name, info in type(model).model_fields.items():
        if info.exclude:
            continue  # held for the row's derived values (Field(exclude=True)), not a value the page carries
        value = field_value(model, name)
        default: object = info.get_default(call_default_factory=True)
        if info.is_required() or value != default or info.json_schema_extra == WRITTEN or name in written:
            out[info.alias or to_camel(name)] = _published(value, item_name)
    if isinstance(model, Derives):
        # A game value the row works out from its fields (an item's share of a reward) is published as one.
        out |= {to_camel(name): _published(value, item_name) for name, value in model.derived().items()}
    return out


@runtime_checkable
class Derives(Protocol):
    """A row that works values out from its own fields (``derived``), each published beside them."""

    def derived(self) -> dict[str, object]: ...


def _nested_row(info: FieldInfo) -> type[Row] | None:
    """The row model a field holds, alone or in a list."""
    return next((one for one in held_types(info) if _is_row_model(one)), None)


def _is_row_model(one: object) -> TypeIs[type[Row]]:
    """Whether ``one`` is a row model."""
    return isinstance(one, type) and issubclass(one, Row)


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
    if isinstance(value, RuleFormula):
        return written_formula(value, _writing.get())
    if isinstance(value, LevelCurve):
        drawn = fitted_curve(value)
        return None if drawn is None else _plain(drawn.published())
    if isinstance(value, CountedCurve):
        counted = fitted_curve(value.curve)
        if counted is None:
            return None
        grows: dict[str, str | Figure] = {"counter": value.counter} if value.counter != "level" else {}
        return _plain(counted.published() | grows | ({"offset": value.offset} if value.offset else {}))
    if isinstance(value, PerLevel):
        return _plain(value.published())
    if isinstance(value, Currency):
        # Before the row models: a currency is a model, but a page names it.
        return value.published_as(item_name)
    if isinstance(value, Model) and type(value).__module__.startswith(ROW_MODELS):
        # A repository's row nested in another is written as a row: through the writer, defaults left out.
        return published_model(value, item_name)
    if isinstance(value, Model):
        # A fact's record a row carries whole (a rule's tests) is written as the game's facts write it.
        return _plain(dumped_as_written(value))
    if isinstance(value, ItemId):
        return item_name(value)
    if isinstance(value, QuestKey):
        return _writing.get().quest_key(value)
    if isinstance(value, MonsterId):
        return _writing.get().enemy_name(value)
    if is_items(value):
        return [_published(one, item_name) for one in value]
    if is_map(value):
        return {str(key): _published(one, item_name) for key, one in value.items()}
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
    if is_map(value):
        return {str(key): _plain(one) for key, one in value.items()}
    if is_items(value):
        return [_plain(one) for one in value]
    raise TypeError(f"Object of type {type(value).__name__} is not JSON serializable")
