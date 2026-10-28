"""The max levels the game raises past their default, and what raises each.

Each is a branch of a block written as one rounded sum, ``Math.round(<base> +
[<times> *] <Block>("<key>", n, 0) + ...)``: the base, then every source with
the number it is multiplied by (``times``, 1 where the code writes none) and
the most the code lets it add (``cap``, from ``min(cap, ...)``). A
source's name, its system and what it adds are the bonus flow's
(`StatBonusRepo`, :mod:`core.wiki.max_levels`); this reads only the sum.

- ``AtomCollider.AtomMaxLv``: every atom.
- ``CookingR.CookingMealMaxLVlol``: every meal.
- ``Divinity.BlessingMaxLV``: every god's blessing.
- ``FarmingStuffs.LandRank5thColumnMaxLV``: the fifth column of land rank upgrades.
- ``GamingStatType.MaxSnailLV``: the Immortal Snail.

Two more are read as the code writes them:

- ``FarmingStuffs.MarketMaxLV``: a market upgrade's own max (``MarketInfo[i +
  every * t]``, ``every`` upgrades to a market), plus a Research Grid square for
  every upgrade but the exempt ones
  (``$plain == i || $night == t && $nightPlain == i ? floor(own) : floor(grid + own)``).
- The land rank purchase caps an upgrade at ``LandRank5thColumnMaxLV`` only
  where ``(i + 1) % every == 0``: the fifth column.
- ``vault``: an Upgrade Vault upgrade's max. Every upgrade with an own max of
  ``least`` or more, and every one Glimbo trades for, gains a bundle's levels
  (``bundle``, at most ``bundleAdds``); one Glimbo trades for gains a level a
  trade, more where its trade is boosted (``grid`` and ``shop``). Trades have
  no most.
- ``towers``: a Construction tower's max by its base max (``ExtraMaxLvAtom``): the
  wizard towers' atom levels, Gambit bonus and Construct Mastery; the library's and
  the trapper drone's Construct Mastery; the shrines' Menagerie boost, sushi bonus,
  Construct Mastery and more for the later shrines.

The max levels a Menagerie unlock raises are their own fact
(`facts/world_7/luminous_menagerie/menagerie_max_levels.py`), since a build before the Menagerie
has none.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    Record,
)
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.composite import Called, Terms
from idleonwikibot.facts.shapes.holes import Code, Int
from idleonwikibot.facts.shapes.join import InBranch, Join
from idleonwikibot.facts.shapes.pieces import Each, Pieces, Same
from idleonwikibot.facts.shapes.values import dug, entries, rows, table, whole
from idleonwikibot.models._core.max_level_rules import MaxLevelRules, VaultMost
from idleonwikibot.repos._core.places import Place

#: A source: a block called with a key and a number, multiplied or not, or rounded up.
SUM = Terms(kinds=(
    ("$call * $times", {"call": Called(), "times": Int()}),
    ("$times * $call", {"call": Called(), "times": Int()}),
    ("ceil($call)", {"call": Called()}),
    ("min($cap, $call)", {"call": Called(), "cap": Int()}),
    ("$call", {"call": Called()}),
))

#: Each rule, by ``Block.Key`` as the bonus flow names it.
RULES = {
    "AtomCollider.AtomMaxLv": ("AtomCollider", "AtomMaxLv"),
    "CookingR.CookingMealMaxLVlol": ("CookingR", "CookingMealMaxLVlol"),
    "Divinity.BlessingMaxLV": ("Divinity", "BlessingMaxLV"),
    "FarmingStuffs.LandRank5thColumnMaxLV": ("FarmingStuffs", "LandRank5thColumnMaxLV"),
    "GamingStatType.MaxSnailLV": ("GamingStatType", "MaxSnailLV"),
    "FarmingStuffs.ExoticPurchasesAllowed": ("FarmingStuffs", "ExoticPurchasesAllowed"),
}

#: ``Gambit_SummoningDoublersLeft``: the doublers a player holds, less those in use; the sum has no base.
DOUBLERS = InBranch("Holes2", "Gambit_SummoningDoublersLeft", Pieces(
    ("max(0, round($sum - $_))",), holes={"sum": SUM}))


#: ``MarketMaxLV``: the exempt upgrades, and the grid square that raises the rest.
MARKET = InBranch("FarmingStuffs", "MarketMaxLV", Pieces(
    ('$plain == i || $night == t && $nightPlain == i ? floor($_)'
     ' : floor(ResearchStuff("Grid_Bonus", $grid, 0) + $_)',
     Same("CustomLists.h.MarketInfo[round(i + $per * t)][7]")),
    holes={"plain": Int(), "night": Int(), "nightPlain": Int(), "grid": Int(),
           "per": Int()},
))

#: The land rank purchase: an upgrade in every ``every``-th place is capped by the rule.
COLUMN = Pieces(
    ('($_ + 1) % $every == 0 && $_ >= FarmingStuffs("LandRank5thColumnMaxLV", 0, 0)',),
    holes={"every": Int()}, anchor=Literal("LandRank5thColumnMaxLV"),
)


#: ``VaultUpgMaxLV``: a Glimbo-traded upgrade's trades multiplied by one plus a grid square and an
#: Event Shop item where its trade is boosted; a bundle's levels; the own max an upgrade needs for them.
VAULT = InBranch("Summoning", "VaultUpgMaxLV", Pieces(
    ('(ResearchStuff("Grid_Bonus", $grid, 1) + Summoning("EventShopOwned", $shop, 0) + 1) * $_',
     Same("max(0, min($bundleCap, $bundleTimes * $bundle))"),
     "CustomLists.h.UpgradeVault[t][4] >= $least ? $_ : $_"),
    holes={"grid": Int(), "shop": Int(), "bundleCap": Int(), "bundle": Code(),
           "bundleTimes": Int(), "least": Int()},
))


#: A tower's sum: a block call (times a number or not), or an atom's level times a number.
TOWER_SUM = Terms(kinds=(
    ("Atoms[$atom] * $times", {"atom": Int(), "times": Int()}),
    *SUM.kinds,
))

#: ``ExtraMaxLvAtom(base, i)``: what a Construction tower of each base max gains, by its base.
TOWERS = InBranch("WorkbenchStuff", "ExtraMaxLvAtom", Pieces(
    ("t == $wizard ? round($wizardSum) : $_",
     Each('t == $plain ? WorkbenchStuff("ConstMasteryBonus", $plainMastery, 0) : $_'),
     "i >= $from && Spelunk[$store][$currency] > i - $from ? round($shrineSum) : $_",
     Each("t == $bases ? $_ : $_")),
    holes={**{name: Int() for name in ("wizard", "plain", "plainMastery", "from", "store", "currency", "bases")},
           "wizardSum": TOWER_SUM, "shrineSum": TOWER_SUM},
))

#: ``ConstMasteryBonus(key)``: the levels a Construct Mastery line adds once reached, by its key and line.
MASTERY = InBranch("WorkbenchStuff", "ConstMasteryBonus", Pieces(
    (Each("t == $key && $_ >= $_[$line] ? $adds : $_"),
     "(t == $a && $_ >= $_[$la] || t == $b && $_ >= $_[$lb]) ? $both : $_"),
    holes={"key": Int(), "line": Int(), "adds": Int(), "a": Int(), "la": Int(),
           "b": Int(), "lb": Int(), "both": Int()},
))


def _towers(towers: dict[str, Json], mastery: dict[str, Json]) -> list[Record]:
    """Each tower base max and what raises it: ``{"base", "sources"}``, a source one of
    ``{"atom", "times"}``, a block call, ``{"mastery", "line", "adds"}``, or
    ``{"later", "from", "store", "currency"}`` (more for the towers from ``from`` on while a
    Spelunking store holds more than their place past it)."""
    lines: dict[int, tuple[Json, Json]] = {
        **{dug(key, int): (line, adds) for key, line, adds in zip(
            entries(mastery, "key"), entries(mastery, "line"), entries(mastery, "adds"), strict=True)},
        dug(mastery, int, "a"): (mastery["la"], mastery["both"]),
        dug(mastery, int, "b"): (mastery["lb"], mastery["both"]),
    }

    def master(key: int) -> dict[str, Json]:
        if key not in lines:
            raise FactNotFound(f"ExtraMaxLvAtom reads Construct Mastery {key}, which ConstMasteryBonus does not answer")
        return {"mastery": key, "line": lines[key][0], "adds": lines[key][1]}

    def drawn(sum_: dict[str, Json]) -> list[Record]:
        out: list[Record] = []
        for one in rows(sum_, "terms"):
            call = table(one["call"]) if "call" in one else {}
            if "atom" in one:
                out.append({"atom": one["atom"], "times": one["times"]})
            elif call["block"] == "WorkbenchStuff" and call["bonus"] == "ConstMasteryBonus":
                out.append(master(dug(call, int, "number")))
            else:
                out.append({**call, "times": one.get("times", 1)})
        return out

    bases = entries(towers, "bases")
    plain = entries(towers, "plain")
    shrine = [base for base in bases if base not in (towers["wizard"], *plain)]
    if len(shrine) != 1:
        raise FactNotFound(f"ExtraMaxLvAtom's bases {bases} leave {len(shrine)} for the shrines")
    plain_towers: list[Record] = [{"base": base, "sources": [master(dug(key, int))]}
                                  for base, key in zip(plain, entries(towers, "plainMastery"), strict=True)]
    shrine_sum = table(towers["shrineSum"])
    later = shrine_sum["base"]
    return [
        {"base": towers["wizard"], "sources": list(drawn(table(towers["wizardSum"])))},
        *plain_towers,
        {"base": shrine[0], "sources": [
            *drawn(shrine_sum),
            *([{"later": whole(later), "from": towers["from"], "store": towers["store"],
                "currency": towers["currency"]}]
              if later else [])]},
    ]


def _record(parts: dict[str, Json]) -> Record:
    """``{"rules": {rule: {"base": n, "sources": [{block, bonus, number, times}]}}}``.

    Raises:
        FactNotFound: If a rule has no base or no source.
    """
    market, column, vault = table(parts.pop("market")), table(parts.pop("column")), table(parts.pop("vault"))
    doublers = table(parts.pop("doublers"), "sum")
    towers = _towers(table(parts.pop("towers")), table(parts.pop("mastery")))
    rules: dict[str, Json] = {}
    for rule, read in parts.items():
        held = table(read, "sum")
        if held["base"] is None or not held["terms"]:
            raise FactNotFound(f"{rule} is not a base and sources")
        rules[rule] = {
            "base": whole(held, "base"),
            "sources": [{**table(one["call"]), "times": one.get("times", 1),
                         **({"cap": one["cap"]} if "cap" in one else {})} for one in rows(held, "terms")],
        }
    if doublers["base"] is not None or not doublers["terms"]:
        raise FactNotFound("Gambit_SummoningDoublersLeft is not a sum of sources")
    rules["Holes2.Gambit_SummoningDoublersLeft"] = {"base": 0, "sources": [
        {**table(one["call"]), "times": one.get("times", 1)} for one in rows(doublers, "terms")]}
    table(rules["FarmingStuffs.LandRank5thColumnMaxLV"])["every"] = column["every"]
    rules["FarmingStuffs.MarketMaxLV"] = {
        "base": None,
        "sources": [{"block": "ResearchStuff", "bonus": "Grid_Bonus", "number": market["grid"], "times": 1}],
        "exempt": [{"upgrade": market["plain"]}, {"market": market["night"], "upgrade": market["nightPlain"]}],
        "every": market["per"],
    }
    if not str(vault["bundle"]).startswith("BundlesReceived.h."):
        raise FactNotFound(f"the vault reads {vault['bundle']!r}, which is no bundle")
    return {"rules": rules, "towers": list(towers), "vault": {
        "grid": vault["grid"], "shop": vault["shop"], "bundle": str(vault["bundle"]).rsplit(".", 1)[1],
        "bundleAdds": vault["bundleCap"], "least": vault["least"],
    }}


MAX_LEVEL_RULES = Fact(
    name="max_level_rules",
    at=WHOLE_FILE,
    about="the max levels the game raises past their default, and what raises each",
    read=Join({
        **{rule: InBranch(block, key, Pieces(("round($sum)",), holes={"sum": SUM}))
           for rule, (block, key) in RULES.items()},
        "market": MARKET, "column": COLUMN, "vault": VAULT, "doublers": DOUBLERS, "towers": TOWERS, "mastery": MASTERY,
    }, record=_record),
    gives=MaxLevelRules,
    place=Place("Rules"),
)


#: ``VaultUpgMaxLV_most``: levels an Event Shop item adds to every vault upgrade one list names,
#: whether Glimbo trades for it or not. ``VaultUpgMaxLV`` adds it in every branch. A fact of its
#: own: builds before the branch read the rest of ``max_level_rules``.
VAULT_MOST_RULE = Fact(
    name="vault_most_rule",
    at=WHOLE_FILE,
    about="the levels an Event Shop item adds to the vault upgrades a list names",
    read=InBranch("Summoning", "VaultUpgMaxLV_most", Pieces(
        ('engine.contains(CustomLists.h.Research[$list], "" + t) ? $adds * Summoning("EventShopOwned", $shop, 0) : 0',),
        holes={"list": Int(), "adds": Int(), "shop": Int()},
    )),
    gives=VaultMost,
    place=Place("Rules"),
)
