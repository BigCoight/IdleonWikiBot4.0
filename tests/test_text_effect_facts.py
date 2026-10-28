"""The code facts behind two text-against-effect notes: an artifact's capped bonus and a scaled blessing."""

from __future__ import annotations

from typing import Any

import pytest

from idleonwikibot.core.extract.facts import Fact, FactNotFound, read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.world_5.divinity.divinity_blessing_scale import (
    DIVINITY_BLESSING_SCALE,
)
from idleonwikibot.facts.world_5.sailing.artifacts.sailing_artifact_caps import (
    SAILING_ARTIFACT_CAPS,
)

CHESTS = (
    'm._customBlock_Sailing=function(e,t,i){if("MaxChests"==e)return Math.min(34,Math.round(5+'
    'c.asNumber(a.engine.getGameAttribute("GemItemsPurchased")[129])+(Math.min(4,m._customBlock_Sailing("ArtifactBonus",19,0))+'
    'p._customBlock_AchieveStatus(287))));if("BoatSpeed"==e)return 1+m._customBlock_Sailing("ArtifactBonus",2,0)/100;return 0};'
)

BLESSING = (
    'm._customBlock_Divinity=function(e,t,i){if("BlesssBonus"==e)return-1!=c.getCurrentSceneName().indexOf("Tutorial")?0:'
    '2==t?(e=a.engine.getGameAttribute("DNSM"),s=Math.max(1,x._customBlock_SkillStats("AllEfficiencies")),e.h.BlessyBunDN=s,'
    'c.asNumber(a.engine.getGameAttribute("Divinity")[28+t|0])*c.asNumber(a.engine.getGameAttribute("CustomLists").h.GodsInfo[0|t][14])'
    '*Math.min(1.8,Math.max(.1,4*Math.pow((c.asNumber(a.engine.getGameAttribute("DNSM").h.BlessyBunDN)+1e4)/'
    'Math.max(10*c.asNumber(a.engine.getGameAttribute("DNSM").h.BlessyBunDN)+10,1)*.01,2)))):'
    'c.asNumber(a.engine.getGameAttribute("Divinity")[28+t|0])*c.asNumber(a.engine.getGameAttribute("CustomLists").h.GodsInfo[0|t][14]);'
    'return 0};'
)


def read_in(code: str, fact: Fact[Any]) -> object:
    raw = code.encode()
    records, refused = read_facts(parse(raw), raw, (fact,))
    if refused:
        raise FactNotFound(refused[fact.name])
    return records[fact.name]


def test_an_artifact_read_under_min_is_capped() -> None:
    assert read_in(CHESTS, SAILING_ARTIFACT_CAPS) == {"caps": {"19": 4}}


def test_no_capped_artifact_is_refused() -> None:
    with pytest.raises(FactNotFound):
        read_in(CHESTS.replace("Math.min(4,", "(").replace(")+p._", "+p._", 1), SAILING_ARTIFACT_CAPS)


def test_the_scaled_blessing_and_its_bounds() -> None:
    assert read_in(BLESSING, DIVINITY_BLESSING_SCALE) == {"god": 2, "low": 0.1, "high": 1.8}


def test_a_blessing_with_no_scale_is_refused() -> None:
    with pytest.raises(FactNotFound):
        read_in(BLESSING.replace("Math.min(1.8,", "(").replace(",2)))):", ",2))):", 1), DIVINITY_BLESSING_SCALE)
