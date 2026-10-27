"""What the Jelly Operator's upgrades screen fills an upgrade's ``$`` with."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.types import Count


class JellyUpgradeFill(Model):
    """One upgrade's ``$``, as the screen fills it.

    ``curve`` is the value as a curve of the upgrade's own level. None where
    the screen's number reads the operation's state -- the slots left to buy,
    the EXP and Bloodcell multipliers, the cells' total levels, the daily
    Bloodcells -- and a page has nothing to fill.
    """

    #: The upgrade's own row in ``JellyUPG``.
    row: Count
    curve: LevelCurve | None = None
    #: What the screen shows at ``$`` where it reads the player's own state, as its repository declares it.
    shows: str | None = None
    #: The Menagerie doubler that doubles this upgrade's bonus, by the game's name, where ``$`` reads one.
    doubled_by: str | None = None

    class Meta:
        match_on = "row"
        hide = ("row",)

    def render(self) -> str:
        return f"jelly upgrade {self.row}: {self.curve.render() if self.curve else 'reads the save'}"
