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

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.composite import Entry, MemberOf, Within
from idleonwikibot.facts.shapes.holes import Int, Number, Text
from idleonwikibot.facts.shapes.inside import Every, Readings
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.ladder import Draws, FirstOf
from idleonwikibot.facts.shapes.values import dug, rows, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import spaced
from idleonwikibot.repos._core.places import Place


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


#: A stat a boost rolls: a cog field named by its ``CogMapKeys`` letter, set to a ``randomInt``.
STAT = MemberOf(None, length=1)
#: A tier's boost: one draw, then the area drawn and the stat drawn, under the tier's test.
BOOSTS = Collect(
    "$chance > random.randomFloat() && ($areas, $$$stats)",
    holes={
        "chance": Number(),
        "areas": Readings({
            "areas": Draws(Entry(Within("$_.h = $area", {"area": Text()}), "area")),
            # The two-letter mark the cog naming reads an area by; an area without one is its own.
            "marks": Every(("$_.h = $area, this._DummyText = $mark", "this._DummyText = $_.h = $area"),
                           {"area": Text(), "mark": Text()} , least=0),
        }),
        "stats": Readings({
            "stats": FirstOf(Draws(Entry(Within("$stat = random.randomInt($_, $_)", {"stat": STAT}), "stat"))),
            "ranges": Every("$stat = random.randomInt($low, $high)", {"stat": STAT, "low": Int(), "high": Int()}),
        }),
    },
    anchor=Name("_dummynumber3"),
    tests=(("this._dummynumber == $tier", {"tier": Int()}),),
)
#: The cog naming: each tier's name by its digit, each area's name by its code, the last area's name.
NAMING = Literal("Average_Cog")
NAMES = Collect("$_.charAt(3) == $n ? DNSM.h.KTMdznn3 = $name : $_", holes={"n": Text(), "name": Text()}, anchor=NAMING)
CODED = Collect(
    "$code == $_.substring(4, 6) ? $_ = DNSM.h.KTMdznn3 + $suffix : $_",
    holes={"code": Text(), "suffix": Text()}, anchor=NAMING,
)
LAST = Collect('"ro" == $_.substring(4, 6) ? $_ : $_ = DNSM.h.KTMdznn3 + $last', holes={"last": Text()}, anchor=NAMING)


def _record(parts: dict[str, Json]) -> Record:
    """Each tier by its number, named as the cog naming names it; each area
    named by its mark, the area without a name of its own taking the last.

    Raises:
        FactNotFound: If the tiers are not 0, 1, ... each once.
    """
    names = {dug(one, str, "n"): dug(one, str, "name") for one in rows(parts, "names")}
    coded = {dug(one, str, "code"): dug(one, str, "suffix") for one in rows(parts, "coded")}
    boosts = sorted(rows(parts, "boosts"), key=lambda one: dug(one, int, "tier"))
    if [one["tier"] for one in boosts] != list(range(len(boosts))):
        raise FactNotFound(f"cog tiers {[one['tier'] for one in boosts]}, not 0, 1, ... each once")
    marks: dict[str, str] = {}
    for one in boosts:
        areas = table(one, "areas")
        marked = {dug(row, str, "area"): dug(row.get("mark", row["area"]), str) for row in rows(areas, "marks")}
        marks.update({area: marked.get(area, area) for area in table(areas, "areas")})
    fallback = dug(rows(parts, "last")[0], str, "last").removesuffix("_Cog")
    return {
        "tiers": [{
            "name": str(names.get(str(one["tier"]), str(one["tier"]))).removesuffix("_"),
            "boostChance": one["chance"], "areas": table(one, "areas")["areas"], "stats": table(one, "stats")["stats"],
            "ranges": {dug(row, str, "stat"): [row["low"], row["high"]] for row in rows(one, "stats", "ranges")},
        } for one in boosts],
        "areaNames": {area: spaced(str(coded.get(mark, coded.get(area, fallback))).removesuffix("_Cog"))
                      for area, mark in marks.items()},
    }


BOOST_COG_ROLL = Fact(
    name="boost_cog_roll",
    at=WHOLE_FILE,
    about="the chance a collected cog of each tier gets a boost, and the boost's areas, stats and ranges",
    read=Join({"names": NAMES, "coded": CODED, "last": LAST, "boosts": BOOSTS}, record=_record),
    gives=BoostCogRollRecord,
    place=Place("Construction"),
)
