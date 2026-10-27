"""The talents whose most levels the game sets outside a book: a merit, a dream cloud, an Upgrade Vault upgrade.

The game keeps each talent's most levels in ``SkillLevelsMAX``, by the
talent's number, and a book raises it. Three other places set it:

- **A merit shop purchase** (``_customEvent_TaskShopPurchase``): under the
  shop's test (``N == this._GenINFO[2]``, shop ``N``) and the row's
  (``3 == this._TriggerNUM``), ``SkillLevelsMAX[T] = per * (Tasks[2][shop][row] + 1)``:
  each purchase raises talent ``T`` by ``per``.
- **A dream cloud** (``-1 == WeeklyBoss.h.d_C && (SkillLevelsMAX[T] = L)``):
  completing cloud ``C + 1`` sets talent ``T`` to ``L``.
- **An Upgrade Vault upgrade** (``SkillLevelsMAX[T] = Summoning("VaultUpgBonus", U, 0)``):
  talent ``T`` is upgrade ``U``'s bonus.

Any other assignment (a talent raised by others, by a bubble) is not one of
these routes and is left to the readers of those rules.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.composite import MemberOf
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.models._core.base import Model

#: The attribute holding each talent's most levels.
MAX = "SkillLevelsMAX"
TALENT = {"talent": Int()}

#: A merit purchase: ``per`` levels for each purchase of shop ``N``'s row.
MERITED = f"{MAX}[$talent] = (Tasks[2][$_][$_] + $$$) * $per"
MERIT = Collect(
    MERITED,
    holes={**TALENT, "per": Int()},
    anchor=Literal(MAX),
    tests=(("this._GenINFO[2] == $shop", {"shop": Int()}), ("this._TriggerNUM == $row", {"row": Int()})),
    least=0,
)
#: The same, wherever it is: one under no shop and row test is refused.
ANY_MERIT = Collect(MERITED, holes={**TALENT, "per": Int()}, anchor=Literal(MAX), least=0)
#: An Upgrade Vault upgrade's bonus.
VAULT = Collect(
    f'{MAX}[$talent] = Summoning("VaultUpgBonus", $upgrade, 0)', holes={**TALENT, "upgrade": Int()},
    anchor=Literal(MAX), least=0,
)
#: A dream cloud's level, once the cloud is completed.
DREAM = Collect(
    f"{MAX}[$talent] = $level",
    holes={**TALENT, "level": Int()},
    anchor=Literal(MAX),
    tests=(("$_ == $cloud", {"cloud": MemberOf("WeeklyBoss.h")}),),
    least=0,
)


def _cloud(flag: str) -> int | None:
    number = flag.removeprefix("d_")
    return int(number) + 1 if flag.startswith("d_") and number.isdigit() else None


def read_talent_max_routes(root: Node, source: bytes) -> Record:
    """Each route: its kind, the talent's number, and what the route says of it.

    Raises:
        FactNotFound: If no assignment of a talent's most levels is a known route,
            or a merit's sits under no shop and row test.
    """
    found: list[tuple[int, dict[str, Any]]] = []
    merits = MERIT.entries(root, source)
    tested = {one.found.node.start for one in merits}
    for one in ANY_MERIT.entries(root, source):
        if one.found.node.start not in tested:
            raise FactNotFound(f"the merit raising talent {one.found.values['talent']} sits under no shop and row test")
    for one in merits:
        values = one.found.values
        found.append((one.found.node.start, {"kind": "merit", "talent": values["talent"], "shop": values["shop"],
                                             "row": values["row"], "per": values["per"]}))
    for one in VAULT.entries(root, source):
        found.append((one.found.node.start, {"kind": "vault", "talent": one.found.values["talent"],
                                             "upgrade": one.found.values["upgrade"]}))
    for one in DREAM.entries(root, source):
        cloud = _cloud(one.found.values["cloud"])
        if cloud is not None:
            found.append((one.found.node.start, {"kind": "dream", "talent": one.found.values["talent"], "cloud": cloud,
                                                 "level": one.found.values["level"]}))
    if not found:
        raise FactNotFound(f"no {MAX} assignment is a merit, a dream cloud or an Upgrade Vault upgrade")
    return {"routes": [route for _at, route in sorted(found, key=lambda pair: pair[0])]}


class TalentMaxRoutesRecord(Model):
    """The ``talent_max_routes`` record: each route, in the code's order."""

    routes: list[dict[str, int | str]]


#: The talents whose most levels a merit, a dream cloud or an Upgrade Vault upgrade sets.
TALENT_MAX_ROUTES = Fact(
    name="talent_max_routes",
    at=WHOLE_FILE,
    about="the talents whose most levels a merit, a dream cloud or an Upgrade Vault upgrade sets",
    read=read_talent_max_routes,
    gives=TalentMaxRoutesRecord,
)
