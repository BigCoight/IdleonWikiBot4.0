"""The Royal Armory and Sushi Station data pages, and the order each is drawn in.

Both screens draw through an order list rather than in table order: the Armory
through `Research[43]`, the station's upgrades through `Research[32]`. The
Armory also reads two columns per shelf rather than per upgrade.
"""

from __future__ import annotations

import json
import re
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.wiki import handover
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import royal_armory, shared, sushi_station
from idleonwikibot.models.misc.tiered_upgrade import ArmoryUpgrade
from idleonwikibot.repos.misc.upgrades.armory_upgrade_repo import (
    SHELF_ORDER,
    ArmoryUpgradeRepo,
)
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world7.sushi_repo import SushiRepo
from idleonwikibot.repos.world7.sushi_station_upgrade_repo import UPGRADE_ORDER


def _armory_row(name: str, cost_type: int, requires: int) -> list[str]:
    return [name, "1", "1.10", str(cost_type), "10", "1", str(requires), "0", "0",
            f"{name}_does_+{{"]


@pytest.fixture
def armory(tmp_path: Path) -> ArmoryUpgradeRepo:
    """Four rows, three on shelves in the order 2, 0, 3; row 1 on none."""
    directory = tmp_path / "1.22"
    directory.mkdir()
    rows = [
        _armory_row("Zero", 0, 0),
        _armory_row("One", 5, 10),
        _armory_row("Two", 6, 20),
        _armory_row("Three", 7, 8800),
    ]
    research: list[Any] = [[] for _ in range(SHELF_ORDER)] + [["2", "0", "3"]]
    (directory / "ArmoryUpg.json").write_text(json.dumps(rows), encoding="utf-8")
    (directory / "Research.json").write_text(json.dumps(research), encoding="utf-8")
    repo = ArmoryUpgradeRepo(Version("1.22", tmp_path))
    repo.build()
    return repo


class TestTheArmorysShelves:
    def test_a_shelf_holds_the_upgrade_the_order_list_names(
        self, armory: ArmoryUpgradeRepo
    ) -> None:
        shelves = {
            str(one.name): one.shelf
            for one in armory.as_list
            if isinstance(one, ArmoryUpgrade)
        }
        assert shelves == {"Zero": 1, "One": None, "Two": 0, "Three": 2}

    def test_a_shelfs_resource_and_threshold_are_read_at_the_shelf(
        self, armory: ArmoryUpgradeRepo
    ) -> None:
        # "Two" sits on shelf 0, so it takes row 0's resource and threshold,
        # not its own row's 6 and 20.
        two = armory.require("Two")
        assert isinstance(two, ArmoryUpgrade)
        assert (two.shelf_cost_type, two.shelf_requires) == (0, 0)
        three = armory.require("Three")
        assert isinstance(three, ArmoryUpgrade)
        assert (three.shelf_cost_type, three.shelf_requires) == (6, 20)

    def test_an_upgrade_on_no_shelf_has_no_shelf_values(
        self, armory: ArmoryUpgradeRepo
    ) -> None:
        one = armory.require("One")
        assert isinstance(one, ArmoryUpgrade)
        assert (one.shelf, one.shelf_cost_type, one.shelf_requires) == (
            None,
            None,
            None,
        )


class TestTheSushiSentence:
    def test_a_multiplier_is_written_with_two_decimals(self) -> None:
        assert sushi_station._multiplier(2) == "2.00"
        assert sushi_station._multiplier(1.3) == "1.30"

    def test_both_marks_are_filled_from_the_bonus(self) -> None:
        text = "}x multiplier, and {% more"
        assert sushi_station._sushi_unlock(text, 100) == "2.00x multiplier, and 100% more"

    def test_the_research_level_follows_the_game(self) -> None:
        levels = [sushi_station._sushi_research_level(slot) for slot in range(6)]
        assert levels == [1, 6, 11, 15, 19, 21]


