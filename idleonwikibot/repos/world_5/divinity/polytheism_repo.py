"""The Polytheism talent's bonus to Divinity points, from the ``divinity_points_rules`` code fact."""

from __future__ import annotations

from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.facts.world_5.divinity.divinity_points_rules import (
    DIVINITY_POINTS_RULES,
)
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models.world_5.divinity.polytheism import Polytheism
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_factors import factor_reading
from idleonwikibot.repos._core.rule_terms import call_numbers
from idleonwikibot.repos._core.rule_text import level_formula
from idleonwikibot.repos.talents.talent_repo import TalentRepo

#: The one row, the rule, and the talent bonus the rule reads: ``getbonus2(scaling, talent, -1)``,
#: the talent's first scaling at the best level any character holds.
ONLY, RULE, TALENT_BONUS = "polytheism", "DivPTSPerHr", "getbonus2(1,505,-1)"
#: What the written factor calls the talent's bonus.
BONUS = "bonus"


class PolytheismRepo(Repository[Polytheism]):
    """One row, ``polytheism``: the factor of the Divinity points rule that reads the talent's bonus,
    written over it, and the talent's first scaling as its bonus by level. A build without the fact,
    or whose rule reads the bonus in more than one factor, holds nothing."""

    place = Place("Divinity")
    talents: TalentRepo

    def build(self) -> None:
        rule = self.rule(DIVINITY_POINTS_RULES, RULE)
        if rule is None:
            return
        talent_id = int(call_numbers(TALENT_BONUS)[0])
        talent = next((one for one in self.talents.as_list if one.id == talent_id), None)
        try:
            factor = level_formula(factor_reading(rule.expression, TALENT_BONUS), {TALENT_BONUS: BONUS})
            bonus = None if talent is None else LevelCurve.of(talent.detail.first)
            if talent is None or bonus is None:
                raise RuleRefused(f"talent {talent_id} has no first scaling")
        except RuleRefused as error:
            self.refused(DIVINITY_POINTS_RULES.name, error)
            return
        self.add(ONLY, Polytheism(talent=talent_id, name=talent.name, bonus=bonus, factor=factor))
