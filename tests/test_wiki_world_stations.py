"""The stations on the Worlds tables: what a player clicks on each map, named and pictured from the game."""

from __future__ import annotations

import hashlib
from pathlib import Path

from idleonwikibot.core.text import words
from idleonwikibot.core.wiki.asset_files import game_hashes
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.general.maps.map_station import MapStation
from idleonwikibot.repos.general.maps.map_station_repo import MapStationRepo


def _station(source: Source, area: str, picture: str) -> MapStation:
    return next(one for one in source.repo(MapStationRepo).as_list if (one.area, one.picture) == (area, picture))


def test_a_handler_s_name_reads_as_words() -> None:
    assert [words(one) for one in ("HatRack", "gamingPC", "LAB", "Research_Desk", "BlobGConvertT")] == [
        "Hat Rack", "gaming PC", "LAB", "Research Desk", "Blob G Convert T"]


def test_a_station_is_named_by_its_click(cut_source: Source) -> None:
    assert _station(cut_source, "Frostbite Towndra", "Hatrack").name == "Hat Rack"
    assert _station(cut_source, "Outer World Town", "Hatrack2").name == "Cape Vine"
    assert _station(cut_source, "Valley Of The Beans", "Ballio").name == "Hoops Shop"


def test_a_station_whose_click_holds_an_npc_is_that_npc_s(cut_source: Source) -> None:
    assert _station(cut_source, "Blunder Hills", "StatueMan").npc == "Town_Marble"
    assert _station(cut_source, "Blunder Hills", "Grasslands_Gary").npc == "Grasslands_Gary"
    assert _station(cut_source, "Blunder Hills", "AnvilG").npc is None


def test_a_mouse_tested_picture_is_a_station(cut_source: Source) -> None:
    assert _station(cut_source, "Deepwater Docks", "Raft").name == "Raft"
    assert all(not one.picture.isdigit() for one in cut_source.repo(MapStationRepo).as_list)


def test_scenery_animations_are_game_pictures_by_name(tmp_path: Path) -> None:
    images = tmp_path / "1.00" / "images"
    (images / "Scenery" / "Sprites" / "Scenery3").mkdir(parents=True)
    (images / "Scenery" / "Sprites" / "Scenery3" / "Hatrack.gif").write_bytes(b"rack")
    (images / "_index.json").write_text('{"written": {}}', encoding="utf-8")
    rack = hashlib.sha1(b"rack").hexdigest()
    assert game_hashes("1.00", tmp_path) == {"scenery/Hatrack": rack, "scenery/Scenery3/Hatrack": rack}
