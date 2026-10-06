"""``Module:BirthdayCard/data.json``: what reading a Birthday Card drops.

`BirthdayCardRepo` holds each drop in the code's order with its chance: an item
and how many, or an anvil recipe, named by the item it crafts. The page names
each by the wiki's item name.

The keys the unconverted ``Module:BirthdayCard`` reads (drops) are published
beside the declared table until nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos.item.birthday_card_repo import BirthdayCardRepo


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

    # A drop is so many of an item, or an anvil recipe.
    drops = Table(
        "drop_rows", key="position", caption="Birthday Card Drops", form="table", notes=False,
        columns=[
            col.choose("Drop", by=Field("drop_kind"), id="item", kinds={
                "recipe": col.item(field="item", after=" recipe"),
                "item": col.item(field="item", quantity=col.amount(field="quantity")),
            }),
            col.chance("Chance", "chance"),
        ],
    )

    def drop_rows(self) -> list[dict[str, Any]]:
        return [one | {"drop_kind": "recipe" if one["recipe"] else "item"} for one in _drops(self.source)]

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:BirthdayCard`` reads until its table is drawn from ``_tables``."""
        return {"drops": _drops(self.source)}
