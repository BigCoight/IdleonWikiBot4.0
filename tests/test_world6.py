"""Tests for the world 6 repositories, against the real extracted data.

These run against the archive's newest capture, so they check the models
describe the game's actual column layout rather than a fixture invented to
match them.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_6.farming.farming_market.farming_market_upgrade_repo import (
    FarmingMarketUpgradeRepo,
)
from idleonwikibot.repos.world_6.farming.farming_seed_repo import FarmingSeedRepo
from idleonwikibot.repos.world_6.sneaking.jade_emporium.jade_emporium_upgrade_repo import (
    JadeEmporiumUpgradeRepo,
)
from idleonwikibot.repos.world_6.sneaking.sneaking_upgrade_repo import SneakingUpgradeRepo
from idleonwikibot.repos.world_6.summoning.summoning_unit_repo import SummoningUnitRepo
from idleonwikibot.repos.world_6.summoning.summoning_upgrade_repo import (
    SummoningUpgradeRepo,
)


@pytest.fixture
def version(cut: Callable[..., Version]) -> Version:
    return cut()


class TestRowCounts:
    """Every row must survive: dropping one shifts every later index."""

    @pytest.mark.parametrize(
        ("repo_class", "expected"),
        [
            (JadeEmporiumUpgradeRepo, 50),
            (FarmingMarketUpgradeRepo, 16),
            (SneakingUpgradeRepo, 29),
            (FarmingSeedRepo, 7),
            (SummoningUnitRepo, 8),
            (SummoningUpgradeRepo, 82),
        ],
    )
    def test_all_rows_are_kept(
        self, repo_class: type[Repository[Any]], expected: int, version: Version
    ) -> None:
        assert len(repo_class.load(version).as_list) == expected


class TestValues:
    def test_seed_info_reads_the_right_columns(self, version: Version) -> None:
        basic = FarmingSeedRepo.load(version).require("BASIC")
        assert basic.seed_id == 0
        assert basic.crop_id_max == 20
        assert basic.next_crop_chance == pytest.approx(0.30)

    def test_market_info_reads_the_right_columns(self, version: Version) -> None:
        plots = FarmingMarketUpgradeRepo.load(version).require("LAND PLOTS")
        assert plots.max_level == 20
        assert "extra plots of land" in plots.bonus

    def test_summon_upgrade_reads_past_the_screen_coordinates(
        self, version: Version
    ) -> None:
        champ = SummoningUpgradeRepo.load(version).require("White Essence Champ")
        assert champ.cost == 10
        assert champ.cost_exponent == pytest.approx(1.12)
        assert champ.bonus.startswith("+{% White Essence")

    def test_ninja_upgrade_reads_the_right_columns(self, version: Version) -> None:
        upgrade = SneakingUpgradeRepo.load(version).require("Centurion Lineage")
        assert upgrade.cost_base == 2
        assert upgrade.cost_exponent == pytest.approx(1.31)

    def test_summon_units_are_keyed_by_index(self, version: Version) -> None:
        units = SummoningUnitRepo.load(version)
        assert units.require("0").base_hp == 1
        assert list(units.by_key) == [str(i) for i in range(8)]


class TestAwkwardData:
    def test_a_blank_numeric_cell_becomes_none_without_losing_the_row(
        self, version: Version
    ) -> None:
        """NinjaUpg row 9 is the game's unfinished template: Name / filler / Desc.

        Refusing it would drop a row and shift every later index.
        """
        template = SneakingUpgradeRepo.load(version).at(9)
        assert template.bonus_per_level is None
        assert template.name == "Name"

    def test_a_duplicate_display_name_is_reported(self, version: Version) -> None:
        # Two different summon upgrades are both called "Another Slot".
        SummoningUpgradeRepo.load(version)
        assert any("Another Slot" in w for w in version.warnings)

    def test_both_duplicates_survive_in_the_ordered_view(
        self, version: Version
    ) -> None:
        rows = SummoningUpgradeRepo.load(version).as_list
        assert sum(1 for r in rows if r.name == "Another Slot") == 2

    def test_jade_placeholders_are_kept_in_order_only(self, version: Version) -> None:
        jade = JadeEmporiumUpgradeRepo.load(version)
        assert len(jade.as_list) == 50
        assert "UNDER CONSTRUCTION" not in jade.by_key
