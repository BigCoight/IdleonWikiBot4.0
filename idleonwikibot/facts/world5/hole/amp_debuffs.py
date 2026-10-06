"""What each Dawg Den amplifier does to the hounds, from ``Holes("AmpDebuff", t)``.

An amplifier's effect text has one mark, ``{``, which the screen fills with
``AmpDebuff`` for that amplifier: a chain of choices on ``t``, each a formula of
the amplifier's level ``Holes[12][t]``::

    0 == t ? (5e3 + 800 * L) * Math.pow(1.25, L) : 1 == t ? ... : L / 10

The record: ``{"<amplifier>": "<formula>"}``, the formula on ``L`` (the
amplifier's level) in plain arithmetic with ``pow(a, b)``:
``"(5000 + 800 * L) * pow(1.25, L)"``. The last choice is the amplifier after
the last ``t ==``.
"""

from __future__ import annotations

import re

from pydantic import RootModel
from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record

START = '"AmpDebuff"==e)return '
#: The amplifier's level, as the chain reads it.
LEVEL = re.compile(r'c\.asNumber\(a\.engine\.getGameAttribute\("Holes"\)\[12\]\[(?:\d+|0\|t|t)\]\)')
CHOICE = re.compile(r"(\d+)==t\?")
#: What a formula may hold once read: the level, numbers, arithmetic and pow.
PLAIN = re.compile(r"^[L\d.e+\-*/(),\s]*(?:pow[L\d.e+\-*/(),\s]*)*$")


def _top_level(text: str, char: str) -> int:
    """The first ``char`` outside brackets, or -1."""
    depth = 0
    for at, one in enumerate(text):
        if one in "([":
            depth += 1
        elif one in ")]":
            depth -= 1
        elif one == char and depth == 0:
            return at
    return -1


def _number(match: re.Match[str]) -> str:
    value = float(match.group(0))
    return f"{value:g}" if "e" not in f"{value:g}" else f"{value:.0f}"


def _plain(formula: str) -> str:
    """``formula`` with its numbers written out (5e3 is 5000) and spaces round ``+ - *``."""
    formula = re.sub(r"(?<![\w.])\d+(?:\.\d+)?e\d+", _number, formula)
    formula = re.sub(r"\s*([+*/])\s*", r" \1 ", formula)
    formula = re.sub(r"(?<=[\w)])-(?=[\w(])", " - ", formula)
    return re.sub(r",\s*", ", ", formula).strip()


def _read(code: str) -> Record:
    begin = code.find(START)
    if begin < 0 or code.find(START, begin + 1) >= 0:
        raise FactNotFound("the amplifiers' effects: not one AmpDebuff rule")
    rest = code[begin + len(START):]
    rest = rest[: _top_level(rest, ";")] if _top_level(rest, ";") >= 0 else rest
    rest = LEVEL.sub("L", rest).replace("Math.pow(", "pow(")
    found: dict[str, str] = {}
    last = -1
    while True:
        choice = CHOICE.match(rest)
        if choice is None:
            found[str(last + 1)] = rest
            break
        rest = rest[choice.end():]
        split = _top_level(rest, ":")
        if split < 0:
            raise FactNotFound("an amplifier's choice has no other branch")
        last = int(choice.group(1))
        found[str(last)] = rest[:split]
        rest = rest[split + 1:]
    out = {}
    for amplifier, formula in found.items():
        if not PLAIN.match(formula):
            raise FactNotFound(f"amplifier {amplifier}'s effect reads more than its level: {formula[:60]}")
        out[amplifier] = _plain(formula)
    return out


def read_amp_debuffs(root: Node, source: bytes) -> Record:
    """``{amplifier: formula on L}`` for each Dawg Den amplifier.

    Raises:
        FactNotFound: If the rule is not a chain of formulas of the level.
    """
    return _read(text_of(root, source))


class AmpDebuffsRecord(RootModel[dict[str, str]]):
    """The ``amp_debuffs`` record: each amplifier's formula, by its place."""


AMP_DEBUFFS = Fact(
    name="amp_debuffs",
    at=WHOLE_FILE,
    about="what each Dawg Den amplifier does, as a formula of its level",
    read=read_amp_debuffs,
    gives=AmpDebuffsRecord,
)
