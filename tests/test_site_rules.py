"""A rule written inline at a site, read as a rules fact reads a branch."""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.shapes.anchors import Anchor, Literal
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
