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
from idleonwikibot.core.wiki.curves import whole
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import expanded
from idleonwikibot.facts.registry import fact_named
from idleonwikibot.facts.rules import GameRule
from idleonwikibot.facts.world7.jelly_rules import JELLY_RULES
from idleonwikibot.facts.world7.table_rules import ARCADE_COST
from idleonwikibot.facts.world7.zenith_market_cost import ZENITH_MARKET_COST
from idleonwikibot.repos.arcade.arcade_bonus_cost_repo import (
    RULE,
    STAMP,
    ArcadeBonusCostRepo,
)
from idleonwikibot.repos.arcade.arcade_bonus_repo import ArcadeBonusRepo
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.dungeons.dungeon_item_repo import RARITIES, DungeonItemRepo
from idleonwikibot.repos.misc.arcane_crystal_step_facts import ArcaneCrystalStepFacts
from idleonwikibot.repos.misc.compass_upgrade_repo import CompassUpgradeRepo
from idleonwikibot.repos.misc.gem_shop_item_repo import GemShopItemRepo
from idleonwikibot.repos.misc.killroy_prime_facts import KillroyPrimeFacts
from idleonwikibot.repos.misc.minigame_upgrade_facts import MinigameUpgradeFacts
from idleonwikibot.repos.misc.rando_list_repo import RandoListRepo
from idleonwikibot.repos.misc.tome_line_repo import TomeLineRepo
from idleonwikibot.repos.misc.upgrades.armory_upgrade_repo import ArmoryUpgradeRepo
from idleonwikibot.repos.misc.upgrades.grimoire_upgrade_repo import GrimoireUpgradeRepo
from idleonwikibot.repos.misc.upgrades.tesseract_upgrade_repo import TesseractUpgradeRepo
from idleonwikibot.repos.misc.upgrades.vault_upgrade_repo import VaultUpgradeRepo
from idleonwikibot.repos.published import published
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world2.post_office_streak_facts import PostOfficeStreakFacts
from idleonwikibot.repos.world3.atom_collider_repo import AtomColliderRepo
from idleonwikibot.repos.world4.breeding_upgrade_effect_facts import (
    BreedingUpgradeEffectFacts,
)
from idleonwikibot.repos.world4.breeding_upgrade_repo import BreedingUpgradeRepo
from idleonwikibot.repos.world4.cooking_meal_level_cost_repo import (
    CookingMealLevelCostRepo,
)
from idleonwikibot.repos.world5.gaming_palette_repo import GamingPaletteRepo
from idleonwikibot.repos.world5.gaming_palette_rule_facts import ONLY as PALETTE_RULE
from idleonwikibot.repos.world5.gaming_palette_rule_facts import GamingPaletteRuleFacts
from idleonwikibot.repos.world5.hole.hole_measurement_repo import HoleMeasurementRepo
from idleonwikibot.repos.world6.farming_market_upgrade_repo import (
    FarmingMarketUpgradeRepo,
)
from idleonwikibot.repos.world6.sneaking_upgrade_repo import SneakingUpgradeRepo
from idleonwikibot.repos.world6.summoning_upgrade_repo import SummoningUpgradeRepo
from idleonwikibot.repos.world7.bubba_upgrade_repo import BubbaUpgradeRepo
from idleonwikibot.repos.world7.clamworks_upgrade_repo import ClamworksUpgradeRepo
from idleonwikibot.repos.world7.coral_reef_upgrade_repo import CoralReefUpgradeRepo
from idleonwikibot.repos.world7.jelly_upgrade_repo import JellyUpgradeRepo
from idleonwikibot.repos.world7.minehead_upgrade_repo import MineheadUpgradeRepo
from idleonwikibot.repos.world7.orion_upgrade_repo import OrionUpgradeRepo
from idleonwikibot.repos.world7.poppy_upgrade_repo import PoppyUpgradeRepo
from idleonwikibot.repos.world7.spelunking.spelunking_upgrade_repo import (
    SpelunkingUpgradeRepo,
)
from idleonwikibot.repos.world7.sushi_station_upgrade_repo import SushiStationUpgradeRepo
from idleonwikibot.repos.world7.zenith_market_upgrade_repo import ZenithMarketUpgradeRepo
from idleonwikibot.subjects import (
    arcade,
    atom_collider,
    boss,
    breeding_tables,
    bubba,
    clamworks,
    classes,
    cooking,
    coral_reef,
    dungeon_items,
    farming,
    gaming,
    gemshop,
    grimoire,
    jelly_operator,
    killroy,
    minehead,
    minigames,
    orion,
    poppy,
    post_office,
    royal_armory,
    sneaking,
    sushi_station,
    tesseract,
    tome,
    upgrade_vault,
    windwalker,
    zenith_market,
)
from idleonwikibot.subjects.caverns import camp as caverns_camp
from idleonwikibot.subjects.caverns import workshop as caverns_workshop
from idleonwikibot.subjects.spelunking import shop as spelunking_shop

SUMMONING_FACT = "summoning_cost_rules"
VAULT_RULE = "VaultUpgCost"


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


