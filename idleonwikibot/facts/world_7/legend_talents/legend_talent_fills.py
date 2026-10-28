"""What the Legend Talents screen fills a talent's ``$`` with.

The screen draws the talent under the mouse (``LegendTalents[GenINFO[133]]``)
with ``{`` its bonus (``this._DN1``, the bonus per level times the level) and
``}`` one plus that in hundredths, then fills ``$`` for a few talents by index::

    2 == GenINFO[133] ? DT1 = replace(DT1, "$", "" + (2 + this._DN1 / 100))
    : 33 == GenINFO[133] && (DT1 = replace(DT1, "$", ... WorkbenchStuff("TotalGildedBoostio") ...)),
    37 == GenINFO[133] && (... Thingies("GuaranteedCrystalMobs") ...),
    39 == GenINFO[133] && (... Thingies("SuperTalentPTS_LVgiven") ...)

Read by the fills shape (:mod:`facts.shapes.fills`); what each stands for is
decided by `repos.world7.legend_talent_fill_repo`.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.fills import Fills
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class LegendTalentFillsRecord(Model):
    """The ``legend_talent_fills`` record."""

    dollar: dict[str, str]


#: The screen's fills follow its read of the talent's description.
LEGEND_TALENT_FILLS = Fact(
    name="legend_talent_fills",
    at=WHOLE_FILE,
    about="what the Legend Talents screen fills a talent's $ with",
    read=Fills(anchor=Name("LegendTalents"), start="CustomLists.h.LegendTalents[$talent][4]"),
    gives=LegendTalentFillsRecord,
    place=Place("Legend Talents"),
)
