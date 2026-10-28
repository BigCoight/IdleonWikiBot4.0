"""The talents whose most levels a merit, a dream cloud or an Upgrade Vault upgrade sets.

The reader is checked on snippets written the way the minified bundle writes
them; the books it adds on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.talents.talent_max_routes import TALENT_MAX_ROUTES
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.talents.talent_book_library.talent_book_repo import (
    TalentBookRepo,
)

MAX = 'a.engine.getGameAttribute("SkillLevelsMAX")'
TASKS = 'c.asNumber(a.engine.getGameAttribute("Tasks")[2][0|c.asNumber(this._GenINFO[2])][0|this._TriggerNUM])'


def read(body: str) -> dict[str, Json]:
    source = f"function f(e){{{body}}}".encode()
    return table(TALENT_MAX_ROUTES.read(parse(source).root_node, source))


def test_the_three_routes_are_read_with_their_talent() -> None:
    record = read(
        f"if(0==this._GenINFO[2]){{if(3==this._TriggerNUM){{{MAX}[627]=5*({TASKS}+1)}}}}"
        f'-1==c.asNumber(a.engine.getGameAttribute("WeeklyBoss").h.d_4)&&({MAX}[656]=200);'
        f'0<m._customBlock_Summoning("VaultUpgBonus",49,0)&&({MAX}[658]=m._customBlock_Summoning("VaultUpgBonus",49,0));'
    )
    assert record == {"routes": [
        {"kind": "merit", "talent": 627, "shop": 0, "row": 3, "per": 5},
        {"kind": "dream", "talent": 656, "cloud": 5, "level": 200},
        {"kind": "vault", "talent": 658, "upgrade": 49},
    ]}


def test_a_talent_raised_by_others_is_no_route() -> None:
    with pytest.raises(FactNotFound, match="no entry of merit, vault, dream"):
        read(f"{MAX}[10]=100+k._customBlock_GetTalentNumber(1,81);")


def test_a_merit_outside_a_shop_test_is_refused() -> None:
    with pytest.raises(FactNotFound, match="no guard the tests name"):
        read(f"{MAX}[627]=5*({TASKS}+1);")


def test_each_route_is_a_book_at_its_most(cut: Callable[..., Version]) -> None:
    books = TalentBookRepo.load(cut())

    def routes(talent: int) -> list[tuple[str, int | None, int | None]]:
        return [(one.name, one.low, one.high) for one in books.require(str(talent)).books
                if one.origin == "talent_max_routes"]

    assert routes(627) == [("World 1 Merit Shop", 5, 50)]
    assert routes(652) == [("World 5 Merit Shop", 30, 300)]
    assert routes(656) == [("Dream Cloud #5", 200, 200)]
    assert routes(658) == [("Upgrade Vault: Quest KAPOW!", 1, 200)]
