"""The Pet Mart's statistics: gaps only across recorded days."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.pet_mart.pet_mart_bundle_repo import PetMartBundleRepo
from idleonwikibot.repos.account.pet_mart.pet_mart_stat_repo import recorded_gaps
from idleonwikibot.subjects.account.pet_mart import BundleShown


def test_a_gap_counts_only_where_every_day_between_was_recorded() -> None:
    recorded = [1, 2, 3, 4, 5, 8, 9, 10]
    # 1 -> 4 is wholly recorded; 4 -> 9 spans days 6 and 7, nobody read them.
    assert recorded_gaps([1, 4, 9, 10], recorded) == [3, 1]


def test_one_appearance_has_no_gap() -> None:
    assert recorded_gaps([238], [238]) == []


def test_bundles_follow_the_servers_order(cut: Callable[..., Version]) -> None:
    source = Source.for_version(cut())
    bundles = source.repo(PetMartBundleRepo).as_list
    shown = [BundleShown.of(one, source) for one in bundles]
    # The server's order names 14 of the game's 18 bundles. Of the other four, Glowing Pack's pet is
    # released and is listed without an order; the other three pets are "Not officially in the game".
    assert [one.offered for one in bundles] == [*range(1, 15), None]
    assert shown[-1].bundle == "Glowing Pack"
    assert len({one.bundle for one in shown}) == 15
    first = bundles[0]
    assert (shown[0].bundle, shown[0].price, first.pet, first.gems, first.crystals) == (
        "Pirate Pack", 29.99, "Pirate Deckhand", 5500, 3100)
    jelly = next(at for at, one in enumerate(shown) if one.bundle == "Jelly Joy Pack")
    assert (bundles[jelly].gems, bundles[jelly].crystals, shown[jelly].price) == (2500, 800, 6.99)
