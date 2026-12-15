"""Tests for the ten repositories of the enemy group.

What they have in common is that the game does not state the thing the wiki
needs. A monster's drops are one section and a shared table's sources are the
same data read backwards; a map's world is arithmetic on its index; the drops
the engine splices in at run time are in no section at all. Each test below
pins one of those readings, and several pin the failure the reading avoids.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.models._core.drop_kind import DropKind
from idleonwikibot.models.enemies.drop import Drop
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.enemies.bosses.boss_detail_repo import BossDetailRepo
from idleonwikibot.repos.enemies.drop_table_repo import DropTableRepo
from idleonwikibot.repos.enemies.drop_table_source_repo import DropTableSourceRepo
from idleonwikibot.repos.enemies.enemy_nav_repo import EnemyNavRepo
from idleonwikibot.repos.enemies.monster_drop_repo import MonsterDropRepo
from idleonwikibot.repos.enemies.monster_map_repo import MonsterMapRepo
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo
from idleonwikibot.repos.general.maps.map_portal_repo import MapPortalRepo
from idleonwikibot.repos.items.det_drops_repo import DetDropsRepo
from idleonwikibot.repos.world_1.dungeons.dungeon_enemy_repo import DungeonEnemyRepo

BuildVersion = Callable[..., Version]

#: Amarok's fight and kill as `facts.enemies.bosses.boss_rules` records them: three
#: difficulties, each rolling its own list and splicing the crystal.
AMAROK_RULES = {
    "boss_rules": {
        "fights": [{"boss": 0, "map": 29, "health": {"kind": "row"}, "damage_row": 0, "difficulties": 3}],
        "emperor_hit": {"max_hp_divisor": 10, "cap": 9999999, "heal": 0.02},
        "minion_heal": {"monster": "w5b6", "map": 214, "boss": 4, "delay": 15000, "percent": [1.5, 2, 2]},
        "round_ends_on_map": 165,
        "kills": [{"monsters": ["wolfA", "wolfB", "wolfC"], "rolls": 3,
                   "splices": [{"item": "Crystal1", "quantity": 1}]}],
        "spawns": [],
    }
}


@pytest.fixture
def build(tmp_path: Path) -> BuildVersion:
    def make(**sections: object) -> Version:
        directory = tmp_path / "1.00"
        directory.mkdir(parents=True, exist_ok=True)
        for name, payload in sections.items():
            directory.joinpath(f"{name.replace('__', '.')}.json").write_text(
                json.dumps(payload), encoding="utf-8"
            )
        return Version("1.00", tmp_path)

    return make


def monster(name: str) -> dict[str, object]:
    """The smallest entry `MonsterRepo` will accept."""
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
        "Type": "MONSTER_TYPE",
        "SpecialType": "_",
        "ExpGiven": 1,
        "ExpType": 0,
        "Defence": 0,
        "MoveSPEED": 1,
    }


class TestDrop:
    def test_chance_comes_before_quantity(self) -> None:
        # The single easiest thing to get wrong here: the row reads
        # item, chance, quantity -- not item, quantity, chance, which is the
        # order the two fields are spoken in.
        drop = Drop.of(item="StampB3", chance="0.0012", quantity="1")
        assert (drop.chance, drop.quantity) == (0.0012, 1)

    @pytest.mark.parametrize(
        ("item", "kind"),
        [
            ("COIN", DropKind.Coin),
            ("SmithingRecipes4", DropKind.Recipe),
            ("TalentBook0", DropKind.Talent),
            ("CardsA1", DropKind.Card),
            ("DropTable14", DropKind.SubTable),
            ("SuperDropTable2", DropKind.SubTable),
            ("Copper", DropKind.Item),
        ],
    )
    def test_kind_is_read_from_the_item_name(self, item: str, kind: DropKind) -> None:
        assert Drop.of(item=item, chance=1, quantity=1).kind is kind

    def test_a_card_pack_is_not_a_card(self) -> None:
        # Testing the first four characters matches `CardPack6` too, and gives
        # a pack of cards a card's drop-chance row that nothing ever reads.
        assert Drop.of(item="CardPack6", chance=1, quantity=1).kind is DropKind.Item

    def test_the_games_n_a_becomes_no_quest(self) -> None:
        assert Drop.of(item="Copper", chance=1, quantity=1, quest_link="N/A").quest_link is None
        assert Drop.of(item="Quest24", chance=1, quantity=1, quest_link="Mutton4").quest_link == "Mutton4"


class TestDropTables:
    def test_a_short_row_is_reported_and_the_others_kept(
        self, build: BuildVersion
    ) -> None:
        # `DropTable9` on purpose: it takes no engine insert, so the table
        # holds exactly what the section gave it.
        version = build(
            DropTables={"DropTable9": [["COIN", "0", "1"], ["Copper", "1", "2", "N/A"]]}
        )
        table = DropTableRepo.load(version).require("DropTable9")
        assert [drop.item for drop in table.drops] == ["Copper"]
        assert any("DropTable9" in problem for problem in version.warnings)

    def test_an_obol_is_spliced_in_before_the_tables_own_link(
        self, build: BuildVersion
    ) -> None:
        # The engine splices at `length - 1`, and the last row of every one of
        # these tables is its link to a mega-rare table. Appending instead would
        # put the obol after that link, which is not where the game puts it and
        # not the order the wiki prints.
        version = build(
            DropTables={
                "DropTable1": [["COIN", "0", "1", "N/A"], ["SuperDropTable1", "0.004", "1", "N/A"]]
            }
        )
        table = DropTableRepo.load(version).require("DropTable1")
        assert [drop.item for drop in table.drops] == [
            "COIN",
            "ObolBronze0",
            "SuperDropTable1",
        ]

    def test_an_insert_naming_a_table_the_game_dropped_is_a_problem(
        self, build: BuildVersion
    ) -> None:
        # A patch removing a drop table would otherwise lose its obol silently.
        version = build(DropTables={"DropTable1": [["COIN", "0", "1", "N/A"]]})
        DropTableRepo.load(version)
        assert any("DropTable2" in problem for problem in version.warnings)


class TestEnemyTables:
    def test_a_guaranteed_splice_goes_to_the_front(self, build: BuildVersion) -> None:
        version = build(
            MonsterDrops={"wolfA": [["COIN", "0.5", "10", "N/A"]]}, _customblocks=AMAROK_RULES
        )
        table = MonsterDropRepo.load(version).require("wolfA")
        assert [drop.item for drop in table.drops] == ["Crystal1", "COIN"]

    def test_the_crystal_drops_at_every_difficulty(self, build: BuildVersion) -> None:
        # The engine picks the monster by difficulty first and splices
        # afterwards, so B and C drop it too; attaching it to `wolfA` alone
        # carries half the drops.
        version = build(
            MonsterDrops={
                "wolfA": [["COIN", "0.5", "10", "N/A"]],
                "wolfB": [["COIN", "0.5", "10", "N/A"]],
                "wolfC": [["COIN", "0.5", "10", "N/A"]],
            },
            _customblocks=AMAROK_RULES,
        )
        repo = MonsterDropRepo.load(version)
        assert all(repo.require(f"wolf{d}").drops[0].item == "Crystal1" for d in "ABC")

    def test_without_the_boss_rules_no_crystal_is_spliced(self, build: BuildVersion) -> None:
        version = build(MonsterDrops={"wolfA": [["COIN", "0.5", "10", "N/A"]]})
        table = MonsterDropRepo.load(version).require("wolfA")
        assert [drop.item for drop in table.drops] == ["COIN"]

    def test_a_gated_insert_keeps_its_condition(self, build: BuildVersion) -> None:
        version = build(MonsterDrops={"pincermin": [["COIN", "0.5", "10", "N/A"]]})
        drops = MonsterDropRepo.load(version).require("pincermin").drops
        recipe = next(d for d in drops if d.item == "SmithingRecipes4")
        assert recipe.quest_link == "(Enter World 4)"


class TestSubTables:
    def test_a_mega_rare_table_inherits_the_rare_tables_sources(
        self, build: BuildVersion
    ) -> None:
        # The whole reason this repository exists. A monster reaches
        # SuperDropTable1 only through DropTable1, and nothing in the game's
        # data says so: the two chances have to be multiplied.
        version = build(
            DropTables={
                "DropTable1": [["SuperDropTable1", "0.5", "2", "N/A"]],
                "SuperDropTable1": [["Copper", "1", "1", "N/A"]],
            },
            MonsterDrops={"mushG": [["DropTable1", "0.02", "3", "N/A"]]},
        )
        mega = DropTableSourceRepo.load(version).require("SuperDropTable1")
        # Chances multiply, and so do rolls: three rolls of DropTable1, each
        # reaching SuperDropTable1 twice, is six rolls of the mega-rare table.
        assert [(s.name, s.chance, s.rolls) for s in mega.sources] == [("mushG", 0.01, 6)]

    def test_a_rare_table_feeding_another_is_reported_not_guessed(
        self, build: BuildVersion
    ) -> None:
        # All 38 table-to-table links in 1.19 point at a mega-rare table, so
        # this shape does not occur -- and if the game ever adds it, carrying
        # the sources through could double-count a monster that also reaches
        # the second table directly. Saying so beats either silent answer.
        version = build(
            DropTables={
                "DropTable1": [["DropTable2", "0.5", "1", "N/A"]],
                "DropTable2": [["Copper", "1", "1", "N/A"]],
            },
            MonsterDrops={"mushG": [["DropTable1", "0.02", "1", "N/A"]]},
        )
        repo = DropTableSourceRepo.load(version)
        assert repo.get("DropTable2") is None
        assert any("mega-rare" in problem for problem in version.warnings)

    def test_a_chain_three_tables_long_is_reported_not_guessed(
        self, build: BuildVersion
    ) -> None:
        # Carrying sources through is one pass, so a mega-rare table feeding a
        # third would be carried or not depending on which table the section
        # listed first. No such link exists in 1.19 or 1.21; saying so beats an
        # answer that depends on the file's order.
        version = build(
            DropTables={
                "DropTable1": [["SuperDropTable1", "0.5", "1", "N/A"]],
                "SuperDropTable1": [["SuperDropTable2", "0.5", "1", "N/A"]],
                "SuperDropTable2": [["Copper", "1", "1", "N/A"]],
            },
            MonsterDrops={"mushG": [["DropTable1", "0.02", "1", "N/A"]]},
        )
        repo = DropTableSourceRepo.load(version)
        assert repo.get("SuperDropTable2") is None
        assert any("chain this long" in problem for problem in version.warnings)


class TestDetDrops:
    def test_a_table_drop_compounds_its_rolls_into_the_chance(
        self, build: BuildVersion
    ) -> None:
        # The monster's `3` is how many times it rolls DropTable1, which the
        # game spends as three tries at the table rather than three copies of
        # what falls out. So the quantity is the table's own two Copper, and the
        # chance is the odds of at least one hit in three tries at 50% --
        # 0.02 * (1 - 0.5**3) -- not 0.02 * 0.5.
        version = build(
            DropTables={"DropTable1": [["Copper", "0.5", "2", "N/A"]]},
            MonsterDrops={"mushG": [["DropTable1", "0.02", "3", "N/A"]]},
            **{"scripts__MonsterDefinitions": {"mushG": monster("Green_Mushroom")}},
        )
        sources = DetDropsRepo.load(version).require("Copper").sources
        assert [(s.source, s.chance, s.quantity, s.rolls) for s in sources] == [
            ("mushG", 0.0175, 2, 3)
        ]

    def test_an_ignored_enemy_is_never_a_source(self, build: BuildVersion) -> None:
        # `ForgeA` is furniture, not a monster a player farms. Without the
        # filter an item would list the forge among the things that drop it.
        version = build(
            DropTables={},
            MonsterDrops={"ForgeA": [["Copper", "1", "1", "N/A"]]},
            **{"scripts__MonsterDefinitions": {"ForgeA": monster("Forge")}},
        )
        assert DetDropsRepo.load(version).get("Copper") is None

    def test_a_source_the_monster_table_does_not_define_is_dropped(
        self, build: BuildVersion
    ) -> None:
        version = build(
            DropTables={},
            MonsterDrops={"ghostly": [["Copper", "1", "1", "N/A"]]},
            **{"scripts__MonsterDefinitions": {}},
        )
        assert DetDropsRepo.load(version).get("Copper") is None


class TestBossDetails:
    def test_one_row_becomes_one_entry_per_difficulty(self, build: BuildVersion) -> None:
        version = build(
            BossDetails=[[[1, 2, 3], [4, 5, 6], [7, 8, 9], [1, 2, 3], [10], [20], [30]]]
        )
        repo = BossDetailRepo.load(version)
        assert [key for key, _ in repo.items()] == ["wolfA", "wolfB", "wolfC"]
        assert (repo.require("wolfB").health, repo.require("wolfB").defence) == (2, 5)

    def test_an_unnamed_attack_keeps_its_damage(self, build: BuildVersion) -> None:
        # Keying attacks by a hand-written name and padding the unknowns with
        # the word "filler" makes the duplicates collide and discards 19 of the
        # game's 122 damage values -- `Boss4A` publishing two of its seven.
        version = build(
            BossDetails=[
                [[1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 1, 1], [1], [1], [1]],
                [[1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 1, 1], [1], [1], [1]],
                [[1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 1, 1], [1], [1], [1]],
                [
                    [1, 1, 1],
                    [1, 1, 1],
                    [1, 1, 1],
                    [1, 1, 1],
                    [11, 22, 33],
                    [1],
                    [1],
                ],
            ]
        )
        attacks = BossDetailRepo.load(version).require("Boss4A").attacks
        assert [(a.index, a.damage, a.name) for a in attacks] == [
            (0, 11, "Talk no Jutsu"),
            (1, 22, None),
            (2, 33, None),
        ]

    def test_a_row_with_too_few_lists_is_reported(self, build: BuildVersion) -> None:
        version = build(BossDetails=[[[1, 2, 3], [4, 5, 6]]])
        BossDetailRepo.load(version)
        assert any("wolf" in problem for problem in version.warnings)


class TestMaps:
    def test_the_games_padding_is_ordered_but_not_keyed(self, build: BuildVersion) -> None:
        # 161 of the 327 slots are named `Z`. Keyed, they would collide with
        # each other; dropped, every later index would shift, and the index is
        # what the other map tables join on.
        version = build(
            MapName=["GrasslandsA", "Z", "Z", "JungleZ"],
            MapDispName=["Spore_Meadows", "Z", "Z", "JungleZ"],
        )
        repo = MapNameRepo.load(version)
        assert len(repo) == 4
        assert sorted(repo.by_key) == ["GrasslandsA", "JungleZ"]
        assert repo.require("JungleZ").id == 3

    def test_two_sections_of_different_lengths_are_reported(
        self, build: BuildVersion
    ) -> None:
        version = build(MapName=["A", "B"], MapDispName=["Alpha"])
        MapNameRepo.load(version)
        assert any("MapDispName" in problem for problem in version.warnings)

    def test_a_single_portal_map_reads_like_a_multi_portal_one(
        self, build: BuildVersion
    ) -> None:
        # The extracted section is the real structure, so both shapes read the
        # same way. A parser that flattens them differently needs a comment
        # explaining itself.
        version = build(MapDetails=[[[21], [15, 273, 143], [603, 190, 0]], [[1, 0], [0, 100, 100], [562, 167, 0]]])
        repo = MapPortalRepo.load(version)
        assert repo.require("0").portal_requirements == [21]
        assert repo.require("1").portal_requirements == [1, 0]
        assert repo.require("1").max_on_screen == 0

    def test_a_maps_world_is_its_index_over_fifty(self, build: BuildVersion) -> None:
        version = build(
            MapAFKtarget=["mushG"] + ["Z"] * 49 + ["jarSand"],
            MapName=["GrasslandsA"] + ["Z"] * 49 + ["SandyPitsA"],
            MapDispName=["Spore_Meadows"] + ["Z"] * 49 + ["Jar_Bridge"],
            MapDetails=[[[1], [1], [0, 0, 0]]] * 51,
        )
        repo = MonsterMapRepo.load(version)
        assert repo.require("mushG").world == "Blunder Hills"
        assert repo.require("jarSand").world == "Yum-Yum Desert"

    def test_an_enemy_on_two_maps_is_not_a_duplicate_key(
        self, build: BuildVersion
    ) -> None:
        # 119 enemies live on 327 maps, so keying every row would report ~200
        # duplicates on a clean build and drown the problems that matter.
        version = build(
            MapAFKtarget=["mushG", "mushG"],
            MapName=["GrasslandsA", "GrasslandsB"],
            MapDispName=["Spore_Meadows", "Froggy_Fields"],
            MapDetails=[[[1], [1], [0, 0, 0]]] * 2,
        )
        repo = MonsterMapRepo.load(version)
        assert len(repo) == 2
        assert repo.require("mushG").map.name == "Spore Meadows"
        assert version.warnings == []


class TestDungeonEnemies:
    def test_a_monster_with_no_card_keeps_its_minus_one(
        self, build: BuildVersion
    ) -> None:
        # -1 is how the game says "this one has no card". Coercing it to 0 would
        # read as a card worth nothing, which is a different claim.
        version = build(DungMobs={"rockG": [20, 0, 0.01, 0.001, -1, 3, 0.1, 0.01]})
        assert DungeonEnemyRepo.load(version).require("rockG").card_value == -1

    def test_a_row_of_the_wrong_width_is_reported(self, build: BuildVersion) -> None:
        version = build(DungMobs={"rockG": [20, 0, 0.01]})
        DungeonEnemyRepo.load(version)
        assert any("rockG" in problem for problem in version.warnings)


class TestEnemyNav:
    def test_the_walk_follows_the_card_set(self, build: BuildVersion) -> None:
        version = build(
            CardStuff=[[["mushG", "A0", "5", "+{_HP", "12"], ["mushR", "A1", "5", "+{_HP", "12"]]],
            **{
                "scripts__MonsterDefinitions": {
                    "mushG": monster("Green_Mushroom"),
                    "mushR": monster("Red_Mushroom"),
                }
            },
        )
        repo = EnemyNavRepo.load(version)
        assert (repo.require("mushG").prev, repo.require("mushG").next) == (None, "mushR")
        assert (repo.require("mushR").prev, repo.require("mushR").next) == ("mushG", None)

    def test_the_walk_does_not_end_on_a_padding_card(self, build: BuildVersion) -> None:
        # Asking for the card at `order + 1` gets the set's padding, so six
        # monsters come out with `next` pointing at "Blank" -- a monster that
        # does not exist.
        version = build(
            CardStuff=[
                [
                    ["mushG", "A0", "5", "+{_HP", "12"],
                    ["Blank", "A0", "10", "+{%", "3"],
                ]
            ],
            **{"scripts__MonsterDefinitions": {"mushG": monster("Green_Mushroom")}},
        )
        assert EnemyNavRepo.load(version).require("mushG").next is None

    def test_a_crystal_has_no_crystal_of_its_own(self, build: BuildVersion) -> None:
        version = build(
            CardStuff=[[["mushG", "A0", "5", "+{_HP", "12"], ["Crystal0", "A11", "3", "+{%_EXP", "2"]]],
            **{"scripts__MonsterDefinitions": {"mushG": monster("Green_Mushroom"), "Crystal0": monster("Crystal_Carrot")}},
        )
        nav = EnemyNavRepo.load(version).require("Crystal0")
        assert nav.has_crystal is False
        assert nav.crystal_name == "Crystal0"

    def test_an_enemy_past_the_end_of_the_map_table_is_reported_not_raised(
        self, build: BuildVersion
    ) -> None:
        # `MapAFKtarget` outruns `MapName` on builds older than about 1.05, and
        # reaching past the end raised IndexError -- which ended an unattended
        # sweep of the depot's history on 2026-08-28 at its 28th build rather
        # than costing it one row. The world index a few lines above already
        # had this guard; the map index did not.
        version = build(
            MapAFKtarget=["mushG", "jarSand"],
            MapName=["GrasslandsA"],
            MapDispName=["Spore_Meadows"],
            MapDetails=[[[1], [1], [0, 0, 0]]],
        )
        repo = MonsterMapRepo.load(version)
        assert repo.require("mushG").map.name == "Spore Meadows"
        assert repo.get("jarSand") is None
        assert any("MapAFKtarget[1] has no map" in one for one in version.warnings)
