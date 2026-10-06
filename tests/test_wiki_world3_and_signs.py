"""The star signs' and Worship's data pages (batches 10 and 11 of W6), built on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects import star_signs
from idleonwikibot.subjects.worship import Worship


def test_the_page_is_listed_once() -> None:
    assert data_pages.BUILDERS.count(star_signs.star_signs_data) == 1
    assert data_pages.declared().count(Worship) == 1


def test_star_signs_on_build_122(extracted: Callable[[str], Version]) -> None:
    page: dict[str, Any] = json.loads(
        star_signs.star_signs_data(Source.for_version(extracted("1.22")), "1.22").text
    )
    signs = page["signs"]
    # 94 in the game, less its 13 Fillerz placeholders.
    assert len(signs) == 81
    assert not any(one["name"].startswith("Fillerz") for one in signs)
    assert (signs[0]["name"], signs[0]["bonus"]) == (
        "The Buff Guy",
        "+1% Total Damage +3 STR",
    )


def test_worship_on_build_122(extracted: Callable[[str], Version]) -> None:
    page: dict[str, Any] = json.loads(Worship(Source.for_version(extracted("1.22")), "1.22").page().text)
    prayers = page["prayers"]
    # 25 in the game, less its 6 placeholders.
    assert len(prayers) == 19
    assert (prayers[0]["name"], prayers[0]["soul"], prayers[0]["wave"]) == (
        "Big Brain Time",
        "Forest Soul",
        10,
    )
