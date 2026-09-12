"""Transcribing a hub page's hand-written sources onto the item's own page."""

from __future__ import annotations

from idleonwikibot.core.wiki import written_source


class TestReadingTheHubPage:
    def test_a_page_with_none_records_none(self):
        assert written_source.written_on("Gem Shop", "Just prose.") == []

    def test_each_call_is_read_with_its_item(self):
        text = ("{{Sources/datarow|Item=Gem}}\n"
                "{{Sources/datarow|Item=Copper Ore|Source=Mining}}")
        rows = written_source.written_on("Gem Shop", text)
        assert [one.item for one in rows] == ["Gem", "Copper Ore"]
        assert rows[0].page == "Gem Shop"

    def test_a_call_naming_no_item_is_not_a_source(self):
        rows = written_source.written_on("Gem Shop", "{{Sources/datarow|Source=x}}")
        assert rows == []

    def test_a_call_holding_a_nested_template_is_read_whole(self):
        text = "{{Sources/datarow|Item=Gem|SpecialText={{Tooltip|a note}}}}"
        rows = written_source.written_on("Arcade", text)
        assert len(rows) == 1
        assert "Tooltip" in rows[0].values["SpecialText"]


class TestTheDefaultsThatWouldChangeMeaning:
    def test_a_bare_call_gains_the_hub_page_it_came_from(self):
        rows = written_source.written_on("Ancient Card Pack",
                                         "{{Sources/datarow|Item=Sandy Pot Card}}")
        call = rows[0].call()
        assert "|Source=Ancient Card Pack" in call
        assert "|Link=Ancient Card Pack" in call

    def test_a_call_that_says_them_keeps_what_it_says(self):
        text = "{{Sources/datarow|Item=Gem|Source=The Arcade|Link=Arcade#Copper}}"
        call = written_source.written_on("Gem Shop", text)[0].call()
        assert "|Source=The Arcade" in call
        assert "|Link=Arcade#Copper" in call
        assert "Gem Shop" not in call

    def test_only_the_missing_one_is_filled_in(self):
        text = "{{Sources/datarow|Item=Gem|Source=The Arcade}}"
        call = written_source.written_on("Arcade", text)[0].call()
        assert "|Source=The Arcade" in call
        assert "|Link=Arcade" in call


class TestTheBlockItWrites:
    def test_it_calls_the_new_template_not_the_old_one(self):
        rows = written_source.written_on("Gem Shop", "{{Sources/datarow|Item=Gem}}")
        said = written_source.block(rows)
        assert said.startswith("{{ItemWrittenSourceStore")
        assert "Sources/datarow" not in said

    def test_one_line_per_source(self):
        text = ("{{Sources/datarow|Item=Gem|Source=A}}"
                "{{Sources/datarow|Item=Gem|Source=B}}")
        said = written_source.block(written_source.written_on("Gem Shop", text))
        assert len(said.splitlines()) == 2

    def test_the_same_source_written_twice_is_kept_once(self):
        rows = (written_source.written_on("Gem Shop", "{{Sources/datarow|Item=Gem}}")
                + written_source.written_on("Gem Shop", "{{Sources/datarow|Item=Gem}}"))
        assert len(written_source.block(rows).splitlines()) == 1

    def test_the_optional_parts_are_carried(self):
        text = ("{{Sources/datarow|Item=Gem|Source=A|Link=B"
                "|SpecialText=World 3|Category=Skilling|EventRules=1}}")
        call = written_source.block(written_source.written_on("Gem Shop", text))
        assert "|SpecialText=World 3" in call
        assert "|Category=Skilling" in call
        assert "|EventRules=1" in call
