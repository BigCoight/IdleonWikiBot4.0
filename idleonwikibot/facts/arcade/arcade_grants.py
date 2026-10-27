"""What each Arcade bucket reward hands out, read from the code that grants it.

The Arcade screen's ``_customEvent_PachiStuff2`` draws a number per bucket and,
by threshold, runs one branch. Each branch grants its reward and then names it
by setting the reward's id::

    .583 > this._DN3 ? (OptionsListAccount[75] = ... + Math.round(3 + ...), this._TRIGGEREDtext = "a7") : ...
    .88 > this._DN3 ? (givReward("Gfoodcoupon", 1, "arcade"), this._TRIGGEREDtext = "a15") : ...

so a reward id's grant is what its branch does before naming it: an item
(``givReward``), an account slot raised, a currency, gems, money, a picture
placed on the board (the dice), or a portal (the branch first sets
``_TRIGGEREDtext`` to ``d<n>`` and opens it). The Pachinko holes, handled in
the same event, reuse some ids; their grants agree with the buckets'. A reward granted in
several buckets is granted the same way in each; the amounts are the reward
list's (``ArcadeRewardPossibilities``).

**A reward that hands out one of several items picks it by a draw**: the
bucket's own (``.35>this._DN3``, each item ``below`` a threshold, the last
taking the rest up to the branch's ``upper`` bound) or a fresh one
(``.08>c.randomFloat()``, each item at a ``chance`` of what is left).

**Each bucket's draw** (``buckets``): a ball landing in bucket ``n`` runs the
branch ``if ("a<n>" == this._TRIGGEREDtext)``, which draws once and walks a
chain of thresholds, an ``if``/``else`` chain or a conditional chain::

    this._DN3 = c.randomFloat(), .25 > this._DN3 ? (... "a7") : .31 > this._DN3 ? (... "a18") : ...

Each reward named in the chain takes the draw from the threshold before it to
its own (the last to 1), so its chance in that bucket is the code's, whatever
the bucket's panel (``ArcadeRewardPossibilities``) says. A branch that only
proceeds when a further condition holds (``.82 > this._DN3 && -1 == ...``) is
read at its threshold. A bucket with no draw grants its reward outright, from
0 to 1.

What a branch does is read on its canonical tree: each grant is an assignment
or a call a pattern matches.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import matches, text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.nodes import own_text
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.anchors import Name, canonical_of, occurrences
from idleonwikibot.facts.shapes.holes import Int, Number, Text
from idleonwikibot.facts.shapes.links import read_on
from idleonwikibot.models._core.base import Model

#: The event that grants a bucket's reward.
GRANTS = "_customEvent_PachiStuff2"

AT = Number(0, 1)
ITEM = ("givReward($name, $qty, $$$)", {"name": Text(), "qty": Int(0, 10**9)})
#: An item picked by the branch's own draw: ``.35>this._DN3?...givReward("StonePremSTR"``.
BELOW = ("$at > $_._DN3", {"at": AT})
#: An item picked by a fresh draw: ``.08>c.randomFloat()?...givReward("StampC4"``.
FRESH = ("$at > random.randomFloat()", {"at": AT})
SLOT = ("OptionsListAccount[$slot] = $_", {"slot": Int(0, 10**4)})
PORTAL = ("$_._TRIGGEREDtext = $portal", {"portal": Text()})
#: A picture the branch places on the board instead of granting at once.
PLACED = ("addImgInst($picture)", {"picture": Text()})


def _branch(named: Node) -> list[Node]:
    """What runs before ``named`` in its own branch."""
    holder = named.parent
    if holder is not None and holder.type == "sequence_expression":
        items = holder.named_children
        return items[: items.index(named)]
    statement = holder
    while statement is not None and statement.type != "expression_statement":
        statement = statement.parent
    block = statement.parent if statement is not None else None
    if statement is None or block is None or block.type != "statement_block":
        return []
    items = block.named_children
    return items[: items.index(statement)]


def _upper(named: Node) -> float | None:
    """The bucket draw's upper bound for ``named``'s branch: its condition's
    number where the branch is a conditional's consequence, 1 where it is the
    last alternative, None where neither."""
    at = named.parent
    while at is not None and at.type in ("sequence_expression", "parenthesized_expression"):
        child, at = at, at.parent
        if at is not None and at.type == "ternary_expression":
            if at.child_by_field_name("consequence") == child:
                found = read_on(BELOW[0], canonical_of(at.child_by_field_name("condition") or at), BELOW[1])
                return found["at"] if found else None
            return 1.0 if at.child_by_field_name("alternative") == child else None
    return None


def _first_call(arm: Canon) -> Canon:
    """The first thing an arm does: its sequence's first item, or the arm."""
    return arm.children[0] if arm.kind == "seq" and arm.children else arm


