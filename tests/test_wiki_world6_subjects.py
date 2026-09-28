"""World 6's data pages (batch 5 of W6): each built from its repositories on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import farming
from idleonwikibot.repos.version import Version

BUILDERS = [
    farming.farming_data,
]


@pytest.mark.parametrize("builder", BUILDERS, ids=lambda b: b.__name__)
def test_each_page_is_listed_once(builder: Callable[..., Any]) -> None:
    assert data_pages.BUILDERS.count(builder) == 1


def _page(builder: Callable[..., Any], version: Version) -> dict[str, Any]:
    payload: dict[str, Any] = json.loads(
        builder(Source.for_version(version), "1.22").text
    )
    return payload


def test_build_122_holds_the_rows_the_wiki_tables_draw(
    extracted: Callable[[str], Version],
) -> None:
    version = extracted("1.22")
    farm = _page(farming.farming_data, version)
    assert [len(farm[k]) for k in ("seeds", "landRanks", "stickers")] == [7, 20, 7]
    # The Medal Seed grows crops 230 to 329.
    assert farm["seeds"][-1]["crops"] == 100
    assert farm["seeds"][0]["evolve"] == pytest.approx(0.3)
