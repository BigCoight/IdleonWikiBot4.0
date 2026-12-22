"""What a changelog leaves out, and what it must never leave out of the export.

`Meta.hide` is a *presentation* decision. The two things it has to be true of
are asserted here rather than left to hold by accident: a hidden field is still
exported, and it is still counted on the page it does not appear on.
"""

from __future__ import annotations

import ast
import inspect
import json
from dataclasses import replace
from typing import Any

import pytest

from idleonwikibot import paths, views
from idleonwikibot.core.diff import changelog_render
from idleonwikibot.core.diff.changelog.common import ABSENT
from idleonwikibot.core.diff.changelog.one_sided import _fields_of
from idleonwikibot.core.diff.changelog.pages import FieldLine, Page, RowLine
from idleonwikibot.core.diff.changelog.rows import _collapsed, _new_fields
from idleonwikibot.core.diff.changelog.values import _inside, _value_lines
from idleonwikibot.core.diff.changelog.within import _Within, _worth_printing
from idleonwikibot.core.diff.presentation.model_style import _held_models, style_of_model
from idleonwikibot.core.diff.presentation.row_style import RowStyle
from idleonwikibot.core.diff.presentation.words import internal, unconfirmed
from idleonwikibot.core.diff.subjects import Subject, SubjectKind
from idleonwikibot.core.wiki import changes
from idleonwikibot.core.wiki.subject import defined_in
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.subclasses import descendants
from idleonwikibot.models.items.item_source import ItemSource, ItemSources
from idleonwikibot.repos._core.registry import all_repositories


def _hiding_models() -> list[type[Model]]:
    """Every model any repository reaches that declares ``Meta.hide``.

    Swept rather than listed, so a model that starts hiding a field is covered
    by the export test below without anybody remembering to add it here.
    """
    seen: set[type[Model]] = set()
    queue = [repo.model_class() for repo in all_repositories()]
    while queue:
        model = queue.pop()
        if model in seen:
            continue
        seen.add(model)
        queue.extend(_held_models(model).values())
    return sorted((one for one in seen if one.meta_options.hide), key=lambda one: one.__name__)


def _source(**fields: Any) -> ItemSource:
    return ItemSource(**{
        "kind": "Drop",
        "reference": "mushG",
        "origin": "MonsterDropRepo",
        **fields,
    })


# ----------------------------------------------------------------------
# hiding cannot reach the export
# ----------------------------------------------------------------------


