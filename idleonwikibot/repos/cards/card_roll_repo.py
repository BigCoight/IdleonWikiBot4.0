"""The card rolls Worship trials and traps make, from the ``card_soul_chances`` and ``card_trap_chances`` facts."""

from __future__ import annotations

from idleonwikibot.facts.cards.card_trial_and_trap_chances import (
    CARD_SOUL_CHANCES,
    CARD_TRAP_CHANCES,
)
from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models.cards.card_roll import CardRoll
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class CardRollRepo(Repository[CardRoll]):
    """Every card roll, keyed ``<kind>.<group>.<n>``, the ``n``th the place makes (`CardRoll`).

    Worship's are the soul card rolls; Trapping's the critter card rolls.
    """

    sections = ()
    place = Place("Cards")

    def build(self) -> None:
        souls, traps = self.fact(CARD_SOUL_CHANCES), self.fact(CARD_TRAP_CHANCES)
        if souls is not None:
            for group, rolls in souls.groups.items():
                for at, one in enumerate(rolls):
                    self._add(at, CardRoll(kind=SourceKind.Worship.value, group=group, chance=one.chance))
        if traps is not None:
            for group, trapped in traps.groups.items():
                for at, roll in enumerate(trapped):
                    self._add(at, CardRoll(kind=SourceKind.Trapping.value, group=group, per_hour=roll.per_hour, times=roll.times,
                                        power=roll.power, percent=roll.percent))

    def _add(self, at: int, roll: CardRoll) -> None:
        self.add(f"{roll.kind}.{roll.group}.{at}", roll)

    def of_kind(self, kind: str) -> list[CardRoll]:
        """Each distinct roll for cards a source of ``kind`` gives, once, with the first place that makes it."""
        distinct: dict[tuple[float | None, ...], CardRoll] = {}
        for _key, one in self.items():
            if one.kind == kind:
                distinct.setdefault((one.chance, one.per_hour, one.times, one.power, one.percent), one)
        return list(distinct.values())
