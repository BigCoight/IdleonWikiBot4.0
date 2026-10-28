"""What the Clamworks screen fills an upgrade's ``$`` with, on each of its two pages.

The screen draws the upgrade under its place (``this._DRI``, on the page ``this._GenINFO[179]``:
0 the Pearl upgrades, 1 the Scurgeworks) from ``Spelunky[27]`` at ``place + 9 * page``, fills ``}``
with one plus the upgrade's bonus in hundredths, and then ``$`` by page and place::

    0 == page ? (0 == place ? $ = NotateNumber(ClamPearlValue) : 1 == place ? ... )
              : (0 == place ? $ = ScurgeEXPgain : 2 == place ? $ = NotateNumber(pow(100, Menagerie[5][2])) ...)

Read by the fills shape (:mod:`facts.shapes.fills`), a key being ``"<place>:<page>"``; what each
stands for is decided by `repos.world7.clamworks_fill_repo`.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.fills import Fills
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class ClamworksFillsRecord(Model):
    """The ``clamworks_fills`` record."""

    dollar: dict[str, str]


CLAMWORKS_FILLS = Fact(
    name="clamworks_fills",
    at=WHOLE_FILE,
    about="what the Clamworks screen fills an upgrade's $ with, by place and page",
    read=Fills(
        anchor=Literal("Upgrade_this_once_to_add_Pure_Pearls_to_the_Clam's_Drop_Table..."),
        start="CustomLists.h.Spelunky[27][round($place + 9 * $page)]",
        otherwise=(("page", 1),),
    ),
    gives=ClamworksFillsRecord,
    place=Place("The Clamworks"),
)
