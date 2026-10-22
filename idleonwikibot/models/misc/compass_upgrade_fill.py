"""What the Compass screen fills a Wind Walker compass upgrade's marks with."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.common.level_curve import LevelCurve
from idleonwikibot.models.types import Count


class CompassUpgradeFill(Model):
    """One compass upgrade's marks, by its row in ``CompassUpg``.

    ``bonus`` is ``Windwalker("CompassBonus")`` as a curve of the upgrade's
    level: what ``{`` stands for, and ``}`` one plus it in hundredths. The
    circle-shaped upgrades' share of the two upgrades that boost them is held
    at none (they are levelled in a save). ``dollar`` is what ``$`` stands for
    where the screen computes it from the upgrade's own level;
    ``dollar_reads_save`` where it computes it from the player (a drop chance,
    the current element, a stored count).
    """

    index: Count
    bonus: LevelCurve | None = None
    dollar: LevelCurve | None = None
    dollar_reads_save: bool = False
    #: What the screen shows at ``$`` where it reads the player's own state, as its repository declares it.
    shows: str | None = None

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"compass {self.index}: {self.bonus.render() if self.bonus else 'no curve'}"
