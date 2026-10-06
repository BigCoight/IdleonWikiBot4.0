"""``Module:BonusBallot/data.json``: the Bonus Ballot's bonuses.

- **Bonuses** (`BallotBonusRepo`): each bonus the ballot can offer, with its text and value; its
  ``{`` is the value and its ``}`` the value as a multiplier, as the game's
  screen fills them before the player's own multipliers. The game offers the categories its server names; its own defaults
  are 1 to 4, and entry 0 (a copy of entry 1) is left out.

The keys the unconverted ``Module:BonusBallot`` reads (``bonuses``) are published
beside the declared table until nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.misc.ballot_bonus_repo import BallotBonusRepo

#: The first entry the ballot offers.
FIRST_OFFERED = 1


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


class BonusBallot(Subject):
    """The Bonus Ballot's bonuses."""

    bonuses = Table(
        "offered", key="number", caption="Bonuses",
        columns=[
            col.picture("Image", file="Vote Bonus {number}.png", id="image"),
            col.text("Buff", "description", id="buff", fill=col.base("bonus")),
            col.note("Type", id="type"),
        ],
    )

    def offered(self) -> list[Any]:
        """Every bonus the ballot offers, entry 0 left out."""
        return [one for one in self.source.repo(BallotBonusRepo).as_list if one.index >= FIRST_OFFERED]

    def number(self, one: Any) -> int:
        """The bonus's number, as its picture is named."""
        return int(one.index)

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:BonusBallot`` reads until its table is drawn from ``_tables``."""
        return {"bonuses": [
            {"index": one.index, "text": said(one.description), "value": one.bonus} for one in self.offered()
        ]}
