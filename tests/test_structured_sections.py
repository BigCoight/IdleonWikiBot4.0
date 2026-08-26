"""Tests for six repositories whose sections the extractor already structures.

3.0 reached all six with regular expressions over section *text*, because its
reader handed sections over as strings. 4.0's extractor hands over a dict or a
list of rows, so the interesting part of each port is no longer the parsing --
it is what the key should be, and which of 3.0's transformations were readings
of the data rather than presentation applied to it.

Each test below pins one of those, and four pin a defect in 3.0 that the reading
was chosen to avoid.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.repos.bonusmap.card_bonus_repo import CardBonusRepo
from idleonwikibot.repos.bonusmap.card_set_bonus_repo import CardSetBonusRepo
from idleonwikibot.repos.bonusmap.etc_bonus_repo import EtcBonusRepo
from idleonwikibot.repos.dungeons.dungeon_trait_repo import DungeonTraitRepo
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world4.arena_bonus_repo import ArenaBonusRepo
from idleonwikibot.repos.world5.slab_item_sort_repo import SlabItemSortRepo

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


class TestBonusMaps:
    def test_the_id_is_the_games_own_not_the_position(
        self, build: BuildVersion
    ) -> None:
        # `IDforCardBonus` starts at 1 and `IDforCardSETbonus` at 0. Numbering
        # the entries by their place in the table instead of reading the key
        # would shift every card bonus by one, and every card in the game points
        # at these by number.
        version = build(IDforCardBonus={"1": "+{_Base_HP", "2": "+{_Base_LUK"})
        bonuses = CardBonusRepo.load(version)
        assert [entry.id for entry in bonuses.as_list] == [1, 2]
        assert bonuses.require("1").bonus == "+{ Base HP"

    def test_ids_are_ordered_as_numbers_not_as_text(
        self, build: BuildVersion
    ) -> None:
        # The section arrives as a JSON object, so its keys are strings. Sorting
        # them as strings puts "10" before "2" and publishes the ordered view in
        # an order the game never uses.
        version = build(
            IDforETCbonus={"2": "%_DROP_RATE", "10": "%_CRIT", "1": "%_SPEED"}
        )
        assert [entry.id for entry in EtcBonusRepo.load(version).as_list] == [1, 2, 10]

    def test_a_non_numeric_id_is_reported_and_the_rest_kept(
        self, build: BuildVersion
    ) -> None:
        # No card can point at a non-numeric slot, so inventing a position for
        # it would file a real bonus under an id the game never uses. One bad
        # key must not lose the other entries either.
        version = build(IDforCardSETbonus={"0": "{%_All_Food_Effect", "x": "junk"})
        assert len(CardSetBonusRepo.load(version).as_list) == 1
        assert any("'x'" in problem for problem in version.warnings)

    def test_the_substitution_placeholder_is_left_alone(
        self, build: BuildVersion
    ) -> None:
        # `{` marks where the game substitutes a computed number that depends on
        # the card's star level -- which this table does not carry. Filling it in
        # here would be inventing the value.
        version = build(IDforCardBonus={"1": "+{_Base_HP"})
        assert "{" in CardBonusRepo.load(version).require("1").bonus


class TestSlabItemSort:
    def test_order_is_the_position_and_the_name_is_the_key(
        self, build: BuildVersion
    ) -> None:
        version = build(SlabItemSort=["Copper", "Iron", "Gold"])
        slab = SlabItemSortRepo.load(version)
        assert slab.require("Iron").order == 1
        assert [entry.internal_name for entry in slab.as_list] == [
            "Copper",
            "Iron",
            "Gold",
        ]

    def test_a_repeat_is_reported_rather_than_absorbed(
        self, build: BuildVersion
    ) -> None:
        # 3.0 guarded this insert with `if cls.contains(line[0])`, which tests
        # the item's first *character* -- so it asked whether any item beginning
        # with "C" had been seen. It never mattered because the list has no
        # repeats; if the game introduces one, it should be visible.
        version = build(SlabItemSort=["Copper", "Copper"])
        slab = SlabItemSortRepo.load(version)
        assert (len(slab.as_list), len(slab.by_key)) == (2, 1)
        assert any("duplicate key 'Copper'" in problem for problem in version.warnings)


class TestArenaBonus:
    def test_the_games_capitals_are_kept(self, build: BuildVersion) -> None:
        # 3.0 called `.title()` on each description, which capitalises the first
        # *character* of every word: `UNLOCKS_3RD_MOB` was published as
        # `Unlocks 3Rd Mob`. Casing is presentation and belongs to the renderer.
        version = build(LabMainBonusDESC=["UNLOCKS_3RD_MOB|BATTLE_SLOT"])
        assert (
            ArenaBonusRepo.load(version).require("0").description
            == "UNLOCKS 3RD MOB BATTLE SLOT"
        )

    def test_rank_is_the_key_not_the_description(self, build: BuildVersion) -> None:
        # Two ranks can describe the same bonus at different sizes, and the rank
        # is what the game indexes by.
        version = build(LabMainBonusDESC=["+25%_LIBRARY", "+25%_LIBRARY"])
        assert len(ArenaBonusRepo.load(version).by_key) == 2


class TestDungeonTraits:
    def test_sets_are_cut_in_order_from_consecutive_counts(
        self, build: BuildVersion
    ) -> None:
        # The section is one flat list; the nine sets are the game's UI. Cutting
        # from counts rather than from written-down slice boundaries means a set
        # that grows by one needs a single number changed, not every later pair.
        version = build(
            TraitDescriptions=[f"trait{n}" for n in range(28)]
        )
        sets = DungeonTraitRepo.load(version)
        assert [len(one.traits) for one in sets.as_list] == [3, 3, 4, 2, 4, 3, 3, 2, 4]
        assert sets.require("Beginner Traits").traits == ["trait0", "trait1", "trait2"]
        assert sets.require("Endothelium Traits").traits[-1] == "trait27"

    def test_a_section_that_no_longer_matches_is_refused(
        self, build: BuildVersion
    ) -> None:
        # A trait added to the game shifts every set after it. Publishing nine
        # sets whose contents have all moved by one is the silent failure here,
        # so nothing is published at all until the override is corrected.
        version = build(TraitDescriptions=[f"trait{n}" for n in range(29)])
        sets = DungeonTraitRepo.load(version)
        assert not sets.as_list
        assert any("29" in problem for problem in version.warnings)
