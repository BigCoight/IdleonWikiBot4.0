"""A row's field as a Cargo store declares it."""

from __future__ import annotations

from collections.abc import Mapping

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.curves import whole

#: What a stored field holds: a whole number, a figure, or text.
type Stored = int | float | str


def item_field(field: str, value: object) -> dict[str, Stored]:
    """One field of an item's row, or nothing where it holds nothing.

    A nested block is skipped: those are tables of their own. Everything else is written as the kind Cargo
    declares: a whole number as a number, anything else as the text it renders to (an enum written straight out
    reaches the page as ``TypeGen.dQuest``). A false flag is left off where a zero is kept: a source that is not
    worked out at runtime has nothing to say about it, and 6,174 of 6,284 source rows are false.
    """
    if value is None or value == "" or isinstance(value, dict | list):
        return {}
    if isinstance(value, bool):
        return {field: 1} if value else {}
    if isinstance(value, int):
        return {field: value}
    if isinstance(value, float):
        return {field: whole(value)}
    return {field: str(value)}


def nested(block: Mapping[str, Json], name: str) -> dict[str, Json]:
    """An item block's nested object ``name`` (a card's ``cardData``, a stamp's ``scaling``), or nothing where it
    holds none: each nested object is a Cargo table of its own."""
    found = block.get(name)
    return found if isinstance(found, dict) else {}


def nested_entries(block: Mapping[str, Json], name: str) -> list[dict[str, Json]]:
    """An item block's list of objects ``name`` (a trap box's ``times``), each a row of its own table."""
    found = block.get(name)
    return [one for one in found if isinstance(one, dict)] if isinstance(found, list) else []
