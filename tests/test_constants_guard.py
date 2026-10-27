"""A new module-level number in `subjects/` or `repos/` fails unless declared."""

from __future__ import annotations

import pytest

from idleonwikibot.core.tools.checks import constants_scan as scan

pytestmark = pytest.mark.guard


def test_every_typed_number_is_declared_and_every_declaration_holds() -> None:
    assert scan.problems(scan.scan(), scan.declared()) == []


def test_a_planted_constant_is_found() -> None:
    found = scan.scan_source("LIMIT = 40\nSPAN = range(0, 9)\nIDS = (3, 4)\nNAME = 'x'\nOK = None\n", "m")
    assert found == ["m:LIMIT", "m:SPAN", "m:IDS"]


def test_a_planted_constant_is_reported_and_a_stale_entry_too() -> None:
    out = scan.problems(["m:LIMIT"], {"m:GONE": {"kind": "pending"}})
    assert any("m:LIMIT" in o and "no entry" in o for o in out)
    assert any("m:GONE" in o for o in out)


def test_a_game_claim_needs_a_check_that_imports() -> None:
    entry = {"kind": "game-claim", "check": "idleonwikibot.nope:missing"}
    assert scan.problems(["m:A"], {"m:A": entry})
    good = {"kind": "game-claim", "check": "idleonwikibot.core.tools.checks.constants_scan:scan"}
    assert scan.problems(["m:A"], {"m:A": good}) == []
