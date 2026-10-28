"""The Talent Book Library's highest book level, read term by term from ``maxBookLv``.

The reader is checked on a snippet written the way the minified bundle writes
it; the VIP shelf's books on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.talents.talent_book_library.library_book_max import (
    LIBRARY_BOOK_MAX,
)
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.talents.talent_book_library.talent_book_repo import (
    TalentBookRepo,
)

SUM = ('125+m._customBlock_Sailing("ArtifactBonus",21,0)+m._customBlock_Summoning("WinBonus",19,0)'
       '+10*Math.min(c.asNumber(a.engine.getGameAttribute("Atoms")[7]),1)'
       '+(Math.min(5,Math.max(0,5*p._customBlock_AchieveStatus(145)))+p._customBlock_SaltLick(4)'
       '+c.asNumber(a.engine.getGameAttribute("CustomLists").h.TaskShopDesc[2][2][11])'
       '*c.asNumber(a.engine.getGameAttribute("Tasks")[2][2][2]))')


def read(total: str) -> dict[str, Json]:
    source = f'function f(e){{return"maxBookLv"==e?Math.round({total}):0}}'.encode()
    return table(LIBRARY_BOOK_MAX.read(parse(source).root_node, source))


def test_each_term_is_read_with_what_it_reads() -> None:
    assert read(SUM) == {"base": 125, "terms": [
        {"kind": "artifact", "index": 21}, {"kind": "win_bonus", "index": 19},
        {"kind": "atom", "levels": 10, "index": 7}, {"kind": "achievement", "levels": 5, "index": 145},
        {"kind": "salt_lick", "index": 4}, {"kind": "merit", "shop": 2, "row": 2},
    ]}


def test_a_term_of_another_kind_is_refused() -> None:
    with pytest.raises(FactNotFound, match="none of the kinds read"):
        read("125+m._customBlock_Other(3)")


def test_the_vip_shelf_lends_at_the_library_s_highest(cut: Callable[..., Version]) -> None:
    books = TalentBookRepo.load(cut())
    shelf = [one for one in books.require("644").books if one.origin == "library_book_max"]
    assert [(one.name, one.high, one.more) for one in shelf] == [
        ("Talent Book Library, VIP shelf at 75% VIP membership", 230, "+{ Library Max")]
