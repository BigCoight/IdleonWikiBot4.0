"""A bonus a monument unlocks by hours."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class MonumentUnlock(Model):
    """One bonus a monument unlocks once enough hours are spent in it.

    `HolesInfo[31]` holds eight bonuses per monument, monument ``m``'s at
    ``8 * m`` onwards, and `HolesInfo[30]` the hours at which each of the eight
    unlocks -- one list, shared by every monument. The placeholders ``$``,
    ``#``, ``{``, ``}`` and ``~`` in the text are filled by the game.
    """

    #: Which monument, from 0: 0 Bravery, 1 Justice, 2 Wisdom (`HolesInfo[41]`).
    monument: Count
    #: `HolesInfo[41][monument]`, or `None` past the end of that list.
    monument_name: DisplayText | None
    #: The bonus's place among its monument's eight, from 0.
    position: Count
    #: `HolesInfo[30][position]`, or `None` where the list does not reach.
    hours_required: Count | None
    description: DisplayText

    class Meta:
        match_on = "position"
        hide = ("position",)

    def render(self) -> str:
        return str(self.description)
