"""How a Sneaking charm's and gemstone's bonuses grow, as ``_customBlock_Ninja`` computes them.

For a charm (``NjEQ[item][0] == 2``), with ``base = NjEQ[item][3]``,
``growth = NjEQ[item][5]`` and ``LV`` the charm's level::

    i = base; o = i + growth * (LV / (LV + 50)); i = Math.min(o, growth);
    o = growth * (LV / (LV + 900)); return i + Math.min(o, growth)

so a charm gives ``min(base, growth)`` at level 0 and approaches twice its
growth; ``first_half`` and ``second_half`` are the levels at which each part is
half grown. A gemstone (``"GemstoneBonus"``) gives
``base + scale * (n / (gem_half + n))`` for ``n`` collected.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Code, Number
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models.world_6.sneaking.sneaking_rules import SneakingRules
from idleonwikibot.repos._core.places import Place

#: A charm's level, and one column of its ``NjEQ`` row.
LEVEL = "Ninja[$charm][1]"
EQ = "CustomMaps.h.NjEQ.h[$_]"
#: A gemstone's level.
GEM = "OptionsListAccount[round($gem + 233)]"


def _record(holes: dict[str, Any]) -> Record:
    return {name: holes[name] for name in ("first_half", "second_half", "gem_half")}


#: A kind-2 charm adds two halves of its growth column (5) to its base
#: column (3), each half capped at the growth: the first saturating at
#: ``first_half`` levels, the second at ``second_half``. A gemstone saturates at
#: ``gem_half``.
SNEAKING_CHARM_RULE = Fact(
    name="sneaking_charm_rule",
    at=WHOLE_FILE,
    about="how a Sneaking charm's bonus grows with its level",
    read=Pieces(
        anchor=(Literal("ItemStat"), Literal("GemstoneBonus")),
        pieces=(
            f"$_ = {LEVEL} / ({LEVEL} + $first_half) * {EQ}[5] + {EQ}[3]",
            f"$_ = {LEVEL} / ({LEVEL} + $second_half) * {EQ}[5]",
            Same(f"{GEM} / ({GEM} + $gem_half) * CustomMaps.h.NjEQ.h[$_][5]"),
        ),
        holes={
            "first_half": Number(0, 1e6), "second_half": Number(0, 1e6), "gem_half": Number(0, 1e9),
            "charm": Code(), "gem": Code(),
        },
        record=_record,
    ),
    gives=SneakingRules,
    publish=OneRow("sneaking", place=Place("Sneaking")),
)
