"""The three repositories over what the packaged containers hold."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.general.maps.map_layout_repo import MapLayoutRepo
from idleonwikibot.repos.plumbing.game_lists.behaviour_repo import BehaviourRepo
from idleonwikibot.repos.plumbing.game_lists.game_attribute_repo import GameAttributeRepo

MAP = {
    "id": 3,
    "name": "GrasslandaTown",
    "width": 960,
    "height": 544,
    "tileWidth": 32,
    "tileHeight": 32,
    "platformFromCode": 13,
    "layers": [
        {
            "id": 0,
            "name": "Drawing",
            "order": 2,
            "opacity": 100,
            "blendMode": "normal",
            "visible": True,
            "kind": "MbsInteractiveLayer",
        }
    ],
    "actors": [
        {
            "typeId": 53,
            "instanceId": 7,
            "name": "Scenery 7",
            "x": 155,
            "y": 42,
            "layerId": 0,
            "orderInLayer": 5,
            "angle": 0.0,
            "scaleX": 1.0,
            "scaleY": 1.0,
            "groupId": 2,
            "customized": False,
            "typeName": "Scenery",
            "spriteId": 54,
            "spriteName": "Scenery",
            "animationFromCode": ["StatueMan"],
        }
    ],
    "regions": [
        {
            "id": 0,
            "name": "Region 0",
            "x": 100,
            "y": 200,
            "shape": "MbsPolyRegion",
            "width": 88,
            "height": 120,
            "points": [[0.0, 120.0], [88.0, 120.0], [88.0, 0.0], [0.0, 0.0]],
        }
    ],
    "behaviours": [],
    "unmodelled": {},
}

BEHAVIOUR = {
    "id": 0,
    "name": "SceneEvents_0",
    "classname": "SceneEvents_0",
    "package": "scripts",
    "type": "scene",
    "actorId": 0,
    "sceneId": 0,
    "description": "Scene Specific Events",
    "drawOrder": 0,
    "design": True,
    "attachedEvent": True,
    "attributes": [
        {
            "id": 1,
            "fullName": "MonsterAlive",
            "name": "_MonsterAlive",
            "type": "list",
            "order": 0,
            "hidden": False,
            "description": "",
            "dropdown": "",
            "default": None,
        }
    ],
    "events": [
        {
            "id": 1,
            "name": "init",
            "displayName": "Created",
            "order": 3,
            "enabled": True,
            "repeats": True,
        }
    ],
    "blocks": [{"id": 2, "blockId": 40, "type": "action"}],
}

ATTRIBUTES: list[dict[str, Any]] = [
    {"key": "PlayerHP", "starts": 20.0},
    {"key": "DummyText2", "starts": "_"},
    {"key": "MonsterAlive", "starts": [0.0] * 56, "startingLength": 56},
    {"key": "ObolInventorySlotsOwned", "starts": [5.0, 4.0], "startingLength": 2},
    {
        "key": "DNSM",
        "starts": [{"__type__": "MbsMapElement", "key": "ExtraEff", "value": "1"}],
        "startingLength": 1,
    },
]


def written(root: Path, **sections: Any) -> Version:
    directory = root / "1.00"
    directory.mkdir(parents=True, exist_ok=True)
    for name, payload in sections.items():
        (directory / f"{name}.json").write_text(
            json.dumps(payload), encoding="utf-8"
        )
    return Version("1.00", root, strict=False)


@pytest.fixture
def maps(tmp_path: Path) -> MapLayoutRepo:
    version = written(tmp_path, _maps={"maps": [MAP], "problems": {}})
    found: MapLayoutRepo = Loader.for_version(version).get(MapLayoutRepo)
    return found


def test_a_map_is_keyed_by_the_name_the_game_calls_it(maps: MapLayoutRepo) -> None:
    assert maps.require("GrasslandaTown").id == 3


def test_the_ground_becomes_the_filename_the_game_draws(maps: MapLayoutRepo) -> None:
    # The section carries the number the map's code states; the picture is what
    # a reader of a changelog can look up.
    assert maps.require("GrasslandaTown").ground_from_code == "Plat13.png"


def test_a_map_whose_code_names_no_ground_says_so_rather_than_guessing(
    tmp_path: Path,
) -> None:
    without = dict(MAP, platformFromCode=None)
    version = written(tmp_path, _maps={"maps": [without], "problems": {}})
    found = Loader.for_version(version).get(MapLayoutRepo)
    assert found.require("GrasslandaTown").ground_from_code == ""


def test_a_region_keeps_its_size_and_not_its_corners(maps: MapLayoutRepo) -> None:
    # Thousands of polygon points across the maps, moving whenever a designer
    # nudges a corner. The count still moves when the shape does, so a reshape
    # is visible without burying every other change on the page.
    region = maps.require("GrasslandaTown").regions["Region 0"]
    assert (region.width, region.height, region.corners) == (88, 120, 4)


def test_what_a_map_holds_is_keyed_by_its_own_name(maps: MapLayoutRepo) -> None:
    # A comparison labels a keyed entry by its key and a listed one by its
    # position, so this is the difference between "Actors -> NPCs 18 -> X moved"
    # and "Actors [14] -> X moved", which says only that the fifteenth one did.
    found = maps.require("GrasslandaTown")
    assert list(found.actors) == ["Scenery 7"]
    assert list(found.regions) == ["Region 0"]
    assert list(found.layers) == ["Drawing"]


def test_two_things_on_a_map_with_one_name_is_reported(tmp_path: Path) -> None:
    # Keying loses the second silently, and for an actor that is a thing
    # standing on the map that the export does not mention.
    only = list(MAP["actors"])[0] if isinstance(MAP["actors"], list) else None
    twice = dict(MAP, actors=[only, only])
    version = written(tmp_path, _maps={"maps": [twice], "problems": {}})
    Loader.for_version(version).get(MapLayoutRepo)
    assert any("two actors called" in one for one in version.warnings)


def test_an_actor_carries_the_picture_its_code_names(maps: MapLayoutRepo) -> None:
    actor = maps.require("GrasslandaTown").actors["Scenery 7"]
    assert actor.animations == ["StatueMan"]
    # `typeId` is the actor type and `instanceId` the instance. Swapping them
    # gives a map full of types that do not exist and positions that all look
    # plausible.
    assert (actor.type_id, actor.instance) == (53, 7)


def test_a_map_that_would_not_decode_is_a_problem_and_not_an_absence(
    tmp_path: Path,
) -> None:
    # A map missing from the repository with nothing beside it reads as one the
    # game does not ship.
    version = written(
        tmp_path,
        _maps={"maps": [], "problems": {"assets/data/scene-9.mbs": "MbsError: x"}},
    )
    Loader.for_version(version).get(MapLayoutRepo)
    assert any("scene-9.mbs" in one for one in version.warnings)


def test_a_behaviour_keeps_the_ids_its_settings_are_numbered_by(
    tmp_path: Path,
) -> None:
    # The ids restart at 1 for the next script, and they are the only thing that
    # can put a name to a value a map carries.
    version = written(tmp_path, _behaviours=[BEHAVIOUR])
    found = Loader.for_version(version).get(BehaviourRepo).require("SceneEvents_0")
    assert list(found.settings) == ["MonsterAlive"]
    assert found.settings["MonsterAlive"].id == 1
    # The events stay a list: four handlers called `Created` on one script is
    # ordinary, and keying them would drop three of them.
    assert [one.display_name for one in found.events] == ["Created"]


@pytest.fixture
def attributes(tmp_path: Path) -> GameAttributeRepo:
    version = written(tmp_path, _gameattributes=ATTRIBUTES)
    found: GameAttributeRepo = Loader.for_version(version).get(GameAttributeRepo)
    return found


def test_a_number_and_a_text_are_kept_as_what_they_are(
    attributes: GameAttributeRepo,
) -> None:
    assert attributes.require("PlayerHP").starts_number == 20.0
    assert attributes.require("DummyText2").starts_text == "_"


def test_a_list_of_zeros_keeps_its_length_and_not_its_zeros(
    attributes: GameAttributeRepo,
) -> None:
    # 181 of the game's 192 list attributes start as a row of zeros. Writing
    # them out is five thousand zeros standing in front of the eleven that say
    # something.
    found = attributes.require("MonsterAlive")
    assert (found.kind, found.starting_length, found.values) == ("list", 56, [])


def test_a_list_that_starts_with_contents_keeps_them(
    attributes: GameAttributeRepo,
) -> None:
    found = attributes.require("ObolInventorySlotsOwned")
    assert found.values == ["5.0", "4.0"]


def test_a_map_shaped_attribute_keeps_its_pairs(
    attributes: GameAttributeRepo,
) -> None:
    found = attributes.require("DNSM")
    assert found.kind == "map"
    assert [(one.key, one.value) for one in found.entries] == [("ExtraEff", "1")]


def test_a_starting_length_is_not_read_as_an_extent(
    attributes: GameAttributeRepo,
) -> None:
    # `MonsterRespawnTime` starts twelve long and the game indexes slot 468 of
    # it. The field is named for what it is so that nothing downstream reads it
    # as how long the container is.
    assert "starting_length" in type(attributes.require("MonsterAlive")).model_fields
