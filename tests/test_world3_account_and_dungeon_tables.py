"""The World 3, account and dungeon tables the wiki's hand-written tables need.

Each repository is checked on the real 1.22 sections for its row count and for
one row the wiki's own table can be read against. The counts are the game's,
not the wiki's: where the two differ, the difference is the wiki's to explain.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.models._core.types import GameText
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.character_slots.character_slot_repo import (
    CharacterSlotRepo,
)
from idleonwikibot.repos.account.tome.tome_bonus_repo import TomeBonusRepo
from idleonwikibot.repos.events.event_shop.event_shop_upgrade_repo import (
    EventShopUpgradeRepo,
)
from idleonwikibot.repos.general.maps.map_portal_repo import MapPortalRepo
from idleonwikibot.repos.general.random_events.random_event_reward_repo import (
    RandomEventRewardRepo,
)
from idleonwikibot.repos.npcs.dialogue_line_repo import DialogueLineRepo
from idleonwikibot.repos.talents.family_bonuses.game_class_repo import GameClassRepo
from idleonwikibot.repos.talents.talent_book_library.talent_library_vip_repo import (
    TalentLibraryVipRepo,
)
from idleonwikibot.repos.world_1.dungeons.dungeon_job_repo import DungeonJobRepo
from idleonwikibot.repos.world_1.dungeons.dungeon_room_repo import DungeonRoomRepo
from idleonwikibot.repos.world_1.forge.forge_upgrade_repo import ForgeUpgradeRepo
from idleonwikibot.repos.world_2.alchemy.alchemy_vial_level_repo import (
    AlchemyVialLevelRepo,
)
from idleonwikibot.repos.world_2.bonus_ballot.ballot_bonus_repo import BallotBonusRepo
from idleonwikibot.repos.world_2.obols.obol_slot_repo import ObolSlotRepo
from idleonwikibot.repos.world_3.construction.construction_cog_boost_area_repo import (
    ConstructionCogBoostAreaRepo,
)
from idleonwikibot.repos.world_3.construction.construction_flag_requirement_repo import (
    ConstructionFlagRequirementRepo,
)
from idleonwikibot.repos.world_3.pen_pals.pen_pals_bonus_repo import PenPalsBonusRepo
from idleonwikibot.repos.world_3.worship.worship_wave_repo import WorshipWaveRepo
from idleonwikibot.repos.world_6.sneaking.sneaking_mastery_repo import SneakingMasteryRepo
from idleonwikibot.repos.world_7.meritocracy.meritocracy_bonus_repo import (
    MeritocracyBonusRepo,
)


@pytest.fixture(scope="module")
def build(cut: Callable[..., Version]) -> Version:
    return cut()


def raw(text: Any) -> str:
    """The game's own spelling of a text field, underscores and all."""
    assert isinstance(text, GameText)
    return text.raw


# ----------------------------------------------------------------------
# World 3


def test_flag_requirements_are_the_stored_value_one_per_board_slot(
    build: Version,
) -> None:
    flags = ConstructionFlagRequirementRepo.load(build)
    assert len(flags) == 96
    # The wiki's first cell reads 250M: the game shows 25 times the stored value.
    assert flags.require("0").requirement * 25 == 250_000_000


def test_a_cog_boost_area_is_its_offsets(build: Version) -> None:
    areas = ConstructionCogBoostAreaRepo.load(build)
    assert len(areas) == 11
    # Adjay, "adjacent" on the wiki.
    assert areas.require("0").offsets == [[0, 1], [0, -1], [1, 0], [-1, 0]]


def test_worship_waves_are_every_wave_of_every_trial(build: Version) -> None:
    waves = WorshipWaveRepo.load(build)
    assert len(waves) == 8 * 30
    first = waves.require("0:0")
    assert (first.count, first.rank, first.size, first.colour) == (2, 0, 2, 0)


# ----------------------------------------------------------------------
# Account


