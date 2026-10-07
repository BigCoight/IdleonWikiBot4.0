"""Star Signs' constellations, Research's lenses, the character slots, Clamworks' per-level amounts and Spelunking's nodes, on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import expanded
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects import (
    skilling,
    star_signs,
)
from idleonwikibot.subjects.clamworks import Clamworks
from idleonwikibot.subjects.mechanics import Mechanics
from idleonwikibot.subjects.research import Research


def _page(builder: Callable[..., Any], version: Version) -> dict[str, Any]:
    result: dict[str, Any] = json.loads(builder(Source.for_version(version), "1.22").text)
    return result


def test_constellations(extracted: Callable[[str], Version]) -> None:
    stars = star_signs._payload(Source.for_version(extracted("1.22")))["constellations"]
    # The game's "Filler" constellations are placeholders, left out.
    assert not [one for one in stars if one["name"].startswith("Filler")]
    assert len(stars) > 40
    assert (stars[0]["name"], stars[0]["map"], stars[0]["points"]) == ("A1", "Blunder Hills", 3)


def test_lenses_and_slots(extracted: Callable[[str], Version]) -> None:
    page = json.loads(Research(Source.for_version(extracted("1.22")), "1.22").page().text)
    lenses = expanded(page["_tables"]["lenses"])
    assert [one["name"] for one in lenses] == ["Magnifying Glass", "Optical Monocle", "Kaleidoscope"]
    # The Kaleidoscope's { is the rule's base, 30%, with other systems' shares at none.
    assert [one["lens_fill"] for one in lenses] == [None, None, 30]
    rows = expanded(json.loads(Mechanics(Source.for_version(extracted("1.22")), "1.22").page().text)["_tables"]["slots"])
    assert [one["value"] for one in rows[0]["levels"][:11]] == [0, 8, 30, 70, 150, 300, 500, 750, 1100, 1500, 5000]


def test_clamworks_upgrades_carry_their_amount_per_level(extracted: Callable[[str], Version]) -> None:
    page = json.loads(Clamworks(Source.for_version(extracted("1.22")), "1.22").page().text)
    upgrades = expanded(page["_tables"]["upgrades"])
    assert all(one["per_level"]["kind"] == "add" for one in upgrades)


def test_cave_nodes_follow_the_same_harvest_rule(extracted: Callable[[str], Version]) -> None:
    caves = skilling._payload(Source.for_version(extracted("1.22")), "1.22")["nodes"]["Spelunking"]
    assert len(caves) == 6
    # The Fearful Tunnel's defence is 100: every hit at ten times it, two pages a hit at 160 times.
    assert (caves[0]["name"], caves[0]["everyHit"], caves[0]["twoItems"]) == ("Fearful Tunnel", 1000, 16000)
