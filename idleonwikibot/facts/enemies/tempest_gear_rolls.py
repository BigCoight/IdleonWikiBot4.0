"""The stats a Tempest weapon or ring rolls as it drops, which the game keeps in the drop's code.

A monster's death, where it drops ``EquipmentBowsTempest<n>`` or ``EquipmentRingsTempest<n>``, fills
the drop's own stats (``DummyMap``, added to the item's) one by one::

    round(randomInt(low, high) * pow(randomFloatBetween(least, top), power) [+ times * floor(CurrentMap / per)])

Each roll is kept by its stat: the whole-number draw's ``low`` and ``high``, the top of the float draw
(``top``) and its ``power``, and where the map adds to it, ``times`` and ``per``. As the float draw is
positive, a roll's least is ``round(low * top^power)`` and its most ``round(high * top^power)``, plus the
map's part.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Code, Number, Raw
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.values import entries
from idleonwikibot.models._core.base import Model
from idleonwikibot.models.enemies.tempest_gear import Roll
from idleonwikibot.repos._core.places import Place

NUMBER = Number()
#: A roll as the drop writes it, and one the map adds to.
ROLL = "$stat = round(random.randomInt($low, $high) * pow(random.randomFloatBetween($least, $top), $power))"
MAPPED = ("$m_stat = round(random.randomInt($m_low, $m_high) * pow(random.randomFloatBetween($m_least, $m_top), $m_power)"
          " + $times * floor(CurrentMap / $per))")
#: What a weapon's float draw reads at its least, and a ring's does not: the weapon's own extra power.
WEAPON_POWER = "TempestWeaponXtraPowerChance"


class TempestGearRollsRecord(Model):
    """The ``tempest_gear_rolls`` record: each roll a Tempest weapon and a Tempest ring makes."""

    weapons: list[Roll]
    rings: list[Roll]


def _rolls(holes: dict[str, Json], prefix: str = "") -> list[tuple[str, dict[str, Json]]]:
    """Each roll of one piece, with its float draw's least as the bundle writes it."""
    named = ("stat", "low", "high", "top", "power", "least")
    columns = {name: entries(holes, prefix + name) for name in named}
    out: list[tuple[str, dict[str, Json]]] = []
    for at, least in enumerate(columns["least"]):
        roll: dict[str, Json] = {name: columns[name][at] for name in named if name != "least"}
        roll["stat"] = str(roll["stat"]).rsplit(".", 1)[-1]
        roll["top"] = float(str(roll["top"]))
        if prefix:
            roll["times"], roll["per"] = entries(holes, "times")[at], entries(holes, "per")[at]
        out.append((str(least), roll))
    return out


def _record(holes: dict[str, Json]) -> Record:
    """The rolls, a weapon's those whose float draw reads its extra power."""
    every = _rolls(holes) + _rolls(holes, "m_")
    return {"weapons": [roll for least, roll in every if WEAPON_POWER in least],
            "rings": [roll for least, roll in every if WEAPON_POWER not in least]}


TEMPEST_GEAR_ROLLS = Fact(
    name="tempest_gear_rolls",
    at=WHOLE_FILE,
    about="the stats a Tempest weapon or ring rolls as it drops",
    read=Pieces(
        anchor=Literal("EquipmentBowsTempest"),
        pieces=(Each(ROLL), Each(MAPPED)),
        holes={"stat": Code(), "low": NUMBER, "high": NUMBER, "least": Raw(), "top": Raw(), "power": NUMBER,
               "m_stat": Code(), "m_low": NUMBER, "m_high": NUMBER, "m_least": Raw(), "m_top": Raw(), "m_power": NUMBER,
               "times": NUMBER, "per": NUMBER},
        record=_record,
    ),
    gives=TempestGearRollsRecord,
    place=Place("Enemies"),
)