def test_character_slots_carry_the_family_level_and_never_the_sentinel(
    build: Version,
) -> None:
    slots = CharacterSlotRepo.load(build)
    assert len(slots) == 38
    assert [slots.require(str(n)).family_level_required for n in range(6)] == [
        0, 8, 30, 70, 150, 300,
    ]
    # 99999 is the game's "never"; published as a level, it reads as one a
    # player could reach.
    assert slots.require("11").family_level_required is None


def test_obol_slots_are_both_tabs(build: Version) -> None:
    slots = ObolSlotRepo.load(build)
    assert len(slots) == 21 + 24
    first = slots.require("0:0")
    assert (first.x, first.y, first.shape, first.level_required) == (264, 134, 1, 32)


def test_a_random_event_drop_is_one_in_its_odds(build: Version) -> None:
    rewards = RandomEventRewardRepo.load(build)
    assert len(rewards) == 7
    meteor = rewards.require("EquipmentHats78")
    # The wiki's 1.25% is 1 in 80.
    assert (meteor.one_in, meteor.event, meteor.boss) == (80, 0, "Meteor")


def test_the_vip_shelf_is_seven_books_and_not_the_sentinel(build: Version) -> None:
    books = TalentLibraryVipRepo.load(build)
    # `RANDOlist[57]` holds eight values; the eighth, 999999, is no book.
    assert len(books) == 7
    charon = books.require("COINS FOR CHARON")
    assert (charon.index, charon.talent_id, charon.membership_required) == (2, 643, 30)


def test_tome_bonus_labels(build: Version) -> None:
    labels = TomeBonusRepo.load(build)
    assert len(labels) == 6
    assert raw(labels.require("2").bonus) == "+{%_Drop_Rate"


def test_ballot_bonuses_are_triples(build: Version) -> None:
    bonuses = BallotBonusRepo.load(build)
    assert len(bonuses) == 35
    stats = bonuses.require("2")
    assert raw(stats.description) == (
        "Increases_STR_AGI_WIS_and_LUK_for_all_characters_by_+{%"
    )
    assert (stats.bonus, stats.requirement) == (15, 0)


def test_meritocracy_bonuses_are_triples(build: Version) -> None:
    bonuses = MeritocracyBonusRepo.load(build)
    assert len(bonuses) == 28
    bits = bonuses.require("1")
    assert raw(bits.description) == "Multiplies_all_Gaming_Bits_gained_by_}x"
    # The wiki's "8x" is 1 + 700 / 100.
    assert bits.bonus == 700


def test_event_shop_upgrades_split_name_from_description(build: Version) -> None:
    upgrades = EventShopUpgradeRepo.load(build)
    assert len(upgrades) == 56
    coins = upgrades.require("Coin Stacking")
    assert coins.index == 9
    assert coins.price == 15
    assert raw(coins.description) == (
        "Get_a_1.50x_multiplier_to_ALL_coin_gain,_and_profit_big_time!"
    )


# ----------------------------------------------------------------------
# Dungeons


def test_a_dungeon_room_carries_its_two_score_thresholds(build: Version) -> None:
    rooms = DungeonRoomRepo.load(build)
    assert len(rooms) == 42
    grumblo = rooms.require("3")
    assert raw(grumblo.description) == (
        "Defeat_Grumblos_that_randomly_appear_while_mining_rocks!_{s_left."
    )
    # "8,3" is Wazam, then Pass: the wiki's "Kill 3+" is the pass and "Kill 8+"
    # the Wazam. The other order swaps both columns on every room.
    assert (grumblo.wazam_score, grumblo.pass_score) == (8, 3)


def test_the_entry_room_has_no_reachable_score(build: Version) -> None:
    rooms = DungeonRoomRepo.load(build)
    assert rooms.require("8").wazam_score is None
    assert rooms.require("8").pass_score is None


def test_a_dungeon_job_is_its_task_and_amount(build: Version) -> None:
    jobs = DungeonJobRepo.load(build)
    assert len(jobs) == 18
    flake = jobs.require("2")
    assert raw(flake.description) == "Defeat_Flake_monsters._{s_left."
    assert (flake.required_amount, flake.unread_column_2, flake.clears_progress) == (9, 0, False)


