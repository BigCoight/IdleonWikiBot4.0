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