def test_a_folded_formula_drops_what_reads_no_name_and_keeps_its_value() -> None:
    # A rule written with each discount at none carries `1 / (1 + 0 / 100)` factors.
    rule = "1 / (1 + 0 / 100) * ((20 * pow(10 + 3 * promotion, 1 - 1)) / 5 * pow(5, L) + (2 * L + pow(L, 1.5)))"
    shown = cost_formula.folded(rule)
    assert shown == "4 * pow(5, L) + (2 * L + pow(L, 1.5))"
    for level in (0, 7, 30):
        assert cost_formula.at(shown, level, {"promotion": 2}) == cost_formula.at(rule, level, {"promotion": 2})
    assert cost_formula.folded("Multikill / 1000 * 1 * level") == "Multikill / 1000 * level"
    assert cost_formula.folded("-(2) * L + 0 * pow(L, 3)") == "(0 - 2) * L"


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
    rules = ArcadeBonusCostRepo.load(v122).rules(ARCADE_COST)
    assert rules is not None
    rows = arcade.arcade_shop_rows(Source.for_version(v122))
    assert len(rows) == 73
    for index, row in enumerate(rows):
        for level in (0, 50, 99):
            game = rules[RULE].run(index, bindings={"ArcadeUpg": {index: level}, STAMP: 0})
            assert cost_formula.at(row["costFormula"], level) == game, (row["bonus"], level)
        assert cost_formula.total(row["costFormula"], 0, 100) == row["costToMax"]


def test_the_showdown_formulas_give_the_listed_rows(v122: Version) -> None:
    payload = boss._payload(Source.for_version(v122), "1.22")
    showdowns = payload["showdowns"]
    rows = expanded(showdowns)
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
    rules = repo.rules(fact_named(SUMMONING_FACT))
    if rules is None:
        pytest.skip(f"1.22's facts predate {SUMMONING_FACT}: extract --facts-only --version 1.22")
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
        (SUMMONING_FACT, "GrimoireUpgCost", GrimoireUpgradeRepo, "Grimoire", "GrimoireUpg", grimoire, {}),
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
    rules = loaded.rules(fact_named(fact))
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


#: `UpgCost`'s (Summoning) discounts at nothing.
NO_SUMMONING_DISCOUNTS: dict[str, object] = {
    "getbonus2(1,595,-1)": 0,
    'JellyOperation("RoG_BonusQTY",27,0)': 0,
    'SushiStuff("RoG_BonusQTY",9,0)': 0,
    'SushiStuff("RoG_BonusQTY",34,0)': 0,
    'ArcaneType("ArcaneUpgBonus",54,0)': 0,
    **{f'Summoning("SummUpgBonus",{at},0)': 0 for at in (49, 57, 72, 75)},
}


def owlz(row: int, cost: float, growth: float) -> dict[str, object]:
    """``CustomLists.h.Owlz`` holding one row's cost and growth."""
    return {"h": {"Owlz": {row: {1: cost, 2: growth}}}}


def levels_within(most: object) -> list[int]:
    """Three levels the upgrade has (0 only for a single purchase)."""
    top = int(most) - 1 if isinstance(most, int | float) and 0 < most < 9999 else 100
    return sorted({0, min(10, top), min(25, top)})


def test_every_summoning_orion_and_poppy_cost_formula_is_the_games_rule(v122: Version) -> None:
    # Orion's and Poppy's first upgrades are priced by the level as well;
    # running every rule catches a first row priced as the rest.
    repo = SummoningUpgradeRepo.load(v122)
    rules = repo.rules(fact_named(SUMMONING_FACT))
    if rules is None:
        pytest.skip(f"1.22's facts predate {SUMMONING_FACT}: extract --facts-only --version 1.22")
    checked = 0
    for position, one in enumerate(repo.as_list):
        formula = cost_formula.geometric(float(one.cost), float(one.cost_exponent))
        for level in levels_within(one.max_level):
            lists = {"h": {"SummonUPG": {position: {4: float(one.cost), 5: float(one.cost_exponent)}}}}
            game = rules["UpgCost"].run(position, 0, bindings={
                **NO_SUMMONING_DISCOUNTS, "DNSM": {"h": {"CalcTalentMAP": {"h": {595: 0}}}},
                "OptionsListAccount": {319: 0}, "CustomLists": lists,
                'PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623")': {"_GenINFO": {170: 0, "170": 0}},
                "Summon": {0: {position: level}}})
            assert cost_formula.at(formula, level) == pytest.approx(game, rel=1e-12), (str(one.name), level)
            checked += 1
    for key, owl in OrionUpgradeRepo.load(v122).items():
        position = int(key)
        formula = orion.cost_formula(position, float(owl.cost), float(owl.cost_exponent))
        for level in (0, 10, 25):
            game = rules["OwlCost"].run(position, 0, bindings={
                'Summoning("OwlMegafeather",2,0)': 0, 'Summoning("OwlMegafeather",8,0)': 0,
                "OptionsListAccount": {254: 0, 257: 0, 261: 0, 254 + position: level},
                "CustomLists": owlz(position, float(owl.cost), float(owl.cost_exponent))})
            assert cost_formula.at(formula, level) == pytest.approx(game, rel=1e-12), (str(owl.name), level)
            checked += 1
    for key, roo in PoppyUpgradeRepo.load(v122).items():
        row = int(key)
        formula = poppy.cost_formula(row, float(roo.cost), float(roo.cost_exponent))
        tar = row - poppy.FIRST_ROW >= poppy.POND_UPGRADES
        position = row - poppy.FIRST_ROW - (poppy.POND_UPGRADES if tar else 0)
        for level in (0, 10, 25):
            terms: dict[str, object] = {
                "DNSM": {"h": {}}, 'Summoning("RooMegafeather",10,0)': 0,
                "CustomLists": owlz(row, float(roo.cost), float(roo.cost_exponent))}
            if tar:
                terms["OptionsListAccount"] = {304: 0, 297 + position: level}
                game = rules["RooCost_T"].run(position, 0, bindings=terms)
            else:
                terms.update({'Summoning("EventShopOwned",52,0)': 0, 'Summoning("RooRESETbon",2,0)': 0,
                              "OptionsListAccount": {268: 0, 272: 0, 300: 0, 304: 0, 268 + position: level}})
                game = rules["RooCost"].run(position, 0, bindings=terms)
            assert cost_formula.at(formula, level) == pytest.approx(game, rel=1e-12), (str(roo.name), level)
            checked += 1
    assert checked >= 3 * (9 + 20)


