"""What Orion's upgrade texts are filled with, as his screen computes them.

The screen fills an upgrade's text (``Owlz[i][5]``, level ``LV``)::

    "{": Math.pow(Math.round(3 + 2*OwlMegafeather(6)), resets + 1)
    "}": c.asNumber("1 0 5 10 0 5 1 20 0".split(" ")[i]) * LV
    "@": Math.floor(1e4*(1 - 1/(1 + 10*LV/100)))/100

so ``}`` is ``per_level[i]`` per level, ``@`` a discount of ``discount_per_level``
per level, and ``{`` the restart multiplier, ``restart_base`` to the power of
the resets made plus one. ``LV`` is ``OptionsListAccount[254 + i]``; the
upgrade's index is whatever the minifier names it, the same in ``}`` and ``@``.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow, Record
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.holes import Named, Number, Words
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models.world_1.orion.orion_fills import OrionFills
from idleonwikibot.repos._core.places import Place


def _record(holes: dict[str, Any]) -> Record:
    """``{"per_level", "discount_per_level", "restart_base"}``."""
    return {
        "per_level": [float(one) for one in holes["per_level"]],
        "discount_per_level": holes["discount_per_level"],
        "restart_base": holes["restart_base"],
    }


ORION_FILLS = Fact(
    name="orion_fills",
    at=WHOLE_FILE,
    about="what Orion's upgrade texts are filled with",
    read=Pieces(
        anchor=Name("Owlz"),
        pieces=(
            Same('$per_level.split(" ")[$upgrade] * OptionsListAccount[254 + $upgrade]'),
            Same("floor(1e4 * (1 - 1 / (1 + $discount_per_level * OptionsListAccount[254 + $upgrade] / 100))) / 100"),
            Same('pow(round($restart_base + $_ * Summoning("OwlMegafeather", 6, 0)), $_)'),
        ),
        holes={
            "per_level": Words(),
            "upgrade": Named(),
            "discount_per_level": Number(0, 100),
            "restart_base": Number(1, 100),
        },
        record=_record,
    ),
    gives=OrionFills,
    publish=OneRow("orion", place=Place("Orion")),
)
