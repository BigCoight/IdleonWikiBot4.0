"""Summoning's stones: which opponents each fields, read from the game's code.

The reader is checked on a snippet written the way the minified bundle writes
it; the repository on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.summoning_stones import read_summoning_stones
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world6.summoning_battle_repo import SummoningBattleRepo
from idleonwikibot.repos.world6.summoning_stone_repo import SummoningStoneRepo

CL = 'a.engine.getGameAttribute("CustomLists").h'


def choice(last: str) -> bytes:
    return (
        "x.prototype={f:function(){this._GenINFO[132]=0==this._GenINFO[146]?"
        f'{CL}.SummonEnemies[0].indexOf("Pet1")+c.asNumber(this._GenINFO[143][0]):'
        f'11==this._GenINFO[146]?Math.round({CL}.SummonEnemies[0].indexOf("babaMummy")+1):{last}}}}};'
    ).encode()


def test_each_stone_is_read_with_its_first_opponent_and_the_deathnote_offset() -> None:
    source = choice(
        f"{CL}.SummonEnemies[0].indexOf({CL}.DeathNoteMobs[c.asNumber(this._GenINFO[146])-1|0][0])"
    )
    record = read_summoning_stones(parse(source).root_node, source)
    assert record == {
        "first_opponent": {"0": "Pet1", "11": "babaMummy"},
        "deathnote_offset": 1,
    }


def test_a_last_branch_not_reading_the_deathnote_is_refused() -> None:
    source = choice(f'{CL}.SummonEnemies[0].indexOf("other")')
    with pytest.raises(FactNotFound):
        read_summoning_stones(parse(source).root_node, source)


def test_build_122_stones_field_the_wikis_battles(
    extracted: Callable[[str], Version],
) -> None:
    version = extracted("1.22")
    stones = SummoningStoneRepo.load(version).as_list
    # White through Teal, as the wiki's stone tables count them; stone 8 has no
    # Deathnote list yet.
    assert [len(one.opponents) for one in stones] == [9, 15, 11, 14, 13, 13, 14, 18, 0]
    battles = {one.index: one for one in SummoningBattleRepo.load(version).as_list}
    assert str(battles[stones[0].opponents[0]].name) == "Pablo and his Plump Piggies"
    # The boss mode's opponents follow its first, one per stone; its HP is the
    # base the wiki's 2 * base * 4000 ** round starts from.
    assert (stones[0].boss, stones[0].boss_hp) == (106, 250000)
