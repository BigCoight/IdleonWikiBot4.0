"""What the Celestial Skulls give: three multipliers, each from its own skull on, and the most Multikill damage tiers.

A multiplier is ``max(1, 1 + per * (skulls - past) / 100)``; the most tiers are ``round(base + skulls)``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Int, Number
from idleonwikibot.facts.shapes.join import InBranch, Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.world_4.rift.celestial_skull_rules import CLAIMED, SLOT
from idleonwikibot.models.world_4.rift.celestial_skull import SkullBonusesRead
from idleonwikibot.repos._core.places import Place

MULTIPLIER, MULTIKILL = "CelestialSkullBonus", "MaxOverkillTierz"

CELESTIAL_SKULL_BONUS_RULES = rules_fact(
    "celestial_skull_bonus_rules", "Stuff2", (MULTIPLIER,),
    "the Class EXP, Drop Rarity and Research EXP multipliers the Celestial Skulls give, by the skulls claimed",
    {MULTIPLIER: {CLAIMED: SLOT}},
    place=Place("Rift"),
)

MULTIKILL_TIER_RULES = rules_fact(
    "multikill_tier_rules", "RunCodeOfTypeXforThingY", (MULTIKILL,),
    "the most Multikill damage tiers, by the Celestial Skulls claimed",
    {MULTIKILL: {CLAIMED: SLOT}},
    place=Place("Rift"),
)

CELESTIAL_SKULL_BONUSES = Fact(
    name="celestial_skull_bonuses",
    at=WHOLE_FILE,
    about="what each Celestial Skull adds to each of their bonuses, and the skulls each bonus is counted past",
    read=Join({
        "multipliers": InBranch("Stuff2", MULTIPLIER, Collect(
            (
                "max(1, 1 + $per * (OptionsListAccount[670] - $past) / 100)",
                "max(1, 1 + (OptionsListAccount[670] - $past) / 100)",
                "max(1, 1 + $per * OptionsListAccount[670] / 100)",
            ),
            holes={"per": Number(), "past": Int(), "index": Int()},
            tests=(("i == $index", {"index": Int()}),),
        )),
        "multikill": InBranch("RunCodeOfTypeXforThingY", MULTIKILL, Pieces(
            ("round($base + OptionsListAccount[670])",), holes={"base": Int()},
        )),
    }),
    gives=SkullBonusesRead,
    place=Place("Rift"),
)
