"""The shared readers that replaced per-module copies, and the two review commands."""

from __future__ import annotations

import json
from pathlib import Path

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.code_reads import raises, text_or_blank
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.text import continued, distinct, mention
from idleonwikibot.core.tools.checks import output_compare, review_measure
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import (
    DisplayText,
    GameText,
    shipped,
    spaced,
    spaced_words,
)


def _expression(code: str) -> tuple[Node, bytes]:
    source = code.encode()
    statement = parse(source).root_node.named_children[0]
    return statement.named_children[0], source


def test_conjoined_splits_an_and_chain_out_of_its_parentheses() -> None:
    node, source = _expression("(a == 1 && (b > 2 && c)) && d;")
    assert [nodes.text(one, source) for one in nodes.conjoined(node)] == ["a == 1", "b > 2", "c", "d"]


def test_an_or_is_one_test() -> None:
    node, source = _expression("a || b;")
    assert [nodes.text(one, source) for one in nodes.conjoined(node)] == ["a || b"]


def test_text_or_blank_reads_a_node_and_nothing_for_none() -> None:
    node, source = _expression("x + 1;")
    assert text_or_blank(node, source) == "x + 1"
    assert text_or_blank(None, source) == ""


def test_raises_reads_each_account_slot_a_literal_raises() -> None:
    code = (
        'b.engine.getGameAttribute("OptionsListAccount")[121] = '
        'b.engine.getGameAttribute("OptionsListAccount")[121] + 2;'
    )
    source = code.encode()
    assert raises(parse(source).root_node, source) == {"121": 2}


def test_spaced_joined_reads_the_lines_as_one() -> None:
    assert spaced(GameText("Two_lines|of_text_")) == "Two lines|of text "
    assert spaced(GameText("Two_lines|of_text_"), joined=True) == "Two lines of text"


def test_spaced_words_splits_at_the_pipes_and_spaces_each_word() -> None:
    assert spaced_words(GameText("broken_homes|more_widows")) == ["broken homes", "more widows"]


def test_fields_of_lays_one_record_over_another_but_the_names_left_out() -> None:
    from idleonwikibot.models._core.field_reads import fields_of
    from idleonwikibot.models.world_1.statues.statue_flair import StatueFlairTier

    assert fields_of(StatueFlairTier(tier=1, cost=10, exp_multi=7), {"exp_multi"}) == {"tier": 1, "cost": 10}


def test_review_measure_groups_one_function_under_two_names(tmp_path: Path) -> None:
    body = "    total = 0\n    for one in items:\n        total += one\n    return total\n"
    (tmp_path / "a.py").write_text(f"def summed(items):\n    \"\"\"Doc.\"\"\"\n{body}", encoding="utf-8")
    (tmp_path / "b.py").write_text(f"def _added(items):\n{body}\n\ndef other(items):\n    return items\n",
                                   encoding="utf-8")
    groups = review_measure.repeated(tmp_path, shortest=3)
    assert [[one.name for one in copies] for copies in groups] == [["summed", "_added"]]


def test_compare_ignores_only_the_code_keys_of_the_reads(tmp_path: Path) -> None:
    before, after = tmp_path / "before", tmp_path / "after"
    for root, hashed in ((before, "aaa"), (after, "bbb")):
        (root / "wiki").mkdir(parents=True)
        (root / "repo").mkdir()
        reads = {"format": 1, "hashes": {"m": hashed}, "modules": {"p": hashed}, "pages": {"p": {"sections": []}}}
        (root / "wiki" / "_reads.json").write_text(json.dumps(reads), encoding="utf-8")
        (root / "wiki" / "A-data.json").write_text("{}", encoding="utf-8")
    assert not output_compare.compare(before, after)

    (after / "wiki" / "A-data.json").write_text('{"x": 1}', encoding="utf-8")
    (after / "repo" / "New.json").write_text("[]", encoding="utf-8")
    found = output_compare.compare(before, after)
    assert found.changed == ["wiki/A-data.json"]
    assert found.only_after == ["repo/New.json"]


def test_mention_reads_a_name_as_the_text_words_it() -> None:
    texts = ["Boosts your Minehead Currency gain", "Boosts your Jelly Operator Bloodcell gain by +{%!"]
    assert mention(texts, "Jelly Operation") == (1, "Jelly Operator")
    assert mention(texts, "Minehead") == (0, "Minehead")
    assert mention(texts, "Sushi Station") is None


def test_distinct_keeps_each_value_where_it_first_comes() -> None:
    assert distinct(["b", "a", "b", "c", "a"]) == ["b", "a", "c"]


def test_continued_joins_two_screen_lines_as_one_text() -> None:
    # A line broken on a word that carries on takes a space; one that ends a sentence a stop.
    assert continued("added to your...", "...Storage Chest.") == "added to your Storage Chest."
    assert continued("members or less...", "...Upgrading this") == "members or less. Upgrading this"
    assert continued("Done!...", "...Next") == "Done! Next"


class _Line(Model):
    text: DisplayText


def test_game_text_handed_to_another_field_keeps_its_shipped_form() -> None:
    # A row built from another row's fields reads its text again: the edge space a column
    # continues into the next with is the game's, and is kept.
    again = _Line(text=GameText("used_to_")).text
    assert shipped(again) == "used_to_"
    assert str(again) == "used to"
