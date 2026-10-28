"""The Idle Skilling Crossover rewards: what each tier drops.

One branch, ``"GiveIdleSkillingReward"==e`` (``ActorEvents_345`` in 1.22). It
works out which tier a player has earned and runs a chain of tests on it,
``0==U``, ``1==U``, …, each tier dropping items the code names::

    if (0 == U) for (var Y = 0; 10 > Y;) DropSomething("PremiumGem", 30, …)
    else if (1 == U) { DropSomething("CardPack3", 1, …); DropSomething("CardPack3", 1, …) }
    else if (2 == U) DropSomething("EquipmentHats76", 1, …), OptionsListAccount[121] = 2
    …

**A tier is a test of one variable against a whole number**, the last test
of a condition the minifier folded statements into (``if (…, 0 == U)``); every
tier tests the same variable. Each drop is kept with its quantity and the
count of the loops around it inside the tier, and each account slot the tier
raises (the arcade's balls, ``OptionsListAccount[74] += 750``) or sets to a
number is kept with it. How a player earns a tier is the code's arithmetic on
the player's name and is not read.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.inside import Every, Readings
from idleonwikibot.facts.shapes.payouts import CodePlace, Drops, Raised, SlotSets
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class Drop(Model):
    """One drop: the item, its quantity and how many times it drops, each kept
    as the code's text where the code computes it."""

    item: str
    quantity: int | float | str
    times: int | str


class Tier(Model):
    """One of ``CrossoverRewardsRecord.tiers``."""

    tier: int
    drops: list[Drop]
    raises: dict[str, float]
    sets: dict[str, int]


class CrossoverRewardsRecord(Model):
    """The ``crossover_rewards`` record."""

    place: str
    tiers: list[Tier]


CROSSOVER_REWARDS = Fact(
    name="crossover_rewards",
    at=WHOLE_FILE,
    about="the Idle Skilling Crossover rewards: each tier's drops",
    read=Pieces(
        ('if (e == "GiveIdleSkillingReward") { $$$branch } else { $$$ }',),
        {"branch": Readings({
            "place": CodePlace(),
            "tiers": Every(
                "if ($tier == u) { $$$tier_body } else { $$$ }",
                {"tier": Int(), "tier_body": Readings({"drops": Drops(), "raises": Raised(), "sets": SlotSets()})},
                spread=("tier_body",),
            ),
        })},
        anchor=Literal("GiveIdleSkillingReward"),
        spread=("branch",),
    ),
    gives=CrossoverRewardsRecord,
    place=Place("Events"),
)
