"""The Divinity points a character earns an hour (``DivPTSPerHr``, kept in ``_customBlock_Divinity``).

A product of the character's style rate and every bonus to it, the account's Polytheism talent among
them: ``(1 + getbonus2(1, 505, -1) / 100)``, its first scaling at the best level any character holds.
Both of the rule's arms (the ``999 == i`` choice) multiply by it alike.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

DIVINITY_POINTS_RULES = rules_fact(
    "divinity_points_rules", "Divinity", ("DivPTSPerHr",),
    "the Divinity points a character earns an hour",
    place=Place("Divinity"),
)
