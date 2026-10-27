"""Kills that hand time to another screen: the reader on snippets written as the minified bundle writes
them, and the talent note drawn from what it reads."""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.facts import FactNotFound, remembering
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.effect_notes import kill_time_notes
from idleonwikibot.facts.world4.kill_time import KILL_TIME, read_kill_time
from idleonwikibot.models.world_4.breeding.kill_time import KillTime, KillTimeSkip

GAME = 'a.engine.getGameAttribute'
HELPER = f'n.__cast({GAME}("PixelHelperActor")[22].behaviors.getBehavior("ActorEvents_548"),hb)._GenINFO[35]'
BUNDLE = (
    "var k={},m={},q={};"
    "k._customBlock_MonsterKill=function(e){"
    'k._customBlock_GetTalentNumber(1,280)/100>c.randomFloat()&&q._customBlock_AFKcode("Forge",k._customBlock_GetTalentNumber(2,280)),'
    '.5<k._customBlock_GetTalentNumber(1,362)&&.5<m._customBlock_TalentEnh(362)&&.5>c.randomFloat()&&q._customBlock_AFKcode("Pets",3)};'
    "q._customBlock_AFKcode=function(e,t){"
    f'return"Forge"==e?0:"Pets"=={"e"}?{HELPER}=c.asNumber({HELPER})+t:0}};'
    'z["scripts.ActorEvents_548"]=hb,hb.__name__="scripts.ActorEvents_548",hb.prototype=E(ta.prototype,{'
    "_event_AFKTime:function(e){"
    f'{GAME}("OptionsListAccount")[87]=c.asNumber({GAME}("OptionsListAccount")[87])+c.asNumber(this._GenINFO[35]),'
    f'{GAME}("Territory")[i][0]=c.asNumber({GAME}("Territory")[i][0])+c.asNumber(this._GenINFO[35])/3600,'
    "this._GenINFO[35]=0}});"
    'z["scripts.ActorEvents_1"]=B,B.__name__="scripts.ActorEvents_1",B.prototype=E(ta.prototype,{'
    "_event_KILL:function(e){k._customBlock_MonsterKill(this.actor)}});"
)


def _read(code: str) -> KillTime:
    source = code.encode()
    with remembering():
        return KILL_TIME.validate(read_kill_time(parse(source).root_node, source))


def test_the_enhanced_clause_its_spends_and_its_caller_are_read() -> None:
    found = _read(BUNDLE)
    assert [(one.talent, one.chance, one.afk, one.seconds) for one in found.skips] == [(362, 0.5, "Pets", 3)]
    assert found.spends == {"Pets": ["OptionsListAccount[87]", "Territory[i][0]"]}
    assert found.callers == ["ActorEvents_1._event_KILL"]


def test_a_bundle_without_the_clause_is_refused() -> None:
    with pytest.raises(FactNotFound):
        _read(BUNDLE.replace("m._customBlock_TalentEnh(362)", "m._customBlock_TalentEnh(363)"))


def _fact(*spends: str) -> KillTime:
    return KillTime(skips=[KillTimeSkip(talent=362, chance=0.5, afk="Pets", seconds=3)],
                    spends={"Pets": list(spends)}, callers=["ActorEvents_1._event_KILL"])


EVERY_SPEND = ("Territory[i][0]", "OptionsListAccount[87]", "Breeding[round(this._DN2 + 13)][this._DN3]",
               "Breeding[round(this._DN2 + 22)][this._DN3]")


def test_the_note_names_every_place_the_time_reaches_and_what_the_text_names() -> None:
    notes = kill_time_notes(_fact(*EVERY_SPEND), {362: "a 50% chance to reduce incubator time by 3 sec."})
    assert notes[362].startswith("In the game's code these 3 sec advance Spice Territories, the egg incubator,")
    assert "the text names only the egg incubator" in notes[362] and "not AFK kills" in notes[362]


def test_a_place_the_overrides_do_not_name_refuses() -> None:
    with pytest.raises(ValueError, match="name"):
        kill_time_notes(_fact(*EVERY_SPEND, "Breeding[99]"), {})


def test_a_named_place_the_code_no_longer_reaches_refuses() -> None:
    with pytest.raises(ValueError, match="drop"):
        kill_time_notes(_fact(*EVERY_SPEND[:3]), {})
