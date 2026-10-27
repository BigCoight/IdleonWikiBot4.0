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

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.models._core.base import Model

#: The depot's list of pictures on its screen.
DEPOT = "this._UIinventory14[36]"


def _record(holes: dict[str, Any]) -> Record:
    return {
        "farmed_sprite": holes["farmed"],
        "event_stickers": [
            {"event_shop": shop, "sprite": sprite.removesuffix(".png")}
            for shop, sprite in zip(holes["shop"], holes["sprite"], strict=True)
        ],
    }


class EventSticker(Model):
    """One of ``StickerDepotRecord.event_stickers``."""

    event_shop: int
    sprite: str


class StickerDepotRecord(Model):
    """The ``sticker_depot`` record."""

    farmed_sprite: str
    event_stickers: list[EventSticker]


#: The depot draws each farmed sticker by its place, then appends a picture
#: for each event-shop sticker owned.
STICKER_DEPOT = Fact(
    name="sticker_depot",
    at=WHOLE_FILE,
    about="the event-shop stickers the Sticker Depot shows and does not count",
    read=Pieces(
        anchor=Name("_UIinventory14"),
        pieces=(
            f'{DEPOT}.push(addImgInst($farmed + this._DRI + ".png"))',
            Each(f'Summoning("EventShopOwned", $shop, 0) == 1 && ({DEPOT}.push(addImgInst($sprite)), $$$)'),
        ),
        holes={"farmed": Text(), "shop": Int(0, 1000), "sprite": Text()},
        record=_record,
    ),
    gives=StickerDepotRecord,
)
