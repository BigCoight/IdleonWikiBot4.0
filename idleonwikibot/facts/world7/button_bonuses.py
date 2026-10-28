"""The Button's bonuses: which one a press raises, and what the screen calls each.

``_customBlock_Minehead("Button_Bonuses")`` totals the bonuses by replaying
every press the account has made::

    for (s = 0; s < presses; s++)
        Button_Bonsuz[floor(s/5) - 9*floor(floor(s/5)/9)] += Minehead("Button_BonusPerTime", ...)

so the bonus press ``s`` (counted from 0) raises is the loop's subscript, a rule
of ``s`` alone. The evaluator does not run the loop, so the subscript is stored
as a rule of its own (``slot``), with the loop's counter as its one input.

The names are the screen's: the Button's panel draws one comma-separated string
split by the bonus's index, ``}x_Res._XP割,}x_Minehead@薄,...``, the ``}`` filled
with the bonus as a multiplier and ``{`` with it as a number. The glyphs are
the font's pictures, kept as the game writes them.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Raw, Words
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class Slot(Model):
    """``ButtonBonusesRecord.slot``."""

    inputs: list[str]
    expression: str


class ButtonBonusesRecord(Model):
    """The ``button_bonuses`` record."""

    slot: Slot
    labels: list[str]


BUTTON_BONUSES = Fact(
    name="button_bonuses",
    at=WHOLE_FILE,
    about="which bonus each press of the Button raises, and the panel's names for them",
    read=Pieces(
        anchor=Literal("Button_Bonuses"),
        pieces=(
            # Each press adds its bonus at the place this counter names.
            "DNSM.h.Button_Bonsuz[$slot] = DNSM.h.Button_Bonsuz[$slot] + $$$",
            # The panel draws each bonus's name from one packed list.
            "for (this._DT1 = $labels, $$$; $_; ) { $$$ }",
        ),
        holes={"slot": Raw(inputs=True), "labels": Words(",", closed=True)},
    ),
    gives=ButtonBonusesRecord,
    place=Place("The Button"),
)
