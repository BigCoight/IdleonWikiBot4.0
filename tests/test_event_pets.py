"""The event pet gambles, read from the game's code, and ``Module:EventPets/data.json`` on 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.extract.facts import read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.events.event_pet_gambles import EVENT_PET_GAMBLES
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.account.pets.event_pets import EventPets

STARS = "Math.round(Math.max(0,c.asNumber(u.getMyStars())))"
GUARANTEE = "c.asNumber(u.getCompanionGuarantee(601))"
PET = (
    f"function f(){{(2999<c.asNumber(u.getMyStars())||0<{GUARANTEE})&&(x=1);"
    f"{STARS}>=c.asNumber(this._GenINFO[263])&&(this._GenINFO[266]={STARS},u.buyCompanionBox(601),y=1);"
    f'this._DT1="1_in_"+Math.round(10*(100-Math.min(99,Math.max(0,{GUARANTEE})/2)))/10;'
    f"this._DN1=Math.round(60-Math.max(0,{GUARANTEE}));"
    "this._UIinventory15On=[];"
    "this._GenINFO.push(null),this._GenINFO.push(0),this._GenINFO.push(160),this._GenINFO.push(290)}"
)


def read(raw: bytes) -> Any:
    records, refused = read_facts(parse(raw), raw, (EVENT_PET_GAMBLES,))
    assert not refused, refused
    return records[EVENT_PET_GAMBLES.name]


def test_the_event_pet_gamble_is_read() -> None:
    assert read(PET.encode()) == {"wish": None, "pet": {
        "box": 601, "pet": 160, "cost": 290, "least": 3000, "base": 100.0, "cap": 99.0, "divide": 2.0, "pity": 60}}


def test_a_build_without_either_screen_reads_none() -> None:
    assert read(b"function f(){x=1}") == {"wish": None, "pet": None}


def test_each_edition_s_gamble_is_the_game_s(cut: Callable[..., Version]) -> None:
    page = json.loads(EventPets(Source.for_version(build := cut()), build.version).page().text)
    rows = {one["edition"]: one for one in page["_tables"]["gambles"]["rows"]}
    assert list(rows) == ["Giftmas 2025", "Goldrush 2026", "Anniversary 2026", "Summer Break 2026", "Cropfall 2026"]
    giftmas = rows["Giftmas 2025"]
    assert (giftmas["cost"], giftmas["least"], giftmas["sure"], giftmas["carries"]) == (275, None, 80, False)
    assert giftmas["first_chance"] == pytest.approx(1 / 80)
    assert giftmas["last_chance"] == pytest.approx(1 / 44.7)
    cropfall = rows["Cropfall 2026"]
    assert (cropfall["pet"], cropfall["cost"], cropfall["least"], cropfall["sure"], cropfall["carries"]) == (
        "Verminous", 375, 3000, 60, True)
    assert (cropfall["first_chance"], cropfall["last_chance"]) == (pytest.approx(1 / 100), pytest.approx(1 / 70.5))
    assert [rows[one]["cost"] for one in ("Goldrush 2026", "Anniversary 2026", "Summer Break 2026")] == [290, 295, 295]
