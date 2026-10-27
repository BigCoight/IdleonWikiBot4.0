"""Tests for the JavaScript data-subset evaluator.

Each test is a literal string of JavaScript, so they document the subset as much as
they check it. Every shape here was taken from a real section of the game bundle.
"""

from __future__ import annotations

import pytest
from tree_sitter import Node

from idleonwikibot.core.extract.errors import UnknownIdentifier, UnsupportedConstruct
from idleonwikibot.core.extract.evaluate import Evaluator
from idleonwikibot.core.extract.evaluate_values import parse_number, unescape
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.shims import registry_collectors
from idleonwikibot.core.extract.values import HaxeMap, to_json


def evaluate(source: str) -> object:
    """Evaluate a JavaScript expression."""
    tree = parse(f"x = {source};".encode())
    node = _first(tree.root_node, "assignment_expression")
    assert node is not None
    right = node.child_by_field_name("right")
    assert right is not None
    return Evaluator().evaluate(right)


def run_body(source: str, **kwargs: object) -> object:
    """Run a function body and return its result, as the extractor does."""
    tree = parse(f"m.f = function () {{{source}}};".encode())
    node = _first(tree.root_node, "function_expression")
    assert node is not None
    body = node.child_by_field_name("body")
    assert body is not None
    return Evaluator(**kwargs).run_body(body)  # type: ignore[arg-type]


def _first(node: Node, node_type: str) -> Node | None:
    stack = [node]
    while stack:
        current = stack.pop()
        if current.type == node_type:
            return current
        stack.extend(reversed(current.children))
    return None


class TestLiterals:
    def test_nested_arrays(self) -> None:
        assert evaluate('[["a", 1], ["b", 2]]') == [["a", 1], ["b", 2]]

    def test_object(self) -> None:
        assert evaluate('{ Name: "Fire_Forge", MonsterHPTotal: 420 }') == {
            "Name": "Fire_Forge",
            "MonsterHPTotal": 420,
        }

    def test_quoted_and_numeric_keys(self) -> None:
        assert evaluate('{ "1": "a", 2: "b" }') == {"1": "a", "2": "b"}

    @pytest.mark.parametrize(
        ("source", "expected"),
        [
            ("1e3", 1000.0),
            ("2e5", 200000.0),
            ("0.008", 0.008),
            (".25", 0.25),
            ("-5", -5),
            ("0x1f", 31),
            ("86400", 86400),
        ],
    )
    def test_numbers(self, source: str, expected: float) -> None:
        assert evaluate(source) == expected

    def test_closure_booleans(self) -> None:
        # The Closure compiler emits !0 for true and !1 for false.
        assert evaluate("!0") is True
        assert evaluate("!1") is False

    def test_escapes(self) -> None:
        assert evaluate(r'"a\"b\nc"') == 'a"b\nc'
        assert evaluate(r'"A"') == "A"


class TestSplit:
    """The single most common shape in the bundle."""

    def test_space_separated(self) -> None:
        assert evaluate('"Quick_Ref_Access 500 1 0".split(" ")') == [
            "Quick_Ref_Access",
            "500",
            "1",
            "0",
        ]

    def test_semicolon_separated(self) -> None:
        assert evaluate('"a;b;c".split(";")') == ["a", "b", "c"]

    def test_empty_separator_splits_characters(self) -> None:
        # JavaScript splits into characters; Python would raise.
        assert evaluate('"abc".split("")') == ["a", "b", "c"]

    def test_array_of_splits(self) -> None:
        assert evaluate('["a b".split(" "), "c d".split(" ")]') == [
            ["a", "b"],
            ["c", "d"],
        ]


class TestHaxeMap:
    def test_built_through_h_backing_object(self) -> None:
        result = run_body(
            'var a = new l(); a.h["1"] = "+{_Base_HP"; a.h["2"] = "+{_Base_LUK";'
            " return a;"
        )
        assert isinstance(result, HaxeMap)
        assert to_json(result) == {"1": "+{_Base_HP", "2": "+{_Base_LUK"}

    def test_dotted_assignment(self) -> None:
        result = run_body(
            'var b = new l(); b.h.displayName = "ERROR"; b.h.sellPrice = 0; return b;'
        )
        assert to_json(result) == {"displayName": "ERROR", "sellPrice": 0}

    def test_aliasing_survives_rebinding(self) -> None:
        """The item definitions alias a map, then rebind the variable to a new one.

        `a` must keep the first map, not follow `b` to the second.
        """
        result = run_body(
            "var a = new l(), b = new l();"
            ' b.h.displayName = "first";'
            " a.h.common = b;"
            " b = new l();"
            ' b.h.displayName = "second";'
            " return a;"
        )
        assert to_json(result) == {"common": {"displayName": "first"}}


