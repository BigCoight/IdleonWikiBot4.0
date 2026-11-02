"""One bonus the Bonus Ballot can elect."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import GivesItsBonus
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class BallotBonus(GivesItsBonus, Model, WordsInDescription, KeyedByIndex):
    """One triple of `NinjaInfo[38]`: what a winning vote gives.

    The `VotingBonusz` rule returns `bonus` times the ballot multiplier; the
    text carries `{` or `}` where the game writes that number. Triples 0 and 1
    are identical in the game's data, and the rule treats `t == 1` as the
    default bonus.
    """

    index: Count
    description: DisplayText = at(0)
    bonus: Numeric = at(1)
    #: The threshold the rule compares an account value against: below it the
    #: bonus gives nothing and the text gains a suffix. What the account value
    #: counts is asked of the developer.
    requirement: Count = at(2)

    class Meta:
        width = 3
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.description)

