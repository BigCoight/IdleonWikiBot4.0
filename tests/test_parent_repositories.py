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
        assert DungeonItemRepo.load(v122).require("Handy Icepick").unlock_achievement == (
            "Copper Quipment"
        )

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
        assert first.bonus == 50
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
