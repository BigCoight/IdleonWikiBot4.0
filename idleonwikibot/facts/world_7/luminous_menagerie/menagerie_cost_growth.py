"""How fast each Menagerie boost's cost grows a level, as ``MenagerieStuff("CostExponent")`` returns it::

    D.contains(["8","10","12"], ""+i) ? 35 : D.contains(["17","5","2"], ""+i) ? 22.8
        : 6==i ? 3.5 : D.contains(["0","1","7"], ""+i) ? 2.1 : 1.3

``i`` is the boost's place from 0. The rule runner does not run ``contains``,
so the groups are read as a shape rather than run.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import Branch, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.composite import Strings
from idleonwikibot.facts.shapes.holes import Code, Int, Number
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import dug, entries
from idleonwikibot.models.world_7.luminous_menagerie.menagerie_cost_growth import (
    MenagerieCostGrowth,
)
from idleonwikibot.repos._core.places import Place


def _group(listed: Json) -> list[Json]:
    return [int(dug(one, str)) for one in entries(listed)]


def _record(holes: dict[str, Json]) -> Record:
    return {
        "groups": [
            {"boosts": _group(holes["first"]), "growth": holes["first_growth"]},
            {"boosts": _group(holes["second"]), "growth": holes["second_growth"]},
            {"boosts": [holes["single"]], "growth": holes["single_growth"]},
            {"boosts": _group(holes["third"]), "growth": holes["third_growth"]},
        ],
        "otherwise": holes["otherwise"],
    }


MENAGERIE_COST_GROWTH = Fact(
    name="menagerie_cost_growth",
    at=Branch("MenagerieStuff", "CostExponent"),
    about="how fast each Menagerie boost's cost grows a level",
    read=Pieces(
        pieces=(
            'engine.contains($first, "" + $i) ? $first_growth : engine.contains($second, "" + $i) ? $second_growth'
            ' : $i == $single ? $single_growth : engine.contains($third, "" + $i) ? $third_growth : $otherwise',
        ),
        holes={
            "first": Strings(), "second": Strings(), "third": Strings(), "single": Int(),
            "first_growth": Number(), "second_growth": Number(), "single_growth": Number(),
            "third_growth": Number(), "otherwise": Number(), "i": Code(),
        },
        record=_record,
    ),
    gives=MenagerieCostGrowth,
    place=Place("Luminous Menagerie"),
)
