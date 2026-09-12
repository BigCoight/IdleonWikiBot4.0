"""The pages the bot has to republish after every patch.

A patch changes the game's data, and nine pages carry it. Which nine, and which
Cargo tables each one ends up filling, is the thing somebody needs on patch day
-- so it is written down in `docs/publishing-to-the-wiki.md` and checked here
against what the code and the wiki folder actually say.

**Derived, not typed.** A data page is read by a module, the module calls store
templates, and each store template declares a table. Walking that is what makes
the documented table true rather than true-when-written.
"""

from __future__ import annotations

import re

from idleonwikibot import paths
from idleonwikibot.core.wiki import handover

#: The document that has to agree with the code.
DOC = paths.DOCS_ROOT / "publishing-to-the-wiki.md"

#: `{{CompanionStore` -- a module calling a store template.
#: A store template a module calls. Matched by name alone rather than by
#: `{{Name`, because a module may build the call rather than write it out:
#: `Module:ItemExtras` keeps its seven in a table of blocks and concatenates
#: the braces on. A false match costs nothing -- every name is looked up among
#: the templates that actually declare a table, and anything else is dropped.
CALLS = re.compile(r"\b(\w+Store)\b")

#: `#cargo_declare:_table=Companions` -- a store template declaring its table.
DECLARES = re.compile(r"#cargo_declare:\s*_table\s*=\s*(\w+)")

#: A row of the documented table: `| \`Module:X/data.json\` | \`A\`, \`B\` |`
ROW = re.compile(r"^\|\s*`(Module:[^`]+/data\.json)`\s*\|(.+?)\|\s*$", re.MULTILINE)


def _tables_by_store() -> dict[str, str]:
    """Which table each store template declares."""
    found: dict[str, str] = {}
    for page in handover.read():
        if not page.title.startswith("Template:"):
            continue
        for table in DECLARES.findall(page.text):
            found[page.title.split(":", 1)[1]] = table
    return found


def _filled_by_data_page() -> dict[str, set[str]]:
    """Which Cargo tables each data page fills, followed through its module."""
    by_store = _tables_by_store()
    found: dict[str, set[str]] = {}
    for page in handover.read():
        if not page.title.startswith("Module:"):
            continue
        stores = set(CALLS.findall(page.text))
        if not stores:
            continue
        subject = page.title.split(":", 1)[1]
        found[f"Module:{subject}/data.json"] = {
            by_store[one] for one in stores if one in by_store
        }
    return found


#: The heading the table sits under. Parsed from there rather than from the
#: whole document, which also spells `Module:X/data.json` in prose as the shape
#: a data page's title has -- and a placeholder is not a page.
SECTION = "## What the bot maintains every patch"


def _documented() -> dict[str, set[str]]:
    text = DOC.read_text(encoding="utf-8")
    assert SECTION in text, f"{DOC.name} has no {SECTION!r} section"
    inside = text.split(SECTION, 1)[1].split("\n## ", 1)[0]
    return {
        title: set(re.findall(r"`(\w+)`", tables))
        for title, tables in ROW.findall(inside)
    }


def test_the_documented_pages_are_the_pages_that_exist() -> None:
    # Somebody on patch day needs the list, and a list only in code is one they
    # have to read Python to get.
    assert set(_documented()) == set(_filled_by_data_page())


def test_each_documented_page_fills_the_tables_it_says() -> None:
    # A subject that grows a table -- spelunking went from one to five -- has to
    # say so, because the tables are what goes empty if the page does not go up.
    assert _documented() == _filled_by_data_page()


def test_a_data_page_is_named_for_its_module() -> None:
    # `Module:X` reads `Module:X/data.json`. The wiki's own convention, and what
    # lets the map above be walked at all.
    for title in _filled_by_data_page():
        subject = title.removeprefix("Module:").removesuffix("/data.json")
        assert f"Module:{subject}" in {one.title for one in handover.read()}


def test_the_tables_editors_fill_are_named_apart() -> None:
    # A notes table going empty is somebody blanking a Data: page, never a
    # missed run. Listing them stops that being diagnosed as a bot failure.
    text = DOC.read_text(encoding="utf-8")
    fed = {one for tables in _filled_by_data_page().values() for one in tables}
    editors = {one for one in _tables_by_store().values() if one not in fed}
    listed = text.split("### Tables the bot never fills")[1].split("###")[0]
    missing = sorted(one for one in editors if f"`{one}`" not in listed)
    assert not missing, f"not listed as editors' tables: {', '.join(missing)}"


class TestTheItemPipelineAgreesWithItself:
    """The data page, the module and the store template name the same fields.

    Four places list them and a typo in any one loses a column silently: the
    bot writes it, the module never emits it, Cargo never stores it, and the
    table is simply missing a field nobody notices until a page is blank.
    """

    @staticmethod
    def _module_fields() -> list[str]:
        text = (handover.FOLDER / "Module_Item.lua").read_text(encoding="utf-8")
        block = text.split("local FIELDS = {", 1)[1].split("}", 1)[0]
        return [one.strip().strip("'") for one in block.split(",") if one.strip()]

    @staticmethod
    def _template() -> tuple[set[str], set[str], set[str]]:
        text = (handover.FOLDER / "Template_ItemDataStore.wiki").read_text(
            encoding="utf-8"
        )
        stored = text.split("<includeonly>", 1)[1]
        declared = text.split("#cargo_declare", 1)[1].split("}}", 1)[0]
        return (
            set(re.findall(r"\{\{\{(\w+)\|\}\}\}", stored)),
            set(re.findall(r"^ \|(\w+)=", declared, re.MULTILINE)),
            set(re.findall(r"^ \|(\w+)=", stored, re.MULTILINE)),
        )

    def test_the_module_emits_every_parameter_the_template_takes(self) -> None:
        takes, _declared, _stores = self._template()
        # `Type` is capitalised in the data because the game's own column is,
        # and lowercase as a parameter like every other one.
        emits = {"type" if one == "Type" else one for one in self._module_fields()}
        assert emits == takes

    def test_every_declared_column_is_stored_and_every_stored_one_declared(
        self,
    ) -> None:
        # A column declared and never stored is always null; one stored and
        # never declared is dropped on the floor. Cargo reports neither.
        _takes, declared, stores = self._template()
        assert declared == stores

    def test_the_module_lists_each_field_once(self) -> None:
        fields = self._module_fields()
        assert len(fields) == len(set(fields))
