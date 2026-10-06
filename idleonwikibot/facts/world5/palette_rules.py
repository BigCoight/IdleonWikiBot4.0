"""How a Gaming Palette colour's bonus and chances follow its level, as ``_customBlock_GamingStatType`` computes them.

    PaletteBonus:    decay colour: L / (L + decay_half) * value; otherwise L * value
    LVupChance:      luck / (col6 * max(scale_least, col7 - scale_less) ** L)
    PalUnlockChance: luck / col8

so the level-up chance shrinks by the table's scale **less** ``scale_less``
per level, never by less than ``scale_least``; the table's figure is not the
one the game uses.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

N = r"(\d*\.?\d+)"
CELL = r"\(CL\.GamingPalette\[0\|t\]\[(\d+)\]\)"


def _one(pattern: str, text: str, what: str) -> tuple[str, ...]:
    found = set(re.findall(pattern, text))
    if len(found) != 1:
        raise FactNotFound(f"{what}: {len(found)} matches of the known shape")
    one = found.pop()
    return one if isinstance(one, tuple) else (one,)


def read_palette_rules(root: Node, source: bytes) -> Record:
    """``{"decay_half", "base_column", "scale_column", "scale_less", "scale_least", "unlock_column"}``.

    Raises:
        FactNotFound: If a rule is not the shape above.
    """
    text = (text_of(root, source).replace("a.engine.getGameAttribute(", "GA(").replace("c.asNumber", "")
            .replace('GA("CustomLists").h.', "CL."))
    half = _one(r'\(GA\("Spelunk"\)\[9\]\[r\]\)/\(\(GA\("Spelunk"\)\[9\]\[r\]\)\+' + N + r"\)\*\(CL\.GamingPalette\[r\]\[4\]\)",
                text, "PaletteBonus' decay")[0]
    base, least, scale, less = _one(r'"LVupChance"==e\)return [^;]*?\*\(1/\(' + CELL + r"\*Math\.pow\(Math\.max\(" + N
                                    + r"," + CELL + r"-" + N + r"\),", text, "LVupChance")
    unlock = _one(r'"PalUnlockChance"==e\)return [^;]*?\*\(1/' + CELL + r"\)", text, "PalUnlockChance")[0]
    return {"decay_half": float(half), "base_column": int(base), "scale_column": int(scale),
            "scale_less": float(less), "scale_least": float(least), "unlock_column": int(unlock)}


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
    read=read_palette_rules,
    gives=PaletteRulesRecord,
)
