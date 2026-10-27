"""``new-subject``'s first draft, and the page ``wiki-preview`` writes.

The draft is checked on a real repository of build 1.22; that the files it
writes pass ruff, mypy and pytest as written is checked by running the command
(its docstring says how).
"""

from __future__ import annotations

import argparse
import re
from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.core.cli import new_subject, wiki_preview
from idleonwikibot.core.wiki import draft_guess
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject_draft import SubjectDraft
from idleonwikibot.models._core.types import Count, DisplayText
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_5.divinity.divinity_style_repo import DivinityStyleRepo
from idleonwikibot.subjects.world_5.divinity.divinity import Divinity


def test_a_draft_has_a_column_per_field_with_row_0_beside_it(cut: Callable[..., Version]) -> None:
    drafted = draft_guess.draft_table("Divinity", DivinityStyleRepo, Source.for_version(cut()))
    assert (drafted.name, drafted.key) == ("style", "name")
    # The key first: it names the row.
    assert [one.field for one in drafted.columns] == ["name", "description", "level_required"]
    text = new_subject._subject_module(SubjectDraft("Divinity", "1.22", [drafted]))
    assert "# Row 0: 'Kinesis'" in text
    assert 'col.text("Description", "description")' in text
    assert 'col.amount("Level Required", "level_required")' in text
    compile(text, "divinity.py", "exec")


def test_a_kind_is_guessed_from_the_type() -> None:
    # A first guess, marked as one: whether an amount is a chance or a price is
    # read off the value beside it.
    assert draft_guess.kind_of(Count | None, "level") == "amount"
    assert draft_guess.kind_of(DisplayText, "name") == "plain"
    assert draft_guess.kind_of(DisplayText, "description") == "text"
    assert draft_guess.kind_of(list[int], "costs") == "list_of"


def test_nothing_is_overwritten(tmp_path: Path) -> None:
    there = tmp_path / "divinity.py"
    there.write_text("", encoding="utf-8")
    with pytest.raises(new_subject.AlreadyThere):
        new_subject._check_free([there])


def test_the_notes_page_lists_each_table_and_its_columns(cut: Callable[..., Version]) -> None:
    drafted = draft_guess.draft_table("Divinity", DivinityStyleRepo, Source.for_version(cut()))
    page = new_subject._notes_page("Divinity", [drafted])
    assert "* <code>style</code>: row = the row's name; columns <code>name</code>" in page
    assert "IdleonWikiBot never writes this page" in page


def test_a_preview_page_holds_one_bare_call_per_table() -> None:
    # What is reviewed is what an article would hold: the call, never its output.
    # Divinity's tables are laid out by its own module: each is called there.
    text = wiki_preview.sandbox_text(Divinity, "GameTable")
    assert "== styles ==\n{{#invoke:Divinity|styles}}" in text
    # One call under each heading, and nothing else.
    headings = re.findall(r"^== .+ ==$", text, re.MULTILINE)
    assert headings and text.count("{{#invoke:Divinity|") == len(headings)


def test_a_subject_is_found_by_its_name_in_either_case() -> None:
    assert wiki_preview.find_subject("divinity") is Divinity
    with pytest.raises(LookupError, match="Divinity"):
        wiki_preview.find_subject("Nowhere")


def test_a_render_is_scanned_for_what_the_guide_forbids() -> None:
    # GameTable's own TemplateStyles close their rules with braces inside
    # <style>; reporting those would make every render read as broken.
    clean = '<style>.gt-card{color:red}}</style><div class="gt-card">1.14 B</div>'
    assert wiki_preview.render_problems(clean) == []
    broken = '<span class="error">x</span>&lt;BAD NUMBER&gt; {{Tooltip|a}} <pre>x</pre>'
    assert wiki_preview.render_problems(broken) == ["error", "<BAD NUMBER>", "leaked {{", "leaked }}", "<pre>"]


def test_a_draft_render_needs_a_folder(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    args = argparse.Namespace(draft=tmp_path / "Divinity.json", render=None, subject="Divinity")
    assert wiki_preview.run_wiki_preview(args) == 2
    assert "--draft needs --render" in capsys.readouterr().err
