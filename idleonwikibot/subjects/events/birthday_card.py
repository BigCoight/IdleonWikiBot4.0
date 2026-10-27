"""``Module:BirthdayCard/data.json``: what reading a Birthday Card drops, and what
the It's Your Birthday! talent drops.

`BirthdayCardRepo` holds each drop in the code's order with its chance: an item
and how many, or an anvil recipe, named by the item it crafts. The page names
each by the wiki's item name.

`BirthdayGiftDropFacts` holds the talent's gift in the code's order with its
chance, and how often a gift drops more than once (``talent``'s values).

The keys the unconverted ``Module:BirthdayCard`` reads (drops) are published
beside the declared table until nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.events.birthday_card_repo import BirthdayCardRepo
from idleonwikibot.repos.events.birthday_gift_drop_facts import BirthdayGiftDropFacts


def _drops(source: Source) -> list[dict[str, Any]]:
    return [
        {
            "item": source.item_name(one.recipe or one.item),
            "recipe": one.recipe is not None,
            "quantity": one.quantity,
            "chance": one.chance,
        }
        for one in source.repo(BirthdayCardRepo).as_list
    ]


class BirthdayCard(Subject):
    """The Birthday Card's drops."""

    place = Place("Events")

    # A drop is so many of an item, or an anvil recipe.
    drops = Table("drop_rows", key="position", notes=False)

    # The talent's gift: one item a roll, sometimes more than one of it.
    talent = Table("talent_rows", key="item", notes=False, values="talent_values")

    def drop_rows(self) -> list[dict[str, Any]]:
        return [one | {"drop_kind": "recipe" if one["recipe"] else "item"} for one in _drops(self.source)]

    def talent_rows(self) -> list[dict[str, Any]]:
        return [{"item": self.source.item_name(one.item), "chance": one.chance}
                for one in self.source.repo(BirthdayGiftDropFacts).as_list]

    def talent_values(self) -> dict[str, Any]:
        """How often a gift drops more than once, and how many it drops then."""
        first = next(iter(self.source.repo(BirthdayGiftDropFacts).as_list), None)
        return {"double_chance": first.double_chance, "double_times": first.double_times} if first else {}
