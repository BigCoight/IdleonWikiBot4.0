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

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.chances import Beside, Reached
from idleonwikibot.facts.shapes.composite import OneOf
from idleonwikibot.facts.shapes.holes import Int, Ordinal, Text
from idleonwikibot.facts.shapes.inside import Every, Readings
from idleonwikibot.facts.shapes.ladder import Family, Pick
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import dug, entries, number, rows, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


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


#: What one push names: a family the map's world grows, or an item or items alike.
PUSHED = OneOf((
    ("family", "$family + random.randomInt(1, min($high, round($per_world * ceil(CurrentMap / 50))))",
     {"family": Text(), "high": Int(), "per_world": Int()}),
    ("items", "$items", {"items": Family((Pick("alike", "random.randomInt(1, $n)", {"n": Int()}, 1, "n"),))}),
))
#: Each push of the branch, with its chance, the world it starts in and its quantity.
PUSHES = Every("$_.RandomEventqDL.push($push)", {"push": Readings({
    "pushed": PUSHED,
    "reached": Reached(marks=(("$world == floor(CurrentMap / 50)", {"world": Ordinal()}),), defaults={"world": 1}),
    "quantity": Beside("$_.RandomEventqDL2.push($quantity)", {"quantity": Int()}),
})}, strict=True)


def _record(values: dict[str, Json]) -> Record:
    """Each item's chance per world, its pushes' chances joined; each family once."""
    chances: dict[tuple[str, int], list[float]] = {}
    quantities: dict[tuple[str, int], Json] = {}
    families: list[Json] = []
    for one in rows(values, "pushes"):
        push, reached = table(one, "push", "pushed"), table(one, "push", "reached")
        if push["kind"] == "family":
            family = {key: push[key] for key in ("family", "high", "per_world")}
            if family not in families:
                families.append(family)
            continue
        items = entries(push, "items", "items")
        for item in items:
            key = (dug(item, str), dug(reached, int, "world"))
            chances.setdefault(key, []).append(number(reached, "chance") / len(items))
            quantities[key] = table(one, "push", "quantity")["quantity"]
    drops: list[Json] = []
    for (item, world), rolls in chances.items():
        missed = 1.0
        for roll in rolls:
            missed *= 1 - roll
        drops.append({"item": item, "chance": round(1 - missed, 6), "quantity": quantities[(item, world)], "world": world})
    return {"drops": drops, "families": families}


RANDOM_EVENT_LOOT = Fact(
    name="random_event_loot",
    at=WHOLE_FILE,
    about="what a random event's boss drops besides its unique items, per kill",
    read=Pieces(
        # The boss-kill branch: the loop whose start empties the drops' list and pushes to it.
        ("for ($pushes; $_; $_) { $$$ }",),
        {"pushes": PUSHES},
        anchor=Name("RandomEventqDL"),
        record=_record,
    ),
    gives=RandomEventLootRecord,
    place=Place("Random Events"),
)
