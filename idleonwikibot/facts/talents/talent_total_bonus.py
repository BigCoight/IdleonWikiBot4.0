"""How the talent screen works out a talent's "total bonus", from its ``N == this._GenINFO[1]`` branches.

A talent whose bonus is multiplied by something the player has (ore in storage, max HP, lab levels)
is shown with a total on its screen. The branch sets the quantity and writes the total::

    86 == this._GenINFO[1] ? (this._DummyNumber = PlayerHPmax(),
        this._DummyText2 = "" + NotateNumber(GetTalentNumber(1, 86) * getLOG(this._DummyNumber), "Small"))
    530 == this._GenINFO[1] ? (this._DummyNumber = Lv0[12],
        this._DummyText2 = "" + NotateNumber(GetTalentNumber(1, 530) * Math.floor(this._DummyNumber / 10), "Small"))

Each total is read as its scaling: ``log10`` (``getLOG``, a base-10 logarithm with no steps),
``steps`` of ``per`` (``Math.floor(quantity / per)``), ``linear`` per ``per`` (``quantity / per``) or
``power`` (the bonus raised to the quantity). A logarithm with a term added to it (an Atom
Collider bonus) is still ``log10``. A total of any other shape is left out.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import NotRequired, TypedDict

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.composite import OneOf, Within
from idleonwikibot.facts.shapes.holes import HoleType, Int, Number
from idleonwikibot.facts.shapes.values import rows, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The talent's own bonus 1, and the quantity, as the total names them.
BONUS, QUANTITY = "GetTalentNumber(1, $t)", "this._DummyNumber"
TALENT: Mapping[str, HoleType] = {"t": Int()}
PER: Mapping[str, HoleType] = {"t": Int(), "per": Number()}

#: Each scaling a total is written in.
TOTAL = OneOf((
    ("log10", f"{BONUS} * getLOG({QUANTITY})", TALENT),
    ("log10", f"{BONUS} * (getLOG({QUANTITY}) + $$$)", TALENT),
    ("steps", f"{BONUS} * floor({QUANTITY} / $per)", PER),
    ("linear", f"{BONUS} * ({QUANTITY} / $per)", PER),
    ("linear", f"{BONUS} * {QUANTITY}", TALENT),
    ("power", f"pow({BONUS}, {QUANTITY})", TALENT),
))

#: The total a branch writes: ``this._DummyText2 = ... NotateNumber(<total>, ...)``.
WRITTEN = Within("this._DummyText2 = $value", {"value": Within("NotateNumber($total, $$$)", {"total": TOTAL})})


def _record(read: Json) -> Record:
    """Each talent the screen totals, by id: its scaling.

    Raises:
        FactNotFound: If no branch of the screen totals a talent.
    """
    talents: dict[str, Json] = {}
    for one in rows(read):
        total = table(one, "then", "value", "total")
        if total["t"] != one["talent"]:
            continue
        shape = {"scale": total["kind"], **({"per": total["per"]} if "per" in total and total["kind"] != "log10" else {})}
        talents.setdefault(str(one["talent"]), shape)
    if not talents:
        raise FactNotFound("no branch of the talent screen writes a total")
    return {"talents": talents}


class TotalRow(TypedDict):
    """One of ``TalentTotalBonusRecord.talents``."""

    scale: str
    per: NotRequired[int | float]

class TalentTotalBonusRecord(Model):
    """The ``talent_total_bonus`` record: each totalled talent's scaling, by id."""

    talents: dict[str, TotalRow]


TALENT_TOTAL_BONUS = Fact(
    name="talent_total_bonus",
    at=WHOLE_FILE,
    about="how the talent screen totals a talent's bonus: log10, steps or linear in a quantity",
    read=Collect(
        "$talent == this._GenINFO[1] ? $then : $_",
        holes={"talent": Int(), "then": WRITTEN},
        anchor=Name("_DummyText2"),
        least=0,
        record=_record,
    ),
    gives=TalentTotalBonusRecord,
    place=Place("Talents"),
)
