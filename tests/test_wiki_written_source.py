"""Transcribing hand-written sources onto the page of the item each is about."""

from __future__ import annotations

from idleonwikibot.core.wiki import written_source


def rows(*many):
    return written_source.from_table(list(many))


class TestReadingTheTable:
    def test_a_row_becomes_a_call_for_its_item(self):
        got = rows({"Item": "Gem", "Source": "Gem Shop", "Link": "Gem Shop"})
        assert got[0].item == "Gem"
        assert got[0].call() == (
            "{{ItemWrittenSourceStore|Item=Gem|Source=Gem Shop|Link=Gem Shop}}")

    def test_a_row_naming_no_item_is_not_a_source(self):
        assert rows({"Item": "", "Source": "Gem Shop"}) == []

    def test_a_row_from_a_call_somebody_got_wrong_is_dropped(self):
        assert rows({"Item": "{{{Item}}}", "Source": "x"}) == []
        assert rows({"Item": "Gem", "Source": "{{{Source}}}"}) == []

    def test_the_optional_parts_are_carried(self):
        got = rows({"Item": "Gem", "Source": "A", "Link": "B",
                    "SpecialText": "World 3", "Category": "Skilling",
                    "EventRules": "1"})
        call = got[0].call()
        assert "|SpecialText=World 3" in call
        assert "|Category=Skilling" in call
        assert "|EventRules=1" in call

    def test_the_words_the_wiki_stores_for_nothing_are_left_off(self):
        got = rows({"Item": "Gem", "Source": "A", "Link": "B",
                    "SpecialText": "None", "Category": "None", "EventRules": "0"})
        call = got[0].call()
        assert "SpecialText" not in call
        assert "Category" not in call
        assert "EventRules" not in call

    def test_an_escaped_name_comes_back_readable(self):
        got = rows({"Item": "Adam&#039;s Leaf", "Source": "A", "Link": "B"})
        assert got[0].item == "Adam's Leaf"


class TestTheOverride:
    def test_an_entry_becomes_a_call_per_item_it_names(self, monkeypatch):
        monkeypatch.setattr(
            "idleonwikibot.repos.overrides.load",
            lambda name: {"source": [
                {"items": ["CardsY1", "Nope"], "name": "Choco Box",
                 "page": "Choco Box"}]},
        )
        got = written_source.from_override({"CardsY1": "Valenslime Card"})
        assert len(got) == 1
        assert "|Item=Valenslime Card" in got[0].call()
        assert "|Source=Choco Box" in got[0].call()

    def test_an_entry_with_no_page_links_its_name(self, monkeypatch):
        monkeypatch.setattr(
            "idleonwikibot.repos.overrides.load",
            lambda name: {"source": [{"items": ["A"], "name": "Somewhere"}]},
        )
        got = written_source.from_override({"A": "Thing"})
        assert "|Link=Somewhere" in got[0].call()


class TestTheBlock:
    def test_one_line_per_source(self):
        said = written_source.block(rows(
            {"Item": "Gem", "Source": "A", "Link": "A"},
            {"Item": "Gem", "Source": "B", "Link": "B"}))
        assert len(said.splitlines()) == 2

    def test_the_same_source_recorded_twice_is_written_once(self):
        said = written_source.block(rows(
            {"Item": "Gem", "Source": "A", "Link": "A"},
            {"Item": "Gem", "Source": "A", "Link": "A"}))
        assert len(said.splitlines()) == 1

    def test_the_order_does_not_depend_on_the_order_read(self):
        one = written_source.block(rows(
            {"Item": "Gem", "Source": "B", "Link": "B"},
            {"Item": "Gem", "Source": "A", "Link": "A"}))
        two = written_source.block(rows(
            {"Item": "Gem", "Source": "A", "Link": "A"},
            {"Item": "Gem", "Source": "B", "Link": "B"}))
        assert one == two

    def test_no_rows_is_no_block(self):
        assert written_source.block([]) == ""


class TestAPipeInsideAValue:
    def test_a_link_naming_a_section_keeps_its_label(self):
        got = rows({"Item": "Gem", "Source": "4th Anniversary Event",
                    "Link": "Events/Anniversary|4th Anniversary Event"})
        call = got[0].call()
        assert "|Link=Events/Anniversary{{!}}4th Anniversary Event}}" in call
        # Three pipes, one starting each parameter, and none left loose in a
        # value to become a fourth.
        assert call.count("|") == 3

    def test_a_blurb_holding_a_pipe_is_escaped_too(self):
        got = rows({"Item": "Gem", "Source": "A", "Link": "B",
                    "SpecialText": "[[Arcade#Copper|Arcade]]"})
        assert "{{!}}Arcade]]" in got[0].call()
