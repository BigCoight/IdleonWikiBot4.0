"""The dungeons' data pages (batch 9 of W6), each built on build 1.22."""

from __future__ import annotations

import collections
import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import dungeon_items
from idleonwikibot.repos.version import Version


def test_the_page_is_listed_once() -> None:
    assert data_pages.BUILDERS.count(dungeon_items.dungeon_items_data) == 1


def test_dungeon_items_on_build_122(extracted: Callable[[str], Version]) -> None:
    page: dict[str, Any] = json.loads(
        dungeon_items.dungeon_items_data(
            Source.for_version(extracted("1.22")), "1.22"
        ).text
    )
    # One wiki page per rarity: Grey 20, Green 12, Blue 8, Purple 5, Orange 3.
    counts = collections.Counter(one["rarity"] for one in page["items"])
    assert [counts[r] for r in ("Common", "Uncommon", "Rare", "Epic", "Legendary")] == [
        20,
        12,
        8,
        5,
        3,
    ]