def _picks(nodes: list[Canon]) -> tuple[dict[str, float], dict[str, float]]:
    """Each item a draw picks, ``below`` the bucket's draw or at a fresh draw's chance."""
    below: dict[str, float] = {}
    fresh: dict[str, float] = {}
    for one in nodes:
        if one.kind != "ternary" or len(one.children) != 3:
            continue
        item = read_on(ITEM[0], _first_call(one.children[1]), ITEM[1])
        if item is None:
            continue
        if (found := read_on(BELOW[0], one.children[0], BELOW[1])) is not None:
            below[item["name"]] = found["at"]
        elif (found := read_on(FRESH[0], one.children[0], FRESH[1])) is not None:
            fresh[item["name"]] = found["at"]
    return below, fresh


def _found(wanted: tuple[str, dict[str, Any]], nodes: list[Canon]) -> list[dict[str, Any]]:
    return [found for one in nodes if (found := read_on(wanted[0], one, wanted[1])) is not None]


def _grant(before: list[Node]) -> dict[str, object]:
    nodes = sorted((one for node in before for one in canonical_of(node).walk()), key=lambda one: one.start)
    calls = [one for one in nodes if one.kind in ("call", "method")]
    assigned = [one for one in nodes if one.kind == "assign"]
    found: dict[str, object] = {}
    below, fresh = _picks(nodes)
    items: list[dict[str, object]] = []
    for read in _found(ITEM, calls):
        one: dict[str, object] = {"item": read["name"], "qty": read["qty"]}
        if read["name"] in below:
            one["below"] = below[read["name"]]
        if read["name"] in fresh:
            one["chance"] = fresh[read["name"]]
        items.append(one)
    if items:
        found["items"] = items
    slots = sorted({read["slot"] for read in _found(SLOT, assigned)})
    if slots:
        found["slots"] = slots
    if any(one.label == "GemsOwned" or one.value == "GemsOwned" for one in nodes):
        found["gems"] = True
    if any(one.children[0].kind in ("member", "attr") and one.children[0].label == "Money" for one in assigned if one.children):
        found["money"] = True
    currencies = sorted({one.label for one in nodes if one.kind == "member" and one.children
                         and text(one.children[0]) == "CurrenciesOwned.h"})
    if currencies:
        found["currencies"] = currencies
    placed = [str(read["picture"]).removesuffix(".png") for read in _found(PLACED, calls)
              if str(read["picture"]).endswith(".png")]
    if placed:
        found["placed"] = placed[-1]
    portal = [str(read["portal"]) for read in _found(PORTAL, assigned) if _portal_id(str(read["portal"]))]
    if portal:
        found["portal"] = portal[-1]
    return found


#: A bucket's hit: ``"a4" == this._TRIGGEREDtext``, tested by an ``if`` (alone or last in its condition).
HIT = (
    "(binary_expression left: (string (string_fragment) @tier)"
    ' right: (member_expression property: (property_identifier) @field) (#eq? @field "_TRIGGEREDtext")) @test'
)
#: A reward named: ``this._TRIGGEREDtext = "a7"``.
NAMED = (
    "(assignment_expression left: (member_expression property: (property_identifier) @field)"
    ' right: (string (string_fragment) @id) (#eq? @field "_TRIGGEREDtext")) @named'
)


def _reward(said: str) -> bool:
    return said[:1] == "a" and said[1:].isdigit()


def _bare(node: Node | None) -> Node | None:
    """``node`` without the parentheses, ``else`` or block of one statement around it."""
    while node is not None and node.type in ("parenthesized_expression", "else_clause", "expression_statement")             and node.named_children:
        node = node.named_children[0]
    return node


def _threshold(branch: Node) -> float | None:
    """The draw a conditional or ``if`` takes its consequence below, or None."""
    condition = _bare(branch.child_by_field_name("condition"))
    if condition is not None and condition.type == "sequence_expression":
        condition = _bare(condition.named_children[-1])
    operator = condition.child_by_field_name("operator") if condition is not None else None
    if condition is not None and operator is not None and own_text(operator) == "&&":
        condition = _bare(condition.child_by_field_name("left"))
    if condition is None:
        return None
    found = read_on(BELOW[0], canonical_of(condition), BELOW[1])
    return float(found["at"]) if found else None


def _first_draw(node: Node) -> Node | None:
    """The first conditional or ``if`` under ``node``, in reading order, that draws."""
    if node.type in ("ternary_expression", "if_statement") and _threshold(node) is not None:
        return node
    for child in node.named_children:
        if (found := _first_draw(child)) is not None:
            return found
    return None


def _last_named(node: Node | None, source: bytes) -> str | None:
    """The last reward id ``node`` names: the one the player is shown."""
    if node is None:
        return None
    named = [text_of(one["id"], source) for one in matches(node, NAMED)]
    named = [one for one in named if _reward(one)]
    return named[-1] if named else None


