"""Module:Worlds/data.json: what the game places in each area, on build 1.22."""

from __future__ import annotations

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.general.maps.area_feature import AreaFeature
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.general.maps.area_features.area_feature_repo import (
    AreaFeatureRepo,
)
from idleonwikibot.repos.general.maps.scene_monster_repo import SceneMonsterRepo
from idleonwikibot.subjects.general.maps import worlds


def _areas(version: Version) -> dict[str, list[AreaFeature]]:
    found: dict[str, list[AreaFeature]] = {}
    for one in Source.for_version(version).repo(AreaFeatureRepo).as_list:
        found.setdefault(str(one.area), []).append(one)
    return found


def _named(features: list[AreaFeature], kind: str) -> list[str]:
    return [str(one.name) for one in features if one.kind == kind]


def test_the_page_is_listed_once() -> None:
    assert data_pages.declared().count(worlds.Worlds) == 1


def test_places_each_areas_things(cut_build: Version) -> None:
    areas = _areas(cut_build)
    froggy = areas["Froggy Fields"]
    assert _named(froggy, "area") == ["Froggy Fields"]
    assert _named(froggy, "enemy") == ["Frog"]
    assert sorted(_named(froggy, "npc")) == ["Hamish", "Picnic Stowaway", "Rocklyte", "Typhoon"]
    # A mining map's enemy is its ore, which is the node row.
    assert _named(areas["Tunnels Entrance"], "enemy") == []
    assert _named(areas["Tunnels Entrance"], "node") == ["Copper"]
    # A boss fight's entry follows the earlier fights' difficulties.
    assert _named(areas["Efaunt's Tomb"], "boss") == ["Efaunt"]
    assert _named(areas["Emperor's Castle"], "boss") == ["Emperor"]


def test_reads_the_monsters_a_maps_code_spawns(cut_build: Version) -> None:
    areas = _areas(cut_build)
    # Spawned in the map's own behaviour, and in a quest item's drop handler.
    assert _named(areas["Birch Enclave"], "miniboss") == ["Baba Yaga"]
    assert _named(areas["The Mimic Hole"], "miniboss") == ["Biggie Hours"]
    assert "Gloomie Mushroom" in _named(areas["The Hole"], "enemy")
    # A monster of AFK type FISHING is a fishing spot, not an enemy.
    assert _named(areas["The Hole"], "fishing") == ["Trench Fish"]
    assert "Trench Fish" not in _named(areas["The Hole"], "enemy")
    spawned = {(one.map, one.monster) for one in Source.for_version(cut_build).repo(SceneMonsterRepo).as_list}
    assert (105, "mini3a") in spawned


def test_a_portal_leads_to_its_world_s_heading(cut_build: Version) -> None:
    source = Source.for_version(cut_build)
    portals = [one for one in _areas(cut_build)["Blunder Hills"] if one.kind == "portal"]
    shown = [worlds.WorldsFeature.of(one, source) for one in portals]
    assert [(str(one.name), drawn.leads_to) for one, drawn in zip(portals, shown, strict=True)] == [
        ("Yum-Yum Desert", "World 2 - Yum-Yum Desert")]
    assert {drawn.section for drawn in shown} == {"World 1 - Blunder Hills"}


def test_an_npc_row_carries_its_picture_s_name(cut_build: Version) -> None:
    marble = next(one for one in _areas(cut_build)["Blunder Hills"] if one.name == "Town Marble")
    assert marble.id == "Town_Marble"
