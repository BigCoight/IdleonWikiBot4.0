"""The Arcade buckets, guild tasks, Weekly Battles' bosses and shop, and Glimbo's trades, on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import arcade, guilds, upgrade_vault, weekly_battles
from idleonwikibot.repos.arcade.arcade_grant_repo import ArcadeGrantRepo
from idleonwikibot.repos.version import Version


def _page(builder: Callable[..., Any], version: Version) -> dict[str, Any]:
    result: dict[str, Any] = json.loads(builder(Source.for_version(version), "1.22").text)
    return result


def test_arcade_rewards_are_what_the_code_hands_out(extracted: Callable[[str], Version]) -> None:
    grants = ArcadeGrantRepo.load(extracted("1.22"))
    assert grants.require("a0").portal == "d0"
    assert grants.require("a7").slots == [75]
    assert grants.require("a9").currencies == ["ObolFragments"]
    assert grants.require("a8").money and grants.require("a16").gems
    assert [one.item for one in grants.require("a15").items] == ["Gfoodcoupon"]
    # One shared draw: each stone takes 2 of the reward's 8 points.
    assert grants.require("a21").shares(0.08) == pytest.approx([0.25, 0.25, 0.25, 0.25])
    # A fresh draw each: 8%, then 20% of what is left, then the rest.
    assert grants.require("a19").shares(0.001) == pytest.approx([0.08, 0.184, 0.736])
    # The Ancient pack below .99, the Eternal above, of a branch from .97.
    assert grants.require("a26").shares(0.03) == pytest.approx([2 / 3, 1 / 3])


def test_arcade_buckets_carry_each_rewards_grant(extracted: Callable[[str], Version]) -> None:
    buckets = _page(arcade.arcade_data, extracted("1.22"))["buckets"]
    assert len(buckets) == 7
    white = {one["id"]: one for one in buckets[0]["rewards"]}
    assert (white["a0"]["portal"], white["a7"]["slots"], white["a8"]["amount"]) == ("d0", [75], "50xLV")
    gold = {one["id"]: one for one in buckets[3]["rewards"]}
    stamps = gold["a19"]["items"]
    assert [one["item"] for one in stamps] == ["Arcade Ball Stamp", "Gold Ball Stamp", "Ball Timer Stamp"]
    assert [one["share"] for one in stamps] == pytest.approx([0.08, 0.184, 0.736])


def test_guild_tasks_split_daily_from_weekly_by_their_points(extracted: Callable[[str], Version]) -> None:
    tasks = _page(guilds.guilds_data, extracted("1.22"))["tasks"]
    kinds = [one["kind"] for one in tasks]
    assert (kinds.count("daily"), kinds.count("weekly")) == (13, 7)
    assert all(one["name"] != "Filler" for one in tasks)
    assert {one["name"]: one["gp"] for one in tasks}["Collect Cards"] == 30


def test_weekly_bosses_and_shop(extracted: Callable[[str], Version]) -> None:
    page = _page(weekly_battles.weekly_battles_data, extracted("1.22"))
    lazlo = page["bosses"][0]
    assert (lazlo["name"], lazlo["requires"], lazlo["health"]) == ("Eclectic Lazlo", ["c", "d", "s"], 200)
    sections = [one["section"] for one in page["shop"]]
    assert (sections.count("UI"), sections.count("Items")) == (12, 9)
    assert {one["name"]: one["item"] for one in page["shop"]}["Pink Headband"] == "Pink Headband"


def test_glimbos_trades(extracted: Callable[[str], Version]) -> None:
    trades = _page(upgrade_vault.upgrade_vault_data, extracted("1.22"))["glimbo"]
    assert len(trades) == 22
    assert trades[0] == {"item": "Char Coral", "vault": "Monster Tax", "bogo": True}
    assert trades[2]["bogo"] is False
