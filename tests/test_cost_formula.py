"""Cost formulas in the calculator gadget's language, and the subjects that publish them.

A formula a data page publishes is what the wiki's calculators evaluate at a
reader's level; these tests hold each one to the game's own rule, run from the
game's code, at three levels.
"""

from __future__ import annotations

import json
import math
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki import cost_formula
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import (
    arcade,
    boss,
    grimoire,
    tesseract,
    upgrade_vault,
)
from idleonwikibot.repos.arcade.arcade_bonus_cost_repo import (
    FACT,
    RULE,
    STAMP,
    ArcadeBonusCostRepo,
)
from idleonwikibot.repos.arcade.arcade_bonus_repo import ArcadeBonusRepo
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_rules import GameRule, game_rules
from idleonwikibot.repos.misc.upgrades.grimoire_upgrade_repo import GrimoireUpgradeRepo
from idleonwikibot.repos.misc.upgrades.tesseract_upgrade_repo import TesseractUpgradeRepo
from idleonwikibot.repos.misc.upgrades.vault_upgrade_repo import VaultUpgradeRepo
from idleonwikibot.repos.version import Version

VAULT_FACT, VAULT_RULE = "vault_cost_rule", "VaultUpgCost"


@pytest.fixture(scope="module")
def v122(extracted: Callable[..., Version]) -> Version:
    return extracted("1.22")


def test_a_number_is_written_in_full_for_the_gadget() -> None:
    # The gadget's tokenizer reads no exponent: `1e7` would be read as 1, then a
    # stray name, and the whole formula would fail on the page.
    assert cost_formula.number(1.35e14) == "135000000000000"
    assert cost_formula.number(2.5e-05) == "0.000025"
    assert cost_formula.number(1.025) == "1.025"
    assert cost_formula.number(8.0) == "8"
    assert cost_formula.number(-3.0) == "(0 - 3)"


@pytest.mark.parametrize("formula", ["L ** 2", "x + 1", "1e7 * L", "round(L)", "L if L else 1", "-L < 2"])
def test_what_the_gadget_cannot_read_is_refused(formula: str) -> None:
    # `round` is refused on purpose: the gadget's takes halves away from zero,
    # the game's `Math.round` takes them up; `jsround` is the game's.
    with pytest.raises(ValueError):
        cost_formula.check(formula)


def test_at_and_total_are_the_gadgets_atlevel_and_sumlevels() -> None:
    formula = "L + (8 + L) * pow(1.025, L)"
    assert cost_formula.at(formula, 0) == 8
    # Level by level, as the gadget's loop adds: Python's own `sum` compensates
    # for rounding and so parts from the page in the last bits.
    summed = 0.0
    for level in range(3):
        summed += cost_formula.at(formula, level)
    assert cost_formula.total(formula, 0, 3) == summed
    assert cost_formula.total(formula, 5, 5) == 0
    assert cost_formula.at("jsround(L)", 2.5) == 3
    assert cost_formula.at("jsround(L)", -2.5) == -2
    assert cost_formula.at("pow(10, L)", 400) == math.inf


def test_a_sum_the_gadget_refuses_is_refused() -> None:
    with pytest.raises(ValueError):
        cost_formula.total("L", 0, cost_formula.MOST_LEVELS + 1)


def test_every_arcade_cost_formula_is_the_games_rule(v122: Version) -> None:
    # The formula is written from constants read off `ArcadeCost`; the rule
    # itself runs here, so a constant read wrongly, or a row priced by the wrong
    # branch, fails at the level where they part.
    rules = game_rules(ArcadeBonusCostRepo.load(v122), FACT)
    assert rules is not None
    rows = arcade.arcade_shop_rows(Source.for_version(v122))
    assert len(rows) == 73
    for index, row in enumerate(rows):
        for level in (0, 50, 99):
            game = rules[RULE].run(index, bindings={"ArcadeUpg": {index: level}, STAMP: 0})
            assert cost_formula.at(row["costFormula"], level) == game, (row["bonus"], level)
        assert cost_formula.total(row["costFormula"], 0, 100) == row["costToMax"]


def test_the_showdown_formulas_give_the_listed_rows(v122: Version) -> None:
    payload = json.loads(boss.boss_data(Source.for_version(v122), "1.22").text)
    showdowns = payload["showdowns"]
    rows = showdowns["rows"]
    for row in (rows[0], rows[47], rows[95]):
        at = row["showdown"]
        assert cost_formula.at(showdowns["healthFormula"], at) == pytest.approx(row["health"], rel=1e-12)
        assert showdowns["rewards"][int(cost_formula.at(showdowns["rewardFormula"], at))] == row["reward"]


#: `VaultUpgCost`'s terms with every discount the player earns at nothing: the
#: published cost is the game's price before them.
NO_VAULT_DISCOUNTS: dict[str, object] = {
    'Summoning("VaultUpgBonus",13,0)': 0,
    "OptionsListAccount": {437: 0},
    "Companions(99)": 0,
    'SushiStuff("RoG_BonusQTY",38,0)': 0,
    'SushiStuff("RoG_BonusQTY",47,0)': 0,
}


