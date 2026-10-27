"""The most an alchemy bubble's bonus counts for, from the game's code."""

from __future__ import annotations

from idleonwikibot.facts.world2.bubble_caps import BUBBLE_CAPS
from idleonwikibot.models.world_2.alchemy.alchemy_bubbles.bubble_cap import BubbleCap
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class BubbleCapFacts(Repository[BubbleCap]):
    """The ``bubble_caps`` code fact, keyed by the bubble's key.

    A bubble its readers cap differently keeps the lowest cap: where its
    bonus stops counting anywhere. A build extracted before the fact existed
    holds nothing here.
    """

    place = Place("Alchemy", "Alchemy Bubbles")

    def build(self) -> None:
        found = self.fact(BUBBLE_CAPS)
        if found is None:
            return
        lowest: dict[str, BubbleCap] = {}
        for one in found.caps:
            cap = BubbleCap(key=str(one["key"]), most=float(str(one["most"])),
                            shared_with=[str(other) for other in one.get("sharedWith", [])])  # type: ignore[attr-defined]
            if cap.key not in lowest or cap.most < lowest[cap.key].most:
                lowest[cap.key] = cap
        for key, cap in lowest.items():
            self.add(key, cap)
