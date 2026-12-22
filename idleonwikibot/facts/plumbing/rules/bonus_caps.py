"""The caps the game puts on its bonuses, wherever its code reads one.

``caps`` holds every place the code holds back an expression that reads a value by a key it writes
out (a block called with a number, an entry of the totals table or of a save list), kept as a rule
to be run (``min(.06, Minehead("UpgradeQTY", 18, 0) / 2e3)``). A cap is written in three ways:

- ``min(cap, expression)`` and ``max(cap, expression)``, the cap a number;
- ``min(raised, expression)``, the cap a number other bonuses add to (``90 + 5 * MainframeBonus(108)``);
- ``cap < expression ? cap : expression``, a choice between the two.

Whether an expression is held back by its cap, or only kept off a floor, is told by running it.

``own`` holds the caps ``FarmingStuffs.ExoticBonusQTY`` puts on one upgrade's own bonus as it fills
the list, after an Organic Label doubles it::

    39 == i && (DNSM.ExoticFarmBon[i] = Math.min(50, DNSM.ExoticFarmBon[i]))

and ``doublers`` each upgrade system's doubler, by the branch it doubles: a Minehead, Sushi Station
or Jelly Operator upgrade on its save list is multiplied (``contains(Spelunk[51], t) ? 2 * ... :
...``); a Palette colour by ``max(1, 1 + (stars + floor(stars / half)))`` for the Black Stars on it,
at most ``most`` (``1 == stars && CanWeDoubleBlackstar && (stars = 2)``). An Organic Label's is the
``organic_labels`` fact's.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import matched_quietly
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.capped import Raised, Reading
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Int, Number
from idleonwikibot.facts.shapes.join import InBranch, Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import dug, rows, table
from idleonwikibot.models.plumbing.rules.bonus_caps import BonusCaps
from idleonwikibot.repos._core.places import Place


def _bounded(bound: str) -> Collect:
    return Collect((f"{bound}($cap, $amount)", f"{bound}($amount, $cap)"), {"cap": Number(), "amount": Reading()},
                   anchor=Name(bound, called=True), least=0)


RAISED = Collect(("min($raised, $amount)", "min($amount, $raised)"), {"raised": Raised(), "amount": Reading()},
                 anchor=Name("min", called=True), least=0)

#: Every choice whose first answer is a number: the few that may be a cap.
CHOICES = "(ternary_expression condition: (binary_expression) consequence: (number)) @choice"
CHOSEN = Collect("$cap < $amount ? $cap : $amount", {"cap": Number(), "amount": Reading()}, least=0)


def _chosen(node: Node, source: bytes) -> Json:
    """Each cap written as a choice, in the code's order."""
    return [one for match in matched_quietly(node, CHOICES) for one in rows(CHOSEN(match["choice"], source))]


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
    caps: dict[tuple[str, str, str], Json] = {}
    for part, bound in {"min": "min", "max": "max", "raised": "min", "chosen": "min"}.items():
        for one in rows(parts, part):
            held: dict[str, Json] = {"raised": one["raised"]} if part == "raised" else {"cap": one["cap"]}
            caps.setdefault((bound, str(held), str(table(one["amount"])["expression"])),
                            {"bound": bound, **held, "rule": one["amount"]})
    own: list[Json] = [{"block": "FarmingStuffs", "key": "ExoticBonusQTY", **one} for one in rows(parts, "own")]
    return {"caps": list(caps.values()), "own": own, "doublers": doublers}


BONUS_CAPS = Fact(
    name="bonus_caps",
    at=WHOLE_FILE,
    about="the caps the game puts on its bonuses, wherever its code reads one",
    read=Join({
        "min": _bounded("min"), "max": _bounded("max"), "raised": RAISED, "chosen": _chosen,
        "own": OWN, "stars": STARS, "most_stars": MOST_STARS,
        **{block: _listed(block) for block in LISTED},
    }, record=_record),
    gives=BonusCaps,
    place=Place("Rules"),
)