def test_every_bubba_cost_formula_is_the_games_rule(v122: Version) -> None:
    repo = BubbaUpgradeRepo.load(v122)
    rules = repo.rules(fact_named("bubba_cost_rule"))
    if rules is None:
        pytest.skip("1.22's facts predate bubba_cost_rule: extract --facts-only --version 1.22")
    for position, (_name, one) in enumerate(repo.items()):
        formula = bubba.cost_formula(position, one)
        lists = {"h": {"BubbaUpg": {position: {1: float(one.cost_multiplier), 2: float(one.cost_exponent)}}}}
        for level in levels_within(one.max_level):
            game = rules["UpgCost"].run(position, 0, bindings={
                'Minehead("BonusQTY",5,0)': 0, 'Bubbastuff("CharismaBonus",1,0)': 0,
                **{f'Bubbastuff("TotUpgBonus",{at},0)': 0 for at in (4, 18, 26)},
                "Bubba": {1: {position: level}}, "CustomLists": lists})
            assert cost_formula.at(formula, level) == pytest.approx(game, rel=1e-12), (str(one.name), level)


#: `AtomCost`'s reductions at nothing.
NO_ATOM_REDUCTIONS: dict[str, object] = {
    'GamingStatType("PaletteBonus",35,0)': 0,
    'StampBonusOfTypeX("AtomCost")': 0,
    'AtomCollider("AtomBonuses",9,0)': 0,
    'GamingStatType("SuperBitType",21,0)': 0,
    'Summoning("GrimoireUpgBonus",51,0)': 0,
    'Windwalker("CompassBonus",50,0)': 0,
    'Bubbastuff("BubbaRoG_Bonuses",7,0)': 0,
    "TowerInfo": {8: 0},
    "Tasks": {2: {4: {6: 0}}},
}


def test_every_atom_cost_formula_is_the_games_rule(v122: Version) -> None:
    # The price is floored below a million and left whole above it: levels on
    # both sides of that line are checked.
    repo = AtomColliderRepo.load(v122)
    rules = repo.rules(fact_named("atom_cost_rule"))
    if rules is None:
        pytest.skip("1.22's facts predate atom_cost_rule: extract --facts-only --version 1.22")
    for position, one in enumerate(repo.as_list):
        base, growth, exponent = float(one.base_cost), float(one.growth_factor), float(one.base_exponent)
        formula = atom_collider.cost_formula(base, growth, exponent)
        for level in (0, 10, 25, 60):
            game = rules["AtomCost"].run(position, 0, bindings={
                **NO_ATOM_REDUCTIONS, "DNSM": {"h": {"AlchBubbles": {"h": {"Y5": 0}}}},
                "Atoms": {position: level},
                "CustomLists": {"h": {"AtomInfo": {position: {1: growth, 2: exponent, 3: base}}}}})
            assert cost_formula.at(formula, level) == pytest.approx(game, rel=1e-12), (str(one.name), level)


def test_every_armory_cost_formula_is_the_games_rule(v122: Version) -> None:
    # Two upgrades are priced flat for their first levels (rows 46 and 58), then
    # by the shelf's factor; levels on both sides of the flat run are checked.
    repo = ArmoryUpgradeRepo.load(v122)
    rules = repo.rules(fact_named("armory_cost_rule"))
    if rules is None:
        pytest.skip("1.22's facts predate armory_cost_rule: extract --facts-only --version 1.22")
    upgrades = repo.as_list
    order: dict[int, int] = {int(one.shelf): row for row, one in enumerate(upgrades) if one.shelf is not None}
    research = [order[shelf] for shelf in range(len(order))]
    checked = 0
    for row, one in enumerate(upgrades):
        formula = royal_armory._armory_cost_formula(one, row)
        if formula is None:
            continue
        shelf = int(one.shelf)
        for level in levels_within(one.max_level) + [1, 2]:
            game = rules["ArmoryUpgCost"].run(shelf, 0, bindings={
                'Summoning("AllMasterclassCostRedux",0,0)': 1,
                'JellyOperation("RoG_BonusQTY",11,0)': 0, 'JellyOperation("RoG_BonusQTY",26,0)': 0,
                # Only the Jelly discounts on the first shelves read it, and they are at nothing.
                'CustomLists.h.Research[43].indexOf(""+t)': -1,
                "RoyalG": {2: {46: 99, 58: 99, row: level}},
                "CustomLists": {"h": {"Research": {43: research},
                                      "ArmoryUpg": {row: {1: float(one.base_cost), 2: float(one.cost_scaling)}}}}})
            assert cost_formula.at(formula, level) == pytest.approx(game, rel=1e-12), (str(one.name), level)
            checked += 1
    assert checked >= 69 * 3


