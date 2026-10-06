"""``Module:Classes/data.json``: the classes' family bonuses, and the class pages' tables.

- **Family bonuses** (`GameClassRepo`): the Family screen's classes in its own
  order (``ClassFamilyBonusDISPorder``), each with the game's text, its curve
  (form, x1, x2) and the class level it counts from. A class the screen lists
  with no bonus of its own -- its text is its name, or ``txt`` -- is left out.
- **Breakpoints** (`FamilyBonusBreakpointRepo`): per class of the family list
  with a ``decay`` bonus, the class level at which the bonus first reaches each
  whole point.
- **The Arcane Cultist's crystal** (`ArcaneCrystalStepFacts`): each multiplier
  step and the total kills on the map it needs.
- **Master classes** (`MasterClassTaskFacts`): each class's Inner Voice line, the
  task it sets, with the master class it promotes into (its last promotion).
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.cost_formula import check
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.misc.arcane_crystal_step_facts import ArcaneCrystalStepFacts
from idleonwikibot.repos.misc.family_bonus_breakpoint_repo import (
    FamilyBonusBreakpointRepo,
)
from idleonwikibot.repos.misc.game_class_repo import GameClassRepo
from idleonwikibot.repos.misc.master_class_task_facts import MasterClassTaskFacts

#: A curve that is text, not a number.
TEXT = "txt"


def _titled(name: str) -> str:
    return " ".join(word.capitalize() for word in name.replace("_", " ").split())


def _family(source: Source) -> list[dict[str, Any]]:
    out = []
    listed = (one for one in source.repo(GameClassRepo).as_list if one.family_bonus_order is not None)
    for one in sorted(listed, key=lambda one: one.family_bonus_order or 0):
        scaling, text = one.family_scaling, str(one.family_bonus).replace("_", " ")
        if scaling is None or scaling.func == TEXT or text.strip() == str(one.name).strip():
            continue
        out.append({
            "class": _titled(str(one.name)), "text": text, "form": scaling.func,
            "x1": scaling.x1, "x2": scaling.x2, "from": one.account_bonus_level,
        })
    return out


def _breakpoints(source: Source, family: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    names = {one.index: _titled(str(one.name)) for one in source.repo(GameClassRepo).as_list}
    listed = {one["class"] for one in family}
    out: dict[str, list[dict[str, Any]]] = {}
    for one in source.repo(FamilyBonusBreakpointRepo).as_list:
        if names[one.class_index] in listed:
            out.setdefault(names[one.class_index], []).append({"points": one.points, "level": one.level_required})
    return out


def _masters(source: Source) -> list[dict[str, Any]]:
    classes = {one.index: one for one in source.repo(GameClassRepo).as_list}
    out = []
    for one in source.repo(MasterClassTaskFacts).as_list:
        if one.class_id is None:
            continue
        promotions = classes[one.class_id].promotions
        out.append({
            "class": _titled(str(classes[one.class_id].name)),
            "master": _titled(str(classes[promotions[-1]].name)) if promotions else None,
            "line": str(one.line).replace("_", " "),
        })
    return out


#: The game's ``getLOG`` and ``Log2`` of the kills, as the formula language writes them.
_LOG10 = "(log(max(L, 1)) / 2.30259)"
_LOG2 = "(log(max(L, 1)) / log(2))"

#: The crystal's multiplier at ``L`` kills on its map: 1 plus ``ArcaneMapMulti`` in
#: hundredths, before the cap a talent and an Arcane upgrade set.
ARCANE_CRYSTAL_FORMULA = check(
    f"1 + ifless(L, 1, 0, (2 * max(0, {_LOG10} - 3.5) + max(0, {_LOG2} - 12)) * ({_LOG10} / 2.5)"
    f" + min(2, L / 1000) + max(5 * ({_LOG10} - 5), 0)) / 100"
)


def classes_data(source: Source, version: str) -> DataPage:
    """The family bonuses, their breakpoints, the Arcane Cultist's crystal and the master class tasks."""
    family = _family(source)
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "family": family,
        "breakpoints": _breakpoints(source, family),
        "arcaneCrystal": [
            {"multiplier": one.multiplier, "kills": one.kills_required}
            for one in source.repo(ArcaneCrystalStepFacts).as_list
        ],
        "arcaneCrystalFormula": ARCANE_CRYSTAL_FORMULA,
        "masters": _masters(source),
    }
    return DataPage(
        title="Module:Classes/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Classes-data.json",
    )
