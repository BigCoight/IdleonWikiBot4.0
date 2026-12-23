"""A rule run on a trial account: what nothing answers is taken at rest and named, one input moves, and a bonus is
flagged where its effect stops, steps or is another figure than its text's."""

from __future__ import annotations

import pytest

from idleonwikibot.core.bonuses.formulas import Formulas
from idleonwikibot.core.bonuses.level_sweep import (
    EFFECT_DIFFERS,
    JUMPS,
    STOPS,
    LevelSweep,
    Sweeper,
    levels_of,
    table,
)
from idleonwikibot.core.bonuses.terms import Term
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.environment_values import GameValue, Path
from idleonwikibot.core.logic.rule_environment import Build, Environment, run_branch
from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.core.logic.run_trial import DRAW, run_trial
from idleonwikibot.core.logic.trial_account import GivenCall, Trial
from idleonwikibot.facts._core.rules import RuleBranch
from idleonwikibot.facts.plumbing.bonus_index.stat_formulas import StatRule
from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models.plumbing.bonus_index.bonus_entry import BonusEntry
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import BonusKey

SAVE = 'c.asNumber(a.engine.getGameAttribute("Shop")[2]['


def _section(name: str) -> Json:
    raise RuleRefused(f"the build holds no section {name}")


def _environment(**rules: RuleBranch) -> Environment:
    return Environment(Build(_section, scratch=frozenset({"DNSM"})), calls={name.replace("__", "."): one for name, one in rules.items()})


def _rule(expression: str, *statements: str, inputs: tuple[str, ...] = ()) -> RuleBranch:
    return RuleBranch(inputs=[*inputs], statements=[*statements], expression=expression)


def test_what_nothing_answers_reads_the_rest_and_is_named() -> None:
    rule = _rule('a.engine.getGameAttribute("DNSM").h.AlchBubbles.h.Y12+m._customBlock_Gone("Bonus",3)')
    trial = Trial(rest=2)
    assert run_trial(rule, "", (), _environment(), trial, {}) == 4
    assert [*trial.assumed] == ["DNSM.AlchBubbles.Y12", "Gone('Bonus', 3)"]


def test_a_set_slot_and_a_given_call_are_read_through_a_local() -> None:
    rule = _rule("t.h.Y12+m._customBlock_Gone(1,3,0)", 't=a.engine.getGameAttribute("DNSM").h.AlchBubbles;')
    trial = Trial(calls=(GivenCall("Gone", (None, 3), 5),))
    assert run_trial(rule, "", (), _environment(), trial, {("DNSM", ("AlchBubbles", "Y12")): 7}) == 12
    assert not trial.assumed


@pytest.mark.parametrize(("statements", "result"), [
    ((f"for(i=0,s=0;9>s;){{if(s++,4==s)break;i+={SAVE}s])}}",), 6),
    (('var r=new l;', 'r.h.one=3,r.h.two=4,delete r.h.one,i=0;', 'for(var u=Object.keys(r.h),g=0;g<u.length;)i+=r.h[u[g++]];'), 4),
    (('t=a.engine,i=0;', 't.gameAttributes.h.Held=8;', 'i=a.engine.getGameAttribute("Held");'), 8),
])
def test_loops_maps_and_the_engine_kept_in_a_local_are_run(statements: tuple[str, ...], result: float) -> None:
    slots: dict[tuple[str, Path], GameValue] = {("Shop", (2, at)): 2 for at in range(1, 9)}
    assert run_trial(_rule("i", *statements), "", (), _environment(), Trial(), slots) == result


def test_a_return_among_a_rule_s_statements_ends_it() -> None:
    rule = _rule("99", "if(1==t)return 5;", inputs=("t",))
    assert [run_branch(rule, [at], _environment()) for at in (0, 1)] == [99, 5]


def test_a_run_leaves_nothing_for_the_next() -> None:
    rule = _rule("i", 'a.engine.getGameAttribute("Shop")[2][5]=1+c.asNumber(a.engine.getGameAttribute("Shop")[2][5]),i=c.asNumber(a.engine.getGameAttribute("Shop")[2][5]);')
    trial = Trial()
    assert [run_trial(rule, "", (), _environment(), trial, {}) for _ in range(2)] == [1, 1]


def test_a_draw_falls_where_the_trial_puts_it() -> None:
    rule = _rule("c.randomInt(1,4)")
    assert [run_trial(rule, "", (), _environment(), Trial(draw=at), {}) for at in (0, 0.5, 1)] == [1, 3, 4]
    trial = Trial()
    run_trial(rule, "", (), _environment(), trial, {})
    assert DRAW in trial.assumed


def _swept(stat: str, text: str = "+{% Speed", fixed: float | None = None, row: dict[str, Json] | None = None) -> LevelSweep:
    rules = {"Shop.Bonus": f"2*{SAVE}0|t])", "Speed.Speed": stat}
    formulas = Formulas({name: StatRule(inputs=["t", "i"] if name == "Shop.Bonus" else [], statements=[], expression=code)
                         for name, code in rules.items()})
    entry = BonusEntry.given(BonusKey("ShopRepo", "4", None, text), BonusFace(text=text, fixed=fixed))
    sweeper = Sweeper(formulas, _environment().with_calls(formulas.calls()))
    return sweeper.sweep(entry, [Term("call", "Shop", ("Bonus", 4, 0))], ["Speed.Speed"], row if row is not None else {"maxLevel": 10})


BONUS = 'm._customBlock_Shop("Bonus",4,0)'


@pytest.mark.parametrize(("stat", "flagged"), [
    (f"1+{BONUS}/100", []),
    (f"1+Math.min(12,{BONUS})/100", [STOPS, EFFECT_DIFFERS]),
    (f"10*Math.floor(1+{BONUS}/10)", [JUMPS, EFFECT_DIFFERS]),
    (f"1+{BONUS}/200", [EFFECT_DIFFERS]),
    ("7", []),
])
def test_a_cap_a_step_and_another_figure_are_flagged(stat: str, flagged: list[str]) -> None:
    found = _swept(stat)
    assert found.values == [2 * level for level in range(1, 11)]
    assert [kind for kind in (STOPS, JUMPS, EFFECT_DIFFERS) if any(kind in one for one in found.flags)] == flagged


def test_a_stat_that_never_moves_is_said_so() -> None:
    assert "no effect seen: Speed.Speed" in table(_swept("7"))


def test_tiers_are_run_as_their_texts_word_them() -> None:
    row: dict[str, Json] = {"bonus": "+1% Speed", "second": "The bonus is doubled!", "third": "The bonus is tripled!"}
    found = _swept(f"1+Math.min(2,{SAVE}4])/100".replace("])/", "]))/"), "+1% Speed", row=row)
    assert found.levels == [1, 2, 3] and found.stated == [1, 2, 3]


def test_a_long_range_is_sampled_to_its_end() -> None:
    levels = levels_of({"maxLevel": 5000}, 0)
    assert levels[0] == 1 and levels[-1] == 5000 and len(levels) < 20
