"""The Beanstalk's foods and what each stack adds, on build 1.22."""

from __future__ import annotations

import json
import math
from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_6.sneaking.beanstalk import Beanstalk


def test_beanstalk_foods_and_stacks(cut: Callable[..., Version]) -> None:
    tables = json.loads(Beanstalk(Source.for_version(build := cut(0)), build.version).page().text)["_tables"]
    foods, bonuses = tables["foods"]["rows"], tables["bonuses"]["rows"]
    assert len(foods) == 17
    assert [one["food"] for one in foods[:3]] == ["Golden Peanut", "Butter Bar", "Golden Jam"]
    assert [one["position"] for one in foods[:3]] == [1, 2, 3]
    peanut = foods[0]
    assert (peanut["effect"], peanut["range_join"]) == ("Increases Mining Efficiency by [%.", "% → ")
    assert tables["bonuses"]["values"]["tier_heads"] == ["10K Stack", "100K Stack", "1M Stack"]
    # 30 * .05 * L * (1 + L / 2.14), L the game's getLOG(1 + 1e3 * 10^tier).
    log = math.log(10001) / 2.30259
    assert math.isclose(bonuses[0]["bonuses"][0], 30 * 0.05 * log * (1 + log / 2.14), rel_tol=1e-12)
    assert peanut["bonus_range"] == [bonuses[0]["bonuses"][0], bonuses[0]["bonuses"][-1]]
    # The bonus is a percentage where the food's text writes one.
    assert (bonuses[0]["unit"], bonuses[1]["unit"]) == ("%", "")
    cheese = next(one for one in foods if one["food"] == "Golden Cheese")
    assert cheese["effect"] == "Claiming AFK gains levels up shrines [% faster."


def test_the_golden_food_multiplier_is_a_named_stat_with_its_sources(cut: Callable[..., Version]) -> None:
    from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo

    stat = Source.for_version(cut(1)).repo(StatBonusRepo).get("GoldFoodBonuses.GfoodBonusMULTI")
    assert stat is not None and stat.name == "Golden Food Bonus"
    assert len({one.term for one in stat.grants}) > 10
