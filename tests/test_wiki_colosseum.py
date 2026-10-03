"""``Module:Colosseum/data.json`` built from its repositories on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import colosseum
from idleonwikibot.repos.version import Version


def test_the_page_is_listed_once() -> None:
    assert data_pages.BUILDERS.count(colosseum.colosseum_data) == 1


def test_the_page_holds_the_games_waves_and_chests(extracted: Callable[[str], Version]) -> None:
    page: dict[str, Any] = json.loads(
        colosseum.colosseum_data(Source.for_version(extracted("1.22")), "1.22").text)
    arenas = {one["name"]: one for one in page["colosseums"]}
    assert [len(arenas[name]["waves"]) for name in ("Dewdrop", "Molten", "Whimsical")] == [15, 25, 50]
    # Two groups of one monster stay two groups: Molten's first wave is
    # 8 and 14 Suggma, which the wiki's table adds up to 22.
    assert arenas["Molten"]["waves"][0] == [
        {"enemy": "Suggma", "count": 8}, {"enemy": "Suggma", "count": 14}]
    assert len(arenas["Astro"]["chests"]) == 8
