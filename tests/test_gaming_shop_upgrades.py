"""Gaming's levelled upgrades as formulas of their level, and the stats they feed."""

from __future__ import annotations

from collections.abc import Callable, Mapping

import pytest

from idleonwikibot.core.extract.game_values import JsonLike, is_entry
from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.rule_text import level_formula
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.world_5.gaming.gaming_shop_upgrade_repo import (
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


def test_upgrades_are_the_games_formulas(cut: Callable[..., Version]) -> None:
    rows = Loader(cut()).get(GamingShopUpgradeRepo).by_key
    assert rows["Autumn Squirrel (Upgrade 1)"].bonus_formula == "1 + 8 * L / (250 + L)"
    assert rows["Autumn Squirrel (Upgrade 2)"].text == "+{% faster"
    assert rows["King Rat of Olde (Upgrade 1)"].text == "+{% extra King Tokens/hr"
    assert rows["King Rat of Olde (Upgrade 1)"].cost_formula == "2 * (pow(1.15, L) + L)"
    assert rows["Kitsune Roxie"].cost_formula == "15 * pow(10, 14) / 4 * pow(1.4, L)"
    assert rows["Mutation (Upgrade)"].bonus_formula == "0.13 + 0.11 * L / (150 + L)"
    # The text shows the chance as a percentage, so the curve holds the formula's figures times 100.
    mutation = rows["Mutation (Upgrade)"].bonus_curve
    assert mutation is not None
    assert (mutation.kind, mutation.base, mutation.x1, mutation.x2) == ("decay", 13, 11, 150)
    # A value no shape draws carries its formula, which the calculator works.
    log = rows["Bog Log (Highest Round)"]
    assert log.bonus_formula == "max(1, pow(1.2, L - 1))"
    assert log.bonus_curve is not None and (log.bonus_curve.kind, log.bonus_curve.formula) == ("formula", log.bonus_formula)


def test_gaming_stats_read_their_upgrades(cut: Callable[..., Version]) -> None:
    stats = Loader(cut()).get(StatBonusRepo).by_key
    speed = {one.name for one in stats["GamingStatType.SproutGrowthTime"].grants}
    assert {"Sprout Speed", "Chartreuse", "Minty Blue", "Purrmep", "Kitsune Roxie",
            "Autumn Squirrel (Upgrade 2)"} <= speed
    evolution = stats["GamingStatType.SproutGrowthCHANCE"]
    assert evolution.name == "Gaming Evolution Chance"
    assert "Mutation (Upgrade)" in {one.name for one in evolution.grants}
    assert "Dreadnaught Captain" in {one.name for one in stats["Minehead.Glimbo_Cost"].grants}


def _tables(build: Version) -> Mapping[str, JsonLike]:
    """The Gaming page's tables, typed."""
    from idleonwikibot.core.wiki.source import Source
    from idleonwikibot.subjects.world_5.gaming.gaming import Gaming

    found = Gaming(Source.for_version(build), build.version).payload().get("_tables")
    assert is_entry(found)
    return found


def _rows(tables: Mapping[str, JsonLike], name: str, key: str) -> dict[str, Mapping[str, JsonLike]]:
    """One table's rows by ``key``, as text."""
    table = tables.get(name)
    rows = table.get("rows") if is_entry(table) else None
    return {str(one.get(key)): one for one in rows if is_entry(one)} if isinstance(rows, list) else {}


def _number(value: JsonLike) -> float:
    assert isinstance(value, int | float)
    return float(value)


def test_imports_and_shops_are_tables_of_the_gaming_page(cut: Callable[..., Version]) -> None:
    tables = _tables(cut())
    imports = _rows(tables, "imports", "name")
    assert len(imports) == 9
    assert imports["Kitsune Roxie"]["cost_formula"] == "15 * pow(10, 14) / 4 * pow(1.4, L)"
    assert imports["Kitsune Roxie"]["unlock_cost"] == 15e14
    assert imports["Little Sprinkler"]["picture_file"] == "Gaming Imports Little Splinker.png"
    assert imports["POiNG Controller"].get("bonus_formula") is None
    acorns = _rows(tables, "acornShop", "name")
    assert acorns["Autumn Squirrel (Upgrade 2)"]["bonus"] == "+'''{(3 × level)^0.8}'''% faster"
    rat = tables.get("kingRat")
    constant = rat.get("constant") if is_entry(rat) else None
    assert is_entry(constant) and constant.get("unit") == " King Tokens"
    multis = [one["multi"] for one in _rows(tables, "bogLog", "guess").values()]
    assert multis[:4] == [1, 1.2, 1.44, 1.728]


def test_a_test_of_the_level_is_written_as_the_calculators_choice() -> None:
    code = 'return 24<c.asNumber(a.engine.getGameAttribute("GamingSprout")[32][1])?1:Math.pow(2,m._customBlock_X(1))'
    assert level_formula(code.removeprefix("return "), {"GamingSprout[32][1]": "L"}, others=0) == \
        "ifless(24, L, 1, pow(2, 0))"


def test_snail_and_crowns(cut: Callable[..., Version]) -> None:
    tables = _tables(cut())
    snails = _rows(tables, "snails", "level")
    assert (snails["1"]["success"], snails["1"]["multi"]) == (0.9, 2)
    assert snails["25"]["success"] == 0.4
    odds = {key: one["chance"] for key, one in _rows(tables, "crownOdds", "evolution").items()}
    assert (odds["0"], odds["8"]) == (0.05, 1)
    grid = _rows(tables, "crownGrid", "plant")
    assert round(_number(grid["0"]["e0"]), 6) == 0.0652
    assert "34.8%" in str(_rows(tables, "crownRules", "rule")["2"]["text"])


def test_calculator_lines_read_as_the_words_do(cut: Callable[..., Version]) -> None:
    from idleonwikibot.core.wiki import cost_formula

    tables = _tables(cut())
    rat = _rows(tables, "kingRat", "number")
    assert cost_formula.at(str(rat["2"]["bonus_formula"]), 100) == 4 and rat["2"]["bonus_unit"] == "x"
    assert round(cost_formula.at(str(rat["3"]["bonus_formula"]), 77), 2) == 2.54
    assert rat["1"]["bonus_unit"] == "%"
    odds = _rows(tables, "crownOdds", "stage")
    assert set(odds) == {str(one) for one in range(1, 11)}
    estimate = cost_formula.at(str(odds["1"]["with_formula"]), 2, {"crownmulti": 100})
    assert round(estimate, 4) == round(5 / 1.111 ** 2, 4)
