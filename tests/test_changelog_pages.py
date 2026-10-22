"""A patch as pages a person reads, one per repository and per logic function."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from idleonwikibot.core.diff import changelog, changelog_render
from idleonwikibot.core.diff.data import MISSING, ExportDiff, diff_keyed
from idleonwikibot.core.diff.logic import diff_rules
from idleonwikibot.core.diff.presentation import (
    style_for,
    style_of_model,
    styles,
    title_of,
    words,
)
from idleonwikibot.core.wiki import changes
from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import DisplayText, Numeric
from idleonwikibot.repos.names import NameSource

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
    # `x2` says nobody knows what the column holds. "X 2" would make that
    # admission look like a name. `SpelunkingDiscoveryRepo` is down to this one: the
    # other five were named once the wiki's own table headers said what they
    # are, which is the same test the card's two were named under.
    assert style_for("SpelunkingDiscoveryRepo").label("x2") == "x2"


def test_a_repository_is_titled_from_the_model_when_its_own_name_says_less() -> None:
    # `SpelunkingUpgradeRepo` under world7/spelunking is `SpelunkingUpgrade`, and
    # "Upgrade" as a page heading could be any of eleven repositories.
    assert title_of("SpelunkingUpgradeRepo", "SpelunkingUpgrade") == "Spelunking Upgrade"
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
    # Named, even though nothing declares it. A key reaches a page from an
    # archived export or from a repository whose rows are several models, and
    # neither is a reason to show a reader camelCase.
    assert style.label("someField") == "Some field"


# ----------------------------------------------------------------------
# the declaration


class _Labelled(Model):
    name: DisplayText = column(0)
    cost: Numeric = column(1)
    internal: Numeric = column(2)

    class Meta:
        labels = {"cost": "Price"}
        hide = ("internal",)


class _Listed(Model):
    """A model whose value really is a list, as `RandoList`'s is."""

    elements: list[str] = []


class _Numbered(Model):
    """A repository keyed by a bare number, which 30 of the 78 are."""

    name: DisplayText = column(0)
    cost: Numeric = column(1)

    class Meta:
        title = "name"


def test_a_model_may_rename_a_field_and_leave_one_out() -> None:
    assert _Labelled.meta("labels") == {"cost": "Price"}
    assert _Labelled.meta("hide") == ("internal",)


def test_a_model_that_hides_a_field_hides_it_and_says_so() -> None:
    # A declaration that lists which fields render makes a change to a field
    # nobody listed invisible. Here the declaration decides naming and order,
    # never whether a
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
    # Hiding is exceptional and every entry carries its reason. Four kinds are
    # allowed and nothing else is: what the *engine* needs (a sprite's geometry,
    # an attribute's container kind, a compiled handler), what *we* wrote (which
    # repository a bonus was matched in, and how far it is trusted), where a
    # thing sits in a menu, and a fact the row already carries one level up
    # (`TalentDetail` repeats the talent's own id and name). "It changed a lot"
    # is still not a reason -- 1,528 rows moving one field collapse into a
    # sentence instead.
    #
    # `NpcRepo` is the second kind: `derived_maps` is worked out here from the
    # game's data and carries the evidence it was worked out from, so a note
    # saying an NPC gained a map reports our inference as the game's news.
    #
    # A style is built over a model *and its subclasses*, so `SpecificItemRepo`
    # appears on both lists: `CardItem.cardData` is hidden and the root model
    # `BaseItem` never declared it.
    declaring = {name for name, style in styles().items() if style.hidden}
    assert declaring == {
        "ActiveTalentRepo",
        "AssetRepo",
        "CardRepo",
        "CompanionRepo",
        "EnemyRepo",
        "GameAttributeRepo",
        "ItemDetailRepo",
        "ItemRepo",
        "EquipmentSetMemberRepo",
        "MonsterRepo",
        "NpcRepo",
        "SpecificItemRepo",
        "Sushi",  # a combined repository takes its primary model's style
        "SushiRepo",
        # Where each talent book drops is not a value a player tracks across builds;
        # the highest book level is (the maintainer, 2026-10-21).
        "TalentBookRepo",
        "TalentDetailRepo",
        "TomeLineRepo",
        "SpelunkingUpgradeRepo",
    }
    nested = {
        name
        for name, style in styles().items()
        for held in style.nested.values()
        if held.hidden
    }
    assert nested == {
        "StatBonusRepo",
        "ItemCodeGrantRepo",
        "DetDropsRepo",
        "EnemyRepo",
        "ItemRepo",
        "MapRepo",
        "MapSceneRepo",
        "ItemSourceRepo",
        "SpecificItemRepo",
        "TalentBookRepo",
        "TalentRepo",
        "ItemUsageRepo",
    }


