"""Tests for eight repositories whose sections nest their rows.

The game groups these tables -- by world, by tunnel, by shop, by chapter -- and
the group's *position* is the only thing that says which group a row belongs to.
Splitting section text on hand-written patterns throws away whatever does not fit
the expected shape. The tests below pin what the grouping means, and what happens
to the rows that do not fit.
"""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.models.world_2.weekly_battles.weekly_shop_section import (
    WeeklyShopSection,
)
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.merit_shops.task_shop_upgrade_repo import (
    TaskShopUpgradeRepo,
)
from idleonwikibot.repos.account.tasks.task_repo import TaskRepo
from idleonwikibot.repos.account.tasks.task_unlock_repo import TaskUnlockRepo
from idleonwikibot.repos.world_2.post_office.post_office_order_repo import (
    PostOfficeOrderRepo,
)
from idleonwikibot.repos.world_2.weekly_battles.weekly_boss_shop_repo import (
    WeeklyBossShopRepo,
)
from idleonwikibot.repos.world_4.breeding.breeding_pet_stat_repo import (
    BreedingPetStatRepo,
)
from idleonwikibot.repos.world_7.spelunking.spelunking_discovery_repo import (
    SpelunkingDiscoveryRepo,
)
from idleonwikibot.repos.world_7.spelunking.spelunking_lore.spelunking_chapter_repo import (
    SpelunkingChapterRepo,
)

BuildVersion = Callable[..., Version]


def rock(name: str, last: str = "f") -> list[str]:
    return [name, ".1", "1", "1.0", "0", "1", "0", last]


SHOP_ROW = [
    "Line_one",
    "Line_two",
    "0",
    "0",
    "0",
    "5",
    "1",
    "bonusGiven",
    "BonusPerLv",
    "Blank420q",
    "Blank",
    "0",
]


class TestDiscovery:
    def test_the_tunnel_comes_from_the_groups_position(
        self, tmp_build: BuildVersion
    ) -> None:
        # Nothing on a rock's row says which tunnel turns it up. Leaving it
        # implicit in the export's ordering would mean a consumer had to
        # reconstruct it from the file's shape.
        version = tmp_build(SpelunkRocks=[[rock("Smol_Pebbles")], [rock("Stubby_Coral")]])
        rocks = SpelunkingDiscoveryRepo.load(version)
        assert rocks.require("Stubby Coral").tunnel == 1

    def test_the_games_f_is_no_value_not_a_letter(self, tmp_build: BuildVersion) -> None:
        # Column 7 holds a number on the first rock of each tunnel and `f` on
        # the other 105. `f` is the game's own blank, not something reading it
        # invented -- the bundle ships `"4th_Bucket! 1 2 3000 f Adds_yet..."` as
        # one string -- so it reads as no value rather than as the text "f".
        # Zero would be wrong: it is not a per-tunnel value of nothing, it is a
        # row that has not got one.
        version = tmp_build(SpelunkRocks=[[rock("A", "50"), rock("B")]])
        rocks = SpelunkingDiscoveryRepo.load(version)
        assert (
            rocks.require("A").tunnel_pow_factor,
            rocks.require("B").tunnel_pow_factor,
        ) == (50, None)


class TestChapters:
    def test_a_chapter_with_no_page_item_is_reported_and_left_out(self, tmp_build: BuildVersion) -> None:
        # A chapter is named by its page item; without one it is not published
        # unnamed or under another chapter's name.
        version = tmp_build(
            SpelunkChapters=[[["+{_Base", "5", "0", "add", "1", "1", "1", "0"]]],
            **{"scripts.ItemDefinitions": {}},
        )
        chapters = SpelunkingChapterRepo.load(version)
        assert chapters.as_list == []
        assert any("chapter 0 has no Spelunky Page item" in problem for problem in version.warnings)


class TestPetStats:
    def test_only_the_eight_world_groups_are_read(self, tmp_build: BuildVersion) -> None:
        # The ninth group is 30 rows of four columns where a world's rows are
        # six. Nothing says what it is, so forcing it into this model would
        # invent four fields per row.
        version = tmp_build(
            PetStats=[[["mushG", "0", "2", "10", "3", "1"]]] * 8
            + [[["ghost", "0", "2", "a"]]]
        )
        pets = BreedingPetStatRepo.load(version)
        assert len(pets.by_key) == 1
        assert any("past the 8 worlds" in problem for problem in version.warnings)

    def test_a_padding_row_stays_ordered_and_leaves_the_keys_alone(
        self, tmp_build: BuildVersion
    ) -> None:
        # Worlds 5 to 8 are one `_` row each. The game indexes these groups by
        # position, so the row has to stay; several rows keyed `_` would collide.
        version = tmp_build(
            PetStats=[
                [["mushG", "0", "2", "10", "3", "1"]],
                [["_", "0", "2", "10", "3", "10"]],
            ]
        )
        pets = BreedingPetStatRepo.load(version)
        assert (len(pets.as_list), len(pets.by_key)) == (2, 1)


