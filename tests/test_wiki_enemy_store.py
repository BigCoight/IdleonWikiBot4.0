"""The enemy rows reach their Cargo tables whole.

Each row crosses three hand-written lists: the keys `Module:Enemy` passes
(`enemyArgs`, `dropArgs`), the parameters its store template reads, and the
columns that template declares. A key missing from any one of them is a column
that stores nothing, with no error anywhere.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

WIKI = Path(__file__).resolve().parents[1] / "wiki"


def passed(function: str) -> set[str]:
    """The keys of the table a Lua function returns."""
    text = (WIKI / "Module_Enemy.lua").read_text(encoding="utf-8")
    body = text[text.index(f"local function {function}("):]
    body = body[:body.index("\nend")].split("return {", 1)[1]
    return set(re.findall(r"(\w+) = ", body))


def stored(template: str) -> tuple[set[str], set[str]]:
    """The parameters a store template reads, and the columns it declares."""
    text = (WIKI / template).read_text(encoding="utf-8")
    declare = text.split("#cargo_declare", 1)[1].split("}}", 1)[0]
    return set(re.findall(r"\{\{\{(\w+)\|", text)), set(re.findall(r"\|(\w+)=", declare))


@pytest.mark.parametrize(("function", "template"), [
    ("enemyArgs", "Template_EnemyStore.wiki"),
    ("dropArgs", "Template_EnemyDropStore.wiki"),
])
def test_every_key_passed_is_stored_and_declared(function: str, template: str) -> None:
    keys = passed(function)
    read, declared = stored(template)
    assert keys, f"no keys found in {function}"
    assert keys == read, f"{function} and {template} differ: {sorted(keys ^ read)}"
    assert read == declared, f"{template} stores and declares different columns: {sorted(read ^ declared)}"
