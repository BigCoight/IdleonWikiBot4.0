"""What a talent's enhancement changes."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class TalentEnhancement(Model):
    """The replacement effect an enhanced talent gains.

    ``talent`` is the same id ``TalentRepo`` is keyed by, so the two join
    directly. The talent's own name is not carried: it lives in that repository
    already, and a second copy of a name is a second copy to drift.

    Only the eleven talents the game has written an enhancement for appear here.
    An absent talent is one with no enhancement, not one whose text is missing.

    Talent 49's text is the single character ``>``. That is what the game
    ships -- a row it has not written yet -- so it is published as it stands
    rather than being read as a broken value.
    """

    #: Talent id, the key `TalentRepo` uses.
    talent: Count
    description: DisplayText

    class Meta:
        match_on = "talent"

    def render(self) -> str:
        return f"{self.talent}: {self.description}"