# ----------------------------------------------------------------------
# a row that says it changed must say what changed


def test_a_field_one_capture_does_not_have_is_reported_as_such() -> None:
    # A field added to the asset model makes a comparison across the change
    # read `None != None` as equal, so 18,311 rows report themselves changed
    # with nothing underneath.
    diff = diff_keyed(
        cards({"A0": {"x1": 1}}), cards({"A0": {"x1": 1, "frames": None}})
    )
    change = diff.touched[0].changed[0].fields[0]
    assert change.field == "frames"
    assert change.before is MISSING
    assert change.shape_only


def test_rows_that_differ_only_in_shape_are_counted_on_the_summary() -> None:
    # Otherwise a build that added a field to a model reads as a patch that
    # changed every row of it, which is what a format version exists to say.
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
    # The changelog stays renderable without a server. The way that is kept
    # true is that a page holds no pipes, no angle brackets and no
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


# ----------------------------------------------------------------------
# a change is carried, not announced


def test_a_new_row_says_what_it_is() -> None:
    # 387 rows across 1.19 -> 1.20 said `**new**` with empty Was and Is now
    # columns. "Something appeared" is the one thing the reader could already
    # see from the count.
    diff = diff_keyed(
        cards({}),
        cards({"Z27": {"displayName": "Verminous", "monster": "fm_rat", "order": 29}}),
    )
    (row,) = changelog.data_pages(diff)[0].rows
    assert row.kind == "added"
    assert row.heading == "Verminous  (Z27)"
    # In the model's own declaration order, the same as a changed row -- and
    # without the field the heading is already showing.
    # `monster` is not among them: a card's own name is that monster's name
    # with " Card" after it, so the heading has already said it.
    assert [(one.label, one.after) for one in row.fields] == [("Order", "29")]


def test_a_new_rows_empty_slots_are_left_out() -> None:
    # A new card's monster and effect are what a reader came for. Its empty
    # slots are what made showing anything at all look unaffordable: AssetRepo
    # brings 319 new rows of eleven fields to one page.
    diff = diff_keyed(
        cards({}),
        cards({
            "Z27": {
                "displayName": "Verminous",
                "effect": "+{ Base HP",
                "x1": 0,
                "x2": None,
            }
        }),
    )
    (row,) = changelog.data_pages(diff)[0].rows
    assert [one.label for one in row.fields] == ["Effect"]


def test_a_removed_row_says_what_it_was() -> None:
    diff = diff_keyed(
        cards({"Z27": {"displayName": "Verminous", "effect": "+{ Base HP"}}), cards({})
    )
    (row,) = changelog.data_pages(diff)[0].rows
    assert row.kind == "removed"
    assert [(one.before, one.after) for one in row.fields] == [("+{ Base HP", "--")]


def test_a_new_row_does_not_repeat_the_name_in_its_own_heading() -> None:
    # Every renderer puts the name in the heading -- the wiki as the row's own
    # line, the other three as `Verminous  (Z27)` -- so a `Display name` line
    # under it says the same words twice. The same fault as a container line
    # printing the JSON its children then repeat, one level up.
    diff = diff_keyed(cards({}), cards({"Z27": {"displayName": "Verminous"}}))
    (row,) = changelog.data_pages(diff)[0].rows
    assert row.heading == "Verminous  (Z27)"
    assert [one.label for one in row.fields] == []
    # Shown, not hidden: it is one line above, so nothing is owed a count.
    assert row.hidden == 0


