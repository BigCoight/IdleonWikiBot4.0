"""The buff caverns: the Harp, the Lamp, the Jars, the Gambit and the Bell's methods.

Numbers the game computes are ported from its rules and checked against their
text by the suite; numbers it stores are read through the Caverns'
repositories.
"""

from __future__ import annotations

import math
from typing import Any

from idleonwikibot.core.wiki.cost_formula import check, folded
from idleonwikibot.core.wiki.curves import curve
from idleonwikibot.core.wiki.numbers import whole_or_float
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import needs
from idleonwikibot.facts.plumbing.rules.game_math import GAME_MATH
from idleonwikibot.facts.world_5.the_caverns.gambit.gambit_rules import GAMBIT_RULES
from idleonwikibot.models._core.types import shipped, spaced
from idleonwikibot.models.world_5.the_caverns.the_lamp.lamp_wish import LampWish
from idleonwikibot.repos._core.rule_text import level_formula
from idleonwikibot.repos.world_5.the_caverns.gambit.gambit_bonus_repo import (
    GambitBonusRepo,
)
from idleonwikibot.repos.world_5.the_caverns.jar_collectibles.jar_collectible import (
    JarCollectible,
)
from idleonwikibot.repos.world_5.the_caverns.jar_collectibles.jar_collectible_page_repo import (
    JarCollectiblePageRepo,
)
from idleonwikibot.repos.world_5.the_caverns.jar_collectibles.jar_type_repo import (
    JarTypeRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_bell.bell_action_repo import (
    BellActionRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_bell.bell_bonus_repo import BellBonusRepo
from idleonwikibot.repos.world_5.the_caverns.the_bell.bell_method_odds_record_facts import (
    BellMethodOddsRecordFacts,
)
from idleonwikibot.repos.world_5.the_caverns.the_bell.bell_method_repo import (
    BellMethodRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_harp.harp_note_repo import HarpNoteRepo
from idleonwikibot.repos.world_5.the_caverns.the_harp.harp_rules_record_facts import (
    HarpRulesRecordFacts,
)
from idleonwikibot.repos.world_5.the_caverns.the_harp.harp_string_repo import (
    HarpStringRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_lamp.lamp_wish_cost_facts import (
    LampWishCostFacts,
)
from idleonwikibot.repos.world_5.the_caverns.the_lamp.lamp_wish_repo import (
    LampWishRepo,
    wish_values,
)


def harp_rows(source: Source) -> dict[str, Any]:
    """The harp's strings and notes.

    A string's level bonus per level (``HarpStringLVbonus``) is 0 on a string
    the game has not made, whose text is a placeholder. A note's cost (``HarpNewNote_Cost``) is
    ``150 * (1 + k) ** 1.5 * 4.5 ** k`` for the note after the ``k``-th, paid in
    note ``k - 1`` of the Hole's resources. ``rules`` (`harp_rules`): each later note string makes
    ``1 / divisor`` of the one before, and the opal string's chance falls as ``opalBase ^ (opals found + 1)``.
    """
    strings = []
    for one in source.repo(HarpStringRepo).as_list:
        per_level = whole_or_float(one.level_bonus_per_level)
        strings.append({
            "string": one.index,
            "strum": spaced(shipped(one.strum_effect)),
            "bonus": spaced(shipped(one.level_bonus)),
            "perLevel": per_level,
            "made": per_level != 0,
        })
    notes = [{"note": 0, "cost": None}] + [
        {"note": k + 1, "cost": round(150 * (1 + k) ** 1.5 * 4.5**k, 2)} for k in range(len(source.repo(HarpNoteRepo).as_list) - 1)
    ]
    rules = source.repo(HarpRulesRecordFacts).row()
    shares = None if rules is None else {"divisor": rules.divisor, "opalBase": rules.opal_base}
    return {"strings": strings, "notes": notes, "rules": shares}


def lamp_rows(source: Source) -> list[dict[str, Any]]:
    """The Lamp's wishes, in the order it lists them.

    ``unlock`` is what the Lamp's first wish costs at the level that opens
    this one (``LampWishCost(0)``: ``1 + 2k + k**2``); ``base`` and ``perLevel``
    are the cost of each further wish (``LampWishCost(t)``: ``floor(level *
    column 2 + column 1)``), None for the two wishes whose cost is a curve of
    their own, which ``costCurve`` gives (`LampWishCostFacts`). ``values`` are
    the per-level bonuses ``LampBonuses`` grants, and ``fills`` the same as the
    marks of the wish's text stand for them (`LampWish.mark_curves`), each so
    much per wish made. A wish costing 999 is one the game has not made.
    """
    by_wish = {at: [whole_or_float(v) for v in values] for at, values in wish_values().items()}
    costs = source.repo(LampWishCostFacts)
    rows = []
    for at, wish in enumerate(source.repo(LampWishRepo).as_list):
        assert isinstance(wish, LampWish)
        made = float(wish.base_cost) < 999
        curved = at in (0, 2)
        rows.append({
            "wish": at,
            "name": str(wish.name),
            "unlock": None if at == 0 else 1 + 2 * (at - 1) + (at - 1) ** 2,
            "base": whole_or_float(wish.base_cost) if made and not curved else None,
            "perLevel": whole_or_float(wish.cost_increment) if made and not curved else None,
            "made": made,
            "values": by_wish.get(at, []),
            "description": str(wish.desc),
            **_wish_fills(wish),
            **(_wish_cost(costs.get(str(at)), wish.base_cost, wish.cost_increment) if made else {}),
        })
    return rows


def _wish_fills(wish: LampWish) -> dict[str, Any]:
    """Each mark of a wish's text as a curve of the wishes made (`LampWish.mark_curves`)."""
    if not wish.mark_curves:
        return {}
    return {"fills": {mark: curve("add", per=one.per, counter="wish") for mark, one in wish.mark_curves.items()}}


def _wish_cost(cost: Any, base: Any, per: Any) -> dict[str, Any]:
    """What each further wish costs: ``costFill``, a curve of the wishes made.

    A cost that does not rise has neither, its ``base`` being the cost.
    A linear cost ``floor(base + per * wishes)`` with ``per`` below 1 rises by 1
    every ``1 / per`` wishes (``intervalAdd``); ``costCurve`` is the cost of a
    wish with a curve of its own, ``floor(base + per * wishes + wishes ** power)``.
    """
    if cost is not None:
        out = {"base": whole_or_float(cost.base), "per": whole_or_float(cost.per), "power": whole_or_float(cost.power)}
        if cost.below is not None:
            out["below"] = int(cost.below)
        return {"costCurve": out}
    if base is None or per is None:
        return {}
    if per == 0:
        return {}
    if per >= 1:
        return {"costFill": curve("add", per=float(per), base=float(base), counter="wish")}
    return {"costFill": curve("intervalAdd", x1=float(base), x2=round(1 / per, 6), counter="wish")}


def jar_rows(source: Source) -> dict[str, Any]:
    """The jars, their collectibles, and which rupies each jar gives.

    A collectible's ``page`` is the collectibles screen's page it is on
    (`JarCollectiblePageRepo`).

    A jar's cost (``JarNewJar_Cost``) is ``50 * (1 + k) ** 1.5 * 4.8 ** k`` for
    the jar after the ``k``-th, paid in rupie ``k`` (Hole resource ``20 + k``).
    ``rupies`` is ``JarRupieTypeGiven``: each rupie, the jar it comes from,
    and the count of another rupie that must be held first.
    """
    jars = [
        {
            "jar": one.index,
            "bonus": spaced(shipped(one.description)),
            "cost": None if one.index == 0 else round(50 * one.index**1.5 * 4.8 ** (one.index - 1)),
        }
        for one in source.repo(JarTypeRepo).as_list
    ]
    jar_collectibles = source.repo(JarCollectible)
    collectibles = [
        {
            "collectible": one.index,
            "name": spaced(shipped(one.name)),
            "value": whole_or_float(one.bonus_per_level),
            "bonus": spaced(shipped(one.description)),
            **({"page": page.page} if (page := jar_collectibles.part(one, JarCollectiblePageRepo)) is not None else {}),
        }
        for one in jar_collectibles.as_list
    ]
    return {"jars": jars, "collectibles": collectibles, "rupies": RUPIES}


#: ``JarRupieTypeGiven``: rupie, the jar that gives it, and (held rupie, count)
#: needed first.
RUPIES = [
    {"rupie": 0, "jar": 0, "needs": None},
    {"rupie": 1, "jar": 0, "needs": [0, 100]},
    {"rupie": 2, "jar": 0, "needs": [1, 1000]},
    {"rupie": 3, "jar": 3, "needs": None},
    {"rupie": 4, "jar": 3, "needs": [3, 10000]},
    {"rupie": 5, "jar": 3, "needs": [4, 500000]},
    {"rupie": 6, "jar": 6, "needs": None},
    {"rupie": 7, "jar": 6, "needs": [6, 6000000]},
    {"rupie": 8, "jar": 6, "needs": [7, 50000000]},
    {"rupie": 10, "jar": 5, "needs": None},
    {"rupie": 11, "jar": 8, "needs": None},
    {"rupie": 9, "jar": 9, "needs": None},
]


#: The terms the Gambit's rules read: the player's Gambit Points, the tutorial's scene, and bonus
#: ``t``'s value and whether it grows (its ``HolesInfo[71]`` fields 0 and 1).
GAMBIT_POINTS, TUTORIAL = 'Holes("GambitPts",777,0)', 'engine.getCurrentSceneName().indexOf("Tutorial")'
GAMBIT_FIELD = 'CustomLists.h.HolesInfo[71][{at}].split("|")[{field}]'


def gambit_rows(source: Source) -> list[dict[str, Any]]:
    """The Gambit's bonuses, the points each needs (``GambitPtsREQ``) and the bonus at the page's
    ``gambitPoints`` (``atPoints``, ``GambitBonuses`` outside the tutorial, in the calculator's language)."""
    bonuses = source.repo(GambitBonusRepo)
    rules = needs(bonuses.rules(GAMBIT_RULES), "the gambit_rules code fact")
    helpers = needs(bonuses.rules(GAME_MATH), "the game_math_rules code fact")
    out = []
    for one in bonuses.as_list:
        need = rules["GambitPtsREQ"].run(one.index, 0)
        terms: dict[str, str | float] = {
            GAMBIT_POINTS: "gambitPoints", 'Holes("GambitPtsREQ",t,0)': need, TUTORIAL: -1,
            GAMBIT_FIELD.format(at=one.index, field=0): float(one.value),
            GAMBIT_FIELD.format(at=one.index, field=1): float(one.grows_with_points),
        }
        bonus = rules["GambitBonuses"]
        out.append({
            "bonus": one.index,
            # The game compares the points with the need itself: the least whole points reaching it.
            "points": math.ceil(need),
            "value": whole_or_float(one.value),
            "grows": one.grows_with_points,
            "text": spaced(shipped(one.description)),
            "note": "" if one.note is None else spaced(shipped(one.note)),
            "atPoints": check(folded(level_formula(bonus.expression, terms, bonus.inputs, (one.index, 0),
                                                   helpers=helpers))),
        })
    return out


def bell_action_rows(source: Source) -> list[dict[str, Any]]:
    """The Bell's four actions, in the game's order: name and what it does."""
    return [
        {"action": one.index, "name": spaced(shipped(one.name)), "text": spaced(shipped(one.description))}
        for _key, one in sorted(source.repo(BellActionRepo).items(), key=lambda item: item[1].index)
    ]


def bell_method_rows(source: Source) -> list[dict[str, Any]]:
    """The Bell's improvement methods and each one's base cost."""
    return [
        {"method": one.index, "text": spaced(shipped(one.description)), "baseCost": whole_or_float(one.base_cost)}
        for one in source.repo(BellMethodRepo).as_list
    ]


def bell_bonus_rows(source: Source) -> list[dict[str, Any]]:
    """The bonuses a ring of the Bell can raise, in the game's order, and what a level of each gives."""
    return [{"bonus": one.index, "text": spaced(shipped(one.description)), "perLevel": whole_or_float(one.value)}
            for one in source.repo(BellBonusRepo).as_list]


def bell_odds(source: Source) -> dict[str, Any] | None:
    """A clean's chance to unlock a new method: ``base / max(1, per * owned + 1)``, at most ``most``."""
    odds = source.repo(BellMethodOddsRecordFacts).row()
    return None if odds is None else {"base": odds.base, "per": odds.per, "most": odds.most}
