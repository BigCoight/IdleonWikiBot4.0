"""The most levels a game row can be raised to, by the field its row holds them in."""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from pydantic import BaseModel

from idleonwikibot.models._core.field_reads import is_model, own_attributes

#: The fields a row holds its most levels in, each a path of fields.
MOST_FIELDS = (("max_level",), ("bonus", "most"), ("most",), ("max_purchases",))


@runtime_checkable
class RaisesLevels(Protocol):
    """A repository whose rows' most levels other things raise (`LegendTalentRepo`)."""

    def raised_levels(self, key: str) -> int: ...


def _held(row: BaseModel, path: tuple[str, ...]) -> object:
    held: object = row
    for name in path:
        held = own_attributes(held).get(name) if is_model(held) else None
    return held


def held_levels(row: BaseModel) -> int | None:
    """The most levels ``row`` holds, or None where it holds none."""
    for path in MOST_FIELDS:
        value = _held(row, path)
        if isinstance(value, int | float) and not isinstance(value, bool) and value > 0:
            return int(value)
    return None


def raised(repository: object, key: str) -> int:
    """How many levels other things raise row ``key`` of ``repository`` by (`RaisesLevels`)."""
    return repository.raised_levels(key) if isinstance(repository, RaisesLevels) else 0
