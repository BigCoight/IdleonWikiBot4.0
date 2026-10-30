"""A subject laid out by its own module: the data page holds the data, the module the look.

Checked on literal rows, so it holds without a build extracted. What a layout
draws is checked against the live wiki by rendering, not here.
"""

from __future__ import annotations

import json
from typing import Any

import pytest

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.module_layout import layouts, lua, module_doc, module_source
from idleonwikibot.core.wiki.notes import NoteCall, audit
from idleonwikibot.core.wiki.subject import AtLevel, Subject, Table, Tabs
from idleonwikibot.models._core.base import Model

MOBS = [
    {"world": 1, "name": "Green Mushroom", "gene": "Fighter", "normal_file": "Green Mushroom Walking.gif"},
    {"world": 1, "name": "Squirrel", "gene": None, "normal_file": "Squirrel Walking.gif"},
    {"world": 2, "name": "Frog", "gene": "Forager", "normal_file": "Frog Walking.gif"},
]


class Pets(Subject):
    """Data-only tables: their module lays them out."""

    mobs = Table("mob_rows", key="name", filters=("world",), pictures=("normal_file",), values="mob_values")

    def mob_rows(self) -> list[dict[str, Any]]:
        return MOBS

    def mob_values(self) -> dict[str, Any]:
        return {"levelCost": "pow(1.1, L)"}


class Drawn(Subject):
    """A subject whose tables are still drawn from the data page's own layout."""

    mobs = Table(
        "mob_rows", key="name", caption="Unlockable Mobs", collapsible=True, tabs=Tabs("world", "World {value}"),
        at_level=AtLevel("mobLevel", "Mob LV", (("Cost", "pow(1.1, L)"),)),
        columns=[
            col.plain("Name", "name"),
            col.picture("Normal", file="{name} Walking.gif", size=48, link=False, id="normal"),
            col.template("Genetic", "Icons", "{gene} Genetics", id="gene", field="gene", text="{gene}",
                         then=[col.plain(field="world", before=" (", after=")")]),
        ],
    )

    def mob_rows(self) -> list[dict[str, Any]]:
        return MOBS


def _declared(subject: type[Subject]) -> dict[str, Any]:
    published: dict[str, Any] = json.loads(subject(None, "1.22").page().text)  # type: ignore[arg-type]
    declared: dict[str, Any] = published["_tables"]["mobs"]
    return declared


def test_a_data_only_table_publishes_its_rows_and_no_layout() -> None:
    declared = _declared(Pets)
    assert set(declared) == {"key", "filters", "notes", "values", "rows", "fields"}
    assert declared["values"] == {"levelCost": "pow(1.1, L)"}
    # A mapping's every field is published; the list of fields names them all.
    assert declared["fields"] == ["gene", "name", "normal_file", "world"]
    assert declared["rows"][0] == MOBS[0]


def test_a_data_only_table_s_values_are_published_as_written() -> None:
    # An identifier keeps its underscores, as a row's text does: a module
    # compares `pick == 'class_level'`.
    class Gifts(Subject):
        mobs = Table("mob_rows", key="name", values="gift_values")

        def mob_rows(self) -> list[dict[str, Any]]:
            return MOBS

        def gift_values(self) -> dict[str, Any]:
            return {"bands": [{"pick": "class_level", "per": 33.0}]}

    assert _declared(Gifts)["values"] == {"bands": [{"pick": "class_level", "per": 33}]}


class Mob(Model):
    """A row model, read by its fields."""

    name: str


def test_a_data_only_table_of_repository_rows_names_its_fields() -> None:
    class Objects(Subject):
        mobs = Table("mob_rows", key="name")

        def mob_rows(self) -> list[Model]:
            return [Mob(name="Frog")]

    with pytest.raises(TypeError, match="needs fields="):
        _declared(Objects)


def test_the_bot_still_lists_a_data_only_table_s_pictures() -> None:
    assert Pets(None, "1.22").pictures() == [  # type: ignore[arg-type]
        "Green Mushroom Walking.gif", "Squirrel Walking.gif", "Frog Walking.gif"]


def test_every_declared_table_lists_its_fields() -> None:
    # A drawn table lists them too, so a module's layout is checked against it.
    assert "normal_file" in _declared(Drawn)["fields"]


def test_a_layout_is_the_declaration_without_its_data() -> None:
    found = layouts(Drawn(None, "1.22"))["mobs"]  # type: ignore[arg-type]
    assert set(found) == {"caption", "collapsible", "tabs", "at_level", "columns"}
    # A box's formula is data: the layout reads it from the table's values.
    assert found["at_level"]["outputs"] == [["Cost", {"value": "cost"}]]
    assert _declared(Drawn)["values"] == {"cost": "pow(1.1, L)"}


def test_a_module_s_first_version_hands_its_layouts_to_gametable() -> None:
    text = module_source(Drawn(None, "1.22"))  # type: ignore[arg-type]
    assert "local T = require('Module:GameTable')" in text
    assert text.rstrip().endswith("return T.subject('Drawn', layout)")
    assert "layout.mobs = {" in text
    # `then` is a Lua word: written as a key in brackets.
    assert "['then'] = { { kind = 'plain', field = 'world', before = ' (', after = ')' } }" in text


@pytest.mark.parametrize(("value", "written"), [
    ("plain", "'plain'"),
    ("'''Lvl ", "\"'''Lvl \""),
    ("it's \"quoted\"", "[[it's \"quoted\"]]"),
    ("it's \"x\" ]]", "[=[it's \"x\" ]]]=]"),
    ("\nfirst line", "[[\n\nfirst line]]"),
    (True, "true"),
    (1.5, "1.5"),
    ([], "{}"),
    ({"{": "x", "end": 1, "name": "y"}, "{ ['{'] = 'x', ['end'] = 1, name = 'y' }"),
])
def test_lua_literals(value: Any, written: str) -> None:
    assert lua(value) == written


def test_the_notes_of_a_data_only_table_are_checked_by_row() -> None:
    # Its columns are its module's: a note naming a row is checked, its columns not.
    tables = {"mobs": {"key": "name", "rows": MOBS}}
    calls = [NoteCall(("mobs", "Frog"), {"anything": "text"}, 3), NoteCall(("mobs", "Toad"), {}, 4)]
    assert audit(tables, calls, "Data:Pets Notes") == ["Data:Pets Notes line 4: mobs|Toad matches no row"]


def test_a_module_s_documentation_page_links_the_help_and_the_reference() -> None:
    text = module_doc(Drawn(None, "1.22"))  # type: ignore[arg-type]
    assert "[[Help:Bot Data/Modules]]" in text and "[[Module:GameTable/doc]]" in text
    assert "[[Data:Drawn Notes]]" in text
    assert "<code><nowiki>{{#invoke:Drawn|mobs}}</nowiki></code>" in text
