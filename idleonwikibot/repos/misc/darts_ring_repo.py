"""Throwy Darts' rings: what each scores, and when it stops scoring."""

from __future__ import annotations

from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.models.misc.darts_ring import DartsRing
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: The code fact holding the minigame's rules.
FACT = "darts_rules"


class DartsRingRepo(Repository[DartsRing]):
    """One row per ring, keyed by its place from the edge.

    The points are the board's label run for the ring. **A ring stops scoring
    after the hits that raise the lowest scoring ring past it**: the game sets
    that ring when the hit lands, so the next dart in the ring is a miss.
    """

    sections = (FACTS,)
    category = "Misc"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        rings, raised = found["rings"], found["lowest_ring"]
        for ring in range(int(rings["count"])):
            after = [int(one["from_hits"]) for one in raised if int(one["ring"]) > ring]
            try:
                points = run_rule(f"Math.round({rings['points']})", bindings={str(rings["ring"]): ring})
                row = DartsRing(ring=ring, points=points, misses_after_hits=min(after) if after else None)
            except (RuleRefused, ValueError) as error:
                self.version.problem(f"{type(self).__name__}: ring {ring}: {error}")
                continue
            self.add(str(ring), row)
