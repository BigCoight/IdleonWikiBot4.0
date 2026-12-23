"""What the Celestial Skulls give, a card set's tiers, and the skills a Skill EXP multiplier reaches."""

from __future__ import annotations

import math

import pytest
from conftest import MakesBuild

from idleonwikibot.core.bonuses.formulas import Formulas
from idleonwikibot.core.bonuses.skill_exp import rules_followed
from idleonwikibot.core.extract.facts import Fact, pointed
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.rule_pricing import written_formula
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.cards.card_set_tiers import CARD_SET_TIERS
from idleonwikibot.facts.general.skills.skill_exp_grants import SKILL_EXP_GRANTS
from idleonwikibot.facts.plumbing.bonus_index.stat_formulas import (
    StatFormulasRecord,
    StatRule,
)
from idleonwikibot.facts.world_4.rift.celestial_skull_bonuses import (
    CELESTIAL_SKULL_BONUS_RULES,
    CELESTIAL_SKULL_BONUSES,
    MULTIKILL,
    MULTIKILL_TIER_RULES,
    MULTIPLIER,
)
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.rule_runs import environment
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.general.skills.skill_exp_multiplier_repo import (
    MULTIPLIER as SKILL_EXP,
)
from idleonwikibot.repos.general.skills.skill_exp_multiplier_repo import (
    skill_rules,
)
from idleonwikibot.repos.world_4.rift.celestial_skull_bonus_repo import (
    CelestialSkullBonusRepo,
)

#: The save slot counting the skulls claimed.
SLOT: tuple[str, tuple[int | str, ...]] = ("OptionsListAccount", (670,))
SKULLS = 'c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[670])'
STUFF2 = (
    'm._customBlock_Stuff2=function(e,i,n){return"CelestialSkullBonus"==e?0==i?Math.max(1,1+5*' + SKULLS
    + '/100):1==i?Math.max(1,1+(' + SKULLS + '-19)/100):2==i?Math.max(1,1+3*(' + SKULLS + '-39)/100):1:0};'
)
OVERKILL = (
    'q._customBlock_RunCodeOfTypeXforThingY=function(e,t){return"MaxOverkillTierz"==e?Math.round(49+' + SKULLS + '):0};'
)
CARDS = (
    'function f(){this._G[113].push(Math.floor(c.asNumber(this._L[1])*(Math.min(Math.round(5+m._customBlock_Spelunk('
    '"6starCards",0,0)),Math.floor(c.asNumber(this._L[0])/Math.max(c.asNumber(this._L[1]),1)))+1)))}'
)
GRANTS = (
    'function g(){v._customBlock_giveEXP(13,m._customBlock_Sailing("CaptainEXPgain",i,0)*Math.min(1,'
    'm._customBlock_Sailing("SailingExpMulti",0,0))),v._customBlock_giveEXP(15,this._DN1*'
    'w._customBlock_SkillStats("AllSkillxpMULTI")),v._customBlock_giveEXP(0,3)}'
)


def read[R: Model](fact: Fact[R], code: str) -> object:
    source = code.encode()
    record = fact.read(pointed(parse(source), source, fact.at, None), source)
    fact.validate(record)
    return record


def value(formula: str, skulls: int) -> float:
    """The page's formula worked out at ``skulls``."""
    def jsround(number: float) -> int:
        return math.floor(number + 0.5)

    scope: dict[str, object] = {"max": max, "jsround": jsround, "skullsClaimed": skulls}
    exec(f"found = {formula}", scope)
    found = scope["found"]
    assert isinstance(found, int | float)
    return found


def skull_build(tmp_build: MakesBuild) -> Version:
    code = STUFF2 + OVERKILL
    return tmp_build(_customblocks={
        CELESTIAL_SKULL_BONUSES.name: read(CELESTIAL_SKULL_BONUSES, code),
        CELESTIAL_SKULL_BONUS_RULES.name: read(CELESTIAL_SKULL_BONUS_RULES, code),
        MULTIKILL_TIER_RULES.name: read(MULTIKILL_TIER_RULES, code),
    })