def test_a_changed_name_is_still_a_change() -> None:
    # Only a row that arrived or vanished whole has its name in the heading and
    # nowhere else. When the game renames something, that *is* the news, and it
    # goes down the comparison path where both sides are worth reading.
    diff = diff_keyed(
        cards({"Z27": {"displayName": "Verminous"}}),
        cards({"Z27": {"displayName": "Vermin"}}),
    )
    (row,) = changelog.data_pages(diff)[0].rows
    assert [(one.label, one.before, one.after) for one in row.fields] == [
        ("Display name", "Verminous", "Vermin")
    ]


def _listed(before: list[str], after: list[str]) -> changelog.RowLine:
    """One row of a model that really does hold a list, so the label is real."""
    diff = diff_keyed(
        cards({"A0": {"elements": before}}), cards({"A0": {"elements": after}})
    )
    (row,) = changelog._row_lines(diff.touched[0], style_of_model(_Listed, "Listed"))
    return row


def test_a_list_says_which_element_changed() -> None:
    # Flattened to one string and cut at 70 characters, a list that changed
    # past element ten printed the same prefix in both columns.
    before = [str(n) for n in range(40)]
    row = _listed(before, [*before[:12], "changed", *before[13:]])
    assert [(one.label, one.before, one.after) for one in row.fields] == [
        ("Elements 13", "12", "changed")
    ]


def test_a_list_that_grew_in_the_middle_does_not_report_the_rest_as_changed() -> None:
    # "The game inserts rows mid-array" is this project's oldest comparison
    # lesson, and it holds one level down inside a value too.
    before = [str(n) for n in range(20)]
    row = _listed(before, [*before[:3], "new", *before[3:]])
    assert [(one.label, one.before, one.after) for one in row.fields] == [
        ("Elements 4", "--", "new")
    ]


def test_every_changed_element_is_printed_however_many_there_are() -> None:
    # A bulk append is long, and long is what it was. Replacing its tail with a
    # count told a reader that something arrived and not what -- and the cap
    # that did it withheld the *last* element, which on a companion's five-tier
    # `chances` is the five-star number and the one worth reading.
    before = [str(n) for n in range(40)]
    row = _listed(before, before + [f"extra{n}" for n in range(11)])
    # The list is one heading and the elements sit under it, the way a row that
    # arrived already wrote them.
    (elements,) = row.fields
    assert elements.label == "Elements"
    assert [one.label for one in elements.inside] == [
        str(n) for n in range(41, 52)
    ]
    assert [one.after for one in elements.inside] == [f"extra{n}" for n in range(11)]
    assert not any(one.note for one in elements.inside)


def test_a_nested_object_names_the_field_that_moved() -> None:
    # Flattened, `cardData` printed 70 identical characters twice over on 312
    # rows of one comparison.
    card = {"monster": "mushG", "x1": 5, "effect": "+{ Base HP", "displayName": "Green Mushroom"}
    diff = diff_keyed(
        cards({"A0": {"cardData": card}}),
        cards({"A0": {"cardData": {**card, "displayName": "Green Mushroom Card"}}}),
    )
    (row,) = changelog.data_pages(diff)[0].rows
    assert [(one.label, one.before, one.after) for one in row.fields] == [
        ("Card data → Display name", "Green Mushroom", "Green Mushroom Card")
    ]


def test_an_element_one_side_only_has_shows_its_own_fields() -> None:
    # `EnemyRepo.drops` on 1.20b -> 1.20d gained one drop, and the line for it
    # read `{"item": "Coral5", "chance": 2e-09, "quantity": 1, "kind": "Item",
    # "q…` -- the whole element cut mid-key, because there is nothing on the
    # other side to compare it against. What it *is* is the only thing there
    # is to say, which is decision 165's argument about a new row one level
    # down.
    drop = {"item": "Coral5", "chance": 2e-09, "quantity": 1, "kind": "Item",
            "questLink": None}
    row = _listed([], [drop])  # type: ignore[list-item]
    (one,) = row.fields
    assert one.label == "Elements 1"
    assert [(x.label, x.before, x.after) for x in one.inside] == [
        ("Item", "--", "Coral5"),
        # Positionally, never `2e-09`: a reader comparing this page against the
        # last should see a number that changed rather than a notation that did.
        ("Chance", "--", "2x10^-9"),
        ("Quantity", "--", "1"),
        ("Kind", "--", "Item"),
    ]
    # `questLink` is null on a drop nobody linked to a quest. A new row's
    # empty slots are left out for the same reason.
    assert "quest" not in " ".join(x.label.lower() for x in one.inside)


