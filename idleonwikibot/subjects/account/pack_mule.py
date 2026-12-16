"""``Module:PackMule/data.json``: the anvil recipes to craft, in order, for the Pack Mule Crafter task.

- **levels** (`PackMuleLevelRepo`): each level of the task, the distinct items it counts, and the Smithing level
  each list needs to reach it;
- **crafts** (`PackMuleCraftRepo`): each list's recipes in the order to craft them, by ``list``: the Smithing
  level each needs, its materials, and the task level the list reaches with it;
- **materials** (`PackMuleMaterialRepo`): the raw materials each whole list takes, the most first.

Two lists order every recipe (by its raw materials in all, and by its Smithing level); three are chosen from the
anvil's first tabs without the hard items (``overrides/tables/pack_mule_hard_items``). Neither the game nor the
server holds these lists: they are worked out (`pack_mule_lists`), and the wiki says so.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.account.tasks.pack_mule_listing import (
    PackMuleCraft,
    PackMulePart,
)
from idleonwikibot.repos.account.pack_mule.pack_mule_repo import (
    PackMuleCraftRepo,
    PackMuleLevelRepo,
    PackMuleMaterialRepo,
)

#: A material of a recipe: its quantity before its picture and a link to its page. An item display
#: carries a hover card that costs about 4.6 KB of the wiki's 2 MB include cap, and a list holds
#: about 330 ingredients: the items to craft and the materials needed are item displays.
MATERIAL = col.amount(
    field="quantity", after="x&#32;",
    then=[col.picture(file="{item}.png", size=24, name="item", name_link=True, id="ingredient")],
)


class PartShown(d.Shown[PackMulePart]):
    """An ingredient as the page writes it: the item by its name, and how many of it."""

    item: str
    quantity: int

    @classmethod
    def of(cls, one: PackMulePart, source: Source, **given: object) -> PartShown:
        return super().of(one, source, item=source.item_name(one.item))


class CraftShown(d.Shown[PackMuleCraft]):
    """A craft, its ingredients each by the item's name."""

    materials: list[PartShown]


class PackMule(d.Subject):
    """The recipes to craft for each level of the Pack Mule Crafter task, and the materials they take, by ``list``."""

    place = d.Place("Pack Mule")

    levels = d.Table(
        PackMuleLevelRepo, key="level", caption="Levels", form="table",
        columns=[
            col.amount("Level", "level"),
            col.amount("Items", "items"),
            col.amount("Smithing Level, Fewest Materials", "fewest"),
            col.amount("Smithing Level, Lowest Level First", "lowest"),
            col.amount("Smithing Level, Up to Tab 2", "tab2", empty="&mdash;"),
            col.amount("Smithing Level, Up to Tab 3", "tab3", empty="&mdash;"),
            col.amount("Smithing Level, Up to Tab 4", "tab4", empty="&mdash;"),
        ],
    )
    crafts = d.Table(
        PackMuleCraftRepo, key="item", row=CraftShown, filters=("list",), caption="{list}", form="upgrade",
        columns=[
            col.item("Item", "item"),
            col.amount("#", "order"),
            col.amount("Smithing Level", "smithing"),
            col.amount("Task Level", "reaches", empty=""),
            col.list_of("Materials", "materials", MATERIAL, sep="<br>"),
        ],
    )
    materials = d.Table(
        PackMuleMaterialRepo, key="item", filters=("list",), caption="{list}", form="upgrade",
        columns=[
            col.item("Material", "item"),
            col.amount("Quantity", "quantity", before="x"),
        ],
    )
