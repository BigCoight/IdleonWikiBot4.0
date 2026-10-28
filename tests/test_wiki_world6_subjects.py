"""World 6's data pages (batch 5 of W6): each built from its repositories on build 1.22."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_6.sneaking.jade_emporium.jade_emporium_order_repo import (
    JadeEmporiumOrderRepo,
)
from idleonwikibot.subjects.world_6.farming import farming
from idleonwikibot.subjects.world_6.sneaking import sneaking
from idleonwikibot.subjects.world_6.summoning import summoning

SUBJECTS = [farming.Farming, sneaking.Sneaking, summoning.Summoning]


@pytest.mark.parametrize("subject", SUBJECTS, ids=lambda s: s.__name__)
def test_each_subject_is_found_once(subject: type[Subject]) -> None:
    assert data_pages.declared().count(subject) == 1


def _page(builder: Callable[..., Any], version: Version) -> dict[str, Any]:
    payload: dict[str, Any] = builder(Source.for_version(version), version.version)
    return payload


def test_holds_the_rows_the_wiki_tables_draw(
    cut: Callable[..., Version],
) -> None:
    version = cut()
    farm = _page(farming._payload, version)
    assert [len(farm[k]) for k in ("seeds", "landRanks", "stickers")] == [7, 20, 7]
    # The Medal Seed grows crops 230 to 329.
    assert farm["seeds"][-1]["crops"] == 100
    assert farm["seeds"][0]["evolve"] == pytest.approx(0.3)
    # The seed picker checks no level for the Medal Seed: its lore boss alone opens it.
    assert (farm["seeds"][-1]["level"], farm["seeds"][-1]["lore"]["tunnel"]) == (None, "Blushpit")
    assert farm["seeds"][-2]["level"] == 120


def test_sneaking(cut: Callable[..., Version]) -> None:
    version = cut()
    page = _page(sneaking._payload, version)
    # A charm runs from its base to twice its growth (the game's ItemStat); a
    # gemstone's label is the collection's own.
    log = next(one for one in page["charms"] if one["name"] == "Ninja Log")
    assert (log["low"], log["high"]) == (8, 26)
    assert page["gems"][0]["text"] == "{}% Stealth @ for all Ninjas"
    # Its bonus by gems collected, the repository's curve: base + scale × n ÷ (half + n).
    assert page["gems"][0]["curve"].published() == {"kind": "decay", "x1": 10000, "x2": 1000, "base": 40, "counter": "gem"}
    # A charm's stat by its level: min(base + growth × L ÷ (50 + L), growth) + growth × L ÷ (900 + L).
    silk = next(one for one in page["charms"] if one["name"] == "Silk Veil")
    assert silk["curve"].published() == {"kind": "charm", "x1": 20, "x2": 1000}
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
    # A symbol's column 3 multiplies the slot's base chance: 1x, 5x, 20x.
    assert [one["chance"] for one in page["symbols"]] == [1, 5, 20]
    # hand_kind: 1 the nunchaku, 2 the kunai, 0 the gloves.
    assert sorted(one["hand"] for one in page["hands"]) == [0] * 3 + [1] * 5 + [2] * 4


def test_the_emporium_order_names_every_place(
    cut: Callable[..., Version],
) -> None:
    slots = JadeEmporiumOrderRepo.load(cut()).as_list
    assert len(slots) == 50
    # The three UNDER_CONSTRUCTION rows keep their places, unnamed.
    assert [slot.upgrade_index for slot in slots if slot.upgrade is None] == [47, 48, 49]


def test_summoning(cut: Callable[..., Version]) -> None:
    upgrades = _page(summoning._payload, cut())["upgrades"]
    # The board draws three cost cuts as discounts (the game's code says which).
    assert sorted(one["name"] for one in upgrades if one["discount"]) == [
        "Cost Crashing", "Cost Deflation", "Sell Sell Sell"]
    # 82: the keyed view holds 81, the second Another Slot sharing its key.
    assert len(upgrades) == 82
    # Two colours each have an upgrade named Another Slot; both are kept.
    assert sorted(one["colour"] for one in upgrades if one["name"] == "Another Slot") == [
        2,
        3,
    ]
    # 9999 is the game's "no highest level".
    champ = next(one for one in upgrades if one["name"] == "White Essence Champ")
    assert champ["maxLevel"] is None


def test_summoning_battles(cut: Callable[..., Version]) -> None:
    page = _page(summoning._payload, cut())
    at = {one["at"]: one for one in page["battles"]}
    white = next(one for one in page["stones"] if one["stone"] == 0)
    first = at[white["opponents"][0]]
    assert (first["name"], first["enemy"], first["bonus"], first["bonusQty"]) == (
        "Pablo and his Plump Piggies",
        "Mr Pig",
        1,
        8.0,
    )
