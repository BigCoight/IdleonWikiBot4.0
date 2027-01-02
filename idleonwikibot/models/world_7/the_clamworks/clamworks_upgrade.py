"""One upgrade of the Clamworks."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class ClamworksUpgrade(Model):
    """A Clamworks upgrade: its name, text, bonus per level, and cost growth.

    Entries 27, 28 and 29 of the composite ``Spelunky`` list, in step. The
    name is in no list: the Clamworks screen draws it from one literal, read by
    the ``clamworks_names`` code fact. The index is the identity.
    """

    #: The position in ``Spelunky[27]``, from 0.
    index: Count
    #: As the screen draws it (``MULTI-SCALPING``); `None` where the screen's
    #: list is shorter than the upgrades.
    name: DisplayText | None = None
    description: DisplayText
    #: What one level adds, which the game's ``ClamBonuses`` rule multiplies by
    #: the upgrade's level.
    bonus_per_level: Numeric
    #: The base the game's ``Clam_Cost`` rule raises to the upgrade's level.
    cost_growth: Numeric

    class Meta:
        match_on = "index"
        hide = ("index",)
        costs = (Cost(
            formula="ifequal({index}, 0, pow({cost_growth}, L) + 3 * L + pow(L, 2.5), "
                    "4 * pow(10, max(0, {index} - 1)) * pow({cost_growth}, L) + 2 * L + pow(L, 1.5))",
            currency="Pearls", note="Each promotion raises the price past the second upgrade.",
        ),)

    def render(self) -> str:
        return str(self.description)
