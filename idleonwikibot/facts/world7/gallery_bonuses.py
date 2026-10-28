"""The Gallery's slot grades and nametag bonuses, read from ``_customBlock_Gallery``.

**Slot grades**, branch ``"InitializeTrophyBonuses"``: every slot's multiplier
starts at a default (``GalleryDN2 = .3``); from a first podium slot
(``48 <= slot``) it is the value of the first podium level that covers the slot
-- ``PodiumsOwned_Lv4 > slot - 48 ? 2.5 : PodiumsOwned_Lv3 > ... ? 2 : ...`` --
and the chain's last value where none does.

**Nametag bonuses**, branch ``"InitializeNametagBonuses"``: a literal list,
``"1,1.6,2,2.3,2.5"``, indexed by ``min(4, count - 1)`` for a nametag deposited
``count`` times.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import Block, Fact
from idleonwikibot.facts.shapes.composite import Steps
from idleonwikibot.facts.shapes.holes import Int, Number, Text, Words
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The podium chain: each podium level's grade, then the grade with none.
PODIUMS = Steps(
    test=('Gallery($level, 0, 0) > $_', {"level": Text(numbered="PodiumsOwned_Lv")}),
    then=("DNSM.h.GalleryDN2 = $multiplier", {"multiplier": Number()}),
    into="podiums",
    last="otherwise",
)


class Podium(Model):
    """One of ``GalleryBonusesRecord.podiums``."""

    level: int
    multiplier: float


class GalleryBonusesRecord(Model):
    """The ``gallery_bonuses`` record."""

    default: float
    first_podium_slot: int
    podiums: list[Podium]
    otherwise: float
    nametags: list[float]


GALLERY_BONUSES = Fact(
    name="gallery_bonuses",
    at=Block("Gallery"),
    about="the Gallery's slot grades by podium, and its nametag multipliers by count",
    read=Pieces(
        pieces=(
            # Each slot's grade: the default, then a podium's from the first podium slot on.
            "DNSM.h.GalleryDN2 = $default, DNSM.h.GalleryDN1 >= $first_podium_slot && $podiums",
            # A nametag's multiplier: the list split by its count.
            'DNSM.h.GalleryDT = $nametags, DNSM.h.GalleryDN2 = ("" + DNSM.h.GalleryDT).split(",")[$_]',
        ),
        holes={"default": Number(), "first_podium_slot": Int(), "podiums": PODIUMS, "nametags": Words(",", numbers=True)},
        spread=("podiums",),
    ),
    gives=GalleryBonusesRecord,
    place=Place("Gallery"),
)
