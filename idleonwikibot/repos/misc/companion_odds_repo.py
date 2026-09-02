"""The companion pull's odds, per food tier."""

from __future__ import annotations

from idleonwikibot.models.misc.companion_odds import CompanionOdds
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "companion_odds"


class CompanionOddsRepo(Repository[CompanionOdds]):
    """`_customblocks`, the facts the game keeps in its logic rather than a table.

    The odds are in no shipped table -- checked as fractions and as the
    percentages the wiki prints -- so `core.extract.companion_odds` reads the
    literals off the syntax tree and the extract stage writes them here as a
    named record.

    A build extracted before that pass existed has no such section, and a build
    whose pull moved has the section without this record. Both hold nothing
    here rather than raising: **a companion with no odds is a truthful answer**
    and a zero would not be.
    """

    sections = ("_customblocks",)
    category = "Misc"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get(FACT)
        if found is None:
            self.version.problem(
                f"{FACT} is not in _customblocks; the pull's odds were not read"
            )
            return
        for row in found["tiers"]:
            self.add(
                str(row["tier"]),
                CompanionOdds(
                    tier=int(row["tier"]),
                    thresholds=[float(one) for one in row["thresholds"]],
                ),
            )
