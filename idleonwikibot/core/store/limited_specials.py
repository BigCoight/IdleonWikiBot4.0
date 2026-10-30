"""The gem shop's Limited Specials one build sells, as its history records it.

Limited Specials is one panel of the gem shop's grid (`MTXinfo`), eight slots,
named in `overrides/tables/gem_shop.toml`. **A build holds only its current
lineup**: the next lineup is written over the same slots, so a past lineup is
known only from a build that sold it, and each capture's is kept in
``exported/history/limited_specials.json`` (:mod:`core.store.history`).

A lineup is the panel's slots as the build holds them, each the shop's raw row,
so a later build's rename or reprice leaves it as it was. Only slots the shop
sells are kept: one shipped as ``NAME_OF_ITEM``, or naming the item ``Blank``,
is padding or a slot being held (`GemShopItem.sold`). A build whose panel sells
nothing -- every build before the panel existed -- has an empty lineup.

The periods across builds are read by
:class:`~repos.misc.limited_specials_history_repo.LimitedSpecialsHistoryRepo`.
"""

from __future__ import annotations

import json
from pathlib import Path

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models.account.gem_shop.gem_shop_item import (
    EMPTY_SLOT,
    NO_ITEM,
    GemShopItem,
)
from idleonwikibot.models.account.gem_shop.limited_specials_period import LineupSlot
from idleonwikibot.repos._core.overrides import load

#: The section holding the gem shop's grid: groups of lists of slots.
SECTION = "MTXinfo"

#: The panel's name in `gem_shop.toml`, which says where in the grid it is.
PANEL = "Limited Specials"

#: The row's columns read to decide whether a slot is sold.
ITEM, NAME = 0, 1


def panel() -> tuple[int, int]:
    """(group, list) of the Limited Specials panel in `MTXinfo`.

    Raises:
        LookupError: If `gem_shop.toml` names no such panel.
    """
    for one in load("gem_shop").get("section", []):
        names = [str(name) for name in one["names"]]
        if PANEL in names:
            return int(one["group"]), names.index(PANEL)
    raise LookupError(f"gem_shop.toml names no {PANEL!r} panel")


def lineup(mtx_info: list[list[list[list[str]]]]) -> list[LineupSlot] | None:
    """The slots the panel sells in one build, from its `MTXinfo`; None if it sells none."""
    group, position = panel()
    lists = mtx_info[group] if len(mtx_info) > group else []
    slots = lists[position] if len(lists) > position else []
    sold = [
        LineupSlot(slot=index + 1, row=list(row))
        for index, row in enumerate(slots)
        if len(row) > NAME and row[NAME] != EMPTY_SLOT and row[ITEM] != NO_ITEM
    ]
    return sold or None


def recorded(slots: list[LineupSlot] | None) -> list[dict[str, Json]]:
    """A lineup as the history file holds it: ``{"slot": n, "row": [...]}`` per slot, empty for none."""
    return [{"slot": one.slot, "row": [*one.row]} for one in slots or []]


def lineup_of_sections(directory: Path) -> list[LineupSlot] | None:
    """The lineup of a build extracted into ``directory``, or None."""
    path = directory / f"{SECTION}.json"
    if not path.is_file():
        return None
    return lineup(json.loads(path.read_text(encoding="utf-8")))


def offers(record: list[LineupSlot]) -> list[GemShopItem]:
    """A lineup's slots as gem shop rows, in the panel's order.

    Raises:
        ValueError: A row the model refuses.
    """
    return [
        GemShopItem.from_row(
            one.row, tab="Usables", section=PANEL, slot=one.slot
        )
        for one in record
    ]
