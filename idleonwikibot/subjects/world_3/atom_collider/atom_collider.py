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
opens the next, which the table heads the later atoms with, in the order of the
atom each source goes with. A Compass upgrade's name names its atom
("Magnesium Atom"); any other source is named in its atom's text, in the game's
words where its place's name stands (`mention`: "Jelly Operator" for the Jelly
Operation place). A source no atom names follows the rest under its place's name.

The keys the unconverted ``Module:AtomCollider`` reads (baseLevel, maxLevel,
available, opens, atoms) are published beside the declared table until nothing
reads them.
"""

from __future__ import annotations

import re
from operator import itemgetter
from typing import Any

from idleonwikibot.core.text import mention
from idleonwikibot.core.wiki.cost_formula import at as cost_at
from idleonwikibot.core.wiki.max_levels import max_level
from idleonwikibot.core.wiki.rule_formula import CostRead, RuleCost
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, needs
from idleonwikibot.core.wiki.words import listed
from idleonwikibot.facts.world_3.atom_collider.atom_cost_rule import ATOM_COST
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_3.atom_collider.atom_rules import AtomRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_3.atom_collider.atom_collider_repo import AtomColliderRepo
from idleonwikibot.repos.world_3.atom_collider.atom_rules_facts import (
    ONLY,
    AtomRulesFacts,
)
from idleonwikibot.repos.world_6.compass.compass_upgrade import CompassUpgrade

#: The place each opening source belongs to, by the game's code block.
PLACES = {
    "Windwalker": "Compass",
    "JellyOperation": "Jelly Operation",
    "Minehead": "Minehead",
    "SushiStuff": "Sushi Station",
    "MenagerieStuff": "Luminous Menagerie",
}


def _compass(source: Source, number: int) -> Any:
    return source.repo(CompassUpgrade).as_list[number]


def opens_heading(source: Source, rules: AtomRules) -> str:
    """The sources that open the atoms past the first ``available``, linked, in the order of
    the atom each goes with; a source no atom names comes last, under its place's name."""
    later = source.repo(AtomColliderRepo).as_list[rules.available:]
    names, texts = [spaced(one.name) for one in later], [spaced(one.desc) for one in later]
    found: list[tuple[int, str]] = []
    for one in rules.opens:
        place = PLACES.get(one.block, spaced(one.block))
        if one.bonus == "CompassBonus":
            upgrade = spaced(_compass(source, one.number).name)
            # "Magnesium Atom" goes with "Magnesium - Trap Compounder".
            at = mention(names, upgrade.split()[0])
            link = f"[[{LINKS[place]}|{place}]] ({upgrade})"
        else:
            at = mention(texts, place)
            link = f"[[{at[1] if at else place}]]"
        found.append((at[0] if at else len(later), link))
    found.sort(key=itemgetter(0))
    return "Each of the following unlock conditions, in any order, unlocks the next atom in the sequential order of: " + listed(link for _, link in found) if found else ""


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

    # Each source owned opens the next atom: a heading before them names the sources. A note's file= names an atom's picture, its after=
    # a line under the effect.
    atoms = Table(
        "atom_rows",
        key="name",
        files={"image_file": "{name}.png"},
        values={"cost_head": lambda rows: "style='width: 230px;'|Atoms" if rows else ""},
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
        heading = opens_heading(self.source, rules)
        cap = _cap(self.source)
        out = []
        for at, one in enumerate(_atoms(self.source)):
            later = at >= rules.available
            formula: str = one["costFormula"]
            out.append({
                "name": one["name"], "max_level": cap, "per_level": one["perLevel"], "one_per_level": 1,
                # The player's own total is left out; < is the atom's level.
                "text": re.sub(r"\s*Total bonus:.*$", "", one["text"], flags=re.S).replace("<", "~"),
                "cost_formula": formula, "first_cost": cost_at(formula, 0),
                "opened": "later" if later else "first", "opens_heading": heading if later else "",
            })
        return out
