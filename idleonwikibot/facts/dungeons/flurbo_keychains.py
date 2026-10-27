"""Which keychain tier each of the Flurbo Shop's keychain rows gives.

The shop's first rows are not items: buying one runs the dungeon screen's
purchase branch, which draws a keychain of a tier instead::

    4 > _GenINFO[84] ? (_GenINFO[85] = 0 == _GenINFO[84] ? keychainn(0, "FlurboShop")
                                     : 1 == _GenINFO[84] ? keychainn(1, "FlurboShop")
                                     : 2 == _GenINFO[84] ? keychainn(2, "FlurboShop")
                                     :                     keychainn(0, "FlurboShop"), ...)

``keychainn(t, ...)`` draws uniformly from tier ``t + 1``'s keychains. The
record holds the tier each row gives, by row, for the ``rows`` keychain rows.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model


class FlurboKeychainsRecord(Model):
    """The ``flurbo_keychains`` record: the keychain tier (from 1) each keychain row gives, by row."""

    tiers: list[int]


_CHAIN = Pieces(
    anchor=Literal("FlurboShop"),
    pieces=(
        "$rows > this._GenINFO[84] ? (this._GenINFO[85] = 0 == this._GenINFO[84] ? keychainn($t0, \"FlurboShop\")"
        ' : 1 == this._GenINFO[84] ? keychainn($t1, "FlurboShop") : 2 == this._GenINFO[84] ? keychainn($t2, "FlurboShop")'
        ' : keychainn($t3, "FlurboShop"), $$$) : $_',
    ),
    holes={"rows": Int(1, 100), **{f"t{n}": Int(0, 10) for n in range(4)}},
)


def read_flurbo_keychains(root: Node, source: bytes) -> Record:
    """Each keychain row's tier.

    Raises:
        FactNotFound: If the branch's row count is not the four rows its chain names.
    """
    parts = _CHAIN(root, source)
    if parts["rows"] != 4:
        raise FactNotFound(f"flurbo keychains: the branch takes {parts['rows']} rows; its chain names 4")
    return {"tiers": [parts[f"t{n}"] + 1 for n in range(4)]}


FLURBO_KEYCHAINS = Fact(
    name="flurbo_keychains",
    at=WHOLE_FILE,
    about="the keychain tier each of the Flurbo Shop's keychain rows gives",
    read=read_flurbo_keychains,
    gives=FlurboKeychainsRecord,
)
