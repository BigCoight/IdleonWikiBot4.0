"""``Module:BonusBallot/data.json``: the Bonus Ballot's bonuses.

- **Bonuses** (`BallotBonusRepo`): each bonus the ballot can offer, with its text and value; its
  ``{`` is the value and its ``}`` the value as a multiplier, as the game's
  screen fills them before the player's own multipliers. The game offers the categories its server names; its own defaults
  are 1 to 4, and entry 0 (a copy of entry 1) is left out.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.bonus_ballot.ballot_bonus_repo import BallotBonusRepo
from idleonwikibot.subjects._core.shared import index_number

#: The first entry the ballot offers.
FIRST_OFFERED = pending(1)


class BonusBallot(Subject):
    """The Bonus Ballot's bonuses."""

    place = Place("Bonus Ballot")

    bonuses = Table(
        "offered",
        key="number",
        fields=("description", "bonus"),
        files={"image_file": "Vote Bonus {number}.png"},
    )

    def offered(self) -> list[Any]:
        """Every bonus the ballot offers, entry 0 left out."""
        return [one for one in self.source.repo(BallotBonusRepo).as_list if one.index >= FIRST_OFFERED]

    number = index_number
