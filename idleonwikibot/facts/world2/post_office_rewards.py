"""How a post office box picks its reward, read from ``_customBlock_OfficeboxOrders``.

A completed order hands out a reward picked by a loop::

    for (e = 0; 5 > e;) {
        var s = e++;
        if (i = DNSM, n = c.randomInt(1, Math.round(Math.min(start + shipped/(2*every), last))),
            i.h.PostOfficeDN = n, s >= Math.round(rewards[n][2])) break;
    }

so a reward is picked uniformly among those on offer and thrown back until the
attempt reaches the reward's own column 2, the last attempt standing whatever
it drew. The record keeps the loop as the game writes it, to be run by
:mod:`core.logic.run_statements`; the draw's upper bound, which is how many
rewards are on offer after a number of shipments; and the index the reward is
read back at.

**The minifier folds the statements before a loop into its initializer**, and
this loop's carries the order's reward quantities and their random spread,
which the pick never reads. The record keeps the loop with its initializer's
last assignment only, the one that starts the counter, and refuses a loop
whose initializer does not end in one.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import matches, text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.world7.table_rules import function_body
from idleonwikibot.models._core.base import Model

#: The list the rewards are in, and the part of a box's entry that holds them.
REWARDS = "PostOfficePossibleOrders"


def read_post_office_rewards(root: Node, source: bytes) -> Record:
    """``{"inputs", "statements", "picked", "offered"}``.

    Raises:
        FactNotFound: If the pick is not one loop of the shape above.
    """
    body = function_body(root, source, "OfficeboxOrders")
    parameters = body.parent.child_by_field_name("parameters") if body.parent else None
    if parameters is None:
        raise FactNotFound("OfficeboxOrders is not a function")
    loop = _pick(body, source)
    return {
        "inputs": [text_of(one, source) for one in parameters.named_children],
        "statements": [_loop_text(loop, source)],
        "picked": _read_back(body, loop, source),
        "offered": _offered(loop, source),
    }


def _pick(body: Node, source: bytes) -> Node:
    """The loop whose body picks a reward and breaks on acceptance."""
    found = []
    for one in matches(body, "(for_statement body: (statement_block) @body) @loop"):
        text = text_of(one["body"], source)
        if "randomInt" in text and f"{REWARDS}[" in text and "break" in text:
            found.append(one["loop"])
    if len(found) != 1:
        raise FactNotFound(f"{len(found)} loops pick a reward with a break, not one")
    return found[0]


def _loop_text(loop: Node, source: bytes) -> str:
    """The loop, its initializer cut to the assignment that starts its counter."""
    start = loop.child_by_field_name("initializer")
    condition = loop.child_by_field_name("condition")
    body = loop.child_by_field_name("body")
    if start is None or condition is None or body is None:
        raise FactNotFound("the reward pick is not a three-part loop")
    last = start.named_children[-1] if start.type == "sequence_expression" else start
    if last.type != "assignment_expression":
        raise FactNotFound(f"the reward pick starts with `{text_of(last, source)[:60]}`")
    tested = text_of(condition, source).rstrip(";")
    step = loop.child_by_field_name("increment")
    return (f"for({text_of(last, source)};{tested};{text_of(step, source) if step else ''})"
            f"{text_of(body, source)}")


def _offered(loop: Node, source: bytes) -> str:
    """The draw's upper bound: the index of the last reward on offer."""
    bounds = {
        text_of(one["high"], source)
        for one in matches(
            loop,
            "(call_expression function: (member_expression property: (property_identifier) @m)"
            ' arguments: (arguments (_) (_) @high) (#eq? @m "randomInt"))',
        )
    }
    if len(bounds) != 1:
        raise FactNotFound(f"the reward pick draws up to {sorted(bounds)}, not one bound")
    return bounds.pop()


def _read_back(body: Node, loop: Node, source: bytes) -> str:
    """The index the picked reward is read at, just after the loop."""
    for one in matches(body, "(subscript_expression object: (_) @list index: (_) @at)"):
        if one["at"].start_byte < loop.end_byte or one["at"].type == "number":
            continue
        listed = text_of(one["list"], source)
        if listed.endswith("[1]") and f"{REWARDS}[" in listed:
            return text_of(one["at"], source).removeprefix("0|")
    raise FactNotFound("the picked reward is not read after the loop")


class PostOfficeRewardsRecord(Model):
    """The ``post_office_rewards`` record."""

    inputs: list[str]
    statements: list[str]
    picked: str
    offered: str


POST_OFFICE_REWARDS = Fact(
    name="post_office_rewards",
    at=WHOLE_FILE,
    about="how a post office box picks its reward, and how many are on offer",
    read=read_post_office_rewards,
    gives=PostOfficeRewardsRecord,
)
