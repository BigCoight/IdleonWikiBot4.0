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

from pydantic import Field

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.one.killroy_room import KillroyRoom
from idleonwikibot.models._core.base import Model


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


KILLROY_ROOM = Fact(
    name="killroy_room",
    at=WHOLE_FILE,
    about="Killroy's room upgrades: which may be chosen, and what each slot's level does",
    read=KillroyRoom(),
    gives=KillroyRoomRecord,
)
