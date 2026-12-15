"""The Glimmerwick Candle's wish: its chance by the player's Tome tier, and the tiers' names.

``Thingies("TomeWish_chance")`` answers the chance by the Tome screen's tier
(``_GenInfo[86]``: below 0 for an account in no tier). The candle's description
names each tier from one packed list, by the same number::

    "ZqXnormSince_you're_in_the_Top_" + "50% 25% 10% ...".split(" ")[floor(tier)] + "_Tome,"
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Words
from idleonwikibot.facts.shapes.values import rows
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The Tome screen's tier, as the rule reads it.
TIER = 'PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229")._GenInfo[86]'

#: Where the description opens the tier's name.
OPENING = "ZqXnormSince_you're_in_the_Top_"

TOME_WISH_RULES = rules_fact(
    "tome_wish_rules", "Thingies", ("TomeWish_chance",),
    "the Glimmerwick Candle's chance to come true, by the player's Tome tier",
    {"TomeWish_chance": {"tier": TIER}},
    place=Place("Tome"),
)


def _record(found: Json) -> Record:
    """The tiers' names, by their number."""
    (one,) = rows(found)
    return {"tiers": one["tiers"]}


class TomeTiersRecord(Model):
    """The ``tome_tiers`` record: each Tome tier's name, by its number."""

    tiers: list[str]


TOME_TIERS = Fact(
    name="tome_tiers",
    at=WHOLE_FILE,
    about="each Tome tier's name, by the number the Tome screen keeps",
    read=Collect(
        f'"{OPENING}" + $tiers.split(" ")[$_] + $_',
        holes={"tiers": Words(least=2)},
        anchor=Literal(OPENING),
        record=_record,
    ),
    gives=TomeTiersRecord,
    place=Place("Tome"),
)
