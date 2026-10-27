"""What the guild bonus screen adds to one bonus's text."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class GuildBonusScreen(Model):
    """One bonus, by its place in the game's list, as the screen writes it.

    ``continued`` is the second line the screen shows in turn with a text it
    cuts with ``...`` (Guild Gifts: "...Storage Chest every week."), None for
    a text it shows whole. ``inverse_of`` is set where the text has ``}``:
    the screen writes that number less the bonus's value. ``members_from`` is
    set where it has ``]``: the screen writes the bonus's level plus it.
    """

    index: Count
    continued: str | None = None
    inverse_of: Numeric | None = None
    members_from: Numeric | None = None

    def render(self) -> str:
        return f"guild bonus {self.index}: {self.continued or ''}"

    class Meta:
        hide = ("index",)
