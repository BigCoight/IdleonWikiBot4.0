"""``Module:MultiMeritocracy/data.json``: Multi Meritocracy's bonuses.

- **Bonuses** (`MeritocracyBonusRepo`): each bonus, with its text and value; its
  ``{`` is the value and its ``}`` the value as a multiplier, as the game's
  screen fills them before the player's own multipliers. Entry 0 ("Multiplies everything in the game by 1.00x", value 0) is the
  list's placeholder and is left out.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.meritocracy.meritocracy_bonus_repo import (
    MeritocracyBonusRepo,
)
from idleonwikibot.subjects._core.shared import index_number

#: The first entry that is a bonus.
FIRST_BONUS = pending(1)


class MultiMeritocracy(Subject):
    """Multi Meritocracy's bonuses."""

    place = Place("Meritocracy")

    bonuses = Table(
        "offered",
        key="number",
        fields=("description", "bonus"),
        files={"image_file": "Meritocracy Bonus {number}.png"},
    )

    def offered(self) -> list[Any]:
        """Every bonus, the placeholder entry 0 left out."""
        return [one for one in self.source.repo(MeritocracyBonusRepo).as_list if one.index >= FIRST_BONUS]

    number = index_number
