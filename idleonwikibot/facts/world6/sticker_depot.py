"""What Farming's Sticker Depot shows besides the farmed stickers, as its screen builds it.

The depot draws one ``FarmStickerS<n>.png`` for each sticker found, then, for
each event-shop upgrade the player owns, one more picture::

    1==EventShopOwned(37) && push("FarmStickerSrift.png"), ...
    1==EventShopOwned(49) && push("FarmStickerSdog.png"), ...

**Those are shown as stickers and counted as none**: ``TotalStickers`` sums
the farmed stickers' counts (``Research[9]``) and nothing else. This reads the
farmed stickers' picture prefix and each appended upgrade with its picture.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

OWNED = r'1==m\._customBlock_Summoning\("EventShopOwned",(\d+),0\)&&\(this\._UIinventory14\[36\]\.push\(k\._customBlock_addImgInst\("(\w+)\.png"\)\)'
FARMED = r'this\._UIinventory14\[36\]\.push\(k\._customBlock_addImgInst\("(\w+)"\+this\._DRI\+"\.png"\)\)'


def read_sticker_depot(root: Node, source: bytes) -> Record:
    """``{"farmed_sprite", "event_stickers": [{"event_shop", "sprite"}]}``.

    Raises:
        FactNotFound: If the farmed pictures or no appended upgrade is found in
            the shape above.
    """
    text = text_of(root, source)
    farmed = set(re.findall(FARMED, text))
    if len(farmed) != 1:
        raise FactNotFound(f"the depot's farmed pictures: {len(farmed)} matches of the known shape")
    owned = re.findall(OWNED, text)
    if not owned:
        raise FactNotFound("the depot appends no event-shop sticker in the known shape")
    return {
        "farmed_sprite": farmed.pop(),
        "event_stickers": [{"event_shop": int(index), "sprite": sprite} for index, sprite in owned],
    }


class EventSticker(Model):
    """One of ``StickerDepotRecord.event_stickers``."""

    event_shop: int
    sprite: str


class StickerDepotRecord(Model):
    """The ``sticker_depot`` record."""

    farmed_sprite: str
    event_stickers: list[EventSticker]


STICKER_DEPOT = Fact(
    name="sticker_depot",
    at=WHOLE_FILE,
    about="the event-shop stickers the Sticker Depot shows and does not count",
    read=read_sticker_depot,
    gives=StickerDepotRecord,
)
