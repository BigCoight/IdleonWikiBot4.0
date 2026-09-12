"""The item article builder, and the guards that decide what it refuses.

The migration rewrites articles people wrote, so the tests that matter are the
ones about what it must not lose.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import item_page


class TestWhatItLeavesAlone:
    def test_a_redirect_is_not_an_item_page(self):
        built = item_page.build("#REDIRECT [[Copper Ore]]")
        assert not built.written
        assert "redirect" in built.note

    def test_a_page_whose_item_the_game_dropped_keeps_what_it_has(self):
        built = item_page.build("{{InfoItem|type=Storage}}", has_item=False)
        assert not built.written
        assert "no item is called this" in built.note


class TestWhatItKeeps:
    def test_notes_go_across_verbatim(self):
        said = "Drops from the [[Picnic Stowaway]] once a day."
        built = item_page.build("{{InfoItem|type=Quest Item|notes=" + said + "}}")
        assert said in built.text

    def test_a_datarow_in_notes_survives(self):
        call = "{{Sources/datarow|source=Copper Vein|blurb=mined}}"
        built = item_page.build("{{InfoItem|type=Ore|notes=" + call + "}}")
        assert built.text.count(item_page.DATAROW) == 1
        assert not item_page.kept("{{InfoItem|notes=" + call + "}}", built.text)

    def test_prose_the_blocks_cannot_draw_is_appended(self):
        page = "{{InfoItem|type=Ore}}\n{{detdrops/head}}\n|}\n\n== Trivia ==\nIt is orange."
        built = item_page.build(page)
        assert "== Trivia ==" in built.text
        assert "It is orange." in built.text
        assert "residue carried" in built.note

    def test_a_block_it_regenerates_is_not_kept_as_residue(self):
        page = "{{InfoItem|type=Ore}}\n{{Usedin}}"
        built = item_page.build(page)
        assert built.text.count("{{Usedin}}") == 0


class TestEveryInfoboxBecomesTheNewOne:
    def test_a_card_is_a_shape_the_new_box_draws(self):
        built = item_page.build("{{InfoCard|title=Fly Card|bonus=4}}")
        assert built.text.startswith("{{ItemInfobox}}")
        assert "InfoCard" not in built.text

    def test_a_stamp_is_too(self):
        built = item_page.build("{{InfoStamp|type=Combat Stamp|number=11}}")
        assert built.text.startswith("{{ItemInfobox}}")
        assert "InfoStamp" not in built.text

    def test_an_item_naming_itself_passes_the_name(self):
        built = item_page.build("{{InfoItem|type=Trophy}}", "Trophy4")
        assert "{{ItemInfobox|Trophy4}}" in built.text
        assert "{{ItemSources|Trophy4}}" in built.text


class TestBuildingTwiceGivesTheSamePage:
    def test_the_blocks_are_not_doubled(self):
        once = item_page.build("{{InfoItem|type=Ore}}").text
        twice = item_page.build(once).text
        assert twice == once
        assert once.count("{{ItemSources}}") == 1

    def test_notes_are_not_dropped_on_the_second_pass(self):
        said = "Only from the chest."
        once = item_page.build("{{InfoItem|notes=" + said + "}}").text
        twice = item_page.build(once).text
        assert said in twice
        assert twice == once

    def test_stable_says_so(self):
        assert item_page.stable("{{InfoItem|type=Ore}}")


class TestTheLossGuard:
    def test_a_lost_datarow_is_reported(self):
        before = "{{InfoItem|notes={{Sources/datarow|source=A}}}}"
        assert item_page.kept(before, "{{ItemInfobox}}")

    def test_lost_notes_are_reported(self):
        before = "{{InfoItem|notes=Something a person wrote}}"
        assert item_page.kept(before, "{{ItemInfobox}}")

    def test_nothing_lost_is_an_empty_answer(self):
        before = "{{InfoItem|type=Ore}}"
        assert item_page.kept(before, item_page.build(before).text) == []


class TestTheWrittenSourcesBlock:
    def test_it_sits_under_the_box_and_above_the_tables(self):
        block = "{{ItemWrittenSourceStore|Item=Gem|Source=Gem Shop|Link=Gem Shop}}"
        built = item_page.build("{{InfoItem|type=Gem}}", written=block)
        lines = built.text.splitlines()
        assert lines[0].startswith("{{ItemInfobox")
        assert lines[1] == block
        assert lines[2] == "{{ItemSources}}"

    def test_the_count_is_said(self):
        block = ("{{ItemWrittenSourceStore|Item=Gem|Source=A|Link=A}}\n"
                 "{{ItemWrittenSourceStore|Item=Gem|Source=B|Link=B}}")
        assert "2 written source(s)" in item_page.build("{{InfoItem}}", written=block).note

    def test_a_page_given_none_keeps_the_block_it_has(self):
        block = "{{ItemWrittenSourceStore|Item=Gem|Source=Gem Shop|Link=Gem Shop}}"
        once = item_page.build("{{InfoItem|type=Gem}}", written=block).text
        again = item_page.build(once).text
        assert block in again
        assert again.count(item_page.WRITTEN_SOURCE) == 1

    def test_building_twice_with_the_block_gives_the_same_page(self):
        block = "{{ItemWrittenSourceStore|Item=Gem|Source=Gem Shop|Link=Gem Shop}}"
        once = item_page.build("{{InfoItem|type=Gem}}", written=block).text
        assert item_page.build(once, written=block).text == once

    def test_a_replacement_block_replaces_the_old_one(self):
        first = "{{ItemWrittenSourceStore|Item=Gem|Source=Old|Link=Old}}"
        later = "{{ItemWrittenSourceStore|Item=Gem|Source=New|Link=New}}"
        once = item_page.build("{{InfoItem}}", written=first).text
        again = item_page.build(once, written=later).text
        assert later in again
        assert first not in again
