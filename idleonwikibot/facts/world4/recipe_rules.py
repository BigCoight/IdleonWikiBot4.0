"""Which meals a Cooking table's spices can unlock, the fire each needs and the odds of each.

``_customBlock_CookingR("PossibleRecipes2")`` builds a table's possible meals
from its (up to four) spices:

- each spice ``s`` adds the meal ``RANDOlist[singles][s]``;
- the spices' indices summed, ``S``, become ``S'``: ``min(first_most, S)`` below
  ``first_below``, ``min(second_most, S - second_less)`` below
  ``second_below``, and ``S - third_less`` above; where ``S' > 0.5``, the
  ``min(spices, window)`` meals centred on ``S'`` (from
  ``S' - floor((width - 1) / 2)``, clamped to 0 .. ``last_meal``) are added,
  unless a spice alone already gives that meal or it is listed;
- the list is sorted ascending.

``CookingFireREQ`` is the fire the table needs: ``fire_times *
MealINFO[min(fire_cap, top)][fire_column] * fire_growth ** max(0, top -
fire_cap)``, ``top`` the last meal of the list.

``_customEvent_Cooking2`` rolls the list **from its last meal down**: the meal
at position ``k`` is unlocked when ``randomFloat() < RANDOlist[odds][k]``
(multiplied, for a meal not yet found, by the table's luck and a factor per
fire level), and the first success ends the roll. With no bonus, the meal at
``k`` comes with ``odds[k]`` times one less each later position's odds.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Code, Int, Number
from idleonwikibot.facts.shapes.join import InBranch, Join
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The spices' sum, the window's width and the spices counted, as the branch keeps them.
X, W, C = (f"DNSM.h.CookinPossibleRecpsDN{n}" for n in (1, 2, 3))
NUMBER = Int()

#: ``PossibleRecipes2``: each spice's meal, the sum's bands, the window and the last meal.
POSSIBLE = InBranch("CookingR", "PossibleRecipes2", Pieces(
    (
        f"DNSM.h.CookinPossibleRecps.push(CustomLists.h.RANDOlist[$singles][{X}])",
        f"$first_below > {X} ? $r = min($first_most, {X}) : $second_below > {X}"
        f" ? $r = min($second_most, round({X} - $second_less)) : $r = round({X} - $third_less)",
        f"{W} = min({C}, $window)",
        Same(f"round(min($last_meal, max(0, $_ - floor(({W} - 1) / 2) + {X})))"),
    ),
    holes={
        "singles": NUMBER, "first_below": NUMBER, "r": Code(), "first_most": NUMBER, "second_below": NUMBER,
        "second_most": NUMBER, "second_less": NUMBER, "third_less": NUMBER, "window": NUMBER, "last_meal": NUMBER,
    },
))

#: ``CookingFireREQ``: the last meal's fire, capped, then grown past the cap.
FIRE = InBranch("CookingR", "CookingFireREQ", Pieces(
    (f"pow($fire_growth, max(0, {X} - $over)) * CustomLists.h.MealINFO[min($fire_cap, {X})][$fire_column] * $fire_times",),
    holes={"fire_growth": Number(), "over": NUMBER, "fire_cap": NUMBER, "fire_column": NUMBER,
           "fire_times": Number()},
))

#: ``CookingNewRecipeOdds``: each meal's odds, from one list.
ODDS = InBranch("CookingR", "CookingNewRecipeOdds", Pieces(
    (Same("CustomLists.h.RANDOlist[$odds][$_]"),), holes={"odds": NUMBER},
))

#: The roll runs from the last possible meal down.
DOWNWARD = Pieces(
    ('random.randomFloat() < CookingR("CookingNewRecipeOdds", this._GenINFO[69].length - (1 + $_), $$$)',),
    holes={}, anchor=Literal("CookingNewRecipeOdds"),
)


def _record(parts: dict[str, Json]) -> Record:
    """The constants of ``PossibleRecipes2``, ``CookingFireREQ`` and the roll.

    Raises:
        FactNotFound: If the fire's cap and the point it grows past differ.
    """
    possible, fire = table(parts, "possible"), table(parts, "fire")
    if fire["fire_cap"] != fire["over"]:
        raise FactNotFound(f"CookingFireREQ caps at {fire['fire_cap']} but grows past {fire['over']}")
    names = ("first_below", "first_most", "second_below", "second_most", "second_less", "third_less")
    return {
        "singles": possible["singles"], "odds": table(parts, "odds")["odds"],
        **{name: possible[name] for name in names},
        "window": possible["window"], "last_meal": possible["last_meal"],
        "fire_times": fire["fire_times"], "fire_cap": fire["fire_cap"], "fire_column": fire["fire_column"],
        "fire_growth": fire["fire_growth"],
    }


class RecipeRulesRecord(Model):
    """The ``recipe_rules`` record."""

    singles: int
    odds: int
    first_below: int
    first_most: int
    second_below: int
    second_most: int
    second_less: int
    third_less: int
    window: int
    last_meal: int
    fire_times: float
    fire_cap: int
    fire_column: int
    fire_growth: float


RECIPE_RULES = Fact(
    name="recipe_rules",
    at=WHOLE_FILE,
    about="which meals a Cooking table's spices can unlock, their fire and odds",
    read=Join({"possible": POSSIBLE, "fire": FIRE, "odds": ODDS, "downward": DOWNWARD}, record=_record),
    gives=RecipeRulesRecord,
    place=Place("Cooking"),
)
