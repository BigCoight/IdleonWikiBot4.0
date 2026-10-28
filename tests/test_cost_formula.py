"""Cost formulas in the calculator gadget's language, and the subjects that publish them.

A formula a data page publishes is what the wiki's calculators evaluate at a
reader's level; these tests hold each one to the game's own rule, run from the
game's code, at three levels.
"""

from __future__ import annotations

import json
import math
from collections import defaultdict
from functools import partial
from typing import Any

import pytest

from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.core.wiki import cost_formula
from idleonwikibot.core.wiki.curves import PerLevel, fitted_curve, whole
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import FactMissing
from idleonwikibot.core.wiki.subject_values import expanded
from idleonwikibot.facts._core.registry import fact_named
from idleonwikibot.facts._core.rules import GameRule
from idleonwikibot.paths import SECTIONS_ROOT
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.gem_shop.gem_shop_item_repo import GemShopItemRepo
from idleonwikibot.repos.account.minigames.arcane_crystal_step_facts import (
    ArcaneCrystalStepFacts,
)
from idleonwikibot.repos.account.tome.tome_line_repo import TomeLineRepo
from idleonwikibot.repos.account.upgrade_vault.vault_upgrade_repo import VaultUpgradeRepo
from idleonwikibot.repos.world_2.arcade.arcade_bonus_repo import ArcadeBonusRepo
from idleonwikibot.repos.world_2.arcade.arcade_page_views import ArcadeShopBonusView
from idleonwikibot.repos.world_2.killroy.killroy_prime_facts import KillroyPrimeFacts
from idleonwikibot.repos.world_2.post_office.post_office_streak_facts import (
    PostOfficeStreakFacts,
)
from idleonwikibot.repos.world_4.breeding.breeding_upgrade_effect_facts import (
    BreedingUpgradeEffectFacts,
)
from idleonwikibot.repos.world_4.cooking.cooking_meal_level_cost_repo import (
    CookingMealLevelCostRepo,
)
from idleonwikibot.repos.world_5.gaming.gaming_palette.gaming_palette_repo import (
    GamingPaletteRepo,
)
from idleonwikibot.repos.world_5.gaming.gaming_palette.gaming_palette_rule_facts import (
    ONLY as PALETTE_RULE,
)
from idleonwikibot.repos.world_5.gaming.gaming_palette.gaming_palette_rule_facts import (
    GamingPaletteRuleFacts,
)
from idleonwikibot.repos.world_6.summoning.summoning_upgrade_repo import (
    SummoningUpgradeRepo,
)
from idleonwikibot.repos.world_7.coral_reef.coral_reef_upgrade_repo import (
    CoralReefUpgradeRepo,
)
from idleonwikibot.repos.world_7.jelly_operation.jelly_rules_facts import JellyRulesFacts
from idleonwikibot.repos.world_7.jelly_operation.jelly_upgrade_repo import (
    JellyUpgradeRepo,
)
from idleonwikibot.repos.world_7.sushi_station.sushi_station_upgrade_repo import (
    SushiStationUpgradeRepo,
)
from idleonwikibot.repos.world_7.the_clamworks.clamworks_upgrade_repo import (
    ClamworksUpgradeRepo,
)
from idleonwikibot.repos.world_7.zenith_market.zenith_market_cost_facts import (
    ZenithMarketCostFacts,
)
from idleonwikibot.repos.world_7.zenith_market.zenith_market_upgrade_repo import (
    ZenithMarketUpgradeRepo,
)
from idleonwikibot.subjects.account.gem_shop import gemshop
from idleonwikibot.subjects.account.tome import tome
from idleonwikibot.subjects.account.upgrade_vault import upgrade_vault
from idleonwikibot.subjects.enemies.bosses import boss
from idleonwikibot.subjects.talents.classes import classes
from idleonwikibot.subjects.world_2.killroy import killroy
from idleonwikibot.subjects.world_2.post_office import post_office
from idleonwikibot.subjects.world_4.breeding import breeding_tables
from idleonwikibot.subjects.world_4.cooking import cooking
from idleonwikibot.subjects.world_5.gaming import palette
from idleonwikibot.subjects.world_7.coral_reef import coral_reef
from idleonwikibot.subjects.world_7.jelly_operation import jelly_operator
from idleonwikibot.subjects.world_7.the_clamworks import clamworks
from idleonwikibot.subjects.world_7.zenith_market import zenith_market

