"""The Bell's chance, on a clean, to unlock a new improvement method, from ``Holes("BellMethodsNewODDS")``.

    Math.min(.6 / Math.max(1, .8 * Holes[18][5] + 1) * (1 + Holes("B_UPG", 43, 25) * Holes[11][31] / 100), .9)

``Holes[18][5]`` counts the methods unlocked: the first clean has ``base`` (0.6), the next 0.6 / 1.8, and
so on; an upgrade raises it, never past ``most``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Chance, Number
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class BellMethodOddsRecord(Model):
    """The ``bell_method_odds`` record: ``base / max(1, per * owned + 1)``, at most ``most``."""

    base: float
    per: float
    most: float


BELL_METHOD_ODDS = Fact(
    name="bell_method_odds",
    at=WHOLE_FILE,
    about="the Bell's chance, on a clean, to unlock a new improvement method",
    read=Pieces(
        anchor=Literal("BellMethodsNewODDS"),
        pieces=("min($base / max(1, $per * Holes[$_][$_] + 1) * $_, $most)",),
        holes={"base": Chance(), "per": Number(0, 100), "most": Chance()},
    ),
    gives=BellMethodOddsRecord,
    publish=OneRow("odds", place=Place("The Caverns", "The Bell")),
)
