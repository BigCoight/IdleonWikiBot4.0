"""Pet arena enemies, and how a row's worth of them is read."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import DisplayText, Numeric

#: Four columns per enemy. The row has space for five, but the last two are the
#: game's own unfilled template -- `Mob4 / HP2 / A / B` -- in every row of both
#: sections. Reading them would invent two enemies per battle, so the groups are
#: taken only while the health column is a real number.
ENEMY_WIDTH = 4
MAX_ENEMIES = 5


class BreedingTerritoryEnemy(Model):
    """One enemy in a pet arena battle.

    Four consecutive columns: which enemy, its health, colour and size.
    """

    id: DisplayText = column(0)
    health: Numeric = column(1)
    colour: Numeric = column(2)
    size: Numeric = column(3)

    class Meta:
        width = 4
        match_on = "id"
        hide = ("id",)

    def render(self) -> str:
        return f"{self.id} ({self.health:g} hp)"


def enemies_from_row(row: list[str], start: int) -> list[BreedingTerritoryEnemy]:
    """The enemies packed into ``row`` from column ``start``, in order.

    Stops at the first group whose health column is not a number, which is how
    the game's unfilled template rows are told from real enemies.
    """
    found: list[BreedingTerritoryEnemy] = []
    for slot in range(MAX_ENEMIES):
        at = start + slot * ENEMY_WIDTH
        group = row[at : at + ENEMY_WIDTH]
        if len(group) < ENEMY_WIDTH:
            break
        try:
            float(group[1])
        except ValueError:
            break
        found.append(BreedingTerritoryEnemy.from_row(group))
    return found