def test_every_spelunking_cost_formula_is_the_games_rule(v122: Version) -> None:
    # The rule's statements compute the talent and meal discounts it then
    # applies; they run here at nothing, as the published price is before them.
    repo = SpelunkingUpgradeRepo.load(v122)
    rules = repo.rules(fact_named("spelunking_cost_rule"))
    if rules is None:
        pytest.skip("1.22's facts predate spelunking_cost_rule: extract --facts-only --version 1.22")
    for at, one in enumerate(repo.as_list):
        formula = spelunking_shop.cost_formula(one, at)
        row = {1: float(one.cost_base), 2: float(one.cost_increment), 7: int(one.column), 8: int(one.tier)}
        for level in levels_within(one.max_level):
            game = rules["ShopUpgCost"].run(at, 0, with_statements=True, bindings={
                "getbonus2(1,235,-1)": 0,
                'SushiStuff("RoG_BonusQTY",6,0)': 0, 'SushiStuff("RoG_BonusQTY",27,0)': 0,
                'JellyOperation("RoG_BonusQTY",22,0)': 0,
                "DNSM": {"h": {"CalcTalentMAP": {"h": {235: 0}}, "MealBonusesS": {"h": {"SplkUpg": 0}}}},
                "GetPlayersUsernames": {0: "one"},
                "PlayerDATABASE": {"h": {"one": {"h": {"Lv0": {19: 0}}}}},
                "Spelunk": {5: {at: level}}, "CustomLists": {"h": {"SpelunkUpg": {at: row}}}})
            assert cost_formula.at(formula, level) == pytest.approx(game, rel=1e-12), (str(one.name), level)


def test_every_zenith_cost_formula_is_the_games_rule(v122: Version) -> None:
    # The rule is read from the game's code; the formula is written from its
    # fields, so a floor line or growth read wrongly parts from it.
    rule = published(ZENITH_MARKET_COST).load(v122).row()
    assert rule is not None
    for _key, one in ZenithMarketUpgradeRepo.load(v122).items():
        base, growth = float(one.unlock_cost), float(one.cost_exponent)
        formula = zenith_market.cost_formula(rule, base, growth)
        for level in levels_within(one.max_level):
            assert cost_formula.at(formula, level) == pytest.approx(rule.level(base, growth, level), rel=1e-12)
        assert cost_formula.total(formula, 0, int(one.max_level)) == pytest.approx(
            rule.to_max(base, growth, int(one.max_level)), rel=1e-12)


def test_every_clamworks_cost_formula_is_the_games_rule(v122: Version) -> None:
    # Every price but the first reads the promotion through Clam_PearlUpgReq,
    # itself the game's rule: run at two promotions, a formula that dropped the
    # promotion or its exponent would part at the second.
    repo = ClamworksUpgradeRepo.load(v122)
    rules = repo.rules(fact_named("clamworks_cost_rules"))
    if rules is None:
        pytest.skip("1.22's facts predate clamworks_cost_rules: extract --facts-only --version 1.22")
    for _key, one in repo.items():
        position, growth = int(one.index), float(one.cost_growth)
        formula = clamworks.cost_formula(rules, position, growth)
        for promotion in (0, 3):
            requirement = rules["Clam_PearlUpgReq"].run(position, 0, bindings={"OptionsListAccount": {464: promotion}})
            for level in (0, 10, 25):
                game = rules["Clam_Cost"].run(position, 0, bindings={
                    'Thingies("ClamBonuses",4,0)': 0, 'Thingies("ClamBonuses",8,0)': 0,
                    'Thingies("Clam_PearlUpgReq",t,0)': requirement,
                    "OptionsListAccount": {464: promotion, 455 + position: level},
                    "CustomLists": {"h": {"Spelunky": {29: {position: growth}}}}})
                got = cost_formula.at(formula, level, {"promotion": promotion})
                assert got == pytest.approx(game, rel=1e-12), (str(one.name), promotion, level)


def test_every_dungeon_item_cost_formula_is_the_games_rule(v122: Version) -> None:
    repo = DungeonItemRepo.load(v122)
    rules = repo.rules(fact_named("dungeon_item_cost_rule"))
    if rules is None:
        pytest.skip("1.22's facts predate dungeon_item_cost_rule: extract --facts-only --version 1.22")
    for position, one in enumerate(repo.as_list):
        rarity = RARITIES.index(str(one.rarity))
        formula = dungeon_items.cost_formula(rarity)
        for level in (1, 10, 25):
            game = rules["RngUpgCost"].run(position, 0, bindings={
                "DungUpg": {0: {position: level}},
                "CustomMaps": {"h": {"DungItems": {"h": {str(position): {3: rarity}}}}}})
            assert cost_formula.at(formula, level) == game, (str(one.name), level)


def test_every_sneaking_cost_formula_is_the_games_rule(v122: Version) -> None:
    # JadeUpgCost prices position 0 and every position past 16 higher; running
    # it for every row catches a step put on the wrong position.
    repo = SneakingUpgradeRepo.load(v122)
    rules = repo.rules(fact_named("sneaking_cost_rule"))
    if rules is None:
        pytest.skip("1.22's facts predate sneaking_cost_rule: extract --facts-only --version 1.22")
    for position, (_key, one) in enumerate(repo.items()):
        base, growth = float(one.cost_base), float(one.cost_exponent)
        formula = sneaking.cost_formula(position, base, growth)
        for level in (0, 10, 25):
            game = rules["JadeUpgCost"].run(position, 0, bindings={
                **{f'Ninja("NLbonuses",{at},0)': 0 for at in (0, 1, 18, 24, 25, 26)},
                'Ninja("NinjaBonus",11,-1)': 0, 'Ninja("GemstoneBonus",6,0)': 0, "TalentCalc(430)": 0,
                "DNSM": {"h": {"AlchBubbles": {"h": {"Y10": 0}}}},
                "Ninja": {103: {position: level}},
                "CustomLists": {"h": {"NinjaUpg": {position: {7: base, 8: growth}}}}})
            assert cost_formula.at(formula, level) == pytest.approx(game, rel=1e-12), (str(one.name), level)


