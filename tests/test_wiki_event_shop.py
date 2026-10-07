"""``Module:EventShop/data.json`` built from its repositories on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.event_shop import EventShop


def _page(extracted: Callable[[str], Version]) -> str:
    return EventShop(Source.for_version(extracted("1.22")), "1.22").page().text


def _upgrades(extracted: Callable[[str], Version]) -> dict[str, dict[str, Any]]:
    return {one["name"]: one for one in json.loads(_page(extracted))["_tables"]["shop"]["rows"]}


def test_the_subject_is_declared_once() -> None:
    assert data_pages.declared().count(EventShop) == 1


def test_every_upgrade_at_this_builds_price(extracted: Callable[[str], Version]) -> None:
    upgrades = _upgrades(extracted)
    assert len(upgrades) == 56
    assert upgrades["Golden Tome"]["price"] == 35


def test_every_edition_that_sold_it_by_the_wikis_name(extracted: Callable[[str], Version]) -> None:
    upgrades = _upgrades(extracted)
    assert [one["edition"] for one in upgrades["Golden Tome"]["sources"]] == [
        "Summer Break 2024", "Anniversary 2025", "Valenslimes Day 2026", "Summer Break 2026"]
    # The earlier price, with the editions that sold it at that price.
    assert upgrades["Golden Tome"]["past"] == [
        {"price": 25, "editions": "Summer Break 2024, Anniversary 2025 and Valenslimes Day 2026"}]
    # Sold as Extra Page before it was renamed.
    first = upgrades["Another Page"]["sources"][0]
    assert first == {"edition": "Summer Break 2025", "page": "Events/Summer Break/2025", "as_name": "Extra Page"}
    # Every upgrade has a Source: none is left for a note to fill.
    assert all(one["sources"] for one in upgrades.values())


def test_no_internal_name_is_published(extracted: Callable[[str], Version]) -> None:
    page = _page(extracted)
    assert '"build"' not in page
    assert "SummerFRlessgo" not in page and "LovelyDovey" not in page