SUMMONING_FACT = "summoning_cost_rules"
VAULT_RULE = "VaultUpgCost"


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


def test_the_showdown_formulas_give_the_listed_rows(cut_build: Version) -> None:
    payload = boss._payload(Source.for_version(cut_build), cut_build.version)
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


def test_every_vault_cost_formula_is_the_games_rule(cut_build: Version) -> None:
    # The formula folds the rule's later-position growth into one multiplier
    # from the repository; running the rule for every row at three levels
    # catches a multiplier read for the wrong position.
    repo = VaultUpgradeRepo.load(cut_build)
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


def _extracted_builds(section: str) -> list[str]:
    """Every build extracted here that holds ``section``, oldest first: one without it is skipped, not read."""
    if not SECTIONS_ROOT.is_dir():
        return []
    return sorted(one.name for one in SECTIONS_ROOT.iterdir() if Version(one.name).has_section(section))


def test_every_arcade_curve_is_the_games_scaling() -> None:
    # The curve is mapped from the game's func by name; running the game's own
    # scaling beside it catches a kind mapped to the wrong shape. On every build
    # whose sections hold what the page reads.
    checked = 0
    for label in _extracted_builds("ArcadeShopInfo"):
        version = Version(label)
        rows = Source.for_version(version).repo(ArcadeShopBonusView).as_list
        if not rows and version.warnings:  # the View recorded why it read nothing: held on that build
            continue
        scalings = [one.scaling for one in ArcadeBonusRepo.load(version).as_list]
        assert sum(1 for row in rows if fitted_curve(row.curve)) == sum(1 for one in scalings if one is not None), label
        for row, scaling in zip(rows, scalings, strict=True):
            if (drawn := fitted_curve(row.curve)) is None:
                continue
            for level in (0, 50, 99):
                got = CURVE_VALUE[drawn.kind](drawn.published(), level)
                assert got == pytest.approx(float(scaling.at(level)), rel=1e-12), (label, row.bonus, level)
        checked += 1
    if not checked:
        pytest.skip("no extracted build's sections hold what the Arcade page reads")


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


def test_every_summoning_cost_formula_is_the_games_rule(cut_build: Version) -> None:
    repo = SummoningUpgradeRepo.load(cut_build)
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
    assert checked


def test_every_zenith_cost_formula_is_the_games_rule(cut_build: Version) -> None:
    # The rule is read from the game's code; the formula is written from its
    # fields, so a floor line or growth read wrongly parts from it.
    rule = ZenithMarketCostFacts.load(cut_build).row()
    assert rule is not None
    for _key, one in ZenithMarketUpgradeRepo.load(cut_build).items():
        base, growth = float(one.unlock_cost), float(one.cost_exponent)
        formula = zenith_market.cost_formula(rule, base, growth)
        for level in levels_within(one.max_level):
            assert cost_formula.at(formula, level) == pytest.approx(rule.level(base, growth, level), rel=1e-12)
        assert cost_formula.total(formula, 0, int(one.max_level)) == pytest.approx(
            rule.to_max(base, growth, int(one.max_level)), rel=1e-12)


def test_every_clamworks_cost_formula_is_the_games_rule(cut_build: Version) -> None:
    # Every price but the first reads the promotion through Clam_PearlUpgReq,
    # itself the game's rule: run at two promotions, a formula that dropped the
    # promotion or its exponent would part at the second.
    repo = ClamworksUpgradeRepo.load(cut_build)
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


def test_the_arcane_crystal_formula_is_the_games_rule(cut_build: Version) -> None:
    # Run against ArcaneMapMulti itself at kill counts across its whole range,
    # and against each listed step: the least kills reach it, one fewer do not.
    repo = ArcaneCrystalStepFacts.load(cut_build)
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


def test_the_killroy_prime_formulas_give_the_listed_rows(cut_build: Version) -> None:
    for row in KillroyPrimeFacts.load(cut_build).as_list:
        assert cost_formula.at(killroy.PRIME_FORMULA, row.kills_required) == row.percent
        assert cost_formula.at(killroy.PRIME_FORMULA, row.kills_required - 1) < row.percent or row.percent == 0
        assert cost_formula.at(killroy.PRIME_DAMAGE_FORMULA, row.kills_required) == pytest.approx(
            min(2, row.percent / 100), rel=1e-12)


