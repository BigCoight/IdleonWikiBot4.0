"""``Module:MultiMeritocracy/data.json``: Multi Meritocracy's bonuses.

- **Bonuses** (`MeritocracyBonusRepo`): each bonus, with its text and value; its
  ``{`` is the value and its ``}`` the value as a multiplier, as the game's
  screen fills them before the player's own multipliers. Entry 0 ("Multiplies everything in the game by 1.00x", value 0) is the
  list's placeholder and is left out.

The keys the unconverted ``Module:MultiMeritocracy`` reads (``bonuses``) are published
beside the declared table until nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.misc.meritocracy_bonus_repo import MeritocracyBonusRepo

#: The first entry that is a bonus.
FIRST_BONUS = 1


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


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

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:MultiMeritocracy`` reads until its table is drawn from ``_tables``."""
        return {"bonuses": [
            {"index": one.index, "text": said(one.description), "value": one.bonus} for one in self.offered()
        ]}
