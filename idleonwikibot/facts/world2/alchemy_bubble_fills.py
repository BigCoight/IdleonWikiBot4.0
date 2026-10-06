"""What the bubble screen fills a cauldron bubble's ``$`` with.

The screen draws a bubble's text with ``{`` its bonus and then, for a few
bubbles named by cauldron and position, replaces ``$``::

    0 == C && 7 == B ? (T = replace(T, "{", bonus), T = replace(T, "$", "Pickaxes_and_Fishing_Rods."))
    : 0 == C && 5 == B ? T = replace(T, "$", FormatBonuses(bonus * getLOG(max(PlayerHPmax() - 250, 1)), ...))
    ...

where ``C`` is the cauldron (0 Power, 1 Quicc, 2 High-IQ, 3 Kazam) and ``B`` the
bubble's position in it. A ``$`` filled with a string is a fixed list the game
writes in code; one filled with an expression reads the player (their HP,
speed, MP, the cauldrons' totals) and is a number a page has no save to fill.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: Where the screen starts drawing a bubble's text.
START = 'this._DummyList=a.engine.getGameAttribute("CustomLists").h.AlchemyDescription'
#: Where its fills end: the text is handed on to be laid out.
END = "a.engine.gameAttributes.h.DummyText=this._DummyText"
#: One bubble's test: its cauldron and position.
TEST = re.compile(r"(\d+)==this\._DummyNumber&&(\d+)==this\._DummyNumber2")
#: A fill of ``$`` with a string the game writes in code.
LITERAL = re.compile(r'\w+\.replace\(this\._DummyText,"\$","([^"]*)"\)')
#: A fill of ``$`` with anything else.
DOLLAR = '.replace(this._DummyText,"$",'


def _read(code: str) -> Record:
    """The record from the bundle's text; see :func:`read_alchemy_bubble_fills`."""
    begin = code.find(START)
    end = code.find(END, begin)
    if begin < 0 or end < 0:
        raise FactNotFound("the bubble screen's fills are not in the known shape")
    segment = code[begin:end]
    tests = list(TEST.finditer(segment))
    if not tests:
        raise FactNotFound("the bubble screen fills no bubble by its place")
    literals: dict[str, str] = {}
    from_save: list[str] = []
    for at, test in enumerate(tests):
        body = segment[test.end():tests[at + 1].start() if at + 1 < len(tests) else len(segment)]
        if DOLLAR not in body:
            continue
        key = f"{test.group(1)}:{test.group(2)}"
        literal = LITERAL.search(body)
        if literal is not None:
            literals[key] = literal.group(1).replace("_", " ")
        else:
            from_save.append(key)
    if not literals:
        raise FactNotFound("the bubble screen fills no $ with a string")
    return {"literals": literals, "from_save": from_save}


def read_alchemy_bubble_fills(root: Node, source: bytes) -> Record:
    """``{"literals": {"0:7": "Pickaxes and Fishing Rods."}, "from_save": ["0:5", ...]}``.

    Keys are ``cauldron:position``, both from 0.

    Raises:
        FactNotFound: If the screen's fills are not in the shape above.
    """
    return _read(text_of(root, source))


class AlchemyBubbleFillsRecord(Model):
    """The ``alchemy_bubble_fills`` record."""

    literals: dict[str, str]
    from_save: list[str]


ALCHEMY_BUBBLE_FILLS = Fact(
    name="alchemy_bubble_fills",
    at=WHOLE_FILE,
    about="what the bubble screen fills a cauldron bubble's $ with",
    read=read_alchemy_bubble_fills,
    gives=AlchemyBubbleFillsRecord,
)
