"""Cooking Mastery's rules, read from code written the way the minified bundle writes it."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.cost_formula import at
from idleonwikibot.facts.shapes.values import entries, table
from idleonwikibot.facts.world_4.cooking.cooking_mastery.cooking_mastery import (
    COOKING_MASTERY_FLAVOURS,
    COOKING_MASTERY_RULES,
    COOKING_MASTERY_TEXTS,
)
from idleonwikibot.subjects.world_4.cooking.cooking import _flavour_text

CM = 'a.engine.getGameAttribute("CookMaster")'
AMOUNT = 'm._customBlock_Summoning2("BonusAmountcook",t,0)'

RULES = (
    'function s(e,t,i){if("BonusMultiCook"==e)return 1+100*c.asNumber(' + CM + '[0][0|t])/(c.asNumber('
    + CM + '[0][0|t])+5)/100;if("RankREQcook"==e)return c.asNumber("0 1 5 10 25 100 150 250 500".split(" ")[0|t]);'
    'if("BonusAmountcook"==e){if(99==i){if(1==t)return Math.max(0,c.asNumber(a.engine.getGameAttribute("DNSM")'
    '.h.CkMst_AcLvT)-1e3)*' + AMOUNT + ';if(2==t)return Math.max(0,c.asNumber(a.engine.getGameAttribute("Meals")'
    '[0][73])-75)*' + AMOUNT + ';if(3==t)return ' + AMOUNT + '/(25+' + AMOUNT + ')*250}return c.asNumber('
    + CM + '[2][0|t])*c.asNumber(a.engine.getGameAttribute("CustomLists").h.RandoListo2[8][0|t])}return 0}'
)
TEXTS = (
    'function d(){1==m._customBlock_Summoning("RibbonShelfUnlocked",0,0)&&(this._DT1=""+'
    '"Salty_hover,_which_is_currently_$_ladles. Spicy Sweet Smoky_+$%_chance Sour Savory".split(" ")[i])}'
)


def test_the_rules_read_the_multiplier_ranks_and_flavour_constants() -> None:
    source = (RULES + TEXTS).encode()
    records, refused = read_facts(parse(source), source,
                                  (COOKING_MASTERY_RULES, COOKING_MASTERY_FLAVOURS, COOKING_MASTERY_TEXTS))
    assert not refused
    assert records["cooking_mastery_rules"] == {"pct": 100.0, "soften": 5.0,
                                                "ranks": [0.0, 1.0, 5.0, 10.0, 25.0, 100.0, 150.0, 250.0, 500.0]}
    assert records["cooking_mastery_flavours"] == {"per_level_row": 8, "spicy_above": 1000.0, "sweet_meal": 73,
                                                   "sweet_above": 75.0, "smoky_soften": 25.0, "smoky_scale": 250.0}
    assert len(entries(table(records, "cooking_mastery_texts"), "texts")) == 6


def test_a_flavours_text_drops_the_clause_reading_the_players_progress() -> None:
    text = ("Boosts your Cooking Mastery EXP gains by +{% per POW 10 Ladles you've ever used, which is currently "
            "$ ladles used. @   @ Total Bonus:+^% EXP gains")
    assert _flavour_text(text) == "Boosts your Cooking Mastery EXP gains by +{% per POW 10 Ladles you've ever used."


def test_a_meals_multiplier_reaches_one_point_eight_at_twenty_points() -> None:
    formula = "1 + 100 * L / (L + 5) / 100"
    assert round(at(formula, 20), 3) == 1.8
    assert round(at(formula, 5), 3) == 1.5


def test_the_combined_calculator_multiplies_the_exp_flavours() -> None:
    formula = ("(1 + 200 * masterySalty * log(max(masteryLadles, 1)) / log(10) / 100)"
               " * (1 + 20 * masterySavory * masteryRank / 100)")
    boxes = {"masterySalty": 1, "masteryLadles": 1000, "masterySavory": 1, "masteryRank": 3}
    assert round(at(formula, 1, boxes), 6) == round(7 * 1.6, 6)
