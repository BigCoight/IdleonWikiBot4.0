"""The Pet Mart's statistics: gaps only across recorded days."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.account.pet_mart.pet_mart import PetMart, recorded_gaps


def test_a_gap_counts_only_where_every_day_between_was_recorded() -> None:
    recorded = [1, 2, 3, 4, 5, 8, 9, 10]
    # 1 -> 4 is wholly recorded; 4 -> 9 spans days 6 and 7, nobody read them.
    assert recorded_gaps([1, 4, 9, 10], recorded) == [3, 1]


def test_one_appearance_has_no_gap() -> None:
    assert recorded_gaps([238], [238]) == []


def test_bundles_follow_the_servers_order(cut: Callable[..., Version]) -> None:
    version = cut()
    rows = PetMart(Source.for_version(version), version.version).bundle_rows()
    # The server's order names 14 of the game's 18 bundles. Of the other four, Glowing Pack's pet is
    # released and is listed without an order; the other three pets are "Not officially in the game".
    assert [one["offered"] for one in rows] == [*range(1, 15), None]
    assert rows[-1]["bundle"] == "Glowing Pack"
    assert len({one["bundle"] for one in rows}) == 15
    assert rows[0] == {
        "bundle": "Pirate Pack", "pet": "Pirate Deckhand", "gems": 5500, "crystals": 3100,
        "price": 29.99, "offered": 1,
    }
    jelly = next(one for one in rows if one["bundle"] == "Jelly Joy Pack")
    assert (jelly["gems"], jelly["crystals"], jelly["price"]) == (2500, 800, 6.99)
