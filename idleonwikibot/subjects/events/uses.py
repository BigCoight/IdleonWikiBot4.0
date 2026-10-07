"""What an event item's own use rolls, from one build's inventory code.

`ItemUseOutcomeRepo` gives one row per outcome: an item, or an account slot the
use raises (the Skeleton Key's Prisma Bubbles, Cosmic Balls and Gold Balls),
with its chance. A quantity the code computes is not reduced to a number here:
the row says so (``computed``) and a page writes that the amount varies, rather
than a figure the game does not state.

Refused: a row behind a state test, which has no unconditional chance, and a
slot no ``[[currency]]`` names.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.misc.item_use_outcome_repo import ItemUseOutcomeRepo


class UseRefused(ValueError):
    """An item use this cannot draw without guessing."""


def use_table(
    edition: Source, names: Source, item: str, shown: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """The outcomes of using ``item`` in ``edition``'s build.

    Raises:
        UseRefused: See the module's docstring.
    """
    rows = [row for row in edition.repo(ItemUseOutcomeRepo).as_list if row.used == item]
    if not rows:
        raise UseRefused(f"{item}: no use in {edition.version.version}")
    out: list[dict[str, Any]] = []
    for row in rows:
        if row.states:
            raise UseRefused(f"{item} outcome {row.index}: behind a state test: {row.states}")
        entry: dict[str, Any] = {"chance": float(row.chance) if row.chance is not None else None}
        if row.account_slot is not None:
            if str(row.account_slot) not in shown:
                raise UseRefused(f"{item} outcome {row.index}: slot {row.account_slot} has no currency")
            entry["slot"] = str(row.account_slot)
        elif row.item is not None:
            entry["id"] = row.item
            entry["name"] = names.item_name(row.item)
        else:
            raise UseRefused(f"{item} outcome {row.index}: neither an item nor a slot")
        if row.quantity_computed is not None:
            entry["computed"] = True
        elif row.quantity_low is not None:
            entry["low"], entry["high"] = _number(row.quantity_low), _number(row.quantity_high)
        else:
            entry["quantity"] = _number(row.quantity if row.quantity is not None else 1)
        if row.times is not None:
            entry["times"] = _number(row.times)
        elif row.times_low is not None and row.times_high is not None:
            entry["timesLow"], entry["timesHigh"] = _number(row.times_low), _number(row.times_high)
        out.append(entry)
    return {"item": names.item_name(item), "itemId": item, "rows": out}


def _number(value: object) -> int | float:
    number = float(value)  # type: ignore[arg-type]
    return int(number) if number.is_integer() else number