class TestPostOffice:
    def test_the_one_wide_row_is_kept_rather_than_dropped(
        self, tmp_build: BuildVersion
    ) -> None:
        # Discarding any row that is not three wide loses exactly one five-wide
        # row per rewards group, measured on 1.20a -- six real rows lost to a
        # shape nobody looked at.
        version = tmp_build(
            PostOfficePossibleOrders=[
                [
                    [["Copper", "150", "1.27"]],
                    [["1", "14", "12", "3", "10"], ["StoneA1", "2", "0"]],
                ]
            ]
            + [[[], []]] * 5
        )
        box = PostOfficeOrderRepo.load(version).require("Simple Shippin")
        assert box.extra is not None
        assert (box.extra.starting_orders, box.extra.deliveries_per_reward) == (14, 10)
        assert [part.item for part in box.rewards] == ["StoneA1"]


class TestTaskDescriptions:
    def test_the_one_short_row_is_reported_not_shifted(
        self, tmp_build: BuildVersion
    ) -> None:
        # `Achievement_Hunter` is 14 wide where the other rows are 15: it has no
        # third column. The task board still reads its points from column 3
        # (`2|0|Filler_lol`, taken as 2) and tier k's threshold from column 5+k,
        # so it gives 2, 3 ... points for 10, 15 ... achievements, nine tiers.
        full = ["Name", "Desc", "extra", "5", "line2"] + [str(n) for n in range(10)]
        short = ["Short", "Desc", "5", "2|0|Filler_lol", "5", "10", "15", "20", "25",
                 "30", "40", "50", "60", "70"]
        version = tmp_build(TaskDescriptions=[[full, short]])
        entry = TaskRepo.load(version).require("Short")
        assert entry.level_text == ""
        assert entry.points_base == 2
        assert entry.second_line.raw == "2|0|Filler_lol"
        assert entry.thresholds == [10, 15, 20, 25, 30, 40, 50, 60, 70]
        assert any("14 wide" in problem for problem in version.warnings)


class TestTaskShop:
    def test_a_row_is_keyed_by_shop_and_position_not_by_its_reward(
        self, tmp_build: BuildVersion
    ) -> None:
        # Column 10 looks like an id and is not: 48 rows hold 42 distinct values,
        # because it is what the purchase gives. Keying by the group index
        # alone loses five of every six rows.
        version = tmp_build(TaskShopDesc=[[SHOP_ROW, SHOP_ROW], [SHOP_ROW]])
        shop = TaskShopUpgradeRepo.load(version)
        assert set(shop.by_key) == {"0:0", "0:1", "1:0"}

    def test_the_games_unwritten_rows_stay_out_of_the_keyed_view(
        self, tmp_build: BuildVersion
    ) -> None:
        unwritten = ["IDK_YET", "Descline2"] + SHOP_ROW[2:6] + ["cost"] + SHOP_ROW[7:]
        version = tmp_build(TaskShopDesc=[[unwritten]])
        shop = TaskShopUpgradeRepo.load(version)
        assert (len(shop.as_list), len(shop.by_key)) == (1, 0)


class TestTaskUnlocks:
    def test_the_tiers_keep_their_nesting(self, tmp_build: BuildVersion) -> None:
        # A tier is a position, so flattening the lists would lose which merit
        # tier an unlock belongs to.
        version = tmp_build(
            TaskUnlocks=[[[["TestObj7", "0", "24"]], [["EquipmentBows3", "0", "25"]]]]
        )
        world = TaskUnlockRepo.load(version).require("0")
        assert [len(tier) for tier in world.tiers] == [1, 1]
        assert world.tiers[1][0].item == "EquipmentBows3"

    def test_an_unreadable_row_does_not_abandon_the_build(
        self, tmp_build: BuildVersion
    ) -> None:
        # A bare `return` in the middle of this loop loses every world after
        # the one it fires in, as well as the rest of that one.
        version = tmp_build(
            TaskUnlocks=[[[["Good", "0", "1"], ["Bad"]]], [[["Later", "0", "2"]]]]
        )
        worlds = TaskUnlockRepo.load(version)
        assert len(worlds.by_key) == 2
        assert worlds.require("1").tiers[0][0].item == "Later"


class TestWeeklyShop:
    def test_the_group_says_which_half_of_the_shop_a_row_is(
        self, tmp_build: BuildVersion
    ) -> None:
        version = tmp_build(
            WeeklySHOP=[
                [["Galaxy_UI", "50", "UImain_a", "filler", "0"]],
                [["Pink_Headband", "999", "EquipmentHats10", "Legendary", "1"]],
            ]
        )
        shop = WeeklyBossShopRepo.load(version)
        assert shop.require("Galaxy UI").section is WeeklyShopSection.UI
        assert shop.require("Pink Headband").section is WeeklyShopSection.Items
