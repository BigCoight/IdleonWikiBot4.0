"""The Clamworks' class EXP multiplier, which the game keeps in code.

The class EXP calculation and the promotions screen::

    ... * (1 + Math.max(0, 5 * (OptionsListAccount[464] - 8)) / 100)
    screen: Spelunky[30][i].replace("}", Math.round(100 * (1 + 5 * (OptionsListAccount[464] - 8) / 100)) / 100)

(``OptionsListAccount[464]``: promotions won) so every promotion past
``above`` adds ``per`` per cent class EXP, the promotions screen showing the
multiplier to two decimals.

1.23 removed the term from the class EXP calculation (its place reads a vial,
``AlchVials["7classexp"]``); the promotions screen still holds the formula, and
no promotion text carries its ``}`` mark.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Number
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models.world_7.the_clamworks.clamworks_class_exp import (
    ClamworksClassExp,
)
from idleonwikibot.repos._core.places import Place

#: The rule is in the class EXP total; the promotions screen shows the same
#: rule, and the two must agree.
CLAMWORKS_CLASS_EXP = Fact(
    name="clamworks_class_exp",
    at=WHOLE_FILE,
    about="the class EXP multiplier each Clamworks promotion past the eighth adds",
    read=Pieces(
        anchor=(Literal("classxp"), Literal("NEXT_LV")),
        pieces=(
            Same("1 + max(0, $per * (OptionsListAccount[464] - $above)) / 100"),
            Same("round(100 * (1 + $per * (OptionsListAccount[464] - $above) / 100)) / 100"),
        ),
        holes={"per": Number(0, 1000), "above": Number(0, 1000)},
    ),
    gives=ClamworksClassExp,
    publish=OneRow("clamworks", place=Place("The Clamworks")),
    retired_in="1.23",
)
