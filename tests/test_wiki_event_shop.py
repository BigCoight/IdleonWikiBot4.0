"""``Module:EventShop/data.json`` built from its repositories on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import event_shop
from idleonwikibot.repos.version import Version


def _page(extracted: Callable[[str], Version]) -> str:
    return event_shop.event_shop_data(Source.for_version(extracted("1.22")), "1.22").text


def _upgrades(extracted: Callable[[str], Version]) -> dict[str, dict[str, Any]]:
    return {one["name"]: one for one in json.loads(_page(extracted))["upgrades"]}


def test_the_page_is_listed_once() -> None:
    assert data_pages.BUILDERS.count(event_shop.event_shop_data) == 1


def test_every_upgrade_at_this_builds_price(extracted: Callable[[str], Version]) -> None:
    upgrades = _upgrades(extracted)
    assert len(upgrades) == 56
    assert [one["index"] for one in upgrades.values()] == list(range(56))
    assert upgrades["Golden Tome"]["price"] == 35


def test_every_edition_that_sold_it_by_the_wikis_name(extracted: Callable[[str], Version]) -> None:
    upgrades = _upgrades(extracted)
    assert [(one["edition"], one["price"]) for one in upgrades["Golden Tome"]["editions"]] == [
        ("Summer Break 2024", 25),
        ("Anniversary 2025", 25),
        ("Valenslimes Day 2026", 25),
        ("Summer Break 2026", 35),
    ]
    # Sold as Extra Page before it was renamed.
    first = upgrades["Another Page"]["editions"][0]
    assert (first["edition"], first["name"], first["price"]) == ("Summer Break 2025", "Extra Page", 22)
    assert (first["event"], first["year"]) == ("Summer Break", 2025)
    # Every upgrade has a Source: none is left for a note to fill.
    assert all(one["editions"] for one in upgrades.values())


def test_no_internal_name_is_published(extracted: Callable[[str], Version]) -> None:
    page = _page(extracted)
    assert '"build"' not in page
    assert "SummerFRlessgo" not in page and "LovelyDovey" not in page
