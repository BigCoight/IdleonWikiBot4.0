"""The friend bonuses, read from the game's code, and ``Module:FriendBonuses/data.json`` on 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.extract.facts import FactNotFound, read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts._core.registry import fact_named
from idleonwikibot.facts.account.friends.friend_bonuses import FRIEND_BONUSES
from idleonwikibot.models.account.friends.friend_bonuses_record import FriendCurve
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.friends.friend_bonus_offer_repo import Reading, listing
from idleonwikibot.subjects.account.friends.friend_bonuses import FriendBonuses

ARM = "{n}==t?{base}*Math.min(1.5,.25+Math.min(3e4,Math.max(0,i))/(Math.min(3e4,Math.max(0,i))+12e3)*1.5)"
NAMES = '"{%_Total_Damage,{%_Class_EXP_gain,{%_filler"'


def code(offered: str = 'u.getServerVarLoadString("A_friendBons")', second: str = "30") -> bytes:
    arms = ARM.format(n=0, base=100) + ":" + ARM.format(n=1, base=second) + ":0"
    return (
        f'q._customBlock_Thingies=function(e,t,i){{if("FriendBonusQTY"==e)return {arms};'
        'if("FriendBonusXtraMulti"==e)return 1+(100*m._customBlock_Companions(30)+25*m._customBlock_CompLV2(44))/100;'
        f"return 0}};function screen(){{this._GeneralINFO.push({NAMES}),this._GeneralINFO.push({offered})}}"
    ).encode()


def read(raw: bytes) -> Any:
    records, refused = read_facts(parse(raw), raw, (fact_named(FRIEND_BONUSES.name),))
    if refused:
        raise FactNotFound(refused[FRIEND_BONUSES.name])
    return records[FRIEND_BONUSES.name]


def test_the_bonuses_and_their_curve_are_read() -> None:
    record = read(code())
    assert record["bonuses"] == [{"index": 0, "text": "{% Total Damage", "base": 100.0},
                                 {"index": 1, "text": "{% Class EXP gain", "base": 30.0}]
    assert record["curve"] == {"cap": 1.5, "floor": 0.25, "scale": 1.5, "level_cap": 30000.0, "half": 12000.0}
    assert (record["offered"], record["offered_by"]) == (None, "A_friendBons")
    assert record["shares"] == [{"companion": 30, "percent": 100.0, "plus": False},
                                {"companion": 44, "percent": 25.0, "plus": True}]
    assert read(code(offered='"0,1"'))["offered"] == [0, 1]


def test_arms_on_two_curves_are_refused() -> None:
    with pytest.raises(FactNotFound):
        read(code().replace(b"+12e3)*1.5):0", b"+11e3)*1.5):0"))


def test_a_bonus_is_worth_what_the_game_computes() -> None:
    curve = FriendCurve(cap=1.5, floor=0.25, scale=1.5, level_cap=30000, half=12000)
    # FriendBonusQTY(0, L) on 1.22, at three levels.
    assert [round(curve.worth(100, level), 4) for level in (100, 5000, 30000)] == [
        round(100 * min(1.5, 0.25 + 100 / 12100 * 1.5), 4), round(100 * (0.25 + 5000 / 17000 * 1.5), 4),
        round(100 * (0.25 + 30000 / 42000 * 1.5), 4)]
    assert curve.worth(100, 90000) == curve.worth(100, 30000)


def test_each_bonus_is_dated_by_the_builds_that_offered_it(cut: Callable[..., Version]) -> None:
    page = json.loads(FriendBonuses(Source.for_version(build := cut()), build.version).page().text)
    rows = {one["name"]: one for one in page["_tables"]["bonuses"]["rows"]}
    assert (rows["Total Damage"]["from"], rows["Total Damage"].get("until")) == ("2025-11-06", None)
    assert (rows["Extra Kills"]["from"], rows["Extra Kills"]["from_build"]) == ("2026-06-21", "1.19")
    # The server listed Extra Kills on 28 September and no longer on 14 October: its row stays.
    assert rows["Extra Kills"]["in_server_list"] is False
    assert (rows["Extra Kills"]["last_listed"], rows["Extra Kills"]["unlisted_since"]) == ("2026-09-28", "2026-10-14")
    assert rows["more Coins"]["in_server_list"] is True
    assert rows["Total Damage"]["most"] == pytest.approx(100 * (0.25 + 30000 / 42000 * 1.5))
    curves = page["_tables"]["bonuses"]["values"]["curves"]
    assert [one["curve"]["level_cap"] for one in curves] == [30000, 12000]


def test_a_listing_names_the_last_reading_that_held_a_bonus_and_the_first_after_it_that_did_not() -> None:
    readings = [Reading("2026-09-28", frozenset({0, 6})), Reading("2026-10-14", frozenset({0, 5})),
                Reading("2026-10-16", frozenset({0, 5}))]
    assert listing(readings, 6) == ("2026-09-28", "2026-10-14")
    assert listing(readings, 5) == ("2026-10-16", None)
    assert listing(readings, 3) == (None, None)
