"""How a Jewel Cog's tier and boost are rolled, from the cog reward handler.

A Jewel Cog starts as the first tier and climbs while a draw falls under
``climbChance``, at most ``climbs`` times::

    for (DummyText = "CogCry0", e = 0; 5 > e;) {
        var s = e++;
        if (!(.35 > random())) break;
        DummyText = "CogCry" + (s + 1);
        ... delete the cog's boost (e, f) and area (h) ...
        .25 > random() ? h = "row" : .334 > random() && (h = "column");
        h set && (.5 > random() ? e = round(randomInt(30, 40) + 23 * (s + 1))
                                : f = round(randomInt(30, 40) + 23 * (s + 1)))
    }

so each climb rolls the cog's boost area afresh -- a row at ``rowChance``,
otherwise a column at ``columnChance`` -- and, with an area, its boost of
``boostLow`` to ``boostHigh`` plus ``boostStep`` per tier. The tiers are named
by the game's prefix list (``"Topaz_ Ruby_ ..."``), read where it names a cog.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Chance, Code, Int, Words
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.facts.shapes.values import dug, entries
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


def _record(holes: dict[str, Json]) -> Record:
    return {
        "climbs": holes["climbs"], "climbChance": holes["climbChance"], "rowChance": holes["rowChance"],
        "columnChance": holes["columnChance"], "boostLow": holes["boostLow"], "boostHigh": holes["boostHigh"],
        "boostStep": holes["boostStep"], "names": [dug(one, str).replace("_", " ").strip() for one in entries(holes, "names")],
    }


class JewelCogRollRecord(Model):
    """The ``jewel_cog_roll`` record."""

    climbs: int
    climb_chance: float
    row_chance: float
    column_chance: float
    boost_low: int
    boost_high: int
    boost_step: int
    names: list[str]


JEWEL_COG_ROLL = Fact(
    name="jewel_cog_roll",
    at=WHOLE_FILE,
    about="how a Jewel Cog's tier and boost are rolled, and its tiers' names",
    read=Pieces(
        anchor=(Literal("CogCry0"), Literal("CogCry")),
        pieces=(
            'for ($_, this._DummyText = "CogCry0", $_ = 0; $climbs > $_; ) { $$$ }',
            "if (!($climbChance > random.randomFloat())) { break }",
            '$rowChance > random.randomFloat() ? $_.h.h = "row" : $columnChance > random.randomFloat() && ($_.h.h = "column")',
            Same("round(($tier + 1) * $boostStep + random.randomInt($boostLow, $boostHigh))"),
            '$names.split(" ")[engine.replace($_, "CogCry", "")]',
        ),
        holes={
            "climbs": Int(), "climbChance": Chance(), "rowChance": Chance(), "columnChance": Chance(),
            "boostLow": Int(), "boostHigh": Int(), "boostStep": Int(),
            "names": Words(" ", least=2), "tier": Code(),
        },
        record=_record,
    ),
    gives=JewelCogRollRecord,
    place=Place("Construction"),
)
