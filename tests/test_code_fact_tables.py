"""The tables read from values the game writes in its code, checked on build 1.22.

Each expectation is a row of the wiki's hand-written table, checked against the
game; where the two differ the game's value is asserted and the wiki's named.
"""

from __future__ import annotations

import pytest

from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.minigames.minigame_upgrade_facts import (
    MinigameUpgradeFacts,
)
from idleonwikibot.repos.account.pets.companion_food_facts import CompanionFoodFacts
from idleonwikibot.repos.talents.classes.master_class_task_facts import (
    MasterClassTaskFacts,
)
from idleonwikibot.repos.world_1.colosseum.colosseum_chest_repo import ColosseumChestRepo
from idleonwikibot.repos.world_1.dungeons.frog_cauldron_stage_facts import (
    FrogCauldronStageFacts,
)
from idleonwikibot.repos.world_1.dungeons.frog_chop_summon_facts import (
    FrogChopSummonFacts,
)
from idleonwikibot.repos.world_1.dungeons.frog_part_facts import FrogPartFacts
from idleonwikibot.repos.world_2.island_expeditions.island_expedition_facts import (
    IslandExpeditionFacts,
)
from idleonwikibot.repos.world_2.island_expeditions.shimmer_challenge_facts import (
    ShimmerChallengeFacts,
)
from idleonwikibot.repos.world_2.obols.obol_rule_repo import ObolRuleRepo
from idleonwikibot.repos.world_2.post_office.post_office_box_cap_repo import (
    PostOfficeBoxCapRepo,
)
from idleonwikibot.repos.world_2.post_office.post_office_reward_repo import (
    PostOfficeRewardRepo,
)
from idleonwikibot.repos.world_4.breeding.breeding_infinite_territory_repo import (
    BreedingInfiniteTerritoryRepo,
)
from idleonwikibot.repos.world_5.gaming.gaming_snail_rank_facts import (
    GamingSnailRankFacts,
)
from idleonwikibot.repos.world_5.gaming.msa_bonus_facts import MsaBonusFacts
from idleonwikibot.repos.world_7.coral_reef.coral_reef_fill_facts import (
    CoralReefFillFacts,
)
from idleonwikibot.repos.world_7.gallery.gallery_slot_grade_facts import (
    GallerySlotGradeFacts,
)
from idleonwikibot.repos.world_7.gallery.nametag_deposit_facts import NametagDepositFacts
from idleonwikibot.repos.world_7.minehead.minehead_opponent_fight_repo import (
    MineheadOpponentFightRepo,
)
from idleonwikibot.repos.world_7.the_button.button_bonus_facts import ButtonBonusFacts
from idleonwikibot.repos.world_7.the_button.button_press_repo import ButtonPressRepo
from idleonwikibot.repos.world_7.the_clamworks.clamworks_upgrade_repo import (
    ClamworksUpgradeRepo,
)

#: Builds the bonus index (every repository) over a cut: about 30 seconds once per worker.
pytestmark = pytest.mark.bonus_index


def test_snail_ranks_are_the_gaming_screens_own_list(cut_build: Version) -> None:
    ranks = GamingSnailRankFacts.load(cut_build)
    # The game names 56 levels; the wiki's table stops at 51.
    assert len(ranks.as_list) == 56
    assert ranks.require("1").name.raw == "Newbie"
    assert ranks.require("55").name.raw == "beter_griffin"


def test_island_costs_by_islands_unlocked(cut_build: Version) -> None:
    islands = IslandExpeditionFacts.load(cut_build)
    trash = islands.require("0")
    assert (trash.name.raw, trash.costs) == ("TRASH", [10, 25, 55, 110, 210, 510])


def test_shimmer_challenges_run_their_own_rule(cut_build: Version) -> None:
    challenges = ShimmerChallengeFacts.load(cut_build)
    strength = challenges.require("1")
    assert (strength.threshold, strength.most_shimmers) == (15000, 40)
    # The most Shimmers come at just past 15.21x the score, the game's `ceil`;
    # the wiki's "Max" column is 16x.
    assert strength.score_for_most == 228_151
    assert len(challenges.as_list) == 22


def test_minigame_upgrades(cut_build: Version) -> None:
    upgrades = MinigameUpgradeFacts.load(cut_build)
    assert upgrades.require("Darts:1").text.raw == "+{_Talent_PTS_for_the_first_page!"
    assert upgrades.require("Hoops:0").level_slot == 419


