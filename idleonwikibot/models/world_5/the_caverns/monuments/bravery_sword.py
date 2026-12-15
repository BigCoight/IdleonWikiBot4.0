"""The Bravery monument's sword damage, as rules a calculator writes in the player's terms."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.rule_price import RuleFormula, RulePrice
from idleonwikibot.models._core.types import DisplayText, Numeric


class Schematic(Model):
    """A schematic the sword's damage reads: its index among the Caverns' buildings, its name, and its bonus once bought."""

    index: int
    name: DisplayText
    bonus: Numeric

    class Meta:
        hide = ("index",)


class BraverySword(Model):
    """The sword's most and least damage, each in the terms the player sets (`most`, `least`), Bolaia
    study 3's bonus by its level (`study`), and the two schematics the damage reads."""

    most: RuleFormula
    least: RuleFormula
    study: RulePrice
    story: Schematic
    reroll: Schematic
