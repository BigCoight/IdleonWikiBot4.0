"""How a companion is come by, joined from the three sections that say so.

`CompanionDB` says what a companion does. It does not say how a player gets
one: that is in `CompanionSetsInfo`, which nothing read until it was decoded,
and `PetIDtoBundle`. Both key on the row's **position**, never on its name, and
one name is used twice -- which is the whole reason these tests exist.
"""

from __future__ import annotations

from idleonwikibot.models.misc.companion_pool import CompanionPool


class TestAPoolKnowsItsBands:
    def test_a_pulled_pool_bands_its_members_rarest_first(self) -> None:
        # The five cut points are the five colours the wiki paints its table
        # in, and the rarest band is nought rather than one: a companion in no
        # band answers None, and `0 or None` would make the two the same.
        pool = CompanionPool(order=0, members=list(range(11)), bands=[0, 1, 3, 6, 10])
        assert pool.is_pulled
        assert pool.band_of(0) == 0
        assert pool.band_of(1) == 1
        assert [pool.band_of(one) for one in (2, 3)] == [2, 2]
        assert [pool.band_of(one) for one in (4, 5, 6)] == [3, 3, 3]
        assert [pool.band_of(one) for one in (7, 8, 9, 10)] == [4, 4, 4, 4]

    def test_a_listed_group_has_no_bands_and_says_so(self) -> None:
        # A list the game draws as its own section has no rarity at all, and
        # answering nought would read as "the rarest".
        pool = CompanionPool(order=3, members=[24, 25, 26])
        assert not pool.is_pulled
        assert pool.band_of(24) is None

    def test_a_member_of_another_pool_gets_no_band(self) -> None:
        pool = CompanionPool(order=0, members=[0, 1], bands=[0, 1, 1, 1, 1])
        assert pool.band_of(99) is None


def test_the_game_names_two_groups_and_draws_the_names_as_pictures() -> None:
    # The heading over each listed group is one character of font 472, so the
    # name cannot be read at run time and is written down. A name for a pulled
    # pool would be invented: the game draws those no heading at all.
    from idleonwikibot.repos.overrides import load

    named = {one["order"]: one["name"] for one in load("companion_odds")["group"]}
    assert named == {3: "Exclusive Pets", 4: "Spectacular Pets"}


def test_the_pull_thresholds_are_cumulative_and_rise() -> None:
    # A pull walks these and stops at the first it is under, so a set that did
    # not rise would make a band unreachable and no test of the odds would say
    # so -- the wrong companion would simply never appear.
    from idleonwikibot.repos.overrides import load

    tiers = load("companion_odds")["thresholds"]
    assert len(tiers) == 4
    for one in tiers:
        assert one == sorted(one), one
        assert 0 < one[0] and one[-1] < 1
    # Better food raises the chance of stopping early, which is what it is for.
    for at in range(len(tiers) - 1):
        assert tiers[at][0] < tiers[at + 1][0]
