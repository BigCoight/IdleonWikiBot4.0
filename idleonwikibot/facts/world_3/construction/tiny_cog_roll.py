"""How a new Tiny Cog's tier and kind are rolled, from the daily handout.

Each day the game fills an empty tiny slot with a cog it rolls::

    tier = Math.floor(Math.min(2, Math.random() + (ResearchStuff("Grid_Bonus", 69) + JellyOperation("RoG_BonusQTY", 29)) / 100))
    for (d = 0; 9 > d && .5 > Math.random(); d++) tier += 1
    CogOrder[slot] = "CogSm" + Number2Letter[randomInt(0, 2)] + Math.max(0, Math.min(10, tier))

so the tier starts at 0 (a bonus can lift it, to at most ``startCap``), climbs
one step at a time while a draw falls under ``climbChance``, at most ``climbs``
times (in 1.23 one more with the Menagerie unlock ``climbUnlock``: ``round(climbs +
MenagerieStuff("UnlockOwned", climbUnlock))``), and stops at ``tierCap`` (from 1.24 one
tier higher with the Menagerie unlock ``capUnlock``). Its kind is one of ``kinds`` letters, each as
likely. The tier digit is the game's T1 to T10, less one.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Chance, HoleType, Int, Named
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import dug
from idleonwikibot.facts.shapes.variants import Variants
from idleonwikibot.models.world_3.construction.tiny_cog_roll import TinyCogRoll
from idleonwikibot.repos._core.places import Place


def _record(holes: dict[str, Json]) -> Record:
    """The holes as the row: the last kind's index is one less than the kinds."""
    kept = {name: value for name, value in holes.items() if name not in {"lastKind", "tierCap", "limit"}}
    return {**kept, "kinds": dug(holes, int, "lastKind") + 1, "tierCap": holes["tierCap"]}


START = (
    "floor(min($startCap, random.randomFloat() + (ResearchStuff(\"Grid_Bonus\", $gridBonus, 0)"
    " + JellyOperation(\"RoG_BonusQTY\", $jellyBonus, 0)) / 100))"
)
#: The cog's name from its kind and tier, newest form first, with the holes only it reads.
CHOICES: tuple[tuple[str, dict[str, HoleType]], ...] = (
    # The cap is one tier higher with a Menagerie unlock (1.24 on).
    (
        "\"CogSm\" + Number2Letter[random.randomInt(0, $lastKind)]"
        " + max(0, min(round($tierCap + MenagerieStuff(\"UnlockOwned\", $capUnlock, 0)), $_))",
        {"capUnlock": Int()},
    ),
    ("\"CogSm\" + Number2Letter[random.randomInt(0, $lastKind)] + max(0, min($tierCap, $_))", {}),
)
#: The holes before and after the loop's own, in the record's order.
BEFORE: dict[str, HoleType] = {"startCap": Int(), "gridBonus": Int(), "jellyBonus": Int(), "climbs": Int()}
AFTER: dict[str, HoleType] = {"climbChance": Chance(), "lastKind": Int(), "tierCap": Int()}

#: The climbing loop, newest form first, with the holes only it reads.
LOOPS: tuple[tuple[str, dict[str, HoleType]], ...] = (
    # The limit is a local holding the climbs as written (1.24 on: the Menagerie unlock raises the cap instead).
    (
        "for ($_, $_, $limit = $climbs; $limit > $_ && $climbChance > random.randomFloat(); $_)"
        " DummyNumber2 = round(DummyNumber2 + 1)",
        {"limit": Named()},
    ),
    # The limit is a local: one climb more with a Menagerie unlock (1.23).
    (
        "for ($_, $_, $limit = round($climbs + MenagerieStuff(\"UnlockOwned\", $climbUnlock, 0));"
        " $limit > $_ && $climbChance > random.randomFloat(); $_)"
        " DummyNumber2 = round(DummyNumber2 + 1)",
        {"climbUnlock": Int(), "limit": Named()},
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
            pieces=(START, climb, choice),
            holes={**BEFORE, **extra, **AFTER, **chosen},
            record=_record,
        )
        for climb, extra in LOOPS
        for choice, chosen in CHOICES
    )),
    gives=TinyCogRoll,
    place=Place("Construction"),
)
