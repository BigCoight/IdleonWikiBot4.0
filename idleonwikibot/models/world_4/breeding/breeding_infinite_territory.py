"""One wave of the endless pet arena."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Numeric


class BreedingInfiniteTerritory(Model):
    """One wave of the endless pet arena: up to five enemies and one more column.

    The same four-column enemy groups as :class:`TerritoryFight`, but starting at
    column 0, because the row carries none of the battle's own details.

    **The arena keeps only each enemy's id.** The wave setup spawns every group
    whose id does not begin ``Mob`` and replaces its health, colour and size;
    the shipped columns past the first enemy are placeholders (``HP2``, ``A``,
    ``B``).
    """

    #: The ids of the enemies the wave spawns, in slot order.
    enemies: list[str] = []
    #: Unread: nothing in the game reads column 20, which is `0` in all 50 rows.
    unread_column_20: Numeric = column(20, asked=True)
    #: The wave's enemies' health summed as the arena fights them, for cycle
    #: 0, 1, 2 and 3 of the fifty waves; empty for a build with no rule for it.
    hp_by_cycle: list[Numeric] = []
    #: The same in the second arena the Menagerie unlocks: the health times
    #: ``1e5 * 1.03 ** round``, the round counted from the first wave.
    hp_hard_by_cycle: list[Numeric] = []

    def render(self) -> str:
        return ", ".join(self.enemies)
