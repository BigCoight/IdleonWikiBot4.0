"""One bonus of the Miniature Soul Apparatus."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.term_row import KeyedByIndex
from idleonwikibot.models._core.types import Count, Numeric


class MsaBonus(Model, KeyedByIndex):
    """What an MSA bonus adds per ten total waves, and what turns it on.

    Its text is the gating upgrade's: a Superbit (`GamingSuperbitRepo`) or a
    Jade Emporium upgrade (`JadeUpgradeRepo`), by ``gate_index``.
    """

    #: The bonus's number, the ``t`` of ``GamingStatType("MSA_Bonus", t)``.
    index: Count
    #: ``superbit`` or ``emporium``.
    gate: str
    gate_index: Count
    #: The bonus gained per ten waves.
    per_ten_waves: Numeric
    #: The waves the bonus counts from.
    waves_before: Count

    class Meta:
        match_on = "index"
        hide = ("gate_index", "index")

    def render(self) -> str:
        return f"{self.index}: +{self.per_ten_waves:g} per 10 waves past {self.waves_before}"
