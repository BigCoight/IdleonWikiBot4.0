"""The Arcade buckets, guild tasks, Weekly Battles' bosses and shop, and Glimbo's trades, on build 1.22."""

from __future__ import annotations

import json
import math
from collections.abc import Callable

import pytest

from idleonwikibot.core.wiki import cost_formula
from idleonwikibot.core.wiki.rule_pricing import written
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject_values import expanded
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.guild_bonuses.guild_giftbox_facts import (
    GuildGiftboxFacts,
)
from idleonwikibot.repos.account.tome.tome_listing_repo import (
    TomeListingRepo,
    TomeListingRepoRow,
)
from idleonwikibot.repos.world_2.arcade.arcade_buckets import ArcadeBucketRepo
from idleonwikibot.repos.world_2.arcade.arcade_grant_facts import ArcadeGrantFacts
from idleonwikibot.repos.world_2.arcade.arcade_odds_repo import (
    ArcadeOddsRepo,
    ArcadeOddsTotalRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_shop import ArcadeShop
from idleonwikibot.repos.world_2.weekly_battles.weekly_shop_pick_facts import (
    WeeklyShopPickFacts,
)
from idleonwikibot.subjects.account import tome
from idleonwikibot.subjects.account.guild_bonuses.guilds import Guilds
from idleonwikibot.subjects.account.upgrade_vault import UpgradeVault
from idleonwikibot.subjects.world_2.weekly_battles.weekly_battles import WeeklyBattles

#: The ``cut`` fixture: the build this module's values were cut from.
type Cut = Callable[..., Version]


def test_arcade_rewards_are_what_the_code_hands_out(cut: Cut) -> None:
    grants = ArcadeGrantFacts.load(cut())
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


def test_arcade_buckets_carry_each_rewards_grant(cut: Cut) -> None:
    source = Source.for_version(cut())
    buckets = source.repo(ArcadeBucketRepo).as_list
    assert len(buckets) == 7
    white = {one.reward: one for one in buckets[0].rewards}
    assert (white["a0"].grant and white["a0"].grant.portal, white["a7"].grant and white["a7"].grant.slots, white["a8"].amount) == ("d0", [75], "50xLV")
    gold = {one.reward: one for one in buckets[3].rewards}
    stamps = gold["a19"].items
    assert [source.item_name(one.item) for one in stamps] == ["Arcade Ball Stamp", "Gold Ball Stamp", "Ball Timer Stamp"]
    assert [one.share for one in stamps] == pytest.approx([0.08, 0.184, 0.736])


def test_a_buckets_chances_are_its_codes(cut: Cut) -> None:
    buckets = Source.for_version(cut()).repo(ArcadeBucketRepo).as_list
    for bucket in buckets:
        assert bucket.name
        assert sum(one.chance for one in bucket.rewards) == pytest.approx(
            1 if len(bucket.rewards) > 3 or bucket.tier == 0 else len(bucket.rewards))  # noqa: PLR2004 -- the jackpot grants each of its three
    dementia = {one.reward: one for one in buckets[4].rewards}
    # The panel omits BallJoePickle; the code draws it from the dice's share.
    assert dementia["a27"].items[0].item == "BallJoePickle"
    assert (dementia["a27"].chance, dementia["a4"].chance) == pytest.approx((0.01, 0.17))
    # The panel omits BallJoePickle and lists the dice above the code's chance.
    assert dementia["a27"].panel_chance is None and dementia["a4"].panel_chance == pytest.approx(18)
    assert not dementia["a27"].panel_agrees and not dementia["a4"].panel_agrees
    # A panel figure that is the code's rounded to the panel's decimals is no mismatch.
    assert all(one.panel_agrees for one in buckets[3].rewards)


def test_an_arcade_bonus_costs_to_max_what_its_price_sums_to(cut: Cut) -> None:
    source = Source.for_version(cut())
    bonuses = source.repo(ArcadeShop).as_list
    assert bonuses
    for one in bonuses:
        assert one.cost is not None and one.cost_to_max is not None and one.cost_to_max_reduced is not None
        formula = written(one.cost, source)
        prices = [cost_formula.at(formula, level) for level in range(one.max_level)]
        assert prices == sorted(prices), one.order
        assert one.cost_to_max == pytest.approx(sum(prices)), one.order
        assert one.cost_to_max_reduced < one.cost_to_max, one.order


def test_guild_tasks_split_daily_from_weekly_by_their_points(cut: Cut) -> None:
    tasks = expanded(json.loads(Guilds(Source.for_version(build := cut()), build.version).page().text)["_tables"]["tasks"])
    kinds = [one["kind"] for one in tasks]
    assert (kinds.count("daily"), kinds.count("weekly")) == (13, 7)
    assert all(one["name"] != "Filler" for one in tasks)
    assert {one["name"]: one["gp"] for one in tasks}["Collect Cards"] == 30


def test_weekly_bosses_and_shop(cut: Cut) -> None:
    # The bosses' boxes and the UI rows are drawn by the module, from the tables it reads.
    page = json.loads(WeeklyBattles(Source.for_version(build := cut()), build.version).page().text)
    bosses, shop = expanded(page["_tables"]["bosses"]), expanded(page["_tables"]["shop"])
    lazlo = bosses[0]
    assert (lazlo["name"], lazlo["requires"], lazlo["health"]) == ("Eclectic Lazlo", [2, 3, 18], 200)
    sections = [one["section"] for one in shop]
    assert (sections.count("UI"), sections.count("Items")) == (12, 9)
    assert {one["name"]: one["item"] for one in shop}["Pink Headband"] == "Pink Headband"


def test_glimbos_trades(cut: Cut) -> None:
    page = json.loads(UpgradeVault(Source.for_version(build := cut()), build.version).page().text)
    trades = expanded(page["_tables"]["glimbo"])
    assert len(trades) == 22
    first = trades[0]
    assert {key: first[key] for key in ("item", "vault", "bogo", "cost_growth")} == {
        "item": "Char Coral", "vault": "Monster Tax", "bogo": "Yes", "cost_growth": 1.06}
    assert trades[2]["bogo"] == "No"
    # Glimbo_Cost: floor(max(1, (1 + 2.5 * trades) * growth ** trades)), before discounts.
    assert [cost_formula.at(first["cost_formula"], trades_made) for trades_made in (0, 1, 10)] == [1, 3, 46]


def test_arcade_odds_from_the_balls_motion(cut: Cut) -> None:
    odds = {one.reward + (":" + one.item if one.item else ""): one.per_launch
            for one in ArcadeOddsRepo.load(cut()).as_list}
    # The wiki measured 1/54 and 1/116; the motion gives 1/58 and 1/106.
    assert 1 / odds["a15:Gfoodcoupon"] == pytest.approx(58, abs=1)
    assert 1 / odds["a4"] == pytest.approx(106, abs=1)
    # A portal is a ball, not a reward.
    assert not {"a0", "a1", "a2", "a3"} & set(odds)


def test_arcade_odds_keep_the_panels_chances_within_a_bucket(cut: Cut) -> None:
    """The ball's motion sets how often a bucket is reached; within one bucket, the rewards drawn there alone
    come out per launch in the ratio of their chances, and each chance is the one the panel shows."""
    build = cut()
    totals = {one.reward: one.per_launch for one in ArcadeOddsTotalRepo.load(build).as_list}
    rewards = [(bucket.tier, one) for bucket in ArcadeBucketRepo.load(build).as_list for one in bucket.rewards]
    once = {one.reward for _, one in rewards if sum(other.reward == one.reward for _, other in rewards) == 1}
    checked = 0
    for tier in {tier for tier, _ in rewards}:
        own = [one for at, one in rewards if at == tier and one.reward in once and one.reward in totals and one.panel_agrees]
        for first, other in zip(own, own[1:], strict=False):
            assert totals[first.reward] / totals[other.reward] == pytest.approx(first.chance / other.chance, rel=1e-9), (
                tier, first.reward, other.reward)
            checked += 1
    assert checked > 5, "too few buckets draw two rewards of their own that the panel shows"


def test_the_guild_giftbox_rolls(cut: Cut) -> None:
    outcomes = GuildGiftboxFacts.load(cut()).as_list
    assert len(outcomes) == 20
    assert (outcomes[0].item, outcomes[0].quantity) == ("Trophy9", 1)
    assert outcomes[0].chance is not None and math.isclose(outcomes[0].chance, 0.002)
    assert sum(float(one.chance or 0) for one in outcomes) == pytest.approx(1)
    page = json.loads(Guilds(Source.for_version(build := cut()), build.version).page().text)["_tables"]["giftbox"]["rows"]
    assert (page[11]["quantity_kind"], page[11]["low"], page[11]["high"]) == ("range", 1, 4)


def test_weekly_picks_by_progress(cut: Cut) -> None:
    picks = WeeklyShopPickFacts.load(cut()).as_list
    food = {one.level: [p.item for p in picks if p.prefix == "FoodG" and p.level == one.level] for one in picks}
    assert food[1] == ["FoodG1", "FoodG2", "FoodG3", "FoodG4"]
    assert food[5][-1] == "FoodG10"
    statues = [p for p in picks if p.prefix == "EquipmentStatues" and p.level == 1]
    assert len(statues) == 13 and sum(p.chance for p in statues) == pytest.approx(1)


def test_weekly_trophies_per_difficulty(cut: Cut) -> None:
    trophies = json.loads(WeeklyBattles(Source.for_version(build := cut()), build.version).page().text)[
        "_tables"]["trophies"]
    # floor(6 + (difficulty + 1) / 3): the wiki's row, a column per difficulty.
    assert expanded(trophies)[0]["pays"] == [6, 7, 7, 7, 8]
    assert trophies["values"]["d_heads"] == ["1st", "2nd", "3rd", "4th", "5th"]
    # Two Equinox clouds add to every payment.
    assert trophies["values"]["footer"].count("; ") == 1


def test_the_tomes_bonuses_are_its_rules(cut: Cut) -> None:
    tables = json.loads(tome.Tome(Source.for_version(build := cut()), build.version).page().text)["_tables"]
    bonuses = {name: expanded(tables[table]) for name, table in (
        ("pages", "bonusPages"), ("bubbles", "bonusBubbles"), ("epilogue", "bonusEpilogue"))}
    pages = {one["bonus"]: one for one in bonuses["pages"]}
    assert (pages[0]["coefficient"], pages[0]["step"], pages[0]["power"]) == (10, 100, 0.7)
    # The Red pages count from 8000 points; the wiki wrote 4000.
    assert (pages[2]["from"], pages[2]["slot"]) == (8000, 197)
    assert (pages[6]["beside"], pages[6]["upgrade"]) == (0, "Golden Tome")
    assert [one["name"] for one in bonuses["bubbles"]] == [
        "TOME STRENGTH", "TOME AGILITY", "TOME WISDOM", "CROP CHAPTER", "STEALTH CHAPTER", "ESSENCE CHAPTER"]
    assert (len(bonuses["epilogue"]), bonuses["epilogue"][0]["most"], bonuses["epilogue"][0]["half"]) == (10, 420, 25)


def test_each_tome_line_opens_at_its_rule_and_scores_by_its_quantity(cut: Cut) -> None:
    source = Source.for_version(build := cut())
    lines = sorted(TomeListingRepo.load(build).as_list, key=_place)
    # TomeLvReq: 40 levels a place from 350, more past each breakpoint.
    assert [one.unlock_level for one in lines[:2]] == [350, 390]
    assert all(one.points is not None and one.points.page == {"accountLevel": one.unlock_level} for one in lines)
    first = lines[0].points
    assert first is not None
    formula = written(first, source)
    # A decay line reaches its total points a little past its key quantity, and grows on past it.
    key, total = int(lines[0].key_quantity), int(lines[0].total_value)
    assert cost_formula.at(formula, 0) == 0
    assert cost_formula.at(formula, key) < total < cost_formula.at(formula, 2 * key)


def _place(line: TomeListingRepoRow) -> int:
    return int(line.ui_position)


def test_weekly_digit_tasks_carry_the_least_count(cut: Cut) -> None:
    tasks = json.loads(WeeklyBattles(Source.for_version(build := cut()), build.version).page().text)[
        "_tables"]["tasks"]["rows"]
    least = {at: one["least"] for at, one in enumerate(tasks) if one.get("least") is not None}
    # ceil(ln(n) / 2.30259) >= 5: exactly 10,000 reads 4 digits, so five start at 10,001.
    assert least == {17: 10001, 19: 10001, 20: 10001, 21: 10001, 22: 1000030, 23: 10001}
    assert "Crabcake" in tasks[17]["requirement"] and tasks[17]["level"] == 5
