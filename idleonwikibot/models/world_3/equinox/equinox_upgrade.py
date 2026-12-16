"""DreamUpgrade."""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace, counted, cut_from
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.types import Count, DisplayText, MaybeNumeric


class EquinoxUpgrade(Model):
    """One DreamUpgrade row."""

    name: DisplayText = column(0)
    upgrade: DisplayText = column(1)
    #: `UpgMaxLV` is this plus the cloud and other bonuses to it.
    max_level: Count = column(2)
    #: What each level adds: written as `level * this` where the description has `}`.
    bonus_per_level: MaybeNumeric = column(3)
    #: From the game's code (``facts.world_3.equinox.equinox_upgrade_max``): ``[cloud,
    #: levels]``, each dream cloud whose completion adds levels to the most,
    #: numbered as the screen numbers them; empty where none does.
    max_clouds: list[list[int]] = Field(default_factory=list)
    #: The summoning win bonus whose value adds to the most, by its number.
    max_win_bonus: Count | None = None
    #: ``[super bit, levels]``: the Gaming super bit whose owning adds levels.
    max_super_bit: list[int] | None = None

    class Meta:
        width = 4
        # Keyed by the upgrade's number, and the game gives it a name.
        title = "name"

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """An upgrade's bonus a level, without the total the screen fills from a save."""
        per = LevelCurve.per_level(self.bonus_per_level) if self.bonus_per_level else None
        return BonusFace(name=str(self.name), text=cut_from(text, "Total Bonus"), curve=counted(per))

    def term_text(self, slot: int | None) -> str:
        """The words a stat formula's term reads of the row: its ``upgrade``."""
        return str(self.upgrade)
