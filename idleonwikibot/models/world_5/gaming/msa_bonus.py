"""One bonus of the Miniature Soul Apparatus."""

from __future__ import annotations

import re

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace, counted
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInText
from idleonwikibot.models._core.types import Count, Numeric

#: A Superbit's amount and what it raises, up to how many waves it counts by:
#: "+1% bonus Class EXP per 10 total Waves".
COUNTED = re.compile(r"(\d+(?:\.\d+)?)(.*?)\s+per\s+\d+\b")


class MsaBonus(BonusCurved, Model, KeyedByIndex, WordsInText):
    """What an MSA bonus adds per ten total waves, and what turns it on.

    Its words are the gating upgrade's: a Superbit (`GamingSuperbitRepo`) or a
    Jade Emporium upgrade (`JadeUpgradeRepo`), by ``gate_index``. ``bonus_curve``
    is the rule's value of the total waves ``L``.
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
    #: The gating Superbit's words up to how many waves the bonus counts by, their amount written ``{``;
    #: "" where they state none (an unlock).
    text: str = ""
    #: The amount the words state, where it is not what the rule gives.
    stated: Numeric | None = None

    class Meta:
        match_on = "index"
        hide = ("gate_index", "index")

    def render(self) -> str:
        return f"{self.index}: +{self.per_ten_waves:g} per 10 waves past {self.waves_before}"

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """Its words, its curve growing with the total waves."""
        return BonusFace(text=text, curve=counted(self.bonus_curve, "total waves"))


def marked(words: str) -> tuple[str, float | None]:
    """A Superbit's words up to how many waves they count by, their amount as ``{``, and that
    amount; "" and None where they state none."""
    found = COUNTED.search(words)
    if found is None:
        return "", None
    return words[:found.start()] + "{" + found[2], float(found[1])