class TestBundleFormats:
    """The bundle's formatting changed between 2.28 and 2.35.

    Older builds emit one comma-expression of parenthesised assignments where newer
    ones emit separate statements. A pattern requiring the older shape's trailing
    `)` crashes outright on the newer bundles. Both must parse to the same data.
    """

    def test_comma_expression_of_parenthesised_assignments(self) -> None:
        old_style = run_body(
            "var e = new l(), t = new l();"
            ' (t.h.displayName = "ERROR"), (t.h.sellPrice = 0), (e.h.common = t);'
            " return e;"
        )
        new_style = run_body(
            "var e = new l(), t = new l();"
            ' t.h.displayName = "ERROR"; t.h.sellPrice = 0; e.h.common = t;'
            " return e;"
        )
        assert to_json(old_style) == to_json(new_style)
        assert to_json(new_style) == {
            "common": {"displayName": "ERROR", "sellPrice": 0}
        }

    def test_assignment_used_as_an_expression(self) -> None:
        # `((t = new l()).h.lvReqToEquip = 0)` rebinds and uses in one breath.
        result = run_body(
            "var e = new l(), t = new l();"
            " ((t = new l()).h.lvReqToEquip = 0), (t.h.Class = \"ALL\"),"
            " (e.h.equip = t);"
            " return e;"
        )
        assert to_json(result) == {"equip": {"lvReqToEquip": 0, "Class": "ALL"}}


class TestCollectors:
    def test_registering_calls_are_collected(self) -> None:
        registry, collectors = registry_collectors()
        run_body(
            'M.addNewMonster("ForgeA", { Name: "Fire_Forge" });'
            ' M.addNewMonster("ForgeB", { Name: "Cinder_Forge" });',
            scope={"M": {}},
            collectors=collectors,
        )
        # Each entry is tagged with what registered it: for items this is the
        # only thing distinguishing a quest from a consumable.
        assert registry.as_json() == {
            "ForgeA": {"Name": "Fire_Forge", "registeredBy": "Monster"},
            "ForgeB": {"Name": "Cinder_Forge", "registeredBy": "Monster"},
        }

    def test_fluent_dialogue_chain(self) -> None:
        registry, collectors = registry_collectors()
        run_body(
            "var a = [];"
            ' yb.addDialogueFor("TP_Pete", a)'
            '   .addLine_None({ DialogueText: "Hey_you!", NextIndex: 1 })'
            "   .addLine_LevelReq({ LevelReq: 5 });"
            " yb.finishDialogue(a, yb.dialogueDefs);",
            scope={"yb": {"dialogueDefs": None}},
            collectors=collectors,
        )
        assert registry.as_json() == {
            "TP_Pete": [
                {
                    "kind": "addLine_None",
                    "args": [{"DialogueText": "Hey_you!", "NextIndex": 1}],
                },
                {"kind": "addLine_LevelReq", "args": [{"LevelReq": 5}]},
            ]
        }


class TestFailsLoudly:
    def test_unknown_identifier_names_the_identifier(self) -> None:
        with pytest.raises(UnknownIdentifier, match="window"):
            evaluate("window")

    def test_unsupported_construct_names_the_node_type(self) -> None:
        with pytest.raises(UnsupportedConstruct, match="for_statement"):
            run_body("for (var i = 0; i < 3; i++) { }")

    def test_error_carries_a_locatable_offset(self) -> None:
        with pytest.raises(UnsupportedConstruct) as caught:
            run_body("if (a) { }")
        assert caught.value.offset > 0
        assert caught.value.node_type == "if_statement"


class TestHelpers:
    @pytest.mark.parametrize(
        ("raw", "expected"), [("1e3", 1000.0), ("0b101", 5), ("0o17", 15), ("7", 7)]
    )
    def test_parse_number(self, raw: str, expected: float) -> None:
        assert parse_number(raw) == expected

    def test_unescape_leaves_plain_text_alone(self) -> None:
        assert unescape("no escapes here") == "no escapes here"

    def test_integral_floats_narrow_for_stable_json(self) -> None:
        # 1e3 must export as 1000, not 1000.0, or every version would diff.
        assert to_json(1000.0) == 1000
        assert to_json(0.25) == 0.25
