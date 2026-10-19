"""How the Red Jellyfish re-reads the Spelunking pages it keeps.

Using it (its READ button) walks the chapters it holds a page total for::

    o = 0 | Math.min(Math.ceil(MenagerieStuff("RedJellyReadingMulti", 0, 0) / 3 + random(0, 3)), 7)
    ... if (random() < Math.min(.5, (l + .5) / 4) && total >= the bonus's page requirement) ...

so each chapter is re-read a few times, each re-read tries the chapter's bonuses
from the last, and the first one a draw raises gains levels. No table holds the
numbers.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int, Number
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models.world7.red_jelly_reread import RedJellyReread


def _record(holes: dict[str, Any]) -> Record:
    return dict(holes)


RED_JELLY_REREAD = Fact(
    name="red_jelly_reread",
    at=WHOLE_FILE,
    about="how the Red Jellyfish re-reads the page totals it keeps",
    read=Pieces(
        anchor=Literal("RedJellyReadingMulti"),
        pieces=(
            "0 | min(ceil(MenagerieStuff(\"RedJellyReadingMulti\", 0, 0) / $divisor"
            " + random.randomFloatBetween(0, $spread)), $most)",
            "random.randomFloat() < min($cap, ($_ + $offset) / $over)",
        ),
        holes={
            "divisor": Number(0.1, 100),
            "spread": Number(0, 100),
            "most": Int(1, 99),
            "cap": Number(0, 1),
            "offset": Number(0, 10),
            "over": Number(0.1, 100),
        },
        record=_record,
    ),
    gives=RedJellyReread,
    publish=OneRow("red_jelly_reread", category="Worlds/7"),
)
