"""A subject declared in Python: what it publishes for the generic table to draw.

Checked on literal rows, so it holds without a build extracted. What each
declared subject publishes on a real build is `test_declared_subjects.py`.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field, Noted
from idleonwikibot.core.wiki.part import Part, UnknownField, said, shown_name
from idleonwikibot.core.wiki.subject import Board, LevelBox, Subject, Table, discover
from idleonwikibot.core.wiki.subject_values import expanded

ROWS = [
    {"name": "Kinesis", "level": 0, "text": "Gives_1_Divinity", "odds": [0.01, 0.5], "costs": [1.0, 49.0],
     "parts": [{"item": "Copper Ore", "count": 2}], "currency": "Bits"},
    {"name": "Chakra", "level": 5, "text": "Gives_2_Divinity", "odds": [0.01, 0.5], "costs": [4.0, 180.0],
     "parts": [], "currency": "Coins"},
]


class Styles(Subject):
    """A subject over literal rows."""

    styles = Table(
        "every_style", key="name", caption="Styles",
        columns=[
            col.picture("Style", file="Style {position} {name}.png", size=57),
            col.amount("Level Requirement", "level", id="lvl"),
            col.text("Description", "text"),
        ],
    )

    def every_style(self) -> list[dict[str, Any]]:
        return ROWS

    def level(self, row: dict[str, Any]) -> int:
        # A method of the subject is read before the row's own field of that name.
        return int(row["level"]) * 10

    def module_keys(self) -> dict[str, Any]:
        return {"styles": [{"name": one["name"]} for one in ROWS]}


def _payload(subject: type[Subject]) -> dict[str, Any]:
    published: dict[str, Any] = json.loads(subject(None, "1.22").page().text)  # type: ignore[arg-type]
    return published


def test_rows_sit_inside_their_declaration_beside_the_old_keys() -> None:
    # An unconverted module still reads `styles` from the same page; the
    # declared rows cannot clash with it, so it keeps drawing until it is switched.
    payload = _payload(Styles)
    assert payload["styles"] == [{"name": "Kinesis"}, {"name": "Chakra"}]
    declared = payload["_tables"]["styles"]
    assert (declared["key"], declared["caption"]) == ("name", "Styles")
    assert [one["id"] for one in declared["columns"]] == ["style", "lvl", "text"]
    assert declared["notes"] == {"page": "Data:Styles Notes", "template": "TableNote"}


def test_a_field_is_the_subjects_method_before_the_rows_own() -> None:
    rows = _payload(Styles)["_tables"]["styles"]["rows"]
    assert [one["level"] for one in rows] == [0, 50]


def test_a_field_neither_has_is_refused() -> None:
    class Broken(Subject):
        broken = Table("every_style", key="name", columns=[col.amount("Price", "price")])

        def every_style(self) -> list[dict[str, Any]]:
            return ROWS

    # A column reading nothing is a mistake in the declaration, never a blank cell.
    with pytest.raises(UnknownField, match="price"):
        Broken(None, "1.22").payload()  # type: ignore[arg-type]


def test_a_picture_is_named_by_its_rule_beside_the_rows_fields() -> None:
    # Published as <id>_file, never over the field it is named from: a god's
    # picture is drawn from the god's name, and the name stays the key.
    rows = _payload(Styles)["_tables"]["styles"]["rows"]
    assert [one["style_file"] for one in rows] == ["Style 1 Kinesis.png", "Style 2 Chakra.png"]
    assert [one["name"] for one in rows] == ["Kinesis", "Chakra"]


def test_a_rows_own_position_field_is_read_before_its_place() -> None:
    # An article's position= filter reads the row's field; a row with none is numbered by its place.
    class Placed(Subject):
        placed = Table("placed_rows", key="name", filters=("position",),
                       columns=[col.picture("Style", file="Style {position}.png")])

        def placed_rows(self) -> list[dict[str, Any]]:
            return [{"name": "Kinesis", "position": 0}, {"name": "Chakra", "position": 7}]

    rows = _payload(Placed)["_tables"]["placed"]["rows"]
    assert [(one["position"], one["style_file"]) for one in rows] == [(0, "Style 0.png"), (7, "Style 7.png")]


def test_game_text_is_published_with_its_underscores_made_spaces() -> None:
    rows = _payload(Styles)["_tables"]["styles"]["rows"]
    assert rows[0]["text"] == "Gives 1 Divinity"


class Offerings(Subject):
    offerings = Table(
        "every_row", key="name", collapsible=True,
        columns=[
            col.spread("costs", heads="odds", head=lambda odds: f"{odds * 100:g}%", each=col.amount, id="c"),
            col.list_of("Parts", "parts", col.item(field="item", quantity=col.amount(field="count"))),
            col.costs("Price", formula="formula", today=col.price(field="total", currency=Field("currency"))),
            col.template("Icon", "Icons", "{name}", size=20),
        ],
    )

    def every_row(self) -> list[dict[str, Any]]:
        return ROWS

    def formula(self, row: dict[str, Any]) -> str:
        return f"{row['level']} * L"

    def total(self, row: dict[str, Any]) -> int:
        return 100 + int(row["level"])


def test_a_spread_is_headed_by_the_first_rows_list() -> None:
    declared = _payload(Offerings)["_tables"]["offerings"]
    spread = declared["columns"][0]
    assert (spread["kind"], spread["id"], spread["heads"]) == ("spread", "c", ["1%", "50%"])
    # A whole float is written as an integer: 49.0 reaches a page as 49.
    assert declared["rows"][0]["costs"] == [1, 49]


def test_a_list_of_records_publishes_each_entry_as_a_row() -> None:
    rows = _payload(Offerings)["_tables"]["offerings"]["rows"]
    assert rows[0]["parts"] == [{"item": "Copper Ore", "count": 2}]
    assert rows[1]["parts"] == []


def test_an_option_read_per_row_is_published_and_declared_as_a_field() -> None:
    declared = _payload(Offerings)["_tables"]["offerings"]
    costs = declared["columns"][2]
    assert costs["formula"] == {"field": "formula"}
    assert costs["today"]["currency"] == {"field": "currency"}
    assert [(one["formula"], one["total"], one["currency"]) for one in declared["rows"]] == [
        ("0 * L", 100, "Bits"), ("5 * L", 105, "Coins")]


def test_a_template_publishes_the_fields_its_arguments_name() -> None:
    declared = _payload(Offerings)["_tables"]["offerings"]
    template = declared["columns"][3]
    assert (template["template"], template["args"], template["named"]) == ("Icons", ["{name}"], {"size": "20"})
    assert declared["rows"][0]["name"] == "Kinesis"


def test_a_table_option_left_at_its_default_is_not_published() -> None:
    declared = _payload(Offerings)["_tables"]["offerings"]
    assert declared["collapsible"] is True
    assert "sortable" not in declared and "level" not in declared and "head" not in declared


class Presses(Subject):
    presses = Table(
        "every_row", key="name", range="level", intro="intro_line", footer="Each level pays once.",
        footer_form="small",
        columns=[
            col.plain("Name", "name", noted=Noted("name", table="bonuses", key="currency")),
            col.link("Page", "name", to=Noted("link")),
        ],
    )

    def every_row(self) -> list[dict[str, Any]]:
        return ROWS

    def intro_line(self, rows: list[dict[str, Any]]) -> str:
        return f"{len(rows)} presses."


def test_a_note_argument_is_declared_and_its_key_field_published() -> None:
    declared = _payload(Presses)["_tables"]["presses"]
    name, page = declared["columns"]
    assert name["noted"] == {"note": "name", "table": "bonuses", "key": "currency"}
    assert page["to"] == {"note": "link"}
    # The note is read by the row's currency, so the currency is published.
    assert [one["currency"] for one in declared["rows"]] == ["Bits", "Coins"]


def test_lines_around_a_table_and_its_range_field_are_published() -> None:
    declared = _payload(Presses)["_tables"]["presses"]
    # A subject method named as the intro is given the rows.
    assert (declared["intro"], declared["footer"], declared["footer_form"]) == (
        "2 presses.", "Each level pays once.", "small")
    assert declared["range"] == "level"
    assert [one["level"] for one in declared["rows"]] == [0, 5]


class Squares(Subject):
    grid = Board(
        "squares", key="square", row="row", column="column", label="label", id="grid", compact=True,
        level_box=LevelBox("box", "most", parts=1),
        body=[col.plain(field="name", bold=True), col.amount(field="most", before="Max: ", small=True)],
    )

    def squares(self) -> list[dict[str, Any]]:
        return [{"square": 3, "row": 0, "column": 1, "label": "B1", "box": "grid3", "most": 5, "name": "Eye"}]


def test_a_board_publishes_each_cards_place_and_level_box() -> None:
    declared = _payload(Squares)["_tables"]["grid"]
    assert (declared["board"], declared["id"], declared["compact"]) == (True, "grid", True)
    assert declared["levelBox"] == {"name": "box", "max": "most", "parts": 1}
    assert declared["rows"] == [{"square": 3, "row": 0, "column": 1, "label": "B1", "box": "grid3", "most": 5,
                                 "name": "Eye"}]


def test_a_kind_refuses_an_option_it_does_not_know() -> None:
    # An option the Lua ignores would be published and silently do nothing.
    with pytest.raises(TypeError, match="sise"):
        col.picture("Style", file="x.png", sise=57)


def test_two_kinds_cannot_share_a_name() -> None:
    with pytest.raises(TypeError, match="amount"):
        type("Again", (Part,), {"kind": "amount"})


def test_said_refuses_a_value_it_cannot_publish() -> None:
    with pytest.raises(TypeError):
        said(object())
    assert said({"a": [1.0, 2.5, "x_y"]}) == {"a": [1, 2.5, "x y"]}


def test_a_name_in_capitals_is_shown_with_capital_initials() -> None:
    # The rule Module:GameTable's p.name draws by; a table keyed by its shown
    # name keys its level boxes by it, so the two copies must agree.
    assert shown_name("TRUE ZEN") == "True Zen"
    assert shown_name("GRIMOIRE III") == "Grimoire III"
    assert shown_name("Kinesis of the Wind") == "Kinesis of the Wind"


def test_empty_columns_names_a_column_no_row_fills() -> None:
    class Sparse(Subject):
        sparse = Table("every_row", key="name", columns=[col.amount("Level", "level"), col.plain("Gap", "gap")])

        def every_row(self) -> list[dict[str, Any]]:
            return [{"name": "a", "level": 1, "gap": None}, {"name": "b", "level": 2, "gap": ""}]

    assert Sparse(None, "1.22").empty_columns() == ["sparse.gap"]  # type: ignore[arg-type]


def test_a_column_that_may_be_blank_says_why_and_is_kept() -> None:
    gap = col.plain("Gap", "gap", may_be_blank="nothing is on offer some days")

    class Daily(Subject):
        daily = Table("every_row", key="name", columns=[col.amount("Level", "level"), gap, col.plain("Other", "other")])

        def every_row(self) -> list[dict[str, str | int | None]]:
            return [{"name": "a", "level": 1, "gap": None, "other": None}]

    subject = Daily(None, "1.22")  # type: ignore[arg-type]
    assert subject.empty_columns() == ["daily.other"]
    declared = gap.declaration(lambda _row, _name: None, [])
    assert declared == col.plain("Gap", "gap").declaration(lambda _row, _name: None, [])


def test_discovery_finds_each_subject_once_in_its_own_module(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # A subject imported into another module is that module's import, not a
    # second subject: published twice, it would be two pages under one title.
    package = tmp_path / "declared_here"
    package.mkdir()
    (package / "__init__.py").write_text("", encoding="utf-8")
    (package / "alpha.py").write_text(
        "from idleonwikibot.core.wiki.subject import Subject\n\nclass Alpha(Subject):\n    pass\n",
        encoding="utf-8")
    (package / "beta.py").write_text(
        "from declared_here.alpha import Alpha\nfrom idleonwikibot.core.wiki.subject import Subject\n\n"
        "class Beta(Subject):\n    notes = 'Data:Beta notes'\n", encoding="utf-8")
    monkeypatch.syspath_prepend(str(tmp_path))
    imported = __import__("declared_here")
    assert isinstance(imported, ModuleType)
    found = discover(imported)
    assert [one.__name__ for one in found] == ["Alpha", "Beta"]
    assert (found[0].title(), found[0].notes_page()) == ("Module:Alpha/data.json", "Data:Alpha Notes")
    assert found[1].notes_page() == "Data:Beta notes"
    for name in ("declared_here", "declared_here.alpha", "declared_here.beta"):
        sys.modules.pop(name, None)


class Tiers(Subject):
    """Two worlds' tiers: the world's name the same on every row of a world, the
    unit on every row, and each tier's costs a list of single values."""

    tiers = Table(
        "tier_rows", key="tier", filters=("world",),
        columns=[
            col.plain("World", "world_name"),
            col.plain("Unit", "unit"),
            col.spread("costs", heads=["1", "2"], each=col.amount(field="cost"), id="c"),
            col.spread("icons", heads=["1", "2"], each=col.template(None, "Icons", "{icon}", field="icon"), id="i"),
        ],
    )

    def tier_rows(self) -> list[dict[str, Any]]:
        return [{"tier": f"{world}-{at}", "world": world, "world_name": f"World {world}", "unit": "Gems",
                 "costs": [{"cost": at}, {"cost": None}], "icons": [{"icon": "Gem"}]}
                for world in (1, 2) for at in (1, 2)]


def test_fields_the_same_on_every_row_or_a_calls_rows_are_published_once() -> None:
    declared = _payload(Tiers)["_tables"]["tiers"]
    assert declared["constant"] == {"unit": "Gems", "icons": [{"icon": "Gem"}]}
    # Keyed after an =: a key that read as a number would load in Lua as a list.
    assert declared["shared"] == {"by": ["world"], "values": {"=1": {"world_name": "World 1"},
                                                               "=2": {"world_name": "World 2"}}}
    assert declared["rows"][0] == {"tier": "1-1", "world": 1, "costs": [1, {"cost": None}]}
    # Read back as Module:GameTable reads them; a template reads its arguments from the record.
    assert expanded(declared)[3] == {"tier": "2-2", "world": 2, "world_name": "World 2", "unit": "Gems",
                                     "costs": [2, {"cost": None}], "icons": [{"icon": "Gem"}]}
