"""A page's rows of a quantity the game sets no end to are the steps it names, its reason a guarded one."""

from __future__ import annotations

from idleonwikibot.core.wiki.sampled import page_rows


def test_the_rows_run_from_start_up_to_stop() -> None:
    assert list(page_rows(1, 4, why="a page lists the first three")) == [1, 2, 3]

