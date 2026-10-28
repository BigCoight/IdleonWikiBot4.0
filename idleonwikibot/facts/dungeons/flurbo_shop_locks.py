"""What the Flurbo shop says of an item that needs the one before it: the line it draws in place of the price.

The shop screen draws, for the selected item (``this._GenINFO[84]``, its row of
``DungFlurboShop``) that it will not sell yet, one line from a threshold chain
on the item's row::

    4 > this._GenINFO[84] ? this._DT = "Honestly_I_havent..." :
    9 > this._GenINFO[84] ? this._DT = "You_must_get_(and_use)_the_previous_Star_Talent_to_Max_Lv_"
        + Math.round(60 + 10 * (c.asNumber(this._GenINFO[84]) - 4)) + "+_before_you_can_purchase_this!" :
    14 > this._GenINFO[84] ? this._DT = "You_must_purchase_the_previous_Pendant..." :
    this._DT = "You_must_purchase_the_previous_Ring..."

An arm is the rows below its threshold (the last arm, every row after) and its
line; a line with a level in it is read as the words before it, the level
``base + step × (row - from)``, and the words after it.
"""

from __future__ import annotations

from typing import TypedDict

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.composite import Bands, OneOf
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import rows
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: A line of the chain: the chain is the one holding it.
PENDANT = "You_must_purchase_the_previous_Pendant_before_you_can_buy_this_one."

#: An arm's line: words, or words, a level growing with the row, and more words.
LINE = OneOf(
    (
        ("words", "this._DT = $text", {"text": Text()}),
        (
            "level",
            "this._DT = $text + round($base + (this._GenINFO[84] - $from) * $step) + $after",
            {"text": Text(), "base": Int(), "from": Int(), "step": Int(), "after": Text()},
        ),
    ),
)


def _arms(values: dict[str, Json]) -> Record:
    """Each arm's threshold and line, its level gathered as ``{"base", "step", "from"}``."""
    return {
        "arms": [
            {
                "below": arm["below"], "text": arm["text"],
                "level": {"base": arm["base"], "step": arm["step"], "from": arm["from"]} if arm["kind"] == "level" else None,
                "after": arm.get("after"),
            }
            for arm in rows(values, "arms")
        ]
    }


LevelRow = TypedDict("LevelRow", {"base": int, "step": int, "from": int})
"""A lock's level, ``base + step * (row - from)``."""


class ArmRow(TypedDict):
    """One of ``FlurboShopLocksRecord.arms``."""

    below: int | None
    text: str
    level: LevelRow | None
    after: str | None

class FlurboShopLocksRecord(Model):
    """The ``flurbo_shop_locks`` record: the chain's arms in order, the last with no threshold."""

    arms: list[ArmRow]


#: The Flurbo shop's line for an item it will not sell yet.
FLURBO_SHOP_LOCKS = Fact(
    name="flurbo_shop_locks",
    at=WHOLE_FILE,
    about="the Flurbo shop's line for an item that needs the one before it",
    read=Pieces(
        anchor=Literal(PENDANT),
        # An item the row may buy shows its own line; one it may not, the chain's.
        pieces=('$_ ? ($$$, this._DT = "" + CustomLists.h.DungFlurboShop[this._GenINFO[84]][4]) : $arms',),
        holes={"arms": Bands("this._GenINFO[84]", LINE)},
        record=_arms,
    ),
    gives=FlurboShopLocksRecord,
    place=Place("Dungeons", "Flurbo Shop"),
)
