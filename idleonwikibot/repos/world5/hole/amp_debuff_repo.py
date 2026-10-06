"""What each Dawg Den amplifier does, from ``Holes("AmpDebuff")``."""

from __future__ import annotations

from idleonwikibot.facts.world5.hole.amp_debuffs import AMP_DEBUFFS
from idleonwikibot.models.world5.hole.amp_debuff import AmpDebuff
from idleonwikibot.repos.base import Repository

FACT = "amp_debuffs"


class AmpDebuffRepo(Repository[AmpDebuff]):
    """``_customblocks.amp_debuffs``, a row per amplifier keyed by its number."""
    category = "Worlds/5/Hole"

    def build(self) -> None:
        found = self.fact(AMP_DEBUFFS)
        if found is None:
            return
        for amplifier, formula in found.root.items():
            self.add(amplifier, AmpDebuff(amplifier=int(amplifier), formula=formula))
