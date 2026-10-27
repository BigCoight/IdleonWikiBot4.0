"""One row of a published table, typed: its fields are the data page's keys, in order.

A subject declares a table's row model (``Table(rows=..., row=...)``) and the data page is
written from it: a misspelt field is a type error, not a key no module reads. A field's name is
the Python spelling of its key (``max_bonus`` publishes ``maxBonus``). **A field at its declared
default is left out** of the row (no items, no history, no note); a field with no default is always
written, None as null. An
:class:`ItemId` is published as the item's name, a curve as ``Module:PerLevel``'s shape.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any, Self

from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.types import ItemId


class Row[S: BaseModel](BaseModel):
    """A row of a table a subject publishes, made from ``S``, a View's or a repository's row (``Row[BaseModel]`` for
    a row only ever nested in another)."""

    model_config = ConfigDict(frozen=True, extra="forbid", alias_generator=to_camel, populate_by_name=True,
                              arbitrary_types_allowed=True)

    @classmethod
    def of(cls, one: S, source: Source) -> Self:
        """The row for one of the table's source rows: its fields of the same names. A row model
        with a display-only column of its own derives it here, from the typed row."""
        return cls.model_validate(one, from_attributes=True)

    def published(self, item_name: Callable[[str], str]) -> dict[str, Any]:
        """The row as the data page carries it: its fields by their keys, in field order, those
        at their declared default left out."""
        return {
            (info.alias or name): _published(getattr(self, name), item_name)
            for name, info in type(self).model_fields.items()
            if info.is_required() or getattr(self, name) != info.get_default(call_default_factory=True)
        }


def _published(value: Any, item_name: Callable[[str], str]) -> Any:
    if isinstance(value, Row):
        return value.published(item_name)
    if isinstance(value, ItemId):
        return item_name(value)
    if isinstance(value, (list, tuple)):
        return [_published(one, item_name) for one in value]
    return value
