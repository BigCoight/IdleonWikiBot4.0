"""The drops a star sign's bonus rolls for, read from the AFK claim and the kill code.

The reader is checked on snippets written the way the minified bundle writes
them; the signs on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.misc.star_sign_drops import read_star_sign_drops
from idleonwikibot.repos.misc.star_sign_repo import StarSignRepo
from idleonwikibot.repos.version import Version

KEY = 'c.asNumber(a.engine.getGameAttribute("DNSM").h.StarSigns.h.{})'
NUMBER = 'a.engine.getGameAttribute("DummyNumber")'
TEXT = "a.engine.gameAttributes.h.DummyText"
CANDY = (f"7.9<=e._AwayTime/3600&&c.randomFloatBetween(0,100)<{KEY.format('TimeCandy')}"
         f"&&(r=c.randomFloatBetween(0,100),a.engine.gameAttributes.h.DummyNumber=r,"
         f'.5>{NUMBER}?{TEXT}="Timecandy4":20>{NUMBER}?{TEXT}="Timecandy2":{TEXT}="Timecandy1");')
RING = (f'1<={KEY.format("RingDrop")}&&69==c.randomInt(1,1e6)'
        f'&&q._customBlock_DropSomething("EquipmentRings15",1,0,0,0,this._MonsterNODE);')


def read(body: str) -> dict[str, object]:
    source = f"function f(){{{body}}}".encode()
    return dict(read_star_sign_drops(parse(source).root_node, source))


def test_a_candy_roll_and_a_kill_drop() -> None:
    assert read(CANDY + RING) == {
        "candy": [{"key": "TimeCandy", "hours": 7.9, "odds": [
            {"item": "Timecandy4", "below": 0.5}, {"item": "Timecandy2", "below": 20.0},
            {"item": "Timecandy1", "below": None}]}],
        "items": [{"key": "RingDrop", "item": "EquipmentRings15", "one_in": 1000000}],
    }


def test_a_roll_with_no_claim_length_is_refused() -> None:
    with pytest.raises(FactNotFound, match="no claim length"):
        read(CANDY.replace("7.9<=e._AwayTime/3600&&", ""))


def test_gum_drop_s_candies_share_the_roll(extracted: Callable[[str], Version]) -> None:
    signs = {str(one.name).replace("_", " "): one for one in StarSignRepo.load(extracted("1.22")).as_list}
    assert signs["Gum Drop"].candy_hours == 7.9
    assert [chance for _, chance in signs["Gum Drop"].candy] == [0.5, 2.5, 17.0, 80.0]
    assert (signs["Blue Hedgehog"].drop_item, signs["Blue Hedgehog"].drop_one_in) == ("EquipmentRings15", 1000000)
