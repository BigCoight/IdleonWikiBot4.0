"""``Module:CardPack/data.json`` built from its repositories on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import card_pack
from idleonwikibot.repos.version import Version


def test_the_page_is_listed_once() -> None:
    assert data_pages.BUILDERS.count(card_pack.card_pack_data) == 1


def test_a_new_accounts_odds_per_pass(extracted: Callable[[str], Version]) -> None:
    page: dict[str, Any] = json.loads(card_pack.card_pack_data(Source.for_version(extracted("1.22")), "1.22").text)
    packs = {one["name"]: one for one in page["packs"]}
    newbie = {c["card"]: c["chance"] for c in packs["Newbie Card Pack"]["rolls"][0]["cards"]}
    # 95% of picks are a Blunder Hills card when the draw is under 60 of 100:
    # 59 values, shared by 16 cards. The wiki's table used 60.
    assert newbie["Green Mushroom Card"] == pytest.approx(0.95 * 0.59 / 16)
    # The Eternal pack's last card is its own roll.
    assert [one["passes"] for one in packs["Eternal Card Pack"]["rolls"]] == [[0, 1, 2], [3]]
    # Smolderin is opened as an event box; its passes are read from its own tests.
    assert [one["passes"] for one in packs["Smolderin Card Pack"]["rolls"]] == [[0, 1, 2], [3]]
    for pack in packs.values():
        for rolled in pack["rolls"]:
            assert 0 < sum(c["chance"] for c in rolled["cards"]) <= 1 + 1e-9


def test_a_pull_gives_one_card_or_a_tiers_worth(extracted: Callable[[str], Version]) -> None:
    page: dict[str, Any] = json.loads(card_pack.card_pack_data(Source.for_version(extracted("1.22")), "1.22").text)
    packs = {one["name"]: one for one in page["packs"]}
    green = next(c for c in packs["Newbie Card Pack"]["rolls"][0]["cards"] if c["card"] == "Green Mushroom Card")
    # Its first star asks for 5: a pull gives 1, 5*1+1 or 5*4+1, half, 35% and 15% of the time.
    assert [(one["cards"], round(one["share"], 4)) for one in green["given"]] == [(1, 0.5), (6, 0.35), (21, 0.15)]
