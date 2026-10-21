"""How a new Tiny Cog's tier and kind are rolled, from the daily handout.

Each day the game fills an empty tiny slot with a cog it rolls::

    tier = Math.floor(Math.min(2, Math.random() + (ResearchStuff("Grid_Bonus", 69) + JellyOperation("RoG_BonusQTY", 29)) / 100))
    for (d = 0; 9 > d && .5 > Math.random(); d++) tier += 1
    CogOrder[slot] = "CogSm" + Number2Letter[randomInt(0, 2)] + Math.max(0, Math.min(10, tier))

so the tier starts at 0 (a bonus can lift it, to at most ``startCap``), climbs
one step at a time while a draw falls under ``climbChance``, at most ``climbs``
times (one more with the Menagerie unlock ``climbUnlock``: ``round(climbs +
MenagerieStuff("UnlockOwned", climbUnlock))``), and stops at ``tierCap``. Its kind is one of ``kinds`` letters, each as
likely. The tier digit is the game's T1 to T10, less one.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Chance, HoleType, Int, Named
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.variants import Variants
from idleonwikibot.models.world3.tiny_cog_roll import TinyCogRoll
from idleonwikibot.repos.places import Place


def _record(holes: dict[str, Any]) -> Record:
    """The holes as the row: the last kind's index is one less than the kinds."""
    kept = {name: value for name, value in holes.items() if name not in {"lastKind", "tierCap", "limit"}}
    return {**kept, "kinds": holes["lastKind"] + 1, "tierCap": holes["tierCap"]}


START = (
    "floor(min($startCap, random.randomFloat() + (ResearchStuff(\"Grid_Bonus\", $gridBonus, 0)"
    " + JellyOperation(\"RoG_BonusQTY\", $jellyBonus, 0)) / 100))"
)
CHOICE = "\"CogSm\" + Number2Letter[random.randomInt(0, $lastKind)] + max(0, min($tierCap, $_))"
#: The holes before and after the loop's own, in the record's order.
BEFORE: dict[str, HoleType] = {"startCap": Int(1, 9), "gridBonus": Int(0, 999), "jellyBonus": Int(0, 999), "climbs": Int(1, 20)}
AFTER: dict[str, HoleType] = {"climbChance": Chance(), "lastKind": Int(0, 25), "tierCap": Int(1, 20)}

#: The climbing loop, newest form first, with the holes only it reads.
LOOPS: tuple[tuple[str, dict[str, HoleType]], ...] = (
    # The limit is a local: one climb more with a Menagerie unlock (1.23 on).
    (
        "for ($_, $_, $limit = round($climbs + MenagerieStuff(\"UnlockOwned\", $climbUnlock, 0));"
        " $limit > $_ && $climbChance > random.randomFloat(); $_)"
        " DummyNumber2 = round(DummyNumber2 + 1)",
        {"climbUnlock": Int(0, 99), "limit": Named()},
    ),
    (
        "for ($_; $climbs > $_ && $climbChance > random.randomFloat(); $_)"
        " DummyNumber2 = round(DummyNumber2 + 1)",
        {},
    ),
)

TINY_COG_ROLL = Fact(
    name="tiny_cog_roll",
    at=WHOLE_FILE,
    about="how a new Tiny Cog's tier and kind are rolled",
    read=Variants(tuple(
        Pieces(
            anchor=Literal("CogSm"),
            pieces=(START, climb, CHOICE),
            holes={**BEFORE, **extra, **AFTER},
            record=_record,
        )
        for climb, extra in LOOPS
    )),
    gives=TinyCogRoll,
    publish=OneRow("tiny_cogs", place=Place("Construction")),
)
