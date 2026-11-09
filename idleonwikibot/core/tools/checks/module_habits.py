"""Where a wiki module mirror (``wiki/Module_*.lua``) does by hand what ``Module:GameTable`` does.

A module lays out its subject's tables through GameTable (``T.subject``, ``T.draw``, ``T.formulaField``,
the at-level box); the data, its formulas and the page's sentences come from elsewhere. Counted in
code and string literals, comments left out:

- ``markup``: HTML written as a string (``<span``, ``<div``, ``<strong``) or ``mw.html.create``;
- ``calculator``: GameTable's calculator attributes and classes (``data-calculator``, ``gtc-``);
- ``formula``: a formula in the gadget's language written in a string (``max(``, ``{field} *``): the
  rule's formula is the bot's, published in the data;
- ``style``: an inline ``style=``: a look is the subject's class in its stylesheet;
- ``category``: a ``[[Category:`` the module adds;
- ``prose``: a string of six or more words: a page's sentences are the article's text.
"""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

from idleonwikibot import paths

#: The libraries every module draws with; they write these by design (Module:PerLevel
#: is the one writer of the per-level notation, formulas included).
LIBRARY = frozenset({"Module_GameTable.lua", "Module_PerLevel.lua"})

#: Each habit, matched in code (`in_code`) or in each string literal.
IN_CODE = {"markup": re.compile(r"mw\.html\.create")}
IN_STRINGS = {
    "markup": re.compile(r"<(?:span|div|strong)\b"),
    "calculator": re.compile(r"data-calculator|\bgtc-"),
    "formula": re.compile(r"\b(?:max|min|coalesce|ifzero|ifless|atlevel|floor|ceil|pow|log|sqrt)\(|\{\w+\}\s*[-+*/^]|[-+*/^]\s*\{\w+\}"),
    "style": re.compile(r"\bstyle\s*="),
    "category": re.compile(r"\[\[Category:"),
    "prose": re.compile(r"(?:[A-Za-z']+[ ,;]+){5,}[A-Za-z']+"),
}
LONG_OPEN = re.compile(r"\[(=*)\[")


def _long_end(text: str, at: int) -> tuple[int, int] | None:
    """Where a long bracket opening at ``at`` ends: (body start, after the close)."""
    opened = LONG_OPEN.match(text, at)
    if not opened:
        return None
    close = text.find("]" + opened.group(1) + "]", opened.end())
    return opened.end(), len(text) if close < 0 else close + len(opened.group(0))


def split(text: str) -> tuple[str, list[str]]:
    """A Lua source as its code with comments and strings blanked, and its string literals."""
    code: list[str] = []
    strings: list[str] = []
    at = 0
    while at < len(text):
        char = text[at]
        if text.startswith("--", at):
            long = _long_end(text, at + 2)
            end = long[1] if long else (text.find("\n", at) if "\n" in text[at:] else len(text))
            at = end
        elif char in "'\"":
            end = at + 1
            while end < len(text) and text[end] not in (char, "\n"):
                end += 2 if text[end] == "\\" else 1
            strings.append(text[at + 1:end])
            code.append(" ")
            at = end + 1
        elif char == "[" and (long := _long_end(text, at)):
            strings.append(text[long[0]:long[1]])
            code.append(" ")
            at = long[1]
        else:
            code.append(char)
            at += 1
    return "".join(code), strings


def habits(text: str) -> Counter[str]:
    """How often a module's source does by hand what GameTable does, by kind."""
    code, strings = split(text)
    found: Counter[str] = Counter()
    for kind, pattern in IN_CODE.items():
        found[kind] += sum(1 for _ in pattern.finditer(code))
    for literal in strings:
        for kind, pattern in IN_STRINGS.items():
            found[kind] += sum(1 for _ in pattern.finditer(literal))
    return +found


def scan(wiki: Path | None = None) -> dict[str, Counter[str]]:
    """Every module mirror that writes by hand, by its file name."""
    wiki = wiki or paths.REPO_ROOT / "wiki"
    out: dict[str, Counter[str]] = {}
    for file in sorted(wiki.glob("Module_*.lua")):
        if file.name in LIBRARY:
            continue
        found = habits(file.read_text(encoding="utf-8"))
        if found:
            out[file.name] = found
    return out
