"""Module:Worlds/data.json: what the game places in each area, on build 1.22."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.general.maps.scene_monster_repo import SceneMonsterRepo
from idleonwikibot.subjects.general.maps import worlds


def _areas(version: Version) -> dict[str, list[dict[str, Any]]]:
    payload = worlds._payload(Source.for_version(version), version.version)
    return {one["name"]: one["features"] for one in payload["areas"]}


def _named(features: list[dict[str, Any]], kind: str) -> list[str]:
    return [one["name"] for one in features if one["kind"] == kind]


def test_the_page_is_listed_once() -> None:
    assert data_pages.declared().count(worlds.Worlds) == 1


def test_places_each_areas_things(cut: Callable[..., Version]) -> None:
    areas = _areas(cut())
    froggy = areas["Froggy Fields"]
    assert _named(froggy, "enemy") == ["Frog"]
    assert sorted(_named(froggy, "npc")) == ["Hamish", "Picnic Stowaway", "Rocklyte", "Typhoon"]
    # A mining map's enemy is its ore, which is the node row.
    assert _named(areas["Tunnels Entrance"], "enemy") == []
    assert _named(areas["Tunnels Entrance"], "node") == ["Copper"]
    # A boss fight's entry follows the earlier fights' difficulties.
    assert _named(areas["Efaunt's Tomb"], "boss") == ["Efaunt"]
    assert _named(areas["Emperor's Castle"], "boss") == ["Emperor"]


def test_reads_the_monsters_a_maps_code_spawns(cut: Callable[..., Version]) -> None:
    areas = _areas(cut())
    # Spawned in the map's own behaviour, and in a quest item's drop handler.
    assert _named(areas["Birch Enclave"], "miniboss") == ["Baba Yaga"]
    assert _named(areas["The Mimic Hole"], "miniboss") == ["Biggie Hours"]
    assert "Gloomie Mushroom" in _named(areas["The Hole"], "enemy")
    spawned = {(one.map, one.monster) for one in Source.for_version(cut()).repo(SceneMonsterRepo).as_list}
    assert (105, "mini3a") in spawned


def test_a_portal_leads_to_its_world_s_heading(cut: Callable[..., Version]) -> None:
    portals = [one for one in _areas(cut())["Blunder Hills"] if one["kind"] == "portal"]
    assert [(one["world"], one["section"]) for one in portals] == [("Yum-Yum Desert", "World 2 - Yum-Yum Desert")]


def test_a_feature_carries_the_wiki_s_picture_and_name_where_the_rule_names_another(cut: Callable[..., Version]) -> None:
    build = cut()
    areas = {one["name"]: one for one in worlds._payload(Source.for_version(build), build.version)["areas"]}
    marble = next(one for one in areas["Blunder Hills"]["features"] if one.get("name") == "Town Marble")
    assert (marble["file"], marble["link"]) == ("Town Marble.gif", "Statues")
    portal = next(one for one in areas["Blunder Hills"]["features"] if one["kind"] == "portal")
    assert portal["label"] == "Desert Portal"
    assert sum("file" in one or "noPicture" in one or "label" in one
               for area in areas.values() for one in area["features"]) == 48