def test_each_skull_bonus_starts_at_its_skull(tmp_build: MakesBuild) -> None:
    build = skull_build(tmp_build)
    rows = Loader.for_version(build).get(CelestialSkullBonusRepo).as_list
    assert [(one.bonus, one.starts_at, one.per_skull, one.percent) for one in rows] == [
        ("0", 1, 5, True), ("1", 20, 1, True), ("2", 40, 3, True), ("multikill", 1, 1, False)]


def test_the_calculator_agrees_with_the_rules_at_each_threshold(tmp_build: MakesBuild) -> None:
    build = skull_build(tmp_build)
    source = Source.for_version(build)
    repository = Loader.for_version(build).get(CelestialSkullBonusRepo)
    rows = repository.as_list
    formulas = [written_formula(one.formula, source) for one in rows]
    given = {skulls: [round(value(one, skulls), 4) for one in formulas] for skulls in (0, 1, 19, 20, 39, 40, 104)}
    assert given == {
        0: [1, 1, 1, 49], 1: [1.05, 1, 1, 50], 19: [1.95, 1, 1, 68], 20: [2, 1.01, 1, 69],
        39: [2.95, 1.2, 1, 88], 40: [3, 1.21, 1.03, 89], 104: [6.2, 1.85, 2.95, 153]}
    multiplier = repository.rule(CELESTIAL_SKULL_BONUS_RULES, MULTIPLIER)
    tiers = repository.rule(MULTIKILL_TIER_RULES, MULTIKILL)
    assert multiplier is not None and tiers is not None
    for skulls, page in given.items():
        built = environment(repository).with_slots({SLOT: skulls})
        run = [*(multiplier.number(built, {"i": at}) for at in range(3)), tiers.number(built, {})]
        assert [round(one, 4) for one in run] == page
    # Each row's own words give the same: its first skull is the first to raise it, by what each skull adds.
    for one, formula in zip(rows, formulas, strict=True):
        step = one.per_skull / 100 if one.percent else one.per_skull
        assert value(formula, one.starts_at - 1) == value(formula, 0)
        assert value(formula, one.starts_at) - value(formula, 0) == pytest.approx(step)


def test_a_set_reaches_seven_tiers_with_six_star_cards() -> None:
    record = read(CARD_SET_TIERS, CARDS)
    assert record == {"held": 5, "next": 1}
    assert CARD_SET_TIERS.validate({"held": 5, "next": 1}).most == 7


def formulas_of(**blocks: dict[str, str]) -> Formulas:
    held = {block: {key: StatRule(inputs=[], statements=[], expression=code) for key, code in rules.items()}
            for block, rules in blocks.items()}
    return Formulas.from_record(StatFormulasRecord(blocks=held, refused=dict[str, str]()))


def test_a_multiplier_reaches_the_skills_whose_rules_read_it() -> None:
    shared = 'w._customBlock_SkillStats("AllSkillxpMULTI")'
    formulas = formulas_of(
        SkillStats={"AllSkillxpMULTI": "2", "MiningEXPmulti": f"{shared}*3", "SmithingEXPmulti": "3"},
        ExpMulti={"1": 'w._customBlock_SkillStats("MiningEXPmulti")', "2": 'w._customBlock_SkillStats("SmithingEXPmulti")'},
        Sailing={"SailingExpMulti": shared}, Ninja={"xp": shared},
    )
    grants = SKILL_EXP_GRANTS.validate(SKILL_EXP_GRANTS.read(parse(GRANTS.encode()).root_node, GRANTS.encode()))
    # Combat is no skill; Sailing's grant takes its rule only up to 1.
    assert [one.skill for one in grants.grants] == [13, 15]
    assert [(one.skill, one.most) for one in grants.held] == [(13, 1)]
    rules = skill_rules(formulas, grants)
    reached = {skill for skill, held in rules.items() if SKILL_EXP in rules_followed(formulas, held)}
    # Mining by ExpMulti, Sailing and Gaming by their grants, Sneaking by the declared rule; not Smithing.
    assert reached == {1, 13, 15, 17}
