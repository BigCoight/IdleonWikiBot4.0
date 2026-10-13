"""Fractal Island's bonuses and the hours each one needs, from the island's screen.

The island's screen pushes its eight bonuses' texts, then the hours on the
island each opens at, then fills ``DNSM.FracIsBn``::

    this._DL1=[],this._DL1.push("1_in_100000_chance_for_Trophy..."),...,this._GenINFO.push(this._DL1),
    this._DL1=[],this._DL1.push(24),this._DL1.push(200),...,this._GenINFO.push(this._DL1),
    ... OptionsListAccount[184] >= GenINFO[25][r] ... DNSM.FracIsBn = this._DL1

``RandomEvent("FractalIslandBonus", t)`` is ``FracIsBn[t]``: 1 once the
island's hours reach bonus ``t``'s.

**A hand reader**: the lists are statements pushed one by one, which no shape
reads as a list; the two runs of pushes before ``FracIsBn`` is filled are read.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

FILLED = 'a.engine.getGameAttribute("DNSM").h.FracIsBn=this._DL1'
#: One run of pushes into the screen's list, then the list kept.
RUN = re.compile(r'this\._DL1=\[\],((?:this\._DL1\.push\([^()]*\),)+)this\._GenINFO\.push\(this\._DL1\)')
PUSH = re.compile(r'this\._DL1\.push\(([^()]*)\)')


def read_fractal_island(root: Node, source: bytes) -> Record:
    """The island's bonuses in order, each with its text and the hours it needs.

    Raises:
        FactNotFound: If the screen's two lists are not where ``FracIsBn`` is filled.
    """
    text = source.decode("utf-8", errors="replace")
    at = text.find(FILLED)
    if at < 0:
        raise FactNotFound("fractal island: DNSM.FracIsBn is not filled from the screen's list")
    runs = list(RUN.finditer(text, max(0, at - 6000), at))
    if len(runs) < 2:
        raise FactNotFound("fractal island: the bonuses' texts and hours are not pushed before FracIsBn")
    texts = [one.strip('"') for one in PUSH.findall(runs[-2].group(1))]
    hours = [float(one) for one in PUSH.findall(runs[-1].group(1))]
    if not texts or len(texts) != len(hours):
        raise FactNotFound(f"fractal island: {len(texts)} texts against {len(hours)} hours")
    return {"bonuses": [{"text": said, "hours": need} for said, need in zip(texts, hours, strict=True)]}


class FractalIslandBonusRecord(Model):
    """One bonus of the island: the game's text and the hours on the island it opens at."""

    text: str
    hours: float


class FractalIslandRecord(Model):
    """The ``fractal_island`` record."""

    bonuses: list[FractalIslandBonusRecord]


FRACTAL_ISLAND = Fact(
    name="fractal_island",
    at=WHOLE_FILE,
    about="Fractal Island's bonuses and the hours on the island each opens at",
    read=read_fractal_island,
    gives=FractalIslandRecord,
)
