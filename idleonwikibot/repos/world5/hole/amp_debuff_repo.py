"""What each Dawg Den amplifier does, from ``Holes("AmpDebuff")``."""

from __future__ import annotations

from idleonwikibot.models.world5.hole.amp_debuff import AmpDebuff
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "amp_debuffs"


class AmpDebuffRepo(Repository[AmpDebuff]):
    """``_customblocks.amp_debuffs``, a row per amplifier keyed by its number."""

    sections = (FACTS,)
    category = "Worlds/5/Hole"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for amplifier, formula in found.items():
            self.add(amplifier, AmpDebuff(amplifier=int(amplifier), formula=formula))