def _draws(body: Node, source: bytes) -> list[dict[str, object]]:
    """Each reward a bucket's branch grants, with the part of its draw it takes."""
    branch = _first_draw(body)
    if branch is None:
        whole = _last_named(body, source)
        return [{"reward": whole, "lower": 0.0, "upper": 1.0}] if whole else []
    out: list[dict[str, object]] = []
    lower = 0.0
    while branch is not None and (upper := _threshold(branch)) is not None:
        if (reward := _last_named(branch.child_by_field_name("consequence"), source)) is not None:
            out.append({"reward": reward, "lower": lower, "upper": upper})
        lower = upper
        rest = _bare(branch.child_by_field_name("alternative"))
        if rest is None:
            break
        if rest.type in ("ternary_expression", "if_statement") and _threshold(rest) is not None:
            branch = rest
            continue
        if (reward := _last_named(rest, source)) is not None:
            out.append({"reward": reward, "lower": lower, "upper": 1.0})
        break
    return out


def _tested_by(test: Node) -> Node | None:
    """The ``if`` whose condition ``test`` is, or None where something else tests it."""
    at = test.parent
    while at is not None and at.type in ("parenthesized_expression", "sequence_expression"):
        if at.type == "sequence_expression" and at.named_children[-1] != test and _bare(at.named_children[-1]) != test:
            return None
        test, at = at, at.parent
    return at if at is not None and at.type == "if_statement" and at.child_by_field_name("condition") == test else None


def _buckets(event: Node, source: bytes) -> dict[str, list[dict[str, object]]]:
    found: dict[str, list[dict[str, object]]] = {}
    for one in matches(event, HIT):
        said = text_of(one["tier"], source)
        hit = _tested_by(one["test"])
        if hit is not None and _reward(said) and said[1:] not in found:
            body = hit.child_by_field_name("consequence")
            if body is not None:
                found[said[1:]] = _draws(body, source)
    return {tier: draws for tier, draws in sorted(found.items(), key=lambda kv: int(kv[0])) if draws}


def _portal_id(said: str) -> bool:
    return said[:1] == "d" and said[1:].isdigit()


def read_arcade_grants(root: Node, source: bytes) -> Record:
    """``{"grants": {"<reward id>": {"items", "slots", "currencies", "gems", "money", "placed", "portal"}},
    "buckets": {"<tier>": [{"reward", "lower", "upper"}]}}``.

    Raises:
        FactNotFound: If the grant event is not found once, or a reward id is
            granted two different ways.
    """
    events = [
        body for one in occurrences(root, source, Name(GRANTS))
        if (pair := one.parent) is not None and pair.type == "pair" and pair.child_by_field_name("key") == one
        and (value := pair.child_by_field_name("value")) is not None and value.type == "function_expression"
        and (body := value.child_by_field_name("body")) is not None
    ]
    if len(events) != 1:
        raise FactNotFound(f"{GRANTS} is defined {len(events)} times, not once")
    grants: dict[str, dict[str, object]] = {}
    for one in matches(events[0], NAMED):
        reward = text_of(one["id"], source)
        if reward[:1] != "a" or not reward[1:].isdigit():
            continue
        grant = _grant(_branch(one["named"]))
        if not grant:
            continue
        if len(grant.get("items", [])) > 1:  # type: ignore[arg-type]
            grant["upper"] = _upper(one["named"])
        known = grants.setdefault(reward, grant)
        if {k: v for k, v in known.items() if k not in ("items", "upper")} != {
            k: v for k, v in grant.items() if k not in ("items", "upper")
        }:
            raise FactNotFound(f"reward {reward} is granted two ways: {known} and {grant}")
        if known.get("items") != grant.get("items"):
            raise FactNotFound(f"reward {reward} hands out different items in different buckets")
    if not grants:
        raise FactNotFound(f"{GRANTS} names no reward it grants")
    return {"grants": dict(sorted(grants.items(), key=lambda kv: int(kv[0][1:]))),
            "buckets": _buckets(events[0], source)}


class GrantedItem(Model):
    """An item a reward hands out, and its quantity; ``below`` or ``chance`` where a roll picks it."""

    item: str
    qty: int
    below: float | None = None
    chance: float | None = None


class Grant(Model):
    """What one reward hands out: items, slots, currencies, gems, money, a placed
    item or a portal, as the grant event's branch for it does."""

    items: list[GrantedItem] | None = None
    #: The roll's upper bound, where the items are picked by one.
    upper: float | None = None
    portal: str | None = None
    slots: list[int] | None = None
    placed: str | None = None
    money: bool | None = None
    currencies: list[str] | None = None
    gems: bool | None = None


class Draw(Model):
    """One reward of a bucket's draw: it is granted when the draw falls from ``lower`` to ``upper``."""

    reward: str
    lower: float
    upper: float


class ArcadeGrantsRecord(Model):
    """The ``arcade_grants`` record: each reward's grant, by reward id, and each bucket's draw, by tier."""

    grants: dict[str, Grant]
    #: None on a record read before the draws were.
    buckets: dict[str, list[Draw]] | None = None


ARCADE_GRANTS = Fact(
    name="arcade_grants",
    at=WHOLE_FILE,
    about="what each Arcade bucket reward hands out, from the code that grants it",
    read=read_arcade_grants,
    gives=ArcadeGrantsRecord,
)
