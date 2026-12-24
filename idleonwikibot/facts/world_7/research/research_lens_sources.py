"""What gives a player each Research lens, as the game's code counts them.

Each count is a branch of ``ResearchStuff`` written as one rounded sum::

    "KaleidoscopeOwned"==e) return Math.round(Grid_Bonus(72, 1) + EventShopOwned(33))
    "MagnifiersOwned"==e)   return Math.min(80, Math.round(1 + (KaleidoscopeOwned + OpticalMonocleOwned) + ...))

``MagnifiersOwned`` counts every lens a player holds. The grid's screen types each lens it has not
typed yet: an Optical Monocle while fewer are typed than ``OpticalMonocleOwned``, else a Kaleidoscope
while fewer are typed than ``KaleidoscopeOwned``, else a Magnifying Glass. So the Magnifying Glasses
are ``MagnifiersOwned``'s own terms, those besides the other two counts.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    Record,
)
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.composite import Terms
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.join import InBranch, Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import dug, rows, table, whole
from idleonwikibot.facts.shapes.variants import Variants
from idleonwikibot.models.world_7.research.research_lens_count import (
    LensGiver,
    ResearchLensCounts,
)
from idleonwikibot.repos._core.places import Place

NUMBER = {"number": Int()}

#: Each kind of term: what gives the lens, and the code reading it.
GIVERS: tuple[tuple[LensGiver, str], ...] = (
    (LensGiver.GRID, 'ResearchStuff("Grid_Bonus", $number, 1)'),
    (LensGiver.EVENT_SHOP, 'Summoning("EventShopOwned", $number, 0)'),
    (LensGiver.OPPONENT, 'Minehead("BonusQTY", $number, 0)'),
    (LensGiver.COMPANION, "Companions($number)"),
    (LensGiver.SUSHI, 'SushiStuff("RoG_BonusQTY", $number, 0)'),
    (LensGiver.LEVEL, "min(1, floor(Lv0[20] / $number))"),
)

OWN = tuple((code, NUMBER) for _giver, code in GIVERS)
SUM = Terms(kinds=OWN)

#: ``MagnifiersOwned``'s sum: its own terms, and the other two lenses' counts.
EVERY = Terms(kinds=(*OWN, ('ResearchStuff("KaleidoscopeOwned", 0, 0)', {}), ('ResearchStuff("OpticalMonocleOwned", 0, 0)', {})))

COUNTS = '$_ < ResearchStuff("OpticalMonocleOwned", 0, 0)', '$_ < ResearchStuff("KaleidoscopeOwned", 0, 0)'
TYPES = {"monocle": Int(), "kaleidoscope": Int(), "glass": Int()}


def _types(monocle: str, kaleidoscope: str) -> Pieces:
    """The type each arm gives a lens, each of the first two arms written as given."""
    return Pieces((f"{COUNTS[0]} ? {monocle} : {COUNTS[1]} ? {kaleidoscope} : $_ = $glass",),
                  holes=TYPES, anchor=Literal("OpticalMonocleOwned"))


def _record(parts: dict[str, Json]) -> Record:
    """Each lens's type, what a player starts with, and its sources in the code's order.

    Raises:
        FactNotFound: If the count of every lens does not add the other two lenses' counts once each.
    """
    types, every = table(parts, "types"), table(parts, "every")
    held = rows(every, "sum", "terms")
    others = sorted(whole(one, "kind") for one in held if whole(one, "kind") >= len(GIVERS))
    if others != [len(GIVERS), len(GIVERS) + 1]:
        raise FactNotFound("MagnifiersOwned does not add KaleidoscopeOwned and OpticalMonocleOwned once each")

    def lens(name: str, sum_: dict[str, Json]) -> Json:
        return {"type": types[name], "base": 0 if sum_["base"] is None else whole(sum_, "base"), "sources": [
            {"giver": GIVERS[dug(one, int, "kind")][0].value, "number": one["number"]}
            for one in rows(sum_, "terms") if whole(one, "kind") < len(GIVERS)]}

    return {"most": every["most"], "lenses": [
        lens("glass", table(every, "sum")), lens("monocle", table(parts, "monocle", "sum")),
        lens("kaleidoscope", table(parts, "kaleidoscope", "sum"))]}


RESEARCH_LENS_SOURCES = Fact(
    name="research_lens_sources",
    at=WHOLE_FILE,
    about="what gives a player each Research lens",
    read=Join({
        "every": InBranch("ResearchStuff", "MagnifiersOwned", Pieces(
            ("min($most, round($sum))",), holes={"most": Int(), "sum": EVERY})),
        "monocle": InBranch("ResearchStuff", "OpticalMonocleOwned", Pieces(("round($sum)",), holes={"sum": SUM})),
        "kaleidoscope": InBranch("ResearchStuff", "KaleidoscopeOwned", Pieces(("round($sum)",), holes={"sum": SUM})),
        "types": Variants((
            _types("($_ = $monocle, $$$)", "($_ = $kaleidoscope, $$$)"),
            _types("$_ = $monocle", "$_ = $kaleidoscope"),
        )),
    }, record=_record),
    gives=ResearchLensCounts,
    place=Place("Research"),
)
