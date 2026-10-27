"""One of the upgrades Killroy's room offers at the end of a run."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class KillroyRoomTerm(Model):
    """A symbol in an upgrade's formula other than its level ``L``."""

    symbol: str
    #: What the term is.
    means: str
    #: The value the upgrade's numbers are worked at.
    run_at: Numeric


class KillroyRoomDrop(Model):
    """An item the upgrade drops, and its share of the drops."""

    item: str
    #: From 0 to 1.
    share: Numeric


class KillroyRoomUpgrade(Model):
    """One upgrade: its level's slot, when it may be chosen, and what the level does.

    The level is ``L`` in :attr:`formula`, the game's expression with its
    other terms written as the symbols of :attr:`terms`. What the formula is
    depends on :attr:`kind`: ``chance``, a chance per kill from 0 to 1;
    ``count``, extra mobs per timed spawn, the whole part for certain and the
    fraction as a chance; ``value``, seconds the run lasts. The numbers below
    it are worked from the formula with each term at its ``run_at``.
    """

    #: Its place in the choice grid, from 0; the order the slots run in.
    position: Count
    #: The ``OptionsListAccount`` slot holding its level.
    slot: Count
    #: What it does, named here: the game names none of the six.
    name: str
    #: The wiki's file for it.
    picture: str
    #: The runs finished before it may be chosen.
    runs_to_unlock: Count
    kind: str
    formula: str
    #: The symbols :attr:`formula` and :attr:`offered` use besides ``L``.
    terms: list[KillroyRoomTerm] = []
    #: True where the formula applies only from level 1.
    needs_level: bool
    at_level_one: Numeric
    #: What a level adds, where every level adds the same; None otherwise.
    per_level: Numeric | None = None
    #: The level from which further levels change nothing; None where none does.
    cap_level: Count | None = None
    drops: list[KillroyRoomDrop] = []
    #: Where the dropped item depends on how many came before, the item for
    #: the first, second, third … drop, until the order repeats.
    item_cycle: list[str] = []
    #: How many upgrades are offered at the end of a run, a formula in the
    #: symbols of :attr:`terms`; the same on every row.
    offered: str

    class Meta:
        match_on = "slot"
        hide = ("position", "slot")

    def render(self) -> str:
        return f"{self.name}: {self.formula}"
