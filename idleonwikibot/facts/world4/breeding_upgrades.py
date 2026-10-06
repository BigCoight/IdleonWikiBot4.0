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

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

LV = r'\(GA\("Breeding"\)\[2\]\[0\|i\]\)'
N = r"(\d*\.?\d+)"


def _branches(body: str) -> dict[str, Record]:
    shapes = [
        ("one_plus_achievement", rf"\(1\+{N}\*{LV}\)\*Math\.min\({N},Math\.max\(1,1\+{N}\*p\._customBlock_AchieveStatus"
                                 r"\((\d+)\)\)\)"),
        ("power", rf"Math\.ceil\({N}\*Math\.pow\({LV},{N}\)\)"),
        ("one_plus", rf"1\+{N}\*{LV}"),
        ("linear", rf"{N}\*{LV}"),
        ("linear", rf"({LV})"),
    ]
    found: dict[str, Record] = {}
    for index, expression in re.findall(r"(\d+)==i\?(.*?)(?=:\d+==i\?|:0:)", body):
        for kind, pattern in shapes:
            got = re.fullmatch(pattern, expression)
            if got is None:
                continue
            values = got.groups()
            if kind == "one_plus_achievement":
                found[index] = {"kind": "one_plus", "scale": float(values[0]), "most": float(values[1]),
                                "step": float(values[2]), "achievement": int(values[3])}
            elif kind == "power":
                found[index] = {"kind": "power", "scale": float(values[0]), "power": float(values[1])}
            elif values and values[0].startswith("("):
                found[index] = {"kind": "linear", "scale": 1.0}
            else:
                found[index] = {"kind": kind, "scale": float(values[0])}
            break
        else:
            raise FactNotFound(f"PetUpgBONUS upgrade {index}: `{expression[:80]}` is no known shape")
    return found


def read_breeding_upgrades(root: Node, source: bytes) -> Record:
    """``{"bonuses", "max_raised", "step", "late_step", "late_from"}``.

    Raises:
        FactNotFound: If a branch or the lock is not a known shape.
    """
    code = text_of(root, source).replace("a.engine.getGameAttribute(", "GA(").replace("c.asNumber", "")
    at = code.find('"PetUpgBONUS"==e?')
    if at < 0:
        raise FactNotFound("PetUpgBONUS is not in the code")
    body = code[at + len('"PetUpgBONUS"==e?'):at + 2000]
    raised = sorted({int(one) for one in re.findall(
        r'"PetUpgMaxLV"==e\?(\d+)==i\?m\._customBlock_Minehead', code)})
    lock = set(re.findall(r'!\(\(GA\("Lv0"\)\[\d+\]\)<(\d+)\*this\._DN1\+(\d+)\*Math\.max\(0,this\._DN1-(\d+)\)\)',
                          code))
    if len(lock) != 1 or not raised:
        raise FactNotFound(f"the upgrade lock: {len(lock)} matches; max level raised for {raised}")
    step, late_step, late_from = lock.pop()
    return {"bonuses": _branches(body), "max_raised": raised, "step": int(step),
            "late_step": int(late_step), "late_from": int(late_from)}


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
    read=read_breeding_upgrades,
    gives=BreedingUpgradesRecord,
)
