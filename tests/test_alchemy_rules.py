"""Alchemy's code-held rules, read from the game's code.

The readers are checked on snippets written the way the minified bundle writes
them; the data page on build 1.22 (``test_wiki_alchemy``).
"""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.shapes.values import rows, table
from idleonwikibot.facts.world_2.alchemy.alchemy_rules import ALCHEMY_RULES
from idleonwikibot.facts.world_2.alchemy.alchemy_shop_rewards import ALCHEMY_SHOP_REWARDS
from idleonwikibot.facts.world_2.alchemy.level_up_gift import LEVEL_UP_GIFT
from idleonwikibot.models.world_2.alchemy.alchemy_rules import AlchemyShopReward

N = 'a.engine.getGameAttribute("DNSM").h.CauldStatDN1'
PCT = 'c.asNumber(a.engine.getGameAttribute("CustomLists").h.AlchemyVialItemsPCT[v])'
LEVEL = 'a.engine.getGameAttribute("CauldronInfo")[4][0|this._DN4]'


def rules(formula: str) -> bytes:
    return (
        f'function f(e,t,i){{if("MaxCauldronQTY"==e)return e=x,0=={N}?.01:1=={N}?.15:2=={N}?.75:{formula};'
        'if("VialCosts"==e)return 0==i?a.engine.getGameAttribute("CustomLists").h.AlchemyVialQTYreq[0|c.asNumber(x[4][0|t])]'
        ':3*(c.asNumber(x[4][0|t])-1+1);}'
        # The vial roll is found by its own "NewVial", as on 1.22.
        f'function g(){{w="NewVial";if(13>c.asNumber({LEVEL}))y=1;e._VialRNG=c.randomInt(1,100);'
        f'z=e._VialRNG>=Math.round(100-{PCT})}}'
    ).encode()


def test_the_rules_are_read() -> None:
    source = rules(f"1+Math.pow(3*(c.asNumber({N})-2),2.2)*Math.pow(1.3,c.asNumber({N})-2)")
    record = table(ALCHEMY_RULES.read(parse(source).root_node, source))
    assert record["unlock_fixed"] == [0.01, 0.15, 0.75]
    assert (record["unlock_scale"], record["unlock_shift"], record["unlock_power"], record["unlock_growth"]) == (
        3.0, 2.0, 2.2, 1.3)
    assert (record["vial_liquid_per_level"], record["vial_dice"], record["vial_max_level"]) == (3.0, 100.0, 13.0)


def test_a_formula_of_another_shape_is_refused() -> None:
    source = rules(f"Math.pow(2,c.asNumber({N}))")
    with pytest.raises(FactNotFound):
        ALCHEMY_RULES.read(parse(source).root_node, source)


SHOP = (
    'x.prototype={_customEvent_AlchShopPurchase:function(){var e=this;'
    '"0"==this._TRIGGERtext?(this._DummyNumber3=c.randomFloat(),this._DTreward=.5>this._DummyNumber3?"A":'
    '.6>this._DummyNumber3||.8>this._DummyNumber3?"B":"Gold"+c.randomInt(0,1),k._customBlock_GiveItem(this._DTreward,1))'
    ':"2"==this._TRIGGERtext?(this._DTreward=""+k._customBlock_GiveItem("Water",1))'
    ':"6"==this._TRIGGERtext?(a.b=1)'
    ':"17"==this._TRIGGERtext&&(this._DTreward=""+k._customBlock_GiveItem("Point",2))}}'
)


def test_the_shop_rewards_are_read() -> None:
    source = SHOP.encode()
    record = table(ALCHEMY_SHOP_REWARDS.read(parse(source).root_node, source))
    purchases = table(record, "purchases")
    assert set(purchases) == {"0", "2", "17"}
    assert purchases["2"] == {"item": "Water", "quantity": 1.0}
    assert purchases["17"] == {"item": "Point", "quantity": 2.0}
    odds = dict(AlchemyShopReward.model_validate({"index": 0, **table(purchases, "0")}).odds())
    # `.6>R||.8>R` is the step below .8; the random pick splits the rest alike.
    assert {key: round(value, 6) for key, value in odds.items()} == {"A": 0.5, "B": 0.3, "Gold0": 0.1, "Gold1": 0.1}


def test_a_reward_of_another_shape_is_refused() -> None:
    source = SHOP.replace('"Gold"+c.randomInt(0,1)', "pick()").encode()
    with pytest.raises(FactNotFound):
        ALCHEMY_SHOP_REWARDS.read(parse(source).root_node, source)


R = "this._DummyNumber4"
T = "this._DummyText"
LV = 'c.asNumber(a.engine.getGameAttribute("Lv0")'


def gift(last: str) -> bytes:
    return (
        f"function h(i){{{R}=c.randomFloat(),30<{LV}[0])&&3e-4>{R}?{T}=\"EquipmentHats21\""
        f":20>{LV}[i])&&.35>{R}||.32>{R}?{T}=\"PremiumGem\""
        f':.4>{R}?100>c.asNumber(a.engine.getGameAttribute("OptionsList")[32])?{T}=.38>{R}?"Candy1":"Candy2"'
        f':{T}="PremiumGem"'
        f":.41>{R}&&4==i?{T}=\"Line6\""
        f':.6>{R}?{T}="Statue"+c.randomInt(1,3)'
        f':.605>{R}&&0==a.engine.getGameAttribute("StampLevel")[0][22]?{T}="StampA23"'
        f":.75>{R}?{T}=\"Food\"+Math.min(Math.ceil({LV}[0])/33),3):{last},{R}=1,"
        '0==a.engine.getGameAttribute("QuestComplete").h.Goldric4&&(i=1,q._customBlock_DropSomething("Quest26",1))}'
    ).encode()


def test_the_gift_is_read() -> None:
    source = gift(f'{T}="Quest25"')
    record = table(LEVEL_UP_GIFT.read(parse(source).root_node, source))
    bands = rows(record, "bands")
    assert bands[0] == {"class_level_above": 30.0, "below": 0.0003, "items": ["EquipmentHats21"]}
    assert bands[1] == {"below": 0.32, "skill_level_below": 20.0, "below_then": 0.35, "items": ["PremiumGem"]}
    assert bands[2]["gifts_below"] == 100.0 and bands[2]["otherwise"] == ["PremiumGem"]
    assert [one["items"] for one in rows(bands[2], "bands")] == [["Candy1"], ["Candy2"]]
    assert bands[3]["skill"] == 4.0
    assert bands[4] == {"below": 0.6, "items": ["Statue1", "Statue2", "Statue3"], "pick": "random"}
    assert bands[5]["stamp_unowned"] == [0.0, 22.0]
    assert bands[6] == {"below": 0.75, "items": ["Food1", "Food2", "Food3"], "pick": "class_level", "per": 33}
    assert bands[7] == {"below": None, "items": ["Quest25"]}
    assert (record["while_quest"], record["also"]) == ("Goldric4", "Quest26")


def test_a_condition_of_another_kind_is_refused() -> None:
    source = gift(f'9==j?{T}="X":{T}="Quest25"')
    with pytest.raises(FactNotFound):
        LEVEL_UP_GIFT.read(parse(source).root_node, source)
