"""A rule written inline at a site, read as a rules fact reads a branch."""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.shapes.anchors import Anchor, Literal, Name
from idleonwikibot.facts.shapes.rules import SiteRule
from idleonwikibot.facts.shapes.site_rules import site_rules_fact

#: A screen that rolls a level where it draws a reward, beside the call its anchor names.
SOURCE = (b'var a={f:function(e){var s=0;this._G[1][s+3]=Math.floor(Math.max(1,(1+c.asNumber(this._G[7])/5'
          b'+c.randomFloat())*c.asNumber(this._G[8]))),0==s&&c.randomFloat()<m._customBlock_Holes("X_Opal",0,0)}};')
SITE: dict[str, tuple[Anchor, str]] = {"Level": (Literal("X_Opal"), "max(1, (1 + $_ / $_ + random.randomFloat()) * $_)")}


def test_a_site_rule_keeps_its_expression_reads_and_page_inputs() -> None:
    fact = site_rules_fact("t", SITE, "t", {"Level": {"wave": "this._G[7]", "roll": "random.randomFloat()"}}, place=())
    rule = fact.validate(fact.read(parse(SOURCE).root_node, SOURCE)).rules["Level"]
    assert rule.expression == "Math.floor(Math.max(1,(1+c.asNumber(this._G[7])/5+c.randomFloat())*c.asNumber(this._G[8])))"
    assert rule.page_inputs == {"roll": "random.randomFloat()", "wave": "this._G[7]"}
    assert "random.randomFloat()" in rule.reads.engine


def test_a_page_input_the_site_does_not_read_refuses() -> None:
    fact = site_rules_fact("t", SITE, "t", {"Level": {"wave": "this._G[9]"}}, place=())
    with pytest.raises(FactNotFound, match="no longer reads"):
        fact.read(parse(SOURCE).root_node, SOURCE)


#: A rule written out again where the game uses it, its locals named apart; and a function's parameter read bare.
TWICE = (b'var a={f:function(e){for(var l=e;;)0==l[0]&&(l[1]=5*c.asNumber(l[1]));"X_Twice";'
         b'for(var _=e;;)0==_[0]&&(_[1]=5*c.asNumber(_[1]))},g:function(e,t){return t*x._customBlock_TotalStats("D")}};')


def test_a_site_written_out_again_alike_is_one_rule() -> None:
    sites: dict[str, SiteRule] = {"Raised": SiteRule(Literal("X_Twice"), "5 * $_", alike=True)}
    fact = site_rules_fact("t", sites, "t", {"Raised": {"base": "l[1]"}}, place=())
    assert fact.validate(fact.read(parse(TWICE).root_node, TWICE)).rules["Raised"].expression == "5*c.asNumber(l[1])"


def test_sites_written_apart_are_refused_unless_alike() -> None:
    with pytest.raises(FactNotFound, match="occurs 2 times"):
        site_rules_fact("t", {"Raised": (Literal("X_Twice"), "5 * $_")}, "t", place=()).read(parse(TWICE).root_node, TWICE)


def test_a_bare_local_may_be_a_page_input() -> None:
    sites = {"Kill": (Name("_customBlock_TotalStats"), '$_ * TotalStats("D")')}
    fact = site_rules_fact("t", sites, "t", {"Kill": {"chance": "t"}}, place=())
    assert fact.validate(fact.read(parse(TWICE).root_node, TWICE)).rules["Kill"].page_inputs == {"chance": "t"}


def test_a_page_input_on_a_local_is_read_as_the_build_names_the_local() -> None:
    # The minifier names a site's locals afresh in each build: `d[1]` here is the `l[1]` declared.
    renamed = TWICE.replace(b"var l=e;;)0==l[0]&&(l[1]=5*c.asNumber(l[1]))", b"var d=e;;)0==d[0]&&(d[1]=5*c.asNumber(d[1]))")
    sites: dict[str, SiteRule] = {"Raised": SiteRule(Literal("X_Twice"), "5 * $_", alike=True)}
    fact = site_rules_fact("t", sites, "t", {"Raised": {"base": "l[1]"}}, place=())
    rule = fact.validate(fact.read(parse(renamed).root_node, renamed)).rules["Raised"]
    assert (rule.expression, rule.page_inputs) == ("5*c.asNumber(d[1])", {"base": "d[1]"})
