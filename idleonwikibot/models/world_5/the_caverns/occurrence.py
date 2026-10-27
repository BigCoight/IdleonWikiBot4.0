"""One occurrence -- the secrets scattered across the world map."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class Occurrence(Model):
    """A named thing hidden on a map, and the riddle pointing at it.

Every column is named by the developer's own notes, and the pair that
    was *plainly* a position turns out to be one -- which is the point: it was
    left neutral until something said so, and "plainly" was not that.
    """

    name: DisplayText = at(0)
    #: The developer's notes: `LvREQ to study`.
    study_level_requirement: Numeric = at(1)
    #: The developer's notes: `MapFoundIn`.
    found_on_map: Numeric = at(2)
    #: The developer's notes: `Xcoord_FoundIn`.
    found_x: Count = at(3)
    #: The developer's notes: `Ycoord_FoundIn`.
    found_y: Count = at(4)
    #: The developer's notes: `unused`. **The values disagree**: `5` on 74 of
    #: the 80 rows and 1, 2, 3, 4, 6 and 7 once each, so something is written
    #: here that the author does not expect. Named on their word, with the
    #: measurement kept beside it.
    filler: Numeric = at(5)
    #: The developer's notes: `RollREQ`.
    roll_requirement: Numeric = at(6)
    #: The riddle -- `Found in World 1, where boredom meets bean`.
    description: DisplayText = at(7)

    class Meta:
        width = 8
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
