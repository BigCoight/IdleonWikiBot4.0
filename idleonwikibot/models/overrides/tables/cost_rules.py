"""The rows of ``overrides/tables/cost_rules``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class CostRulesCost(OverrideRow):
    """A row of ``[[cost]]``: the first build a model's declared cost holds on."""

    model: str
    label: str = "Cost per level"
    since: str


class CostRulesEarlier(OverrideRow):
    """A row of ``[[earlier]]``: the cost's formula on the builds from ``since`` to ``until``."""

    model: str
    label: str = "Cost per level"
    since: str
    until: str
    formula: str


class CostRulesFile(OverrideFile):
    """``overrides/tables/cost_rules``."""

    stem: ClassVar[str] = "cost_rules"

    cost: list[CostRulesCost] = []
    earlier: list[CostRulesEarlier] = []
