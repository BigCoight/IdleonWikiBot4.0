"""Tests for eight repositories whose sections nest their rows.

The game groups these tables -- by world, by tunnel, by shop, by chapter -- and
the group's *position* is the only thing that says which group a row belongs to.
3.0 reached most of them by splitting section text on hand-written patterns and
threw away whatever did not fit the shape it expected. The tests below pin what
the grouping means, and what happens to the rows that do not fit.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.models.enums.weekly_shop_section import WeeklyShopSection
from idleonwikibot.repos.misc.task_description_repo import TaskDescriptionRepo
from idleonwikibot.repos.misc.task_shop_desc_repo import TaskShopDescRepo
from idleonwikibot.repos.misc.task_unlocks_repo import TaskUnlocksRepo
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.weeklyboss.weekly_shop_repo import WeeklyShopRepo
from idleonwikibot.repos.world2.post_office_repo import PostOfficeRepo
from idleonwikibot.repos.world4.pet_stat_repo import PetStatRepo
from idleonwikibot.repos.world7.spelunking.chapter_repo import ChapterRepo
from idleonwikibot.repos.world7.spelunking.discovery_repo import DiscoveryRepo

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
        rocks = DiscoveryRepo.load(version)
        assert rocks.require("Stubby Coral").tunnel == 1

    def test_the_games_f_is_no_value_not_a_letter(self, build: BuildVersion) -> None:
        # Column 7 holds a number on the first rock of each tunnel and `f` on
        # the other 105. `f` is the game's own blank, not something reading it
        # invented -- the bundle ships `"4th_Bucket! 1 2 3000 f Adds_yet..."` as
        # one string -- so it reads as no value rather than as the text "f".
        # Zero would be wrong: it is not a per-tunnel value of nothing, it is a
        # row that has not got one.
        version = build(SpelunkRocks=[[rock("A", "50"), rock("B")]])
        rocks = DiscoveryRepo.load(version)
        assert (rocks.require("A").x5, rocks.require("B").x5) == (50, None)


class TestChapters:
    def test_a_chapter_count_that_moved_is_reported(self, build: BuildVersion) -> None:
        # The names are positional. A chapter added to the game would otherwise
        # be published under the name of the one before it.
        version = build(
            SpelunkChapters=[[["+{_Base", "5", "0", "add", "1", "1", "1", "0"]]]
        )
        ChapterRepo.load(version)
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
        pets = PetStatRepo.load(version)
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
        pets = PetStatRepo.load(version)
        assert (len(pets.as_list), len(pets.by_key)) == (2, 1)


class TestPostOffice:
    def test_the_one_wide_row_is_kept_rather_than_dropped(
        self, build: BuildVersion
    ) -> None:
        # 3.0 discarded any row that was not three wide, with the comment "Lava
        # needs to fix this". Measured on 1.20a that is exactly one five-wide row
        # per rewards group -- six real rows lost to a shape nobody looked at.
        version = build(
            PostOfficePossibleOrders=[
                [
                    [["Copper", "150", "1.27"]],
                    [["1", "14", "12", "3", "10"], ["StoneA1", "2", "0"]],
                ]
            ]
            + [[[], []]] * 5
        )
        box = PostOfficeRepo.load(version).require("Simple Shippin")
        assert box.extra is not None
        assert (box.extra.x2, box.extra.x5) == (14, 10)
        assert [part.item for part in box.rewards] == ["StoneA1"]


class TestTaskDescriptions:
    def test_the_one_short_row_is_reported_not_shifted(
        self, build: BuildVersion
    ) -> None:
        # `Achievement_Hunter` is 14 wide where the other 115 rows are 15: it has
        # no third column. Reading it as if it did would put its threshold count
        # in a text field and its second line in a number one -- plausible values
        # in the wrong places, which is worse than an admitted gap.
        full = ["Name", "Desc", "extra", "5", "line2"] + [str(n) for n in range(10)]
        short = ["Short", "Desc", "5", "line2"] + [str(n) for n in range(10)]
        version = build(TaskDescriptions=[[full, short]])
        entry = TaskDescriptionRepo.load(version).require("Short")
        assert entry.x1 == ""
        assert entry.x2 == 5
        assert str(entry.second_line) == "line2"
        assert len(entry.thresholds) == 10
        assert any("14 wide" in problem for problem in version.warnings)


class TestTaskShop:
    def test_a_row_is_keyed_by_shop_and_position_not_by_its_reward(
        self, build: BuildVersion
    ) -> None:
        # Column 10 looks like an id and is not: 48 rows hold 42 distinct values,
        # because it is what the purchase gives. 3.0 keyed by the group index
        # alone, so five of every six rows never reached the export.
        version = build(TaskShopDesc=[[SHOP_ROW, SHOP_ROW], [SHOP_ROW]])
        shop = TaskShopDescRepo.load(version)
        assert set(shop.by_key) == {"0:0", "0:1", "1:0"}

    def test_the_games_unwritten_rows_stay_out_of_the_keyed_view(
        self, build: BuildVersion
    ) -> None:
        unwritten = ["IDK_YET", "Descline2"] + SHOP_ROW[2:6] + ["cost"] + SHOP_ROW[7:]
        version = build(TaskShopDesc=[[unwritten]])
        shop = TaskShopDescRepo.load(version)
        assert (len(shop.as_list), len(shop.by_key)) == (1, 0)


class TestTaskUnlocks:
    def test_the_tiers_keep_their_nesting(self, build: BuildVersion) -> None:
        # A tier is a position, so flattening the lists would lose which merit
        # tier an unlock belongs to.
        version = build(
            TaskUnlocks=[[[["TestObj7", "0", "24"]], [["EquipmentBows3", "0", "25"]]]]
        )
        world = TaskUnlocksRepo.load(version).require("0")
        assert [len(tier) for tier in world.tiers] == [1, 1]
        assert world.tiers[1][0].item == "EquipmentBows3"

    def test_an_unreadable_row_does_not_abandon_the_build(
        self, build: BuildVersion
    ) -> None:
        # 3.0 had a bare `return` in the middle of this loop, so one row it did
        # not like would have lost every world after it as well as the rest of
        # its own.
        version = build(
            TaskUnlocks=[[[["Good", "0", "1"], ["Bad"]]], [[["Later", "0", "2"]]]]
        )
        worlds = TaskUnlocksRepo.load(version)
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
        shop = WeeklyShopRepo.load(version)
        assert shop.require("Galaxy UI").section is WeeklyShopSection.UI
        assert shop.require("Pink Headband").section is WeeklyShopSection.Items
