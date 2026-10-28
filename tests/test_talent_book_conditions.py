"""What the code checks before it hands a talent book over: a chat phrase, a kill, an island.

The reader is checked on snippets written the way the minified bundle writes
them; the books on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.talents.talent_book_library.talent_book_conditions import (
    TALENT_BOOK_CONDITIONS,
)
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.talents.talent import talent_rows

MERIT = 'c.asNumber(a.engine.getGameAttribute("Tasks")[2][0][6])'
DROP = 'q._customBlock_DropSomething("TalentBook1",{},1,0,0,this._MonsterNODE)'
CHAT = ('if("MORE_LIKE_POOPY_PETE"==this._ChatBubbleText.toUpperCase()||"More_like_Poopy_Pete"==this._ChatBubbleText)'
        'if(-1==a.engine.getGameAttribute("SkillLevelsMAX")[625]){x=1}')
KILL = (f'("babayaga"==this._MonsterType||"poopBig"==this._MonsterType)&&0<{MERIT}'
        f"&&.1*(1+30*{MERIT}/100)>c.randomFloat()&&(.5<c.randomFloat()?"
        + DROP.format('c.asNumber("3628"+4*c.randomInt(5,25))') + ":"
        + DROP.format('c.asNumber("3629"+4*c.randomInt(5,25))') + ");")
ISLAND = ("if(0==this._GenINFO[1]){t=1;7==t?" + DROP.format("3649200") + ":0}"
          "else if(4==this._GenINFO[1]){.011>c.randomFloat()&&" + DROP.format("3653200") + "}")


def read(body: str) -> dict[str, Json]:
    source = f"function f(){{{body}}}".encode()
    return table(TALENT_BOOK_CONDITIONS.read(parse(source).root_node, source))


def test_a_phrase_a_kill_and_two_islands() -> None:
    assert read(CHAT + KILL + ISLAND) == {
        "chat": [{"talent": 625, "phrase": "More_like_Poopy_Pete"}],
        "kills": [{"codes": ["3628", "3629"], "monsters": ["babayaga", "poopBig"], "shop": 0, "row": 6,
                   "chance": 0.1, "per_purchase": 30}],
        "islands": [{"code": "3649200", "island": 0, "chance": None},
                    {"code": "3653200", "island": 4, "chance": 0.011}],
    }


def test_nothing_found_is_refused() -> None:
    with pytest.raises(FactNotFound, match="no chat phrase"):
        read("x=1;")


def test_the_books_carry_their_conditions(cut: Callable[..., Version]) -> None:
    rows = {row["id"]: row for row in talent_rows(Source.for_version(cut()))}
    coded = {talent: next(book for book in rows[talent]["books"] if book["kind"] == "Code")
             for talent in (625, 631, 653)}
    assert coded[625]["phrase"] == "More like Poopy Pete"
    assert (coded[631]["monsters"], coded[631]["meritWorld"], coded[631]["meritRow"]) == (
        ["Baba Yaga", "Dr Defecaus"], 1, 7)
    assert (coded[653]["island"], coded[653]["chance"]) == ("Shimmer Island", 0.011)


def test_the_liquid_shop_book_carries_its_first_price(cut: Callable[..., Version]) -> None:
    rows = {row["id"]: row for row in talent_rows(Source.for_version(cut()))}
    book = next(book for book in rows[621]["books"] if book["kind"] == "Code")
    assert (book["cost"], book["liquid"]) == (50.0, 1)
