"""A row's lists drawn by their elements' names, and a change said once."""

from __future__ import annotations

import pytest

from idleonwikibot.core.diff.presentation.model_style import style_of_model
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.changelog_page.nested_fields import tidied, without_said
from idleonwikibot.core.wiki.history.shapes import Entry
from idleonwikibot.models._core.base import Model


class _Bonus(Model):
    name: str
    pages: int
    least: int

    class Meta:
        title = "name"
        follows = {"least": ("pages",)}


class _Chapter(Model):
    bonuses: list[_Bonus] = []
    steps: list[int] = []
    needs: list[str] = []

    class Meta:
        follows = {"steps": ("bonuses",)}


def _row(pages: int) -> Json:
    return {"bonuses": [{"name": "Luck", "pages": 1, "least": 1}, {"name": "Speed", "pages": pages, "least": pages}], "steps": [1, 2, pages]}


def _line(label: str, before: str, after: str) -> Entry:
    return {"label": label, "before": before, "after": after}


def _drawn(fields: list[Entry]) -> list[Entry]:
    return tidied(fields, style_of_model(_Chapter, "Chapter"), _row(9), _row(4), {})


def test_an_element_goes_by_its_name_and_its_change_is_said_once() -> None:
    inside: list[Json] = [_line("Least", "9", "4"), _line("Pages", "9", "4")]
    assert _drawn([{"label": "Bonuses 2", "inside": inside}, _line("Steps 2", "9", "4")]) == [
        {"label": "Speed", "inside": [_line("Pages", "9", "4")]}]


def test_a_following_field_that_differs_is_drawn() -> None:
    inside: list[Json] = [_line("Least", "0", "2"), _line("Pages", "9", "4")]
    assert _drawn([{"label": "Bonuses 2", "inside": inside}]) == [{"label": "Speed", "inside": inside}]


def test_plain_values_are_one_line_and_a_number_keeps_its_place() -> None:
    assert _drawn([_line("Needs 1", "2x Oak", "3x Oak"), _line("Needs 3", "1x Ash", "")]) == [
        _line("Needs", "2x Oak<br>1x Ash", "3x Oak")]
    assert _drawn([_line("Steps 3", "9", "4")]) == [_line("Steps, 3rd", "9", "4")]


def test_a_follower_of_no_field_is_refused() -> None:
    with pytest.raises(TypeError, match="pagse"):
        class Mistyped(Model):  # pyright: ignore[reportUnusedClass]
            pages: int

            class Meta:
                follows = {"pages": ("pagse",)}


def test_a_new_rows_list_is_not_drawn_where_each_of_its_numbers_is() -> None:
    said = {("", "{{Numdisplay|100}}"), ("", "{{Numdisplay|50000}}")}
    assert without_said({"label": "Thresholds", "after": "1) 100 · 2) 50000"}, said) is None
    assert without_said({"label": "Thresholds", "after": "1) 100 · 2) 7"}, said) is not None