def test_every_breeding_cost_formula_is_the_games_rule(v122: Version) -> None:
    # Two currencies a level: DNA (the rule's s = 0) and the meal (s = 1).
    repo = BreedingUpgradeRepo.load(v122)
    rules = repo.rules(fact_named("breeding_cost_rule"))
    if rules is None:
        pytest.skip("1.22's facts predate breeding_cost_rule: extract --facts-only --version 1.22")
    for index, one in enumerate(repo.as_list):
        row = {4: float(one.base_mat_cost), 5: float(one.cost_mat_scale), 6: float(one.base_cost),
               7: float(one.cost_scale)}
        formulas = (breeding_tables.cost_formula(row[4], row[5]), breeding_tables.cost_formula(row[6], row[7]))
        for currency, formula in enumerate(formulas):
            for level in (0, 10, 25):
                game = rules["PetUpgCostREAL"].run(0, index, currency, bindings={
                    "Breeding": {2: {index: level}}, "CustomLists": {"h": {"PetUpgradeINFO": {index: row}}}})
                assert cost_formula.at(formula, level) == pytest.approx(game, rel=1e-12), (index, currency, level)


def test_the_arcane_crystal_formula_is_the_games_rule(v122: Version) -> None:
    # Run against ArcaneMapMulti itself at kill counts across its whole range,
    # and against each listed step: the least kills reach it, one fewer do not.
    repo = ArcaneCrystalStepFacts.load(v122)
    rules, logs = repo.rules(fact_named("arcane_rules")), repo.rules(fact_named("log_rules"))
    assert rules is not None and logs is not None
    bindings = {"getLOG(...)": logs["getLOG"].run, "Log2(...)": logs["Log2"].run}
    formula = classes.ARCANE_CRYSTAL_FORMULA
    for kills in (0, 1, 999, 5000, 10**5, 10**7, 10**9, 10**12):
        game = 1 + rules["ArcaneMapMulti"].run(kills, 0, bindings=bindings) / 100
        assert cost_formula.at(formula, kills) == pytest.approx(game, rel=1e-12), kills
    for step in repo.as_list:
        assert cost_formula.at(formula, step.kills_required) >= step.multiplier
        assert cost_formula.at(formula, step.kills_required - 1) < step.multiplier


def test_the_killroy_prime_formulas_give_the_listed_rows(v122: Version) -> None:
    for row in KillroyPrimeFacts.load(v122).as_list:
        assert cost_formula.at(killroy.PRIME_FORMULA, row.kills_required) == row.percent
        assert cost_formula.at(killroy.PRIME_FORMULA, row.kills_required - 1) < row.percent or row.percent == 0
        assert cost_formula.at(killroy.PRIME_DAMAGE_FORMULA, row.kills_required) == pytest.approx(
            min(2, row.percent / 100), rel=1e-12)


def test_the_post_office_streak_formula_gives_the_listed_rows(v122: Version) -> None:
    rows = PostOfficeStreakFacts.load(v122).as_list
    assert len(rows) == 40
    for row in rows:
        assert cost_formula.at(post_office.STREAK_FORMULA, row.streak) == row.bonus_boxes, row.streak
    assert cost_formula.at(post_office.STREAK_FORMULA, 301) == 0


def test_every_minigame_cost_formula_is_the_games_rule(v122: Version) -> None:
    # The rules read the level from OptionsListAccount[419 + t] (Hoops) and
    # [435 + t] (Darts), each upgrade's own slot.
    repo = MinigameUpgradeFacts.load(v122)
    rules = repo.rules(fact_named("minigame_cost_rules"))
    if rules is None:
        pytest.skip("1.22's facts predate minigame_cost_rules: extract --facts-only --version 1.22")
    rows = list(repo.as_list)
    assert len(rows) == 8
    for one in rows:
        formula = minigames.cost_formula(one.minigame, int(one.index))
        for level in (0, 7, 40):
            game = rules[f"{one.minigame}UpgCost"].run(int(one.index), 0, bindings={
                "OptionsListAccount": {int(one.level_slot): level}})
            assert cost_formula.at(formula, level) == game, (one.minigame, one.index, level)


def test_every_palette_level_up_formula_is_the_games_rule(v122: Version) -> None:
    # LVupChance reads the colour's level from Spelunk[9][t] and its two columns
    # from GamingPalette[t]; Palette Luck, a call of its own, is 1 (before it).
    repo = GamingPaletteRepo.load(v122)
    rules = repo.rules(fact_named("palette_level_up_rule"))
    if rules is None:
        pytest.skip("1.22's facts predate palette_level_up_rule: extract --facts-only --version 1.22")
    rule = GamingPaletteRuleFacts.load(v122).by_key[PALETTE_RULE]
    rows = list(repo.as_list)
    assert len(rows) == 37
    for at, one in enumerate(rows):
        formula = gaming.level_up_formula(one, rule)
        columns = {6: float(one.level_up_base), 7: float(one.level_up_exponent)}
        for level in (0, 9, 60):
            game = rules["LVupChance"].run(at, 0, bindings={
                'GamingStatType("PaletteLuck",0,0)': 1,
                "CustomLists": {"h": {"GamingPalette": {at: columns}}}, "Spelunk": {9: {at: level}}})
            assert 1 / cost_formula.at(formula, level) == game, (one.name, level)


