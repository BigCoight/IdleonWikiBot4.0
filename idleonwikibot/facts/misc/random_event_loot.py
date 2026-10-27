"""What a random event's boss drops besides its unique items, per kill.

The boss-kill branch of ``_customBlock_RandomEvent`` builds a list of drops,
each pushed on its own roll, and drops them all::

    .12 > random.randomFloat() && (1 == random.randomInt(1, 2) ? RandomEventqDL.push("Pearl4")
                                                             : RandomEventqDL.push("Pearl5"), RandomEventqDL2.push(1)),
    .3 > random.randomFloat() && (RandomEventqDL.push("ExpBalloon" + random.randomInt(1, 2)), RandomEventqDL2.push(1)),
    .2 > random.randomFloat() && (RandomEventqDL.push("EquipmentStatues"
                                  + random.randomInt(1, min(18, round(6 * ceil(CurrentMap / 50))))), ...),
    1 == floor(CurrentMap / 50) && .5 > random.randomFloat() && (RandomEventqDL.push("DesertA1b"), ...),
    ...

The branch is the initializer of the loop that drops the list, the one loop
that empties ``RandomEventqDL`` and pushes to it. Each push is read with the conditions it sits under: a ``N > randomFloat()``
roll multiplies its chance by ``N`` (the other branch of a ternary by
``1 - N``), ``1 == randomInt(1, 2)`` by a half, and ``W == floor(CurrentMap / 50)``
sets the world it starts in (``W + 1``). A pushed name ending in
``+ randomInt(1, n)`` is each of ``n`` items at ``1 / n``; one ending in a
``randomInt`` bound by the map (the statues) is a family, each world adding
``per_world`` more up to ``high``, and carries no chance. Its quantity is the
matching ``RandomEventqDL2`` push, where it is a number.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.one.event_loot import RandomEventLoot
from idleonwikibot.models._core.base import Model


class RandomEventDrop(Model):
    """One item the branch can drop."""

    item: str
    #: One run's chance of at least one; None where it moves with the map.
    chance: float | None
    quantity: int | None
    #: The world it starts in; 1 where every world.
    world: int


class RandomEventFamily(Model):
    """Items named by a prefix and a number the map bounds."""

    family: str
    high: int
    per_world: int


class RandomEventLootRecord(Model):
    """The ``random_event_loot`` record."""

    drops: list[RandomEventDrop]
    families: list[RandomEventFamily]


RANDOM_EVENT_LOOT = Fact(
    name="random_event_loot",
    at=WHOLE_FILE,
    about="what a random event's boss drops besides its unique items, per kill",
    read=RandomEventLoot(),
    gives=RandomEventLootRecord,
)
