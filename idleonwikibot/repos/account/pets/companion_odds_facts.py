"""The companion pull's odds, per food tier."""

from __future__ import annotations

from idleonwikibot.facts.account.pets.companion_odds import COMPANION_ODDS
from idleonwikibot.models.account.pets.companion_odds import CompanionOdds
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class CompanionOddsFacts(Repository[CompanionOdds]):
    """`_customblocks`, the facts the game keeps in its logic rather than a table.

    The odds are in no shipped table -- checked as fractions and as the
    percentages the wiki prints -- so `facts.account.pets.companion_odds` reads the
    literals off the syntax tree and the extract stage writes them here as a
    named record.

    A build extracted before that pass existed has no such section, and a build
    whose pull moved has the section without this record. Both hold nothing
    here rather than raising: **a companion with no odds is a truthful answer**
    and a zero would not be.
    """

    place = Place("Pets")

    def build(self) -> None:
        found = self.fact(COMPANION_ODDS)
        if found is None:
            return
        for row in found.tiers:
            self.add(
                str(row.tier),
                CompanionOdds(
                    tier=int(row.tier),
                    thresholds=[float(one) for one in row.thresholds],
                ),
            )
