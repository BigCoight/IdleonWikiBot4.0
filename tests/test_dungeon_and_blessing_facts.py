"""The Dungeon passive caps and the Divinity blessings, read from the game's code."""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.facts import FactNotFound, read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.world_1.dungeons.passive_stats.dungeon_passive_caps import (
    DUNGEON_PASSIVE_CAPS,
)
from idleonwikibot.facts.world_5.divinity.divinity_blessings import DIVINITY_BLESSINGS

DUNG = 'c.asNumber(a.engine.getGameAttribute("DungUpg")[{row}][0|i])'


def read_caps_in(code: str) -> object:
    raw = f"function screen(){{{code}}}".encode()
    records, refused = read_facts(parse(raw), raw, (DUNGEON_PASSIVE_CAPS,))
    if refused:
        raise FactNotFound(refused["dungeon_passive_caps"])
    return records["dungeon_passive_caps"]


def test_each_source_is_bought_under_its_own_cap() -> None:
    code = "100>" + DUNG.format(row=1) + "&&x;50>" + DUNG.format(row=5) + ";50<=" + DUNG.format(row=5)
    assert read_caps_in(code) == {"Dungeon": 100, "Flurbo": 50}


def test_a_source_with_two_caps_is_refused() -> None:
    code = "100>" + DUNG.format(row=1) + ";99>" + DUNG.format(row=1) + ";50>" + DUNG.format(row=5)
    with pytest.raises(FactNotFound, match="Dungeon"):
        read_caps_in(code)


BLESSING = (
    'q._customBlock_Divinity=function(e,t){if("BlessingMaxLV"==e)return Math.round(100+'
    '(m._customBlock_Thingies("CoralKidUpgBonus",1,0)));return 0};'
    'function screen(){x<m._customBlock_Divinity("BlessingMaxLV",0,0)&&(0==this._GenINFO[82]||2==this._GenINFO[82]?'
    '(this._DN2=c.asNumber(a.engine.getGameAttribute("Gaming")[0]),y):1==this._GenINFO[82]?'
    '(this._DN2=c.asNumber(a.engine.getGameAttribute("Sailing")[1][0]),y):3==this._GenINFO[82]?'
    '(this._DN2=a.engine.getGameAttribute("Money"),y):(this._DN2=c.asNumber(a.engine.getGameAttribute("Divinity")[39]),y))}'
)


def read_blessings_in(code: str) -> object:
    raw = code.encode()
    records, refused = read_facts(parse(raw), raw, (DIVINITY_BLESSINGS,))
    if refused:
        raise FactNotFound(refused["divinity_blessings"])
    return records["divinity_blessings"]


def test_a_blessing_is_paid_in_its_gods_currency() -> None:
    assert read_blessings_in(BLESSING) == {
        "currencies": {"0": "Bits", "1": "Treasure", "2": "Bits", "3": "Coins"},
        "otherwise": "Atoms",
        "maxLevel": 100,
    }


def test_a_currency_with_no_name_is_refused() -> None:
    with pytest.raises(FactNotFound):
        read_blessings_in(BLESSING.replace('getGameAttribute("Money")', 'getGameAttribute("Gems")'))
