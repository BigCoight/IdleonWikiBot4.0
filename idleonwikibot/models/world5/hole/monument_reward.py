"""A reward a monument run can give."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText, Numeric


class MonumentReward(Model):
    """One reward a monument's run can roll, and the number its bonus uses.

    `HolesInfo[32]` holds ten rewards per monument, monument ``m``'s at
    ``10 * m`` onwards, and `HolesInfo[37]` the number for each at the same
    position, which ``MonumentROGbonuses`` reads: below 30 the bonus is that
    much per level, and from 30 up it approaches that value as a cap. The
    ``|`` in the text is the game's line break and is kept.
    """

    #: Which monument, from 0: 0 Bravery, 1 Justice, 2 Wisdom (`HolesInfo[41]`).
    monument: Count
    #: `HolesInfo[41][monument]`, or `None` past the end of that list.
    monument_name: DisplayText | None
    #: The reward's place among its monument's ten, from 0.
    position: Count
    description: DisplayText
    #: `HolesInfo[37]` at the same position.
    value: Numeric

    class Meta:
        match_on = "position"

    def render(self) -> str:
        return str(self.description)
