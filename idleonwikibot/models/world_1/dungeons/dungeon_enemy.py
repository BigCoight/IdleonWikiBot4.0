"""A monster as it appears inside a dungeon."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, Numeric, ShippedName


class DungeonEnemy(Model):
    """One ``DungMobs`` row: the dungeon copy of an overworld monster.

    Eight columns, positional::

        [15, 1, 0.012, 0.0014, 0, 5, 0.1, 0.004]

    The same monster exists twice with different numbers -- these are the
    dungeon's, and are why a dungeon run's rewards do not match the overworld
    drop table. ``card_value`` is ``-1`` for a monster with no card, which is
    how the game says "this one has none" and is left as it stands rather than
    coerced to zero.
    """

    internal_name: str
    health: Count = column(0)
    damage: Count = column(1)
    credit1_dr: Numeric = column(2)
    credit2_dr: Numeric = column(3)
    card_value: Count = column(4)
    coins: Count = column(5)
    item_drop_chance: Numeric = column(6)
    card_drop_chance: Numeric = column(7)

    #: The monster's shipped name, the same one `MonsterRepo` carries.
    display_name: ShippedName = None

    class Meta:
        match_on = "internal_name"
        hide = ("internal_name",)

    def render(self) -> str:
        return f"{self.internal_name}: {self.health} HP"
