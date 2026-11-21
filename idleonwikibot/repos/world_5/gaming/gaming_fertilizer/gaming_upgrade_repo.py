"""GamingUpgrade: the three Fertilizer upgrades, each with its effect as a formula of its level."""

from __future__ import annotations

from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_5.gaming.gaming_rules import GAMING_RULES
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models.world_5.gaming.gaming_fertilizer.gaming_upgrade import (
    GamingUpgrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_text import level_formula
from idleonwikibot.repos.world_5.gaming.gaming_fertilizer.gaming_fertilizer_repo import (
    EFFECTS,
)


class GamingUpgradeRepo(Repository[GamingUpgrade]):
    """``GamingUpgrades``, keyed by name. ``bonus_curve`` is the upgrade's effect
    rule (``EFFECTS``, by its row) with its level ``Gaming[row + 1]`` as ``L`` and
    every other bonus at none: a formula, since no shape draws any of the three."""

    rows = Section(GamingUpgrade, "GamingUpgrades")
    place = Place("Gaming", "Gaming Fertilizer")
    row_key = "name"

    def build(self) -> None:
        super().build()
        rules = self.rules(GAMING_RULES)
        if rules is None:
            return
        for row, (one, effect) in enumerate(zip(self.as_list, EFFECTS, strict=False)):
            try:
                rule = rules[effect]
                formula = level_formula(str(rule.expression), {f"Gaming[{row + 1}]": "L"}, rule.inputs, (row, 0),
                                        others=0)
            except (RuleRefused, KeyError) as error:
                self.refused(f"{GAMING_RULES.name} {effect}", error)
                continue
            one.bonus_curve = LevelCurve(kind="formula", formula=formula)
