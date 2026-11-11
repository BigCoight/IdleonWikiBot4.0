"""Gem Shop/Limited Specials as its declared table draws it: a section a period, newest first."""

from __future__ import annotations

import json
from collections.abc import Callable

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.cost_formula import gem_cost_formula, price_lines
from idleonwikibot.core.wiki.part import with_breaks
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.words import capitalised, dated, long_day, span
from idleonwikibot.models.overrides.wiki.limited_specials import LimitedSpecialsFile
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.account.gem_shop.limited_specials import LimitedSpecials


def test_the_subject_is_declared_once() -> None:
    assert data_pages.declared().count(LimitedSpecials) == 1


def test_a_period_is_dated_and_its_text_broken_as_the_page_writes_it() -> None:
    assert long_day("2026-09-08") == "September 8, 2026"
    assert (dated("2026-09-08", "1.22"), dated(None, "1.02")) == ("September 8, 2026", "Version 1.02")
    assert span("A", "B") == "A &ndash; B"
    assert capitalised("WORLD 6 kills RING") == "World 6 Kills Ring"
    assert with_breaks("@ One @@ two @") == "One<br>two"
    assert price_lines(1500, 250, 2750, 12750) == (
        "'''Base:''' 1,500<br/>'''Increment:''' 250<br/>'''Final:''' 2,750<br/>'''Total:''' 12,750")
    assert price_lines(690, 0, None, 13800) == "'''Base:''' 690<br/>'''Total:''' 13,800"
    assert gem_cost_formula(100, 0) is None
    assert gem_cost_formula(100, 25) is not None


def test_each_period_is_a_section_under_its_heading(cut: Callable[..., Version]) -> None:
    periods = json.loads(LimitedSpecials(Source.for_version(build := cut()), build.version).page().text)[
        "_tables"]["periods"]
    # Module:LimitedSpecials draws a section per period, under its heading and banner.
    assert {"period", "heading", "banner"} <= set(periods["fields"])
    newest = periods["rows"][0]
    assert newest["heading"].endswith("&ndash; Current")
    assert newest["banner"] == override_file(LimitedSpecialsFile).banner_of(newest["period"])
