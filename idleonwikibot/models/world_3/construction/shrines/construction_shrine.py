"""Shrine."""

from __future__ import annotations

from idleonwikibot.models._core.bonus_face import BonusFace, counted, cut_from
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.term_row import WordsInDesc
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class ConstructionShrine(BonusCurved, WordsInDesc):
    """One row of the game's ShrineInfo data."""

    name: DisplayText = column(0)
    desc: DisplayText = column(1)
    base_bonus: Numeric = column(2)
    increment: Numeric = column(3)
    misc: Count = column(4)

    class Meta:
        width = 5
        match_on = "name"

    def render(self) -> str:
        return str(self.name)

    def own_curve(self) -> LevelCurve | None:
        """``floor((level − 1) × ShrineInfo[t][3] + ShrineInfo[t][2])`` (the
        shrine screen's ``{``)."""
        found = LevelCurve.per_level(self.increment, self.base_bonus - self.increment)
        return found.model_copy(update={"round": "down"}) if found is not None else None

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A shrine's bonus, without the line the screen fills from a save."""
        return BonusFace(name=str(self.name), text=cut_from(text, "AFK Time to next Lv"), curve=counted(self.bonus_curve))
