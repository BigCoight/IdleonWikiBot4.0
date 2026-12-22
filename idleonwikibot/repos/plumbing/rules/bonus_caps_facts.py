"""The ``bonus_caps`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.core.bonuses.caps import CappedExpression
from idleonwikibot.facts.plumbing.rules.bonus_caps import BONUS_CAPS
from idleonwikibot.models.plumbing.rules.bonus_caps import BonusCaps
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class BonusCapsFacts(OneRowFacts[BonusCaps]):
    """``bonus_caps``, published as one row, ``bonus_caps``: the caps the game puts on its bonuses
    wherever its code reads one, and each upgrade system's doubler.
    """

    source_fact = BONUS_CAPS
    key = "bonus_caps"
    place = Place("Rules")

    def numbered(self) -> list[CappedExpression]:
        """Each expression held back by a cap that is a number, ready to be run."""
        record = self.row()
        return [] if record is None else [
            CappedExpression(one.rule.expression, tuple(one.rule.inputs), one.bound, one.cap)
            for one in record.caps if one.cap is not None]
