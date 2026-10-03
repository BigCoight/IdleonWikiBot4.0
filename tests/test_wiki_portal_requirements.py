"""Every area's targets and the kills its exits ask for, on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import portal_requirements
from idleonwikibot.repos.version import Version


def test_the_portal_requirements_page_is_listed_once() -> None:
    assert data_pages.BUILDERS.count(portal_requirements.portal_requirements_data) == 1


def test_blunder_hills_in_walking_order(extracted: Callable[[str], Version]) -> None:
    page = json.loads(portal_requirements.portal_requirements_data(Source.for_version(extracted("1.22")), "1.22").text)
    areas = {one["name"]: one for one in page["areas"]}
    fighting = [one["name"] for one in page["areas"] if one["world"] == "Blunder Hills" and one["kind"] == "FIGHTING"]
    # A side branch before the way on: Birch Enclave before Jungle Perimeter, The Roots before Hollowed Trunk.
    assert fighting[:9] == ["Spore Meadows", "Froggy Fields", "Valley Of The Beans", "Birch Enclave", "Jungle Perimeter",
                            "The Base Of The Bark", "The Roots", "Hollowed Trunk", "Where the Branches End"]
    # The way back (to Spore Meadows) is left out; the open side exit stays at 0.
    assert areas["Froggy Fields"]["exits"] == [{"to": "Valley Of The Beans", "kills": 25}, {"to": "Grandfrog's Backyard", "kills": 0}]
    # The requirement whose portal the scene does not make goes to the one exit without a portal.
    assert {"to": "The Base Of The Bark", "kills": 3000} in areas["Jungle Perimeter"]["exits"]
    # A mine lists its node and its side node.
    assert areas["Freefall Caverns"]["targets"] == ["Iron", "Gold"]