def test_a_removed_element_shows_what_it_was() -> None:
    drop = {"item": "Coral5", "chance": 2e-09}
    row = _listed([drop], [])  # type: ignore[list-item]
    (one,) = row.fields
    assert [(x.label, x.before, x.after) for x in one.inside] == [
        ("Item", "Coral5", "--"),
        ("Chance", "2x10^-9", "--"),
    ]


def test_a_value_is_not_opened_past_the_depth_limit() -> None:
    # Four path segments and no more. Measured over every changed field of
    # four adjacent capture pairs: 6,532 of 6,570 are scalars and exactly two
    # reach three containers, both of them `EnemyRepo.drops`. Recursing into
    # arbitrary structure past that turns one changed row into a page.
    deep = {"a": [{"b": {"c": "was"}}]}
    diff = diff_keyed(
        cards({"A0": {"cardData": deep}}),
        cards({"A0": {"cardData": {"a": [{"b": {"c": "now"}}]}}}),
    )
    (row,) = changelog.data_pages(diff)[0].rows
    (one,) = row.fields
    # cardData -> A -> [0] -> B is the fourth segment, and its value is
    # printed as it stands rather than opened a fifth time.
    assert one.label == "Card data → A 1 → B"
    assert one.before == '{"c": "was"}'
    assert one.after == '{"c": "now"}'


def test_a_field_inside_a_value_sits_under_the_value() -> None:
    # One monster changed in `Details`, `Drops` and `Map data`, and its field
    # lines all began with one of those three words. The word goes up once --
    # as a line the others sit under, which is what a row that arrived has
    # always done and what a row that changed used to say as a path.
    diff = diff_keyed(
        cards({"A0": {"cardData": {"x1": 1, "displayName": "was"}, "effect": "a"}}),
        cards({"A0": {"cardData": {"x1": 2, "displayName": "now"}, "effect": "b"}}),
    )
    (row,) = changelog.data_pages(diff)[0].rows
    effect, card = row.fields
    # A field of the row itself, not of one of its values. It keeps the place
    # the model's declaration order gives it.
    assert (effect.label, effect.inside) == ("Effect", ())
    assert card.label == "Card data"
    assert [one.label for one in card.inside] == ["Display name", "X1"]


def test_pages_group_under_the_category_the_repository_declares() -> None:
    # Sixteen repositories changed on 1.20b -> 1.20d across seven categories;
    # all 165 changing is what the grouping is for.
    diff = diff_keyed(
        {"Cards/CardRepo": {"A0": {"x1": 1}}, "Item/ItemRepo": {"B0": {"x1": 1}}},
        {"Cards/CardRepo": {"A0": {"x1": 2}}, "Item/ItemRepo": {"B0": {"x1": 2}}},
    )
    pages = changelog.build(diff, None, "1.19", "1.20")
    assert [
        (where, [one.title for one in group]) for where, group in pages.by_category
    ] == [("Cards", ["Card"]), ("Items", ["Item"])]


def test_the_terminal_rendering_does_not_print_what_is_inside_an_element() -> None:
    # `FieldLine.inside` is content the app draws and the terminal does not.
    # The terminal is where a patch is scanned, and a changelog run has to
    # come out the same as the one before it or nobody can diff two reports.
    drop = {"item": "Coral5", "chance": 2e-09}
    row = _listed([], [drop])  # type: ignore[list-item]
    page = changelog.Page(kind="data", slug="X", title="X", rows=[row], changed=1)
    text = changelog_render.render_page(page)
    assert "Elements 1" in text
    assert "Coral5" in text  # inside the cut value, not as its own line
    assert not any(
        line.strip().startswith("Item:") for line in text.splitlines()
    )


