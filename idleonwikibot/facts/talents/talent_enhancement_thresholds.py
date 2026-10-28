"""The bonus of the enhancing talent at which each talent's enhancement turns on.

``TalentEnh(-1)`` builds the enhanced talents' map, one test a talent::

    25 <= getbonus2(1, 49, -1) && (DNSM.TalENHNC.h[42] = 1)
    250 <= getbonus2(1, 49, -1) && 0 < GetTalentNumber(1, 35) && (...)

``getbonus2(1, 49, -1)`` is talent 49's first bonus, the best across the
account's characters. The record: each talent, its threshold and the
enhancing talent. A test enabling no ``TalENHNC`` entry names its talent by
the ``GetTalentNumber(1, t)`` beside it.
"""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import HoleRefused, Int
from idleonwikibot.facts.shapes.join import InBlock
from idleonwikibot.facts.shapes.values import rows
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The game's block holding the tests, and the rule a stat reads an enhancement through.
BLOCK = "TalentEnh"

#: One talent's test: the enhancing talent's first bonus against a threshold.
TEST = "getbonus2(1, $by, -1) >= $at && $$$"


@dataclass(frozen=True, slots=True)
class Enhanced:
    """The talent a test enables: the ``TalENHNC`` entry it sets, else the
    talent ``GetTalentNumber(1, t) > 0`` names beside it."""

    def read(self, node: Canon) -> int:
        for one in sorted(node.walk(), key=lambda one: one.start):
            target = one.children[0] if one.kind == "assign" and one.children else None
            if target is not None and target.kind == "index" and len(target.children) == 2 \
                    and text(target.children[0]).endswith("TalENHNC.h"):
                number = target.children[1]
                if number.kind == "num" and isinstance(number.value, float):
                    return int(number.value)
        for one in node.walk():
            if one.kind == "binary" and one.label == ">" and len(one.children) == 2:
                called, zero = one.children
                if zero.kind == "num" and zero.value == 0 and called.kind == "call" and called.label == "GetTalentNumber" \
                        and len(called.children) == 2 and called.children[1].kind == "num":
                    return int(called.children[1].value or 0)
        raise HoleRefused(f"`{text(node)[:60]}` enables no talent")

    def describe(self) -> str:
        return "the talent a test enables"


def _record(found: Json) -> Record:
    """Each talent with its threshold and the enhancing talent, in the code's order."""
    return {"thresholds": [{"talent": one["talent"], "at": one["at"], "by": one["by"]} for one in rows(found)]}


class TalentEnhancementThresholdsRecord(Model):
    """The ``talent_enhancement_thresholds`` record."""

    thresholds: list[dict[str, int]]


#: The bonus of the enhancing talent at which each enhancement turns on.
TALENT_ENHANCEMENT_THRESHOLDS = Fact(
    name="talent_enhancement_thresholds",
    at=WHOLE_FILE,
    about="the bonus of the enhancing talent at which each talent's enhancement turns on",
    read=InBlock(BLOCK, Collect(
        TEST, holes={"by": Int(), "at": Int()}, whole=("talent", Enhanced()), record=_record,
    )),
    gives=TalentEnhancementThresholdsRecord,
    place=Place("Talents"),
)
