"""The update-day checks on the pages priced from the game's cost rules."""

from __future__ import annotations

import pytest

from idleonwikibot.core.wiki import cost_checks, update_day
from idleonwikibot.core.wiki.rule_formula import reads
from idleonwikibot.paths import SECTIONS_ROOT
from idleonwikibot.repos._core.version import Version


def _extracted() -> list[str]:
    return sorted(one.name for one in SECTIONS_ROOT.iterdir() if (one / "_customblocks.json").is_file()) \
        if SECTIONS_ROOT.is_dir() else []


def test_every_declared_read_has_a_page() -> None:
    pages = cost_checks.pages_reading()
    assert {one.name for one in reads()} <= set(pages)
    assert all(pages.values()), [name for name, found in pages.items() if not found]


def test_a_rule_a_page_reads_is_never_listed_unread() -> None:
    builds = _extracted()
    if not builds:
        pytest.skip("no build is extracted here")
    unread = cost_checks.unread_rules(Version(builds[-1]), None)
    assert not {one.name for one in reads()} & set(unread)


def test_the_checklist_shows_both_lists() -> None:
    found = update_day.Findings("2", "1", cost_pages=["Arcade (a:b): moved"], cost_rules=["x_cost_rule:Y"])
    text = update_day.render(found)
    assert "## 2b. Pages priced from a cost rule that do not build (1)\n- Arcade (a:b): moved" in text
    assert "## 2c. Cost rules new on this build that no page reads (1)\n- x_cost_rule:Y" in text
