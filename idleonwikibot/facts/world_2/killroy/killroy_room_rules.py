"""Killroy's room upgrades as the code runs them: the choice, and each upgrade's effect.

At the end of a run the HUD (``scripts.ActorEvents_481``, ``_event_killroy``)
offers a grid of upgrades. Choosing the one at position ``n`` adds 1 to
``OptionsListAccount[first + n]`` and 1 to ``OptionsListAccount[runs]``, the
runs finished; position ``n`` may be chosen only when
``runs >= Math.pow(2 * n, Math.min(n, 2))`` or ``n == 0``, and only below
``Math.round(3 + Dream[4])`` positions::

    1 == this._GenINFO[68] && (OLA[runs] >= Math.pow(2*n, Math.min(n, 2)) || 0 == n)
        && n < Math.round(3 + Dream[4]) && 0 <= n
    ... OLA[Math.round(n + first)] = OLA[Math.round(n + first)] + 1, OLA[runs] = OLA[runs] + 1

**An upgrade is a slot, and what it does is wherever that slot is read.** Each
slot between ``first`` and ``runs`` is read in one of three shapes, recorded
with the expression the game writes:

- ``chance``: ``c.randomFloat() < expression && (drops)``, a chance per kill;
- ``count``: ``Math.floor(c.randomFloat() + expression)``, extra spawns, the
  expression's whole part for certain and its fraction as a chance;
- ``value``: ``.push(expression)``, a value the run starts with.

A read conjoined with ``.5 < OLA[slot]`` needs a level; ``needs_level`` says
so. The drops are listed with the share each gets of a drop: a
``p > c.randomFloat() ? A : B`` splits ``p`` and ``1 - p``, an item named
``"X" + c.randomInt(a, b)`` is each of ``Xa`` to ``Xb`` evenly, and any other
choice keeps its condition as ``when`` and its item as ``item_rule``, for the
repository to run.

**The upgrades have no names in the code.** Their names are drawn on their
pictures, so the repository names them.
"""

from __future__ import annotations

from collections.abc import Mapping

from pydantic import Field

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.chances import Next
from idleonwikibot.facts.shapes.collect import Collect, Kinds
from idleonwikibot.facts.shapes.holes import HoleType, Int, Raw
from idleonwikibot.facts.shapes.inside import Every, NotEmpty, Readings
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.payouts import DrawnDrops
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import dug, entries, rows, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class Unlock(Model):
    """``KillroyRoomRecord.unlock``."""

    input_: str = Field(alias='input')
    expression: str
    always: int


class Drop(Model):
    """One of ``Read.drops``."""

    item: str | None
    item_rule: str | None
    share: float
    when: str | None


class Read(Model):
    """One of ``Upgrade.reads``."""

    kind: str
    expression: str
    needs_level: bool
    drops: list[Drop]


class Upgrade(Model):
    """One of ``KillroyRoomRecord.upgrades``."""

    slot: int
    reads: list[Read]


class KillroyRoomRecord(Model):
    """The ``killroy_room`` record."""

    runs_slot: int
    unlock: Unlock
    offered: str
    first_slot: int
    upgrades: list[Upgrade]


#: The gated choice: its test, the slot it raises by position and the runs it counts.
CHOICE = Pieces(
    (
        "if ($$$ && ($$$, $$$ && (OptionsListAccount[$runs_slot] >= $expression || $input == $always)"
        " && $offered > $input && $$$)) { $$$, OptionsListAccount[round($input + $first_slot)] = $_,"
        " OptionsListAccount[$runs_slot] = OptionsListAccount[$runs_slot] + 1, $$$ }",
        "pow($input * 2, $_)",
    ),
    {"runs_slot": Int(), "input": Raw(), "expression": Raw(), "always": Int(), "offered": Raw(), "first_slot": Int()},
    anchor=Name("_event_killroy"), layout={"unlock": ("input", "expression", "always")},
)


def _reads(
    shape: str,
    whole: tuple[str, HoleType] | None = None,
    optional: tuple[tuple[str, Mapping[str, HoleType]], ...] = (),
) -> Collect:
    """Every ``shape`` whose ``$read`` reads account slots, anywhere the account is read."""
    slots = NotEmpty(Every("OptionsListAccount[$slot]", {"slot": Int()}, flat=True, least=0))
    return Collect(shape, {"read": Readings({"expression": Raw(), "slots": slots})},
                   anchor=Literal("OptionsListAccount"), least=0, spread=("read",), whole=whole, optional=optional)


#: The three shapes an upgrade's slot is read in, each with the slots it reads.
READS = Kinds({
    "chance": (_reads("random.randomFloat() < $read", whole=("drops", Next(DrawnDrops(), absent=[])),
                      optional=(("$_ < OptionsListAccount[$level_slot]", {"level_slot": Int()}),)),
               ("expression", "slots", "level_slot", "drops")),
    "count": (_reads("floor(random.randomFloat() + $read)"), ("expression", "slots")),
    "value": (_reads("$_.push($read)"), ("expression", "slots")),
}, into="reads")


def _record(parts: dict[str, Json]) -> Record:
    """The choice, and each slot it raises with the reads of that slot, each read once.

    Raises:
        FactNotFound: If a slot the choice raises is read in none of the shapes.
    """
    choice, reads = table(parts["choice"]), rows(parts, "reads", "reads")
    upgrades: list[Json] = []
    for slot in range(dug(choice, int, "first_slot"), dug(choice, int, "runs_slot")):
        found: dict[tuple[str, str], dict[str, Json]] = {}
        for one in (one for one in reads if slot in entries(one, "slots")):
            found.setdefault((dug(one, str, "kind"), dug(one, str, "expression")), {
                "kind": one["kind"], "expression": one["expression"],
                "needs_level": one.get("level_slot") == slot, "drops": one.get("drops", []),
            })
        if not found:
            raise FactNotFound(f"room upgrade slot {slot} is read in none of the known shapes")
        upgrades.append({"slot": slot, "reads": list(found.values())})
    return {**choice, "upgrades": upgrades}


KILLROY_ROOM = Fact(
    name="killroy_room",
    at=WHOLE_FILE,
    about="Killroy's room upgrades: which may be chosen, and what each slot's level does",
    read=Join({"choice": CHOICE, "reads": READS}, record=_record),
    gives=KillroyRoomRecord,
    place=Place("Killroy"),
)
