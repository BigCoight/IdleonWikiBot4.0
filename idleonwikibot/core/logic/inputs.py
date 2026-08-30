"""Give a rule's inputs the names somebody worked out for them.

A rule's arguments are the dispatch function's parameters with the first
dropped, and the compiler leaves nothing of them but one letter. A reader
meeting ``save.Ninja[floor(t)]`` has to work out what ``t`` is before
anything else on the page can be read -- and measured on 1.20a, **504 of the 698
`save.` subscripts that look like a loop variable are one of these inputs**, not
a loop variable at all. Naming them is what makes those readable; a span would
be a confident wrong claim about a slot the caller chose.

``overrides/names/logic_inputs.toml`` records the names, each with a verdict. Only a
``confirmed`` one is printed by default; a ``proposed`` one needs
``--with-proposals`` and is marked ``?ninja``, the same mark and the same reason
as a proposed save slot: a proposal that looked confirmed would be worse than the
letter it replaced.

The rename happens on the parse tree rather than over the rendered text, because
only the tree can tell a parameter from a substring: ``t`` appears inside
``save.Tasks``, inside a quoted string, and as a property name, and a text
substitution has to reason about all three. An identifier node is one thing.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from tree_sitter import Node

from idleonwikibot.repos.overrides import PROPOSED, LogicInput, logic_inputs

#: Marks a name nobody has confirmed. Plain text, so it survives a copy-paste
#: out of a wiki page; colour alone would not.
PROPOSAL_MARK = "?"


@dataclass(frozen=True)
class InputNames:
    """The names to show for one rule's inputs, and what they cost."""

    #: Minified parameter to the name to print, for the ones being renamed.
    shown: dict[str, str] = field(default_factory=dict)
    #: How many of those a person has agreed to.
    confirmed: int = 0
    #: How many are marked proposals.
    proposed: int = 0
    #: Parameters that have a recorded name and did not get it, because the
    #: rule assigns to that letter and so uses it for two different things.
    shadowed: tuple[str, ...] = ()


def assigned_names(body: Node) -> set[str]:
    """Every identifier the branch writes to, at any depth.

    A parameter the rule assigns to is a parameter for part of the rule and a
    temporary for the rest -- the compiler reuses its letters freely -- so one
    name cannot stand for both. Walked with an explicit stack for the reason
    every other walk in this codebase is: the bundle nests deeply enough to blow
    Python's recursion limit.
    """
    found: set[str] = set()
    stack = [body]
    while stack:
        node = stack.pop()
        stack.extend(node.children)
        if node.type in ("assignment_expression", "augmented_assignment_expression"):
            left = node.child_by_field_name("left")
            if left is not None and left.type == "identifier":
                found.add(_name(left))
        elif node.type == "variable_declarator":
            name = node.child_by_field_name("name")
            if name is not None and name.type == "identifier":
                found.add(_name(name))
        elif node.type == "update_expression":
            for child in node.named_children:
                if child.type == "identifier":
                    found.add(_name(child))
    return found


@dataclass(frozen=True)
class Shown:
    """Which of a rule's declared inputs the rule actually reads."""

    #: The ones to print, in the signature's order.
    kept: tuple[str, ...] = ()
    #: Of those, the ones the rule goes on to reuse for something else.
    reused: tuple[str, ...] = ()


