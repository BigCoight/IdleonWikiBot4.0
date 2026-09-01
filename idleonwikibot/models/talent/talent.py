"""Talents."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.talent.active_talent import ActiveTalent
from idleonwikibot.models.types import DisplayText, TitleText


class Talent(Model):
    """One talent, and everything the game says about it.

    The name comes from ``TalentIconNames`` rather than ``TalentNamesLANG``: the
    latter is the translation table, whose first entry is French. Both are 680
    long and in the same order, which is the order the icons are numbered in.

    Four tables describe a talent and they key it three different ways -- by
    position here, by name in the attack-move table, and by id in the
    enhancement table -- so a reader used to look a talent up three times. The
    last two are joined onto the row.
    """

    #: The number the game uses everywhere, and the number in `UISkillIcon<n>.png`.
    id: int
    name: TitleText
    description: DisplayText = ""
    bonus: DisplayText = ""

    #: The attack move, where this talent is one. Present on 92 of the 680, and
    #: `None` is the ordinary case rather than a failure to join: most talents
    #: are passive and the game defines no move for them.
    active: ActiveTalent | None = None

    #: What the talent's enhancement does, on the eleven the game ships one for.
    enhancement: DisplayText = ""

    class Meta:
        match_on = "name"
        # Keyed by the talent's number, and the game gives it a name. 680 rows
        # were headed `225` over a row reading `Castle Convene`.
        title = "name"

    def render(self) -> str:
        return self.name
