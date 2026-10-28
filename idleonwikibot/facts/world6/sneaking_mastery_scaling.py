"""How a Sneak Mastery rank rescales the sneaking floors' figures.

When the account's Sneak Mastery rank (an ``OptionsListAccount`` slot) is not
zero, ``_customBlock_changemonsterDEF`` rebuilds ``NinjaInfo`` and rescales four
of its per-floor lists in place, one loop each::

    for(e=0,t=CL.NinjaInfo[3].length;e<t;){var i=e++;
        CL.NinjaInfo[3][i]=.01*c.asNumber(CL.NinjaInfo[3][i])
            *Math.pow(c.asNumber(CL.NinjaInfo[3][10]),c.asNumber(G("OptionsListAccount")[231]))}
    for(CL.NinjaInfo[3][0]=1,e=0,...

so floor *i*'s value becomes ``factor * value * list[base] ** rank``, and after a
list's loop its first floor is set to a literal. **The loop writes the list it
reads**: entry ``base`` is rescaled at its own turn, and every later floor is
raised to the rescaled one.
"""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.core.extract.facts import Block, Fact, Record, exactly_one
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.holes import Int, Number
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.values import dug, rows, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

COUNT = Int()


def _record(values: dict[str, Json]) -> Record:
    """The rank's slot, each rescaled list by its number, and the first floor's figures of those lists.

    Raises:
        FactNotFound: If the lists read more than one rank slot.
    """
    lists = table(values, "lists")
    slot = exactly_one({dug(one, int, "rank_slot") for one in lists.values()}, "the account slot the rescaling reads")
    return {
        "rank_slot": slot,
        # The lists are keyed by their number as the record writes it, as text.
        "lists": [{"list": int(key), "factor": table(lists, key)["factor"], "base": table(lists, key)["base"]}
                  for key in sorted(lists, key=int)],
        "first_floor": [
            {"list": one["floor_list"], "entry": one["entry"], "value": one["value"]}
            for one in rows(values, "first_floor") if str(dug(one, int, "floor_list")) in lists
        ],
    }


class List(Model):
    """One of ``SneakingMasteryScalingRecord.lists``."""

    list_: int = Field(alias='list')
    factor: float
    base: int


class FirstFloor(Model):
    """One of ``SneakingMasteryScalingRecord.first_floor``."""

    list_: int = Field(alias='list')
    entry: int
    value: int | float


class SneakingMasteryScalingRecord(Model):
    """The ``sneaking_mastery_scaling`` record."""

    rank_slot: int
    lists: list[List]
    first_floor: list[FirstFloor]


SNEAKING_MASTERY_SCALING = Fact(
    name="sneaking_mastery_scaling",
    at=Block("changemonsterDEF"),
    about="how a Sneak Mastery rank rescales the sneaking floors' door, detection, coin and EXP figures",
    read=Pieces(
        pieces=(
            # Each rescaled list: every entry times a factor, times its base entry to the rank.
            Each(
                "$_.h.NinjaInfo[$list][i] = $factor * $_.h.NinjaInfo[$list][i]"
                " * pow($_.h.NinjaInfo[$list][$base], OptionsListAccount[$rank_slot])",
                into="lists", keyed="list",
            ),
            # The first floor's own figures, set outright.
            Each("$_.h.NinjaInfo[$floor_list][$entry] = $value", into="first_floor", least=0),
        ),
        holes={
            "list": COUNT, "factor": Number(), "base": COUNT, "rank_slot": COUNT,
            "floor_list": COUNT, "entry": COUNT, "value": Number(whole=True),
        },
        record=_record,
    ),
    gives=SneakingMasteryScalingRecord,
    place=Place("Sneaking"),
)
