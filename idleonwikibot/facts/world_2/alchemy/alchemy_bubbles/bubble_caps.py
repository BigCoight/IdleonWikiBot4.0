"""The most an alchemy bubble's bonus counts for where the game uses it.

A bubble's total is read as ``DNSM.AlchBubbles.h.<key>``; some of its readers
cap it on the spot:

- ``Math.min(N, <key>)``: at most ``N``;
- ``Math.min(N, <key> / 100)``: at most ``100 N``;
- ``Math.max(M, 1 - <key> / 100)`` and ``Math.max(M, 1 - (<other> + <key>) / 100)``:
  a reduction of at most ``100 (1 - M)``, shared with the other terms where
  there are some (``AlchVials.h.AlchBubbleCost``: a vial).

Each reader is one record; a bubble read in several places has several.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import NotRequired, TypedDict

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.composite import MemberOf
from idleonwikibot.facts.shapes.holes import HoleRefused, Number
from idleonwikibot.facts.shapes.values import entries, number, rows, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: A bubble's total, as its readers name it.
BUBBLES = "DNSM.h.AlchBubbles.h"
NUMBER = Number()


@dataclass(frozen=True, slots=True)
class Shared:
    """A sum holding bubbles' totals: each bubble's key, and the other terms, the
    game's own ``DNSM`` tables written ``<table>.<key>`` and any other term as
    the bundle writes it."""

    def read(self, node: Canon) -> dict[str, Json]:
        raise HoleRefused("a shared sum needs the bundle it was matched in")

    def read_from(self, node: Canon, source: bytes) -> dict[str, Json]:
        terms = node.children if node.kind == "binary" and node.label == "+" else (node,)
        bubbles: list[Json] = []
        others: list[Json] = []
        for term in sorted(terms, key=lambda one: one.start):
            if term.kind == "member" and len(term.children) == 1 and text(term.children[0]) == BUBBLES:
                bubbles.append(term.label)
                continue
            said = text(term)
            parts = said.split(".")
            if len(parts) == 5 and parts[0] == "DNSM" and parts[1] == "h" and parts[3] == "h":
                others.append(f"{parts[2]}.{parts[4]}")
            else:
                others.append("".join(source[term.start : term.end].decode("utf-8", "replace").split()).strip("()"))
        if not bubbles:
            raise HoleRefused(f"`{text(node)[:60]}` holds no bubble")
        return {"bubbles": bubbles, "others": others}

    def describe(self) -> str:
        return "a sum holding bubbles"


def _number(value: float) -> float | int:
    value = round(value, 6)
    return int(value) if value == int(value) else value


def _record(found: Json) -> Record:
    """Each capped read: the bubble's key, the cap in the bubble's own units, and what shares it.

    Raises:
        FactNotFound: If no bubble's read is capped.
    """
    caps: list[dict[str, Json]] = []
    for one in rows(found):
        if "sum" in one:
            caps += [{"key": key, "most": _number(100 * (1 - number(one, "least"))),
                      "sharedWith": table(one["sum"])["others"]}
                     for key in entries(one, "sum", "bubbles")]
        elif "hundredths" in one:
            caps.append({"key": one["hundredths"], "most": _number(100 * number(one, "most"))})
        else:
            caps.append({"key": one["bubble"], "most": _number(number(one, "most"))})
    caps = [dict(one) for one in {tuple(sorted((k, str(v)) for k, v in one.items())): one for one in caps}.values()]
    if not caps:
        raise FactNotFound("no alchemy bubble's read is capped")
    return {"caps": list(caps)}


class CapRow(TypedDict):
    key: str
    most: int | float
    sharedWith: NotRequired[list[str]]
"""One of ``BubbleCapsRecord.caps``."""

class BubbleCapsRecord(Model):
    """The ``bubble_caps`` record: each capped read."""

    #: Each read: ``key``, ``most`` (in the bubble's units), and ``sharedWith`` (the terms sharing a reduction).
    caps: list[CapRow]


#: The most an alchemy bubble's bonus counts for where the game uses it.
BUBBLE_CAPS = Fact(
    name="bubble_caps",
    at=WHOLE_FILE,
    about="the most an alchemy bubble's bonus counts for where the game uses it",
    read=Collect(
        ("min($most, $bubble)", "min($most, $hundredths / 100)", "max($least, 1 - $sum / 100)"),
        holes={
            "most": NUMBER, "bubble": MemberOf(BUBBLES), "hundredths": MemberOf(BUBBLES), "least": NUMBER,
            "sum": Shared(),
        },
        anchor=Name("AlchBubbles"),
        least=0,
        record=_record,
    ),
    gives=BubbleCapsRecord,
    place=Place("Alchemy", "Alchemy Bubbles"),
)
