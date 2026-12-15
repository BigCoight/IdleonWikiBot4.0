"""What each Celestial Skull asks: the Deathnote kills, the Crystal Skulls to find and their drop odds."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Text
from idleonwikibot.facts.shapes.values import rows
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: What a page sets: the Celestial Skulls claimed so far, which every rule reads.
CLAIMED = "skullsClaimed"
SLOT = "OptionsListAccount[670]"
RULES = ("Celestial_KillsREQ", "Celestial_SkullsReq", "Celestial_SkullDR")

CELESTIAL_SKULL_RULES = rules_fact(
    "celestial_skull_rules", "Stuff2", RULES,
    "the Deathnote kills, the Crystal Skulls to find and their drop odds each Celestial Skull asks, "
    "by the skulls already claimed",
    {rule: {CLAIMED: SLOT} for rule in RULES},
    place=Place("Rift"),
)


def _roll(found: Json) -> Record:
    """The stat the Crystal Skull roll multiplies its chance by, and the rule it divides into."""
    (one,) = rows(found)
    return {"stat": one["stat"], "rule": one["rule"]}


class CrystalSkullRoll(Model):
    """The ``crystal_skull_roll`` record: a kill drops a Crystal Skull while ``randomFloat()`` is below
    ``TotalStats(stat) * (1 / Stuff2(rule))``, uncapped."""

    stat: str
    rule: str


#: How a kill of the next skull's monster rolls a Crystal Skull: its one-in odds, multiplied by a stat.
CRYSTAL_SKULL_ROLL = Fact(
    name="crystal_skull_roll",
    at=WHOLE_FILE,
    about="how a kill rolls a Crystal Skull: the stat that multiplies the chance, and the rule it divides into",
    read=Collect(
        '1 / Stuff2($rule, 0, 0) * TotalStats($stat) > random.randomFloat()',
        holes={"stat": Text(), "rule": Text()},
        anchor=Literal("Celestial_SkullDR"),
        record=_roll,
    ),
    gives=CrystalSkullRoll,
    place=Place("Rift"),
)