def test_a_long_value_is_cut_around_the_change_and_not_from_the_start() -> None:
    # The beginning of a long value is exactly the part that did not change.
    head = "the same words " * 8
    diff = diff_keyed(
        cards({"A0": {"effect": head + "before the end"}}),
        cards({"A0": {"effect": head + "after the end"}}),
    )
    (row,) = changelog.data_pages(diff)[0].rows
    (one,) = row.fields
    assert one.before != one.after
    assert one.before.startswith("…") and one.after.startswith("…")
    assert "before the end" in one.before and "after the end" in one.after


def test_a_row_keyed_by_a_number_is_headed_by_its_name() -> None:
    # 30 repositories are keyed by a bare number and 8 of them ship a name.
    # `TalentRepo` printed `225` over a row that said `Castle Convene`.
    style = style_of_model(_Numbered, "Numbered")
    assert style.title_field == "name"
    diff = diff_keyed(
        cards({"225": {"name": "Castle Convene", "cost": 1}}),
        cards({"225": {"name": "Castle Convene", "cost": 2}}),
    )
    (row,) = changelog._row_lines(diff.touched[0], style)
    # The number stays: the game's own logic refers to it, and a rule reading
    # `Talent(1, 225)` has to stay findable from the changelog.
    assert row.heading == "Castle Convene  (225)"


def test_a_model_that_declares_no_title_still_uses_the_shipped_name() -> None:
    # Derived by default, declared by exception. `display_name` is where a
    # shipped name is stored, so nothing had to be declared for
    # the seventy-one repositories that already worked.
    assert style_for("CardRepo").title_field == "displayName"
    assert style_for("AssetRepo").title_field == "displayName"


def test_only_the_models_that_need_it_declare_a_title() -> None:
    # `Asset.name` is the file's stem on 13,059 rows and disagrees with its own
    # `display_name` on 5,252, so a derivation that read any field called
    # `name` would head thousands of rows with a filename.
    declared = sorted(
        name for name, style in styles().items() if style.title_field != "displayName"
    )
    # `MapRepo` is here because it stores the shown name in `name`, matching the
    # map tables it is joined from, rather than in `display_name`. Without the
    # declaration a changed map is headed `GrasslandsA` instead of
    # `Spore Meadows`.
    #
    # `TalentRepo` and `TalentDetailRepo` are both here and both need it: they
    # are keyed by the same bare number and each carries its own `name`.
    #
    # `AlchemyBubbleRepo` is keyed by its cauldron and its name together, because a
    # name is not unique across cauldrons: `ESSENCE BOOST` is four bubbles, one
    # each in Power, Quicc, High-IQ and Kazam, out of 229 distinct names over
    # 232 rows. So the key is `Power Cauldron: ROYAL RICHES`, and a page that
    # groups by cauldron has already said the first half in its section
    # heading.
    #
    # `MineheadOpponentRepo` is keyed by position because a name is not
    # unique: `Brainhead` is opponents 20 and 21.
    #
    # `JellyCellRepo`, `JellyFeverFacts` and `JellyObstructionRepo` are keyed
    # by the index the game's lists share, so a changed row would be headed
    # `3` rather than `Organelle`.
    #
    # `MonumentRepo`, `WorshipTrialRepo` and the repositories read from several
    # entries of one ragged list (`ResearchMagnifierRepo`, `BubbaCharismaRepo`,
    # `BubbaMegafleshRepo`, `SpelunkingToolRepo`) are keyed by the index the
    # game reads them at, and each carries the name a player knows the row by.
    #
    # `MenagerieMissionRepo`, `MenagerieUnlockRepo` and `MenagerieBoostRepo` are
    # keyed by their place on the Luminous Menagerie's screen and have no name:
    # each is headed by its text, the line the screen draws for it.
    # `MenagerieJellyRepo` is keyed by the jelly's number and headed by its
    # colour; `MenagerieJellyPanelRepo` by its panel's name.
    #
    # `NamedBonusRepo` is keyed by the key its bonus term matches
    # (`Have_ban_k`, `PetArenaCrucBonus:4`) and carries the wiki's name.
    assert declared == [
        "AlchemyBubbleRepo",
        "BubbaCharismaRepo",
        "BubbaMegafleshRepo",
        "EquinoxUpgradeRepo",
        "HarpNoteRepo",
        "JellyCellRepo",
        "JellyFeverFacts",
        "JellyObstructionRepo",
        "MapRepo",
        "MenagerieBoostRepo",
        "MenagerieJellyPanelRepo",
        "MenagerieJellyRepo",
        "MenagerieMissionRepo",
        "MenagerieUnlockRepo",
        "MineheadOpponent",
        "MineheadOpponentRepo",
        "MonumentRepo",
        "NamedBonusRepo",
        "OrionUpgradeRepo",
        "PoppyUpgradeRepo",
        "ResearchGridBonusRepo",
        "ResearchMagnifierRepo",
        "SpelunkingToolRepo",
        "Statue",
        "StatueRepo",
        "TalentDetailRepo",
        "TalentRepo",
        "WorshipTrialRepo",
    ]
    by_text = {"MenagerieBoostRepo", "MenagerieMissionRepo", "MenagerieUnlockRepo"}
    headed = dict.fromkeys(by_text, "text") | {"MenagerieJellyRepo": "colour"}
    assert all(style.title_field == headed.get(name, "name")
               for name, style in styles().items() if name in declared)


