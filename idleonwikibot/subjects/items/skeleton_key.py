"""``Module:SkeletonKey/data.json``: what using a Skeleton Key gives.

`ItemUseOutcomeRepo` holds each prize of the key's use (item ``Quest120``) in
the code's order with its chance: an account slot it raises, by how many. A
slot is named by the event pages' ``[[currency]]`` table, which quotes the
game's own word for it.

The Gold Balls' amount is drawn by the code as
``base * ratio ** floor(scale * r ** power)`` for a uniform ``r``: each amount it
can give is a row, with the chance of its step of ``r`` times the prize's.
"""

from __future__ import annotations

import math
import re
from typing import Any

from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.items.item_use_outcome import ItemUseOutcome
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.item_use_outcome_repo import ItemUseOutcomeRepo
from idleonwikibot.subjects._core.editions import currencies

#: The Skeleton Key's item id.
KEY = "Quest120"

#: ``base*Math.pow(ratio,Math.floor(scale*Math.pow(c.randomFloat(),power)))``.
STEPPED = re.compile(
    r"(\d+(?:\.\d+)?)\*Math\.pow\((\d+(?:\.\d+)?),Math\.floor\((\d+(?:\.\d+)?)\*Math\.pow\(c\.randomFloat\(\),"
    r"(\d+(?:\.\d+)?)\)\)\)"
)


class Unstepped(ValueError):
    """A computed amount of another shape: the page cannot draw its rows."""


def stepped(code: str) -> list[tuple[float, float]]:
    """Each amount ``code`` gives and the chance of it, smallest first.

    Raises:
        Unstepped: If ``code`` is not ``base * ratio ** floor(scale * r ** power)``.
    """
    found = STEPPED.fullmatch(code)
    if found is None:
        raise Unstepped(f"another amount: {code}")
    base, ratio, scale, power = (float(one) for one in found.groups())
    top = math.ceil(scale) - 1 if scale.is_integer() else math.floor(scale)
    out: list[tuple[float, float]] = []
    for step in range(top + 1):
        low = (step / scale) ** (1 / power)
        high = min(1.0, ((step + 1) / scale) ** (1 / power))
        out.append((base * ratio**step, high - low))
    return out


class SkeletonKey(Subject):
    """What using a Skeleton Key gives."""

    place = Place("Items")

    # A prize is an amount of a currency the use raises; the chance is per use.
    prizes = Table("prize_rows", key="position", notes=False, files={"icon_file": "{icon}.png"})

    def prize_rows(self) -> list[dict[str, Any]]:
        shown = currencies()
        rows: list[dict[str, Any]] = []
        outcomes: list[ItemUseOutcome] = [
            one for one in self.source.repo(ItemUseOutcomeRepo).as_list if one.used == KEY]
        for one in outcomes:
            if one.account_slot is None or one.chance is None:
                raise Unstepped(f"{KEY} outcome {one.index}: not a slot with a chance")
            currency = shown[str(one.account_slot)]
            prize = {"prize": currency["name"], "icon": currency["icon"],
                     "link": currency.get("item") or currency.get("link")}
            if one.quantity_computed is not None:
                rows += [prize | {"quantity": amount, "chance": float(one.chance) * part}
                         for amount, part in stepped(one.quantity_computed)]
            else:
                rows.append(prize | {"quantity": float(one.quantity or 1), "chance": float(one.chance)})
        return [row | {"position": at} for at, row in enumerate(rows, 1)]
