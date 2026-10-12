"""How the Justice monument picks its next case, and the tests guarding code (``core.extract.guards``).

The guard walk is checked on a snippet; the Justice rules on build 1.22, the
picker being one hand-written handler.
"""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.guards import guards
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.caverns.monuments import (
    justice_case_rows,
    justice_change_rows,
)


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


def test_each_case_carries_how_it_is_picked(extracted: Callable[[str], Version]) -> None:
    rows = {row["case"]: row for row in justice_case_rows(Source.for_version(extracted("1.22")))}
    assert rows[25]["appears"] == [{"when": [{"every": 5, "at": 0}, {"stat": "h", "op": ">", "value": 2},
                                             {"chance": ".4*h/(h+20)"}]}]
    assert {"mark": "TimmyRejections", "op": ">=", "value": 3} in rows[13]["appears"][0]["when"]
    assert rows[59]["redrawn"] == [[{"mark": "ScareLegal", "held": False}]]
    assert rows[60]["changes"] == [{"stat": "c", "value": "Math.round(c+Math.abs(6*approve_c))",
                                    "when": [{"verdict": 0}, {"chance": "1/3"}]}]


def test_a_speaker_s_arrival_changes_the_currencies(extracted: Callable[[str], Version]) -> None:
    rows = justice_change_rows(Source.for_version(extracted("1.22")))
    hand = [row for row in rows if {"npc": 1} in row["when"] and {"mark": "HandLaw", "held": True} in row["when"]]
    assert sorted((row["stat"], row["value"]) for row in hand) == [("c", "Math.ceil(c+4)"), ("h", "Math.ceil(h+-2)")]
