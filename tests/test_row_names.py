"""Rows of one stat sharing a name, told apart by their key or their own text."""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.core.wiki.row_names import own_words, told_apart

#: A system whose entry in bonus_systems.toml says apart_by_text.
BY_TEXT = "ResourceFundBonusLineRepo"


@dataclass(frozen=True)
class Bonus:
    repository: str
    key: str
    text: str


def test_a_row_s_own_words_leave_its_marks_out() -> None:
    assert own_words("+{%_Mining_Efficiency") == "+% Mining Efficiency"


def test_rows_of_a_system_told_apart_by_text_take_their_own_words() -> None:
    group = [Bonus(BY_TEXT, "0:1", "+{%_Mining_Efficiency"), Bonus(BY_TEXT, "0:2", "+}x_Mining_Efficiency")]
    assert list(told_apart(group).values()) == ["+% Mining Efficiency", "+x Mining Efficiency"]


def test_other_rows_and_rows_whose_words_match_keep_their_key() -> None:
    group = [Bonus("CardRepo", "1", "+{%_Damage"), Bonus(BY_TEXT, "4:0", "+{_Damage"), Bonus(BY_TEXT, "4:1", "+{_Damage")]
    assert list(told_apart(group).values()) == ["1", "4:0", "4:1"]