def test_the_post_office_streak_formula_gives_the_listed_rows(cut_build: Version) -> None:
    rows = PostOfficeStreakFacts.load(cut_build).as_list
    assert len(rows) == 40
    for row in rows:
        assert cost_formula.at(post_office.STREAK_FORMULA, row.streak) == row.bonus_boxes, row.streak
    assert cost_formula.at(post_office.STREAK_FORMULA, 301) == 0


def test_every_palette_level_up_formula_is_the_games_rule(cut_build: Version) -> None:
    # LVupChance reads the colour's level from Spelunk[9][t] and its two columns
    # from GamingPalette[t]; Palette Luck, a call of its own, is 1 (before it).
    repo = GamingPaletteRepo.load(cut_build)
    rules = repo.rules(fact_named("palette_level_up_rule"))
    if rules is None:
        pytest.skip("1.22's facts predate palette_level_up_rule: extract --facts-only --version 1.22")
    rule = GamingPaletteRuleFacts.load(cut_build).by_key[PALETTE_RULE]
    rows = list(repo.as_list)
    assert len(rows) == 37
    for at, one in enumerate(rows):
        formula = palette.level_up_formula(one, rule)
        columns = {6: float(one.level_up_base), 7: float(one.level_up_exponent)}
        for level in (0, 9, 60):
            game = rules["LVupChance"].run(at, 0, bindings={
                'GamingStatType("PaletteLuck",0,0)': 1,
                "CustomLists": {"h": {"GamingPalette": {at: columns}}}, "Spelunk": {9: {at: level}}})
            assert 1 / cost_formula.at(formula, level) == game, (one.name, level)


def _curve_at(curve: PerLevel, level: int) -> float:
    """Module:PerLevel's ``add`` curve at a level, as the gadget computes it."""
    assert curve.kind == "add"
    return float(curve.base) + curve.number("per") * level


def test_every_breeding_bonus_curve_and_formula_is_the_games_rule(cut_build: Version) -> None:
    # PetUpgBONUS, read shape by shape into BreedingUpgradeEffect; bonus_at is that rule.
    effects = BreedingUpgradeEffectFacts.load(cut_build).as_list
    assert len(effects) == 13
    for effect in effects:
        curve, formula = breeding_tables.bonus_curve(effect), breeding_tables.bonus_formula(effect)
        assert (curve is None) != (formula is None), effect.index
        for level in (0, 7, 25):
            want = breeding_tables.bonus_at(effect, level)
            got = _curve_at(curve, level) if curve is not None else cost_formula.at(formula or "", level)
            assert got == pytest.approx(want, rel=1e-12), (effect.index, level)


def test_every_gem_shop_cost_formula_is_the_games_rule(cut_build: Version) -> None:
    # GemCost reads the count bought from GemItemsPurchased[info[4]] and the
    # increment and base cost from the purchase's MTXinfo row (info[7], info[3]).
    repo = GemShopItemRepo.load(cut_build)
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


def test_every_tome_points_formula_is_the_games_rule(cut_build: Version) -> None:
    # TomePTS is ceil(TomePCT × Tome[t][3]); TomePCT reads the player's quantity
    # from DNSM.TomeQTY[t] and the line's key quantity and shape from Tome[t].
    repo = TomeLineRepo.load(cut_build)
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


def test_every_coral_cost_formula_is_the_games_rule() -> None:
    # ReefCost reads a coral's base and growth from CoralReef[t] and its level
    # from Spelunk[13][t]; CoralKidUpgCost reads an upgrade's level from one
    # OptionsListAccount counter, so every counter it reads is bound to the
    # level. Coral Kid's rows are t from 0, Singularity Mode's from the rules'
    # first Singularity upgrade. On every build whose sections hold the rules.
    checked = 0
    for label in _extracted_builds("CoralReef"):
        version = Version(label)
        rules = CoralReefUpgradeRepo.load(version).rules(fact_named("coral_cost_rules"))
        if rules is None:
            continue
        try:
            subject = coral_reef.CoralReef(Source.for_version(version), label)
            data = json.loads(subject.page().text)
        except (FactMissing, SectionNotFound):
            continue
        for one in expanded(data["_tables"]["corals"]):
            at = one["index"]
            for level in (0, 3, 9):
                game = rules["ReefCost"].run(at, 0, bindings={
                    "CustomLists": {"h": {"CoralReef": {at: {2: one["costBase"], 3: one["costGrowth"]}}}},
                    "Spelunk": {13: {at: level}}})
                assert cost_formula.at(one["costFormula"], level) == pytest.approx(game, rel=1e-12), (label, at, level)
        first = subject._singularity_from() or 0
        for table, start in (("kid", 0), ("singularity", first)):
            for one in expanded(data["_tables"].get(table, {"rows": []})):
                if not one.get("cost_formula"):
                    continue
                at = start + one["number"] - 1
                for level in (0, 4, 30):
                    game = rules["CoralKidUpgCost"].run(at, 0, bindings={"OptionsListAccount": defaultdict(partial(int, level))})
                    assert cost_formula.at(one["cost_formula"], level) == pytest.approx(game, rel=1e-12),                         (label, table, at, level)
        checked += 1
    if not checked:
        pytest.skip("no extracted build's sections hold coral_cost_rules")


