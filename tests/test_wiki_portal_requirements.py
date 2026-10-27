"""Every area's targets and the kills its exits ask for, on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.general.maps import portal_requirements


def test_the_portal_requirements_page_is_listed_once() -> None:
    assert data_pages.declared().count(portal_requirements.PortalRequirements) == 1


def test_blunder_hills_in_walking_order(cut: Callable[..., Version]) -> None:
    walked = portal_requirements._walked(portal_requirements._areas(Source.for_version(cut(0))))
    areas = {one["name"]: one for one in walked}
    fighting = [one["name"] for one in walked if one["world"] == "Blunder Hills" and one["kind"] == "FIGHTING"]
    # A side branch before the way on: Birch Enclave before Jungle Perimeter, The Roots before Hollowed Trunk.
    assert fighting[:9] == ["Spore Meadows", "Froggy Fields", "Valley Of The Beans", "Birch Enclave", "Jungle Perimeter",
                            "The Base Of The Bark", "The Roots", "Hollowed Trunk", "Where the Branches End"]
    # The way back (to Spore Meadows) is left out; the open side exit stays at 0.
    assert areas["Froggy Fields"]["exits"] == [{"to": "Valley Of The Beans", "kills": 25}, {"to": "Grandfrog's Backyard", "kills": 0}]
    # The requirement whose portal the scene does not make goes to the one exit without a portal.
    assert {"to": "The Base Of The Bark", "kills": 3000} in areas["Jungle Perimeter"]["exits"]
    # A mine lists its node and its side node.
    assert areas["Freefall Caverns"]["targets"] == ["Iron", "Gold"]


def test_a_worlds_areas_are_the_pages_row_calls_monster_areas_first(cut: Callable[..., Version]) -> None:
    world = json.loads(portal_requirements.PortalRequirements(Source.for_version(build := cut(0)), build.version)
                       .page().text)["_tables"]["world"]
    # Module:PortalRequirements draws a section per kind, each row a {{PortalRequirementsTable/row}}.
    assert "kind" in world["fields"]
    kinds = [one["kind"] for one in world["rows"]]
    assert kinds.index("MINING") > max(at for at, kind in enumerate(kinds) if kind == "FIGHTING")
    # A skill's area names its skill, not a monster count; an exit to no area is NULL.
    mine = next(one for one in world["rows"] if one["kind"] == "MINING")
    assert (mine["skillname"], mine["mob_amount"]) == ("Mining", None)


def test_every_character_lock_is_on_its_areas_row(cut: Callable[..., Version]) -> None:
    from idleonwikibot.repos.general.maps.map_character_lock_repo import (
        MapCharacterLockRepo,
    )

    source = Source.for_version(cut(1))
    locks = {int(key): one.characters for key, one in source.repo(MapCharacterLockRepo).items()}
    rows = {row["map"]: row for row in portal_requirements.PortalRequirements(source, source.version.version).area_rows()}
    assert locks and all(rows[at]["characters"] == count for at, count in locks.items())
    assert all(row["characters"] is None for at, row in rows.items() if at not in locks)
    # A locked area with more than one way on names the one its lock holds.
    assert all(row["characters_to"] in row["leads"] for row in rows.values() if row["characters_to"])
