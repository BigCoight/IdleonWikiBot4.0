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
from idleonwikibot.core.wiki import data_pages, data_tables, handover

#: The document that has to agree with the code.
DOC = paths.DOCS_ROOT / "publishing-to-the-wiki.md"

#: The subject modules, and the literal each builder names its page with.
SUBJECTS = paths.REPO_ROOT / "idleonwikibot" / "core" / "wiki" / "subjects"
TITLE = re.compile(r'title="(Module:[^"]+/data\.json)"')

#: A row of the documented table: `| \`Module:X/data.json\` | \`A\`, \`B\` |`
ROW = re.compile(r"^\|\s*`(Module:[^`]+/data\.json)`\s*\|(.+?)\|\s*$", re.MULTILINE)

_tables_by_store = data_tables.tables_by_store
_filled_by_data_page = data_tables.filled_by_data_page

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


def _built_titles() -> set[str]:
    """Every data page the subjects produce, found without a build to run them against.

    A builder names its page with one `title="Module:X/data.json"` literal in
    its module; a declared subject names it by its class (`Subject.title`).
    """
    found: set[str] = {subject.title() for subject in data_pages.declared()}
    for path in SUBJECTS.rglob("*.py"):
        found.update(TITLE.findall(path.read_text(encoding="utf-8")))
    return found


def test_the_documented_pages_are_every_page_the_bot_builds() -> None:
    # Somebody on patch day needs the list, and a list only in code is one they
    # have to read Python to get. Draw-only pages are listed too: `wiki-update`
    # sends all of them.
    assert set(_documented()) == _built_titles()
    assert len(_built_titles()) == len(data_pages.BUILDERS) + len(data_pages.declared())


def test_each_documented_page_fills_the_tables_it_says() -> None:
    # A subject that grows a table -- spelunking went from one to five -- has to
    # say so, because the tables are what goes empty if the page does not go up.
    documented = {title: tables for title, tables in _documented().items() if tables}
    assert documented == _filled_by_data_page()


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