# ----------------------------------------------------------------------
# the third renderer: the app's own template


def _rendered(page: changelog.Page) -> str:
    """One page through the app's template, with the app's own environment.

    The page structure carries no format of its own, so it has three readers and
    only two of them are in this module. Reaching the third here rather than
    through a running server is what that keeps possible.
    """
    from idleonwikibot.core.app import views
    from idleonwikibot.core.app.server import _env

    class _Context:
        def __init__(self, page: changelog.Page) -> None:
            self.page = page
            self.old_label = "1.19"
            self.new_label = "1.20"
            self.open_under = views.OPEN_UNDER

    return str(_env.get_template("changelog_page.html").render(context=_Context(page)))


def test_the_app_renders_a_new_row_and_a_note() -> None:
    # A note is a sentence about the field, not a value: pushed through the two
    # value columns it printed `7 more elements changed:  -> `.
    before = {"A0": {"displayName": "Green Mushroom Card", "effect": "+{ Base HP"}}
    after = {
        **before,
        "Z27": {"displayName": "Verminous", "effect": "+{% Masterclass Drops"},
    }
    after["A0"] = {**before["A0"], "effect": "+{ More Base HP"}
    page = changelog.data_pages(diff_keyed(cards(before), cards(after)))[0]
    html = _rendered(page)
    # New and changed are different news, so they are two columns: a row the
    # patch added is under `New` and the one that moved is under `Changed`.
    changed, _, new = html.partition("<h2>New")
    assert "Green Mushroom Card" in changed and "Verminous" not in changed
    assert "Verminous" in new
    assert "Masterclass" in new


def test_the_app_gives_a_note_the_whole_row() -> None:
    row = changelog.RowLine(
        kind="changed",
        title="",
        key="A0",
        fields=(changelog.FieldLine("7 more of 87 elements changed", "", "", note=True),),
    )
    page = changelog.Page(kind="data", slug="CardRepo", title="Card", rows=[row])
    html = _rendered(page)
    assert '<span class="change-note dim">7 more of 87 elements changed</span>' in html


def test_a_branch_prints_its_reads_as_sub_bullets_and_no_maths_line() -> None:
    # A branch has no one-line maths to print: the body is three reads and
    # printing it beside the sentence puts the wall straight back.
    page = changelog.Page(
        kind="logic",
        slug="DungeonCalc",
        title="DungeonCalc",
        rules=[
            changelog.RuleLine(
                kind="changed",
                name="ArcadeCost",
                edits=(
                    changelog.EditLine(
                        kind="added",
                        reading="a branch for `t >= 70`, reading:",
                        maths="else if t >= 70 then round(...)",
                        beneath=('`StampBonus("GoldBallz")`', "`save.ArcadeUpg[t]`"),
                    ),
                ),
            )
        ],
    )
    written = changelog_render.page_markdown(page, changelog.PatchPages("1.19", "1.20", logic=[page]))
    section = written.split("### `ArcadeCost`", 1)[1]
    assert "- **Added** a branch for `t >= 70`, reading:" in section
    assert '  - `StampBonus("GoldBallz")`' in section
    assert "else if t >= 70 then round(...)" not in section
    # And the same content reaches the terminal renderer.
    printed = changelog_render.render_page(page)
    assert '`StampBonus("GoldBallz")`' in printed


