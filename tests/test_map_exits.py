"""Every map's exits and the kills each portal asks for, on build 1.22."""

from __future__ import annotations

from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.general.maps.map_exit_repo import MapExitRepo


def test_froggy_fields_exits_and_its_one_gated_portal(cut_build: Version) -> None:
    exits = MapExitRepo.load(cut_build)
    froggy = [one for one in exits.as_list if one.map == 2]
    # Spore Meadows (back), Valley of the Beans (portal 0: 25 kills), Grandfrog's Backyard (open).
    assert [one.to_scene for one in froggy] == ["GrasslandsA", "GrasslandsC", "GrasslandsE"]
    assert [(one.portal_id, one.requirement) for one in froggy] == [(None, None), (0, 25), (None, None)]


def test_most_requirements_find_their_portal(cut_build: Version) -> None:
    gated = [one for one in MapExitRepo.load(cut_build).as_list if one.requirement is not None]
    assert len(gated) >= 120
