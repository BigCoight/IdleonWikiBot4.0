"""``Module:PostOffice/data.json`` built from its repositories on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import post_office
from idleonwikibot.repos.version import Version


def test_the_page_is_listed_once() -> None:
    assert data_pages.BUILDERS.count(post_office.post_office_data) == 1


def test_the_page_holds_every_row_the_tables_draw(extracted: Callable[[str], Version]) -> None:
    page: dict[str, Any] = json.loads(
        post_office.post_office_data(Source.for_version(extracted("1.22")), "1.22").text)
    assert (len(page["streaks"]), len(page["boxes"])) == (40, 24)
    # The live page's six companies: 118 orders and 88 rewards.
    assert [len(one["orders"]) for one in page["companies"]] == [23, 31, 26, 8, 14, 16]
    assert [len(one["rewards"]) for one in page["companies"]] == [12, 15, 14, 17, 21, 9]
    civil = page["boxes"][0]
    # The calculator's curves: add 1/0, decay 13/200 past 24.9 boxes.
    assert [(one["curve"], one["x1"], one["x2"], one["after"]) for one in civil["bonuses"]][:2] == [
        ("add", 1, 0, 0), ("decay", 13, 200, 24.9)]
    assert page["streaks"][9] == {"streak": 50, "boxes": 5}
