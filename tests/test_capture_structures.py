"""What the capture view knows around a click: classes, branches, captured code."""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.app.captured import (
    branch_at,
    class_names,
    qualified,
    shortened,
    summary,
)
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.shapes.offer import body_tree, hole_offers

#: The shape of the 1.22 bundle around ``Costs2TypeAnvilPA``, cut down: a class
#: named as the bundle names it, and a dispatch function with two branches.
SOURCE = (
    'var xb=function(){};z["scripts.DialogueDefinitions"]=xb,'
    'xb.__name__="scripts.DialogueDefinitions",xb.make=function(){return 1};'
    'x._customBlock_RunCodeOfType=function(e){'
    'if("YourClass"==e)return"BEGINNER";'
    'if("Costs2TypeAnvilPA"==e)return 5>a.engine.getGameAttribute("AnvilPAstats")[2]'
    '?"Grasslands1":15>a.engine.getGameAttribute("AnvilPAstats")[2]?"Grasslands2":"Grasslands3";'
    "return 0};"
)


def _function(raw: bytes) -> Node:
    tree = parse(raw)
    found = []
    stack = [tree.root_node]
    while stack:
        node = stack.pop()
        parent = node.parent
        if node.type == "function_expression" and parent is not None and b"_customBlock_" in raw[parent.start_byte : node.start_byte]:
            found.append(node)
        stack.extend(node.children)
    return found[0]


def test_two_functions_called_make_are_named_by_their_class() -> None:
    classes = class_names(SOURCE.encode())
    assert classes == {"xb": "scripts.DialogueDefinitions"}
    assert qualified("xb", "make", classes) == "scripts.DialogueDefinitions.make"
    assert qualified("S", "make", classes) == "make"


def test_a_click_inside_a_dispatch_branch_is_declared_on_that_branch() -> None:
    raw = SOURCE.encode()
    function = _function(raw)
    at = raw.index(b'"Grasslands2"')
    located = branch_at(function, "_customBlock_RunCodeOfType", raw, at, at + 13)
    assert located is not None
    assert (located.block, located.key) == ("RunCodeOfType", "Costs2TypeAnvilPA")
    assert raw[located.node.start_byte : located.node.end_byte].startswith(b"5>")


def test_a_function_that_is_no_dispatch_function_has_no_branch() -> None:
    raw = SOURCE.encode()
    function = _function(raw)
    at = raw.index(b'"Grasslands2"')
    assert branch_at(function, "make", raw, at, at + 13) is None


def test_a_chain_says_what_it_reads_as_the_game_names_it() -> None:
    reads = 'c.asNumber(a.engine.getGameAttribute("AnvilPAstats")[2])'
    record = {
        "reads": reads,
        "steps": [{"below": 5.0, "value": "Grasslands1"}, {"below": None, "value": "Grasslands3"}],
    }
    assert shortened(reads) == "AnvilPAstats[2]"
    assert summary("chain", record, []) == "Threshold chain: 2 steps, AnvilPAstats[2] to text"
    assert summary("pieces", {}, ["a", "b", "c"]) == "Pieces: 3 patterns"


def test_a_piece_with_no_number_holds_its_strings() -> None:
    # `"YourClass" == e`: no number to read, so the string is the value.
    raw = SOURCE.encode()
    tree = body_tree(_function(raw), raw)
    test = next(
        one for one in tree.walk()
        if one.kind == "binary" and any(child.value == "YourClass" for child in one.children)
    )
    assert [(one.value, one.hole) for one in hole_offers([test])] == [("YourClass", True)]


def test_a_string_that_is_the_whole_piece_stays_written() -> None:
    # As a hole it would leave a pattern of nothing but the hole, which reads nothing.
    raw = SOURCE.encode()
    tree = body_tree(_function(raw), raw)
    strings = [one for one in tree.walk() if one.kind == "str" and str(one.value).startswith("Grasslands")]
    assert [one.hole for one in hole_offers(strings)] == [False, False, False]
    assert summary("chain", None, ["x"]) == "Threshold chain"
