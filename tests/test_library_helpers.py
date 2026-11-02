"""The library's small helpers every subject shares: numbers, words, a stored field, a scaling, a row's number."""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.cargo_fields import item_field, nested, nested_entries
from idleonwikibot.core.wiki.curves import scaling
from idleonwikibot.core.wiki.files import index_number
from idleonwikibot.core.wiki.numbers import chance_text, multiplier, signed_amounts
from idleonwikibot.core.wiki.readouts import group_label, says, without_phrases
from idleonwikibot.core.wiki.table_heads import first_row_values
from idleonwikibot.core.wiki.words import name_key
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.scaling import Scaling
from idleonwikibot.models._core.field_reads import is_items, is_list
from idleonwikibot.models._core.types import whole_or_float
from idleonwikibot.repos._core.row_paths import number_at
from idleonwikibot.views.plumbing.bonus_index.bonus_listing import WornAmount


def test_a_multiplier_is_written_as_the_game_writes_it() -> None:
    assert (multiplier(2), multiplier(1.3), multiplier(1.235), multiplier(2.5e6)) == ("2.00", "1.30", "1.24", "2.50M")


def test_a_chance_is_drawn_by_its_template_and_none_is_a_dash() -> None:
    assert chance_text(0.00025) == "{{Chancedisplay|0.00025}}"
    assert chance_text(1.5) == "{{Chancedisplay|1.5}}"
    assert chance_text(None) == chance_text(0) == "&mdash;"


def test_a_readout_of_the_save_is_split_off_and_a_phrase_cut_to_its_line_end() -> None:
    assert says("+{% Damage @ Total Bonus:+$ POW") == ("+{% Damage", "Total Bonus:+$ POW")
    assert without_phrases("Gain more @Total Bonus: {%@ Next line", ("Total Bonus",)) == "Gain more @ Next line"


def test_a_name_key_carries_no_apostrophe() -> None:
    assert name_key("King's Remedy") == "Kings Remedy"


def test_a_stored_field_is_a_number_or_its_text_and_nothing_where_empty() -> None:
    assert item_field("power", 0) == {"power": 0}
    assert item_field("rate", 2.0) == {"rate": 2}
    assert item_field("runtime", True) == {"runtime": 1}
    assert item_field("runtime", False) == item_field("note", "") == item_field("nested", [1]) == {}
    assert item_field("kind", "Hat") == {"kind": "Hat"}


def test_a_scaling_is_three_fields_or_three_blanks() -> None:
    assert scaling(Scaling(func="add", x1=2, x2=0)) == {"form": "add", "x1": 2, "x2": 0}
    assert scaling(None) == {"form": "", "x1": None, "x2": None}


class _Row(Model):
    index: int


def test_a_row_is_numbered_by_its_index() -> None:
    assert index_number(None, _Row(index=7)) == 7


def test_a_list_is_told_from_any_other_value() -> None:
    assert is_list([1, "a"]) and is_list([])
    assert not is_list((1,)) and not is_list("ab") and not is_list(None)


def test_a_list_or_a_tuple_is_told_from_any_other_value() -> None:
    assert is_items([1]) and is_items((1, "a")) and is_items(())
    assert not is_items("ab") and not is_items({"a": 1}) and not is_items(None)


def test_a_whole_number_is_an_int_and_any_other_stays_a_float() -> None:
    assert (whole_or_float(3.0), whole_or_float("2"), whole_or_float(2.5)) == (3, 2, 2.5)
    assert isinstance(whole_or_float(3.0), int)


def test_an_item_block_s_nested_objects_are_read_or_nothing() -> None:
    block: dict[str, Json] = {"stampData": {"scaling": {"x1": 2}}, "trapBox": {"times": [{"time": 1}, "odd", {"time": 2}]}, "bonus": 3}
    assert nested(block, "stampData") == {"scaling": {"x1": 2}}
    assert nested(block, "bonus") == nested(block, "missing") == {}
    assert nested_entries(nested(block, "trapBox"), "times") == [{"time": 1}, {"time": 2}]
    assert nested_entries(block, "bonus") == []


def test_a_table_value_is_the_first_rows_list_and_empty_without_rows() -> None:
    heads = first_row_values("heads")
    assert heads([{"heads": ["a", "b"]}, {"heads": ["c"]}]) == ["a", "b"]
    assert heads([]) == []


def test_a_number_in_a_row_is_read_and_anything_else_is_none() -> None:
    row: Json = {"specific": {"strength": 5, "name": "Hat", "worn": True}}
    assert number_at(row, "specific.strength") == 5
    assert number_at(row, "specific.name") is None
    assert number_at(row, "specific.worn") is None
    assert number_at(row, "specific.missing") is None


def test_amounts_are_signed_and_written_whole_where_whole() -> None:
    assert signed_amounts([WornAmount(label="STR", amount=5.0), WornAmount(label="AGI", amount=-1.5)]) == "+5 STR, -1.5 AGI"
    assert signed_amounts([]) == ""


def test_a_group_is_labelled_by_its_system_and_its_first_bonus_s_words_without_their_amount() -> None:
    assert group_label("Items", "+12% Drop Rate") == "Items: % Drop Rate"
    assert group_label("Items", "+5 STR, +1 AGI") == "Items: STR, +1 AGI"
    assert group_label("Stamps", "") == group_label("Stamps", "+3") == "Stamps"
