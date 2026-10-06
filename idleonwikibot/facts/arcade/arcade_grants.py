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
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import matches, text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The event that grants a bucket's reward.
GRANTS = "_customEvent_PachiStuff2"

ITEM = re.compile(r'givReward\("(\w+)",(\d+)')
#: An item picked by the branch's own draw: ``.35>this._DN3?...givReward("StonePremSTR"``.
BELOW = re.compile(r'(\.?\d+(?:\.\d+)?)>this\._DN3\?(?:\(?\s*)p\._customBlock_givReward\("(\w+)"')
#: An item picked by a fresh draw: ``.08>c.randomFloat()?...givReward("StampC4"``.
FRESH = re.compile(r'(\.?\d+(?:\.\d+)?)>c\.randomFloat\(\)\?(?:\(?\s*)p\._customBlock_givReward\("(\w+)"')
#: The branch's own upper bound on the bucket's draw: ``.41>this._DN3?(...)``.
UPPER = re.compile(r'^(\.?\d+(?:\.\d+)?)>this\._DN3')
SLOT = re.compile(r'getGameAttribute\("OptionsListAccount"\)\[(\d+)\]=')
PORTAL = re.compile(r'_TRIGGEREDtext="(d\d+)"')
CURRENCY = re.compile(r'CurrenciesOwned"\)\.h\.(\w+)')
MONEY = re.compile(r'\.h\.Money=')
#: A picture the branch places on the board instead of granting at once.
PLACED = re.compile(r'addImgInst\("(\w+)\.png"\)')


def _branch(named: Node, source: bytes) -> str:
    """The text of what runs before ``named`` in its own branch."""
    holder = named.parent
    if holder is not None and holder.type == "sequence_expression":
        items = holder.named_children
        return ",".join(text_of(one, source) for one in items[: items.index(named)])
    statement = holder
    while statement is not None and statement.type != "expression_statement":
        statement = statement.parent
    block = statement.parent if statement is not None else None
    if statement is None or block is None or block.type != "statement_block":
        return ""
    items = block.named_children
    return ";".join(text_of(one, source) for one in items[: items.index(statement)])


def _upper(named: Node, source: bytes) -> float | None:
    """The bucket draw's upper bound for ``named``'s branch: its condition's
    number where the branch is a conditional's consequence, 1 where it is the
    last alternative, None where neither."""
    at = named.parent
    while at is not None and at.type in ("sequence_expression", "parenthesized_expression"):
        child, at = at, at.parent
        if at is not None and at.type == "ternary_expression":
            if at.child_by_field_name("consequence") == child:
                found = UPPER.match(text_of(at.child_by_field_name("condition") or at, source))
                return float(found.group(1)) if found else None
            return 1.0 if at.child_by_field_name("alternative") == child else None
    return None


def _grant(before: str) -> dict[str, object]:
    found: dict[str, object] = {}
    below = {name: float(at) for at, name in BELOW.findall(before)}
    fresh = {name: float(at) for at, name in FRESH.findall(before)}
    items: list[dict[str, object]] = []
    for name, qty in ITEM.findall(before):
        one: dict[str, object] = {"item": name, "qty": int(qty)}
        if name in below:
            one["below"] = below[name]
        if name in fresh:
            one["chance"] = fresh[name]
        items.append(one)
    if items:
        found["items"] = items
    slots = sorted({int(one) for one in SLOT.findall(before)})
    if slots:
        found["slots"] = slots
    if "GemsOwned" in before:
        found["gems"] = True
    if MONEY.search(before):
        found["money"] = True
    currencies = sorted(set(CURRENCY.findall(before)))
    if currencies:
        found["currencies"] = currencies
    placed = PLACED.findall(before)
    if placed:
        found["placed"] = placed[-1]
    portal = PORTAL.findall(before)
    if portal:
        found["portal"] = portal[-1]
    return found


def read_arcade_grants(root: Node, source: bytes) -> Record:
    """``{"grants": {"<reward id>": {"items", "slots", "currencies", "gems", "money", "placed", "portal"}}}``.

    Raises:
        FactNotFound: If the grant event is not found once, or a reward id is
            granted two different ways.
    """
    events = [one["body"] for one in matches(
        root, "((pair key: (property_identifier) @name value: (function_expression body: (_) @body))"
        f' (#eq? @name "{GRANTS}"))')]
    if len(events) != 1:
        raise FactNotFound(f"{GRANTS} is defined {len(events)} times, not once")
    grants: dict[str, dict[str, object]] = {}
    for one in matches(
        events[0],
        "(assignment_expression left: (member_expression property: (property_identifier) @field)"
        ' right: (string (string_fragment) @id) (#eq? @field "_TRIGGEREDtext") (#match? @id "^a[0-9]+$")) @named',
    ):
        reward = text_of(one["id"], source)
        grant = _grant(_branch(one["named"], source))
        if not grant:
            continue
        if len(grant.get("items", [])) > 1:  # type: ignore[arg-type]
            grant["upper"] = _upper(one["named"], source)
        known = grants.setdefault(reward, grant)
        if {k: v for k, v in known.items() if k not in ("items", "upper")} != {
            k: v for k, v in grant.items() if k not in ("items", "upper")
        }:
            raise FactNotFound(f"reward {reward} is granted two ways: {known} and {grant}")
        if known.get("items") != grant.get("items"):
            raise FactNotFound(f"reward {reward} hands out different items in different buckets")
    if not grants:
        raise FactNotFound(f"{GRANTS} names no reward it grants")
    return {"grants": dict(sorted(grants.items(), key=lambda kv: int(kv[0][1:])))}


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


class ArcadeGrantsRecord(Model):
    """The ``arcade_grants`` record: each reward's grant, by reward id."""

    grants: dict[str, Grant]


ARCADE_GRANTS = Fact(
    name="arcade_grants",
    at=WHOLE_FILE,
    about="what each Arcade bucket reward hands out, from the code that grants it",
    read=read_arcade_grants,
    gives=ArcadeGrantsRecord,
)
