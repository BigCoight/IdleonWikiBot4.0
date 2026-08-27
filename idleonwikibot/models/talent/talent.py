"""Talents."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import DisplayText, TitleText


class Talent(Model):
    """One talent, keyed by the id the game indexes it with.

    The name comes from ``TalentIconNames`` rather than ``TalentNamesLANG``: the
    latter is the translation table, whose first entry is French. Both are 680
    long and in the same order, which is the order the icons are numbered in.
    """

    #: The number the game uses everywhere, and the number in `UISkillIcon<n>.png`.
    id: int
    name: TitleText
    description: DisplayText = ""
    bonus: DisplayText = ""

    class Meta:
        match_on = "name"
        # Keyed by the talent's number, and the game gives it a name. 680 rows
        # were headed `225` over a row reading `Castle Convene`.
        title = "name"

    def render(self) -> str:
        return self.name
