"""The tests guarding code (``core.extract.guards``), which the Justice monument's picker is read through,
checked on a snippet. How the picker treats each case is checked on the Caverns page (``test_wiki_caverns``)."""

from __future__ import annotations

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.guards import guards
from idleonwikibot.core.extract.locate import parse


def test_the_tests_on_the_way_to_a_node() -> None:
    source = b"function f(){if((x=1,a>1)&&b){c||(d?e:g=2)}else{h=3}}"
    root = parse(source).root_node
    stack, found = [root], {}
    while stack:
        node = stack.pop()
        if node.type == "assignment_expression":
            found[text_of(node, source)] = [(one.text, one.negated) for one in guards(node, source)]
        stack.extend(node.children)
    assert found["g=2"] == [("d", True), ("c", True), ("a>1", False), ("b", False)]
    assert found["h=3"] == [("(x=1,a>1)&&b", True)]
