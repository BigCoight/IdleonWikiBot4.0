"""Module:Worlds/data.json: what the game places in each area, on build 1.22."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.misc.scene_monster_repo import SceneMonsterRepo
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects import worlds


def _areas(version: Version) -> dict[str, list[dict[str, Any]]]:
    payload = worlds._payload(Source.for_version(version), "1.22")
    return {one["name"]: one["features"] for one in payload["areas"]}


def _named(features: list[dict[str, Any]], kind: str) -> list[str]:
    return [one["name"] for one in features if one["kind"] == kind]


def test_the_page_is_listed_once() -> None:
    assert data_pages.declared().count(worlds.Worlds) == 1


def test_build_122_places_each_areas_things(extracted: Callable[[str], Version]) -> None:
    areas = _areas(extracted("1.22"))
    froggy = areas["Froggy Fields"]
    assert _named(froggy, "enemy") == ["Frog"]
    assert sorted(_named(froggy, "npc")) == ["Hamish", "Picnic Stowaway", "Rocklyte", "Typhoon"]
    # A mining map's enemy is its ore, which is the node row.
    assert _named(areas["Tunnels Entrance"], "enemy") == []
    assert _named(areas["Tunnels Entrance"], "node") == ["Copper"]
    # A boss fight's entry follows the earlier fights' difficulties.
    assert _named(areas["Efaunt's Tomb"], "boss") == ["Efaunt"]
    assert _named(areas["Emperor's Castle"], "boss") == ["Emperor"]


def test_build_122_reads_the_monsters_a_maps_code_spawns(extracted: Callable[[str], Version]) -> None:
    areas = _areas(extracted("1.22"))
    # Spawned in the map's own behaviour, and in a quest item's drop handler.
    assert _named(areas["Birch Enclave"], "miniboss") == ["Baba Yaga"]
    assert _named(areas["The Mimic Hole"], "miniboss") == ["Biggie Hours"]
    assert "Gloomie Mushroom" in _named(areas["The Hole"], "enemy")
    spawned = {(one.map, one.monster) for one in Source.for_version(extracted("1.22")).repo(SceneMonsterRepo).as_list}
    assert (105, "mini3a") in spawned


def test_build_122_draws_pictures_the_code_makes(extracted: Callable[[str], Version]) -> None:
    areas = _areas(extracted("1.22"))
    sprites = [one["sprite"] for one in areas["Deepwater Docks"] if one["kind"] == "sprite"]
    assert {"Raft", "IslandBoard"} <= set(sprites)
    portals = [one["world"] for one in areas["Blunder Hills"] if one["kind"] == "portal"]
    assert portals == ["Yum-Yum Desert"]


def test_a_feature_carries_the_wiki_s_picture_where_the_rule_names_another(extracted: Callable[[str], Version]) -> None:
    areas = {one["name"]: one for one in worlds._payload(Source.for_version(extracted("1.22")), "1.22")["areas"]}
    furnace = next(one for one in areas["Blunder Hills"]["features"] if one.get("sprite") == "Furnace")
    assert (furnace["file"], furnace["link"]) == ("Forge.gif", "Forging")
    assert sum("file" in one or "noPicture" in one for area in areas.values() for one in area["features"]) == 130
