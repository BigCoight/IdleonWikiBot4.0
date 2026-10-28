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

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The depot's list of pictures on its screen.
DEPOT = "this._UIinventory14[36]"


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
            f'{DEPOT}.push(addImgInst($farmed_sprite + this._DRI + ".png"))',
            Each(f'Summoning("EventShopOwned", $event_shop, 0) == 1 && ({DEPOT}.push(addImgInst($sprite)), $$$)', into="event_stickers"),
        ),
        holes={
            "farmed_sprite": Text(),
            "event_shop": Int(),
            "sprite": Text(suffix=".png"),
        },
    ),
    gives=StickerDepotRecord,
    place=Place("Farming", "Stickers"),
)
