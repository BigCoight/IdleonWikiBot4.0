"""Which skills each Skill EXP multiplier reaches, read from the skills' own EXP rules."""

from __future__ import annotations

from idleonwikibot.core.bonuses.formulas import Formulas
from idleonwikibot.core.bonuses.skill_exp import named_rules, rules_followed
from idleonwikibot.core.bonuses.terms import Term
from idleonwikibot.facts.general.skills.skill_exp_grants import SKILL_EXP_GRANTS
from idleonwikibot.facts.plumbing.bonus_index.stat_formulas import STAT_FORMULAS
from idleonwikibot.models._core.types import DisplayText
from idleonwikibot.models.general.skills.skill_exp import (
    SkillExpGrants,
    SkillExpMultiplier,
)
from idleonwikibot.models.overrides.names.skill_exp_rules import SkillExpRulesFile
from idleonwikibot.repos._core.base import AnyRepository, Repository
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.cards.card_sets.card_set_bonus_repo import CardSetBonusRepo
from idleonwikibot.repos.cards.card_sets.card_set_repo import CardSetRepo
from idleonwikibot.repos.general.skills.skill_repo import SkillRepo
from idleonwikibot.repos.world_7.legend_talents.legend_talent_repo import LegendTalentRepo

#: The rule multiplying a skill's EXP by every bonus to all skills, and the block giving a skill's
#: EXP rule by the skill's number.
MULTIPLIER, BY_NUMBER = "SkillStats.AllSkillxpMULTI", "ExpMulti"


def skill_rules(formulas: Formulas, read: SkillExpGrants) -> dict[int, set[str]]:
    """Each skill's EXP rules, by its number: those its grants name, ``ExpMulti``'s, and the declared ones."""
    rules: dict[int, set[str]] = {one.number: {one.rule} for one in override_file(SkillExpRulesFile).skill}
    for grant in read.grants:
        rules.setdefault(grant.skill, set()).update(named_rules(formulas, [grant.exp]))
    for rule in formulas.block(BY_NUMBER):
        number = rule.partition(".")[2]
        if number.isdigit() and int(number):
            rules.setdefault(int(number), set()).add(rule)
    return rules


class SkillExpMultiplierRepo(Repository[SkillExpMultiplier]):
    """A row for each Legend Talent and card set the Skill EXP multiplier reads, keyed
    ``<repository>:<key>``: the skills it reaches and the ones it does not. A skill whose grant multiplies
    by its rule only up to 1 is not reached: the rule is never less."""

    place = Place("Skills", plumbing=True)

    skills: SkillRepo
    talents: LegendTalentRepo
    set_bonuses: CardSetBonusRepo
    card_sets: CardSetRepo

    def build(self) -> None:
        record, read = self.fact(STAT_FORMULAS), self.fact(SKILL_EXP_GRANTS)
        if record is None or read is None:
            return
        formulas = Formulas.from_record(record)
        if MULTIPLIER not in formulas.rules:
            return
        rules = skill_rules(formulas, read)
        self._check(formulas, rules)
        reached = {skill for skill, held in rules.items() if MULTIPLIER in rules_followed(formulas, held)}
        shown = {one.skill for one in read.held if one.most <= 1} & reached
        skills = [(skill.index + 1, str(skill.name)) for _key, skill in self.skills.items()]
        for term in formulas.terms(MULTIPLIER):
            found = self._row(term)
            if found is None:
                continue
            repository, name, text = found
            self.add(f"{repository}:{name}", SkillExpMultiplier(
                repository=repository, row=name, name=name, text=text,
                reached=[one for number, one in skills if number in reached - shown],
                missed=[one for number, one in skills if number not in reached - shown],
                shown_only=[one for number, one in skills if number in shown]))

    def multiplier(self, repository: type[AnyRepository], key: str) -> SkillExpMultiplier | None:
        """The multiplier that is ``repository``'s row ``key``; None where that row multiplies no skill's EXP."""
        return self.by_key.get(f"{repository.__name__}:{key}")

    def _check(self, formulas: Formulas, rules: dict[int, set[str]]) -> None:
        """A declared rule the build lacks, or a rule reading the multiplier that no skill's EXP comes from."""
        for one in override_file(SkillExpRulesFile).skill:
            if one.rule not in formulas.rules:
                self.version.problem(f"skill_exp_rules: skill {one.number}'s rule {one.rule} is not in this build")
        followed = rules_followed(formulas, {rule for held in rules.values() for rule in held})
        for rule in formulas.rules:
            if rule not in followed and any(formulas.reference(term) == MULTIPLIER for term in formulas.terms(rule)):
                self.version.problem(f"skill_exp_rules: {rule} reads the Skill EXP multiplier and is no skill's")

    def _row(self, term: Term) -> tuple[str, str, DisplayText] | None:
        """The Legend Talent or card set a term reads, by its repository, its key and its text; None for any other."""
        for at, talent in enumerate(self.talents.as_list):
            if (term.name, *term.args[:2]) == ("Thingies", "LegendPTS_bonus", at):
                return LegendTalentRepo.__name__, str(talent.name), talent.description
        for key, bonus in self.set_bonuses.items():
            if (term.name, *term.args[1:2]) == ("CardSetBonuses", key):
                # The game keeps the equipped set by its bonus's text, and both lists hold it.
                return next(((CardSetRepo.__name__, name, one.bonus) for name, one in self.card_sets.items()
                             if str(one.bonus) == str(bonus.bonus)), None)
        return None
