"""World 6's data pages (batch 5 of W6): each built from its repositories on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import farming, sneaking
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world6.jade_emporium_order_repo import JadeEmporiumOrderRepo

BUILDERS = [
    farming.farming_data,
    sneaking.sneaking_data,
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


def test_sneaking_on_build_122(extracted: Callable[[str], Version]) -> None:
    version = extracted("1.22")
    page = _page(sneaking.sneaking_data, version)
    assert [
        len(page[k]) for k in ("twins", "upgrades", "emporium", "hats", "hands", "charms")
    ] == [12, 28, 47, 15, 12, 25]
    # The Emporium's order, not JadeUpg's: Quick Ref Access, then MSA Expander I.
    assert [one["name"] for one in page["emporium"][:2]] == [
        "Quick Ref Access",
        "MSA Expander I",
    ]
    straw = next(one for one in page["hats"] if one["name"] == "Straw Hat")
    assert straw["drops"] == [{"floor": 1, "chance": 0.1}, {"floor": 2, "chance": 0.05}]
    # hand_kind: 1 the nunchaku, 2 the kunai, 0 the gloves.
    assert sorted(one["hand"] for one in page["hands"]) == [0] * 3 + [1] * 5 + [2] * 4


def test_the_emporium_order_names_every_place(
    extracted: Callable[[str], Version],
) -> None:
    slots = JadeEmporiumOrderRepo.load(extracted("1.22")).as_list
    assert len(slots) == 50
    # The three UNDER_CONSTRUCTION rows keep their places, unnamed.
    assert [slot.upgrade_index for slot in slots if slot.upgrade is None] == [47, 48, 49]
