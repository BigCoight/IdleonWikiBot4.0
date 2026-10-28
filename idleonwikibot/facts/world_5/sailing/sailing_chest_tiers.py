"""The draw below which a sailing chest reaches each tier."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import Block, Fact
from idleonwikibot.facts.shapes.chain import Chain
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class Tier(Model):
    """One of ``SailingChestTiersRecord.tiers``."""

    below: float | None
    value: int

class SailingChestTiersRecord(Model):
    """The ``sailing_chest_tiers`` record."""

    tiers: list[Tier]

SAILING_CHEST_TIERS = Fact(
    name="sailing_chest_tiers",
    at=Block("AddChest"),
    about="the draw below which a sailing chest reaches each tier",
    # The chain that tests the rarest tier first, at a draw below 1e-8.
    read=Chain(holds=1e-8, into="tiers"),
    gives=SailingChestTiersRecord,
    place=Place("Sailing"),
)
