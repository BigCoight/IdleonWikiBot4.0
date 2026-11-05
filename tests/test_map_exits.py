"""Every map's exits, the kills each portal asks for and the animation it is drawn with."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.general.maps.map_exit_repo import MapExitRepo
from idleonwikibot.repos.general.maps.portal_animation_repo import PortalAnimationRepo


def test_froggy_fields_exits_and_its_one_gated_portal(cut_build: Version) -> None:
    exits = MapExitRepo.load(cut_build)
    froggy = [one for one in exits.as_list if one.map == 2]
    # Spore Meadows (back), Valley of the Beans (portal 0: 25 kills), Grandfrog's Backyard (open).
    assert [one.to_scene for one in froggy] == ["GrasslandsA", "GrasslandsC", "GrasslandsE"]
    assert [(one.portal_id, one.requirement) for one in froggy] == [(None, None), (0, 25), (None, None)]


def test_most_requirements_find_their_portal(cut_build: Version) -> None:
    gated = [one for one in MapExitRepo.load(cut_build).as_list if one.requirement is not None]
    assert len(gated) >= 120


def test_every_portal_is_drawn_with_an_animation(newest: Callable[[], Version]) -> None:
    build = newest()
    portals = {f"{one.map}:{one.exit}" for one in MapExitRepo.load(build).as_list if one.portal is not None}
    drawn = PortalAnimationRepo.load(build)
    assert portals
    assert portals == set(drawn.by_key)
    # Each world's portals have their own look, and a town's portals into its neighbours take theirs.
    assert len({one.picked for one in drawn.as_list}) > 1
