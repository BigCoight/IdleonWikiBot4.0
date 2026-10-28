"""The Gambit's rules, which the game keeps in ``_customBlock_Holes2``::

    GambitPtsREQ   the Gambit Points bonus t needs: 2000 + 1000 * (t + 1) * (1 + t / 5) * 1.26^t
    GambitBonuses  bonus t at the player's Gambit Points (GambitPts 777), 0 below its need:
                   t 0, the Summoning Doublers, max(1, ceil(Log2(points) - 8 + (getLOG(points) - 1)));
                   else the bonus's value (HolesInfo[71][t] field 0), times getLOG(points)
                   where field 1 is 1

Each is stored as the bundle writes it; a calculator formula is written from it
by :func:`repos.rule_text.level_formula`.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

GAMBIT_RULES = rules_fact(
    "gambit_rules", "Holes2", ("GambitPtsREQ", "GambitBonuses"),
    "the Gambit Points each Gambit bonus needs, and each bonus at a number of points",
    page_inputs={"GambitBonuses": {"gambitPoints": 'Holes("GambitPts",777,0)'}},
    place=Place("The Caverns", "Gambit"),
)
