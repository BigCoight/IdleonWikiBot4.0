"""Gem Shop/Limited Specials as its declared table draws it: a section a period, newest first."""

from __future__ import annotations

import json
from collections.abc import Callable

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.account.gem_shop import limited_specials
from idleonwikibot.subjects.account.gem_shop.limited_specials import LimitedSpecials


def test_the_subject_is_declared_once() -> None:
    assert data_pages.declared().count(LimitedSpecials) == 1


def test_a_period_is_dated_and_its_text_broken_as_the_page_writes_it() -> None:
    assert limited_specials.day("2026-09-08") == "September 8, 2026"
    assert limited_specials.lines("@ One @@ two @") == "One<br>two"
    offer = {"cost": 1500, "increment": 250, "final": 2750, "total": 12750}
    assert limited_specials._costs(offer) == (
        "'''Base:''' 1,500<br/>'''Increment:''' 250<br/>'''Final:''' 2,750<br/>'''Total:''' 12,750")


def test_each_period_is_a_section_under_its_heading(cut: Callable[..., Version]) -> None:
    periods = json.loads(LimitedSpecials(Source.for_version(build := cut()), build.version).page().text)[
        "_tables"]["periods"]
    # Module:LimitedSpecials draws a section per period, under its heading and banner.
    assert {"period", "heading", "banner"} <= set(periods["fields"])
    newest = periods["rows"][0]
    assert newest["heading"].endswith("&ndash; Current")
    assert newest["banner"] == limited_specials.BANNERS["1.22"]
