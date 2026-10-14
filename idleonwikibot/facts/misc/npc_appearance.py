"""When an NPC is shown: the conditions an NPC's actor is removed under, and the level an NPC talks at.

A town's actors are checked one by one as the map loads; one is removed while its condition holds::

    "Woodsman" == "" + this.actor.getAnimation() && (..., 11 > PlayerDATABASE[first].Lv0[0]) && recycleActor(this.actor)
    "Nebulyte" == "" + this.actor.getAnimation() && 3 != CharacterClass && 4 != CharacterClass && 5 != CharacterClass
        && recycleActor(this.actor)
    "Obol_Altar" == "" + this.actor.getAnimation() && 30 > Summoning("HighestLvPlayer", 0, 0) && recycleActor(this.actor)

Each condition is read as the least first character's class level, the classes it is shown to, or the
least highest character level; a condition of another kind is left out. An NPC that talks only from a
class level on names itself in its early line (``"Agent_L150"`` below level 150), read as ``talk_level``.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

CHAIN = re.compile(r'"(\w+)"==""\+this\.actor\.getAnimation\(\)&&(.{1,300}?)&&c\.recycleActor\(this\.actor\)')
FIRST_LEVEL = re.compile(r'GetPlayersUsernames"\)\[0\]\),(\d+)>c\.asNumber\(i\.h\[r\]\.h\.Lv0\[0\]\)\)?$')
CLASS = re.compile(r'(\d+)!=a\.engine\.getGameAttribute\("CharacterClass"\)')
HIGHEST = re.compile(r'^(\d+)>\w+\._customBlock_Summoning\("HighestLvPlayer",0,0\)$')
TALK = re.compile(r'if\((\d+)>c\.asNumber\(a\.engine\.getGameAttribute\("Lv0"\)\[0\]\)\)\{[^{}]{0,200}?'
                  r'DialogueETC\("Agent_L(\d+)"')


def read_npc_appearance(root: Any, source: bytes) -> Record:
    """Each NPC's conditions, by its animation's name.

    Raises:
        FactNotFound: If no NPC's actor is removed under a condition this reads.
    """
    text = source.decode("utf-8", "replace")
    found: dict[str, dict[str, Any]] = {}
    for one in CHAIN.finditer(text):
        name, condition = one.group(1), one.group(2)
        if (m := FIRST_LEVEL.search(condition)) is not None:
            found[name] = {"first_level": int(m.group(1))}
        elif (classes := CLASS.findall(condition)) and len(classes) == condition.count("&&") + 1:
            found[name] = {"classes": [int(each) for each in classes]}
        elif (m := HIGHEST.match(condition)) is not None:
            found[name] = {"highest_level": int(m.group(1))}
    for one in TALK.finditer(text):
        if one.group(1) == one.group(2):
            found.setdefault("Nebulyte" if "Nebulyte" in found else f"Agent_L{one.group(2)}", {})["talk_level"] = \
                int(one.group(1))
    if not found:
        raise FactNotFound("no NPC's actor is removed under a condition this reads")
    return {"npcs": found}


class NpcAppearanceRecord(Model):
    """The ``npc_appearance`` record: each NPC's conditions by its animation's name."""

    npcs: dict[str, dict[str, Any]]


NPC_APPEARANCE = Fact(
    name="npc_appearance",
    at=WHOLE_FILE,
    about="the conditions an NPC is shown under, and the level an NPC talks at",
    read=read_npc_appearance,
    gives=NpcAppearanceRecord,
)