def test_the_export_never_imports_the_comparison() -> None:
    # The structural half of the maintainer's constraint. `Meta.hide` is read in
    # `core/diff/presentation.py` and nowhere else, so an exporter that cannot
    # import `core.diff` cannot consult it however the models are declared. A
    # future import here is the one edit that would make hiding reachable from
    # the export, and this is what refuses it.
    offenders: list[str] = []
    for path in sorted((paths.PACKAGE_ROOT / "core" / "export").rglob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and (node.module or "").startswith(
                "idleonwikibot.core.diff"
            ):
                offenders.append(f"{path.name}: from {node.module}")
            if isinstance(node, ast.Import):
                offenders += [
                    f"{path.name}: import {alias.name}"
                    for alias in node.names
                    if alias.name.startswith("idleonwikibot.core.diff")
                ]
    assert offenders == []


@pytest.mark.parametrize(
    "model", _hiding_models(), ids=lambda one: one.__name__
)
def test_a_hidden_field_is_still_exported(model: type[Model]) -> None:
    # The behavioural half. The maintainer's words were "i want it to be ignored
    # in the changelog but not the exports"; a field dropped from `model_dump`
    # would break every consumer reading the JSON, silently and one release
    # later.
    hidden = model.meta_options.hide
    assert hidden, f"{model.__name__} hides nothing, so this asserts nothing"
    # Read off the schema rather than a dump, because the models differ in what
    # they need to be built at all and the claim is about every one of them:
    # the field is still declared, still aliased, still written (the schema of what is written, not read).
    exported = model.model_json_schema(by_alias=True, mode="serialization")["properties"]
    for name in hidden:
        key = model.model_fields[name].alias or name
        assert key in exported, f"{model.__name__}.{name} is hidden and unexported"


def test_an_items_sources_carry_their_hidden_fields_into_the_json() -> None:
    # The same claim on a real row rather than an empty one, because
    # `model_construct` skips validation and an alias could still go astray.
    row = ItemSources(item="Copper", sources=[_source(runtime=True)])
    dumped = json.loads(row.model_dump_json(by_alias=True))
    assert dumped["sources"][0]["origin"] == "MonsterDropRepo"
    assert dumped["sources"][0]["namedBy"] == "Unnamed"
    assert dumped["sources"][0]["runtime"] is True


# ----------------------------------------------------------------------
# hiding reaches a field the row's own model never declares
# ----------------------------------------------------------------------


def test_a_held_models_own_declaration_is_what_binds() -> None:
    # `ItemSources` does not and must not list `ItemSource`'s fields. The model that
    # owns a field is the one that says whether a changelog shows it, so the
    # answer is the same wherever that model is held.
    style = _sources_shown()
    assert "origin" not in style.hidden
    within = style.within("sources")
    assert within is not None
    assert {"origin", "namedBy", "runtime"} <= set(within.hidden)


def test_a_field_holding_no_model_has_no_style_inside_it() -> None:
    style = _sources_shown()
    assert style.within("item") is None


def _sources_shown() -> RowStyle:
    """``ItemSources`` with its ``sources`` shown, to reach the held model's own hiding.

    A changelog hides an item's sources whole (they are a source, bookkeeping by
    name), so the held ``ItemSource``'s declaration is exercised with the list
    shown.
    """
    style = style_of_model(ItemSources, "Source")
    return replace(style, hidden=style.hidden - {"sources"})


def _lines(style: RowStyle, body: dict[str, Any]) -> tuple[list[Any], int]:
    return _new_fields(body, style, limit=None)


def test_a_new_row_leaves_out_the_held_models_hidden_fields() -> None:
    # The page the maintainer called disgusting, in one assertion: `Origin` and
    # `Runtime` were on every source row, addressed to us.
    style = _sources_shown()
    body = json.loads(
        ItemSources(item="Copper", sources=[_source(quantity=1)]).model_dump_json(
            by_alias=True
        )
    )
    lines, hidden = _lines(style, body)
    inside = [one.label for line in lines for one in line.inside for one in one.inside]
    assert "Origin" not in inside
    assert "Named by" not in inside
    assert "Kind" in inside
    assert hidden >= 3


def test_what_is_left_out_is_counted() -> None:
    # `Meta.hide`'s standing guarantee, at a depth it did not previously reach.
    # A field can be left off a page; it cannot be left off silently.
    style = _sources_shown()
    body = json.loads(
        ItemSources(item="Copper", sources=[_source(quantity=1)]).model_dump_json(
            by_alias=True
        )
    )
    _, hidden = _lines(style, body)
    assert hidden == 3  # origin, namedBy and reference; runtime is false and says nothing


def test_the_wiki_page_does_not_count_what_it_leaves_out() -> None:
    # The count is bookkeeping, and the party it is for is us. A reader of a
    # published patch note told "3 more field(s)" learns that three things
    # exist which they are not being shown, and can do nothing with it.
    row = RowLine(kind="added", title="Copper", key="Copper", hidden=3)
    assert "more field(s)" not in changes._row(row)


def test_the_count_still_reaches_the_readers_it_was_written_for() -> None:
    # The guarantee that a field cannot be left out *silently* holds where it
    # does any good: the terminal, the markdown and the app all print it, and
    # the app says outright that the model left it out. Losing all three would
    # be losing the guarantee.
    page = Page(
        kind="data",
        slug="ItemSourceRepo",
        title="Source",
        rows=[RowLine(kind="added", title="Copper", key="Copper", hidden=3)],
    )
    assert "3 more field(s), not shown here" in changelog_render.render_page(page)
    assert any(
        "3 more, not shown" in one for one in changelog_render._row_table(page)
    )
    template = (
        paths.PACKAGE_ROOT / "core/app/templates/changelog_page.html"
    ).read_text(encoding="utf8")
    assert "row.hidden" in template


# ----------------------------------------------------------------------
# a false boolean on a one-sided row
# ----------------------------------------------------------------------


@pytest.mark.parametrize(
    ("value", "printed"),
    [
        (True, True),
        (False, False),
        (0, False),
        (0.0, False),
        (1, True),
        ("", False),
        ([], False),
        ({}, False),
        (None, False),
        ("Drop", True),
        ("0", True),
    ],
)
def test_what_a_one_sided_row_bothers_to_say(value: Any, printed: bool) -> None:
    # A row that arrived whole has no comparison to make, so it says what it
    # *is*, and a value the game left at nothing is not part of what it is. A
    # new nametag was eight lines of `strength: 0` before its two real bonuses.
    # A string is a value somebody wrote, `"0"` included.
    assert _worth_printing(value) is printed


def test_a_field_that_really_moved_to_zero_is_still_a_change() -> None:
    # The other half, and the one that would be a silent loss: a stat nerfed to
    # nothing is the whole news of the patch it happens in. Only a row with no
    # other side reaches `_worth_printing` at all.
    style = _sources_shown()
    del style
    lines = _value_lines("Weapon power", 50, 0, limit=None)
    assert [(one.before, one.after) for one in lines] == [("50", "0")]


def test_a_false_flag_does_not_take_a_line_on_a_new_row() -> None:
    style = _sources_shown()
    body = json.loads(
        ItemSources(item="Copper", sources=[_source(runtime=False)]).model_dump_json(
            by_alias=True
        )
    )
    lines, _ = _lines(style, body)
    inside = [one.label for line in lines for one in line.inside for one in one.inside]
    assert "Runtime" not in inside


# ----------------------------------------------------------------------
# what task A76 guaranteed, still true
# ----------------------------------------------------------------------


def test_a_container_line_does_not_print_what_its_own_children_repeat() -> None:
    # The fault the maintainer's page showed: `Sources [0]` printed the whole
    # object as JSON and then every field of it printed again underneath.
    line = FieldLine(
        label="Sources [0]",
        before="--",
        after='{"kind": "Drop"}',
        inside=(FieldLine(label="Kind", before="--", after="Drop"),),
    )
    drawn = changes._field(line, 1)
    assert '{"kind": "Drop"}' not in drawn
    assert "Kind" in drawn


def test_no_page_carries_an_ellipsis_when_nothing_limits_a_value() -> None:
    # Task A76's guarantee. An elision on a page is a value that looks like a
    # value and is not one, and no amount of hiding is allowed to bring one back.
    style = _sources_shown()
    body = json.loads(
        ItemSources(
            item="Copper",
            sources=[_source(reference="x" * 400)],
        ).model_dump_json(by_alias=True)
    )
    lines, _ = _lines(style, body)
    drawn = "".join(changes._field(one, 1) for one in lines)
    assert "…" not in drawn


# ----------------------------------------------------------------------
# no page carries JSON, at any depth


def test_a_container_inside_a_field_is_opened_too() -> None:
    # `{"id": 0, "name": "Drawing", "order": 2, ...}` reached a page: a map
    # layer written as JSON because the fields of a row that arrived whole were
    # opened once and no further. A value a reader cannot use is not a shorter
    # way of saying it.
    style = _sources_shown()
    del style
    lines = _fields_of(
        {"layers": {"Drawing": {"id": 3, "kind": "MbsInteractiveLayer"}}},
        gone=False,
        limit=None,
    )
    (layers,) = lines
    (drawing,) = layers.inside
    assert drawing.label == "Drawing"
    assert [one.label for one in drawing.inside] == ["Id", "Kind"]


def test_a_list_of_objects_inside_a_field_opens_into_its_elements() -> None:
    lines = _fields_of(
        {"drops": [{"item": "COIN", "chance": 1e-07}]}, gone=False, limit=None
    )
    (drops,) = lines
    (first,) = drops.inside
    assert first.label == "1"
    # And the number inside it is a power of ten, because a millionth is where
    # counting leading zeros stops being something a reader does at a glance.
    assert [(one.label, one.after) for one in first.inside] == [
        ("Item", "COIN"),
        ("Chance", "1x10^-7"),
    ]


def test_a_list_of_scalars_inside_a_field_is_not_opened_twice() -> None:
    # `_numbered` has already written it on the line itself.
    lines = _fields_of({"chances": [1, 2]}, gone=False, limit=None)
    (chances,) = lines
    assert chances.after == "1) 1 \u00b7 2) 2"
    assert chances.inside == ()


# ----------------------------------------------------------------------
# a value that says itself in one sentence


def test_a_drop_is_one_sentence_and_not_four_fragments() -> None:
    # Taken apart a drop is item, chance, quantity and kind, and every one of
    # them is a fragment of the same sentence.
    from idleonwikibot.core.diff.subjects import UNRESOLVED, drop_said
    from idleonwikibot.models._core.drop_kind import DropKind
    from idleonwikibot.models.enemies.drop import Drop

    coin = Drop(item="COIN", chance=0.5, quantity=1100000, kind=DropKind.Coin)
    assert drop_said(coin, UNRESOLVED).said == "1100000x Coins (0.5)"


def test_a_drops_columns_are_read_by_its_own_kind() -> None:
    # The reading is not the shape: all six kinds are the same four columns. A
    # recipe's quantity is an index into an anvil tab and a talent book's packs
    # the talent's number, so reading either as a count gives a plausible wrong
    # number.
    from idleonwikibot.core.diff.subjects import UNRESOLVED, drop_said
    from idleonwikibot.models._core.drop_kind import DropKind
    from idleonwikibot.models.enemies.drop import Drop

    recipe = Drop(item="SmithingRecipes1", chance=0.008, quantity=27, kind=DropKind.Recipe)
    assert "27x" not in drop_said(recipe, UNRESOLVED).said
    table = Drop(item="DropTable14", chance=0.6, quantity=1, kind=DropKind.SubTable)
    assert drop_said(table, UNRESOLVED).said == "DropTable14 (0.6)"


def test_a_sentence_says_what_it_is_about_so_a_page_can_draw_it() -> None:
    # The name travels beside the sentence rather than inside it, so the wiki
    # can put its own template where the name sits without parsing the sentence
    # back apart -- and the terminal, which has no templates, loses nothing.
    from idleonwikibot.core.diff.subjects import UNRESOLVED, drop_said
    from idleonwikibot.models._core.drop_kind import DropKind
    from idleonwikibot.models.enemies.drop import Drop

    said = drop_said(
        Drop(item="Coral5", chance=0.001, quantity=1, kind=DropKind.Item), UNRESOLVED
    )
    assert said.shown == "Coral5"
    assert said.kind is SubjectKind.Item
    line = FieldLine(
        label="Drops [0]", before="--", after=said.said, subject=(None, said)
    )
    assert "{{ItemDisplay|Coral5}}" in changes._field(line, 1)


def test_each_side_is_drawn_from_its_own_subject() -> None:
    # A drop whose item moved names a different thing either side of the arrow,
    # and drawing one of them twice would report a change that did not happen.
    line = FieldLine(
        label="Drops [4]",
        before="Carrotman Mask (0.001)",
        after="Fudd Hat (0.001)",
        subject=(
            Subject(said="Carrotman Mask (0.001)", shown="Carrotman Mask", kind=SubjectKind.Item),
            Subject(said="Fudd Hat (0.001)", shown="Fudd Hat", kind=SubjectKind.Item),
        ),
    )
    drawn = changes._field(line, 1)
    assert "{{ItemDisplay|Carrotman Mask}}" in drawn
    assert "{{ItemDisplay|Fudd Hat}}" in drawn


def test_a_model_with_no_sentence_is_still_written_as_its_fields() -> None:
    # `ItemSource.render` is a one-line summary that drops the chance and the
    # quantity, so a source is not in the table: using it would hide two fields
    # with no declaration and no count.
    from idleonwikibot.core.diff.subjects import SAID
    from idleonwikibot.models.items.item_source import ItemSource as ItemSourceModel

    assert ItemSourceModel not in SAID


class _Hidden(Model):
    secret: str = ""
    other: str = ""

    class Meta:
        match_on = "secret"
        hide = ("secret", "other")


class _AllHidden(Model):
    name: str = ""
    held: list[_Hidden] = []

    class Meta:
        match_on = "name"


def test_a_container_whose_fields_are_all_hidden_is_dropped_not_dumped() -> None:
    # It opens into nothing exactly when everything inside it was hidden, and a
    # container's own value is a line of JSON -- so falling back to it would put
    # back the thing the opening exists to remove. The row's count still reports
    # the fields.
    style = style_of_model(_AllHidden, "All hidden")
    lines, hidden = _new_fields(
        {"name": "A row", "held": [{"secret": "engine", "other": "noise"}]},
        style,
        limit=None,
    )
    assert lines == []
    assert hidden == 2


# ----------------------------------------------------------------------
# a block that is the row is written on the row


class _Block(Model):
    speed: int = 0
    defence: int = 0


class _Rowed(Model):
    name: str = ""
    details: _Block | None = None
    other: str = ""

    class Meta:
        match_on = "name"
        lift = ("details",)


def test_a_lifted_block_is_written_on_the_row() -> None:
    # `Details` is a heading this project put between the reader and every
    # field under it. The block is what the row is.
    style = style_of_model(_Rowed, "Rowed")
    lines, _ = _new_fields(
        {"name": "Verminous", "details": {"speed": 4, "defence": 1}, "other": "kept"},
        style,
        limit=None,
    )
    assert [one.label for one in lines] == ["Speed", "Defence", "Other"]


def test_a_lifted_block_that_moved_is_written_on_the_row_too() -> None:
    # A changed row and an arrived one have to read the same way, so the lift
    # is asked as the label is made rather than as a pass over the finished
    # lines. Without it the block is a heading of its own on one side and not
    # on the other.
    style = style_of_model(_Rowed, "Rowed")
    lines = _inside(
        {"details": {"speed": 3, "defence": 1}, "other": "same"},
        {"details": {"speed": 4, "defence": 1}, "other": "same"},
        within=_Within(style),
    )
    assert [one.label for one in lines] == ["Speed"]


# a wrapper holding one thing is written as the thing


class _Wrapped(Model):
    drops: list[str] = []


class _Wrapper(Model):
    name: str = ""
    drops: _Wrapped | None = None

    class Meta:
        match_on = "name"


def test_a_wrapper_holding_one_thing_is_written_as_the_thing() -> None:
    # `Enemy.drops` holds a drop table whose own field is also `drops`, so the
    # page said `Drops` and then `Drops` again with nothing in between. 3.0
    # unwrapped exactly this by hand -- "Remove the Drop: Drop: [] iteration".
    style = style_of_model(_Wrapper, "Wrapper")
    (line,) = _collapsed(
        _new_fields(
            {"name": "Verminous", "drops": {"drops": ["a", "b"]}}, style, limit=None
        )[0]
    )
    # One line, headed once. A list of scalars is a value rather than a block,
    # so what the collapse leaves is the numbered list on the line itself.
    assert line.label == "Drops"
    assert line.after == "1) a · 2) b"


def test_a_wrapper_whose_child_is_named_keeps_both_names() -> None:
    (line,) = _collapsed(
        (FieldLine(
            label="Grants",
            before=ABSENT,
            after=ABSENT,
            inside=(FieldLine(label="1", before="", after="one"),),
        ),)
    )
    assert line.label == "Grants 1"
    assert line.after == "one"


# nothing repeats the heading, and an internal name is never written


class _Held(Model):
    name: str = ""
    other: str = ""


class _Headed(Model):
    name: str = ""
    held: _Held | None = None

    class Meta:
        match_on = "name"


def test_a_nested_field_that_repeats_the_heading_is_not_written() -> None:
    # A monster's `Details` carried its own `Name` under a heading that was
    # already that name. Dropped by value rather than by field, because at that
    # depth nothing declares which field the heading came from -- and a value
    # equal to the heading says what the reader has just read whatever it is
    # called.
    style = style_of_model(_Headed, "Headed")
    lines, _ = _new_fields(
        {"name": "Verminous", "held": {"name": "Verminous", "other": "kept"}},
        style,
        limit=None,
    )
    (held,) = lines
    assert [one.label for one in held.inside] == ["Other"]


def test_a_heading_field_holding_a_list_does_not_crash_the_page() -> None:
    # An archived row is whatever shape its capture wrote, and a field a model
    # now calls a name was a list of them in an earlier format. `--at-the-time`
    # over 1.19 -> 1.20a raised `unhashable type: 'list'` on one, killing the
    # whole run over a value it was about to discard.
    style = style_of_model(_Headed, "Headed")
    lines, _ = _new_fields(
        {"name": ["Verminous", "Verminous Jr"], "held": {"other": "kept"}},
        style,
        limit=None,
    )
    # `name` is the field the row is headed by, so it is not written again --
    # which is the point: the run gets that far instead of dying on the way.
    assert [one.label for one in lines] == ["Held"]


def test_an_internal_name_is_never_written() -> None:
    # An address rather than a fact. Where it is the row's key the heading
    # carries it; where it is nested, the same object carries the name a reader
    # knows -- `GrasslandaTown` under a heading that says Blunder Hills tells
    # them nothing they can act on.
    lines = _fields_of(
        {"internalName": "GrasslandaTown", "name": "Blunder Hills"},
        gone=False,
        limit=None,
    )
    assert [one.label for one in lines] == ["Name"]


def test_a_list_the_model_says_is_one_value_writes_one_value() -> None:
    # A monster's attack is written as a list of two: every one of the 409 has
    # exactly two and the second is 1 on 398 of them. Printing both puts a
    # number on the page that means nothing.
    from idleonwikibot.models.enemies.monster import Monster

    assert Monster.meta_options.first_only == ("damages",)
    style = style_of_model(Monster, "Monster")
    assert "damages" in style.first_only


def test_money_is_drawn_by_its_amount_and_not_by_a_name() -> None:
    # A coin drop names nothing at all, and the wiki's own coin template takes
    # the amount and draws the denominations it comes to. So what a renderer
    # replaces (`69x Coins`) and what it hands the template (`69`) are not the
    # same text -- which is the whole reason a subject carries both.
    from idleonwikibot.core.diff.subjects import UNRESOLVED, drop_said
    from idleonwikibot.models._core.drop_kind import DropKind
    from idleonwikibot.models.enemies.drop import Drop

    said = drop_said(
        Drop(item="COIN", chance=0.5, quantity=69, kind=DropKind.Coin), UNRESOLVED
    )
    assert said.said == "69x Coins (0.5)"
    assert said.shown == "69x Coins"
    assert said.argument == "69"
    assert said.kind is SubjectKind.Coins

    line = FieldLine(
        label="Drops [0]", before="--", after=said.said, subject=(None, said)
    )
    assert said.odds == " (0.5)" and said.chance == "0.5"
    assert "{{Coindisplay|69}} ({{Chancedisplay|0.5}})" in changes._field(line, 1)


def test_a_subject_that_is_its_own_argument_says_so_once() -> None:
    # An item's name is both the text replaced and the template's argument, and
    # writing it twice at every call site is how the two drift apart.
    assert Subject(said="Fudd Hat (0.001)", shown="Fudd Hat").argument == "Fudd Hat"


def test_a_card_is_named_by_the_card_and_not_by_the_item_table() -> None:
    # Every one of the 278 cards is called `DONTFILL` in the item table -- the
    # developer's placeholder -- and the name a reader knows is on the card's
    # own row. `{{ItemDisplay|DONTFILL}}` reached a page before this.
    from idleonwikibot.core.diff.subjects import drop_said
    from idleonwikibot.models._core.drop_kind import DropKind
    from idleonwikibot.models.enemies.drop import Drop

    class _Cards:
        def item_name(self, internal: str) -> str:
            return "DONTFILL"

        def card_name(self, internal: str) -> str:
            return "Verminous Card"

        def recipe_at(self, tab: int, position: int) -> str:
            return ""

        def talent_at(self, index: int) -> str:
            return ""

    said = drop_said(
        Drop(item="CardsZ27", chance=1e-07, quantity=1, kind=DropKind.Card), _Cards()
    )
    assert said.said == "Verminous Card (1x10^-7)"
    assert said.shown == "Verminous Card"


@pytest.mark.parametrize(
    ("chance", "written"),
    [(0, ""), (1, ""), (0.5, " (0.5)"), (1e-07, " (1x10^-7)"), (2, " (2)")],
)
def test_odds_that_say_nothing_are_not_written(chance: float, written: str) -> None:
    # Zero and one are not odds. A coin's chance is 0 because coins are not
    # rolled at all, and `(0)` beside them reads as *never drops* -- the
    # opposite of true. A one is the other end: a drop already listed is assumed
    # to fall, and the number only adds a decimal point.
    from idleonwikibot.core.diff.subjects import _chance
    from idleonwikibot.models._core.drop_kind import DropKind
    from idleonwikibot.models.enemies.drop import Drop

    assert _chance(Drop(item="x", chance=chance, quantity=1, kind=DropKind.Item)) == written


def test_a_changed_row_with_nothing_left_to_show_is_not_listed() -> None:
    # A heading that says something happened and refuses to say what is the
    # fault `_new_fields` was written to end, arriving from the other side. On
    # 1.19 -> 1.20 it was 14 rows: eleven tome lines whose interface position
    # moved, an enemy's navigation, and a portal's scene id from both sides.
    page = Page(
        kind="data",
        slug="EnemyRepo",
        title="Enemy",
        rows=[
            RowLine(
                kind="changed", title="Sovereign Emperor", key="Boss6C", hidden=1
            )
        ],
    )
    assert "Sovereign Emperor" not in changes.page_text(page)


def test_a_row_that_arrived_keeps_its_heading_whatever_else_it_has() -> None:
    # That it exists at all is the news. `RoyalMaps` arrived on 1.19 -> 1.20
    # with every field it has either hidden or empty, and a page saying a game
    # attribute is new has said the whole of what happened.
    page = Page(
        kind="data",
        slug="GameAttributeRepo",
        title="Game Attribute",
        rows=[RowLine(kind="added", title="", key="RoyalMaps", hidden=1)],
    )
    assert "RoyalMaps" in changes.page_text(page)


# ----------------------------------------------------------------------
# the pages are written by the run that made the capture


def test_capturing_a_build_writes_its_wiki_changelog_pages() -> None:
    # A page somebody has to remember to generate is a page that goes missing. The comparison step of
    # `run_update` writes them; read off the code, because the failure this guards is the call being dropped.
    from idleonwikibot.core.store import build_comparison, update_state

    assert "_wiki_pages(" in inspect.getsource(build_comparison.compare)
    assert "wiki_pages" in update_state.UpdateResult.__dataclass_fields__


def test_the_pages_a_capture_wrote_are_reported_by_name() -> None:
    # A person deciding whether to upload wants to see which pages a patch
    # produced, not how many.
    from idleonwikibot.core.cli import update as command

    assert "page_lines" in command.report.__code__.co_names
    assert "wiki_pages" in command.report.__code__.co_names


def test_the_root_those_pages_are_named_under_comes_from_the_writer() -> None:
    # Not from a page. A changelog page is filed `<Category>/<Repo>.txt`, so the
    # first page's parent is that page's category, and 1.21's other seven
    # categories all raised against it -- after every one of its 24 pages had
    # been written correctly.
    from idleonwikibot.core.store import build_comparison, update_state

    assert "wiki_root" in update_state.UpdateResult.__dataclass_fields__
    assert "folder_of" in build_comparison._wiki_pages.__code__.co_names


def test_a_curve_is_one_sentence_and_not_three_columns() -> None:
    # `Func decay`, `X1 60`, `X2 100` say nothing apart, and the coefficients
    # mean different things under different functions -- `x2` is a rate under
    # `add` and an interval under `intervalAdd`. `models.formula` already reads
    # every function it knows into English, so the three are that one reading.
    from idleonwikibot.core.diff.subjects import UNRESOLVED, scaling_said
    from idleonwikibot.models._core.common.scaling import Scaling

    said = scaling_said(Scaling(func="decay", x1=60, x2=100), UNRESOLVED).said
    assert said == "approaches 60, half of it at level 100 (decay)"
    # The function is kept beside the reading, so the line is still traceable
    # to the row the game shipped.
    interval = scaling_said(Scaling(func="intervalAdd", x1=5, x2=20), UNRESOLVED)
    assert interval.said == "5, plus 1 every 20 levels (intervalAdd)"


def test_a_curve_nobody_has_read_is_written_as_the_game_writes_it() -> None:
    # A sentence invented for a function `formula` has no branch for would be
    # this project putting words in the game's mouth; `newCurve(1, 0)` is a
    # reference a reader can look up. A function read from the game's code
    # (`addDECAY`) is said in words.
    from idleonwikibot.core.diff.subjects import UNRESOLVED, scaling_said
    from idleonwikibot.models._core.common.scaling import Scaling

    assert scaling_said(Scaling(func="newCurve", x1=1, x2=0), UNRESOLVED).said == "newCurve(1, 0)"
    said = scaling_said(Scaling(func="addDECAY", x1=1, x2=0), UNRESOLVED).said
    assert said == "1 per level to level 50,000, then slowing (addDECAY)"


def test_add_decay_is_the_games_curve() -> None:
    from idleonwikibot.models._core.formula import DECAY_KNEE, evaluate

    assert evaluate("addDECAY", 4, 0, 100) == 400
    assert evaluate("addDECAY", 4, 0, DECAY_KNEE) == 4 * DECAY_KNEE
    assert 4 * DECAY_KNEE < evaluate("addDECAY", 4, 0, DECAY_KNEE + 10_000) < 8 * DECAY_KNEE


def test_a_number_past_a_doubles_reach_is_a_power_of_ten() -> None:
    # The game's own source says `2e33` for the Ancientfish's health. Parsed to
    # a double and printed as an integer that is 34 digits, every one past the
    # 16th an artefact of the parse rather than anything the game wrote.
    from idleonwikibot.core.wiki.values import reading

    assert reading(2e33) == "2x10^33"
    assert reading(1999999999999999891150461974085632) == "2x10^33"
    assert reading(2.5e19) == "2.5x10^19"


def test_a_chance_too_small_to_count_zeros_is_a_power_of_ten() -> None:
    # 991 numbers in the export are smaller than a millionth and every one of
    # them is a drop chance, down to `1e-9`. At a millionth and above the zeros
    # can still be taken in at a glance, so that is where the line sits.
    from idleonwikibot.core.wiki.values import reading

    assert reading(2e-9) == "2x10^-9"
    assert reading(0.000001) == "0.000001"
    assert reading(0.001) == "0.001"


def test_a_template_argument_stays_positional() -> None:
    # `Coindisplay` works out which denominations an amount comes to, so what
    # it is handed has to be a number it can do arithmetic on -- unlike the
    # sentence beside it, which is only ever read.
    from idleonwikibot.core.diff.subjects import UNRESOLVED, drop_said
    from idleonwikibot.models._core.drop_kind import DropKind
    from idleonwikibot.models.enemies.drop import Drop

    coin = Drop(item="COIN", chance=0, quantity=1100000, kind=DropKind.Coin)
    assert drop_said(coin, UNRESOLVED).argument == "1100000"


def test_an_npcs_placement_is_ours_and_is_not_a_patch_note() -> None:
    # `derived_maps` is worked out here from the game's data and `evidence`
    # records what the working rested on. A note saying an NPC gained a map
    # with `Evidence: actor` reports this project's inference as the game's
    # news. Still exported; just not published as a change.
    from idleonwikibot.models.npcs.npc import Npc

    assert "derived_maps" in Npc.meta_options.hide


# ----------------------------------------------------------------------
# bookkeeping fields: hidden by their name, confirmed by their model
# ----------------------------------------------------------------------


def _reachable() -> list[type[Model]]:
    """Every model a repository's rows or a view's reach: roots, their subclasses, held models."""
    seen: set[type[Model]] = set()
    queue = [*(repo.model_class() for repo in all_repositories()), *defined_in(views, Model)]
    while queue:
        model = queue.pop()
        if model in seen:
            continue
        seen.add(model)
        queue.extend(descendants(model))
        queue.extend(_held_models(model).values())
    return sorted(seen, key=lambda one: one.__name__)


def test_every_bookkeeping_field_is_confirmed_by_its_model() -> None:
    undecided = {model.__name__: unconfirmed(model) for model in _reachable() if unconfirmed(model)}
    assert not undecided, (
        "these fields are named as bookkeeping (presentation.INTERNAL_KINDS); "
        "list each in its model's Meta.hide, or Meta.show where a player reads it: "
        f"{undecided}"
    )


@pytest.mark.parametrize(
    ("name", "named"),
    [("index", True), ("map_index", True), ("companion_id", True), ("x_pos", True),
     ("key_quantity", True), ("indexed", False), ("cost", False), ("x1", False)],
)
def test_bookkeeping_is_read_from_whole_words(name: str, named: bool) -> None:
    assert internal(name) is named


class _Kept(Model):
    index: int
    slot_count: int

    class Meta:
        show = ("slot_count",)


def test_the_rule_hides_and_a_model_shows() -> None:
    style = style_of_model(_Kept, "Kept")
    assert "index" in style.hidden
    assert "slotCount" not in style.hidden


class _Rule(Model):
    base: int
    row: int

    class Meta:
        hide = ("row",)


class _Rules(Model):
    rules: dict[str, _Rule]


def test_a_mapping_of_models_carries_the_models_hiding() -> None:
    style = style_of_model(_Rules, "Rules")
    inner = style.within("rules")
    assert inner is not None and inner.by_key
    value = inner.within("coral_reef.max_level")
    assert value is not None and "row" in value.hidden and not value.by_key
