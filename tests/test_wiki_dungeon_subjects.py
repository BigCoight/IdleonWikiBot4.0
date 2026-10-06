"""The dungeons' data pages (batch 9 of W6), each built on build 1.22."""

from __future__ import annotations

import collections
import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.dungeon_items import DungeonItems


def test_the_subject_is_declared_once() -> None:
    assert data_pages.declared().count(DungeonItems) == 1


def test_dungeon_items_on_build_122(extracted: Callable[[str], Version]) -> None:
    page: dict[str, Any] = json.loads(DungeonItems(Source.for_version(extracted("1.22")), "1.22").page().text)
    # One wiki page per rarity: Grey 20, Green 12, Blue 8, Purple 5, Orange 3.
    counts = collections.Counter(one["rarity"] for one in page["items"])
    assert [counts[r] for r in ("Common", "Uncommon", "Rare", "Epic", "Legendary")] == [
        20,
        12,
        8,
        5,
        3,
    ]


def test_an_item_is_a_box_its_value_counted_from_level_one(extracted: Callable[[str], Version]) -> None:
    items = json.loads(DungeonItems(Source.for_version(extracted("1.22")), "1.22").page().text)["_tables"]["items"]
    assert (items["template"], items["filters"]) == ("RNGItem", ["rarity"])
    first = items["rows"][0]
    assert first["curve"]["offset"] == -1
    assert not first["increment"].startswith("Next Lv")
