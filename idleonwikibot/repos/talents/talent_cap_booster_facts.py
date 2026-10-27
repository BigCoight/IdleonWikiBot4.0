"""The talents that raise another talent's highest level, from the game's code."""

from __future__ import annotations

from idleonwikibot.facts.misc.talent_cap_boosters import TALENT_CAP_BOOSTERS
from idleonwikibot.models.talents.talent_cap_booster import TalentCapBooster
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class TalentCapBoosterFacts(Repository[TalentCapBooster]):
    """The ``talent_cap_boosters`` code fact, keyed by the raised talent's id.

    A build extracted before the fact existed holds nothing here.
    """

    place = Place("Talents")

    def build(self) -> None:
        fact = self.fact(TALENT_CAP_BOOSTERS)
        if fact is None:
            return
        for talent, one in fact.talents.items():
            boosters = [int(str(each["talent"])) for each in one["boosters"]]  # type: ignore[attr-defined]
            self.add(talent, TalentCapBooster(talent=int(talent), base=int(str(one["base"])), boosters=boosters))