# ----------------------------------------------------------------------
# Extensions of existing repositories


def test_vial_levels_are_indexed_by_the_current_level(build: Version) -> None:
    levels = AlchemyVialLevelRepo.load(build).as_list
    assert len(levels) == 14
    # The wiki's "Level 3 | 1,000": the upgrade from level 2 reaches level 3.
    assert (levels[2].level, levels[2].material_required) == (2, 1000)


def test_forge_upgrades_are_their_maximum_levels(build: Version) -> None:
    forge = ForgeUpgradeRepo.load(build).as_list
    assert [one.max_level for one in forge] == [16, 50, 90, 85, 75, 60]


def test_a_pen_pals_reward_is_earned_every_25_points(build: Version) -> None:
    pals = PenPalsBonusRepo.load(build).as_list
    assert len(pals) == 9
    assert (pals[0].score, pals[0].amount) == (25, 5)


def test_sneak_mastery_is_every_line_the_list_holds(build: Version) -> None:
    mastery = SneakingMasteryRepo.load(build).as_list
    # The screen draws seven; the list holds eight, and the eighth is the game's.
    assert len(mastery) == 8
    assert mastery[0].rank == 1
    assert raw(mastery[0].bonus) == "Gemstone_Ninja_Knowledge_{_+30%_DROP_RATE"


def test_the_troll_lines_skip_the_empty_ones(build: Version) -> None:
    lines = [
        one
        for one in DialogueLineRepo.load(build).as_list
        if one.group.startswith("troll_")
    ]
    # 10 openers, 11 minigames (the list's 4 empty strings are no line), 9 dying.
    assert len(lines) == 10 + 11 + 9
    assert raw(lines[0].text) == "Oh_hi_again_cutie..._how_you_doing?"
    assert lines[0].speaker == "Massive_Troll"


def test_a_map_carries_its_world_map_label_position(build: Version) -> None:
    maps = MapPortalRepo.load(build)
    froggy = maps.require("2")
    assert (froggy.world_map_label_x, froggy.world_map_label_y) == (519, 211)
    # 9999 marks a map the world map does not show; it is no coordinate.
    hidden = maps.require("3")
    assert (hidden.world_map_label_x, hidden.world_map_label_y) == (None, None)
    # The world map draws a node only below y 800: The Royal Castle's (300, 900)
    # is never drawn.
    castle = maps.require("43")
    assert (castle.world_map_label_x, castle.world_map_label_y) == (None, None)


def test_a_map_says_whether_its_node_waits_for_the_unlock(build: Version) -> None:
    maps = MapPortalRepo.load(build)
    waiting = [
        one.id
        for one in maps.as_list
        if one.world_map_unlock_only and one.world_map_label_x is not None
    ]
    # Of the maps the world map draws: the sewers, three colosseums, Grandfrog's
    # Backyard and Gazebo, Grand Owl Perch, The Oasis, The Rift and The Hole.
    assert waiting == [8, 9, 15, 36, 39, 40, 42, 68, 73, 166, 215, 216]
    assert not maps.require("2").world_map_unlock_only


def test_every_class_carries_its_own_family_bonus(build: Version) -> None:
    # The four class tables share the class id with `ClassNames`. Reading the
    # names one place further on attaches Warrior's Strength to Barbarian and
    # every other bonus to the next class, which is what the wiki would then
    # publish.
    classes = GameClassRepo.load(build)
    assert len(classes) == 42

    warrior = classes.require("WARRIOR")
    assert warrior.index == 7
    assert raw(warrior.family_bonus) == "+{_TOTAL_STR"
    assert warrior.promotions == [8, 9]
    assert warrior.account_bonus_level == 9
    assert warrior.family_bonus_order == 0

    journeyman = classes.require("JOURNEYMAN")
    assert raw(journeyman.family_bonus) == "+{_TOTAL_LUK"
    assert journeyman.family_bonus_order == 3


def test_class_id_zero_is_kept_in_order_and_takes_no_key(build: Version) -> None:
    classes = GameClassRepo.load(build)
    assert classes.at(0).index == 0
    assert not classes.contains("0")
