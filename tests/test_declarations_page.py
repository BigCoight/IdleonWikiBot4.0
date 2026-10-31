"""Every declaration kind says what it is for, and the declarations page is written from it."""

from __future__ import annotations

import pytest

from idleonwikibot.core.tools import declarations_page
from idleonwikibot.core.wiki import declare

pytestmark = pytest.mark.guard


def test_every_kind_states_each_part_of_its_form() -> None:
    lacking = declarations_page.missing()
    assert not lacking, f"a declaration kind's docstring states Reads, Gives, Use when, Not when and Example: {lacking}"


def test_every_kind_a_subject_declares_is_on_the_page() -> None:
    listed = {declarations_page.name_of(kind) for kinds in declarations_page.JOBS.values() for kind in kinds}
    declared = {name for name in dir(declare) if not name.startswith("_") and name not in {"annotations", "Subject", "Place"}}
    assert declared <= listed, f"list these kinds in declarations_page.JOBS: {sorted(declared - listed)}"


@pytest.mark.lists
def test_the_page_is_current() -> None:
    assert declarations_page.PAGE.read_text(encoding="utf-8") == declarations_page.page(), (
        "docs/declarations.md is out of date: run `python -m idleonwikibot library`")
