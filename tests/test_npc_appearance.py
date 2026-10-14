"""When an NPC is shown, read from the actor checks a town runs as it loads; the rows on 1.22."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.misc.npc_appearance import NPC_APPEARANCE
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.npc import npc_rows


def test_each_kind_of_condition() -> None:
    source = (b'function f(){"Woodsman"==""+this.actor.getAnimation()&&(i=a.engine.getGameAttribute("PlayerDATABASE"),r=""+h.string('
              b'a.engine.getGameAttribute("GetPlayersUsernames")[0]),11>c.asNumber(i.h[r].h.Lv0[0]))&&c.recycleActor(this.actor),'
              b'"Nebulyte"==""+this.actor.getAnimation()&&3!=a.engine.getGameAttribute("CharacterClass")&&4!=a.engine.'
              b'getGameAttribute("CharacterClass")&&c.recycleActor(this.actor),"Obol_Altar"==""+this.actor.getAnimation()&&'
              b'30>m._customBlock_Summoning("HighestLvPlayer",0,0)&&c.recycleActor(this.actor),"Mr_Pigibank"==""+this.actor.'
              b'getAnimation()&&0==a.engine.getGameAttribute("OptionsListAccount")[248]&&c.recycleActor(this.actor)}')
    assert NPC_APPEARANCE.read(parse(source).root_node, source) == {"npcs": {
        "Woodsman": {"first_level": 11}, "Nebulyte": {"classes": [3, 4]}, "Obol_Altar": {"highest_level": 30}}}


def test_the_npcs_on_1_22(extracted: Callable[[str], Version]) -> None:
    rows = {row["name"]: row for row in npc_rows(Source.for_version(extracted("1.22")))}
    assert rows["Woodsman"]["appears"] == {"firstCharacterLevel": 11}
    assert rows["Nebulyte"]["appears"] == {"classes": ["Maestro", "Voidwalker", "Infinilyte"], "talkLevel": 150}
