"""Rounding is written as the words ``floor(...)`` and ``ceil(...)``, never as bracket symbols.

The calculator gadget reads only the words, and Module:PerLevel writes them; a symbol in a
page's formula, a module or the bot's wikitext is a figure the gadget cannot compute.
"""

from __future__ import annotations

from pathlib import Path

import pytest

pytestmark = pytest.mark.guard

ROOT = Path(__file__).parent.parent
#: The floor and ceiling brackets, by code point.
SYMBOLS = tuple(chr(point) for point in (0x230A, 0x230B, 0x2308, 0x2309))
PLACES = ("idleonwikibot", "wiki", "docs", ".claude/rules", ".claude/standards")
SUFFIXES = {".py", ".lua", ".md", ".toml", ".json", ".js"}


def test_floor_and_ceil_are_words() -> None:
    found: list[str] = []
    for place in PLACES:
        for path in sorted((ROOT / place).rglob("*")):
            if path.suffix not in SUFFIXES or not path.is_file():
                continue
            for number, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
                if any(symbol in line for symbol in SYMBOLS):
                    found.append(f"{path.relative_to(ROOT)}:{number}")
    assert not found, "write floor(...) and ceil(...) as words:\n" + "\n".join(found)