def _order_diff(shifts: dict[str, int], extra: dict[str, str] | None = None) -> Any:
    """One repository where rows moved in an ordering, and maybe something else."""
    before: dict[str, dict[str, Any]] = {
        key: {"order": start} for key, start in shifts.items()
    }
    after: dict[str, dict[str, Any]] = {
        key: {"order": start + 1} for key, start in shifts.items()
    }
    for key, name in (extra or {}).items():
        before[key] = {"order": 1, "name": name}
        after[key] = {"order": 2, "name": f"{name}!"}
    return diff_keyed({"Misc/Thing": before}, {"Misc/Thing": after}).touched[0]


def test_rows_that_all_shift_one_field_are_said_once() -> None:
    # Fourteen items inserted into the slab order shifted every later item, and
    # `SlabItemOrderRepo` reported that as 1,514 changed rows -- this project's
    # oldest comparison lesson one level down, where the value is the position.
    repo = _order_diff({f"row{i}": i for i in range(12)})
    (page,) = changelog.data_pages(ExportDiff("1.19", "1.20", repos=[repo]))
    (note,) = page.notes
    assert note.rows == 12
    assert "12 rows changed only in `Order`" in note.text
    assert "rose by 1" in note.text
    assert page.rows == []
    # The count on the summary line still covers them, so the arithmetic closes.
    assert page.changed == 12


def test_a_row_that_changed_for_another_reason_is_still_listed() -> None:
    repo = _order_diff(
        {f"row{i}": i for i in range(12)}, extra={"real": "Bell"}
    )
    (page,) = changelog.data_pages(ExportDiff("1.19", "1.20", repos=[repo]))
    (note,) = page.notes
    assert note.rows == 12
    assert [row.key for row in page.rows] == ["real"]


def test_a_shift_too_small_to_be_a_wall_is_left_listed() -> None:
    # Nine rows of one sentence is a page a reader can still read; the eleven
    # `TomeLineRepo` had is where it starts being a wall.
    repo = _order_diff({f"row{i}": i for i in range(9)})
    (page,) = changelog.data_pages(ExportDiff("1.19", "1.20", repos=[repo]))
    assert page.notes == ()
    assert len(page.rows) == 9


def test_a_field_another_comparison_answers_is_counted_and_pointed_at() -> None:
    # `AssetRepo` reported 157 rows of a picture's byte length. The assets
    # comparison holds every one of them and 18 more, matched on content -- so
    # the page was a weaker restatement of section four, 2,903 lines long.
    # Declared by the model, never derived, and counted rather than hidden
    #.
    style = style_of_model(_Sized, "Sized")
    assert style.reported_by == {"size": "somewhere better"}
    rows = [
        changelog.RowLine(kind="changed", title="", key=f"a{i}",
                          fields=(changelog.FieldLine("Size", "1", "2"),))
        for i in range(3)
    ] + [
        changelog.RowLine(kind="changed", title="", key="real", fields=(
            changelog.FieldLine("Size", "1", "2"),
            changelog.FieldLine("Name", "B", "Bee"),
        ))
    ]
    found = changelog._reported_elsewhere(rows, style)
    assert found is not None
    note, covered = found
    assert note.rows == 3
    assert note.text == (
        "**3 rows changed only in `Size`.** That is reported by somewhere better."
    )
    # `real` changed its name as well, so it is not one the note stands in for.
    assert covered == {"a0", "a1", "a2"}


def test_a_repository_that_defers_nothing_gets_no_note() -> None:
    rows = [
        changelog.RowLine(kind="changed", title="", key="a",
                          fields=(changelog.FieldLine("Size", "1", "2"),))
    ]
    assert changelog._reported_elsewhere(rows, style_for("Nothing")) is None


class _Sized(Model):
    size: int
    name: str | None = None

    class Meta:
        reported_by = {"size": "somewhere better"}


# ----------------------------------------------------------------------
# a row that names an item is drawn as one


