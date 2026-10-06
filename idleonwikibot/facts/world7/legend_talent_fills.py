"""What the Legend Talents screen fills a talent's ``$`` with.

The screen draws the talent under the mouse (``LegendTalents[GenINFO[133]]``)
with ``{`` its bonus (``this._DN1``, the bonus per level times the level) and
``}`` one plus that in hundredths, then fills ``$`` for a few talents by index::

    2 == GenINFO[133] ? DT1 = replace(DT1, "$", "" + (2 + this._DN1 / 100))
    : 33 == GenINFO[133] && (DT1 = replace(DT1, "$", ... WorkbenchStuff("TotalGildedBoostio") ...)),
    37 == GenINFO[133] && (... Thingies("GuaranteedCrystalMobs") ...),
    39 == GenINFO[133] && (... Thingies("SuperTalentPTS_LVgiven") ...)

Read by :func:`core.extract.screen_fills.read_indexed_fills`; what each stands
for is decided by `repos.world7.legend_talent_fill_repo`.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.screen_fills import read_indexed_fills
from idleonwikibot.models.base import Model

#: The talent's description, which every talent gets before its fills.
START = re.compile(r"\.h\.LegendTalents\[0\|\w+\.asNumber\(this\._GenINFO\[133\]\)\]\[4\]\)")
#: One talent's test.
TEST = re.compile(r"(\d+)==this\._GenINFO\[133\](?:\?|&&\()")


def _read(code: str) -> Record:
    """The record from the bundle's text; see :func:`read_legend_talent_fills`."""
    return read_indexed_fills(code, START, TEST, "Legend Talents")


def read_legend_talent_fills(root: Node, source: bytes) -> Record:
    """``{"dollar": {index: expression}}``: what the screen puts at each talent's ``$``.

    Raises:
        FactNotFound: If the screen's fills are not in the shape above.
    """
    return _read(text_of(root, source))


class LegendTalentFillsRecord(Model):
    """The ``legend_talent_fills`` record."""

    dollar: dict[str, str]


LEGEND_TALENT_FILLS = Fact(
    name="legend_talent_fills",
    at=WHOLE_FILE,
    about="what the Legend Talents screen fills a talent's $ with",
    read=read_legend_talent_fills,
    gives=LegendTalentFillsRecord,
)
