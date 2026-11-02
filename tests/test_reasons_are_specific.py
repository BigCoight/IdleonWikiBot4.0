"""A typed value's reason says what that value is, not a phrase pasted on every one.

`bot_parameter(...)`, `page_rows(...)` and `pending(...)` carry a ``why``. The same ``why`` on two values
means neither was decided: a count the game holds, a cap it sets, or the rows a page
lists were all labelled alike. Each value says which it is
(`context/decisions/subject-pipeline.md`). ``REPEATED`` lists today's repeated reasons
with how many values carry each; it only shrinks.
"""

from __future__ import annotations

import ast
import tomllib
from collections import Counter
from pathlib import Path

import pytest

from idleonwikibot.paths import REPO_ROOT

pytestmark = pytest.mark.guard

PACKAGE = REPO_ROOT / "idleonwikibot"
#: The calls whose ``why`` is held to this.
TYPED = frozenset({"bot_parameter", "page_rows", "pending"})
#: Today's repeated reasons and how many values carry each (`repeated_reasons.toml`). Only shrinks.
REPEATED: dict[str, int] = tomllib.loads((Path(__file__).parent / "repeated_reasons.toml").read_text(encoding="utf-8"))["repeated"]


def _called(node: ast.Call) -> str:
    func = node.func
    return func.id if isinstance(func, ast.Name) else func.attr if isinstance(func, ast.Attribute) else ""


def reasons() -> Counter[str]:
    """Every ``why`` given to a typed value in the package, with how many values carry it."""
    found: Counter[str] = Counter()
    for path in PACKAGE.rglob("*.py"):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Call) and _called(node) in TYPED:
                for keyword in node.keywords:
                    if keyword.arg == "why" and isinstance(keyword.value, ast.Constant) and isinstance(keyword.value.value, str):
                        found[keyword.value.value] += 1
    return found


@pytest.mark.scan
def test_no_reason_is_repeated_beyond_the_listed() -> None:
    wrong = [f"{count}x: {why!r}" for why, count in reasons().items() if count > max(1, REPEATED.get(why, 1))]
    assert not wrong, "say what each value is (a game count is read, a game cap is a fact, a page's rows are the page's):\n" + "\n".join(wrong)


@pytest.mark.lists
def test_a_listed_repeat_that_fell_leaves_the_list() -> None:
    found = reasons()
    loose = [f"{why!r}: listed {count}, found {found.get(why, 0)}" for why, count in REPEATED.items() if found.get(why, 0) < count]
    assert not loose, "lower or remove these rows:\n" + "\n".join(loose)


def test_the_rows_a_page_lists_carry_a_reason_too() -> None:
    assert "page_rows" in TYPED