def test_a_row_is_drawn_with_the_template_for_its_own_namespace() -> None:
    # A template call is what turns a column of names into something a reader
    # scans rather than reads. Which template is read off the repository's own
    # declaration and never guessed from a name: 52 ids are in both of the
    # game's namespaces and mean different things in each.
    item = changelog.RowLine(kind="added", title="Lucky Candle", key="Quest111")
    assert "{{ItemDisplay|Lucky Candle}}" in changes._row(item, names=NameSource.ITEM)
    monster = changelog.RowLine(kind="added", title="Ancientfish", key="w7b9")
    assert "{{MonsterDisplay|Ancientfish}}" in changes._row(
        monster, names=NameSource.MONSTER
    )


def test_a_row_in_neither_namespace_is_left_as_its_name() -> None:
    row = changelog.RowLine(kind="added", title="Blunder Hills", key="GrasslandaTown")
    drawn = changes._row(row, names=None)
    assert "Display" not in drawn
    assert "Blunder Hills" in drawn


def test_a_row_the_game_names_nothing_keeps_its_key_undecorated() -> None:
    # The heading falls back to the internal name, and the wiki files no
    # picture under `EquipmentHats141`. A template call there is a red link
    # with nothing behind it.
    row = changelog.RowLine(kind="added", title="", key="EquipmentHats141")
    drawn = changes._row(row, names=NameSource.ITEM)
    assert "ItemDisplay" not in drawn
    assert "EquipmentHats141" in drawn


def test_which_namespace_a_repositorys_rows_are_named_in_is_declared() -> None:
    assert style_for("ItemSourceRepo").names is NameSource.ITEM
    assert style_for("AnvilRecipeRepo").names is NameSource.ITEM
    assert style_for("EnemyRepo").names is NameSource.MONSTER
    assert style_for("SpecificItemRepo").names is NameSource.ITEM
    # Named by itself, not by the resolver, and `key_namespace()` is what the
    # renderer asks so that both kinds answer.
    assert style_for("ItemDetailRepo").names is NameSource.ITEM
    assert style_for("MapRepo").names is None


def test_saying_the_keys_are_items_does_not_resolve_any_name() -> None:
    # The two questions are separate on purpose, and `ItemDetailRepo` is why
    # they must stay separate: it is one of the tables `DisplayNameRepo` reads,
    # so resolving its own rows through the resolver would ask the resolver to
    # build itself. It says where its keys live and names them from the block it
    # already parses.
    from idleonwikibot.repos.item.item_detail_repo import ItemDetailRepo

    assert ItemDetailRepo.names_from is None
    assert ItemDetailRepo.key_namespace() is NameSource.ITEM


def test_a_collapse_note_is_not_written_on_a_page() -> None:
    # A page that will not show a thing does not comment on it. The note is a
    # sentence about rows this page does not list -- the same rule the hidden
    # count already goes by -- and it reaches the terminal, the markdown and
    # the app, where those rows are shown.
    page = changelog.Page(
        kind="data",
        slug="ItemSourceRepo",
        title="Source",
        category="Item/Sources",
        rows=[],
        notes=(changelog.PageNote(text="**1528 rows changed only in Order.**", rows=1528),),
    )
    drawn = changes.page_text(page)
    assert "1528" not in drawn
    assert "changed only in Order" not in drawn


def test_a_repository_whose_every_change_is_hidden_gets_no_page() -> None:
    # `NpcRepo` between 1.20 and 1.20d is two NPCs whose derived placement
    # moved -- ours rather than the game's, and hidden for that reason. What
    # was left was a heading over two empty columns, published.
    diff = diff_keyed(
        {"Npc/NpcRepo": {"Bort": {"name": "Bort", "derivedMaps": []}}},
        {"Npc/NpcRepo": {"Bort": {"name": "Bort", "derivedMaps": [{"name": "x"}]}}},
    )
    assert changelog.data_pages(diff) == []


def test_a_repository_that_arrived_whole_keeps_its_page() -> None:
    # That it exists at all is the news, and a heading carries that on its own
    # even where every field it holds is one the model hides.
    diff = diff_keyed({}, cards({"A0": {"displayName": "Green Mushroom Card"}}))
    (page,) = changelog.data_pages(diff)
    assert page.state == "added"
