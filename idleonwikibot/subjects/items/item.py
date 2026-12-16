"""``Module:Item/data.json``: every item (`ItemEntryRepo`), the spine the other item tables join to, as the
wiki titles and pictures it.

``Type`` is the item's type under the name the Cargo store holds it by. ``name`` is the wiki's title, which a
page shares with every other page naming the item (``Goldfish (Dungeon)`` for the dungeon copy the game also
calls ``Goldfish``); ``nameKey`` is it with apostrophes removed, which a Cargo query matches on, since Cargo
cannot escape one. ``picture`` is the wiki file the picture index found for the item, written only where it is
a ``.png`` not named ``<name>.png`` and the name is the item's alone: a name several items hold, or an id
standing for a name, belongs to no page. ``misc2`` links the table a keychain's second bonus is rolled from.
"""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.item import ROLLED_MISC_2
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.words import name_key
from idleonwikibot.models._core.types import Numeric
from idleonwikibot.repos.items import index as items
from idleonwikibot.views.picture_index import RowPictures

#: The only picture kind the item box draws.
DRAWN = ".png"


class ItemShown(d.Shown[items.ItemEntry]):
    """An item's type, title, query key and picture, and its second bonus as the page writes it."""

    item_type: str = Field(default="", alias="Type")
    name: str
    name_key: str
    picture: str = ""
    #: The first bonus's number, left out where the item has no first bonus.
    misc_1_value: Numeric | None = Field(default=None, alias="misc1Value")
    misc_2: str = Field(default="", alias="misc2")
    description: str = ""

    @classmethod
    def of(cls, one: items.ItemEntry, source: Source, **given: object) -> ItemShown:
        name = source.item_name(one.internal_name)
        found = source.repo(RowPictures).get(f"{items.SpecificItemRepo.__name__}|{one.internal_name}")
        file = found.file if found is not None and found.file else ""
        alone = name != one.internal_name and source.item_name_holders(name) == 1
        second, rolled = one.specific.second_bonus()
        # An item named from a Spelunking haul keeps neither type nor description of the item table's filler
        # row: they are the template's ("Sail Treasure"), not the item's.
        hauled = source.named_by_its_haul(one.internal_name)
        return super().of(one, source, item_type="" if hauled else one.specific.type, name=name,
                          name_key=name_key(name),
                          picture=file if alone and file.endswith(DRAWN) and file != name + DRAWN else "",
                          misc_1_value=one.specific.first_bonus_value(),
                          misc_2=ROLLED_MISC_2 if rolled and not second else second,
                          description="" if hauled else one.description)


class Item(d.Subject):
    """Every item, for the Cargo store ``ItemData``."""

    place = d.Place("Items")

    items = d.Listed(items.ItemEntryRepo, row=ItemShown, counts={"items": None})
