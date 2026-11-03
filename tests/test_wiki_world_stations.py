"""The stations on the Worlds tables: what a player clicks on each map, named as the wiki names it."""

from __future__ import annotations

from idleonwikibot.core.text import words
from idleonwikibot.core.wiki.override_claims import world_name_claims
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.world_features import StationName
from idleonwikibot.models.general.maps.map_station import MapStation
from idleonwikibot.models.overrides.wiki.world_feature_names import (
    WorldFeatureNamesFile,
    WorldFeatureNamesStation,
)
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.general.maps.map_station_repo import MapStationRepo


def _named(source: Source, area: str, picture: str) -> StationName:
    station = next(one for one in source.repo(MapStationRepo).as_list if (one.area, one.picture) == (area, picture))
    return StationName.of(station, source)


def _name(entry: WorldFeatureNamesStation | None) -> str | None:
    return entry.name if entry is not None else None


def test_a_handler_s_name_reads_as_words() -> None:
    assert [words(one) for one in ("HatRack", "gamingPC", "LAB", "Research_Desk", "BlobGConvertT")] == [
        "Hat Rack", "gaming PC", "LAB", "Research Desk", "Blob G Convert T"]


def test_the_entry_giving_most_fields_names_a_station_an_area_s_own_first() -> None:
    names = WorldFeatureNamesFile(station=[
        WorldFeatureNamesStation(menu=1, menu2=4, name="Shop", elsewhere="the vendor row"),
        WorldFeatureNamesStation(area="Spirit Village", picture="W6shop", name="Jade Emporium"),
        WorldFeatureNamesStation(menu=1, menu2=6, handler="_event_Chest", name="Storage Chest"),
        WorldFeatureNamesStation(menu=1, menu2=6, name="Chest")])

    def station(area: str, picture: str, handler: str | None, menu: int, menu2: int) -> MapStation:
        return MapStation(map=0, area=area, picture=picture, handler=handler, menu=menu, menu2=menu2)

    assert _name(names.named(station("Spirit Village", "W6shop", "_event_Shop", 1, 4))) == "Jade Emporium"
    assert _name(names.named(station("Faraway Piers", "FishShoppe", "_event_Shop", 1, 4))) == "Shop"
    assert _name(names.named(station("Blunder Hills", "Chest", "_event_Chest", 1, 6))) == "Storage Chest"
    assert _name(names.named(station("Heaty Hole", "Chest", "_event_StorageCHEST", 1, 6))) == "Chest"
    assert names.named(station("Blunder Hills", "Chest", None, 0, 6)) is None


def test_a_station_takes_the_wiki_s_name_and_page_for_the_menu_it_opens(cut_source: Source) -> None:
    rack = _named(cut_source, "Frostbite Towndra", "Hatrack")
    assert (rack.name, rack.page, rack.unnamed) == ("Hat Rack", "Hat Rack", False)
    assert _named(cut_source, "Outer World Town", "Hatrack2").page == "Cape Vine"
    assert _named(cut_source, "Heaty Hole", "Chest").name == "Crypt of Snakenhotep"
    furnace = _named(cut_source, "Blunder Hills", "Furnace")
    assert (furnace.file, furnace.link) == ("Forge.gif", "Forging")


def test_a_station_the_wiki_has_no_name_for_is_named_by_its_click_and_marked(cut_source: Source) -> None:
    research = _named(cut_source, "Shimmerfin Grove", "Research_Desk")
    assert (research.name, research.unnamed) == ("Research Desk", True)


def test_a_shop_is_drawn_elsewhere_and_a_mouse_tested_picture_is_a_station(cut_source: Source) -> None:
    assert _named(cut_source, "Faraway Piers", "FishShoppe").elsewhere
    assert _named(cut_source, "Deepwater Docks", "Raft").name == "Island Expedition Raft"
    assert all(not one.picture.isdigit() for one in cut_source.repo(MapStationRepo).as_list)


def test_every_name_the_wiki_keeps_names_something_of_the_build(cut_build: Version) -> None:
    assert world_name_claims(cut_build) == []