class TestOnTheLatestBuild:
    """Pinned to 1.22, where the numbers in the decision record were measured."""

    @pytest.fixture
    def source(self, extracted: Callable[[str], Version]) -> Source:
        return Source.for_version(extracted("1.22"))

    def test_the_armory_is_drawn_in_research_43s_order(self, source: Source) -> None:
        order = [int(one) for one in source.version.section("Research")[SHELF_ORDER]]
        rows = royal_armory.royal_armory_rows(source)
        shelved = [row["row"] for row in rows if row["shelf"] is not None]
        assert shelved == order
        assert len(shelved) == 69

    def test_the_fourteen_off_the_list_are_published_without_a_shelf(
        self, source: Source
    ) -> None:
        rows = royal_armory.royal_armory_rows(source)
        loose = [row for row in rows if row["shelf"] is None]
        assert len(loose) == 14
        assert all(row["resource"] is None and row["requires"] is None for row in loose)

    def test_the_first_shelf_is_the_one_the_game_opens_first(
        self, source: Source
    ) -> None:
        first = royal_armory.royal_armory_rows(source)[0]
        assert (first["shelf"], first["name"]) == (1, "Collect Resources Tool")
        assert (first["resource"], first["requires"]) == (0, 0)

    def test_the_station_upgrades_follow_research_32(self, source: Source) -> None:
        order = [
            int(one) for one in source.version.section("Research")[UPGRADE_ORDER]
        ]
        rows = sushi_station.sushi_upgrade_rows(source)
        assert [row["row"] for row in rows] == order

    def test_the_sushi_past_the_category_list_take_the_first_type(
        self, source: Source
    ) -> None:
        categories = source.version.section("Research")[33]
        sushi = source.repo(SushiRepo).as_list
        past = [one for one in sushi if int(one.index) >= len(categories)]
        assert len(past) == 5
        assert all(one.knowledge_category == 0 for one in past)


#: Each generated store: its module, its store template, and the data list the
#: module walks for it.
STORES = [
    ("Module_RoyalArmory.lua", "Template_RoyalArmoryStore.wiki", "RoyalArmoryStore"),
    ("Module_SushiStation.lua", "Template_SushiStore.wiki", "SushiStore"),
    ("Module_SushiStation.lua", "Template_SushiUpgradeStore.wiki", "SushiUpgradeStore"),
]


def _emitted(module: str, store: str) -> set[str]:
    """The arguments the module passes to one store template."""
    text = (handover.FOLDER / module).read_text(encoding="utf-8")
    block = text.split(f"title = '{store}'", 1)[1].split("},", 1)[0]
    return set(re.findall(r"^\s+(\w+) = value", block, re.MULTILINE))


def _template(name: str) -> tuple[set[str], set[str], set[str]]:
    text = (handover.FOLDER / name).read_text(encoding="utf-8")
    stored = text.split("<includeonly>", 1)[1]
    declared = text.split("#cargo_declare", 1)[1].split("}}", 1)[0]
    return (
        set(re.findall(r"\{\{\{(\w+)\|\}\}\}", stored)),
        set(re.findall(r"^ \|(\w+)=", declared, re.MULTILINE)),
        set(re.findall(r"^ \|(\w+)=", stored, re.MULTILINE)),
    )


@pytest.mark.parametrize(("module", "template", "store"), STORES)
def test_the_module_passes_every_parameter_the_store_takes(
    module: str, template: str, store: str
) -> None:
    takes, _declared, _stores = _template(template)
    assert _emitted(module, store) == takes


@pytest.mark.parametrize(("module", "template", "store"), STORES)
def test_every_declared_column_is_stored(module: str, template: str, store: str) -> None:
    _takes, declared, stores = _template(template)
    assert declared == stores


class TestThePrices:
    def test_a_price_is_whole_above_a_hundred_and_to_the_cent_below(self) -> None:
        from fractions import Fraction

        assert shared.price(Fraction(2051)) == "2051"
        assert shared.price(Fraction(1049, 100)) == "10.49"
        assert shared.price(Fraction(205, 2)) == "103"
        assert shared.price(Fraction(8)) == "8"

    def test_a_geometric_run_sums_every_level(self) -> None:
        from fractions import Fraction

        assert shared.geometric(Fraction(2), Fraction(3), 3) == 2 + 6 + 18
        assert shared.geometric(Fraction(5), Fraction(1), 4) == 20

    def test_the_first_station_prices_follow_the_game(self) -> None:
        firsts = [sushi_station._sushi_costs(slot, 0, 1.1, 1)[0] for slot in range(6)]
        assert firsts == ["5", "6", "8", "12", "18", "42.25"]

    def test_a_station_upgrade_nobody_can_buy_has_no_price(self) -> None:
        assert sushi_station._sushi_costs(45, 0, 1.1, 0) == (None, None)


def test_the_armorys_flat_opening_prices_are_applied(
    extracted: Callable[[str], Version],
) -> None:
    rows = royal_armory.royal_armory_rows(Source.for_version(extracted("1.22")))
    by_name = {row["name"]: row for row in rows}
    assert by_name["Royal Talent Points I"]["firstCost"] == "2"
    assert by_name["Solo Militia Status"]["firstCost"] == "3"
    assert by_name["Blunder Outpost PTS"]["costToMax"] is None
    assert by_name["Kingdom Expansion 5"]["firstCost"] is None
