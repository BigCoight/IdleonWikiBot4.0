"""``Module:EventShop/data.json`` built from its repositories on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import event_shop
from idleonwikibot.repos.version import Version


def _upgrades(extracted: Callable[[str], Version]) -> dict[str, dict[str, Any]]:
    page = json.loads(event_shop.event_shop_data(Source.for_version(extracted("1.22")), "1.22").text)
    return {one["name"]: one for one in page["upgrades"]}


def test_the_page_is_listed_once() -> None:
    assert data_pages.BUILDERS.count(event_shop.event_shop_data) == 1


def test_every_upgrade_at_this_builds_price(extracted: Callable[[str], Version]) -> None:
    upgrades = _upgrades(extracted)
    assert len(upgrades) == 56
    assert [one["index"] for one in upgrades.values()] == list(range(56))
    assert upgrades["Golden Tome"]["price"] == 35


def test_an_earlier_price_or_name_is_listed(extracted: Callable[[str], Version]) -> None:
    upgrades = _upgrades(extracted)
    assert upgrades["Golden Tome"]["earlier"] == [
        {"build": "1.06", "event": "LovelyDovey", "name": "Golden Tome", "price": 25}
    ]
    # Sold as Extra Page, at 22, before 1.13 renamed it.
    assert upgrades["Another Page"]["earlier"][0]["name"] == "Extra Page"
    assert upgrades["Another Page"]["earlier"][0]["price"] == 22
    # Every edition sold it at this build's price, under this build's name.
    assert upgrades["Stamp Stack"]["earlier"] == []
