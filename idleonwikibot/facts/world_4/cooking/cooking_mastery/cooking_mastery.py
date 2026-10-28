"""Cooking Mastery's rules, as ``Summoning2`` computes them.

Yellow points are spent on meals: ``BonusMultiCook`` is a meal's multiplier for
``L`` points on it, ``1 + pct * L / (L + soften) / pct``. Pink points are spent
on six flavours, each unlocked at a mastery rank (``RankREQcook``, a packed
list). A flavour's amount is ``CustomLists.RandoListo2[per_level_row][i]`` times
its level, and ``BonusAmountcook`` turns it into its bonus:

- 0: times ``log10`` of the ladles ever used;
- 1: times the account's Cooking LV above ``spicy_above``;
- 2: times the level of meal ``sweet_meal`` above ``sweet_above``;
- 3: ``smoky_scale * A / (smoky_soften + A)``, the extra chance a daily ribbon
  ranks up;
- 4: times the total rank of every ribbon;
- 5: times the mastery rank plus one.

The flavours' texts are the game's hovers, in flavour order.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int, Number, Words
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import dug, entries
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class CookingMasteryRulesRecord(Model):
    """The ``cooking_mastery_rules`` record."""

    pct: float
    soften: float
    ranks: list[float]


class CookingMasteryFlavoursRecord(Model):
    """The ``cooking_mastery_flavours`` record."""

    per_level_row: int
    spicy_above: float
    sweet_meal: int
    sweet_above: float
    smoky_soften: float
    smoky_scale: float


class CookingMasteryTextsRecord(Model):
    """The ``cooking_mastery_texts`` record: each flavour's hover, in order."""

    texts: list[str]


COOKING_MASTERY_RULES = Fact(
    name="cooking_mastery_rules",
    at=WHOLE_FILE,
    about="a meal's multiplier from yellow mastery points, and the ranks that unlock the flavours",
    read=Pieces(
        anchor=(Literal("BonusMultiCook"), Literal("RankREQcook")),
        pieces=(
            "1 + $pct * CookMaster[0][$_] / (CookMaster[0][$_] + $soften) / $pct",
            'if ("RankREQcook" == $_) { return $ranks.split(" ")[$_] }',
        ),
        holes={"pct": Number(), "soften": Number(), "ranks": Words(" ", least=6)},
        record=lambda holes: {"pct": holes["pct"], "soften": holes["soften"],
                              "ranks": [float(dug(one, str)) for one in entries(holes, "ranks")]},
    ),
    gives=CookingMasteryRulesRecord,
    place=Place("Cooking", "Cooking Mastery"),
)

COOKING_MASTERY_FLAVOURS = Fact(
    name="cooking_mastery_flavours",
    at=WHOLE_FILE,
    about="how each Cooking Mastery flavour's level becomes its bonus",
    read=Pieces(
        anchor=(Literal("BonusAmountcook"),),
        pieces=(
            'max(0, DNSM.h.CkMst_AcLvT - $spicyAbove) * Summoning2("BonusAmountcook", $_, 0)',
            'max(0, Meals[0][$sweetMeal] - $sweetAbove) * Summoning2("BonusAmountcook", $_, 0)',
            'Summoning2("BonusAmountcook", $_, 0) / ($smokySoften + Summoning2("BonusAmountcook", $_, 0))'
            " * $smokyScale",
            "CookMaster[2][$_] * CustomLists.h.RandoListo2[$perLevel][$_]",
        ),
        holes={"spicyAbove": Number(), "sweetMeal": Int(), "sweetAbove": Number(),
               "smokySoften": Number(), "smokyScale": Number(), "perLevel": Int()},
        record=lambda holes: {"per_level_row": holes["perLevel"], "spicy_above": holes["spicyAbove"],
                              "sweet_meal": holes["sweetMeal"], "sweet_above": holes["sweetAbove"],
                              "smoky_soften": holes["smokySoften"], "smoky_scale": holes["smokyScale"]},
    ),
    gives=CookingMasteryFlavoursRecord,
    place=Place("Cooking", "Cooking Mastery"),
)

COOKING_MASTERY_TEXTS = Fact(
    name="cooking_mastery_texts",
    at=WHOLE_FILE,
    about="the hover of each Cooking Mastery flavour",
    read=Pieces(
        anchor=(Literal("RibbonShelfUnlocked"),),
        pieces=('this._DT1 = "" + $texts.split(" ")[$_]',),
        holes={"texts": Words(" ", least=6)},
        record=lambda holes: {"texts": list(entries(holes, "texts"))},
    ),
    gives=CookingMasteryTextsRecord,
    place=Place("Cooking", "Cooking Mastery"),
)
