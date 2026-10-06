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

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Noted
from idleonwikibot.core.wiki.cost_formula import floored_below, number, total
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Group, Subject, Table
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


#: Where an opening source's feature is explained, where its name is not its page.
LINKS = {"Compass": "Wind Walker#Compass"}


def _cap(source: Source) -> int:
    rules = source.repo(AtomRulesFacts).get(ONLY)
    assert rules is not None, "the atom_rules code fact is missing: run extract --facts-only"
    return round(rules.max_base + sum(one.times * _most(source, one) for one in rules.max_sources))


def _atoms(source: Source) -> list[dict[str, Any]]:
    cap = _cap(source)
    atoms = []
    for one in source.repo(AtomColliderRepo).as_list:
        base, growth, exponent = float(one.base_cost), float(one.growth_factor), float(one.base_exponent)
        atoms.append({
            "name": _said(one.name), "text": _said(one.desc), "perLevel": one.bonus_per_lv,
            "baseCost": base, "costGrowth": growth, "costExponent": exponent,
            "costFormula": cost_formula(base, growth, exponent),
            "totalCost": total(cost_formula(base, growth, exponent), 0, cap),
        })
    return atoms


def _listed(items: list[str]) -> str:
    """``a``, ``a and b``, ``a, b and c``."""
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


class AtomCollider(Subject):
    """The atoms, in the collider's order, and the rules that open and cap them."""

    # The atoms after the first ones open one at a time: a heading before them
    # names what opens each. A note's file= names an atom's picture, its after=
    # a line under the effect.
    atoms = Table(
        "atom_rows", key="name", caption="Atoms", max_level="max_level", classes="Building",
        group=Group("opened", title="{opens_heading}", style="text-align:center"),
        columns=[
            col.picture("Atom Image", file="{name}.png", id="image", noted=Noted("file")),
            col.plain("Name", "name"),
            # { is the bonus per level and ~ the atom's level, 1 a level.
            col.text("Effect", "text", id="effect", fill={
                "{": col.per_level(field="per_level"), "~": col.per_level(field="one_per_level"),
            }, under=[col.plain(noted=Noted("after"))]),
            # Typed a level, the atoms it costs: the formula, before reductions.
            col.costs(lambda rows: f"style='width: 230px;'|Atoms to Lvl {rows[0]['max_level']}" if rows else "",
                      id="cost", formula="cost_formula", max="max_level", unit="x Atoms", note="Before reductions.",
                      today=col.amount(field="total_cost", before="{{Icons|Atoms}} ")),
        ],
    )

    def atom_rows(self) -> list[dict[str, Any]]:
        rules = self.source.repo(AtomRulesFacts).get(ONLY)
        assert rules is not None
        named = []
        for rule in rules.opens:
            opened = _opens(self.source, rule)
            feature = opened["feature"]
            link = f"[[{LINKS[feature]}|{feature}]]" if feature in LINKS else f"[[{feature}]]"
            named.append(f"{link} ({opened['name']})" if opened.get("name") else link)
        heading = ("The atoms below open one at a time, in this order, one for each of: " + _listed(named)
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

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:AtomCollider`` reads until its table is drawn from ``_tables``."""
        rules = self.source.repo(AtomRulesFacts).get(ONLY)
        assert rules is not None, "the atom_rules code fact is missing: run extract --facts-only"
        return {
            "baseLevel": rules.max_base,
            "maxLevel": _cap(self.source),
            "available": rules.available,
            "opens": [_opens(self.source, one) for one in rules.opens],
            "atoms": _atoms(self.source),
        }
