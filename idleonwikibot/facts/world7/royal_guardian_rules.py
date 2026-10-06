"""The Royal Guardian's rules the game keeps in code: statues, flairs, outposts, Orblets.

Every one is a branch of a dispatch function, stored as the expression it
returns (:mod:`core.extract.rule_expressions`) for a repository to run:

- ``RoyalG``: a Royal Statue's restore and enchant odds (``StatueUpgOdds``) and
  bonus (``StatueBon``); a Statue Flair's tiers, price in marbles and statue EXP
  multiplier (``SF_maxLV``, ``SF_costo``, ``SF_bonus``, ``StatueEXPmulti``) and
  the Armory upgrade that unlocks them (``SF_unlocked``); which maps get an
  outpost and the kills that clear one (``HasOutpost``, ``OutpostKillsReq``);
  the stationary units an outpost's Command Rank adds (``PassiveUnitsz``); how
  many worlds the kingdom reaches (``MapWorldsUnlocked``).
- ``Thingies``: an Orblet Shop upgrade's price and bonus (``OrbletMarketCost``,
  ``OrbletMarketBonus``).

**A statue's restore odds are a list written into the rule**
(``"25 50 100 250 500 1000 2500 10000".split(" ")[t]``), not a section: the
rule is the only place they are.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact

ROYAL_GUARDIAN_RULES = rules_fact(
    "royal_guardian_rules",
    "RoyalG",
    (
        "StatueUpgOdds",
        "Statue_Cost",
        "StatueBon",
        "SF_unlocked",
        "SF_maxLV",
        "SF_costo",
        "SF_bonus",
        "StatueEXPmulti",
        "HasOutpost",
        "MapWorldsUnlocked",
        "OutpostKillsReq",
        "PassiveUnitsz",
    ),
    "the Royal Guardian's statue odds, flairs, outposts and Command Rank units",
)

ORBLET_MARKET_RULES = rules_fact(
    "orblet_market_rules",
    "Thingies",
    ("OrbletMarketCost", "OrbletMarketBonus"),
    "what an Orblet Shop level costs and what it gives",
)
