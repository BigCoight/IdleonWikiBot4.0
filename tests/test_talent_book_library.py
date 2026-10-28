"""The Talent Book Library's least and most level, read from the game's code, and its figures on 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.extract.facts import FactNotFound, read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.talents.talent_book_library.talent_book_levels import (
    TALENT_BOOK_LEVELS,
)
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.talents.talent_book_library.talent_book_library import (
    TalentBookLibrary,
)


def attr(name: str, at: str) -> str:
    return f'c.asNumber(a.engine.getGameAttribute("{name}")[{at}])'


LEAST = (f'"minBookLv"==e?Math.round(101+5*{attr("GemItemsPurchased", "113")}+(q._customBlock_GetBribeBonus("18")+'
         f'{attr("Atoms", "7")})):')
MOST = (f'"maxBookLv"==e?Math.round(125+m._customBlock_Sailing("ArtifactBonus",21,0)+m._customBlock_Summoning("WinBonus",19,0)'
        f'+10*Math.min({attr("Atoms", "7")},1)+(Math.min(5,Math.max(0,5*p._customBlock_AchieveStatus(145)))'
        '+p._customBlock_SaltLick(4)+c.asNumber(a.engine.getGameAttribute("CustomLists").h.TaskShopDesc[2][2][11])*'
        f'{attr("Tasks", "2][2][2")})):0')
WINNER = ('19==t?3.5*c.asNumber(a.engine.getGameAttribute("DNSM").h.SummWinBonus[0|t])*(1+m._customBlock_Ninja("PristineBon",8,0)'
          f'/100)*(1+10*{attr("GemItemsPurchased", "11")}/100)*(1+(m._customBlock_Sailing("ArtifactBonus",32,0)+(Math.min(10,'
          f'{attr("Tasks", "2][5][4")})+(p._customBlock_AchieveStatus(379)+(p._customBlock_AchieveStatus(373)+'
          '(m._customBlock_GetSetBonus("GODSHARD_SET","Bonus",0,0)+50*m._customBlock_Thingies("Have_ban_i",0,0))))))/100):0')


def read(code: str) -> Any:
    raw = f"function f(e,t){{x={LEAST}{code};y={WINNER}}}".encode()
    records, refused = read_facts(parse(raw), raw, (TALENT_BOOK_LEVELS,))
    if refused:
        raise FactNotFound(refused[TALENT_BOOK_LEVELS.name])
    return records[TALENT_BOOK_LEVELS.name]


def test_both_formulas_and_the_winner_bonus_are_read() -> None:
    record = read(MOST)
    assert record["least"] == {"base": 101.0, "gem_each": 5.0, "gem": 113, "bribe": 18, "atom": 7}
    assert (record["most"]["base"], record["most"]["artifact"], record["most"]["winner"], record["most"]["merit"]) == (
        125.0, 21, 19, [2, 2])
    assert record["winner"] == {
        "bonus": 19, "times": 3.5, "charm": 8, "gem_each": 10.0, "gem": 11, "artifact": 32, "merit_most": 10.0,
        "merit": [5, 4], "achievements": [379, 373], "set": "GODSHARD_SET", "bundle_each": 50.0, "bundle": "i"}


def test_another_shape_is_refused() -> None:
    with pytest.raises(FactNotFound):
        read(MOST.replace("SaltLick(4)", "SaltLick(4)*2"))


def test_the_figures_are_the_game_s(cut: Callable[..., Version]) -> None:
    page = json.loads(TalentBookLibrary(Source.for_version(build := cut()), build.version).page().text)
    values = page["_tables"]["levels"]["values"]
    least, most = values["least"], values["most"]
    assert least["sources"]["bribe"] == {"name": "Library Double Agent", "each": 4, "times": 1}
    assert (least["sources"]["gem"]["times"], least["sources"]["atom"]["times"]) == (4, 70)
    assert least["total"] == 101 + 4 + 20 + 70
    assert most["sources"]["artifact"] == {"name": "Fury Relic", "each": 25, "times": 6}
    winner = most["winner"]
    assert (winner["battles"], winner["alone"]) == (4, 14)
    assert winner["most"] == pytest.approx(14 * 1.3 * 1.5 * (1 + (150 + 10 + 2 + 15 + 50) / 100))
    assert most["total"] == round(125 + 10 + 20 + 5 + 10 + 150 + winner["most"])