def _curve_at(curve: dict[str, Any], level: int) -> float:
    """Module:PerLevel's ``add`` curve at a level, as the gadget computes it."""
    assert curve["kind"] == "add"
    return float(curve.get("base", 0)) + float(curve["per"]) * level


def test_every_breeding_bonus_curve_and_formula_is_the_games_rule(v122: Version) -> None:
    # PetUpgBONUS, read shape by shape into BreedingUpgradeEffect; bonus_at is that rule.
    effects = BreedingUpgradeEffectFacts.load(v122).as_list
    assert len(effects) == 13
    for effect in effects:
        curve, formula = breeding_tables.bonus_curve(effect), breeding_tables.bonus_formula(effect)
        assert (curve is None) != (formula is None), effect.index
        for level in (0, 7, 25):
            want = breeding_tables.bonus_at(effect, level)
            got = _curve_at(curve, level) if curve is not None else cost_formula.at(formula or "", level)
            assert got == pytest.approx(want, rel=1e-12), (effect.index, level)


def test_every_gem_shop_cost_formula_is_the_games_rule(v122: Version) -> None:
    # GemCost reads the count bought from GemItemsPurchased[info[4]] and the
    # increment and base cost from the purchase's MTXinfo row (info[7], info[3]).
    repo = GemShopItemRepo.load(v122)
    rules = repo.rules(fact_named("gem_cost_rule"))
    if rules is None:
        pytest.skip("1.22's facts predate gem_cost_rule: extract --facts-only --version 1.22")
    stepped = [one for one in repo.as_list if one.sold and whole(one.cost_increment)]
    assert len(stepped) == 42
    for one in stepped:
        formula = gemshop.cost_formula(float(one.cost), float(one.cost_increment))
        for bought in (0, 1, int(one.max_purchases or 1) - 1):
            game = rules["GemCost"].run(bindings={
                "GemItemsPurchased": {0: bought},
                "this": {"_PurchaseInfoList": {4: 0, 7: float(one.cost_increment), 3: float(one.cost)}}})
            assert cost_formula.at(formula, bought) == game, (one.shop_name, bought)


def test_every_tome_points_formula_is_the_games_rule(v122: Version) -> None:
    # TomePTS is ceil(TomePCT × Tome[t][3]); TomePCT reads the player's quantity
    # from DNSM.TomeQTY[t] and the line's key quantity and shape from Tome[t].
    repo = TomeLineRepo.load(v122)
    rules, logs = repo.rules(fact_named("tome_points_rules")), repo.rules(fact_named("log_rules"))
    if rules is None:
        pytest.skip("1.22's facts predate tome_points_rules: extract --facts-only --version 1.22")
    assert logs is not None
    lines = list(repo.as_list)
    assert len(lines) > 100
    for at, one in enumerate(lines):
        key, points = float(one.key_quantity), float(one.total_value)
        formula = tome.points_formula(int(one.scaling_id), key, points)
        assert formula is not None, one.name
        for quantity in (0, round(key / 3), round(key * 4)):
            bindings: dict[str, Any] = {
                "DNSM": {"h": {"TomeQTY": {at: quantity}}},
                'Object.prototype.hasOwnProperty.call(i.h,"TomeQTY")': True,
                'Summoning("isTomeUnlocked",t,0)': 1, "getLOG(...)": logs["getLOG"].run,
                "CustomLists": {"h": {"Tome": {at: {1: key, 2: int(one.scaling_id), 3: points}}}}}
            share = rules["TomePCT"].run(at, 0, bindings=bindings)
            game = rules["TomePTS"].run(at, 0, bindings={**bindings, 'Summoning("TomePCT",t,0)': share})
            assert cost_formula.at(formula, quantity) == game, (one.name, quantity)


def test_every_coral_cost_formula_is_the_games_rule(v122: Version) -> None:
    # ReefCost reads a coral's base and growth from CoralReef[t] and its level
    # from Spelunk[13][t]; CoralKidUpgCost reads an upgrade's level from
    # OptionsListAccount[427 + t].
    repo = CoralReefUpgradeRepo.load(v122)
    rules = repo.rules(fact_named("coral_cost_rules"))
    if rules is None:
        pytest.skip("1.22's facts predate coral_cost_rules: extract --facts-only --version 1.22")
    # The corals are drawn by the module from the corals table; Coral Kid's rows are declared.
    data = json.loads(coral_reef.CoralReef(Source.for_version(v122), "1.22").page().text)
    data["corals"] = expanded(data["_tables"]["corals"])
    data["kid"] = [{"index": one["number"] - 1, "costFormula": one["cost_formula"]}
                   for one in expanded(data["_tables"]["kid"]) if one["cost_formula"]]
    assert data["corals"] and data["kid"]
    for one in data["corals"]:
        at = one["index"]
        for level in (0, 3, 9):
            game = rules["ReefCost"].run(at, 0, bindings={
                "CustomLists": {"h": {"CoralReef": {at: {2: one["costBase"], 3: one["costGrowth"]}}}},
                "Spelunk": {13: {at: level}}})
            assert cost_formula.at(one["costFormula"], level) == pytest.approx(game, rel=1e-12), (at, level)
    for one in data["kid"]:
        if "costFormula" not in one:
            continue
        at = one["index"]
        for level in (0, 4, 30):
            game = rules["CoralKidUpgCost"].run(at, 0, bindings={"OptionsListAccount": {427 + at: level}})
            assert cost_formula.at(one["costFormula"], level) == pytest.approx(game, rel=1e-12), (at, level)


