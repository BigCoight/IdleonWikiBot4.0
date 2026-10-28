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

from dataclasses import dataclass
from typing import NotRequired, TypedDict

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.anchors import Name, Prefix
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import HoleRefused, Int, Text
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.values import dug, rows, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: An actor removed while a condition holds: the name test, the condition, the removal.
REMOVED = '"" + this.actor.getAnimation() == $name && $$$ && engine.recycleActor(this.actor)'

#: A run of code an NPC's early line is said in, below a class level.
EARLY = ("if ($level > Lv0[0]) { $$$ }", "if ($level > Lv0[0]) { $$$ } else { $$$ }")


def _whole(node: Canon) -> int | None:
    if node.kind == "num" and isinstance(node.value, float) and node.value.is_integer():
        return int(node.value)
    return None


@dataclass(frozen=True, slots=True)
class Condition:
    """What the conditions between an actor's name test and its removal say:
    ``{"first_level"}``, ``{"classes"}`` or ``{"highest_level"}``."""

    def read(self, node: Canon) -> dict[str, Json]:
        tests = node.children[1:-1]
        if len(tests) == 1 and tests[0].kind == "binary" and tests[0].label == ">":
            bound, read = tests[0].children
            number = _whole(bound)
            if number is not None and text(read).startswith("PlayerDATABASE.h[") and text(read).endswith(".h.Lv0[0]"):
                return {"first_level": number}
            if number is not None and text(read) == 'Summoning("HighestLvPlayer", 0, 0)':
                return {"highest_level": number}
        classes: list[Json] = []
        for one in tests:
            sides = one.children if one.kind == "binary" and one.label == "!=" else ()
            numbers = [_whole(side) for side in sides if _whole(side) is not None]
            if len(sides) != 2 or len(numbers) != 1 or "CharacterClass" not in {text(side) for side in sides}:
                raise HoleRefused(f"`{text(node)[:60]}` is no condition this reads")
            classes.append(numbers[0])
        return {"classes": classes}

    def describe(self) -> str:
        return "an NPC's condition"


@dataclass(frozen=True, slots=True)
class Agent:
    """The class level an NPC names itself by in its early line, said where
    the test holds: ``"Agent_L150"``."""

    def read(self, node: Canon) -> int:
        said_in = node.children[1] if node.kind == "if" and len(node.children) > 1 else node
        for one in said_in.walk():
            if one.kind == "call" and one.label == "DialogueETC" and one.children and one.children[0].kind == "str":
                said = str(one.children[0].value)
                if said.startswith("Agent_L") and said[len("Agent_L"):].isdigit():
                    return int(said[len("Agent_L"):])
        raise HoleRefused("no early line names an agent")

    def describe(self) -> str:
        return "an agent's early line"


def _record(parts: dict[str, Json]) -> Record:
    """Each NPC's conditions, by its animation's name."""
    found: dict[str, dict[str, Json]] = {}
    for one in rows(parts, "removed"):
        found[dug(one, str, "name")] = table(one["condition"])
    for one in rows(parts, "talks"):
        if one["level"] == one["agent"]:
            found.setdefault("Nebulyte" if "Nebulyte" in found else f"Agent_L{one['agent']}", {})["talk_level"] = one["level"]
    npcs: dict[str, Json] = dict(found)
    return {"npcs": npcs}


class NpcRow(TypedDict):
    """One of ``NpcAppearanceRecord.npcs``: what each says it needs, where it says it."""

    first_level: NotRequired[int]
    highest_level: NotRequired[int]
    talk_level: NotRequired[int]
    classes: NotRequired[list[int]]

class NpcAppearanceRecord(Model):
    """The ``npc_appearance`` record: each NPC's conditions by its animation's name."""

    npcs: dict[str, NpcRow]


NPC_APPEARANCE = Fact(
    name="npc_appearance",
    at=WHOLE_FILE,
    about="the conditions an NPC is shown under, and the level an NPC talks at",
    read=Join(
        {
            "removed": Collect(
                REMOVED, holes={"name": Text()}, anchor=Name("recycleActor"), whole=("condition", Condition()),
            ),
            "talks": Collect(
                EARLY, holes={"level": Int()}, anchor=Prefix("Agent_L"), least=0, whole=("agent", Agent()),
            ),
        },
        record=_record,
    ),
    gives=NpcAppearanceRecord,
    place=Place("NPCs"),
)
