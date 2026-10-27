"""Which dungeon a kill is in, and what it drops there, from the kill function.

`_customBlock_dungeonKill` splits on the dungeon the party is in::

    1 == p._customBlock_Dungon() ? ( "frogG" == e._MonsterType ? DropSomething("DungeonA1", ...) : ... )
    : 3 == p._customBlock_Dungon() ? ( "flake" == e._MonsterType || ... ) : ...

**A dungeon is the monsters its branch tests and the items its branch drops.**
Each test of the dungeon number guards the statement it selects -- the
consequence of its ``if`` or conditional, or the rest of its ``&&`` chain -- and
inside that statement every string compared with a monster's type is one of the
dungeon's monsters, and every literal first argument of ``DropSomething`` one
of its drops. What the function drops outside every dungeon test belongs to all
of them and is not here.

The dungeon number is the game's own (`Dungon()` answers 1, 2 or 3); what the
wiki calls each dungeon is not the bundle's to say.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.join import InBlock, Join
from idleonwikibot.models._core.base import Model

#: What a kill tests: the dungeon the party is in.
DUNGEON = (("$dungeon == Dungon()", {"dungeon": Int()}),)
#: The monsters a dungeon's kills test, by the dungeon.
MONSTERS = Collect("$_._MonsterType == $monster", holes={"monster": Text()}, tests=DUNGEON, by="dungeon", least=0)
#: What a dungeon's kills drop, by the dungeon.
ITEMS = Collect("DropSomething($item, $$$)", holes={"item": Text()}, tests=DUNGEON, by="dungeon", least=0)


def _record(parts: dict[str, Any]) -> Record:
    """Each dungeon's monsters and drops, each once, by the dungeon's number.

    Raises:
        FactNotFound: If the kill function tests no dungeon number.
    """
    numbers = sorted({int(one) for part in parts.values() for one in part})
    if not numbers:
        raise FactNotFound("the kill function tests no dungeon number")
    return {
        "dungeons": [
            {
                "dungeon": number,
                "monsters": list(dict.fromkeys(one["monster"] for one in parts["monsters"].get(str(number), []))),
                "items": list(dict.fromkeys(one["item"] for one in parts["items"].get(str(number), []))),
            }
            for number in numbers
        ]
    }


class Dungeon(Model):
    """One of ``DungeonKillsRecord.dungeons``."""

    dungeon: int
    monsters: list[str]
    items: list[str]


class DungeonKillsRecord(Model):
    """The ``dungeon_kills`` record."""

    dungeons: list[Dungeon]


DUNGEON_KILLS = Fact(
    name="dungeon_kills",
    at=WHOLE_FILE,
    about="which dungeon's monsters a kill tests and what each dungeon's kills drop",
    read=InBlock(
        "dungeonKill",
        Join({"monsters": MONSTERS, "items": ITEMS}, record=_record),
    ),
    gives=DungeonKillsRecord,
)
