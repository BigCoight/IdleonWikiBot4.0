"""``Module:MultiMeritocracy/data.json``: Multi Meritocracy's bonuses.

- **Bonuses** (`MeritocracyBonusRepo`): each bonus, with its text and value; its
  ``{`` is the value and its ``}`` the value as a multiplier, as the game's
  screen fills them before the player's own multipliers. Entry 0 ("Multiplies everything in the game by 1.00x", value 0) is the
  list's placeholder and is left out.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos.misc.meritocracy_bonus_repo import MeritocracyBonusRepo

#: The first entry that is a bonus.
FIRST_BONUS = 1


class MultiMeritocracy(Subject):
    """Multi Meritocracy's bonuses."""

    bonuses = Table(
        "offered", key="number", caption="Bonuses",
        columns=[
            col.picture("Image", file="Meritocracy Bonus {number}.png", id="image"),
            col.text("Buff", "description", id="buff", fill=col.base("bonus")),
        ],
    )

    def offered(self) -> list[Any]:
        """Every bonus, the placeholder entry 0 left out."""
        return [one for one in self.source.repo(MeritocracyBonusRepo).as_list if one.index >= FIRST_BONUS]

    def number(self, one: Any) -> int:
        """The bonus's number, as its picture is named."""
        return int(one.index)
