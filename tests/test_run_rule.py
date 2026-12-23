"""Running a rule the game wrote, over terms a caller binds."""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.arithmetic import whole
from idleonwikibot.core.extract.evaluated import Evaluated
from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.core.logic.run_rule import parsed_expression as parsed
from idleonwikibot.core.logic.term_names import term_name


def name_of(expression: str) -> str | None:
    _tree, node = parsed(expression)
    return term_name(node)


def test_terms_are_named_without_the_minifiers_receivers() -> None:
    # The receiver is renamed on every build: `m.` in one, `x.` in the next. A
    # name that kept it would unbind every rule after a patch.
    assert name_of("m._customBlock_Companions(162)") == "Companions(162)"
    assert name_of('x._customBlock_Companions(162)') == "Companions(162)"
    assert name_of('a.engine.getGameAttribute("Dream")[11]') == "Dream[11]"
    assert name_of('c.asNumber(a.engine.getGameAttribute("DNSM").h.DreamDN1)') == "DNSM.h.DreamDN1"
    assert name_of('u.getServerVarLoad("DivCostAfter3")') == "server.DivCostAfter3"
    assert name_of("c.randomFloat()") == "random.randomFloat()"
    assert name_of("this._GenINFO[44]") == "this._GenINFO[44]"


def test_a_rule_runs_with_its_inputs_by_position() -> None:
    # The Seashell's rule as 1.22 writes it; rank 39 is the wiki's last row.
    rule = "0>=t?0:(15*t+Math.pow(5*t,1.2))*Math.pow(1.25,t)-17"
    assert run_rule(rule, ("t", "i"), (39, 0)) == pytest.approx(6890064.4003)


def test_a_bound_term_is_read_by_its_name() -> None:
    rule = '(120+40*c.asNumber(a.engine.getGameAttribute("DNSM").h.DreamDN1))*Math.pow(1.02,c.asNumber(a.engine.getGameAttribute("DNSM").h.DreamDN1))'
    assert run_rule(rule, bindings={"DNSM": {"h": {"DreamDN1": 1}}}) == pytest.approx(163.2)


def test_an_unbound_term_is_refused_not_read_as_zero() -> None:
    # A block with a new account's value (`Companions`) reads as that value and is
    # recorded; one with none is refused under its own name.
    with pytest.raises(RuleRefused, match="NoSuchBlock"):
        run_rule("1+m._customBlock_NoSuchBlock(35)")


def test_a_block_answers_every_call_when_bound_as_a_family() -> None:
    rule = 'm._customBlock_Divinity("OfferingOdds",t,0)*100'
    odds = {0: 0.01, 1: 0.05}

    def divinity(*arguments: Evaluated) -> Evaluated:
        return odds[whole(arguments[1])]

    got = run_rule(rule, ("t",), (1,), {"Divinity(...)": divinity})
    assert got == pytest.approx(5)


def test_a_guarded_assignment_runs_only_when_its_guard_holds() -> None:
    # `2<n&&(s=...)` is how Divinity applies its server factor past the second
    # divine. Evaluating the right side regardless applies it to every row.
    rule = "(s=100,2<n&&(s=s/2),s)"
    assert run_rule(rule, ("n",), (0,)) == 100
    assert run_rule(rule, ("n",), (3,)) == 50


def test_math_round_is_javascripts_half_up() -> None:
    assert run_rule("Math.round(2.5)") == 3
    assert run_rule("Math.round(-2.5)") == -2


def test_statements_run_before_the_expression_when_asked() -> None:
    statements = ('var i=a.engine.getGameAttribute("DummyNumbersStatManager"),n=c.randomFloat();',)
    got = run_rule(
        "i.h.ItemDropFloat=n,n*2",
        bindings={"random.randomFloat()": 0.25, "DummyNumbersStatManager": {"h": {}}},
        statements=statements,
    )
    assert got == 0.5


def test_a_keyed_map_lookup_runs_against_the_map_as_bound() -> None:
    # The game tests a key of its keyed maps with JavaScript's own
    # hasOwnProperty; the lookup is run, so a caller never restates which
    # keys a map holds.
    rule = 's=a.engine.getGameAttribute("CustomMaps").h.RG_KillReq,Object.prototype.hasOwnProperty.call(s.h,""+t)?1:0'
    bound = {"CustomMaps": {"h": {"RG_KillReq": {"h": {"6": 8000}}}}}
    assert run_rule(rule, ("t",), (6,), bound) == 1
    assert run_rule(rule, ("t",), (7,), bound) == 0


def test_a_keyed_map_lookup_refuses_what_is_not_a_map() -> None:
    with pytest.raises(RuleRefused):
        run_rule("Object.prototype.hasOwnProperty.call(t,1)", ("t",), (5,))


def test_trigonometry_takes_radians_as_javascript_does() -> None:
    assert run_rule("Math.cos(0)+Math.sin(0)") == pytest.approx(1)
    assert run_rule("Math.sin(.01745329251994278*90)") == pytest.approx(1)


def test_a_statement_runs_only_where_its_if_holds() -> None:
    statements = ('if(a.engine.getGameAttribute("DNSM").h.Cost=1,0!=t){a.engine.getGameAttribute("DNSM").h.Cost=t}',)
    rule = 'c.asNumber(a.engine.getGameAttribute("DNSM").h.Cost)*2'
    assert run_rule(rule, ("t",), (0,), {"DNSM": {"h": {}}}, statements) == 2
    assert run_rule(rule, ("t",), (5,), {"DNSM": {"h": {}}}, statements) == 10


def test_a_power_past_the_largest_number_is_infinity() -> None:
    assert run_rule("Math.pow(10,t)", ("t",), (400,)) == float("inf")
