"""A patch as pages a person reads, one per repository and per logic function."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from idleonwikibot.diff import changelog, changelog_render
from idleonwikibot.diff.data import MISSING, diff_keyed
from idleonwikibot.diff.logic import diff_rules
from idleonwikibot.diff.presentation import (
    style_for,
    style_of_model,
    styles,
    title_of,
    words,
)
from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import DisplayText, Numeric

CARDS = "Cards/CardRepo"


def cards(rows: Mapping[str, Mapping[str, Any]]) -> dict[str, Any]:
    return {CARDS: rows}


# ----------------------------------------------------------------------
# naming, ordering, labelling


def test_a_row_is_named_and_still_identified() -> None:
    # `A0` is the Green Mushroom card. A reader needs the name to know whether
    # the change matters and the id to look it up, so the heading carries both.
    diff = diff_keyed(
        cards({"A0": {"displayName": "Green Mushroom Card", "x1": 5}}),
        cards({"A0": {"displayName": "Green Mushroom Card", "x1": 6}}),
    )
    page = changelog.data_pages(diff)[0]
    assert page.rows[0].heading == "Green Mushroom Card  (A0)"


def test_a_row_with_no_name_is_shown_under_its_id_alone() -> None:
    diff = diff_keyed(cards({"A0": {"x1": 5}}), cards({"A0": {"x1": 6}}))
    assert changelog.data_pages(diff)[0].rows[0].heading == "A0"


def test_rows_keep_the_games_order_and_not_the_alphabet() -> None:
    # Sorting keys puts `A0, A1, A10, A11, A2` in that order, which is nobody's
    # order. The export is already in the order the game keeps its rows.
    before = {key: {"x1": 1} for key in ("A0", "A1", "A2", "A10", "A11")}
    after = {key: {"x1": 2} for key in before}
    page = changelog.data_pages(diff_keyed(cards(before), cards(after)))[0]
    assert [row.key for row in page.rows] == ["A0", "A1", "A2", "A10", "A11"]


def test_a_field_is_labelled_the_way_the_model_names_it() -> None:
    # Sentence case, and the same either way the model spelled it. Title case
    # would put one field under two labels -- "Display Name" from the camelCase
    # alias and "Display name" from the snake_case field.
    assert words("display_name") == "Display name"
    assert words("displayName") == "Display name"
    assert words("costMult") == "Cost mult"
    # An acronym is left as the model wrote it.
    assert words("itemID") == "Item ID"


def test_a_placeholder_field_keeps_its_own_name() -> None:
    # `x1` says nobody knows what the column holds. "X 1" would make that
    # admission look like a name, which is decision 22's failure exactly.
    assert style_for("CardRepo").label("x1") == "x1"


def test_a_repository_is_titled_from_the_model_when_its_own_name_says_less() -> None:
    # `UpgradeRepo` under world7/spelunking is `SpelunkingUpgrade`, and
    # "Upgrade" as a page heading could be any of eleven repositories.
    assert title_of("UpgradeRepo", "SpelunkingUpgrade") == "Spelunking Upgrade"
    # But the repository wins where it is the more specific of the two: Orion's
    # and Poppy's repositories share one model and are not one page.
    assert title_of("OrionUpgradeRepo", "OwlUpgrade") == "Orion Upgrade"
    assert title_of("CardRepo", "Card") == "Card"


def test_a_repository_this_build_no_longer_has_is_still_readable() -> None:
    # An archive holds captures this build's models have moved past; that is
    # what an archive is for. A missing style falls back to the derivation
    # rather than raising.
    style = style_for("SomethingGoneRepo", "Misc")
    assert style.title == "Something Gone"
    assert style.label("someField") == "someField"


# ----------------------------------------------------------------------
# the declaration


class _Labelled(Model):
    name: DisplayText = column(0)
    cost: Numeric = column(1)
    internal: Numeric = column(2)

    class Meta:
        labels = {"cost": "Price"}
        hide = ("internal",)


def test_a_model_may_rename_a_field_and_leave_one_out() -> None:
    assert _Labelled.meta("labels") == {"cost": "Price"}
    assert _Labelled.meta("hide") == ("internal",)


def test_a_model_that_hides_a_field_hides_it_and_says_so() -> None:
    # 3.0's intToWiki filtered, so a field nobody had listed changing was
    # invisible. Here the declaration decides naming and order, never whether a
    # change is shown -- what it leaves out is counted in its place.
    style = style_of_model(_Labelled, "Labelled")
    assert style.hidden == frozenset({"internal"})
    assert style.label("cost") == "Price"

    diff = diff_keyed(
        cards({"A0": {"cost": 1, "internal": 1}}),
        cards({"A0": {"cost": 2, "internal": 2}}),
    )
    rows = changelog._row_lines(diff.touched[0], style)
    assert [one.label for one in rows[0].fields] == ["Price"]
    assert rows[0].hidden == 1


def test_nothing_is_hidden_unless_a_model_says_so() -> None:
    assert style_for("CardRepo").hidden == frozenset()
    assert all(not style.hidden for style in styles().values())


# ----------------------------------------------------------------------
# a row that says it changed must say what changed


def test_a_field_one_capture_does_not_have_is_reported_as_such() -> None:
    # Task 18 added `frames` to the asset model. Comparing a capture from
    # before it against one from after read `None != None` as equal, so 18,311
    # rows reported themselves changed with nothing underneath.
    diff = diff_keyed(
        cards({"A0": {"x1": 1}}), cards({"A0": {"x1": 1, "frames": None}})
    )
    change = diff.touched[0].changed[0].fields[0]
    assert change.field == "frames"
    assert change.before is MISSING
    assert change.shape_only


def test_rows_that_differ_only_in_shape_are_counted_on_the_summary() -> None:
    # Otherwise a build that added a field to a model reads as a patch that
    # changed every row of it -- which is decision 96's whole subject.
    rows = {f"A{n}": {"x1": 1} for n in range(5)}
    diff = diff_keyed(
        cards(rows), cards({key: {**row, "frames": None} for key, row in rows.items()})
    )
    page = changelog.data_pages(diff)[0]
    assert page.shape_only == 5
    assert "only in fields these two captures did not both have" in page.summary


def test_the_shape_count_is_over_the_patch_and_not_over_one_page() -> None:
    rows = {f"A{n}": {"x1": 1} for n in range(10)}
    diff = diff_keyed(
        cards(rows), cards({key: {**row, "frames": None} for key, row in rows.items()})
    )
    page = changelog.data_pages(diff, limit=3)[0]
    assert len(page.rows) == 3
    assert page.more == 7
    assert page.shape_only == 10


# ----------------------------------------------------------------------
# a repository or a function that arrived or vanished whole


def test_a_repository_present_on_one_side_only_lists_its_rows() -> None:
    # The largest event in a patch was its least informative line: the name of
    # the repository and nothing else.
    diff = diff_keyed({}, cards({"A0": {"x1": 1}, "A1": {"x1": 2}}), "1.19", "1.20")
    page = changelog.data_pages(diff)[0]
    assert page.state == "added"
    assert [row.key for row in page.rows] == ["A0", "A1"]
    assert page.summary == "added whole, 2 rows"


def test_a_new_function_gets_a_page_naming_its_rules() -> None:
    diff = diff_rules({}, {"RoyalG.A": "return 1", "RoyalG.B": "return 2"})
    page = next(one for one in changelog.logic_pages(diff) if one.slug == "RoyalG")
    assert page.state == "added"
    assert [rule.name for rule in page.rules] == ["A", "B"]


def test_a_rule_with_no_before_and_after_is_listed_rather_than_given_a_heading() -> None:
    # Sixty-three empty headings is what a new function looked like.
    diff = diff_rules({}, {"RoyalG.A": "return 1"})
    page = next(one for one in changelog.logic_pages(diff) if one.slug == "RoyalG")
    text = changelog_render.page_markdown(
        page, changelog.build(None, diff, "1.19", "1.20")
    )
    assert "**New rules (1):** `A`" in text
    assert "### `A`" not in text


# ----------------------------------------------------------------------
# one structure, three renderings


def test_the_page_carries_no_format_of_its_own() -> None:
    # Decision 44: the changelog must stay renderable without a server. The way
    # that is kept true is that a page holds no pipes, no angle brackets and no
    # wiki markup -- so the same page serves the terminal, the document and the
    # app.
    diff = diff_keyed(
        cards({"A0": {"displayName": "Green Mushroom Card", "x1": 5}}),
        cards({"A0": {"displayName": "Green Mushroom Card", "x1": 6}}),
    )
    page = changelog.data_pages(diff)[0]
    assert "|" not in page.rows[0].heading
    assert all("<" not in one.label for one in page.rows[0].fields)


def test_the_same_page_renders_as_text_and_as_markdown() -> None:
    diff = diff_keyed(cards({"A0": {"x1": 5}}), cards({"A0": {"x1": 6}}))
    pages = changelog.build(diff, None, "1.19", "1.20")
    page = pages.data[0]
    text = changelog_render.render_page(page)
    markdown = changelog_render.page_markdown(page, pages)
    assert "x1: 5 -> 6" in text
    assert "| | x1 | 5 | 6 |" in markdown


def test_a_value_holding_a_pipe_does_not_break_the_table() -> None:
    diff = diff_keyed(cards({"A0": {"x1": "a|b"}}), cards({"A0": {"x1": "c"}}))
    pages = changelog.build(diff, None, "1.19", "1.20")
    assert "a\\|b" in changelog_render.page_markdown(pages.data[0], pages)


def test_the_index_links_to_the_page_it_lists() -> None:
    diff = diff_keyed(cards({"A0": {"x1": 5}}), cards({"A0": {"x1": 6}}))
    pages = changelog.build(diff, None, "1.19", "1.20")
    lines = changelog_render.index_markdown(pages, "data", "changelog")
    assert any("(changelog/data/CardRepo.md)" in line for line in lines)


def test_a_comparison_that_could_not_be_made_contributes_no_pages() -> None:
    # A page exists exactly when something changed, so an empty one would be a
    # claim that nothing did -- which is not the same answer as "could not ask".
    pages = changelog.build(None, None, "1.19", "1.20")
    assert pages.pages == []
    assert pages.find("data", "CardRepo") is None
