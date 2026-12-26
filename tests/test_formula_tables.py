"""The tables the game derives by formula, run from its own rules on build 1.22.

Each expectation is a row of the wiki's hand-written table, checked against the
game; where the two differ the game's value is asserted and the wiki's named.
"""

from __future__ import annotations

import pytest

from idleonwikibot.core.wiki.cost_formula import at
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.minigames.arcane_crystal_step_facts import (
    ArcaneCrystalStepFacts,
)
from idleonwikibot.repos.enemies.drop_average_repo import (
    FORMULA,
    DropAverageRepo,
    average_at,
)
from idleonwikibot.repos.enemies.drop_count_facts import DropCountFacts
from idleonwikibot.repos.enemies.giant_monster_chance_repo import GiantMonsterChanceRepo
from idleonwikibot.repos.talents.family_bonuses.family_bonus_breakpoint_repo import (
    FamilyBonusBreakpointRepo,
)
from idleonwikibot.repos.world_1.dungeons.dungeon_party_drop_facts import (
    DungeonPartyDropFacts,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_liquid_shop_cost_repo import (
    AlchemyLiquidShopCostRepo,
)
from idleonwikibot.repos.world_2.killroy.killroy_prime_facts import KillroyPrimeFacts
from idleonwikibot.repos.world_2.post_office.post_office_streak_facts import (
    PostOfficeStreakFacts,
)
from idleonwikibot.repos.world_3.construction.refinery_salt_rank_repo import (
    RefinerySaltRankRepo,
)
from idleonwikibot.repos.world_3.equinox.equinox_bar_facts import EquinoxBarFacts
from idleonwikibot.repos.world_4.breeding.breeding_egg_rarity_facts import (
    BreedingEggRarityFacts,
)
from idleonwikibot.repos.world_4.breeding.breeding_heart_facts import BreedingHeartFacts
from idleonwikibot.repos.world_4.breeding.breeding_shiny_level_facts import (
    BreedingShinyLevelFacts,
)
from idleonwikibot.repos.world_4.cooking.cooking_kitchen_facts import CookingKitchenFacts
from idleonwikibot.repos.world_4.cooking.cooking_meal_level_cost_repo import (
    CookingMealLevelCostRepo,
)
from idleonwikibot.repos.world_5.divinity.divinity_offering_cost_repo import (
    DivinityOfferingCostRepo,
)
from idleonwikibot.repos.world_5.gaming.gaming_fertilizer.gaming_fertilizer_repo import (
    GamingFertilizerRepo,
)
from idleonwikibot.repos.world_5.gaming.gaming_seashell_rank_facts import (
    GamingSeashellRankFacts,
)
from idleonwikibot.repos.world_5.sailing.sailing_chest_tier_facts import (
    SailingChestTierFacts,
)
from idleonwikibot.repos.world_5.sailing.sailing_ship_frame_facts import (
    SailingShipFrameFacts,
)
from idleonwikibot.repos.world_5.sailing.sailing_slot_cost_facts import (
    SailingSlotCostFacts,
)


def test_liquid_shop(cut_build: Version) -> None:
    shop = AlchemyLiquidShopCostRepo.load(cut_build)
    # Alchemy #8: Distilled Water's 15th and 16th purchases, 82 and 112.
    assert [shop.require(f"2:{n}").costs for n in (14, 15)] == [[82], [112]]
    # Alchemy #10-#12: the obols' second purchase.
    assert shop.require("0:1").costs == [22]
    assert shop.require("7:1").costs == [50, 8]
    assert shop.require("9:1").costs == [11, 7]


def test_arcane_crystal_uses_the_games_own_logarithm(cut_build: Version) -> None:
    steps = ArcaneCrystalStepFacts.load(cut_build)
    assert steps.require("1.001").kills_required == 100
    # `getLOG` divides by 2.30259, so 2.000x takes 172,380,090 kills; the wiki's
    # 172,375,471 is an exact base-10 logarithm's.
    assert steps.require("2").kills_required == 172_380_090


def test_shiny_levels(cut_build: Version) -> None:
    levels = BreedingShinyLevelFacts.load(cut_build)
    assert [levels.require(str(n)).days_exceeded for n in (2, 3, 4, 5)] == [3, 11, 33, 85]


def test_the_average_drops_formula_is_the_rule_s(cut_build: Version) -> None:
    held = DropAverageRepo.load(cut_build).as_list
    assert [(one.formula, one.half, one.whole) for one in held] == [(FORMULA, 0.5, 1)]
    for rate in (0.5, 1.9, 2.0, 2.01, 2.5, 4.0, 4.01, 4.99, 5.0, 123.4, 2e6):
        for chance in (0.5, 1.0):
            assert at(FORMULA, 0, {"chance": chance, "dropRate": rate}) == average_at(chance, rate)


def test_coin_drops_at_their_breakpoints(cut_build: Version) -> None:
    drops = DropCountFacts.load(cut_build)
    half = {"1": 0.5, "1.5": 0.75, "2": 1, "4": 1, "4.01": 2, "5": 3, "7": 4, "2e+06": 1e6}
    assert {rate: drops.require(rate).half for rate in half} == half
    whole = {"1": 1, "2": 1, "2.01": 2, "2.5": 3, "13": 13, "2e+06": 2e6}
    assert {rate: drops.require(rate).whole for rate in whole} == whole


def test_salt_ranks(cut_build: Version) -> None:
    ranks = RefinerySaltRankRepo.load(cut_build)
    one, two = ranks.require("1"), ranks.require("2")
    assert (one.cost_multiplier, one.power_per_cycle, one.power_cap) == (1, 1, 50)
    assert (two.cost_multiplier, two.power_per_cycle, two.power_cap) == (2, 2, 200)
    assert len(ranks.as_list) == 24


def test_meal_level_costs(cut_build: Version) -> None:
    costs = CookingMealLevelCostRepo.load(cut_build)
    assert costs.require("1").cost == 15
    assert costs.require("2").cost == pytest.approx(27.04)
    assert costs.require("16").cost == pytest.approx(18_481_152, rel=1e-6)
    # To the highest level, 160: 30 + Causticolumn 10 x 6 + 2 x 10 + 30 + 20.
    assert len(costs.as_list) == 160
    # The step at level 111 multiplies by 10^22 and a fresh power.
    assert costs.require("111").cost / costs.require("110").cost > 1e30


def test_divinity_offering_costs(cut_build: Version) -> None:
    costs = DivinityOfferingCostRepo.load(cut_build)
    # Row 0: the game gives 49 and 97 where the wiki prints 50 and 100.
    assert costs.require("0").costs == [1, 5, 10, 25, 49, 97]
    assert costs.require("1").costs == [4, 18, 36, 90, 180, 359]
    assert costs.require("3").costs[-1] == 8623


def test_dungeon_party_size(cut_build: Version) -> None:
    party = DungeonPartyDropFacts.load(cut_build)
    assert party.require("2").drop_rate_multiplier == pytest.approx(2**-0.5)


def test_elemental_sorcerer_breakpoints(cut_build: Version) -> None:
    breakpoints = FamilyBonusBreakpointRepo.load(cut_build)
    assert [breakpoints.require(f"34:{n}").level_required for n in (1, 2, 13)] == [88, 108, 719]
    # The talent levels are floored, so 20 is never reached; the wiki's 20th
    # row is its own rounding.
    assert breakpoints.get("34:20") is None


def test_seashell_ranks(cut_build: Version) -> None:
    ranks = GamingSeashellRankFacts.load(cut_build)
    assert [ranks.require(str(n)).evolutions_required for n in (1, 2, 39)] == [11, 55, 6_890_065]


def test_giant_monster_chances(cut_build: Version) -> None:
    chances = GiantMonsterChanceRepo.load(cut_build)
    assert chances.require("0").chance == pytest.approx(1 / 150)
    assert chances.require("16").chance == pytest.approx(1.38497641e-6)


def test_killroy_prime(cut_build: Version) -> None:
    steps = KillroyPrimeFacts.load(cut_build)
    assert [steps.require(str(p)).kills_required for p in (1, 2, 3)] == [1, 6, 16]
    assert steps.require("251").kills_required == 998_124
    # Damage counts the bonus up to 200%.
    assert steps.require("251").damage_percent == 200


def test_sailing_slots_frames_and_chests(cut_build: Version) -> None:
    slots = SailingSlotCostFacts.load(cut_build)
    assert (slots.require("2").captain_cost, slots.require("2").ship_cost) == (69, 117)
    frames = SailingShipFrameFacts.load(cut_build)
    assert [one.level_from for one in frames.as_list] == [0, 25, 50, 100, 200, 300, 400]
    # The seventh frame, which the wiki has not got, waits on grid square 105.
    assert frames.require("6").needs_grid_square
    chests = SailingChestTierFacts.load(cut_build)
    assert chests.require("2").below == 0.04
    assert chests.require("0").base_chance == pytest.approx(0.8)


def test_equinox_bar_and_post_office_streaks(cut_build: Version) -> None:
    assert EquinoxBarFacts.load(cut_build).require("1").fill_required == pytest.approx(163.2)
    streaks = PostOfficeStreakFacts.load(cut_build)
    assert [streaks.require(str(s)).bonus_boxes for s in (5, 20, 50, 100)] == [1, 3, 5, 9]


def test_breeding_eggs_and_hearts(cut_build: Version) -> None:
    eggs = BreedingEggRarityFacts.load(cut_build)
    one = eggs.require("1")
    assert (one.exp_multiplier, one.power_multiplier) == pytest.approx((1.85, 1.2))
    assert len(eggs.as_list) == 11
    hearts = BreedingHeartFacts.load(cut_build)
    # The wiki's heart 3 is the game's image index 2: 3.38x at 25.59.
    assert hearts.require("2").multi_required == pytest.approx(3.378, abs=1e-3)
    assert hearts.require("2").breedability_required == pytest.approx(25.59, abs=1e-2)


def test_kitchens(cut_build: Version) -> None:
    kitchens = CookingKitchenFacts.load(cut_build)
    one = kitchens.require("1")
    assert (one.coin_cost, one.speed_spice, one.fire_spice, one.luck_spice) == (8_200_000, 2, 3, 4)
    assert kitchens.require("0").coin_cost is None


def test_fertilizer_levels(cut_build: Version) -> None:
    levels = GamingFertilizerRepo.load(cut_build)
    # Sprout Value at level 25: (1 + 75 + 625) x 1.132^25 bits, the server's
    # GamingFertCostExpA of 132 giving the base; the game shows 15.5K.
    assert levels.require("0:25").cost == pytest.approx(15_555.3106711)
    assert levels.require("0:25").effect == pytest.approx(487.5976099)
    # Past level 50 the base grows towards 1.132 + 0.15.
    assert levels.require("0:200").cost == pytest.approx(1.053847845e22)
    assert levels.require("1:10").cost == pytest.approx(1_110.3039751)
    assert levels.require("1:200").effect == 1000
    # Sprout Capacity stops at 24 sprouts, level 21; from level 11 the price is
    # 9999 x 10^(39 + 2L).
    assert (levels.require("2:21").effect, levels.require("2:21").max_level) == (24, 21)
    assert levels.get("2:22") is None
    assert levels.require("2:13").cost == pytest.approx(9.999e68)
    # Neither Value nor Speed has a cap.
    assert levels.require("0:500").max_level is None
