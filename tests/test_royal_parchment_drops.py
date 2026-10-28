"""The Parchment monster's drops by the killer's class, read from the game's code."""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.facts import FactNotFound, read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.world_6.royal_armory.royal_parchment_drops import (
    ROYAL_PARCHMENT_DROPS,
)

ACTOR = 'n.__cast(e.behaviors.getBehavior("ActorEvents_1"),B)'
CLASS = 'a.engine.getGameAttribute("CharacterClass")'


def code(other: str = "1") -> str:
    kill = (
        f'"fm_rat"=={ACTOR}._MonsterType&&(16=={CLASS}?c.randomFloat()<m._customBlock_RoyalG("ParchmentDrop",0,0)'
        f'&&q._customBlock_DropSomething("RGenh",Math.floor(1+m._customBlock_RoyalG("ParchmentDouble",0,0)),0,0,0,'
        f'{ACTOR}._MonsterNODE,0,e.getX(),{ACTOR}._MonsterNODE)'
        f':q._customBlock_DropSomething("RGenhB",{other},0,0,0,{ACTOR}._MonsterNODE,0,e.getX(),{ACTOR}._MonsterNODE))'
    )
    rules = (
        'if("ParchmentDrop"==e)return 1<=m._customBlock_RoyalG("ArmoryUpgBonus",37,0)?.001*(1+'
        'm._customBlock_RoyalG("ArmoryUpgBonus",38,0)/100):.001;'
        'if("ParchmentDouble"==e)return m._customBlock_RoyalG("ArmoryUpgBonus",39,0)/100;'
    )
    return f"function kill(e){{{kill}}}function royal(e){{{rules}}}"


def read(source: str) -> object:
    raw = source.encode()
    records, refused = read_facts(parse(raw), raw, (ROYAL_PARCHMENT_DROPS,))
    if refused:
        raise FactNotFound(refused[ROYAL_PARCHMENT_DROPS.name])
    return records[ROYAL_PARCHMENT_DROPS.name]


def test_each_class_s_parchment_is_read() -> None:
    assert read(code()) == {
        "monster": "fm_rat", "royal_class": 16, "item": "RGenh", "chance": 0.001, "double_row": 39,
        "other_item": "RGenhB", "other_quantity": 1,
    }


def test_another_shape_is_refused() -> None:
    with pytest.raises(FactNotFound):
        read(code(other="c.randomInt(1,3)"))
