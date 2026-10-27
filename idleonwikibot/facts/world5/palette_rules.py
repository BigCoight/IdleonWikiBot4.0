"""How a Gaming Palette colour's bonus and chances follow its level, as ``_customBlock_GamingStatType`` computes them.

    PaletteBonus:    decay colour: L / (L + decay_half) * value; otherwise L * value
    LVupChance:      luck / (col6 * max(scale_least, col7 - scale_less) ** L)
    PalUnlockChance: luck / col8

so the level-up chance shrinks by the table's scale **less** ``scale_less``
per level, never by less than ``scale_least``; the table's figure is not the
one the game uses.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.holes import Code, Int, Number
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model

#: One cell of a colour's row of ``GamingPalette``, in each rule (the colour is
#: a different local in each).
CELL = "CustomLists.h.GamingPalette[$colour]"
CHANCE = "CustomLists.h.GamingPalette[$chosen]"


def _record(holes: dict[str, Any]) -> Record:
    return {name: holes[name] for name in (
        "decay_half", "base_column", "scale_column", "scale_less", "scale_least", "unlock_column")}


class PaletteRulesRecord(Model):
    """The ``palette_rules`` record."""

    decay_half: float
    base_column: int
    scale_column: int
    scale_less: float
    scale_least: float
    unlock_column: int


PALETTE_RULES = Fact(
    name="palette_rules",
    at=WHOLE_FILE,
    about="how a Palette colour's bonus and chances follow its level",
    read=Pieces(
        anchor=(Name("PaletteBonz"), Literal("LVupChance"), Literal("PalUnlockChance")),
        pieces=(
            f"Spelunk[9][$colour] / (Spelunk[9][$colour] + $decay_half) * {CELL}[4]",
            f"1 / (pow(max($scale_least, {CHANCE}[$scale_column] - $scale_less), $_) * {CHANCE}[$base_column])",
            f'1 / {CHANCE}[$unlock_column] * GamingStatType("PaletteLuck", 0, 0)',
        ),
        holes={
            "decay_half": Number(0, 1e6), "base_column": Int(0, 50), "scale_column": Int(0, 50),
            "scale_less": Number(0, 100), "scale_least": Number(0, 100), "unlock_column": Int(0, 50),
            "colour": Code(), "chosen": Code(),
        },
        record=_record,
    ),
    gives=PaletteRulesRecord,
)