def test_frog_parts_and_stages(cut_build: Version) -> None:
    parts = FrogPartFacts.load(cut_build)
    first = parts.require("DungeonA1")
    assert (first.source, first.percent, first.summons) == ("frogG", 40, "frogP")
    stages = FrogCauldronStageFacts.load(cut_build)
    assert [(one.item, one.count) for one in stages.require("0").ingredients] == [
        ("DungeonA1", 15), ("DungeonA2", 5), ("DungeonA3", 1),
    ]
    # Slot 8 is part 7's at stage 2 and part 8's at stage 3.
    assert [(one.item, one.count) for one in stages.require("3").ingredients] == [("DungeonA8", 30)]
    chops = FrogChopSummonFacts.load(cut_build)
    assert (chops.require("other").hatchet, chops.require("3").summons) == ("copper", "frogY")


def test_companion_food(cut_build: Version) -> None:
    food = CompanionFoodFacts.load(cut_build)
    legacy = food.require("legacy:3")
    assert (legacy.cost, legacy.multiplier, legacy.boxes_to_reach) == (180, 2, 23)
    assert [food.require(f"other:{tier}").goal for tier in (1, 2, 3)] == [10, 20, 30]


def test_gallery_grades_and_nametags(cut_build: Version) -> None:
    grades = GallerySlotGradeFacts.load(cut_build)
    assert [one.multiplier for one in grades.as_list] == [0.3, 1, 1.5, 2, 2.5]
    nametags = NametagDepositFacts.load(cut_build)
    assert nametags.require("2").multiplier == 1.6


def test_msa_bonuses(cut_build: Version) -> None:
    bonuses = MsaBonusFacts.load(cut_build)
    meal = bonuses.require("1")
    assert (meal.gate, meal.gate_index, meal.per_ten_waves) == ("superbit", 13, 13)
    # Two bonuses the wiki's table has not got count from wave 300.
    assert bonuses.require("9").waves_before == 300


def test_master_class_tasks(cut_build: Version) -> None:
    tasks = MasterClassTaskFacts.load(cut_build)
    assert "DEFEAT_25_DIFFERENT_MONSTER_TYPES" in tasks.require("10").line.raw
    assert tasks.require("other").class_id is None


def test_obol_combining_and_fragmenting(cut_build: Version) -> None:
    obols = ObolRuleRepo.load(cut_build)
    chances = [round(obols.require(f"Obol{tier}0").combine_chance, 4) for tier in ("Bronze", "Silver", "Gold", "Platinum", "Pink")]
    assert chances == [0.25, 0.2, 0.1667, 0.1429, 0.125]
    gold = obols.require("ObolGold0")
    assert (gold.fragments, gold.fragments_with_achievement) == (8, 9)
    # From tier 2 the loss draw's floor is past 1, so a failed combine loses nothing.
    assert gold.loss_chance == 0


def test_pet_arena_health_is_the_arenas_rule(cut_build: Version) -> None:
    waves = BreedingInfiniteTerritoryRepo.load(cut_build)
    assert [round(one) for one in waves.require("1").hp_by_cycle] == [
        271, 3_789_427, 6_115_852_635, 5_985_125_346_698,
    ]
    # Wave 1's shipped health columns sum to 225, which the wiki prints; the
    # arena fights 273.
    assert round(waves.require("0").hp_by_cycle[0]) == 273


def test_button_presses_run_the_games_rules(cut_build: Version) -> None:
    presses = ButtonPressRepo.load(cut_build)
    assert len(presses.as_list) == 500
    first = presses.require("1")
    # The wiki's press 1: "Find at least 500 items, as shown by the Slab".
    assert (first.task, first.requirement, first.bonus) == (42, 500, 0)
    # A step task is rounded up by the game: press 5 needs Spelunking LV 27,
    # where the curve alone reads 26.
    assert presses.require("5").requirement == 27
    # An exponent task is not rounded: the panel rounds 104,217.09 to 104,217.
    assert round(presses.require("42").requirement, 2) == 104_217.09
    # Presses 491 to 495 raise Class EXP; press 500 wraps to Research XP.
    assert (presses.require("491").bonus, presses.require("500").bonus) == (8, 0)


