"""Tests for the Jelly Operation's upgrades and the order they are bought in."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_7.jelly_operation.jelly_upgrade_repo import (
    UPGRADE_ORDER,
    JellyUpgradeRepo,
)

BuildVersion = Callable[[list[list[str]], list[str]], Version]


@pytest.fixture
def build(tmp_path: Path) -> BuildVersion:
    def make(rows: list[list[str]], order: list[str]) -> Version:
        directory = tmp_path / "1.00"
        directory.mkdir(parents=True, exist_ok=True)
        sections: dict[str, list[list[str]]] = {
            "JellyUPG": rows,
            "Research": [[]] * UPGRADE_ORDER + [order],
        }
        for name, payload in sections.items():
            directory.joinpath(f"{name}.json").write_text(
                json.dumps(payload), encoding="utf-8"
            )
        return Version("1.00", tmp_path)

    return make


def upgrade(name: str, cap: str = "9999", growth: str = "1.10", base: str = "0") -> list[str]:
    return [name, cap, growth, "5", base, "Earn_+{%_more_Bloodcells"]


THREE = [upgrade("Amoeba_Cell_Cultivation", "1"), upgrade("Bloodletting_I"), upgrade("Stronkroid")]


class TestColumns:
    def test_the_columns_are_the_ones_the_rules_read(self, build: BuildVersion) -> None:
        # Column 1 is the cap the level is compared to, column 2 is raised to the
        # level, column 4 scales the cost. Reading column 1 as a base cost puts a
        # max level of 1 on every uncapped upgrade.
        version = build([upgrade("Cell_Evolution", "9999", "1.650", "20")], ["0"])
        one = JellyUpgradeRepo.load(version).require("Cell Evolution")
        assert (one.max_level, one.cost_exponent, one.cost_multiplier) == (9999, 1.65, 20)
        assert one.bonus_per_level == 5


class TestOrder:
    def test_the_order_places_each_row(self, build: BuildVersion) -> None:
        version = build(THREE, ["0", "2", "1"])
        jelly = JellyUpgradeRepo.load(version)
        assert jelly.require("Stronkroid").display_order == 1
        assert jelly.require("Bloodletting I").display_order == 2
        assert not version.warnings

    def test_padding_past_the_table_is_not_a_problem(self, build: BuildVersion) -> None:
        # The game ships the order longer than the table, each extra entry equal
        # to its own position. Reporting the length mismatch reports padding.
        version = build(THREE, ["0", "2", "1", "3", "4", "5"])
        JellyUpgradeRepo.load(version)
        assert not version.warnings

    def test_an_entry_past_the_table_out_of_place_is_reported(
        self, build: BuildVersion
    ) -> None:
        # Padding is recognised by being its own position; anything else past
        # the table is an upgrade the table does not have.
        version = build(THREE, ["0", "2", "1", "7"])
        JellyUpgradeRepo.load(version)
        assert any("points at row 7" in problem for problem in version.warnings)

    def test_a_row_the_order_misses_is_reported_and_still_published(
        self, build: BuildVersion
    ) -> None:
        version = build(THREE, ["0", "0", "1"])
        jelly = JellyUpgradeRepo.load(version)
        assert jelly.require("Stronkroid").display_order == -1
        assert any("at 0 and 1" in problem for problem in version.warnings)
        assert any("no position to JellyUPG rows [2]" in p for p in version.warnings)
