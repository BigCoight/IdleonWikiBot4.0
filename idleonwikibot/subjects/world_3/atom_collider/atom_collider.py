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
opens the next, which the table heads the later atoms with.

The keys the unconverted ``Module:AtomCollider`` reads (baseLevel, maxLevel,
available, opens, atoms) are published beside the declared table until nothing
reads them.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.wiki.max_levels import max_level
from idleonwikibot.core.wiki.rule_formula import CostRead, RuleCost
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, needs
from idleonwikibot.core.wiki.words import listed
from idleonwikibot.facts.world_3.atom_collider.atom_cost_rule import ATOM_COST
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_3.atom_collider.atom_rules import AtomRuleSource
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_3.atom_collider.atom_collider_repo import AtomColliderRepo
from idleonwikibot.repos.world_3.atom_collider.atom_rules_facts import (
    ONLY,
    AtomRulesFacts,
)
from idleonwikibot.repos.world_6.compass.compass_upgrade import CompassUpgrade

#: The feature each opening source belongs to, by the game's code block.
FEATURES = {
    "Windwalker": "Compass",
    "JellyOperation": "Jelly Operation",
    "Minehead": "Minehead",
    "SushiStuff": "Sushi Station",
    "MenagerieStuff": "Luminous Menagerie",
}


def _compass(source: Source, number: int) -> Any:
    return source.repo(CompassUpgrade).as_list[number]


def _opens(source: Source, one: AtomRuleSource) -> dict[str, Any]:
    opened: dict[str, Any] = {"feature": FEATURES.get(one.block, one.block), "number": one.number}
    if one.bonus == "CompassBonus":
        opened["name"] = spaced(_compass(source, one.number).name)
    return opened


#: ``AtomCost``, read with an atom's level as ``L``.
COST = CostRead(ATOM_COST, "AtomCost", "Atoms[t]")

#: ``AtomCost``'s reductions at none.
NO_REDUCTIONS: dict[str, object] = {
    'GamingStatType("PaletteBonus",35,0)': 0,
    'StampBonusOfTypeX("AtomCost")': 0,
    'AtomCollider("AtomBonuses",9,0)': 0,
    'GamingStatType("SuperBitType",21,0)': 0,
    'Summoning("GrimoireUpgBonus",51,0)': 0,
    'Windwalker("CompassBonus",50,0)': 0,
    'Bubbastuff("BubbaRoG_Bonuses",7,0)': 0,
    "DNSM.h.AlchBubbles.h.Y5": 0,
    "TowerInfo": {8: 0},
    "Tasks": {2: {4: {6: 0}}},
}


def atom_cost(source: Source, position: int, base: float, growth: float, exponent: float) -> RuleCost:
    """What atom ``position`` costs by level, before reductions: the game's ``AtomCost``."""
    lists = {"h": {"AtomInfo": {position: {1: growth, 2: exponent, 3: base}}}}
    return COST.price(source, [position, 0], {**NO_REDUCTIONS, "CustomLists": lists})


#: Where an opening source's feature is explained, where its name is not its page.
LINKS = {"Compass": "Wind Walker#Compass"}


#: The rule that raises every atom's max level past its base.
ATOM_MAX = "AtomCollider.AtomMaxLv"


def _cap(source: Source) -> int | None:
    """Every atom's max level with each source at its most; None where a source has no top
    (a Menagerie boost's levels have none)."""
    most = max_level(source, ATOM_MAX)["most"]
    return None if most is None else round(most)


def _atoms(source: Source) -> list[dict[str, Any]]:
    cap = _cap(source)
    atoms = []
    for position, one in enumerate(source.repo(AtomColliderRepo).as_list):
        base, growth, exponent = float(one.base_cost), float(one.growth_factor), float(one.base_exponent)
        cost = atom_cost(source, position, base, growth, exponent)
        atoms.append({
            "name": spaced(one.name), "text": spaced(one.desc), "perLevel": one.bonus_per_lv,
            "baseCost": base, "costGrowth": growth, "costExponent": exponent,
            "costFormula": cost.formula,
            "totalCost": None if cap is None else cost.total(0, cap),
        })
    return atoms


class AtomCollider(Subject):
    """The atoms, in the collider's order, and the rules that open and cap them."""

    place = Place("Atom Collider")

    # The atoms after the first ones open one at a time: a heading before them
    # names what opens each. A note's file= names an atom's picture, its after=
    # a line under the effect.
    atoms = Table(
        "atom_rows",
        key="name",
        files={"image_file": "{name}.png"},
        values={"cost_head": lambda rows: "style='width: 230px;'|Atoms" + (
            f" to Lvl {rows[0]['max_level']}" if rows and rows[0]["max_level"] is not None else "") if rows else ""},
    )
    max_levels = Table("_no_rows", key="key", notes=False, values="max_level_values")

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def max_level_values(self) -> dict[str, Any]:
        """What raises every atom's max level past its base (:mod:`core.wiki.max_levels`)."""
        return {"atom": max_level(self.source, ATOM_MAX)}

    def atom_rows(self) -> list[dict[str, Any]]:
        rules = self.source.repo(AtomRulesFacts).get(ONLY)
        rules = needs(rules, "the atom_rules code fact")
        named = []
        for rule in rules.opens:
            opened = _opens(self.source, rule)
            feature = opened["feature"]
            link = f"[[{LINKS[feature]}|{feature}]]" if feature in LINKS else f"[[{feature}]]"
            named.append(f"{link} ({opened['name']})" if opened.get("name") else link)
        heading = ("The atoms below open one at a time, in this order, one for each of: " + listed(named)
                   if named else "")
        cap = _cap(self.source)
        out = []
        for at, one in enumerate(_atoms(self.source)):
            later = at >= rules.available
            out.append({
                "name": one["name"], "max_level": cap, "per_level": one["perLevel"], "one_per_level": 1,
                # The player's own total is left out; < is the atom's level.
                "text": re.sub(r"\s*Total bonus:.*$", "", one["text"], flags=re.S).replace("<", "~"),
                "cost_formula": one["costFormula"], "total_cost": one["totalCost"],
                "opened": "later" if later else "first", "opens_heading": heading if later else "",
            })
        return out
