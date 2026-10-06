"""``Module:AtomCollider/data.json``: the Atom Collider's atoms.

`AtomColliderRepo` holds each atom: its name, text, bonus per level and cost
terms. **A level costs ``(base + growth * level) * exponent ** level``**, floored
below a million, before the player's reductions (``AtomCollider("AtomCost")``):
``costFormula`` writes it on ``L`` in the calculator gadget's language, and
``totalCost`` sums it from level 0 to the cap.

`AtomRulesFacts` holds the cap and the order the atoms open in
(``AtomCollider("AtomMaxLv")`` and ``("AtomsAvailableAtAll")``). The cap is a
base plus each source at its most: a Compass upgrade's at its own highest
level (`CompassUpgradeRepo`), a superbit or event-shop item's at 1, owned. The
first ``available`` atoms are open from the start; each source in ``opens``
opens the next.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.cost_formula import floored_below, number, total
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.world3.atom_rules import AtomRuleSource
from idleonwikibot.repos.misc.compass_upgrade_repo import CompassUpgradeRepo
from idleonwikibot.repos.world3.atom_collider_repo import AtomColliderRepo
from idleonwikibot.repos.world3.atom_rules_facts import ONLY, AtomRulesFacts

#: The feature each opening source belongs to, by the game's code block.
FEATURES = {
    "Windwalker": "Compass",
    "JellyOperation": "Jelly Operation",
    "Minehead": "Minehead",
    "SushiStuff": "Sushi Station",
}


def _said(text: object) -> str:
    return str(text).replace("_", " ")


def _compass(source: Source, number: int) -> Any:
    return source.repo(CompassUpgradeRepo).as_list[number]


def _most(source: Source, one: AtomRuleSource) -> float:
    """A cap source's value at its most."""
    if one.bonus == "CompassBonus":
        upgrade = _compass(source, one.number)
        return float(upgrade.max_level) * float(upgrade.bonus_value)
    return 1.0


def _opens(source: Source, one: AtomRuleSource) -> dict[str, Any]:
    opened: dict[str, Any] = {"feature": FEATURES.get(one.block, one.block), "number": one.number}
    if one.bonus == "CompassBonus":
        opened["name"] = _said(_compass(source, one.number).name)
    return opened


#: ``AtomCost`` floors a price below this and leaves a larger one whole.
FLOOR_BELOW = 1e6


def cost_formula(base: float, growth: float, exponent: float) -> str:
    """The cost of an atom's next level at level ``L``, before reductions: ``AtomCost``."""
    return floored_below(f"({number(base)} + {number(growth)} * L) * pow({number(exponent)}, L)", FLOOR_BELOW)


def atom_collider_data(source: Source, version: str) -> DataPage:
    """The atoms, in the collider's order, and the rules that open and cap them."""
    rules = source.repo(AtomRulesFacts).get(ONLY)
    assert rules is not None, "the atom_rules code fact is missing: run extract --facts-only"
    cap = round(rules.max_base + sum(one.times * _most(source, one) for one in rules.max_sources))
    atoms = []
    for one in source.repo(AtomColliderRepo).as_list:
        base, growth, exponent = float(one.base_cost), float(one.growth_factor), float(one.base_exponent)
        atoms.append({
            "name": _said(one.name), "text": _said(one.desc), "perLevel": one.bonus_per_lv,
            "baseCost": base, "costGrowth": growth, "costExponent": exponent,
            "costFormula": cost_formula(base, growth, exponent),
            "totalCost": total(cost_formula(base, growth, exponent), 0, cap),
        })
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "baseLevel": rules.max_base,
        "maxLevel": cap,
        "available": rules.available,
        "opens": [_opens(source, one) for one in rules.opens],
        "atoms": atoms,
    }
    return DataPage(
        title="Module:AtomCollider/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="AtomCollider-data.json",
    )
