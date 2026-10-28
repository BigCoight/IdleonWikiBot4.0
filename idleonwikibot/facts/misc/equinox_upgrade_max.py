"""What raises each Equinox upgrade's most levels past its own: dream clouds, a summoning win bonus, a super bit.

``Dreamstuff("UpgMaxLV", t)`` is upgrade ``t``'s most levels, a chain on ``t``
whose every arm adds to the upgrade's own (``DreamUpg[t][2]``)::

    if ("UpgMaxLV" == e) return 3 == t ? round(DreamUpg[t][2] + (3 * Dreamstuff("CloudBonus", 6) + ...)) :
        4 == t ? round(DreamUpg[t][2] + (Summoning("WinBonus", 24, 0)
                 + 10 * GamingStatType("SuperBitType", 35, 0) + 5 * Dreamstuff("CloudBonus", 12) + ...)) :
        ... : round(DreamUpg[t][2])

- ``k * Dreamstuff("CloudBonus", c)``: completing dream cloud ``c + 1`` adds
  ``k`` levels (cloud ``c`` is the ``c``-th from 0; the screen numbers them
  from 1);
- ``Summoning("WinBonus", n, 0)``: the summoning win bonus ``n`` adds its
  value, which grows with the player's wins;
- ``k * GamingStatType("SuperBitType", b, 0)``: owning super bit ``b`` adds
  ``k`` levels.

An upgrade the chain names in no arm takes its own most levels alone.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.composite import Terms
from idleonwikibot.facts.shapes.holes import Int, Ordinal
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.values import rows, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: An upgrade's most levels: its own, and what each kind of addition adds.
SUM = Terms(
    (
        ('Dreamstuff("CloudBonus", $cloud) * $times', {"cloud": Ordinal(), "times": Int()}),
        ('Dreamstuff("CloudBonus", $cloud)', {"cloud": Ordinal()}),
        ('Summoning("WinBonus", $win, 0)', {"win": Int()}),
        ('GamingStatType("SuperBitType", $bit, 0) * $times', {"bit": Int(), "times": Int()}),
        ('GamingStatType("SuperBitType", $bit, 0)', {"bit": Int()}),
        ("CustomLists.h.DreamUpg[t][2]", {}),
    )
)


def _upgrades(values: dict[str, Json]) -> Record:
    """Each upgrade's additions: clouds as ``[cloud number, levels]``, the win bonus, the super bit."""
    upgrades: dict[str, Json] = {}
    for upgrade, read in table(values["upgrades"]).items():
        terms = rows(read, "terms")
        clouds: list[Json] = [[one["cloud"], one.get("times", 1)] for one in terms if "cloud" in one]
        win = next((one["win"] for one in terms if "win" in one), None)
        bit: Json = next(([one["bit"], one.get("times", 1)] for one in terms if "bit" in one), None)
        upgrades[str(upgrade)] = {"clouds": clouds, "win_bonus": win, "super_bit": bit}
    return {"upgrades": upgrades}


class EquinoxUpgradeMaxRecord(Model):
    """The ``equinox_upgrade_max`` record: each named upgrade's additions, keyed by its number as text."""

    upgrades: dict[str, dict[str, Json]]


#: What raises each Equinox upgrade's most levels.
EQUINOX_UPGRADE_MAX = Fact(
    name="equinox_upgrade_max",
    at=WHOLE_FILE,
    about="what raises each Equinox upgrade's most levels: dream clouds, a summoning win bonus, a super bit",
    read=Pieces(
        anchor=Literal("UpgMaxLV"),
        pieces=(
            # Every arm, so an arm whose additions are of no kind read refuses.
            Each("$arm == t ? round($_) : $_"),
            Each("$upgrade == t ? round($sum) : $_", into="upgrades", keyed="upgrade", count="arm"),
        ),
        holes={"arm": Int(), "upgrade": Int(), "sum": SUM},
        checks=("arm",),
        record=_upgrades,
    ),
    gives=EquinoxUpgradeMaxRecord,
    place=Place("Equinox"),
)
