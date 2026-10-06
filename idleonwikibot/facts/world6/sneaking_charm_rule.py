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

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.models.world6.sneaking_rules import SneakingRules

EQ = r'N\(s\.h\[r\]\[(\d)\]\)'
LEVEL = r'N\(G\("Ninja"\)\[0\|t\]\[1\]\)'


def read_charm_rule(root: Node, source: bytes) -> Record:
    """``{"first_half", "second_half"}``.

    Raises:
        FactNotFound: If the charm branch of ItemStat is not the shape above.
    """
    text = text_of(root, source)
    start = text.find('"ItemStat"==e')
    if start < 0:
        raise FactNotFound("no ItemStat branch")
    branch = text[start:start + 6000]
    branch = branch.replace("c.asNumber(", "N(").replace('a.engine.getGameAttribute(', "G(")
    branch = branch.replace('s=G("CustomMaps").h.NjEQ,r=""+h.string(G("Ninja")[0|t][0]),', "")
    found = re.findall(
        r"2==" + EQ + r"\?\(i=" + EQ + r",o=i\+" + EQ + r"\*\(" + LEVEL + r"/\(" + LEVEL + r"\+(\d+)\)\),i=Math\.min\(o,"
        + EQ + r"\),o=" + EQ + r"\*\(" + LEVEL + r"/\(" + LEVEL + r"\+(\d+)\)\),i\+Math\.min\(o," + EQ + r"\)\)",
        branch,
    )
    if len(found) != 1:
        raise FactNotFound(f"ItemStat: {len(found)} charm rules of the known shape")
    kind, base, growth, first, cap, growth_2, second, cap_2 = found[0]
    if (kind, base) != ("0", "3") or len({growth, cap, growth_2, cap_2}) != 1 or growth != "5":
        raise FactNotFound("ItemStat: the charm rule reads other columns")
    gem = set(re.findall(
        r'\[5\]\)\*\(c\.asNumber\(a\.engine\.getGameAttribute\("OptionsListAccount"\)\[Math\.round\(233\+t\)\]\)'
        r"/\((\d+(?:\.\d+)?(?:e\d+)?)\+",
        text[text.find('"GemstoneBonus"==e'):text.find('"GemstoneBonus"==e') + 1500],
    ))
    if len(gem) != 1:
        raise FactNotFound(f"GemstoneBonus: {len(gem)} different halves")
    return {"first_half": float(first), "second_half": float(second), "gem_half": float(gem.pop())}


SNEAKING_CHARM_RULE = Fact(
    name="sneaking_charm_rule",
    at=WHOLE_FILE,
    about="how a Sneaking charm's bonus grows with its level",
    read=read_charm_rule,
    gives=SneakingRules,
    publish=OneRow("sneaking", category="Worlds/6"),
)