def vault_cost(rule: GameRule, position: int, level: int, base: float, scaling: float) -> float:
    """The game's ``VaultUpgCost`` for the upgrade at ``position`` and ``level``, before discounts."""
    lists = {"h": {"UpgradeVault": {position: {1: base, 2: scaling}}}}
    return rule.run(position, 0, bindings={**NO_VAULT_DISCOUNTS, "UpgVault": {position: level}, "CustomLists": lists})


def test_every_vault_cost_formula_is_the_games_rule(v122: Version) -> None:
    # The formula folds the rule's later-position growth into one multiplier
    # from the repository; running the rule for every row at three levels
    # catches a multiplier read for the wrong position.
    repo = VaultUpgradeRepo.load(v122)
    rules = game_rules(repo, VAULT_FACT)
    if rules is None:
        pytest.skip(f"1.22's facts predate {VAULT_FACT}: extract --facts-only --version 1.22")
    rows = repo.as_list
    assert len(rows) == 90
    for position, one in enumerate(rows):
        formula = upgrade_vault.cost_formula(one)
        assert formula is not None, one.name
        for level in (0, 25, 100):
            game = vault_cost(rules[VAULT_RULE], position, level, float(one.base_cost), float(one.cost_scaling))
            assert cost_formula.at(formula, level) == pytest.approx(game, rel=1e-12), (one.name, level)


#: The value of each curve kind Arcade publishes, at a level, as Module:PerLevel
#: and the gadget compute it.
CURVE_VALUE = {
    "add": lambda one, level: one["per"] * level,
    "decay": lambda one, level: one["x1"] * level / (one["x2"] + level),
    "intervalAdd": lambda one, level: one["x1"] + math.floor(level / one["x2"]),
}


def test_every_arcade_curve_is_the_games_scaling(v122: Version) -> None:
    # The curve is mapped from the game's func by name; running the game's own
    # scaling beside it catches a kind mapped to the wrong shape.
    rows = arcade.arcade_shop_rows(Source.for_version(v122))
    scalings = [one.scaling for one in ArcadeBonusRepo.load(v122).as_list]
    assert sum(1 for row in rows if row["curve"]) == 73
    for row, scaling in zip(rows, scalings, strict=True):
        for level in (0, 50, 99):
            got = CURVE_VALUE[row["curve"]["kind"]](row["curve"], level)
            assert got == pytest.approx(float(scaling.at(level)), rel=1e-12), (row["bonus"], level)


#: The masterclass discounts both books' costs read, at nothing.
NO_MASTERCLASS_DISCOUNTS: dict[str, object] = {
    'Summoning("First3MC_CostRedux",0,0)': 1,
    'Summoning("AllMasterclassCostRedux",0,0)': 1,
}


@pytest.mark.parametrize(
    ("fact", "rule", "repo", "levels", "table", "subject", "terms"),
    [
        ("grimoire_cost_rule", "GrimoireUpgCost", GrimoireUpgradeRepo, "Grimoire", "GrimoireUpg", grimoire, {}),
        ("arcane_cost_rule", "ArcaneUpgCost", TesseractUpgradeRepo, "Arcane", "ArcaneUpg", tesseract,
         {'ArcaneType("ArcaneUpgBonus",49,0)': 0, "getLOG(OptionsListAccount[392])": 0}),
    ],
)
def test_every_masterclass_cost_formula_is_the_games_rule(
    v122: Version,
    fact: str,
    rule: str,
    repo: type[Repository[Any]],
    levels: str,
    table: str,
    subject: object,
    terms: dict[str, object],
) -> None:
    # The position multiplier (3 x 1.05^t, 3 x 1.04^t) is folded into the
    # formula; running the rule for every row catches a row's position read
    # from the published order rather than the game's.
    loaded = repo.load(v122)
    rules = game_rules(loaded, fact)
    if rules is None:
        pytest.skip(f"1.22's facts predate {fact}: extract --facts-only --version 1.22")
    for position, one in enumerate(loaded.as_list):
        formula = subject.cost_formula(position, one)  # type: ignore[attr-defined]
        # Levels the upgrade has: a single purchase (most 1, growth 99999) is
        # priced at 0 only, and its price past that overflows a float.
        for level in sorted({0, min(10, int(one.max_level) - 1), min(25, int(one.max_level) - 1)}):
            lists = {"h": {table: {position: {1: float(one.base_cost), 2: float(one.cost_scaling)}}}}
            game = rules[rule].run(position, 0, bindings={
                **NO_MASTERCLASS_DISCOUNTS, **terms, levels: {position: level}, "CustomLists": lists})
            assert cost_formula.at(formula, level) == pytest.approx(game, rel=1e-12), (str(one.name), level)
