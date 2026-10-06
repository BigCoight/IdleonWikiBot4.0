"""``new-subject``'s first draft, and the page ``wiki-preview`` writes.

The draft is checked on a real repository of build 1.22; that the files it
writes pass ruff, mypy and pytest as written is checked by running the command
(its docstring says how).
"""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.core.cli import new_subject, wiki_preview
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.types import Count, DisplayText
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world5.divinity_style_repo import DivinityStyleRepo
from idleonwikibot.subjects.divinity import Divinity


def test_a_draft_has_a_column_per_field_with_row_0_beside_it(extracted: Callable[[str], Version]) -> None:
    drafted = new_subject._draft("Divinity", DivinityStyleRepo, Source.for_version(extracted("1.22")))
    assert (drafted.name, drafted.key) == ("style", "name")
    # The key first: it names the row.
    assert [one.field for one in drafted.columns] == ["name", "description", "level_required"]
    text = new_subject._subject_module("Divinity", [drafted], "1.22")
    assert "# Row 0: 'Kinesis'" in text
    assert 'col.text("Description", "description")' in text
    assert 'col.amount("Level Required", "level_required")' in text
    compile(text, "divinity.py", "exec")


def test_a_kind_is_guessed_from_the_type() -> None:
    # A first guess, marked as one: whether an amount is a chance or a price is
    # read off the value beside it.
    assert new_subject._kind(Count | None, "level") == "amount"
    assert new_subject._kind(DisplayText, "name") == "plain"
    assert new_subject._kind(DisplayText, "description") == "text"
    assert new_subject._kind(list[int], "costs") == "list_of"


def test_nothing_is_overwritten(tmp_path: Path) -> None:
    there = tmp_path / "divinity.py"
    there.write_text("", encoding="utf-8")
    with pytest.raises(new_subject.AlreadyThere):
        new_subject._check_free([there])


def test_the_notes_page_lists_each_table_and_its_columns(extracted: Callable[[str], Version]) -> None:
    drafted = new_subject._draft("Divinity", DivinityStyleRepo, Source.for_version(extracted("1.22")))
    page = new_subject._notes_page("Divinity", [drafted])
    assert "* <code>style</code>: row = the row's name; columns <code>name</code>" in page
    assert "IdleonWikiBot never writes this page" in page


def test_a_preview_page_holds_one_bare_call_per_table() -> None:
    # What is reviewed is what an article would hold: the call, never its output.
    text = wiki_preview.sandbox_text(Divinity, "GameTable")
    assert "== Styles ==\n{{#invoke:GameTable|table|Divinity|styles}}" in text
    assert text.count("{{#invoke:GameTable|table|Divinity|") == 4
    assert "{{#invoke:GameTable/sandbox|table|Divinity|styles}}" in wiki_preview.sandbox_text(
        Divinity, "GameTable/sandbox")


def test_a_subject_is_found_by_its_name_in_either_case() -> None:
    assert wiki_preview.find_subject("divinity") is Divinity
    with pytest.raises(LookupError, match="Divinity"):
        wiki_preview.find_subject("Nowhere")