def test_every_caverns_cost_formula_is_the_games_rule(v122: Version) -> None:
    # MeasurementCost reads a measurement's level from Holes[22][t] (the
    # Fountain's cut bound to none); Cost_FountainUPG reads water t's upgrade i
    # from HoleFountUPG[t][i] and its level from Holes[31][t][i]; Cglunko_upgCost
    # reads a Cove upgrade's base from RandoListo2[14][t] and its level from
    # OptionsListAccount[630 + t] (its own discount and Bolaia's study cut bound
    # to none; it keeps its running price in DNSM).
    repo = HoleMeasurementRepo.load(v122)
    measured, shops = repo.rules(fact_named("measurement_cost_rule")), repo.rules(fact_named("caverns_shop_cost_rules"))
    if measured is None or shops is None:
        pytest.skip("1.22's facts predate the Caverns cost rules: extract --facts-only --version 1.22")
    source = Source.for_version(v122)
    for one in caverns_camp.measurement_rows(source):
        at = int(one["position"])
        for level in (0, 6, 40):
            game = measured["MeasurementCost"].run(at, 0, bindings={
                'Holes2("Fountain_BonTOT",2,14)': 0, "Holes": {22: {at: level}}})
            assert cost_formula.at(one["costFormula"], level) == pytest.approx(game, rel=1e-12), (at, level)
    for water, upgrades in enumerate(caverns_workshop.fountain_rows(source)):
        for one in upgrades:
            at = int(one["index"])
            for level in (0, 5, 30):
                game = shops["Cost_FountainUPG"].run(water, at, bindings={
                    "CustomLists": {"h": {"HoleFountUPG": {water: {at: {4: one["baseCost"], 5: one["costScaling"]}}}}},
                    "Holes": {31: {water: {at: level}}}})
                assert cost_formula.at(one["costFormula"], level) == pytest.approx(game, rel=1e-12), (water, at, level)
    for one in caverns_workshop.cove_rows(source):
        at = int(one["upgrade"])
        for level in (0, 3, 12):
            game = shops["Cglunko_upgCost"].run(at, 0, bindings={
                'Holes2("Cglunko_upgBon",7,0)': 0, 'Holes("StudyBolaiaBonuses",17,0)': 0, "DNSM": {"h": {}},
                "CustomLists": {"h": {"RandoListo2": {14: {at: one["costBase"]}}}},
                "OptionsListAccount": {630 + at: level, 604: 0}})
            assert cost_formula.at(one["costFormula"], level) == pytest.approx(game, rel=1e-12), (at, level)


def test_every_market_cost_formula_is_the_games_rule(v122: Version) -> None:
    # MarketCostQTY(t, i): market t's upgrade i reads MarketInfo[i + 8t] and its
    # level from FarmUpg[2 + i + 8t]; the Emperor's and the Exotic Market's cuts
    # are bound to none. It keeps its running cost in DNSM.
    repo = FarmingMarketUpgradeRepo.load(v122)
    rules = repo.rules(fact_named("market_cost_rule"))
    if rules is None:
        pytest.skip("1.22's facts predate market_cost_rule: extract --facts-only --version 1.22")
    rows = farming._payload(Source.for_version(v122), "1.22")["markets"]
    assert len(rows) == 16
    for at, one in enumerate(rows):
        market, i = divmod(at, 8)
        for level in (0, 5, 20):
            game = rules["MarketCostQTY"].run(market, i, bindings={
                "Thingies(...)": lambda *_: 0, "FarmingStuffs(...)": lambda *_: 0, "DNSM": {"h": {}},
                "CustomLists": {"h": {"MarketInfo": {at: {4: one["cost"], 5: one["costExponent"]}}}},
                "FarmUpg": {2 + at: level}})
            assert cost_formula.at(one["costFormula"], level) == pytest.approx(game, rel=1e-12), (one["name"], level)


#: The upgrade's place in its path's list, a list method the evaluator binds by name.
COMPASS_POSITION = ('CustomLists.h.RANDOlist[Math.round(105+c.asNumber(a.engine.getGameAttribute("CustomLists")'
                    '.h.CompassUpg[0|t][10]))].indexOf(""+t)')


def test_every_compass_cost_formula_is_the_games_rule(v122: Version) -> None:
    # CompassUpgCost reads upgrade t's row from CompassUpg[t], its level from
    # Compass[0][t] and its path's list from RANDOlist[105 + path]. The dust
    # price is at its floor (the server's DustCost under it), and every
    # reduction a save gives is bound to none. It keeps its terms in DNSM.
    repo = CompassUpgradeRepo.load(v122)
    rules = repo.rules(fact_named("compass_cost_rule"))
    if rules is None:
        pytest.skip("1.22's facts predate compass_cost_rule: extract --facts-only --version 1.22")
    source = Source.for_version(v122)
    rows = {one["index"]: one for one in windwalker._lists(source)["compass"]}
    lists = {at: [str(x) for x in one.elements] for at, one in enumerate(RandoListRepo.load(v122).as_list)}
    upgrades = list(repo.as_list)
    assert len(rows) > 100
    for at, one in rows.items():
        if one["costFormula"] is None:
            continue
        upgrade = upgrades[at]
        row = {number: windwalker._column(upgrade, number) for number in range(12)}
        listed = lists.get(105 + int(upgrade.path), [])
        position = listed.index(str(at)) if str(at) in listed else -1
        for level in (0, 6, 30):
            game = rules["CompassUpgCost"].run(at, 0, bindings={
                COMPASS_POSITION: position,
                "DNSM": {"h": {}}, "Windwalker(...)": lambda *_: 0, "Summoning(...)": lambda *_: 1,
                "server.DustCost": 0, "Compass": {0: {at: level}},
                "CustomLists": {"h": {"CompassUpg": {at: row}, "RANDOlist": lists}}})
            assert cost_formula.at(one["costFormula"], level) == pytest.approx(game, rel=1e-12), (one["name"], level)


