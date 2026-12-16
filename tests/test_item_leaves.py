"""Tests for the six item repositories `SpecificItemRepo` is built on.

Each one is small. What they have in common is a reading that would otherwise
depend on the order things are read in, or turn a value that cannot be parsed into
a number. The tests here pin the readings that replace
that.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.models.world_3.trapping.trap_box import TrapBox
from idleonwikibot.repos._core.places import world_names
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.cards.card_drop_chance_repo import CardDropChanceRepo
from idleonwikibot.repos.cards.card_repo import CardRepo
from idleonwikibot.repos.items.storage_order_repo import StorageOrderRepo
from idleonwikibot.repos.world_1.anvil.anvil_recipe_repo import AnvilRecipeRepo
from idleonwikibot.repos.world_1.stamps.stamp_description_repo import StampDescriptionRepo
from idleonwikibot.repos.world_2.fishing.fishing_toolkit_repo import FishingToolkitRepo
from idleonwikibot.repos.world_3.trapping.trapping_trap_box_repo import (
    TrappingTrapBoxRepo,
)


def write(directory: Path, **sections: object) -> None:
    for name, payload in sections.items():
        directory.joinpath(f"{name.replace('__', '.')}.json").write_text(
            json.dumps(payload), encoding="utf-8"
        )


#: Builds a Version out of whatever sections a test needs. Double underscores
#: in a name become dots, so `scripts__ItemDefinitions` writes the real one.
BuildVersion = Callable[..., Version]


@pytest.fixture
def build(tmp_path: Path) -> BuildVersion:
    def make(**sections: object) -> Version:
        directory = tmp_path / "1.00"
        directory.mkdir(parents=True, exist_ok=True)
        write(directory, **sections)
        return Version("1.00", tmp_path)

    return make


class TestStorageOrder:
    def test_only_the_two_ordering_groups_are_read(self, build: BuildVersion) -> None:
        # The section's third group is the material-bag capacity ladder: rows of
        # sixteen numbers with no bag name in them. The two wanted groups are
        # named, not read by bare index.
        version = build(
            PlayerCapacities=[
                [["0", "1", "InvBag1"]],
                [["0", "1", "InvStorage1"]],
                [["10", "25", "50"], ["Souls", "Blank", "MaxCapBagS0"]],
            ]
        )
        repo = StorageOrderRepo.load(version)
        assert sorted(repo.by_key) == ["InvBag1", "InvStorage1"]

    def test_an_unobtainable_bag_is_kept(self, build: BuildVersion) -> None:
        version = build(PlayerCapacities=[[["8", "0", "InvBag9"]], []])
        assert StorageOrderRepo.load(version).require("InvBag9").obtainable is False


class TestStampDescriptions:
    def test_books_are_named_by_position(self, build: BuildVersion) -> None:
        version = build(StampDescriptions=[["+{_Base_Damage"], ["+{_Mining"], ["+{_Quest"]])
        repo = StampDescriptionRepo.load(version)
        assert list(repo.by_key) == ["Combat Stamp", "Skills Stamp", "Misc Stamp"]
        assert repo.require("Combat Stamp").descriptions == ["+{ Base Damage"]

    def test_an_unnamed_book_is_reported_not_numbered(self, build: BuildVersion) -> None:
        # A fourth list is stamps nobody has named. Inventing a name would file
        # them under something no lookup could ever match.
        version = build(StampDescriptions=[["a"], ["b"], ["c"], ["d"]])
        repo = StampDescriptionRepo.load(version)
        assert len(repo) == 3
        assert any("4 book" in warning for warning in version.warnings)


class TestFishingToolkit:
    def test_tackle_is_keyed_the_way_its_item_is_named(self, build: BuildVersion) -> None:
        version = build(
            FishToolkitInfo=[
                [["Fly", "2", "1", "0", "0", "0", "0", "0"]],
                [["Fishing_Twine", "0", "3", "0", "0", "0", "0", "0"]],
            ]
        )
        repo = FishingToolkitRepo.load(version)
        assert sorted(repo.by_key) == ["Line0", "Weight0"]
        assert repo.require("Weight0").name == "Fly"


class TestTrapBox:
    def test_the_flag_column_chooses_which_multiplier(self, build: BuildVersion) -> None:
        version = build(TrapBoxInfo=[[[1200, 1, 4, 0], [3600, 2, 5, 1]]])
        ladder: TrapBox = TrappingTrapBoxRepo.load(version).require("TrapBoxSet1")
        assert (ladder.times[0].exp_x, ladder.times[0].shiny_x) == (4, 0)
        assert (ladder.times[1].exp_x, ladder.times[1].shiny_x) == (0, 5)

    def test_a_third_kind_of_multiplier_is_reported(self, build: BuildVersion) -> None:
        # Without this the row would silently become two zeroes, which reads as
        # a setting that multiplies nothing.
        version = build(TrapBoxInfo=[[[1200, 1, 4, 2]]])
        assert TrappingTrapBoxRepo.load(version).require("TrapBoxSet1").times == []
        assert any("neither experience nor shiny" in w for w in version.warnings)


class TestRecipes:
    def test_a_recipe_expands_through_its_sub_recipes(self, build: BuildVersion) -> None:
        version = build(
            ItemToCraftNAME=[["CopperBar", "Helmet"]],
            ItemToCraftCostTYPE=[[[["Copper", "4"]], [["CopperBar", "2"]]]],
            ItemToCraftEXP=[[["1", "3"], ["2", "5"]]],
            **{"scripts__ItemDefinitions": {}},
        )
        repo = AnvilRecipeRepo.load(version)
        helmet = repo.require("Helmet")
        assert helmet.detailed_recipe is not None
        # One line for the bar, one indented line for the ore it is made of.
        assert [(s.indent, s.item, s.quantity) for s in helmet.detailed_recipe.steps] == [
            (0, "CopperBar", 2),
            (1, "Copper", 8),
        ]
        # Totals collapse to raw materials only.
        assert [(c.item, c.quantity) for c in helmet.detailed_recipe.totals] == [
            ("Copper", 8)
        ]

    def test_a_recipe_loop_is_reported_not_followed(self, build: BuildVersion) -> None:
        # Stopping on a recipe literally named "FillerMaterial" stops on a name
        # the game no longer ships, and a genuine loop then recurses until the
        # interpreter gives up.
        version = build(
            ItemToCraftNAME=[["A", "B"]],
            ItemToCraftCostTYPE=[[[["B", "1"]], [["A", "1"]]]],
            ItemToCraftEXP=[[["1", "1"], ["1", "1"]]],
            **{"scripts__ItemDefinitions": {}},
        )
        repo = AnvilRecipeRepo.load(version)
        assert repo.contains("A")
        assert any("Recipe loop" in warning for warning in version.warnings)

    def test_a_recipe_for_an_item_the_build_does_not_define_is_kept_and_marked(self, build: BuildVersion) -> None:
        names: list[list[str]] = [["Helmet"]]
        costs: list[list[list[list[str]]]] = [[[["Copper", "2"]]]]
        levels: list[list[list[str]]] = [[["1", "1"]]]
        undefined: dict[str, str] = {}
        version = build(ItemToCraftNAME=names, ItemToCraftCostTYPE=costs, ItemToCraftEXP=levels,
                        scripts__ItemDefinitions=undefined)
        assert AnvilRecipeRepo.load(version).require("Helmet").defined is False

    def test_a_self_made_ingredient_ends_the_totals(self, build: BuildVersion) -> None:
        # The 6 July 2025 build lists `FillerMaterial` as an ingredient of
        # itself. A recipe that uses it is not on the loop, so only a stop on
        # each part's own ancestry ends the totals.
        version = build(
            ItemToCraftNAME=[["FillerMaterial", "Helmet"]],
            ItemToCraftCostTYPE=[
                [[["FillerMaterial", "1"], ["Copper", "2"]], [["FillerMaterial", "3"]]]
            ],
            ItemToCraftEXP=[[["1", "1"], ["1", "1"]]],
            **{"scripts__ItemDefinitions": {}},
        )
        helmet = AnvilRecipeRepo.load(version).require("Helmet")
        assert helmet.detailed_recipe is not None
        assert sorted(
            (c.item, c.quantity) for c in helmet.detailed_recipe.totals
        ) == [("Copper", 6), ("FillerMaterial", 3)]


class TestCardDropChance:
    def make(self, build: BuildVersion, **extra: object) -> Version:
        base = {
            "CardStuff": [[["frogG", "A2", "5", "+{_Base_HP", "12"]]],
            "scripts__MonsterDefinitions": {},
            "MonsterDrops": {},
            "FishPools": {},
            "DungMobs": {},
        }
        version: Version = build(**{**base, **extra})
        return version

    def test_the_cards_own_monster_wins_over_a_better_dungeon(self, build: BuildVersion) -> None:
        # Neyeptune drops its card 1 in 10,000 overworld and 1 in 100 in the
        # Glacial Basement; the card's chance is the monster's own.
        version = self.make(
            build,
            MonsterDrops={"frogG": [["CardsA2", "0.003", "1", "N/A"]]},
            DungMobs={"frogG": [6, 0, 0.01, 0.0015, -1, 3, 0.1, 0.007]},
        )
        chance = CardDropChanceRepo.load(version).require("CardsA2")
        assert (chance.drop_chance, chance.source) == (0.003, "")

    def test_without_its_monster_the_best_other_source_is_named(self, build: BuildVersion) -> None:
        # A dungeon of 0 is no source, and the higher of the rest is kept with
        # the reference it came from.
        version = self.make(
            build,
            MonsterDrops={"frogBoss": [["CardsA2", "0.002", "1", "N/A"]]},
            DungMobs={"frogG": [6, 0, 0.01, 0.0015, -1, 3, 0.1, 0.004]},
        )
        chance = CardDropChanceRepo.load(version).require("CardsA2")
        assert (chance.drop_chance, chance.source, chance.source_kind) == (0.004, "frogG", "Dungeon")

    def test_a_card_pack_is_not_a_card(self, build: BuildVersion) -> None:
        # Testing the first four characters gives `CardPack6` -- a pack, not a
        # card -- a drop-chance row nothing ever looks up.
        version = self.make(
            build, MonsterDrops={"springEvent1": [["CardPack6", "1", "1", "N/A"]]}
        )
        assert not CardDropChanceRepo.load(version).contains("CardPack6")


def _monster(name: str, kind: str = "Monster") -> dict[str, object]:
    """The smallest registration `MonsterRepo` will accept, plus its `Type`.

    `Type` is the field this is here for: it is what says whether a card takes
    the monster's name or the name of what the node yields.
    """
    return {
        "Name": name,
        "AFKtype": "FIGHTING",
        "MonsterFace": 0,
        "MonsterOffsetX": 0,
        "MonsterOffsetY": 0,
        "HeightOfMonster": 0,
        "MonsterMoving": 0,
        "MovingFrame": 0,
        "DeathFrame": 0,
        "RespawnTime": 0,
        "MonsterHPTotal": 1,
        "Type": kind,
        "SpecialType": "_",
        "ExpGiven": 1,
        "ExpType": 0,
        "Defence": 0,
        "MoveSPEED": 1,
    }


def _item(display: str) -> dict[str, object]:
    """The smallest item entry `ItemDetailRepo` will accept."""
    return {
        "common": {
            "displayName": display,
            "sellPrice": "1",
            "typeGen": "bOre",
            "ID": "0",
            "Type": "ORE",
            "lvReqToCraft": "0",
        }
    }


class TestCards:
    def test_a_card_knows_its_set_and_place_in_it(self, build: BuildVersion) -> None:
        version = build(
            CardStuff=[
                [["mushG", "A0", "5", "+{_Base_HP", "12"]],
                [["jarSand", "B0", "5", "+{_Base_HP", "12"]],
            ],
            **{"scripts__MonsterDefinitions": {}},
        )
        repo = CardRepo.load(version)
        assert repo.require("A0").category == "Blunder Hills"
        assert repo.require("B0").category == world_names()[1]
        assert repo.require("B0").order == 1

    def test_a_resource_node_card_is_named_after_what_it_yields(
        self, build: BuildVersion
    ) -> None:
        """The enemies that are technically ore piles. The copper vein
        registers as a monster called `Copper` and its card is the `Copper Ore`
        card.

        The game says which is which in the registration's own `Type`, so this
        is a lookup rather than a preference. Asking the item table first got
        this right and the crystals wrong.
        """
        version = build(
            CardStuff=[[["Copper", "A0", "5", "+{_Base_HP", "12"]]],
            **{
                "scripts__MonsterDefinitions": {
                    "Copper": _monster("Copper", kind="Ore")
                },
                "scripts__ItemDefinitions": {"Copper": _item("Copper_Ore")},
            },
        )
        assert CardRepo.load(version).require("A0").display_name == "Copper Ore Card"

    def test_a_monster_that_shares_an_id_with_an_item_keeps_its_own_name(
        self, build: BuildVersion
    ) -> None:
        """`Crystal6` is `Crystal Cuttlefish` and also a shop item called
        `Gem to W7`, and the card is of the monster.

        Three crystals were published under a gemstone's name until this: a
        hand-written table covered `Crystal1`-`Crystal3` and went stale when
        `Crystal4`-`Crystal6` arrived. A table of exceptions cannot cover a
        collision the game keeps adding to; the `Type` field can.
        """
        version = build(
            CardStuff=[[["Crystal6", "A0", "5", "+{_Base_HP", "12"]]],
            **{
                "scripts__MonsterDefinitions": {
                    "Crystal6": _monster("Crystal_Cuttlefish", kind="Monster")
                },
                "scripts__ItemDefinitions": {"Crystal6": _item("Gem_to_W7")},
            },
        )
        name = CardRepo.load(version).require("A0").display_name
        assert name == "Crystal Cuttlefish Card"
