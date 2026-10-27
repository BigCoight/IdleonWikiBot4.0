"""One summoning opponent."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, MaybeNumeric, Numeric


class SummoningBattle(Model):
    """A summoning opponent, from the per-battle `SummonEnemies` lists by position.

    The stone battles, the rift opponents, the Gambit challenges of the
    Underground Overgrowth (`King's_Gambit` ... `Noob's_Gambit`) and the bosses
    all share these lists and are all rows.
    """

    #: Position in the lists, which is what the game's opponent selection holds.
    index: Count
    #: `SummonEnemies[0]`: the monster the opponent fields.
    enemy_id: str
    #: `SummonEnemies[1]`: subtracted from the enemy picture's x when a
    #: battle unit is drawn.
    picture_x_offset: Numeric
    #: `SummonEnemies[2]`: subtracted from the enemy picture's y.
    picture_y_offset: Numeric
    #: `SummonEnemies[3]`, pushed onto each spawned unit's list after its
    #: position values, is not modelled: what it does is asked of the developer.
    #: `SummonEnemies[4]`.
    name: DisplayText
    #: `SummonEnemies[5]`: which winner bonus a win raises, counted from 1 into
    #: `SummonEnemies[6]`. 0 on the bosses.
    win_bonus: Count
    #: `SummonEnemies[7]`: what a win adds to that bonus.
    win_bonus_value: Numeric
    #: `SummonEnemies[8]`: the opponent's difficulty. The game ships `_` for one
    #: named opponent, which is carried as ``None``.
    difficulty: MaybeNumeric

    class Meta:
        match_on = "name"
        hide = ("enemy_id", "index")

    def render(self) -> str:
        return str(self.name)
