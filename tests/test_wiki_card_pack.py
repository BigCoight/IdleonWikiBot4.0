"""``Module:CardPack/data.json`` built from its repositories on build 1.22."""

from __future__ import annotations

import json
import math
from collections.abc import Callable
from typing import cast

import pytest

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.card_pack_words import summary_of
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.overrides.saves import confirmed_name, save_indexes
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.cards.card_packs import index as packs
from idleonwikibot.subjects import card_pack
from idleonwikibot.subjects.account.gem_shop import gemshop


def _page(version: Version) -> dict[str, Json]:
    return cast(dict[str, Json], json.loads(card_pack.CardPack(Source.for_version(version), version.version).page().text))


def test_the_page_is_listed_once() -> None:
    assert data_pages.declared().count(card_pack.CardPack) == 1


def test_a_new_accounts_odds_per_pass(cut: Callable[..., Version]) -> None:
    source = Source.for_version(cut())
    odds = source.repo(packs.CardPackOddsRepo).as_list
    newbie = {source.item_name(one.item): one.chance for one in odds if one.pack == "CardPack1" and one.roll == 0}
    # 95% of picks are a Blunder Hills card when the draw is under 60 of 100: 59 values, shared by 16 cards.
    assert newbie["Green Mushroom Card"] == pytest.approx(0.95 * 0.59 / 16)
    summaries = source.repo(packs.CardPackSummaryRepo)
    # The Eternal pack's last card is its own roll; Smolderin, opened as an event box, reads its passes from
    # its own tests.
    assert [summaries.require(pack).rolls for pack in ("CardPack3", "CardPack6")] == [[[0, 1, 2], [3]]] * 2
    for pack in summaries.as_list:
        for roll in pack.rolls:
            assert 0 < sum(one.chance for one in odds if one.pack == pack.pack and one.roll == roll[0]) <= 1 + 1e-9


def test_a_pull_gives_one_card_or_a_tiers_worth(cut: Callable[..., Version]) -> None:
    source = Source.for_version(cut())
    green = next(one for one in source.repo(packs.CardPackOddsRepo).as_list
                 if one.pack == "CardPack1" and source.item_name(one.item) == "Green Mushroom Card")
    # Its first star asks for 5: a pull gives 1, 5*1+1 or 5*4+1, half, 35% and 15% of the time.
    assert [(one.cards, round(one.share, 4)) for one in green.pulls] == [(1, 0.5), (6, 0.35), (21, 0.15)]


def test_a_pack_in_one_line(cut: Callable[..., Version]) -> None:
    summaries = Source.for_version(cut()).repo(packs.CardPackSummaryRepo)
    # The shop's picture of this pack rounds the borders to 30% / 35% / 35%; the code draws randomInt(1,100)
    # against 30 and 65.
    assert summary_of(summaries.get("CardPack7")) == (
        "Contains 4 cards from these sets: Spirited Valley, Hard Resources and Bosses. "
        "The 4th is always a Boss card. Borders: 29% Lv 2, 35% Lv 3, 36% Lv 4."
    )
    assert "At least one is a Boss card 14% of the time." in str(summary_of(summaries.get("CardPack1")))
    assert summary_of(summaries.get("CardPack99")) is None


def test_the_gem_shop_carries_each_packs_summary(cut: Callable[..., Version]) -> None:
    page = json.loads(gemshop.Gemshop(Source.for_version(build := cut()), build.version).page().text)
    rows = {one["name"]: one["description"] for one in page["_tables"]["purchasables"]["rows"]}
    # "Blah" is no text: the summary stands alone.
    assert rows["Spirit Card Pack"].startswith(gemshop.FROM_CODE + "Contains 4 cards")
    # The game's own text is kept, and the summary follows it.
    assert rows["Newbie Card Pack"].startswith("Contains 3 cards from .")
    assert "<br>" + gemshop.FROM_CODE in rows["Newbie Card Pack"]
    assert gemshop.FROM_CODE not in rows["Smol Arcade Balls"]


def test_a_card_s_chance_under_the_player_states_its_outcomes_test(cut: Callable[..., Version]) -> None:
    rows = json.loads(json.dumps(_page(build := cut())["_tables"]))["odds"]["rows"]
    radiant = next(row for row in rows if row["pack"] == "CardPack1" and row["roll"] == 0
                   and row["card"] == "Radiant Amarok Card")
    assert radiant["states"][0]["when"] == [{"card": "Radiant Amarok", "op": "<", "level": 4},
                                            {"card": "Amarok", "op": ">", "level": 2},
                                            {"card": "Chaotic Amarok", "op": ">", "level": 2}]
    assert radiant["states"][0]["chance"] == pytest.approx(0.0455)
    # Each pack's columns are headed by its name.
    tables = json.loads(json.dumps(_page(build)["_tables"]))
    names = [Source.for_version(build).item_name(one.pack)
             for one in Source.for_version(build).repo(packs.CardPackSummaryRepo).as_list]
    assert tables["sets"]["values"]["pack_heads"] == names
    assert [head.split("<br>")[0] for head in tables["bosses"]["values"]["pack_heads"]] == names
    assert all(len(row["shares"]) == len(names) for row in tables["sets"]["rows"] + tables["bosses"]["rows"])


def test_a_save_slot_is_named_only_where_its_name_is_confirmed() -> None:
    for (container, path), entry in list(save_indexes().items())[:50]:
        assert confirmed_name(container, path) == (entry.name if entry.verdict == "confirmed" else None)


def test_one_pack_gives_a_card_at_least_once_over_its_passes(cut: Callable[..., Version]) -> None:
    cards = Source.for_version(cut()).repo(packs.CardPackCardRepo)
    card = cards.require("CardPack1:CardsA1")
    # A pull each pass: one pack gives at least one copy 1 - prod(1 - p) of the time, not the sum.
    assert card.passes == len(card.per_pass) == 3
    assert card.chance == pytest.approx(1 - math.prod(1 - one for one in card.per_pass))
    # A card the game gives no name has no row.
    assert all(one.item != "CardsF1" for one in cards.as_list)
    # Smolderin's `3!=u` holds on every pull but the fourth, the boss card's: the pack pulls four cards, and
    # the fourth is a card every time.
    smolderin = [one for one in cards.as_list if one.pack == "CardPack6"]
    assert {one.passes for one in smolderin} == {4}
    assert sum(one.per_pass[3] for one in smolderin) == pytest.approx(1)
