"""Literal data written into code: which shapes are listed, and which are not.

Every snippet is cut from the 1.22 bundle, shortened only where a run of arms
or items repeats.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.coverage.structures import Structure, find_structures
from idleonwikibot.core.extract.locate import parse


def _found(code: str, handler: bool = False, rule: bool = False) -> tuple[list[Structure], bytes]:
    source = code.encode("utf-8")
    body: Node = parse(source).root_node
    return find_structures(body, source, handler=handler, rule=rule), source


def test_a_threshold_chain_is_one_entry_with_two_literals_per_arm() -> None:
    # `RunCodeOfType.Costs2TypeAnvilPA`, the first four of its arms. The arms
    # after the first are the same chain, and listing them again would put one
    # table on the page four times.
    found, _ = _found(
        'function f(){return 5>c.asNumber(a.engine.getGameAttribute("AnvilPAstats")[2])?"Grasslands1"'
        ':15>c.asNumber(a.engine.getGameAttribute("AnvilPAstats")[2])?"Grasslands2"'
        ':25>c.asNumber(a.engine.getGameAttribute("AnvilPAstats")[2])?"Grasslands3"'
        ':40>c.asNumber(a.engine.getGameAttribute("AnvilPAstats")[2])?"Jungle1":"Jungle3"}'
    )
    assert [(one.kind, one.literals) for one in found] == [("chain", 8)]


def test_two_arms_are_a_decision_not_a_table() -> None:
    found, _ = _found('function f(){return 0==t?"A":1==t?"B":"C"}')
    assert found == []


def test_an_if_chain_reads_the_same_as_a_ternary_one() -> None:
    # `ActorEvents_670._event_Events`, written as statements.
    found, _ = _found(
        "function f(){if(6==i._GenINFO[212][n])i._DN4=5;"
        "else if(7==i._GenINFO[212][n])i._DN4=3;"
        "else if(8==i._GenINFO[212][n])i._DN4=2}"
    )
    assert [(one.kind, one.literals) for one in found] == [("chain", 6)]


def test_an_array_of_literals_is_listed_and_one_holding_a_name_is_not() -> None:
    found, _ = _found('function f(){var a=["Fire","Wind","Grass","Ice"];var b=["Fire",x,"Grass","Ice"]}')
    assert [(one.kind, one.literals) for one in found] == [("array", 4)]


def test_a_packed_string_counts_its_numbers() -> None:
    found, _ = _found('function f(){return "0 1 5 10 25 100 150 250 500".split(" ")}')
    assert [(one.kind, one.literals) for one in found] == [("packed", 9)]


def test_screen_positions_in_a_handler_are_set_aside_and_kept_in_a_rule() -> None:
    # `ActorEvents_623.init`: x, y pairs for a screen's buttons.
    code = 'function f(){return "110,13,181,75,74,69,-8,55,222,47,147,34".split(",")}'
    handler, _ = _found(code, handler=True)
    rule, _ = _found(code)
    assert [one.positions for one in handler] == [True]
    assert [one.positions for one in rule] == [False]


def test_a_small_id_list_in_a_handler_is_not_positions() -> None:
    # Odd length, and nothing reaches 100: item numbers, not a screen.
    found, _ = _found('function f(){return "87 88 90 91 93 95 97".split(" ")}', handler=True)
    assert [one.positions for one in found] == [False]


def test_a_rule_answering_one_literal_is_a_constant() -> None:
    source = b"function f(){return 999999999}"
    function = parse(source).root_node.named_children[0]
    statement = function.child_by_field_name("body").named_children[0]  # type: ignore[union-attr]
    found = find_structures(statement, source, handler=False, rule=True)
    assert [(one.kind, one.literals) for one in found] == [("constant", 1)]


def test_a_run_of_strings_is_one_entry_spanning_its_statements() -> None:
    found, source = _found(
        'function f(){a.push("Ringing_the_Bell");a.push("Pinging_the_Bell");'
        'a.push("Cleaning_the_Bell");a.push("Renewing_the_Bell");g()}'
    )
    assert [(one.kind, one.literals) for one in found] == [("run", 4)]
    text = source[found[0].start : found[0].end].decode()
    assert text.startswith('a.push("Ringing') and text.endswith('Renewing_the_Bell");')
