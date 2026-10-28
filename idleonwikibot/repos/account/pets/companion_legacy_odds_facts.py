"""The ``companion_legacy_odds`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.account.pets.companion_legacy_odds import COMPANION_LEGACY_ODDS
from idleonwikibot.models.account.pets.companion_legacy_odds import CompanionLegacyOdds
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class CompanionLegacyOddsFacts(OneRowFacts[CompanionLegacyOdds]):
    """``companion_legacy_odds``, published as one row, ``legacy``: Legacy's per-companion weights and
    its five food-tier multipliers.
    """

    source_fact = COMPANION_LEGACY_ODDS
    key = "legacy"
    place = Place("Pets")
