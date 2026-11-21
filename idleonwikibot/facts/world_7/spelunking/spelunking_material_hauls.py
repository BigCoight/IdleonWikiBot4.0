"""Which Spelunking haul each World 7 material item counts.

The item table names ``W7item0``.. by one shared filler. The game counts them
from the haul: a cave's haul letter ``L`` adds to
``Spelunk[19][Number2Letter.indexOf(L) - offset]`` (``scripts.ActorEvents_713``),
and both item counts (owned, and in storage) read ``"W7item" + t`` from ``Spelunk[19][t]``
(``scripts.ActorEvents_232``). The haul's own lists (``Spelunky``) are indexed by
``Number2Letter.indexOf(L)`` too, so item ``W7item<t>`` is the haul at index
``t + offset``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int, Named, Text
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class SpelunkingMaterialHaulsRecord(Model):
    """The ``spelunking_material_hauls`` record."""

    #: The item id before the counted slot: ``W7item``.
    prefix: str
    #: The haul index of slot 0: the item ``<prefix><t>`` is the haul at ``t + offset``.
    offset: int


#: Which Spelunking haul each World 7 material item counts.
SPELUNKING_MATERIAL_HAULS = Fact(
    name="spelunking_material_hauls",
    at=WHOLE_FILE,
    about="the Spelunking haul each World 7 material item counts",
    read=Pieces(
        (
            "Spelunk[$counted][round(Number2Letter.indexOf($_) - $offset)] = $_",
            Same("$_.h[$prefix + $slot] = max(0, Spelunk[$counts][$slot])"),
        ),
        holes={"counted": Int(), "offset": Int(), "prefix": Text(), "slot": Named(), "counts": Int()},
        anchor=(Literal("Number2Letter"), Literal("W7item")),
        agree=(("counted", "counts"),),
        checks=("slot", "counted"),
    ),
    gives=SpelunkingMaterialHaulsRecord,
    place=Place("Spelunking"),
)
