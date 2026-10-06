"""The Clamworks' class EXP multiplier, which the game keeps in code.

The class EXP calculation and the promotions screen::

    ... * (1 + Math.max(0, 5 * (OptionsListAccount[464] - 8)) / 100)
    screen: Spelunky[30][i].replace("}", Math.round(100 * (1 + 5 * (OptionsListAccount[464] - 8) / 100)) / 100)

(``OptionsListAccount[464]``: promotions won) so every promotion past
``above`` adds ``per`` per cent class EXP, the promotions screen showing the
multiplier to two decimals.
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
from idleonwikibot.models.world7.clamworks_class_exp import ClamworksClassExp

NUMBER = r"(\d+(?:\.\d+)?)"
WON = r'c\.asNumber\(a\.engine\.getGameAttribute\("OptionsListAccount"\)\[464\]\)'


def _one(pattern: str, text: str, what: str) -> tuple[str, ...]:
    found = set(re.findall(pattern, text))
    if len(found) != 1:
        raise FactNotFound(f"{what}: {len(found)} different matches of its rule")
    one = found.pop()
    return one if isinstance(one, tuple) else (one,)


def read_clamworks_class_exp(root: Node, source: bytes) -> Record:
    """The rule above.

    Raises:
        FactNotFound: If the rule is missing, or the screen shows another one.
    """
    text = text_of(root, source)
    per, above = _one(r"\(1\+Math\.max\(0," + NUMBER + r"\*\(" + WON + "-" + NUMBER + r"\)\)/100\)", text,
                      "the class EXP multiplier")
    shown = _one(r'Spelunky\[30\]\[i\]\),"\}",""\+Math\.round\(100\*\(1\+' + NUMBER + r"\*\(" + WON + "-" + NUMBER
                 + r"\)/100\)\)/100\)", text, "the promotions screen's multiplier")
    if (float(shown[0]), float(shown[1])) != (float(per), float(above)):
        raise FactNotFound(f"the screen shows {shown} but class EXP counts {(per, above)}")
    return {"per": float(per), "above": float(above)}


CLAMWORKS_CLASS_EXP = Fact(
    name="clamworks_class_exp",
    at=WHOLE_FILE,
    about="the class EXP multiplier each Clamworks promotion past the eighth adds",
    read=read_clamworks_class_exp,
    gives=ClamworksClassExp,
    publish=OneRow("clamworks", category="Worlds/7"),
)
