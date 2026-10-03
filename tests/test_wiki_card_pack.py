"""``Module:CardPack/data.json`` built from its repositories on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import card_pack, gemshop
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


def test_a_pack_in_one_line(extracted: Callable[[str], Version]) -> None:
    source = Source.for_version(extracted("1.22"))
    # The shop's picture of this pack rounds the borders to 30% / 35% / 35%;
    # the code draws randomInt(1,100) against 30 and 65.
    assert card_pack.pack_summary(source, "CardPack7") == (
        "Contains 4 cards from these sets: Spirited Valley, Hard Resources and Bosses. "
        "The 4th is always a Boss card. Borders: 29% Lv 2, 35% Lv 3, 36% Lv 4."
    )
    assert "At least one is a Boss card 14% of the time." in str(card_pack.pack_summary(source, "CardPack1"))
    assert card_pack.pack_summary(source, "CardPack99") is None


def test_the_gem_shop_carries_each_packs_summary(extracted: Callable[[str], Version]) -> None:
    rows = {one["name"]: one["description"] for one in gemshop.gem_shop_rows(Source.for_version(extracted("1.22")))}
    # "Blah" is no text: the summary stands alone.
    assert rows["Spirit Card Pack"].startswith(gemshop.FROM_CODE + "Contains 4 cards")
    # The game's own text is kept, and the summary follows it.
    assert rows["Newbie Card Pack"].startswith("Contains 3 cards from .")
    assert "<br>" + gemshop.FROM_CODE in rows["Newbie Card Pack"]
    assert gemshop.FROM_CODE not in rows["Smol Arcade Balls"]
