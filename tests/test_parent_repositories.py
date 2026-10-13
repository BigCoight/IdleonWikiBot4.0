"""Parents and joins, checked against build 1.22.

A parent sits beside the repositories it joins and nests their rows; a join
puts a table keyed by an entity onto that entity's rows. Each is checked for
the row the wiki or the game's own screen shows, read back through the model.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.repos.dungeons.dungeon_item_repo import DungeonItemRepo
from idleonwikibot.repos.misc.achievement_repo import AchievementRepo
from idleonwikibot.repos.registry import by_name
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world3.worship_totem_repo import WorshipTotemRepo
from idleonwikibot.repos.world3.worship_trial_repo import WorshipTrialRepo
from idleonwikibot.repos.world3.worship_wave_repo import WorshipWaveRepo
from idleonwikibot.repos.world5.hole.fountain_upgrade_repo import FountainUpgradeRepo
from idleonwikibot.repos.world5.hole.monument_repo import MonumentRepo
from idleonwikibot.repos.world5.hole.monument_unlock_repo import MonumentUnlockRepo
from idleonwikibot.repos.world7.bubba_upgrade_repo import BubbaUpgradeRepo
from idleonwikibot.repos.world7.coral_kid_upgrade_repo import CoralKidUpgradeRepo
from idleonwikibot.repos.world7.orion_upgrade_repo import OrionUpgradeRepo

BUILD = "1.22"


@pytest.fixture(scope="module")
def v122(extracted: Callable[..., Version]) -> Version:
    return extracted(BUILD)


class TestWorshipTrials:
    def test_one_trial_per_totem_with_its_thirty_waves(self, v122: Version) -> None:
        trials = WorshipTrialRepo.load(v122)
        assert len(trials) == len(WorshipTotemRepo.load(v122)) == 8
        assert all(len(trial.waves) == 30 for trial in trials.as_list)

    def test_the_children_keep_their_own_rows(self, v122: Version) -> None:
        # A parent is added beside what it joins; removing the children would
        # cost every consumer of their files a migration.
        assert len(WorshipWaveRepo.load(v122)) == 240
        first = WorshipTrialRepo.load(v122).require("0")
        assert first.totem == WorshipTotemRepo.load(v122).require("0")
        assert first.waves[0] == WorshipWaveRepo.load(v122).require("0:0")

    def test_the_first_trial(self, v122: Version) -> None:
        first = WorshipTrialRepo.load(v122).require("0")
        assert first.name == "Goblin Gorefest"
        assert first.totem.monster == "goblinG"
        assert first.path_nodes == [4, 3, 5]
        assert first.path_node_flags == [0, 0, 1]

    def test_a_totem_the_names_do_not_reach_is_unnamed(self, v122: Version) -> None:
        # Seven names, eight totems: the last is not given its neighbour's.
        assert WorshipTrialRepo.load(v122).require("7").name is None


class TestMonuments:
    def test_each_monument_holds_its_unlocks_and_rewards(self, v122: Version) -> None:
        bravery = MonumentRepo.load(v122).require("0")
        assert bravery.name == "Bravery"
        assert len(bravery.unlocks) == 8
        assert len(bravery.rewards) == 10
        assert bravery.unlocks[1] == MonumentUnlockRepo.load(v122).require("0:1")


class TestAchievements:
    def test_the_arcade_ball_bonus_fills_the_reward_text(self, v122: Version) -> None:
        gold = AchievementRepo.load(v122).require("Decked Out in Gold")
        assert "{3% Arcade balls/hr" in str(gold.rewards)
        assert gold.arcade_ball_bonus == 3
        assert gold.display_order == 46

    def test_the_steam_number(self, v122: Version) -> None:
        assert AchievementRepo.load(v122).require("The Sculpture Within").steam_index == 0

    def test_the_steam_padding_names_no_achievement(self, v122: Version) -> None:
        # 71 of the 130 Steam slots hold 0. Joining them would register
        # `Learn 2 Forge` as 71 Steam achievements, or as the first of them.
        assert AchievementRepo.load(v122).require("Learn 2 Forge").steam_index is None


class TestDungeonItemUnlocks:
    def test_an_item_carries_the_achievement_that_unlocks_it(
        self, v122: Version
    ) -> None:
        item = DungeonItemRepo.load(v122).require("Handy Icepick")
        assert item.unlock_achievement == "Copper Quipment"
        assert item.unlock_world == "Blunder Hills"

    def test_zero_is_no_achievement(self, v122: Version) -> None:
        # The game shows "How TF should I know" for these, never achievement 0.
        items = DungeonItemRepo.load(v122).as_list
        assert sum(1 for item in items if item.unlock_achievement) == 32
        assert items[0].unlock_achievement is None


class TestFountainMarbleizing:
    def test_five_upgrades_cannot_be_marbleized(self, v122: Version) -> None:
        barred = [key for key, u in FountainUpgradeRepo.load(v122).items() if not u.can_marbleize]
        assert barred == ["0:8", "0:10", "0:11", "1:8", "1:10"]


class TestCodeJoins:
    def test_orion_fills_join_by_position(self, v122: Version) -> None:
        orion = OrionUpgradeRepo.load(v122)
        assert orion.require("0").name == "Feather Generation"
        assert orion.require("0").fill_per_level == 1
        assert orion.require("2").fill_per_level == 5

    def test_coral_kid_upgrades_carry_their_code_numbers(self, v122: Version) -> None:
        third = CoralKidUpgradeRepo.load(v122).require("2")
        assert third.cost_growth == 1.1
        assert third.unlock_level == 900
        assert third.bonus is not None
        assert (third.bonus.kind, third.bonus.most, third.bonus.half) == ("curve", 20, 25)

    def test_bubba_discounts(self, v122: Version) -> None:
        discounted = [u.name for u in BubbaUpgradeRepo.load(v122).as_list if u.discount]
        assert discounted == ["Bargain", "Cost Saver", "Perma Sale"]


class TestEntriesReadInStep:
    def test_a_jelly_obstruction_fills_its_text_with_its_bonus(
        self, v122: Version
    ) -> None:
        # Paired by `JellyOperation("RoG_BonusQTY", t)`, which returns
        # `Research[47][t]` for the `{` of `Research[46][t]` -- a rule, not a width.
        first = by_name("JellyObstructionRepo").load(v122).require("0")
        assert first.name == "Longbone"
        assert first.bonus_amount == 50
        assert len(by_name("JellyObstructionRepo").load(v122)) == 72

    def test_a_royal_statue_grows_from_its_base(self, v122: Version) -> None:
        first = by_name("RoyalStatueRepo").load(v122).require("0")
        assert (first.base_bonus, first.bonus_per_level) == (200, 15)

    def test_bubba_charisma_is_entries_35_to_37_not_34(self, v122: Version) -> None:
        # `Spelunky[34]` is `SmokeMeat_Multi`: five values against six attributes.
        hustle = by_name("BubbaCharismaRepo").load(v122).require("0")
        assert (hustle.name, hustle.bonus) == ("Hustle", 10)

    def test_a_megaflesh_is_named_by_entry_42(self, v122: Version) -> None:
        ham = by_name("BubbaMegafleshRepo").load(v122).require("0")
        assert ham.name == "GLAZED HAM"
        assert str(ham.description).startswith("+1% Meat Slices produced")

    def test_the_first_endless_round(self, v122: Version) -> None:
        first = by_name("SummoningEndlessRoundRepo").load(v122).require("0")
        assert (first.win_bonus, first.amount, first.modifier) == (20, 1, "Extra Time")
        assert len(by_name("SummoningEndlessRoundRepo").load(v122)) == 40

    def test_the_first_spelunking_tool(self, v122: Version) -> None:
        hammer = by_name("SpelunkingToolRepo").load(v122).require("0")
        assert (hammer.name, hammer.reach, hammer.stamina_cost) == ("Hammer", 23, 1)

    def test_the_other_new_tables(self, v122: Version) -> None:
        counts = {
            name: len(by_name(name).load(v122))
            for name in (
                "ResearchMagnifierRepo",
                "MineheadGlimboTradeRepo",
                "SummoningWinBonusRepo",
                "FarmingCropScientistRepo",
            )
        }
        assert counts == {
            "ResearchMagnifierRepo": 3,
            "MineheadGlimboTradeRepo": 22,
            "SummoningWinBonusRepo": 32,
            "FarmingCropScientistRepo": 10,
        }


class TestEntriesJoinedOntoRows:
    def test_keychain_tiers(self, v122: Version) -> None:
        keychains = by_name("DungeonKeychainBonusRepo").load(v122)
        assert keychains.require("EquipmentKeychain0").tier == 1
        assert keychains.require("EquipmentKeychain8").tier == 2
        assert keychains.require("EquipmentKeychain24").tier == 3

    def test_boss_health_bars(self, v122: Version) -> None:
        monsters = by_name("MonsterRepo").load(v122)
        assert monsters.require("babayaga").boss_hp_bar is True
        assert monsters.require("mushG").boss_hp_bar is False

    def test_talent_library_books_and_dungeon_attacks(self, v122: Version) -> None:
        talents = by_name("TalentRepo").load(v122).as_list
        assert sum(1 for t in talents if t.library_book is False) == 12
        # Only a talent with an attack move can be greyed out in a dungeon.
        assert all(t.usable_in_dungeons is None for t in talents if t.active is None)

    def test_a_building_before_it_is_built(self, v122: Version) -> None:
        library = by_name("ConstructionBuildingRepo").load(v122).require(
            "Talent Book Library"
        )
        assert library.build_requirement_base == 200
        assert str(library.unbuilt_description).startswith("Build this space")

    def test_a_pets_breed_chance_divisor_follows_its_unlock_order(
        self, v122: Version
    ) -> None:
        mushroom = by_name("BreedingPetStatRepo").load(v122).require("mushG")
        assert (mushroom.unlock_order, mushroom.breed_chance_divisor) == (1, 3)

    def test_a_glimbo_trade_raises_a_vault_upgrade(self, v122: Version) -> None:
        # `Research[26]` has the Glimbo trades' length, and `VaultUpgMaxLV`
        # multiplies the raise by the trades made of the same position.
        first = by_name("MineheadGlimboTradeRepo").load(v122).require("0")
        assert (first.vault_upgrade, first.vault_raise_boosted) == (2, True)

    def test_a_gemstone_carries_its_bonus_text(self, v122: Version) -> None:
        gem = by_name("SneakingItemRepo").load(v122).require("NjGem0")
        assert str(gem.bonus) == "{}% Stealth @ for all Ninjas"

    def test_world_4_tasks_carry_their_targets(self, v122: Version) -> None:
        tasks = by_name("TaskRepo").load(v122)
        assert tasks.require("Cracking Eggs").targets[:2] == ["Pet0", "Pet1"]
        assert [t.name for t in tasks.as_list if t.targets] == [
            "Dishin' Out Some Meals",
            "Cracking Eggs",
        ]

    def test_the_respawn_merits_name_their_monsters(self, v122: Version) -> None:
        merits = by_name("TaskShopUpgradeRepo").load(v122)
        assert "respawn" in str(merits.require("0:1").description_1)
        assert merits.require("0:1").monsters[:2] == ["mushG", "frogG"]
        assert [key for key, m in merits.items() if m.monsters] == ["0:1", "1:1", "2:1"]

    def test_maps_without_arcane_energy(self, v122: Version) -> None:
        rules = by_name("TesseractRulesRepo").load(v122).require("tesseract")
        assert rules.maps_without_arcane_energy[0] == "ForestBOSS"

    def test_gem_p19_gives_a_boss_obol(self, v122: Version) -> None:
        pool = by_name("ItemUseOutcomeRepo").load(v122).require("GemP19:0").item_pool
        assert pool[0] == "ObolAmarokA"

    def test_item_coupons(self, v122: Version) -> None:
        coupons = by_name("ItemCouponRepo").load(v122)
        first = coupons.require("ItemsCoupon1:0")
        assert (first.item, first.quantity) == ("Iron", 75)
        assert len(coupons) == 18


class TestMetadataRows:
    def test_an_unreachable_prayer_slot_is_no_level(self, v122: Version) -> None:
        # 999 and 9999 are the game's way of saying no level opens the slot;
        # published as numbers they read as a very high requirement.
        levels = by_name("WorshipRulesRepo").load(v122).require("worship").prayer_slot_levels
        assert levels[:3] == [1, 60, 85]
        assert levels[-1] is None

    def test_the_first_of_each_new_metadata_row(self, v122: Version) -> None:
        def row(name: str, key: str) -> object:
            return by_name(name).load(v122).require(key)

        assert row("ConstructionRulesRepo", "construction").cog_build_bases[0] == 30  # type: ignore[attr-defined]
        assert row("RefineryRulesRepo", "refinery").power_caps[2] == 200  # type: ignore[attr-defined]
        assert row("CookingRulesRepo", "cooking").new_recipe_odds[1] == 0.2  # type: ignore[attr-defined]
        assert row("DungeonRulesRepo", "dungeon").equipment_families[0] == "DungWeaponPunch"  # type: ignore[attr-defined]
        assert row("RandomEventRulesRepo", "random_events").world1_maps[0] == "GrasslandsA"  # type: ignore[attr-defined]
        assert row("CompassRulesRepo", "compass").coin_monsters[0] == "mushG"  # type: ignore[attr-defined]
        assert row("HoleRulesRepo", "hole").motherlode_drops[1] == "Bug14"  # type: ignore[attr-defined]
        assert row("JadeEmporiumRulesRepo", "jade_emporium").golden_foods[0] == "PeanutG"  # type: ignore[attr-defined]
        assert row("SlabRulesRepo", "slab").ignored_items[0] == "InvStorage31"  # type: ignore[attr-defined]
        assert row("SpelunkingRulesRepo", "spelunking").character_slots[0] == 3  # type: ignore[attr-defined]

    def test_rows_of_code_facts_gain_their_section_entries(self, v122: Version) -> None:
        minehead = by_name("MineheadRulesRepo").load(v122).require("minehead")
        assert minehead.board_sizes[0] == [3, 3]
        bubba = by_name("BubbaFillsRepo").load(v122).require("bubba")
        assert bubba.smoke_meat_multipliers == [2, 3, 4, 6, 10]
