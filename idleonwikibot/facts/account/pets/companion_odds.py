"""The companion pull's odds, read off the syntax tree.

The game keeps these nowhere a reader can find them. They are not in a shipped
table -- **neither as fractions nor as the percentages the wiki prints**, which
was checked both ways -- and they are not a named branch of a logic function
either. They are number literals inside
``_customBlock_RunCodeOfTypeXforThingY``, in a branch that dispatches on
``999 == e`` and then on a numeric food tier, which is why
:mod:`core.logic.dispatch` does not see it: that reader recognises string keys
like ``if ("BuyPrice" == e)``, and a numeric key is invisible to it.

**A pull walks these and stops at the first it is under.** Each row is one food
tier, worst first, and holds the cumulative chance of stopping in each of the
first four rarity bands; the fifth band is whatever is left. The band is then
picked uniformly, so one companion's chance is its band's share divided by how
many companions share that band.

**Read here rather than typed into an override.** They were typed once, by eye,
off the minified source, and two of the sixteen were wrong -- which reproduced
the wiki's table for three bands out of five and read as a modelling problem
rather than a transcription error. Nothing in the file said so, and nothing
could have.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import Block, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.gathered import Thresholds
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.values import entries
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: A food tier's draw: one roll, its bands picked by the thresholds.
DRAW = "(DNSM.h.PetViz29 = random.randomFloat(), $thresholds)"


def _record(values: dict[str, Json]) -> Record:
    """The tested tiers, then the last: the tier chain's final arm."""
    tiers = entries(values, "tiers")
    return {"tiers": [*tiers, {"tier": len(tiers), "thresholds": values["last"]}]}


class Tier(Model):
    """One of ``CompanionOddsRecord.tiers``."""

    tier: int
    thresholds: list[float]


class CompanionOddsRecord(Model):
    """The ``companion_odds`` record."""

    tiers: list[Tier]


COMPANION_ODDS = Fact(
    name="companion_odds",
    at=Block("RunCodeOfTypeXforThingY"),
    about="the companion pull's cumulative band thresholds, per food tier",
    read=Pieces(
        anchor=Literal("WhatPetComingFromBoxVisual"),
        pieces=(
            Each(f"$tier == t ? {DRAW} : $_", arms="tier", into="tiers"),
            f"$_ == t ? $_ : {DRAW.replace('$thresholds', '$last')}",
        ),
        holes={"tier": Int(), "thresholds": Thresholds("DNSM.h.PetViz29"), "last": Thresholds("DNSM.h.PetViz29")},
        record=_record,
    ),
    gives=CompanionOddsRecord,
    place=Place("Pets"),
)
