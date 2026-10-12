"""The It's Your Birthday! talent's gift, read from the game's code, and its table."""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound, read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.misc.birthday_gift import BIRTHDAY_GIFT
from idleonwikibot.repos.talent.birthday_gift_drop_facts import BirthdayGiftDropFacts
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.birthday_card import BirthdayCard

N = 'a.engine.getGameAttribute("DummyNumber")'
SET = "a.engine.gameAttributes.h."


def code(double: str = f"20>{N}?{SET}DummyNumber=2:{SET}DummyNumber=1") -> bytes:
    bands = (f'4>{N}?{SET}DummyText="ResetFrag":46>{N}?{SET}DummyText="ExpBalloon2":{SET}DummyText="PremiumGem"')
    return (
        'function f(){"Gift"==this._Ani&&c.runLater(450,(function(e){e=a.engine;var t=c.randomFloatBetween(0,100);'
        f"for(e.gameAttributes.h.DummyNumber=t,{bands},e=a.engine,t=c.randomFloatBetween(0,100),"
        f"e.gameAttributes.h.DummyNumber=t,{double},e=0;e<1;)e++;"
        "k._customBlock_GetTalentNumber(1,25)>c.randomFloatBetween(.05,100)&&(x=1)}),this.actor)}"
    ).encode()


def read(raw: bytes) -> object:
    records, refused = read_facts(parse(raw), raw, (BIRTHDAY_GIFT,))
    if refused:
        raise FactNotFound(refused[BIRTHDAY_GIFT.name])
    return records[BIRTHDAY_GIFT.name]


def test_the_bands_and_the_double_drop_are_read() -> None:
    assert read(code()) == {
        "bands": [{"below": 4.0, "item": "ResetFrag"}, {"below": 46.0, "item": "ExpBalloon2"},
                  {"below": None, "item": "PremiumGem"}],
        "double_below": 20.0, "double_times": 2, "talent": 25,
    }


def test_a_double_drop_of_another_shape_is_refused() -> None:
    with pytest.raises(FactNotFound):
        read(code(double=f"{SET}DummyNumber=c.randomInt(1,3)"))


def test_the_gift_is_nine_items_whose_chances_fill_the_draw(extracted: Callable[[str], Version]) -> None:
    gifts = BirthdayGiftDropFacts.load(extracted("1.22")).as_list
    assert [(one.item, one.chance) for one in gifts] == [
        ("ResetFrag", 0.04), ("Timecandy1", 0.06), ("Timecandy2", 0.03), ("Timecandy3", 0.015),
        ("Timecandy4", 0.005), ("FoodPotYe2", 0.15), ("ExpBalloon1", 0.1), ("ExpBalloon2", 0.06),
        ("PremiumGem", 0.54),
    ]
    assert sum(one.chance for one in gifts) == pytest.approx(1)
    page = json.loads(BirthdayCard(Source.for_version(extracted("1.22")), "1.22").page().text)
    talent = page["_tables"]["talent"]
    assert talent["values"] == {"double_chance": 0.2, "double_times": 2}
    assert talent["rows"][0] == {"item": "Talent Point Reset Fragment", "chance": 0.04}
