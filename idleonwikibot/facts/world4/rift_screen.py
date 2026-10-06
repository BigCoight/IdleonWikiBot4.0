"""The Rift bonuses' descriptions, from the screen that draws them.

The Rift screen draws the bonus the player has tapped, ``_GenINFO[90]``, in a
chain of branches::

    0 == this._GenINFO[90] ? this._DummyText = "The_trapper_drone_in_World_3_will_..." : 1 == this._GenINFO[90] ? ...

Each branch sets ``_DummyText`` several times: readouts of the player's own
progress (``YOU_HAVE_``, ``TOT_LV;``) and, for most bonuses, one sentence that
describes it. A bonus's description is the first text its branch sets that is
a sentence: at least ``SENTENCE`` characters with a lower-case letter. A bonus
whose branch sets none (Skill Mastery and Construct Mastery draw a table of
levels) has no description.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The text the chain opens with: the first bonus's description.
ANCHOR = 'this._DummyText="The_trapper_drone_in_World_3'
BRANCH = re.compile(r"(\d+)==this\._GenINFO\[90\]")
TEXT = re.compile(r'_DummyText="([^"]*)"')
#: How long a text must be to be a description rather than a readout.
SENTENCE = 40
#: How far past the anchor the chain is read.
WINDOW = 40_000


def read_rift_screen(root: Node, source: bytes) -> Record:
    """``{"descriptions": {"<bonus>": text or None}}``, every bonus the chain draws.

    Raises:
        FactNotFound: If the chain is not found once, or names no bonus 0.
    """
    text = source.decode("utf-8", "replace")
    if text.count(ANCHOR) != 1:
        raise FactNotFound(f"the Rift screen's first description is written {text.count(ANCHOR)} times, not once")
    at = text.index(ANCHOR)
    start = text.rfind("0==this._GenINFO[90]", 0, at)
    if start < 0:
        raise FactNotFound("the Rift screen's bonus chain has no bonus 0")
    chain = text[start : start + WINDOW]
    marks = [(int(m.group(1)), m.start()) for m in BRANCH.finditer(chain)]
    found: dict[str, str | None] = {}
    for (bonus, begin), (_, end) in zip(marks, [*marks[1:], (None, len(chain))], strict=True):
        if str(bonus) in found:
            continue
        sentences = [one for one in TEXT.findall(chain[begin:end]) if len(one) >= SENTENCE and re.search(r"[a-z]", one)]
        found[str(bonus)] = sentences[0] if sentences else None
    return {"descriptions": found}


class RiftScreenRecord(Model):
    """The ``rift_screen`` record."""

    descriptions: dict[str, str | None]


RIFT_SCREEN = Fact(
    name="rift_screen",
    at=WHOLE_FILE,
    about="the Rift bonuses' descriptions, as the Rift screen draws them",
    read=read_rift_screen,
    gives=RiftScreenRecord,
)