def test_button_bonuses_are_the_panels_own(cut_build: Version) -> None:
    bonuses = ButtonBonusFacts.load(cut_build)
    assert [one.per_press for one in bonuses.as_list] == [2, 3, 2, 2, 4, 5, 4, 25, 5]
    # The panel's names, glyphs and all; the wiki's are longer ("Research XP").
    assert bonuses.require("0").label.raw == "}x_Res._XP割"
    assert bonuses.require("8").label.raw == "+{%_Class_XP"


def test_post_office_rewards_are_the_games_own_pick(cut_build: Version) -> None:
    rewards = PostOfficeRewardRepo.load(cut_build)
    assert len(rewards.as_list) == 88
    stone = rewards.require("Simple Shippin:1")
    # The wiki's table simulated 100,000 picks and printed 13.6%.
    assert (stone.item, round(stone.chance, 4)) == ("StoneA1", 0.1363)
    assert round(rewards.require("Simple Shippin:12").chance, 4) == 0.0009
    # Down Undelivery's second reward comes on offer at 10 shipments, the
    # game rounding its offer count (the wiki's "Min Ship #").
    assert rewards.require("Down Undelivery:3").least_shipments == 10
    assert rewards.require("Alpine Suppliers:17").least_shipments == 290
    for box in {one.box for one in rewards.as_list}:
        total = sum(one.chance for one in rewards.as_list if one.box == box)
        assert abs(total - 1) < 1e-9, box


def test_post_office_boxes_at_their_cap_run_the_games_rule(cut_build: Version) -> None:
    caps = PostOfficeBoxCapRepo.load(cut_build)
    civil = caps.require("Civil War Memory Box")
    # The wiki's row: +400 Base Damage, +8.478 % Fight AFK Gain, +6 % Crit Chance.
    assert (civil.most_boxes, [round(one, 3) for one in civil.at_most]) == (400, [400, 8.478, 6])
    assert caps.require("Myriad Crate").most_boxes == 100_000


def test_colosseum_chests_need_the_scores_the_game_compares(cut_build: Version) -> None:
    chests = ColosseumChestRepo.load(cut_build)
    molten = sorted(one.score for one in chests.as_list if one.colosseum == "Molten")
    # The wiki's Point Thresholds for Molten: 0, 800K, 3M, 7M, 25.6M, 28M, 48M, 63M.
    assert molten == [0, 8e5, 3e6, 7e6, 2.56e7, 2.8e7, 4.8e7, 6.3e7]
    # The gold chests are spawned in a callback after the last wave; they are
    # read all the same.
    assert chests.require("Dewdrop:ChestC:2").score == 450_000
    assert len(chests.as_list) == 48


def test_clamworks_upgrades_carry_the_screens_names(cut_build: Version) -> None:
    upgrades = ClamworksUpgradeRepo.load(cut_build)
    assert [str(one.name) for one in upgrades.as_list] == [
        "PEARL VALUE", "CLAM COMRADES", "LUCKY DAY", "MULTI-SCALPING", "FRUGALITY",
        "PURE PEARLS", "ENCYSTATION UP", "SHINIER PEARLS", "ANTI INFLATION",
    ]


def test_minehead_opponents_fight_by_the_games_rules(cut_build: Version) -> None:
    fights = MineheadOpponentFightRepo.load(cut_build)
    assert len(fights.as_list) == 32
    # (5 + 2b + b^2) * 1.8^b, b = 0: Bronzehead.
    assert fights.require("0").hit_points == 5
    # Past the tenth, the server's A_MineHP (1.01) compounds: b = 10.
    b = 10
    assert fights.require("10").hit_points == pytest.approx(
        (5 + 2 * b + b**2) * 1.8**b * 1.85 ** ((b - 4) // 3) * 4 ** ((b - 5) // 7) * 1.01 ** (b - 9)
    )
    # A new account: 1 + floor(b/3) + floor(b/7) + floor(b/13) + min(1, floor(b/15)) + floor(b/17).
    assert [fights.require(str(b)).depth_charges for b in (0, 3, 21, 31)] == [1, 2, 14, 19]


def test_coral_fills_are_per_level_only_where_linear(cut_build: Version) -> None:
    fills = CoralReefFillFacts.load(cut_build)
    # Paragorgia: { is 3 x level; } is ceil(level / 4).
    assert fills.require("4:{").per_level == 3
    assert fills.require("4:}").per_level is None
    # Brain Coral's { is the Grind Time total, which reads other systems.
    assert fills.require("0:{").per_level is None
