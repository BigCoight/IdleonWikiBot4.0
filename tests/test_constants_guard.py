"""A typed number in the package is declared (`overrides/constants`), and what is not yet only shrinks."""

from __future__ import annotations

import ast

import pytest

from idleonwikibot.core.tools.checks import constants_scan as scan
from idleonwikibot.core.tools.checks.constants_scan import Declared

pytestmark = pytest.mark.guard

#: Module-level numbers with no declaration, per layer. Each layer only shrinks; `subjects/`
#: and `repos/` are exact.
UNDECLARED = {
    "core/app": 19, "core/bonuses": 1, "core/cli": 12, "core/coverage": 6, "core/diff": 12,
    "core/export": 10, "core/extract": 25, "core/harness": 2, "core/logic": 22, "core/naming": 10,
    "core/save": 3, "core/server": 4, "core/sprites": 12, "core/store": 24, "core/tools": 65,
    "core/wiki": 60, "facts": 51, "models": 14,
}
#: Inline numbers in a value position (not a code anchor, not a section column), per layer.
#: Each is read or named; the counts only shrink.
INLINE_VALUES = {
    "": 1, "core/app": 53, "core/bonuses": 4, "core/cli": 32, "core/coverage": 6, "core/diff": 16,
    "core/export": 22, "core/extract": 79, "core/harness": 3, "core/logic": 51, "core/naming": 17,
    "core/server": 9, "core/sprites": 31, "core/store": 64, "core/tools": 152, "core/wiki": 155,
    "facts": 174, "models": 145, "repos": 196, "subjects": 351,
}


def _over(found: dict[str, int], ceiling: dict[str, int]) -> dict[str, tuple[int, int]]:
    return {layer: (n, ceiling.get(layer, 0)) for layer, n in found.items() if n > ceiling.get(layer, 0)}


@pytest.mark.scan
def test_every_declaration_holds() -> None:
    assert scan.problems([], scan.declared()) == []


def test_no_layer_gains_an_undeclared_number() -> None:
    found = {layer: one["undeclared"] for layer, one in scan.counts().items() if one["undeclared"]}
    assert not any(layer.split("/")[0] in ("subjects", "repos") for layer in found), found
    assert _over(found, UNDECLARED) == {}, "declare it (overrides/constants) or read it from the game"


def test_no_layer_gains_an_inline_value() -> None:
    found = {layer: one["inline value"] for layer, one in scan.counts().items() if one["inline value"]}
    assert _over(found, INLINE_VALUES) == {}, "read it, or name it once with its declaration"


def test_a_planted_constant_is_found() -> None:
    found = scan.scan_source("LIMIT = 40\nSPAN = range(0, 9)\nIDS = (3, 4)\nNAME = 'x'\nOK = None\n", "m")
    assert found == ["m:LIMIT", "m:SPAN", "m:IDS"]


def test_a_declared_constant_is_read_with_its_kind() -> None:
    found = scan.read_source("A = bot_parameter(40, why='a probe')\nB = section_column(3)\nC = 5\n", "m")
    assert found.undeclared == ["m:C"]
    assert found.declared == {"m:A": Declared(kind="bot-parameter", why="a probe"), "m:B": Declared(kind="column")}


def test_a_declaration_without_its_reason_or_place_is_reported() -> None:
    out = scan.problems(["m:LIMIT"], {
        "m:P": Declared(kind="bot-parameter"),
        "m:G": Declared(kind="game-claim", check="REPOSITORY"),
        "idleonwikibot.overrides.constants.x:S": Declared(kind="game-claim", check="SENTINEL"),
    })
    assert any("m:LIMIT" in o and "no declaration" in o for o in out)
    assert any("m:P" in o and "why" in o for o in out)
    assert any("m:G" in o and "overrides/constants" in o for o in out)
    assert any(":S" in o and "sentinels" in o for o in out)


def test_inline_numbers_are_told_apart_by_kind() -> None:
    tree = ast.parse("def f(x):\n    return Literal(37) + at(12) + x * 3 + x[0] - 1\n")
    assert scan.inline_kinds(tree, frozenset({"Literal"})) == {"code-anchor": 1, "column": 1, "value": 1}
