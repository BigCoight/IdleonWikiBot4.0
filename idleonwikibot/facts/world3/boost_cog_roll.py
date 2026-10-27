"""How a collected cog rolls its boost, per cog tier, from the cog reward handler.

Each tier's branch, ``if (N == this._dummynumber)``, gives a cog a boost with
one draw and then picks its boost area and its boosted stat from trees of
draws::

    DummyText = "none", .25 > random() && (
        .8 > random() ? (.5 > random() ? h = "adjacent" : h = "diagonal")
                      : (.25 > random() ? h = "up" : ...),
        .7 > random() ? e = randomInt(8, 15) : g = randomInt(8, 15))

A tree is ``p > random() ? <left> : <right>``, its leaves an assignment of an
area to ``h`` or of a stat (by its ``CogMapKeys`` letter) to a ``randomInt(a, b)``.
The record holds, per tier from Nooby, the boost's chance, each area's and each
stat's chance given a boost, and each stat's range; the tiers' names are the
game's, from its cog naming (``"Nooby_"``, ``"Decent_"``, ...). ``areaNames``
names each area as the cog naming does: the roll marks an area with a two-letter
code (``"ad"``, ``"co"``; an ``up`` area is its own mark) and the naming writes
``"ad" -> "Adjay_Cog"``, the last area of its chain taking the last name.

The draws are read on the canonical tree: a draw is ``p > random.randomFloat()
? left : right``, a leaf whatever an arm holds that is not one.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.one.cog_roll import BoostCogRoll
from idleonwikibot.models._core.base import Model


class Tier(Model):
    """One tier: its chance to boost, and the chances of each area and stat, with
    each stat's range, by letter."""

    name: str
    boost_chance: float
    areas: dict[str, float]
    stats: dict[str, float]
    ranges: dict[str, list[int]]


class BoostCogRollRecord(Model):
    """The ``boost_cog_roll`` record: the tiers, and each area's name."""

    tiers: list[Tier]
    area_names: dict[str, str]


BOOST_COG_ROLL = Fact(
    name="boost_cog_roll",
    at=WHOLE_FILE,
    about="the chance a collected cog of each tier gets a boost, and the boost's areas, stats and ranges",
    read=BoostCogRoll(),
    gives=BoostCogRollRecord,
)
