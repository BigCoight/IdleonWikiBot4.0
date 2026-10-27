"""Which dungeon a kill is in, and what it drops there, read from the kill function."""

from __future__ import annotations

from types import SimpleNamespace
from typing import Any

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.dungeons.dungeon_kills import read_dungeon_kills
from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models.item.item_source import ItemSource
from idleonwikibot.repos.item.sources.drops import dungeon_kills

#: The kill function's shapes: a folded condition ending in the dungeon test,
#: a conditional chain, and a drop every dungeon makes.
CODE = b"""
var k = {};
k._customBlock_dungeonKill = function (e) {
    p._customBlock_DropSomething("DungCredits1", 1);
    if (a = 1, 1 == p._customBlock_Dungon()) {
        if ("frogG" == e._MonsterType) p._customBlock_DropSomething("DungeonA1", 1);
    } else
        3 == p._customBlock_Dungon() ? ("flake" == e._MonsterType || "iceBossZ" == e._MonsterType) && p._customBlock_DropSomething("Dung3Ice", 1)
        : 2 == p._customBlock_Dungon() && ("snakeZ" == e._MonsterType && p._customBlock_DropSomething("Quest55", 1));
};
"""


def test_each_dungeon_is_the_monsters_and_drops_its_branch_holds() -> None:
    # A drop outside every dungeon test belongs to all three; filing it under
    # one would say the other two never give it.
    got = read_dungeon_kills(parse(CODE).root_node, CODE)
    assert got == {
        "dungeons": [
            {"dungeon": 1, "monsters": ["frogG"], "items": ["DungeonA1"]},
            {"dungeon": 2, "monsters": ["snakeZ"], "items": ["Quest55"]},
            {"dungeon": 3, "monsters": ["flake", "iceBossZ"], "items": ["Dung3Ice"]},
        ]
    }


class _Found(dict[str, list[ItemSource]]):
    def __missing__(self, key: str) -> list[ItemSource]:
        self[key] = []
        return self[key]


class _Rows:
    def __init__(self, rows: dict[str, Any]) -> None:
        self._rows = rows

    @property
    def as_list(self) -> list[Any]:
        return list(self._rows.values())

    def items(self) -> list[tuple[str, Any]]:
        return list(self._rows.items())


def test_a_dungeon_monsters_card_and_its_harder_variants_fall_in_its_dungeon() -> None:
    # `frogGR2` is Grandfrogger on a harder run; its card is the same dungeon's.
    # A prefix match would also take `frogGG`, which is another monster.
    kills = _Rows({"1": SimpleNamespace(dungeon=1, monsters=["frogGR"], items=["DungeonA1"])})
    cards = _Rows({
        "X3": SimpleNamespace(monster="frogGR"),
        "X4": SimpleNamespace(monster="frogGR2"),
        "X22": SimpleNamespace(monster="frogGG"),
    })
    found = _Found()
    dungeon_kills(kills, cards, found)  # type: ignore[arg-type]
    assert sorted(found) == ["CardsX3", "CardsX4", "DungeonA1"]
    assert {(one.kind, one.reference) for sources in found.values() for one in sources} == {
        (SourceKind.Dungeon, "Dungeon1")
    }


def test_a_cards_dungeon_row_carries_the_dungeons_card_chance() -> None:
    kills = SimpleNamespace(as_list=[SimpleNamespace(dungeon=3, monsters=["eye"], items=[])])
    cards = SimpleNamespace(items=lambda: {"E11": SimpleNamespace(monster="eye")}.items())
    found = _Found()
    dungeon_kills(kills, cards, found, {"CardsE11": 0.01})  # type: ignore[arg-type]
    assert [(one.kind, one.reference, one.chance) for one in found["CardsE11"]] == [
        (SourceKind.Dungeon, "Dungeon3", 0.01)
    ]

