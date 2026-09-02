"""The companion pull's odds, per food tier."""

from __future__ import annotations

from idleonwikibot.models.misc.companion_odds import CompanionOdds
from idleonwikibot.repos.base import Repository


class CompanionOddsRepo(Repository[CompanionOdds]):
    """`_companionodds`, which the extractor reads out of the pull itself.

    The odds are in no shipped table -- checked as fractions and as the
    percentages the wiki prints -- so `core.extract.companion_odds` reads the
    literals off the syntax tree and the extract stage writes them beside the
    game's own sections. A build extracted before that pass existed has no such
    section, and this then holds nothing rather than raising.
    """

    sections = ("_companionodds",)
    category = "Misc"

    def build(self) -> None:
        if not self.sections_present():
            return
        for tier, thresholds in enumerate(self.section()):
            self.add(
                str(tier),
                CompanionOdds(tier=tier, thresholds=[float(one) for one in thresholds]),
            )