#: The upgrade's place in its path's list, a list method the evaluator binds by name.
COMPASS_POSITION = ('CustomLists.h.RANDOlist[Math.round(105+c.asNumber(a.engine.getGameAttribute("CustomLists")'
                    '.h.CompassUpg[0|t][10]))].indexOf(""+t)')


def test_every_jelly_cost_formula_is_the_games_rule(cut_build: Version) -> None:
    # Jelly prices an upgrade by its place t with UpgCost: it reads its row from
    # Research[44][t], its multiplier and growth from JellyUPG[row] and its level
    # from Research[17][row]. Every discount a save gives is bound to none; the
    # running price sits in DNSM.
    jelly = SushiStationUpgradeRepo.load(cut_build).rules(fact_named("jelly_cost_rule"))
    if jelly is None:
        pytest.skip("1.22's facts predate jelly_cost_rule: extract --facts-only --version 1.22")
    none = {"DNSM": {"h": {}}, "SushiStuff(...)": lambda *_: 0, "JellyOperation(...)": lambda *_: 0}
    source = Source.for_version(cut_build)
    jelly_rules = JellyRulesFacts.load(cut_build).row()
    jelly_upgrades = JellyUpgradeRepo.load(cut_build).as_list
    for one in jelly_operator.upgrade_rows(source, jelly_rules):
        if one["costFormula"] is None:
            continue
        t, row = one["order"] - 1, one["row"]
        columns = {4: float(jelly_upgrades[row].cost_multiplier), 2: float(jelly_upgrades[row].cost_exponent)}
        for level in (0, 4, 15):
            game = jelly["UpgCost"].run(t, 0, bindings={**none, "Research": {17: {row: level}},
                "CustomLists": {"h": {"Research": {44: {t: row}}, "JellyUPG": {row: columns}}}})
            assert cost_formula.at(one["costFormula"], level) == pytest.approx(game, rel=1e-12), (one["name"], level)


def test_the_meal_level_formula_is_the_games_rule(cut_build: Version) -> None:
    # CookingMealLevelCostRepo runs CookingMenuMealCosts at every level a meal
    # reaches, with no reductions; the formula is held to each.
    steps = CookingMealLevelCostRepo.load(cut_build).as_list
    if not steps:
        pytest.skip("1.22's facts predate cooking_rules")
    assert len(steps) > 100
    for one in steps:
        level = int(one.level)
        assert cost_formula.at(cooking.MEAL_LEVEL_FORMULA, level) == pytest.approx(float(one.cost), rel=1e-12), level


def test_the_jelly_cell_formulas_are_the_rules(cut_build: Version) -> None:
    # The cell levels table draws JellyRules.exp_to_level and level x 100 /
    # divisor at its listed levels; the formulas give the same at any level.
    rules = JellyRulesFacts.load(cut_build).row()
    if rules is None:
        pytest.skip("1.22's facts predate the jelly rules")
    exp, damage = jelly_operator.cell_exp_formula(rules), jelly_operator.cell_damage_formula(rules)
    for level in (0, 13, 77):
        assert cost_formula.at(exp, level) == pytest.approx(rules.exp_to_level(level), rel=1e-12)
        assert cost_formula.at(damage, level) == pytest.approx(level * 100 / rules.level_damage_divisor, rel=1e-12)
    for one in jelly_operator.cell_level_rows(rules):
        assert cost_formula.total(exp, 0, one["level"]) == pytest.approx(one["expFromZero"], abs=0.01)