def test_every_station_cost_formula_is_the_games_rule(v122: Version) -> None:
    # Sushi, Jelly and Minehead each price an upgrade by its place t with
    # UpgCost: Sushi reads its row from Research[32][t], its multiplier and
    # growth from SushiUPG[row] and its level from Sushi[2][row]; Jelly reads
    # Research[44][t], JellyUPG[row] and Research[17][row]; Minehead reads
    # MineheadUPG[t], Research[8][t] and the server's A_MineCost. Every discount
    # a save gives is bound to none; the running price sits in DNSM.
    repo = SushiStationUpgradeRepo.load(v122)
    sushi, jelly, mine = (repo.rules(fact_named(name)) for name in ("sushi_cost_rule", "jelly_cost_rule", "minehead_cost_rule"))
    if sushi is None or jelly is None or mine is None:
        pytest.skip("1.22's facts predate the station cost rules: extract --facts-only --version 1.22")
    none = {"DNSM": {"h": {}}, "SushiStuff(...)": lambda *_: 0, "JellyOperation(...)": lambda *_: 0,
            "Minehead(...)": lambda *_: 0}
    source = Source.for_version(v122)
    upgrades = repo.as_list
    for one in sushi_station.sushi_upgrade_rows(source):
        if one["costFormula"] is None:
            continue
        t, row = one["order"] - 1, one["row"]
        columns = {4: float(upgrades[row].cost_multiplier), 2: float(upgrades[row].cost_exponent)}
        for level in (0, 4, 15):
            # The rule's one statement sets DNSM's multiplier: the column, or 1 where it is 0.
            game = sushi["UpgCost"].run(t, 0, bindings={**none, "Sushi": {2: {row: level}},
                "DNSM": {"h": {"Sushi7zUpgCostDN": columns[4] or 1}},
                "CustomLists": {"h": {"Research": {32: {t: row}}, "SushiUPG": {row: columns}}}})
            assert cost_formula.at(one["costFormula"], level) == pytest.approx(game, rel=1e-12), (one["name"], level)
    jelly_rules = published(JELLY_RULES).load(v122).row()
    jelly_upgrades = JellyUpgradeRepo.load(v122).as_list
    for one in jelly_operator.upgrade_rows(source, jelly_rules):
        if one["costFormula"] is None:
            continue
        t, row = one["order"] - 1, one["row"]
        columns = {4: float(jelly_upgrades[row].cost_multiplier), 2: float(jelly_upgrades[row].cost_exponent)}
        for level in (0, 4, 15):
            game = jelly["UpgCost"].run(t, 0, bindings={**none, "Research": {17: {row: level}},
                "CustomLists": {"h": {"Research": {44: {t: row}}, "JellyUPG": {row: columns}}}})
            assert cost_formula.at(one["costFormula"], level) == pytest.approx(game, rel=1e-12), (one["name"], level)
    mine_cost = minehead.server_mine_cost(source)
    assert mine_cost is not None
    for t, (_key, owl) in enumerate(source.repo(MineheadUpgradeRepo).items()):
        formula = minehead.minehead_cost_formula(t, float(owl.cost_exponent), mine_cost)
        for level in (0, 4, 15):
            game = mine["UpgCost"].run(t, 0, bindings={**none, "server.A_MineCost": mine_cost,
                "Research": {8: {t: level}}, "CustomLists": {"h": {"MineheadUPG": {t: {2: float(owl.cost_exponent)}}}}})
            assert cost_formula.at(formula, level) == pytest.approx(game, rel=1e-12), (owl.name, level)


def test_the_meal_level_formula_is_the_games_rule(v122: Version) -> None:
    # CookingMealLevelCostRepo runs CookingMenuMealCosts at every level a meal
    # reaches, with no reductions; the formula is held to each.
    steps = CookingMealLevelCostRepo.load(v122).as_list
    if not steps:
        pytest.skip("1.22's facts predate cooking_rules")
    assert len(steps) > 100
    for one in steps:
        level = int(one.level)
        assert cost_formula.at(cooking.MEAL_LEVEL_FORMULA, level) == pytest.approx(float(one.cost), rel=1e-12), level


def test_the_jelly_cell_formulas_are_the_rules(v122: Version) -> None:
    # The cell levels table draws JellyRules.exp_to_level and level x 100 /
    # divisor at its listed levels; the formulas give the same at any level.
    rules = published(JELLY_RULES).load(v122).row()
    if rules is None:
        pytest.skip("1.22's facts predate the jelly rules")
    exp, damage = jelly_operator.cell_exp_formula(rules), jelly_operator.cell_damage_formula(rules)
    for level in (0, 13, 77):
        assert cost_formula.at(exp, level) == pytest.approx(rules.exp_to_level(level), rel=1e-12)
        assert cost_formula.at(damage, level) == pytest.approx(level * 100 / rules.level_damage_divisor, rel=1e-12)
    for one in jelly_operator.cell_level_rows(rules):
        assert cost_formula.total(exp, 0, one["level"]) == pytest.approx(one["expFromZero"], abs=0.01)
