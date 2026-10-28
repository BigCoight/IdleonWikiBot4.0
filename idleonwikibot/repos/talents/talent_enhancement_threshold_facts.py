"""The bonus of the enhancing talent at which each talent's enhancement turns on, from the game's code."""

from __future__ import annotations

from idleonwikibot.facts.talents.talent_enhancement_thresholds import (
    TALENT_ENHANCEMENT_THRESHOLDS,
)
from idleonwikibot.models.talents.talent_enhancement_threshold import (
    TalentEnhancementThreshold,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class TalentEnhancementThresholdFacts(Repository[TalentEnhancementThreshold]):
    """The ``talent_enhancement_thresholds`` code fact, keyed by the enhanced talent's id.

    A build extracted before the fact existed holds nothing here.
    """

    place = Place("Talents")

    def build(self) -> None:
        found = self.fact(TALENT_ENHANCEMENT_THRESHOLDS)
        if found is None:
            return
        for one in found.thresholds:
            row = TalentEnhancementThreshold(talent=one["talent"], bonus=one["at"], by=one["by"])
            self.add(str(row.talent), row)