def shown_inputs(params: tuple[str, ...], body: Node, formula: str) -> Shown:
    """What a rule's `inputs:` header should say.

    A rule's parameters are the *enclosing dispatch function's* signature, so
    every branch of `_customBlock_Breeding(e, t, i, s)` inherits all of them
    whether it touches them or not. Measured on 1.20a, of
    1,947 declared inputs:

    | | |
    | --- | ---: |
    | never appear in their rule at all | **1,303** |
    | read and never written -- a genuine input | 561 |
    | written before ever being read -- the compiler recycling the slot | 50 |
    | read as the input, then reused | 33 |

    The header exists to explain the free variables in a body. A name that
    never appears in the body explains nothing, and a name the rule
    writes before reading was never the caller's argument -- in
    `Breeding.ShinyBonusS`, `t` is `for t in range(4)` and the real input is
    `i`. Both are dropped, and a rule left with none prints no header at all,
    which is 493 of the 975.

    A name that *is* read as the input and then reused is kept and flagged: in
    `DungeonCalc.RNGdropID` the whole top of the rule branches on `t` before
    `t = 0` turns it into a counter, so dropping it would say the rule takes
    nothing while it dispatches five ways on its argument.
    """
    written = assigned_names(body)
    kept, reused = [], []
    for param in params:
        if not re.search(rf"(?<![\w.]){re.escape(param)}(?![\w])", formula):
            continue
        if param not in written:
            kept.append(param)
        elif _read_before_written(body, param):
            kept.append(param)
            reused.append(param)
    return Shown(tuple(kept), tuple(reused))


def _read_before_written(body: Node, name: str) -> bool:
    """Whether the rule reads ``name`` before it first writes to it.

    Source order decides it, which is why this is done on the tree: a letter
    read first carried the caller's argument for that stretch, and one written
    first never did.
    """
    nodes, stack = [], [body]
    while stack:
        node = stack.pop()
        nodes.append(node)
        stack.extend(node.children)

    writes: list[int] = []
    targets: set[tuple[int, int]] = set()
    for node in nodes:
        for target in _written_targets(node):
            if _name(target) == name:
                writes.append(node.start_byte)
                targets.add((target.start_byte, target.end_byte))
    if not writes:
        return False
    for node in nodes:
        if node.type != "identifier" or _name(node) != name:
            continue
        if (node.start_byte, node.end_byte) in targets:
            continue
        if node.start_byte < min(writes):
            return True
    return False


def _written_targets(node: Node) -> list[Node]:
    """Every identifier this node writes to."""
    if node.type in ("assignment_expression", "augmented_assignment_expression"):
        left = node.child_by_field_name("left")
        return [left] if left is not None and left.type == "identifier" else []
    if node.type == "variable_declarator":
        name = node.child_by_field_name("name")
        return [name] if name is not None and name.type == "identifier" else []
    if node.type == "update_expression":
        return [c for c in node.named_children if c.type == "identifier"]
    return []


def _name(node: Node) -> str:
    raw = node.text
    return raw.decode("utf-8", "replace") if raw is not None else ""


def names_for(
    rule: str,
    params: tuple[str, ...],
    body: Node,
    with_proposals: bool,
    recorded: dict[tuple[str, str], LogicInput] | None = None,
) -> InputNames:
    """Which of one rule's inputs get a name, and how it is written.

    Args:
        rule: ``Function.Branch``, the key the override file uses.
        params: The rule's inputs, in order.
        body: The branch body, for the shadowing check.
        with_proposals: Whether a name nobody has confirmed may be shown.
        recorded: The override table. Defaults to the loaded one; passed in by
            tests so they need no file on disk.
    """
    table = logic_inputs() if recorded is None else recorded
    if not any((rule, param) in table for param in params):
        # The overwhelming majority of rules. Walking the body for nothing is
        # 1,070 tree walks a run, so the lookup comes first.
        return InputNames()

    written = assigned_names(body)
    shown: dict[str, str] = {}
    confirmed = proposed = 0
    shadowed: list[str] = []
    for param in params:
        entry = table.get((rule, param))
        if entry is None:
            continue
        if param in written:
            shadowed.append(param)
            continue
        if entry.is_confirmed:
            shown[param] = entry.name
            confirmed += 1
        # Only a live proposal is offered behind the flag. A name a person has
        # turned down keeps its `rejected` entry so nothing proposes it again,
        # and printing it under a `?` is the queue growing back.
        elif with_proposals and entry.verdict == PROPOSED:
            shown[param] = f"{PROPOSAL_MARK}{entry.name}"
            proposed += 1
    return InputNames(shown, confirmed, proposed, tuple(shadowed))
