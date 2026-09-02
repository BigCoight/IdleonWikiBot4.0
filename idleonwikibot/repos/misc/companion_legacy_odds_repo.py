"""Legacy's weights and tier multipliers, read out of the game's own code."""

from __future__ import annotations

from idleonwikibot.models.misc.companion_legacy_odds import CompanionLegacyOdds
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "companion_legacy_odds"

#: The one row. There is a single Legacy banner and the game holds one weight
#: array for it, so a key that pretended otherwise would invent a choice.
ONLY = "legacy"


class CompanionLegacyOddsRepo(Repository[CompanionLegacyOdds]):
    """`_customblocks`, the facts the game keeps outside its tables.

    The weights sit on the companion screen's own actor and the multipliers in
    a dispatch branch, so neither is a shipped table and
    `core.extract.companion_legacy_odds` reads both off the syntax tree.

    A build extracted before that pass existed holds nothing here rather than
    raising, the same as the other odds: **a banner with no odds is a truthful
    answer** where a zero would not be.
    """

    sections = ("_customblocks",)
    category = "Misc"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get(FACT)
        if found is None:
            self.version.problem(
                f"{FACT} is not in _customblocks; Legacy's odds were not read"
            )
            return
        self.add(
            ONLY,
            CompanionLegacyOdds(
                weights=[float(one) for one in found["weights"]],
                multipliers=[float(one) for one in found["multipliers"]],
            ),
        )
