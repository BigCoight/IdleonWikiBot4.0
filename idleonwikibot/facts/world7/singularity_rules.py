"""The Coral Kid's Transmute, which the game keeps in ``_customBlock_MenagerieStuff``::

    CK_BaseValue   (getLOG(Divinity PTS) + max(0, 5 * (getLOG(Divinity PTS) - 12)))
                   * (1 + CoralKidUpgBonus(7) / 100)
    CK_KillMulti   1 + (5 * max(0, Log2(kills) - 16) + max(0, 25 * floor(getLOG(kills) - 5))) / 100
    CK_TimeMulti   0.1 + (5 * min(120, hours) + 5 * max(0, hours - 120)^0.5) / 100
    CK_TotalValue  min(1e9, base * kill multi * time multi): the Singularity Spirals a Transmute gives

Divinity PTS are ``Divinity[24]``, the active kills ``OptionsListAccount[623]`` and
the hours of Time Elapsed ``OptionsListAccount[624]``; a Transmute floors the
total and empties all three. A fact of its own, since builds before Singularity
Mode hold none of these branches.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

SINGULARITY_RULES = rules_fact(
    "singularity_rules", "MenagerieStuff", ("CK_BaseValue", "CK_KillMulti", "CK_TimeMulti", "CK_TotalValue"),
    "the Singularity Spirals the Coral Kid's Transmute gives for Divinity PTS, active kills and Time Elapsed",
    place=Place("Coral Reef", "Coral Kid"),
)
