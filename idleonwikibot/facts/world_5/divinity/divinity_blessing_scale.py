"""The blessing the game scales by the character's own skill efficiency.

``Divinity("BlesssBonus", g)`` is the blessing's level times its
``GodsInfo[g][14]`` a level. For one god it is scaled too, by a factor held
between two bounds and falling as the character's efficiency grows::

    2 == t ? (..., Divinity[28 + t] * GodsInfo[t][14]
                  * min(1.8, max(0.1, 4 * pow((BlessyBunDN + 1e4) / max(10 * BlessyBunDN + 10, 1) * 0.01, 2))))
           : Divinity[28 + t] * GodsInfo[t][14]

``BlessyBunDN`` is ``max(1, AllEfficiencies + ...)``, the character's own.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.holes import Int, Number
from idleonwikibot.facts.shapes.join import InBranch
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class DivinityBlessingScale(Model):
    """The ``divinity_blessing_scale`` record: the scaled god's index and the factor's bounds."""

    god: int
    low: float
    high: float


DIVINITY_BLESSING_SCALE = Fact(
    name="divinity_blessing_scale",
    at=WHOLE_FILE,
    about="the Divinity blessing the game scales by the character's own skill efficiency",
    read=InBranch(
        "Divinity", "BlesssBonus",
        Pieces(
            ("$god == t ? $_ : $_", "min($high, max($low, $_))"),
            holes={"god": Int(), "low": Number(), "high": Number()},
        ),
    ),
    gives=DivinityBlessingScale,
    place=Place("Divinity"),
)
