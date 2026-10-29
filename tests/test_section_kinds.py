"""Which declaration fits a section is read from its shape: each kind, on a real example trimmed from the newest
build; the drafts `new-repo` writes from it; and the generated sections page."""

from __future__ import annotations

import ast
import json
from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.core.cli import section_draft
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.tools import sections_page
from idleonwikibot.repos._core.section_kinds import Fit, fit_of, shape_of
from idleonwikibot.repos._core.version import Version

#: Each kind's example, trimmed from the newest build, and the declaration that fits it.
EXAMPLES: list[tuple[str, Json, str, str]] = [
    ("AtomInfo", [["Hydrogen_-_Stamp_Decreaser", "1", "1.35", "2", "1"]], "Section", "Row"),
    ("_assets", [{"id": "assets/data/a.png", "kind": "image", "bytes": 1, "preload": True, "hash": None}],
     "Section", "Row"),
    ("CardStuff", [[["mushG", "A0", "5", "+{_Base_HP"]]], "GroupedSection", "Row"),
    ("AccountWideQuests", {"Obol_Altar1": ["Obol_Altar", "1", "0"]}, "KeyedSection", "Row"),
    ("ClassNames", ["0", "BEGINNER", "JOURNEYMAN", "MAESTRO"], "Value", "Texts"),
    ("AlchemyVialQTYreq", [0, 100, 1000, 2500], "Value", "Figures"),
    ("IDforCardBonus", {"1": "+{_Base_HP", "2": "+{_Base_LUK"}, "Value", "TextsByKey"),
    ("WorshipMapType", {"3": 0, "50": 1}, "Value", "FiguresByKey"),
    ("ItemDefinitions", {"common": {"Type": "x"}, "Price": 3}, "Value", "Document"),
    ("get_platformName", "HTML5", "Value", "Single"),
]


@pytest.mark.parametrize(("name", "value", "kind", "model"), EXAMPLES, ids=[one[0] for one in EXAMPLES])
def test_each_kind_fits_its_shape(name: str, value: Json, kind: str, model: str) -> None:
    assert fit_of(value) == Fit(kind, model), shape_of(value)


def test_a_list_mixing_plain_values_and_rows_fits_no_kind() -> None:
    assert fit_of(["0", ["a", "b"]]) is None
    assert shape_of(["0", ["a", "b"]]) == "list[list[text]|text]"


def test_the_shape_stops_at_its_depth() -> None:
    assert shape_of([[[["deep"]]]]) == "list[list[list[list[...]]]]"


@pytest.mark.parametrize(("name", "value", "kind", "model"), EXAMPLES, ids=[one[0] for one in EXAMPLES])
def test_each_draft_parses_and_declares_the_kind_that_fits(name: str, value: Json, kind: str, model: str) -> None:
    fit = Fit(kind, "Drafted" if model == "Row" else model)
    drafted = section_draft.draft("Drafted", "misc", name, "Misc", fit, value)
    for text in (drafted.model, drafted.repo, drafted.test):
        ast.parse(text)
    assert f'rows = {kind}({fit.model}, "{name}")' in drafted.repo
    assert f"SECTION = {json.dumps(section_draft.sample(fit, value), ensure_ascii=False)}\n" in drafted.test


def test_the_page_lists_each_section_with_its_shape_and_declaration(tmp_path: Path) -> None:
    build = tmp_path / "1.00"
    build.mkdir()
    names: Json = ["0", "BEGINNER"]
    mixed: Json = ["0", ["a"]]
    (build / "ClassNames.json").write_text(json.dumps(names), encoding="utf-8")
    (build / "Mixed.json").write_text(json.dumps(mixed), encoding="utf-8")
    page = sections_page.render(Version("1.00", tmp_path))
    assert '| `ClassNames` | `list[text]` | `Value(Texts, "ClassNames")` |' in page
    assert "| `Mixed` | `list[list[text]\\|text]` | none: refused |" in page


def test_the_sections_page_is_current(newest: Callable[[], Version]) -> None:
    version = newest()
    assert sections_page.SECTIONS_FILE.read_text(encoding="utf-8") == sections_page.render(version), (
        "docs/sections.md is out of date: run `python -m idleonwikibot library` and commit it"
    )
