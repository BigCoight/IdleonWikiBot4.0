"""A wiki module lays out its tables through Module:GameTable; what it writes by hand only falls.

Markup, GameTable's calculator attributes, a formula, an inline style, a category and a sentence
written in a module are each GameTable's, the bot's data or the article's (`.claude/rules/wiki.md`).
The modules below wrote them before this check (`wiki_module_habit_cases.toml`); a count only falls.
"""

from __future__ import annotations

import tomllib
from collections import Counter
from pathlib import Path

import pytest

from idleonwikibot.core.tools.checks.module_habits import habits, scan

pytestmark = pytest.mark.guard

EXCEPTIONS: dict[str, dict[str, int]] = tomllib.loads(
    (Path(__file__).parent / "wiki_module_habit_cases.toml").read_text(encoding="utf-8"))


def test_no_module_writes_more_by_hand() -> None:
    over = [f"{name}: {kind} {count} (listed {EXCEPTIONS.get(name, {}).get(kind, 0)})"
            for name, kinds in scan().items() for kind, count in kinds.items()
            if count > EXCEPTIONS.get(name, {}).get(kind, 0)]
    assert not over, (
        "lay it out with Module:GameTable (T.subject, T.formulaField, the at-level box; "
        "Module:GameTable/doc); a formula comes from the bot's data, a sentence is the article's, "
        "a look is the subject's class:\n" + "\n".join(over))


def test_a_listed_count_is_not_loose() -> None:
    found = scan()
    loose = [f"{name}: {kind} listed {count}, found {found.get(name, Counter()).get(kind, 0)}"
             for name, kinds in EXCEPTIONS.items() for kind, count in kinds.items()
             if found.get(name, Counter()).get(kind, 0) < count]
    assert not loose, "lower or remove these rows:\n" + "\n".join(loose)


def test_each_habit_is_told_apart() -> None:
    source = '''
-- A comment may say <span style="x"> and max(a, b) in a sentence of many words here.
local a = '<span class="gtc-field" data-calculator-formula="max(x, 1)">'
local b = mw.html.create('div')
local c = "[[Category:Things]] style=" .. [[{level} * 2]]
local d = 'Until a box is ticked each cell shows its value.'
'''
    assert habits(source) == {"markup": 2, "calculator": 2, "formula": 2, "style": 1,
                              "category": 1, "prose": 1}
    assert habits("local T = require('Module:GameTable')\nreturn T.subject('X', {})\n") == {}
