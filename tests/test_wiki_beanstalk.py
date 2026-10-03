"""The Beanstalk's foods and what each stack adds, on build 1.22."""

from __future__ import annotations

import json
import math
from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import beanstalk
from idleonwikibot.repos.version import Version


def test_beanstalk_foods_and_stacks(extracted: Callable[[str], Version]) -> None:
    foods = json.loads(beanstalk.beanstalk_data(Source.for_version(extracted("1.22")), "1.22").text)["foods"]
    assert len(foods) == 17
    assert [one["food"] for one in foods[:3]] == ["Golden Peanut", "Butter Bar", "Golden Jam"]
    peanut = foods[0]
    assert (peanut["effect"], peanut["percent"], peanut["stacks"]) == (
        "Increases Mining Efficiency by X%.", True, [10000, 100000, 1000000])
    # 30 * .05 * L * (1 + L / 2.14), L the game's getLOG(1 + 1e3 * 10^tier).
    log = math.log(10001) / 2.30259
    assert math.isclose(peanut["bonuses"][0], 30 * 0.05 * log * (1 + log / 2.14), rel_tol=1e-12)
    assert foods[1]["percent"] is False
    cheese = next(one for one in foods if one["food"] == "Golden Cheese")
    assert (cheese["effect"], cheese["percent"]) == ("Claiming AFK gains levels up shrines X% faster.", True)
