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

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.collect import Collect, Kinds
from idleonwikibot.facts.shapes.composite import MemberOf
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The attribute holding each talent's most levels.
MAX = "SkillLevelsMAX"
TALENT = {"talent": Int()}

#: A merit purchase: ``per`` levels for each purchase of shop ``N``'s row; one
#: under no shop and row test refuses.
MERIT = Collect(
    f"{MAX}[$talent] = (Tasks[2][$_][$_] + $$$) * $per",
    holes={**TALENT, "per": Int()},
    anchor=Literal(MAX),
    tests=(("this._GenINFO[2] == $shop", {"shop": Int()}), ("this._TriggerNUM == $row", {"row": Int()})),
    least=0,
    guarded=True,
)
#: An Upgrade Vault upgrade's bonus.
VAULT = Collect(
    f'{MAX}[$talent] = Summoning("VaultUpgBonus", $upgrade, 0)', holes={**TALENT, "upgrade": Int()},
    anchor=Literal(MAX), least=0,
)
#: A dream cloud's level, once the cloud (``WeeklyBoss.d_N``, cloud N + 1) is completed.
DREAM = Collect(
    f"{MAX}[$talent] = $level",
    holes={**TALENT, "level": Int()},
    anchor=Literal(MAX),
    tests=(("$_ == $cloud", {"cloud": MemberOf("WeeklyBoss.h", numbered="d_")}),),
    least=0,
)


class TalentMaxRoutesRecord(Model):
    """The ``talent_max_routes`` record: each route, in the code's order."""

    routes: list[dict[str, int | str]]


#: The talents whose most levels a merit, a dream cloud or an Upgrade Vault upgrade sets.
TALENT_MAX_ROUTES = Fact(
    name="talent_max_routes",
    at=WHOLE_FILE,
    about="the talents whose most levels a merit, a dream cloud or an Upgrade Vault upgrade sets",
    read=Kinds(
        {
            "merit": (MERIT, ("talent", "shop", "row", "per")),
            "vault": (VAULT, ("talent", "upgrade")),
            "dream": (DREAM, ("talent", "cloud", "level")),
        },
        into="routes",
    ),
    gives=TalentMaxRoutesRecord,
    place=Place("Talents"),
)
