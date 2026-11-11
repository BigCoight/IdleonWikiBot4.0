"""Throwy Darts' rings: what each scores, and when it stops scoring."""

from __future__ import annotations

from idleonwikibot.core.extract.arithmetic import real
from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.facts.account.minigames.darts_rules import DARTS_RULES
from idleonwikibot.models.account.minigames.darts_ring import DartsRing, RingPlace
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class DartsRingFacts(Repository[DartsRing]):
    """One row per ring, keyed by its place from the edge.

    The points are the board's label run for the ring. **A ring stops scoring
    after the hits that raise the lowest scoring ring past it**: the game sets
    that ring when the hit lands, so the next dart in the ring is a miss.
    """
    place = Place("Minigames")

    def build(self) -> None:
        found = self.fact(DARTS_RULES)
        if found is None:
            return
        rings, raised = found.rings, found.lowest_ring
        for ring in range(int(rings.count)):
            after = [int(one.from_hits) for one in raised if int(one.ring) > ring]
            try:
                points = real(run_rule(f"Math.round({rings.points})", bindings={str(rings.ring): ring}))
                row = DartsRing(ring=ring, points=points, misses_after_hits=min(after) if after else None,
                                place=_place(ring, int(rings.count)))
            except (RuleRefused, ValueError) as error:
                self.refused(f"ring {ring}", error)
                continue
            self.add(str(ring), row)


def _place(ring: int, count: int) -> RingPlace:
    """The ring's place: the board's edge is ring 0, the bullseye its last."""
    if ring == 0:
        return RingPlace.OUTERMOST
    return RingPlace.BULLSEYE if ring == count - 1 else RingPlace.BETWEEN
