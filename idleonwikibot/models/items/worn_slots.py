"""Which equipment slots ``TotalStats`` sums, and when it skips one."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class GatedSlot(Model):
    """A slot ``TotalStats`` skips while ``Gallery(switch, 0, 0)`` is 1: the trophy and nametag slots while
    the Gallery's bonuses are on, the premium hat's and the cape's while theirs are."""

    switch: str
    row: int
    slot: int


class WornSlots(Model):
    """The equipment ``TotalStats`` sums for a stat the player sees.

    Row ``r`` of ``EquipmentOrder`` is summed over its first ``first_row + per_row * (1 - r)`` slots: 16 in
    the equipment row and 8 in the tools row, none in the food row. A slot in ``gated`` is skipped while its
    switch is on. In a dungeon only items whose name holds ``dungeon`` count. ``Weapon_Power`` sums row
    ``power_row`` only, over items whose name holds none of ``CustomLists.PowerSuffixes``; the
    game names that stat ``weapon`` before its ``_``.
    """

    per_row: int
    first_row: int
    gated: list[GatedSlot]
    dungeon: str
    weapon: str
    power_row: int

    def slots_in(self, row: int) -> int:
        """How many of ``row``'s slots the sum reads, from its first; none where it reads none."""
        return max(0, self.first_row + self.per_row * (1 - row))

    def gate_of(self, row: int, slot: int) -> str | None:
        """The switch that turns the slot off, or None for a slot always summed."""
        return next((one.switch for one in self.gated if (one.row, one.slot) == (row, slot)), None)
