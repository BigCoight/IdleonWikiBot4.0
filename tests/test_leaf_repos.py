"""Tests for the leaf repositories -- the ones nothing else waits on.

Most of what is interesting here is what the game leaves out. Three tables share
one shape and one base; three more carry no game data at all and are lists a
human wrote down; and a fourth of the Hole's buildings hold the game's own blank
where a number belongs.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.models.misc.tiered_upgrade import TieredUpgrade, VaultUpgrade
from idleonwikibot.repos.misc.star_chart_constellation_repo import (
    StarChartConstellationRepo,
)
from idleonwikibot.repos.misc.upgrades.vault_upgrade_repo import VaultUpgradeRepo
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.weeklyboss.weekly_boss_repo import WeeklyBossRepo
from idleonwikibot.repos.world2.fishing_pool_repo import FishingPoolRepo
from idleonwikibot.repos.world5.divinity_god_repo import DivinityGodRepo
from idleonwikibot.repos.world5.hole.hole_building_repo import HoleBuildingRepo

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


def pool(*, fish: list[str], efficiency: list[str]) -> list[list[str]]:
    """A pool as the section holds it: six parallel lists, not rows."""
    same = ["1"] * len(fish)
    return [fish, same, same, efficiency, ["CardsC8"] * len(fish), [".1"] * len(fish)]


class TestColumnsAreInherited:
    def test_a_subclass_keeps_its_parents_columns(self) -> None:
        # The harvest pops `column` out of each field's schema extra, and
        # model_fields are shared with the parent -- so without starting from
        # what the parent harvested, a subclass comes out knowing only the
        # columns it declared itself.
        #
        # The base names the seven columns that mean the same thing in all four
        # tables. Columns 3, 7 and 8 are on the subclasses because the
        # developer's notes answer them differently per table, so a subclass
        # that lost the parent's seven would build a row out of three values.
        assert len(TieredUpgrade.columns) == 7
        assert len(VaultUpgrade.columns) == 11
        assert VaultUpgrade.columns["name"] == 0
        assert VaultUpgrade.columns["filler_1"] == 3

    def test_each_table_names_its_own_three_spare_columns(self) -> None:
        # `ArcaneUpg` column 3 is a cost type and `UpgradeVault` column 3 is
        # filler, on the developer's own word. One field over four tables would
        # have to be right about both, and `GrimoireUpg` is not covered at all
        # -- so it keeps a position where the others carry a name.
        from idleonwikibot.models.misc.tiered_upgrade import (
            ArmoryUpgrade,
            GrimoireUpgrade,
            TesseractUpgrade,
        )

        assert TesseractUpgrade.columns["cost_type"] == 3
        assert ArmoryUpgrade.columns["cost_type"] == 3
        assert VaultUpgrade.columns["filler_1"] == 3
        assert GrimoireUpgrade.columns["cost_type"] == 3

    def test_the_tooltip_marker_is_not_part_of_the_name(
        self, build: BuildVersion
    ) -> None:
        # The game appends one character to the name of an upgrade whose tile
        # shows a tooltip. Leaving it in would put it in the key and in every
        # export; dropping it silently would lose a fact about the tile.
        row = ["Bigger_Damage_製", "8", "1.0", "0", "500", "1", "0", "0", "0", "d", "_"]
        version = build(UpgradeVault=[row])
        vault = VaultUpgradeRepo.load(version)
        assert "Bigger Damage" in vault.by_key
        assert vault.require("Bigger Damage").has_tooltip


class TestTheGamesBlank:
    def test_f_is_a_price_from_the_curve(self, build: BuildVersion) -> None:
        # `f` is the game's own: the bundle ships
        # "4th_Bucket! 1 2 3000 f Adds_yet_another_bucket_at_the_Well!" as one
        # string, and 81 of the 107 buildings carry it. `BuildCost` charges the
        # flat price only where the column is "1", so `f` is "not flat" -- a
        # number read from it would publish the curve's rows as flat prices.
        version = build(
            HolesBuildings=[
                ["4th_Bucket!", "1", "2", "3000", "f", "Adds one"],
                ["2nd_Bucket!", "1", "0", "130", "1", "Adds another"],
            ],
            HolesInfo=[[]] * 40 + [["0", "1"]],
        )
        buildings = HoleBuildingRepo.load(version)
        assert buildings.require("4th Bucket!").flat_cost_applies is False
        assert buildings.require("2nd Bucket!").flat_cost_applies is True
        assert buildings.require("2nd Bucket!").flat_cost == 130

    def test_a_building_with_no_position_keeps_its_row(
        self, build: BuildVersion
    ) -> None:
        # The section holds one more building than the order does, so zipping
        # the two drops the odd one out without saying so.
        version = build(
            HolesBuildings=[
                ["First", "1", "2", "3", "1", "d"],
                ["Second", "1", "2", "3", "1", "d"],
            ],
            HolesInfo=[[]] * 40 + [["0"]],
        )
        buildings = HoleBuildingRepo.load(version)
        assert len(buildings.by_key) == 2
        assert buildings.require("Second").position is None
        assert any("no position" in problem for problem in version.warnings)

    def test_the_order_lists_rows_by_position(self, build: BuildVersion) -> None:
        # `BuildCost(t)` reads `HolesBuildings[HolesInfo[40][t]]`: entry t is
        # the row shown at t. Reading entry `row` as the row's own position
        # gives every building another building's place.
        version = build(
            HolesBuildings=[
                ["First", "1", "2", "3", "1", "d"],
                ["Second", "1", "2", "3", "1", "d"],
                ["Third", "1", "2", "3", "1", "d"],
            ],
            HolesInfo=[[]] * 40 + [["2", "0", "1"]],
        )
        buildings = HoleBuildingRepo.load(version)
        assert [buildings.require(name).position for name in ("First", "Second", "Third")] == [1, 2, 0]


class TestFishPools:
    def test_a_pool_is_keyed_by_slot_because_the_fish_repeats(
        self, build: BuildVersion
    ) -> None:
        # `FishEquinox` lists Fish13 in all four slots and `MotherlodeFISH`
        # lists Fish14 in all four of its, differing only in what each slot
        # requires, so keying on the fish loses six of the twenty rows.
        version = build(
            FishPools={"FishEquinox": pool(fish=["F13"] * 4, efficiency=["1", "2", "3"])}
        )
        pools = FishingPoolRepo.load(version)
        assert len(pools.by_key) == 4
        assert not version.warnings

    def test_the_first_fish_of_a_pool_needs_no_efficiency(
        self, build: BuildVersion
    ) -> None:
        # The efficiency list is one shorter than the other five. Zipping short
        # instead would drop the last fish of every pool.
        version = build(
            FishPools={"FishSmall": pool(fish=["A", "B", "C"], efficiency=["50", "200"])}
        )
        entries = FishingPoolRepo.load(version).as_list
        assert [e.efficiency_required for e in entries] == [0, 50, 200]


class TestGods:
    def test_the_bonus_pointer_is_kept_not_followed(
        self, build: BuildVersion
    ) -> None:
        # Following each row's bonusIndex into another row and copying that
        # row's three bonus fields over the god's own publishes three fields
        # from somewhere else with no record of where.
        row = ["A", "major", "passive", "1", "2", "3", "b", "msg"] + ["0"] * 4 + ["0", "1", "5"]
        other = ["B", "other major", "other passive", "9", "2", "3", "b", "msg"] + ["0"] * 4 + ["0", "0", "5"]
        version = build(GodsInfo=[row, other])
        god = DivinityGodRepo.load(version).require("A")
        assert str(god.major_bonus) == "major"
        assert god.bonus_index == 1

    def test_a_pointer_that_leads_nowhere_is_reported(
        self, build: BuildVersion
    ) -> None:
        row = ["A", "m", "p", "1", "2", "3", "b", "msg"] + ["0"] * 4 + ["0", "9", "5"]
        version = build(GodsInfo=[row])
        DivinityGodRepo.load(version)
        assert any("has not got" in problem for problem in version.warnings)


class TestConstellations:
    def test_the_world_comes_from_the_map_index(self, build: BuildVersion) -> None:
        # Naming these from a running row count corrected by hand -- 1 + n
        # - 12, - 23, - 34, - 44, - 54 -- is a table of row positions written as
        # arithmetic, and it skips the letter F.
        version = build(
            StarQuests=[
                ["10", "1", "2", "3", "4", "5", "6", "do a thing", "1"],
                ["60", "1", "2", "3", "4", "5", "6", "do another", "1"],
                ["61", "1", "2", "3", "4", "5", "6", "and again", "1"],
            ]
        )
        assert sorted(StarChartConstellationRepo.load(version).by_key) == ["A1", "B1", "B2"]

    def test_the_blank_rows_stay_ordered_and_leave_the_keys_alone(
        self, build: BuildVersion
    ) -> None:
        version = build(
            StarQuests=[
                ["10", "1", "2", "3", "4", "5", "6", "do a thing", "1"],
                ["_"] * 8,
            ]
        )
        stars = StarChartConstellationRepo.load(version)
        assert (len(stars.as_list), len(stars.by_key)) == (2, 1)


class TestWeeklyBoss:
    def test_a_task_index_past_the_end_is_reported(self, build: BuildVersion) -> None:
        # The three columns are indices into WeeklyTASK. Publishing a link to a
        # task that is not there says the boss sets a task nobody can read.
        version = build(
            WeeklyBOSS=[["Lazlo", "0", "1", "99", "200", "2.6", "440", "90", "0"]],
            WeeklyTASK=[["a", "1", "1", "1"], ["b", "1", "1", "1"]],
        )
        WeeklyBossRepo.load(version)
        assert any("[99]" in problem for problem in version.warnings)
