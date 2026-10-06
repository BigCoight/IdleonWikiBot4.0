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

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

N = r"(\d+(?:\.\d+)?)"


def _plain(code: str) -> str:
    return (
        code.replace("a.engine.getGameAttribute(", "GA(").replace("c.asNumber", "")
        .replace('(GA("DNSM").h.CookinPossibleRecpsDN1)', "X")
        .replace('(GA("DNSM").h.CookinPossibleRecpsDN2)', "W")
        .replace('(GA("DNSM").h.CookinPossibleRecpsDN3)', "C")
        .replace('GA("CustomLists").h.', "CL.")
    )


def _one(pattern: str, text: str, what: str) -> tuple[str, ...]:
    found = set(re.findall(pattern, text))
    if len(found) != 1:
        raise FactNotFound(f"{what}: {len(found)} matches of the known shape")
    one = found.pop()
    return one if isinstance(one, tuple) else (one,)


def read_recipe_rules(root: Node, source: bytes) -> Record:
    """The constants of ``PossibleRecipes2``, ``CookingFireREQ`` and the roll.

    Raises:
        FactNotFound: If a rule is missing or not the shape above.
    """
    code = _plain(text_of(root, source))
    at = code.find('if("PossibleRecipes2"==e)')
    if at < 0:
        raise FactNotFound("PossibleRecipes2 is not in the code")
    body = code[at:at + 3000]
    singles = _one(r"CPR\.push\(\(CL\.RANDOlist\[(\d+)\]\[0\|X\]\)\)", body.replace(
        'GA("DNSM").h.CookinPossibleRecps.push', "CPR.push"), "the spices' own meals")[0]
    bands = _one(r"if\((\d+)>X\?\(s=GA\(\"DNSM\"\),r=Math\.min\((\d+),X\)\):(\d+)>X\?\(s=GA\(\"DNSM\"\),"
                 r"r=Math\.min\((\d+),Math\.round\(X-(\d+)\)\)\):\(s=GA\(\"DNSM\"\),r=Math\.round\(X-(\d+)\)\)",
                 body, "the sum's bands")
    window = _one(r"r=Math\.min\(C,(\d+)\)", body, "the window")[0]
    last = _one(r"Math\.round\(Math\.min\((\d+),Math\.max\(0,X\+\(i-Math\.floor\(\(W-1\)/2\)\)\)\)\)", body,
                "the last meal")[0]
    fire = _one(r'"CookingFireREQ"==e\)return .*?' + N + r"\*\(CL\.MealINFO\[0\|Math\.min\((\d+),X\)\]\[(\d+)\]\)"
                r"\*Math\.pow\(" + N + r",Math\.max\(0,X-(\d+)\)\);", code, "CookingFireREQ")
    odds = _one(r'"CookingNewRecipeOdds"==e\?[^?]*\?\(CL\.RANDOlist\[(\d+)\]\[0\|t\]\)\*', code,
                "the odds list")[0]
    downward = re.search(r"c\.randomFloat\(\)<p\._customBlock_CookingR\(\"CookingNewRecipeOdds\",this\._GenINFO\[69\]"
                         r"\.length-\(1\+n\)", code)
    if downward is None:
        raise FactNotFound("the roll does not run from the last possible meal down")
    first_below, first_most, second_below, second_most, second_less, third_less = bands
    times, cap, column, growth, over = fire
    if cap != over:
        raise FactNotFound(f"CookingFireREQ caps at {cap} but grows past {over}")
    return {
        "singles": int(singles), "odds": int(odds),
        "first_below": int(first_below), "first_most": int(first_most),
        "second_below": int(second_below), "second_most": int(second_most),
        "second_less": int(second_less), "third_less": int(third_less),
        "window": int(window), "last_meal": int(last),
        "fire_times": float(times), "fire_cap": int(cap), "fire_column": int(column),
        "fire_growth": float(growth),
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
    read=read_recipe_rules,
    gives=RecipeRulesRecord,
)
