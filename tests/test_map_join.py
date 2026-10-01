"""A map is one row, joined from four tables that share an index and never say so.

What these defend is the join, not the reading. Each table on its own is simple;
what is easy to get wrong is that row *n* of one is the same map as row *n* of
another, and getting it wrong produces a full, plausible export in which every
map has somebody else's monster.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.repos.misc.map_repo import MapRepo
from idleonwikibot.repos.version import Version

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


def maps(build: BuildVersion, **extra: object) -> MapRepo:
    sections: dict[str, object] = {
        "MapName": ["GrasslandaTown", "GrasslandsA"],
        "MapDispName": ["Blunder_Hills", "Spore_Meadows"],
        "MapAFKtarget": ["Nothing", "mushG"],
        "MapDetails": [
            [[1, 0], [0, 100, 100], [562, 167, 0]],
            [[21], [15, 273, 143], [603, 190, 0]],
        ],
        "MapMainNPC": ["Scripticus", "Woodsman"],
        "MapAFKtargetSide": [["_"], ["OakTree"]],
        "SceneTransitions": [[[1, "GrasslandsA"]], [[0, "GrasslandaTown"]]],
        "SceneNPCnodes": [["Na"], ["Na"]],
    }
    repo: MapRepo = MapRepo.load(build(**{**sections, **extra}))
    return repo


def test_all_four_tables_land_on_one_map(build: BuildVersion) -> None:
    one = maps(build).require("GrasslandsA")
    assert one.name == "Spore Meadows"
    assert one.enemy == "mushG"
    assert one.portal_requirements == [21]
    assert one.max_on_screen == 15
    assert one.main_npc == "Woodsman"
    assert one.afk_target_side == "OakTree"
    assert [where.scene for where in one.transitions] == ["GrasslandaTown"]


def test_the_row_is_keyed_by_the_map_and_not_by_its_position(
    build: BuildVersion,
) -> None:
    # The whole point of the merge. Three repositories keyed these by index, so
    # a reader had to hold a fourth table to know which map `1` was.
    repo = maps(build)
    assert sorted(repo.by_key) == ["GrasslandaTown", "GrasslandsA"]
    assert repo.require("GrasslandsA").id == 1


def test_a_town_carries_no_monster_rather_than_the_game_s_word_for_none(
    build: BuildVersion,
) -> None:
    # `MapAFKtarget` says `Nothing` on a town. Publishing that puts the string
    # "Nothing" on a page where a monster's name goes.
    assert maps(build).require("GrasslandaTown").enemy == ""


def test_a_map_past_the_end_of_the_monster_table_is_reported(
    build: BuildVersion,
) -> None:
    # The tables are the same length on every build this reads, so one that is
    # not means the shared index this repository rests on has moved. Filling in
    # an empty monster silently would hide that.
    version = build(
        MapName=["GrasslandaTown", "GrasslandsA"],
        MapDispName=["Blunder_Hills", "Spore_Meadows"],
        MapAFKtarget=["Nothing"],
        MapDetails=[[[1, 0], [0, 100, 100], [0, 0, 0]]] * 2,
        MapMainNPC=["Scripticus", "Woodsman"],
        MapAFKtargetSide=[["_"], ["_"]],
        SceneTransitions=[[], []],
        SceneNPCnodes=[[], []],
    )
    MapRepo.load(version)
    assert any("MapAFKtarget holds 1 entries" in one for one in version.warnings)


def test_the_padding_slots_keep_their_place_and_stay_out_of_the_keyed_view(
    build: BuildVersion,
) -> None:
    # 161 of the game's 327 slots are padding named `Z`. Keyed they collide and
    # one real map arbitrarily wins; dropped from the ordered view, every later
    # map moves one place and the index every other table joins on is wrong.
    repo = maps(
        build,
        MapName=["GrasslandaTown", "Z", "GrasslandsA"],
        MapDispName=["Blunder_Hills", "Z", "Spore_Meadows"],
        MapAFKtarget=["Nothing", "Nothing", "mushG"],
        MapDetails=[[[1, 0], [0, 100, 100], [0, 0, 0]]] * 3,
        MapMainNPC=["Scripticus", "_", "Woodsman"],
        MapAFKtargetSide=[["_"], ["_"], ["OakTree"]],
        SceneTransitions=[[], [], []],
        SceneNPCnodes=[[], [], []],
    )
    assert "Z" not in repo.by_key
    assert len(repo.as_list) == 3
    assert repo.require("GrasslandsA").id == 2


def test_the_tables_it_joins_are_still_published_themselves() -> None:
    # The parent is added, never substituted. A reader holding a map's internal
    # name and wanting only its portal costs should not have to read a row
    # carrying nine other fields, and a consumer importing one of these by name
    # keeps working.
    from idleonwikibot.repos.enemy.map_scene_repo import MapSceneRepo
    from idleonwikibot.repos.misc.map_name_repo import MapNameRepo
    from idleonwikibot.repos.misc.map_portal_repo import MapPortalRepo

    # The scene join is optional: a build older than `MapMainNPC` has maps and
    # no scenes.
    joined = {*MapRepo.dependencies().values(), *MapRepo.optional_dependencies().values()}
    assert {MapNameRepo, MapPortalRepo, MapSceneRepo} <= joined
