"""What each Dawg Den amplifier does, from ``Holes("AmpDebuff")``."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.the_den.amp_debuffs import AMP_DEBUFFS
from idleonwikibot.models.world_5.the_caverns.the_den.amp_debuff import AmpDebuff
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class AmpDebuffFacts(Repository[AmpDebuff]):
    """``_customblocks.amp_debuffs``, a row per amplifier keyed by its number."""
    place = Place("The Caverns", "The Den")

    def build(self) -> None:
        found = self.fact(AMP_DEBUFFS)
        if found is None:
            return
        for amplifier, formula in found.root.items():
            self.add(amplifier, AmpDebuff(amplifier=int(amplifier), formula=formula))
