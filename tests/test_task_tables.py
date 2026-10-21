"""Tests for eight repositories whose sections nest their rows.

The game groups these tables -- by world, by tunnel, by shop, by chapter -- and
the group's *position* is the only thing that says which group a row belongs to.
Splitting section text on hand-written patterns throws away whatever does not fit
the expected shape. The tests below pin what the grouping means, and what happens
to the rows that do not fit.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.models.enums.weekly_shop_section import WeeklyShopSection
from idleonwikibot.repos.misc.task_repo import TaskRepo
from idleonwikibot.repos.misc.task_shop_upgrade_repo import TaskShopUpgradeRepo
from idleonwikibot.repos.misc.task_unlock_repo import TaskUnlockRepo
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.weeklyboss.weekly_boss_shop_repo import WeeklyBossShopRepo
from idleonwikibot.repos.world2.post_office_order_repo import PostOfficeOrderRepo
from idleonwikibot.repos.world4.breeding_pet_stat_repo import BreedingPetStatRepo
from idleonwikibot.repos.world7.spelunking.spelunking_chapter_repo import (
    SpelunkingChapterRepo,
)
from idleonwikibot.repos.world7.spelunking.spelunking_discovery_repo import (
    SpelunkingDiscoveryRepo,
)

BuildVersion = Callable[..., Version]


@pytest.fixture
def build(tmp_path: Path) -> BuildVersion:
    def make(**sections: object) -> Version:
        directory = tmp_path / "1.00"
        directory.mkdir(parents=True, exist_ok=True)
        for name, payload in sections.items():
            directory.joinpath(f"{name}.json").write_text(
                json.dumps(payload), encoding="utf-8"
            )
        return Version("1.00", tmp_path)

    return make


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
        self, build: BuildVersion
    ) -> None:
        # Nothing on a rock's row says which tunnel turns it up. Leaving it
        # implicit in the export's ordering would mean a consumer had to
        # reconstruct it from the file's shape.
        version = build(SpelunkRocks=[[rock("Smol_Pebbles")], [rock("Stubby_Coral")]])
        rocks = SpelunkingDiscoveryRepo.load(version)
        assert rocks.require("Stubby Coral").tunnel == 1

    def test_the_games_f_is_no_value_not_a_letter(self, build: BuildVersion) -> None:
        # Column 7 holds a number on the first rock of each tunnel and `f` on
        # the other 105. `f` is the game's own blank, not something reading it
        # invented -- the bundle ships `"4th_Bucket! 1 2 3000 f Adds_yet..."` as
        # one string -- so it reads as no value rather than as the text "f".
        # Zero would be wrong: it is not a per-tunnel value of nothing, it is a
        # row that has not got one.
        version = build(SpelunkRocks=[[rock("A", "50"), rock("B")]])
        rocks = SpelunkingDiscoveryRepo.load(version)
        assert (
            rocks.require("A").tunnel_pow_factor,
            rocks.require("B").tunnel_pow_factor,
        ) == (50, None)


class TestChapters:
    def test_a_chapter_count_that_moved_is_reported(self, build: BuildVersion) -> None:
        # The names are positional. A chapter added to the game would otherwise
        # be published under the name of the one before it.
        version = build(
            SpelunkChapters=[[["+{_Base", "5", "0", "add", "1", "1", "1", "0"]]],
            # The chapters name their pages' items, read from the item tables.
            **{"scripts.ItemDefinitions": {}},
        )
        SpelunkingChapterRepo.load(version)
        assert any("names 7" in problem for problem in version.warnings)


class TestPetStats:
    def test_only_the_eight_world_groups_are_read(self, build: BuildVersion) -> None:
        # The ninth group is 30 rows of four columns where a world's rows are
        # six. Nothing says what it is, so forcing it into this model would
        # invent four fields per row.
        version = build(
            PetStats=[[["mushG", "0", "2", "10", "3", "1"]]] * 8
            + [[["ghost", "0", "2", "a"]]]
        )
        pets = BreedingPetStatRepo.load(version)
        assert len(pets.by_key) == 1
        assert any("past the 8 worlds" in problem for problem in version.warnings)

    def test_a_padding_row_stays_ordered_and_leaves_the_keys_alone(
        self, build: BuildVersion
    ) -> None:
        # Worlds 5 to 8 are one `_` row each. The game indexes these groups by
        # position, so the row has to stay; several rows keyed `_` would collide.
        version = build(
            PetStats=[
                [["mushG", "0", "2", "10", "3", "1"]],
                [["_", "0", "2", "10", "3", "10"]],
            ]
        )
        pets = BreedingPetStatRepo.load(version)
        assert (len(pets.as_list), len(pets.by_key)) == (2, 1)


class TestPostOffice:
    def test_the_one_wide_row_is_kept_rather_than_dropped(
        self, build: BuildVersion
    ) -> None:
        # Discarding any row that is not three wide loses exactly one five-wide
        # row per rewards group, measured on 1.20a -- six real rows lost to a
        # shape nobody looked at.
        version = build(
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
        self, build: BuildVersion
    ) -> None:
        # `Achievement_Hunter` is 14 wide where the other rows are 15: it has no
        # third column. The task board still reads its points from column 3
        # (`2|0|Filler_lol`, taken as 2) and tier k's threshold from column 5+k,
        # so it gives 2, 3 ... points for 10, 15 ... achievements, nine tiers.
        full = ["Name", "Desc", "extra", "5", "line2"] + [str(n) for n in range(10)]
        short = ["Short", "Desc", "5", "2|0|Filler_lol", "5", "10", "15", "20", "25",
                 "30", "40", "50", "60", "70"]
        version = build(TaskDescriptions=[[full, short]])
        entry = TaskRepo.load(version).require("Short")
        assert entry.level_text == ""
        assert entry.points_base == 2
        assert entry.second_line.raw == "2|0|Filler_lol"
        assert entry.thresholds == [10, 15, 20, 25, 30, 40, 50, 60, 70]
        assert any("14 wide" in problem for problem in version.warnings)


class TestTaskShop:
    def test_a_row_is_keyed_by_shop_and_position_not_by_its_reward(
        self, build: BuildVersion
    ) -> None:
        # Column 10 looks like an id and is not: 48 rows hold 42 distinct values,
        # because it is what the purchase gives. Keying by the group index
        # alone loses five of every six rows.
        version = build(TaskShopDesc=[[SHOP_ROW, SHOP_ROW], [SHOP_ROW]])
        shop = TaskShopUpgradeRepo.load(version)
        assert set(shop.by_key) == {"0:0", "0:1", "1:0"}

    def test_the_games_unwritten_rows_stay_out_of_the_keyed_view(
        self, build: BuildVersion
    ) -> None:
        unwritten = ["IDK_YET", "Descline2"] + SHOP_ROW[2:6] + ["cost"] + SHOP_ROW[7:]
        version = build(TaskShopDesc=[[unwritten]])
        shop = TaskShopUpgradeRepo.load(version)
        assert (len(shop.as_list), len(shop.by_key)) == (1, 0)


class TestTaskUnlocks:
    def test_the_tiers_keep_their_nesting(self, build: BuildVersion) -> None:
        # A tier is a position, so flattening the lists would lose which merit
        # tier an unlock belongs to.
        version = build(
            TaskUnlocks=[[[["TestObj7", "0", "24"]], [["EquipmentBows3", "0", "25"]]]]
        )
        world = TaskUnlockRepo.load(version).require("0")
        assert [len(tier) for tier in world.tiers] == [1, 1]
        assert world.tiers[1][0].item == "EquipmentBows3"

    def test_an_unreadable_row_does_not_abandon_the_build(
        self, build: BuildVersion
    ) -> None:
        # A bare `return` in the middle of this loop loses every world after
        # the one it fires in, as well as the rest of that one.
        version = build(
            TaskUnlocks=[[[["Good", "0", "1"], ["Bad"]]], [[["Later", "0", "2"]]]]
        )
        worlds = TaskUnlockRepo.load(version)
        assert len(worlds.by_key) == 2
        assert worlds.require("1").tiers[0][0].item == "Later"


class TestWeeklyShop:
    def test_the_group_says_which_half_of_the_shop_a_row_is(
        self, build: BuildVersion
    ) -> None:
        version = build(
            WeeklySHOP=[
                [["Galaxy_UI", "50", "UImain_a", "filler", "0"]],
                [["Pink_Headband", "999", "EquipmentHats10", "Legendary", "1"]],
            ]
        )
        shop = WeeklyBossShopRepo.load(version)
        assert shop.require("Galaxy UI").section is WeeklyShopSection.UI
        assert shop.require("Pink Headband").section is WeeklyShopSection.Items
