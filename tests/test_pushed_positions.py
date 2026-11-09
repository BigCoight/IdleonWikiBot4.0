"""Which push fills a scratch-list index, where pushes sit in a branch's arms."""

from __future__ import annotations

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.pushed import pushed_at

#: A behaviour pushing one of two values by a ternary, then one more.
BUNDLE = (
    b'z["scripts.ActorEvents_3"]=pa,pa.__name__="scripts.ActorEvents_3",pa.prototype=E(ta.prototype,{'
    b'init:function(){this._GenINFO=[],1==u.x?this._GenINFO.push("wide"):this._GenINFO.push("narrow"),'
    b'this._GenINFO.push("!@#")}});'
)


def test_the_two_arms_of_a_pushing_ternary_are_one_place() -> None:
    tree = parse(BUNDLE)
    assert pushed_at(tree.root_node, BUNDLE, 1) == "!@#"
    assert pushed_at(tree.root_node, BUNDLE, 0) == "wide"
