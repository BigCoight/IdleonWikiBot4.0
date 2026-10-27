"""``Module:Trapping/data.json``: the trap box types and which a trap can choose.

`TrappingTrapBoxRepo` holds the box types (``TrapBoxInfo``), each named after
the trap that first unlocks it, with its tiers: how long, and the quantity,
experience and shiny multipliers. **A trap lets the player choose box types 1
to its own** (the Place Trap screen's arrows stop at the equipped trap's
``ID``), and `ItemRepo` links each trap to its own box: ``traps`` gives each
trap item's box number.

The Trapping page's box types and a trap's on its item page are declared
tables; ``Module:Trapping`` keeps ``forItem``, which ``Module:ItemSections``
calls on every item page, drawing the latter through the generic table.
"""

from __future__ import annotations

import math
from typing import Any

from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.world_3.trapping.trapping_trap_box_repo import (
    TrappingTrapBoxRepo,
)

#: A tier's time is in seconds.
SECONDS_PER_MINUTE = bot_parameter(60, why="seconds in a minute: a unit")


def _boxes(source: Source) -> list[dict[str, Any]]:
    return [
        {
            "box": at,
            "name": str(one.display_name),
            "tiers": [
                {"minutes": tier.time / SECONDS_PER_MINUTE, "qty": tier.qty_x, "xp": tier.exp_x, "shiny": tier.shiny_x}
                for tier in one.times
            ],
        }
        for at, one in enumerate(source.repo(TrappingTrapBoxRepo).as_list, start=1)
    ]


def _traps(source: Source, boxes: list[dict[str, Any]]) -> dict[str, int]:
    """Each trap item's own box number, by the item's internal name."""
    numbered = {one["name"]: one["box"] for one in boxes}
    found = {}
    for key, item in source.repo(ItemRepo).items():
        box = getattr(item.specific, "trap_box", None)
        if box is not None and str(box.display_name) in numbered:
            found[str(key)] = numbered[str(box.display_name)]
    return found


def _payload(source: Source) -> dict[str, Any]:
    boxes = _boxes(source)
    # Each box's owner: the trap it is named after, the first to unlock it.
    names = {str(item.display_name): str(key) for key, item in source.repo(ItemRepo).items()}
    for box in boxes:
        box["owner"] = names.get(box["name"])
    return {"boxes": boxes, "traps": _traps(source, boxes)}


#: A tier of five days or more is written in days, below that in hours, below
#: an hour in minutes; to two places, the game's own times not being round.
DAYS_FROM = bot_parameter(7200, why="the length from which a time is written in days rather than hours")
HOUR = bot_parameter(60, why="minutes in an hour: a unit")
DAY = bot_parameter(1440, why="minutes in a day: a unit")

#: The multipliers a box can touch, and their labels; a box shows those above 0
#: on any of its tiers.
MULTIPLIERS = (("qty", "Qty"), ("xp", "EXP"), ("shiny", "Shiny"))


def time(minutes: float) -> str:
    """A tier's length as the page writes it."""
    def round2(value: float) -> str:
        return f"{figure(math.floor(value * 100 + 0.5) / 100)}"

    if minutes >= DAYS_FROM:
        return f"{round2(minutes / DAY)} Days"
    if minutes >= HOUR:
        return f"{round2(minutes / HOUR)} Hours"
    return f"{round2(minutes)} Minutes"


class Trapping(Subject):
    """The trap box types: every one on the Trapping page, and those a trap can choose
    on its item page."""

    place = Place("Trapping")

    # Every box type, each under the trap that first unlocks it.
    boxes = Table("box_rows", key="name", notes=False, files={"image_file": "{name}.png"})
    # The box types a trap can choose, 1 to its own (item=, the trap's internal
    # name), for its item page: the box it adds marked, and a line saying so.
    trap = Table("trap_rows", key="name", filters=("item",), notes=False, files={"image_file": "{name}.png"})
    traps = Table("_no_rows", key="key", notes=False, values="trap_values")

    def _box_row(self, box: dict[str, Any]) -> dict[str, Any]:
        tiers = box["tiers"]
        return {
            "name": box["name"], "slider": f"trap{box['box']}",
            "multiplies": " and ".join(label for field, label in MULTIPLIERS
                                       if any(tier[field] > 0 for tier in tiers)),
            "tiers": [
                {"time": time(tier["minutes"]), "tierName": f"Tier {at} of {len(tiers)}"}
                | {field: tier[field] for field, _label in MULTIPLIERS}
                | {f"{field}Rate": HOUR / tier["minutes"] * tier[field] for field, _label in MULTIPLIERS}
                for at, tier in enumerate(tiers, start=1)
            ],
        }

    def box_rows(self) -> list[dict[str, Any]]:
        return [self._box_row(box) for box in _payload(self.source)["boxes"]]

    def trap_rows(self) -> list[dict[str, Any]]:
        payload = _payload(self.source)
        out = []
        for item, own in payload["traps"].items():
            box = payload["boxes"][own - 1]
            owner = box["owner"] == item
            line = (f"This trap adds the '''{box['name']}''' box to those before it." if owner
                    else f"This trap chooses the same boxes as '''[[{box['name']}]]'''.")
            for one in payload["boxes"][:own]:
                row = self._box_row(one)
                out.append(row | {"item": item, "trap_line": line,
                                  "added": "Added by this trap" if owner and one["box"] == own else None})
        return out

    def call_for(self, function: str, args: str, page: str | None = None) -> tuple[str, str]:
        """``item=`` (a trap's internal name) draws that trap's box types, as an item page shows them."""
        if function == "item":
            return "trap", args + "|caption=Trap Data"
        return function, args

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def trap_values(self) -> dict[str, Any]:
        """The traps `Module:Trapping` names an item page's table for, by item."""
        return dict(_payload(self.source)["traps"])
