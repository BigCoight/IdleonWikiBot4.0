"""Gaming's levelled upgrades as formulas of their level, and the stats they feed."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.repos.base import Loader
from idleonwikibot.repos.misc.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.rule_text import level_formula
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world5.gaming_shop_upgrade_repo import (
    GamingShopUpgradeRepo,
    value_at,
)

LEVEL = 'c.asNumber(a.engine.getGameAttribute("GamingSprout")[25+t|0][0])'


def test_a_choice_on_the_input_is_taken_and_its_index_worked_out() -> None:
    code = f"1==t?Math.floor(10*{LEVEL})/10:2==t?Math.round(5*{LEVEL}):{LEVEL}"
    terms = {"GamingSprout[27][0]": "L", "GamingSprout[26][0]": "L"}
    assert level_formula(code, terms, ("t",), (2,)) == "jsround(5 * L)"
    assert level_formula(code, terms, ("t",), (1,)) == "floor(10 * L) / 10"


def test_numbers_are_written_in_full_and_constants_bound() -> None:
    code = 'a.engine.getGameAttribute("CustomLists").h.Box[0|t][1]*Math.pow(10,5e3)/4*Math.pow(1.4,.5)'
    assert level_formula(code, {"CustomLists.h.Box[3][1]": 15}, ("t",), (3,)) == \
        "15 * pow(10, 5000) / 4 * pow(1.4, 0.5)"


def test_a_term_nobody_named_is_refused() -> None:
    with pytest.raises(RuleRefused):
        level_formula('a.engine.getGameAttribute("Gaming")[9]+1', {"Gaming[7]": "L"})


def test_a_formula_is_worked_as_a_calculator_works_it() -> None:
    assert value_at("jsround(2.5 * L)", 1) == 3
    assert value_at("max(1, pow(1.2, L - 1))", 0) == 1
    with pytest.raises(RuleRefused):
        value_at("__import__('os')", 1)


def test_build_122_upgrades_are_the_games_formulas(extracted: Callable[[str], Version]) -> None:
    rows = Loader(extracted("1.22")).get(GamingShopUpgradeRepo).by_key
    assert rows["Autumn Squirrel (Upgrade 1)"].bonus_formula == "1 + 8 * L / (250 + L)"
    assert rows["Autumn Squirrel (Upgrade 2)"].text == "+{% faster"
    assert rows["King Rat of Olde (Upgrade 1)"].text == "+{% extra King Tokens/hr"
    assert rows["King Rat of Olde (Upgrade 1)"].cost_formula == "2 * (pow(1.15, L) + L)"
    assert rows["Kitsune Roxie"].cost_formula == "15 * pow(10, 14) / 4 * pow(1.4, L)"
    assert rows["Mutation (Upgrade)"].bonus_formula == "0.13 + 0.11 * L / (150 + L)"
    assert rows["Mutation (Upgrade)"].bonus_curve is None
    assert rows["Bog Log (Highest Round)"].bonus_formula == "max(1, pow(1.2, L - 1))"


def test_build_122_gaming_stats_read_their_upgrades(extracted: Callable[[str], Version]) -> None:
    stats = Loader(extracted("1.22")).get(StatBonusRepo).by_key
    speed = {one.name for one in stats["GamingStatType.SproutGrowthTime"].grants}
    assert {"Sprout Speed", "Chartreuse", "Minty Blue", "Purrmep", "Kitsune Roxie",
            "Autumn Squirrel (Upgrade 2)"} <= speed
    evolution = stats["GamingStatType.SproutGrowthCHANCE"]
    assert evolution.name == "Gaming Evolution Chance"
    assert "Mutation (Upgrade)" in {one.name for one in evolution.grants}
    assert "Dreadnaught Captain" in {one.name for one in stats["Minehead.Glimbo_Cost"].grants}


def test_build_122_imports_and_shops_are_tables_of_the_gaming_page(extracted: Callable[[str], Version]) -> None:
    from idleonwikibot.core.wiki.source import Source
    from idleonwikibot.subjects.gaming import Gaming

    tables = Gaming(Source.for_version(extracted("1.22")), "1.22").payload()["_tables"]
    imports = {one["name"]: one for one in tables["imports"]["rows"]}
    assert len(imports) == 9
    assert imports["Kitsune Roxie"]["cost_formula"] == "15 * pow(10, 14) / 4 * pow(1.4, L)"
    assert imports["Kitsune Roxie"]["unlock_cost"] == 15e14
    assert imports["Little Sprinkler"]["picture_file"] == "Gaming Imports Little Splinker.png"
    assert imports["POiNG Controller"].get("bonus_formula") is None
    acorns = {one["name"]: one for one in tables["acornShop"]["rows"]}
    assert acorns["Autumn Squirrel (Upgrade 2)"]["bonus"] == "+'''{(3 × level)^0.8}'''% faster"
    assert tables["kingRat"]["constant"]["unit"] == " King Tokens"
    multis = [one["multi"] for one in tables["bogLog"]["rows"]]
    assert multis[:4] == [1, 1.2, 1.44, 1.728]


def test_a_test_of_the_level_is_written_as_the_calculators_choice() -> None:
    code = 'return 24<c.asNumber(a.engine.getGameAttribute("GamingSprout")[32][1])?1:Math.pow(2,m._customBlock_X(1))'
    assert level_formula(code.removeprefix("return "), {"GamingSprout[32][1]": "L"}, others=0) == \
        "ifless(24, L, 1, pow(2, 0))"


def test_build_122_snail_and_crowns(extracted: Callable[[str], Version]) -> None:
    from idleonwikibot.core.wiki.source import Source
    from idleonwikibot.subjects.gaming import Gaming

    tables = Gaming(Source.for_version(extracted("1.22")), "1.22").payload()["_tables"]
    snails = {one["level"]: one for one in tables["snails"]["rows"]}
    assert (snails[1]["success"], snails[1]["multi"]) == (0.9, 2)
    assert snails[25]["success"] == 0.4
    odds = {one["evolution"]: one["chance"] for one in tables["crownOdds"]["rows"]}
    assert (odds[0], odds[8]) == (0.05, 1)
    grid = {one["plant"]: one for one in tables["crownGrid"]["rows"]}
    assert round(grid[0]["e0"], 6) == 0.0652
    assert "34.8%" in tables["crownRules"]["rows"][1]["text"]


def test_build_122_calculator_lines_read_as_the_words_do(extracted: Callable[[str], Version]) -> None:
    from idleonwikibot.core.wiki import cost_formula
    from idleonwikibot.core.wiki.source import Source
    from idleonwikibot.subjects.gaming import Gaming

    tables = Gaming(Source.for_version(extracted("1.22")), "1.22").payload()["_tables"]
    rat = {one["number"]: one for one in tables["kingRat"]["rows"]}
    assert cost_formula.at(rat[2]["bonus_formula"], 100) == 4 and rat[2]["bonus_unit"] == "x"
    assert round(cost_formula.at(rat[3]["bonus_formula"], 77), 2) == 2.54
    assert rat[1]["bonus_unit"] == "%"
    odds = {one["stage"]: one for one in tables["crownOdds"]["rows"]}
    assert set(odds) == set(range(1, 11))
    estimate = cost_formula.at(odds[1]["with_formula"], 2, {"crownmulti": 100})
    assert round(estimate, 4) == round(5 / 1.111 ** 2, 4)
