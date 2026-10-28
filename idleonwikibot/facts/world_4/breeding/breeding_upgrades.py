"""What Breeding's upgrades do per level, and the Breeding level each opens at.

``_customBlock_Breeding("PetUpgBONUS")`` is one branch per upgrade, ``L`` its
level. The shapes the code uses:

- ``a*L`` (``linear``), ``L`` alone being ``a`` = 1;
- ``1+a*L`` (``one_plus``);
- ``(1+a*L)*min(most, max(1, 1+step*Achievement(n)))`` (``one_plus`` with an
  achievement that multiplies it by ``1 + step`` once earned);
- ``ceil(a*L**power)`` (``power``).

``PetUpgMaxLV`` adds a Minehead bonus to the max level of the upgrades listed
in ``max_raised``. The upgrade screen locks slot ``n`` (upgrade ``n + 1``) until
the Breeding level reaches ``step * n + late_step * max(0, n - late_from)``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.branches import PerBranch, Value
from idleonwikibot.facts.shapes.composite import OneOf
from idleonwikibot.facts.shapes.holes import Int, Number
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.pieces import Each, Pieces, Same
from idleonwikibot.facts.shapes.values import dug, entries, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: An upgrade's level.
LV = "Breeding[2][$_]"
NUMBER = Number()

#: Each shape an upgrade's bonus is written in.
SHAPES = OneOf((
    ("one_plus_achievement", f"({LV} * $scale + 1) * min($most, max(1, AchieveStatus($achievement) * $step + 1))",
     {"scale": NUMBER, "most": NUMBER, "achievement": Int(), "step": NUMBER}),
    ("power", f"ceil(pow({LV}, $power) * $scale)", {"power": NUMBER, "scale": NUMBER}),
    ("one_plus", f"{LV} * $scale + 1", {"scale": NUMBER}),
    ("linear", f"{LV} * $scale", {"scale": NUMBER}),
    ("level", LV, {}),
))

#: ``PetUpgBONUS``: one arm per upgrade.
BONUSES = PerBranch(
    anchor=Literal("PetUpgBONUS"), around='$_ == "PetUpgBONUS" ? $chain : $_', arm=SHAPES, otherwise=Value(),
    record=lambda read: read.keys,
)

#: ``PetUpgMaxLV``: the upgrades a Minehead bonus raises the most level of.
RAISED = Pieces(
    (Each('$_ == $raised ? Minehead($$$) + $$$ : $_'),), holes={"raised": Int()}, anchor=Literal("PetUpgMaxLV"),
)

#: The screen's lock: an upgrade opens at ``step`` Breeding levels each, ``late_step`` more past ``late_from``.
LOCK = Pieces(
    (Same("!(Lv0[11] < this._DN1 * $step + max(0, this._DN1 - $late_from) * $late_step)"),),
    holes={"step": Int(), "late_from": Int(), "late_step": Int()}, anchor=Name("_DN1"),
)


def _bonus(arm: dict[str, Json]) -> dict[str, Json]:
    kind = arm["kind"]
    if kind == "one_plus_achievement":
        return {"kind": "one_plus", "scale": arm["scale"], "most": arm["most"], "step": arm["step"],
                "achievement": arm["achievement"]}
    if kind == "power":
        return {"kind": "power", "scale": arm["scale"], "power": arm["power"]}
    if kind == "level":
        return {"kind": "linear", "scale": 1.0}
    return {"kind": kind, "scale": arm["scale"]}


def _record(parts: dict[str, Json]) -> Record:
    """``{"bonuses", "max_raised", "step", "late_step", "late_from"}``."""
    lock = table(parts, "lock")
    return {
        "bonuses": {key: _bonus(table(arm)) for key, arm in table(parts, "bonuses").items()},
        "max_raised": [*sorted({dug(one, int) for one in entries(parts, "raised", "raised")})],
        "step": lock["step"], "late_step": lock["late_step"], "late_from": lock["late_from"],
    }


class Bonus(Model):
    """One value of ``BreedingUpgradesRecord.bonuses``, by its key."""

    kind: str
    scale: float
    most: float | None = None
    step: float | None = None
    achievement: int | None = None
    power: float | None = None


class BreedingUpgradesRecord(Model):
    """The ``breeding_upgrades`` record."""

    bonuses: dict[str, Bonus]
    max_raised: list[int]
    step: int
    late_step: int
    late_from: int


BREEDING_UPGRADES = Fact(
    name="breeding_upgrades",
    at=WHOLE_FILE,
    about="what Breeding's upgrades do per level and the level each opens at",
    read=Join({"bonuses": BONUSES, "raised": RAISED, "lock": LOCK}, record=_record),
    gives=BreedingUpgradesRecord,
    place=Place("Breeding"),
)
