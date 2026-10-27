"""One of Mr Minehead's Depth Charge opponents."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class MineheadOpponent(Model):
    """An opponent, in the order they are fought, and the bonus beating it gives.

    Six entries of the composite ``Research`` list describe the opponents
    between them, and they are not all indexed the same way. ``Research[10]``
    maps a position in the fight order to an opponent id, and only the name,
    ``Research[11]``, is looked up by that id. The ordinal, title, bonus text
    and bonus amount -- ``Research[15]``, ``[16]``, ``[19]`` and ``[20]`` -- are
    indexed by the position itself. Reading them by id instead pairs every
    opponent with another opponent's bonus.

    **The name is not unique.** ``Brainhead`` is the game's name for both id 0
    and id 6, so the position is the identity.

    Hit points and depth charges are not carried: the game computes both from
    the position in code, and the depth charges also from the player's bonuses.
    """

    #: The place in the fight order, from 0.
    position: Count
    #: The game's id for the opponent, which selects its name.
    opponent_id: Count
    name: DisplayText
    #: How the fight screen counts the opponent: ``first``, ``second`` ...
    ordinal: DisplayText
    title: DisplayText
    #: What beating the opponent grants. ``{`` and ``}`` mark where the amount
    #: goes, as everywhere else in the game's text.
    bonus: DisplayText
    #: The number that fills in :attr:`bonus`.
    bonus_amount: Numeric

    class Meta:
        match_on = "position"
        # Keyed by the position, and the game gives the opponent a name.
        title = "name"
        hide = ("opponent_id", "position")

    def render(self) -> str:
        return str(self.name)
