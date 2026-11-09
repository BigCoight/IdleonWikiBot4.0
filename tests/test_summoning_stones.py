"""Summoning's stones: which opponents each fields, read from the game's code.

The reader is checked on a snippet written the way the minified bundle writes
it; the repository on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.world_6.summoning.summoning_essence_glyphs import (
    SUMMONING_ESSENCE_GLYPHS,
)
from idleonwikibot.facts.world_6.summoning.summoning_stones import SUMMONING_STONES
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_6.summoning.summoning_battle_repo import (
    SummoningBattleRepo,
)
from idleonwikibot.repos.world_6.summoning.summoning_stone_repo import SummoningStoneRepo

CL = 'a.engine.getGameAttribute("CustomLists").h'


#: The screen's count of a stone's fights, as the bundle writes it.
FIGHTS = (
    'this._DN5=0==n?9:7==n?m._customBlock_Thingies("W7sumfightsunlocked",0,0):'
    f"{CL}.DeathNoteMobs[n-1].length;"
)

#: `_customBlock_Thingies`' constant the count reads.
THINGIES = 'm._customBlock_Thingies=function(e){if("W7sumfightsunlocked"==e)return 18;return 0};'


def choice(last: str, fights: str = FIGHTS) -> bytes:
    return (
        THINGIES + "x.prototype={f:function(){this._GenINFO[132]=0==this._GenINFO[146]?"
        f'{CL}.SummonEnemies[0].indexOf("Pet1")+c.asNumber(this._GenINFO[143][0]):'
        f'11==this._GenINFO[146]?Math.round({CL}.SummonEnemies[0].indexOf("babaMummy")+1):{last}}},'
        f"g:function(){{{fights}}}}};"
    ).encode()


DEATHNOTE_LAST = (
    f"{CL}.SummonEnemies[0].indexOf({CL}.DeathNoteMobs[c.asNumber(this._GenINFO[146])-1|0][0])"
)


def test_each_stone_is_read_with_its_first_opponent_the_deathnote_offset_and_its_fights() -> None:
    source = choice(DEATHNOTE_LAST)
    record = SUMMONING_STONES.read(parse(source).root_node, source)
    assert record == {
        "first_opponent": {"0": "Pet1", "11": "babaMummy"},
        "deathnote_offset": 1,
        "fights": {"0": 9, "7": 18},
    }


def test_a_count_of_fights_the_bundle_does_not_write_is_refused() -> None:
    source = choice(DEATHNOTE_LAST, fights="")
    with pytest.raises(FactNotFound):
        SUMMONING_STONES.read(parse(source).root_node, source)


def test_a_constant_with_no_number_is_refused() -> None:
    source = choice(DEATHNOTE_LAST, fights=FIGHTS.replace("W7sumfightsunlocked", "W8sumfights"))
    with pytest.raises(FactNotFound):
        SUMMONING_STONES.read(parse(source).root_node, source)


def test_a_last_branch_not_reading_the_deathnote_is_refused() -> None:
    source = choice(f'{CL}.SummonEnemies[0].indexOf("other")')
    with pytest.raises(FactNotFound):
        SUMMONING_STONES.read(parse(source).root_node, source)


def test_stones_field_the_wikis_battles(
    cut: Callable[..., Version],
) -> None:
    version = cut()
    stones = SummoningStoneRepo.load(version).as_list
    # Stone 7 fields 18 fights of its list's 24, and fights 16 and 17 (w7b11,
    # w7b12) have no opponent in SummonEnemies; stone 8 has no Deathnote list yet.
    assert [len(one.opponents) for one in stones] == [9, 15, 11, 14, 13, 13, 14, 16, 0]
    battles = {one.index: one for one in SummoningBattleRepo.load(version).as_list}
    assert str(battles[stones[0].opponents[0]].name) == "Pablo and his Plump Piggies"
    # The boss mode's opponents follow its first, one per stone; its HP is the
    # base the wiki's 2 * base * 4000 ** round starts from.
    assert (stones[0].boss, stones[0].boss_hp) == (106, 250000)


def essence_screen(second_font: int = 628) -> bytes:
    """The Summoning screen's behaviour: its icon text pushed after a ternary's
    two arms, and two draws of it."""
    return (
        'z["scripts.ActorEvents_623"]=pa,pa.__name__="scripts.ActorEvents_623",pa.prototype=E(ta.prototype,{'
        'init:function(){this._GenINFO=[],0==u.x?this._GenINFO.push(0):this._GenINFO.push(1),'
        'this._GenINFO.push("!@#构极")},'
        'draw:function(e){for(i=0,s=Math.round(3+m._customBlock_Spelunk("DoWeHaveLoreN1",4,0));i<s;)_=i++,1==m._customBlock_Summoning("SummRockUnlocked",_,0)&&'
        '(e.setFont(c.getFont(628)),this._DT1=(""+h.string(this._GenINFO[1])).charAt(_),e.drawString(this._DT1,1,2));'
        f'e.setFont(c.getFont({second_font})),this._DT1=(""+h.string(this._GenINFO[1])).charAt(0|u.y),e.drawString(this._DT1,3,4)}}}});'
    ).encode()


def test_each_essence_icon_is_a_character_of_the_screens_pushed_text() -> None:
    source = essence_screen()
    record = SUMMONING_ESSENCE_GLYPHS.read(parse(source).root_node, source)
    # Three essences, and a fourth once the lore boss is beaten: the rest are not essences.
    assert record == {"font": 628, "glyphs": "!@#构"}


def test_essence_icons_drawn_in_two_fonts_are_refused() -> None:
    source = essence_screen(second_font=109)
    with pytest.raises(FactNotFound):
        SUMMONING_ESSENCE_GLYPHS.read(parse(source).root_node, source)
