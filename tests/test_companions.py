"""How a companion is come by, joined from the three sections that say so.

`CompanionDB` says what a companion does. It does not say how a player gets
one: that is in `CompanionSetsInfo`, which nothing read until it was decoded,
and `PetIDtoBundle`. Both key on the row's **position**, never on its name, and
one name is used twice -- which is the whole reason these tests exist.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest
from pydantic import BaseModel
from tree_sitter import Node, Tree

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.data_page import DataPage
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.account.pets.companion_legacy_odds import CompanionLegacyOdds
from idleonwikibot.models.account.pets.companion_odds import CompanionOdds
from idleonwikibot.models.account.pets.companion_pool import CompanionPool
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.account.pets import companion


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
    from idleonwikibot.repos._core.overrides import load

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
        from idleonwikibot.core.extract.facts import Block, Fact, FactNotFound, read_facts
        from idleonwikibot.facts.account.pets.companion_odds import CompanionOddsRecord

        def refuses(body: Node, source: bytes) -> Json:
            raise FactNotFound("the constants moved")

        fact: Fact[BaseModel] = Fact(name="made_up", about="-", at=Block("NoSuchBlock"), read=refuses, gives=CompanionOddsRecord, place=Place("Rules"))
        records, refused = read_facts(_tree(), b"", (fact,))
        assert records == {}
        assert "made_up" in refused

    def test_the_odds_are_a_named_record_not_a_bare_list(self) -> None:
        # Reading element two of an unlabelled list is how a build that changes
        # shape shifts an index instead of failing.
        from idleonwikibot.core.extract.facts import Block
        from idleonwikibot.facts.account.pets.companion_odds import COMPANION_ODDS

        assert COMPANION_ODDS.name == "companion_odds"
        assert COMPANION_ODDS.at == Block("RunCodeOfTypeXforThingY")


def _tree() -> Tree:
    from idleonwikibot.core.extract.locate import parse

    return parse(b"var a = 1;")


class TestThePagesThisProjectOwns:
    def test_a_shelved_companion_is_not_published(self) -> None:
        # 81 of the 175 rows carry the developer's own sentence saying they are
        # not in the game. Publishing those would put companions on the wiki
        # that nobody can obtain, and the wiki lists none of them either.
        from idleonwikibot.models.account.pets.companion import SHELVED

        assert SHELVED == "Not officially in the game and may never be"

    def test_the_data_page_carries_its_warning_where_a_reader_sees_it(self) -> None:
        # JSON takes no comments, so the notice is a field, and it leads the
        # object so somebody opening the page reads it before the rows.
        import json

        from idleonwikibot.core.wiki.data_page import NOTICE, DataPage

        payload = json.dumps({"_generated": {"notice": NOTICE}, "companions": []})
        assert "Do not edit it" in payload
        assert list(json.loads(payload)) == ["_generated", "companions"]
        page = DataPage(title="Module:X.json", text=payload, content_model="json")
        assert page.as_manifest()["contentModel"] == "json"

    def test_a_title_that_cannot_be_a_filename_travels_in_the_manifest(self) -> None:
        # `Module:Companion/data.json` holds a colon and a slash, so
        # unlike every other page this project writes it cannot be named by its
        # file. The manifest is what carries the title instead.
        from idleonwikibot.core.wiki.data_page import DataPage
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


class TestAWeightedBanner:
    """Legacy, which the game prices per companion rather than per band."""

    # The game's own numbers, read off the syntax tree by
    # `facts.account.pets.companion_legacy_odds`. The weights are reciprocals: 350 is
    # "one in 350", and the screen divides.
    WEIGHTS = [350, 100, 40, 40, 9, 9, 9, 6.62, 6.62, 6.62, 6.62]
    MULTIPLIERS = [1, 1.25, 1.6, 2, 3]
    BANDS = [[0], [1], [2, 3], [4, 5, 6], [7, 8, 9, 10]]

    def odds(self) -> CompanionLegacyOdds:
        return CompanionLegacyOdds(
            weights=list(self.WEIGHTS), multipliers=list(self.MULTIPLIERS)
        )

    def test_a_weight_is_a_reciprocal(self) -> None:
        # 100/350 is King Doot's 0.28%. The percentage itself is in no file,
        # which is why searching the bundle for it finds nothing.
        table = self.odds().table(self.BANDS)
        assert table[0][0] == pytest.approx(100 / 350)

    def test_the_commons_reach_nought_at_the_last_tier(self) -> None:
        # Nothing says they do. The earlier bands fill the pool and the commons
        # are what is left, so "Tier 5 removes Legacy Commons" is arithmetic.
        table = self.odds().table(self.BANDS)
        assert table[7][4] == 0.0
        assert table[7][0] > 15

    def test_a_band_is_clipped_as_a_band_and_split_evenly(self) -> None:
        # Three companions share band 3. At the last tier their scaled share
        # overruns what is left, and they take the remainder between them --
        # 27.05 each rather than the 33.33 the multiplier alone would give.
        table = self.odds().table(self.BANDS)
        assert table[4][4] == pytest.approx(table[5][4]) == pytest.approx(table[6][4])
        assert table[4][4] < 100 / 9 * 3

    def test_a_pool_that_does_not_match_the_weights_is_priced_at_all(self) -> None:
        # A banner that changed size is a build to look at, not a pool to price
        # with numbers meant for a different one.
        assert self.odds().table([[0], [1]]) == []


class TestOnlyDataIsSent:
    """The bot may send its own JSON and nothing else."""

    def page(self, title: str, model: str = "json") -> DataPage:
        return DataPage(title=title, text="{}", content_model=model)

    def test_a_data_page_is_sent(self) -> None:
        from idleonwikibot.core.wiki.data_pages import only_data

        assert len(only_data([self.page("Module:Talent/data.json")])) == 1

    @pytest.mark.parametrize(
        "title,model",
        [
            # Presentation, all of it written once by a person and then theirs.
            ("Template:TalentStore", ""),
            ("Template:TalentTable/row", ""),
            ("Module:Talent", ""),
            ("Data:Talents", ""),
            ("Data:Talent Notes", ""),
            # The right name under the wrong model is still not a data page.
            ("Module:Talent/data.json", ""),
        ],
    )
    def test_everything_else_is_refused(self, title: str, model: str) -> None:
        # Refused rather than skipped: a page reaching this list is a change
        # somebody made on purpose, and dropping it quietly would hide the
        # decision instead of settling it.
        from idleonwikibot.core.wiki.data_pages import NotOurs, only_data

        with pytest.raises(NotOurs):
            only_data([self.page(title, model)])

    def test_one_bad_page_stops_the_whole_run(self) -> None:
        from idleonwikibot.core.wiki.data_pages import NotOurs, only_data

        with pytest.raises(NotOurs):
            only_data(
                [self.page("Module:Talent/data.json"), self.page("Module:Talent", "")]
            )


def _rows(version: Version) -> list[dict[str, Json]]:
    """The Companion page's rows."""
    tables = companion.Companion(Source.for_version(version), version.version).payload()["_tables"]
    assert isinstance(tables, dict)
    table = tables["companions"]
    assert isinstance(table, dict) and isinstance(table["rows"], list)
    return [one for one in table["rows"] if isinstance(one, dict)]


def test_a_repeated_name_publishes_the_later_row(cut: Callable[..., Version]) -> None:
    """`slimeB` is row 96, shelved, and row 160, Glunko The Massive: the later one is published."""
    rows = _rows(cut(0))
    glunko = [row for row in rows if row["internalName"] == "slimeB"]
    assert [(row["name"], row["order"]) for row in glunko] == [("Glunko The Massive", 160)]


def test_an_upgrade_that_repeats_the_effect_keeps_it(cut: Callable[..., Version]) -> None:
    rows = {str(one["name"]): one for one in _rows(cut(1))}
    # Sheepie sells an upgrade (1,500) whose text is its own again: both are the game's.
    sheepie = rows["Sheepie"]
    assert sheepie["effectUpgraded"] == sheepie["effect"] == "All big bubbles in Alchemy count as equipped"
    assert sheepie["upgradeCost"] == 1500
    # A companion with no upgrade for sale has none, not the word "None".
    assert rows["Abacus Frog"]["upgradeCost"] is not None
    assert [one for one in rows.values() if one["upgradeCost"] is None and one["effectUpgraded"] is not None] == []
