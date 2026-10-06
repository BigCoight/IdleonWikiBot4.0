"""The Coral Kid's and Dancing Coral's rules, read from the game's code.

The reader is checked on a snippet written the way the minified bundle writes
it; the data page on build 1.22.
"""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import coral_reef
from idleonwikibot.facts.world7.coral_rules import read_coral_rules
from idleonwikibot.repos.version import Version

LV = 'c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[Math.round(427+t)])'
SPEND = 'a.engine.getGameAttribute("Divinity")[24]'


def code(last_bonus: str) -> bytes:
    rules = (
        f'if("CoralKidUpgCost"==e)return 1==t?1e7*Math.pow(6,t)*Math.pow(1.25,{LV}):1e7*Math.pow(6,t)*Math.pow(1.1,{LV});'
        f'if("CoralKidUpgBonus"==e)return 0==t?10*{LV}:1==t?Math.round(2*{LV}):{last_bonus};'
        'if("DancingCoralBonus"==e)return m._customBlock_Thingies("DancingCoralBonus",t,999)*Math.max(0,'
        'c.asNumber(a.engine.getGameAttribute("TowerInfo")[Math.round(18+t)])-200);'
    )
    screen = (
        'this._GenINFO[118]="0,600,900";'
        f'if(2e7<=c.asNumber({SPEND}))if({SPEND}=c.asNumber({SPEND})-2e7,.1>c.randomFloat())x=1;'
        'y=c.asNumber(a.engine.getGameAttribute("Spelunk")[4][6])>i-18?Math.round(k(5)+100+j):0;'
        'this._DT1="Reef_Coral;Vibrant_Coral;",this._DT1="BUY_THIS_DANCE_FOR_"+n;'
    )
    return f"function f(e,t,i){{{rules}}}function g(){{{screen}}}".encode()


def test_the_rules_are_read() -> None:
    source = code(f"{LV}/(25+{LV})*20")
    record = read_coral_rules(parse(source).root_node, source)
    assert record["kid_level_growth"] == [1.1, 1.25, 1.1]
    assert record["kid_bonuses"] == [
        {"kind": "linear", "per": 10.0},
        {"kind": "linear", "per": 2.0},
        {"kind": "curve", "most": 20.0, "half": 25.0},
    ]
    assert (record["kid_first_cost"], record["kid_first_chance"]) == (2e7, 0.1)
    assert (record["shrine_levels"], record["bonus_from"]) == (100.0, 200.0)
    assert record["dancing_currencies"] == ["Reef_Coral", "Vibrant_Coral"]


def test_a_bonus_of_another_shape_is_refused() -> None:
    source = code(f"Math.sqrt({LV})")
    with pytest.raises(FactNotFound):
        read_coral_rules(parse(source).root_node, source)


def test_build_122_draws_the_reef_from_the_game(extracted: Callable[[str], Version]) -> None:
    page = json.loads(coral_reef.coral_reef_data(Source.for_version(extracted("1.22")), "1.22").text)
    assert page["fish"][0]["place"] == "Refraction Bend"
    # The wiki's own Coral Kid costs: 60M at 1.25x, then 360M at 1.1x.
    assert [(one["cost"], one["costGrowth"]) for one in page["kid"][1:3]] == [(6e7, 1.25), (3.6e8, 1.1)]
    assert page["kid"][3]["unlockLevel"] == 1250
    assert page["dancing"][1]["currency"] == "Vibrant Coral"
