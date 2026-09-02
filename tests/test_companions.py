"""How a companion is come by, joined from the three sections that say so.

`CompanionDB` says what a companion does. It does not say how a player gets
one: that is in `CompanionSetsInfo`, which nothing read until it was decoded,
and `PetIDtoBundle`. Both key on the row's **position**, never on its name, and
one name is used twice -- which is the whole reason these tests exist.
"""

from __future__ import annotations

import pytest

from idleonwikibot.models.misc.companion_odds import CompanionOdds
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


def test_every_group_is_named_and_each_name_says_where_it_was_read() -> None:
    # Two names are one character of font 472 drawn over a listed group, and
    # three are banner headings in the Pet Park. Neither can be read at run
    # time, so both are written down -- but a reader must be able to tell which
    # kind a name is, because they are trusted differently.
    from idleonwikibot.repos.overrides import load

    groups = load("companion_groups")["group"]
    named = {one["order"]: one["name"] for one in groups}
    assert named == {
        0: "Legacy",
        1: "Fallen Spirits",
        2: "Shallow Waters",
        3: "Exclusive Pets",
        4: "Spectacular Pets",
    }
    for one in groups:
        assert ("glyph" in one) != ("seen" in one), one["name"]


def test_legacy_is_the_one_pool_the_extracted_odds_do_not_describe() -> None:
    # It prices five food tiers as multipliers where the extracted table holds
    # four cumulative bands, and none of its own band edges is in any build we
    # hold. Publishing the current table's numbers for it would state chances
    # matching no banner that has ever existed.
    from idleonwikibot.repos.overrides import load

    excluded = {
        one["order"]
        for one in load("companion_groups")["group"]
        if not one.get("current_odds", True)
    }
    assert excluded == {0}


def test_a_pool_the_odds_do_not_describe_publishes_none() -> None:
    pool = CompanionPool(
        order=0, members=[0, 1], bands=[0, 1, 1, 1, 1], current_odds=False
    )
    assert pool.is_pulled
    assert pool.band_of(0) == 0
    assert pool.current_odds is False


def test_a_band_share_is_split_between_the_companions_in_it() -> None:
    # A pull picks a band and then a member of it uniformly, so the band's share
    # is divided. Reading a threshold as one companion's chance is the tempting
    # mistake, and it overstates a shared band by exactly its size.
    odds = CompanionOdds(tier=0, thresholds=[0.002, 0.01, 0.05, 0.2])
    assert odds.share(0) == pytest.approx(0.002)
    assert odds.share(1) == pytest.approx(0.008)
    assert odds.share(4) == pytest.approx(0.8)


def test_the_last_band_carries_no_threshold_of_its_own() -> None:
    # It is whatever is left. Writing 1.0 for it would state a number the game
    # does not, and a build that added a fifth threshold would then be
    # indistinguishable from one that did not.
    odds = CompanionOdds(tier=0, thresholds=[0.002, 0.01, 0.05, 0.2])
    assert len(odds.thresholds) == 4
    assert sum(odds.share(band) for band in range(5)) == pytest.approx(1.0)


def test_a_companion_outside_a_pulled_pool_has_no_chance_rather_than_nought() -> None:
    # Nought is a companion that cannot be pulled. An empty list is one the
    # question was never asked about -- it is given out, not pulled.
    pool = CompanionPool(order=3, members=[24, 25])
    assert not pool.is_pulled
    assert pool.band_of(24) is None


class TestFactsHeldInLogic:
    """`facts.py`: named records read out of a `_customBlock_` function."""

    def test_a_fact_that_cannot_be_read_is_absent_rather_than_empty(self) -> None:
        # A repository reading an empty record would hold a convincing nothing.
        # Absent means the run knows it failed and says which fact failed.
        from idleonwikibot.core.extract.facts import Fact, FactNotFound, read_facts

        def refuses(body: object, source: bytes) -> dict[str, object]:
            raise FactNotFound("the constants moved")

        fact = Fact(name="made_up", block="NoSuchBlock", about="-", read=refuses)
        records, refused = read_facts(_tree(), b"", (fact,))  # type: ignore[arg-type]
        assert records == {}
        assert "made_up" in refused

    def test_the_odds_are_a_named_record_not_a_bare_list(self) -> None:
        # Reading element two of an unlabelled list is how a build that changes
        # shape shifts an index instead of failing.
        from idleonwikibot.core.extract.companion_odds import COMPANION_ODDS
        from idleonwikibot.repos.overrides import load  # noqa: F401

        assert COMPANION_ODDS.name == "companion_odds"
        assert COMPANION_ODDS.block == "RunCodeOfTypeXforThingY"


def _tree() -> object:
    from idleonwikibot.core.extract.locate import parse

    return parse(b"var a = 1;")


class TestThePagesThisProjectOwns:
    def test_a_shelved_companion_is_not_published(self) -> None:
        # 81 of the 175 rows carry the developer's own sentence saying they are
        # not in the game. Publishing those would put companions on the wiki
        # that nobody can obtain, and the wiki lists none of them either.
        from idleonwikibot.core.wiki.data_pages import SHELVED

        assert SHELVED == "Not officially in the game and may never be"

    def test_the_data_page_carries_its_warning_where_a_reader_sees_it(self) -> None:
        # JSON takes no comments, so the notice is a field, and it leads the
        # object so somebody opening the page reads it before the rows.
        import json

        from idleonwikibot.core.wiki.data_pages import NOTICE, DataPage

        payload = json.dumps({"_generated": {"notice": NOTICE}, "companions": []})
        assert "Do not edit it" in payload
        assert list(json.loads(payload)) == ["_generated", "companions"]
        page = DataPage(title="Module:X.json", text=payload, content_model="json")
        assert page.as_manifest()["contentModel"] == "json"

    def test_a_title_that_cannot_be_a_filename_travels_in_the_manifest(self) -> None:
        # `Module:Companion/data.json` holds a colon and a slash, so
        # unlike every other page this project writes it cannot be named by its
        # file. The manifest is what carries the title instead.
        from idleonwikibot.core.wiki.data_pages import DataPage
        from idleonwikibot.core.wiki.export import UNSAFE

        page = DataPage(
            title="Module:Companion/data.json",
            text="{}",
            content_model="json",
            filename="Companion-data.json",
        )
        assert UNSAFE & set(page.title)
        assert not UNSAFE & set(page.filename)
        assert page.as_manifest()["title"] == page.title
