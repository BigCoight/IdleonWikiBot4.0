"""The caps the game puts on an upgrade's amount, wherever its code reads one.

The upgrades are the branches :data:`CAPPED` names, each answering an upgrade's
amount by its number (``Minehead("UpgradeQTY", 3, 0)``), its doubler counted.
Two kinds of cap are read:

- ``caps``: every ``min(cap, expression)`` and ``max(cap, expression)`` in the
  code whose expression reads one of them, kept as a rule to be run
  (``min(.06, Minehead("UpgradeQTY", 18, 0) / 2e3)``); an expression that reads
  other bonuses as well is a cap they share;
- ``own``: a cap ``FarmingStuffs.ExoticBonusQTY`` puts on one upgrade's own
  bonus as it fills the list, after an Organic Label doubles it::

      39 == i && (DNSM.ExoticFarmBon[i] = Math.min(50, DNSM.ExoticFarmBon[i]))

and each doubler (``doublers``), by the branch it doubles: a Minehead, Sushi Station or
Jelly Operator upgrade on its save list is multiplied (``contains(Spelunk[51], t) ? 2 *
... : ...``); a Palette colour by ``max(1, 1 + (stars + floor(stars / half)))`` for the
Black Stars on it, at most ``most`` (``1 == stars && CanWeDoubleBlackstar && (stars =
2)``). An Organic Label's is the ``organic_labels`` fact's.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.gathered import Calling
from idleonwikibot.facts.shapes.holes import HoleType, Int, Number
from idleonwikibot.facts.shapes.join import InBranch, Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import dug, rows, table
from idleonwikibot.models.plumbing.rules.upgrade_caps import UpgradeCaps
from idleonwikibot.repos._core.places import Place

#: The branches that answer an upgrade's amount, by block and key.
CAPPED = frozenset({
    ("FarmingStuffs", "ExoticBonusQTY"),
    ("GamingStatType", "PaletteBonus"),
    ("Minehead", "UpgradeQTY"),
    ("SushiStuff", "UpgradeQTY"),
    ("JellyOperation", "UpgradeQTY"),
})

#: Where a cap is looked for: around each call of one of them.
NEAR = tuple(Literal(key) for key in sorted({key for _block, key in CAPPED}))

#: The capped expression, either side of the cap.
HOLES: dict[str, HoleType] = {"cap": Number(), "amount": Calling(CAPPED)}


def _bounded(bound: str) -> Collect:
    return Collect((f"{bound}($cap, $amount)", f"{bound}($amount, $cap)"), HOLES, anchor=NEAR, least=0)


#: The Exotic Market's own cap on one upgrade's bonus.
OWN = InBranch("FarmingStuffs", "ExoticBonusQTY", Collect(
    "$number == i && (DNSM.h.ExoticFarmBon[i] = min($cap, DNSM.h.ExoticFarmBon[i]))",
    {"number": Int(), "cap": Number()}, least=0,
))


#: The upgrades a save list doubles, by the branch that reads it.
LISTED = ("Minehead", "SushiStuff", "JellyOperation")


def _listed(block: str) -> InBranch:
    return InBranch(block, "UpgradeQTY", Pieces(
        ("engine.contains(Spelunk[$list], round(t)) ? $times * $_ * $_ : $_",),
        holes={"list": Int(), "times": Number()},
    ))


#: A Palette colour's Black Stars, and the most a colour holds.
STARS = InBranch("GamingStatType", "PaletteBonus", Pieces(
    ("max(1, 1 + (Spelunk[$list][r] + floor(Spelunk[$list][r] / $half)))",),
    holes={"list": Int(), "half": Number()},
))
MOST_STARS = Pieces(
    ('1 == Spelunk[$list][$_] && 1 == GamingStatType("CanWeDoubleBlackstar", $_, $_) && (Spelunk[$list][$_] = $most)',),
    holes={"list": Int(), "most": Int()}, anchor=Literal("CanWeDoubleBlackstar"),
)


def _doublers(parts: dict[str, Json]) -> dict[str, Json]:
    """Each doubler's list and most multiplier, by ``<block>.<key>``.

    Raises:
        FactNotFound: If the Palette's two reads name different lists.
    """
    stars, most = table(parts.pop("stars")), table(parts.pop("most_stars"))
    if stars["list"] != most["list"]:
        raise FactNotFound(f"the Palette doubles by Spelunk[{stars['list']}], its click fills Spelunk[{most['list']}]")
    held = dug(most, int, "most")
    found: dict[str, Json] = {"GamingStatType.PaletteBonus": {
        "list": stars["list"], "times": 1 + held + held // dug(stars, float, "half")}}
    for block in LISTED:
        one = table(parts.pop(block))
        found[f"{block}.UpgradeQTY"] = {"list": one["list"], "times": one["times"]}
    return found


def _record(parts: dict[str, Json]) -> Record:
    """Each cap once, by its bound, cap and expression; and each doubler."""
    doublers = _doublers(parts)
    caps: dict[tuple[str, Json, str], Json] = {}
    for bound in ("min", "max"):
        for one in rows(parts, bound):
            amount = one["amount"]
            if not isinstance(amount, dict):
                continue
            rule = {"inputs": amount["inputs"], "expression": amount["expression"]}
            caps.setdefault((bound, one["cap"], str(amount["expression"])), {
                "bound": bound, "cap": one["cap"], "rule": rule, "calls": amount["calls"], "others": amount["others"]})
    own: list[Json] = [{"block": "FarmingStuffs", "key": "ExoticBonusQTY", **one} for one in rows(parts, "own")]
    return {"caps": list(caps.values()), "own": own, "doublers": doublers}


UPGRADE_CAPS = Fact(
    name="upgrade_caps",
    at=WHOLE_FILE,
    about="the caps the game puts on an upgrade's amount, wherever its code reads one",
    read=Join({
        "min": _bounded("min"), "max": _bounded("max"), "own": OWN, "stars": STARS, "most_stars": MOST_STARS,
        **{block: _listed(block) for block in LISTED},
    }, record=_record),
    gives=UpgradeCaps,
    place=Place("Rules"),
)
