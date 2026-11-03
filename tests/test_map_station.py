"""MapStationRepo: what a player clicks on each map, and the menu it opens."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.general.maps.map_repo import MapRepo
from idleonwikibot.repos.general.maps.map_station_repo import MapStationRepo


def _stations(cut: Callable[[], Version]) -> dict[tuple[str, str], tuple[str | None, object, object]]:
    source = Source.for_version(cut())
    names = {int(one.id): str(one.name) for one in source.repo(MapRepo).as_list}
    return {(names[one.map], one.picture): (one.handler, one.menu, one.menu2)
            for one in source.repo(MapStationRepo).as_list}


def test_a_region_takes_the_actor_it_covers_and_the_menu_its_handler_opens(cut: Callable[[], Version]) -> None:
    stations = _stations(cut)
    assert stations[("Outer World Town", "Hatrack2")] == ("_event_CapeVine", 0, 110)
    assert stations[("Frostbite Towndra", "Hatrack")] == ("_event_HatRack", 0, 95)
    assert stations[("Blunder Hills", "Furnace")] == ("_event_Forge", 1, 1)


def test_a_picture_its_actor_type_clicks_is_a_station_without_a_region(cut: Callable[[], Version]) -> None:
    assert _stations(cut)[("YumYum Grotto", "Vote")] == (None, None, 66)


def test_every_station_opens_a_menu_or_is_clicked_by_its_actor_type(cut: Callable[[], Version]) -> None:
    for handler, menu, menu2 in _stations(cut).values():
        assert handler is None or menu is not None or menu2 is not None
