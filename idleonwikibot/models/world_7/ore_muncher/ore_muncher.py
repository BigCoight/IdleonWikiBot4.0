"""An Ore Muncher by its name, and the rule of the EXP its next rank takes."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.rule_price import RuleFormula
from idleonwikibot.models._core.types import Count, ShippedName


class OreMuncher(Model):
    """An Ore Muncher, from 0 as its screen numbers it."""

    muncher: Count

    def render(self) -> str:
        return f"muncher {self.muncher}"


class OreMuncherNamed(OreMuncher):
    """A muncher with the name its picture spells (``overrides/names/ore_muncher_names``); no name where
    the build contradicts that file."""

    name: ShippedName = None


class OreMuncherName(Model):
    """A muncher's name from ``overrides/names/ore_muncher_names``, kept while the build agrees with it."""

    muncher: Count
    name: str

    def render(self) -> str:
        return f"muncher {self.muncher}: {self.name}"


class OreMuncherExpFormula(Model):
    """``OreMunch("ExpReq")`` written in the page's ``rank``: the EXP the next rank takes."""

    exp: RuleFormula
