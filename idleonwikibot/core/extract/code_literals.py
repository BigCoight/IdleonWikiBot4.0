"""The shapes in which the game writes a table as literals in its code.

Some of the game's tables are in no data section: a threshold chain inside a
dispatch branch, a list an actor builds by ``push`` when it starts, a string
passed straight to the dialogue box. Each family that needs one is a
:class:`~core.extract.facts.Fact` of its own; this module holds the readers
they share, so a shape is read one way wherever it appears.

**Everything here reads the syntax tree.** A branch is found by
:func:`core.logic.dispatch.scan`, the walker the logic corpus uses, and an
anchor by a tree-sitter query, which runs over the whole bundle in about two
seconds where a walk in Python takes twice that. Nothing matches text.

**A reader refuses what it does not recognise.** Every one raises
:class:`~core.extract.facts.FactNotFound` when the code is not in the shape it
reads, naming what it found instead: a chain with a step it cannot read would
publish a table short of that step, and nothing downstream could tell.

**An actor's scratch list names nothing by its index.** ``_GenINFO`` is a list
every actor builds for itself, 30,601 times in 1.22, and ``_GenINFO[95]`` is a
monster type in one actor and a skill-mastery template in another. A list is
read here only inside the prototype of the one behaviour class that both
writes it and reads it -- see :func:`behaviour_prototype`.
"""

from __future__ import annotations

import json
import os
from bisect import bisect_right
from collections.abc import Callable
from functools import cache
from typing import Any

from tree_sitter import Node, Query, QueryCursor, QueryError

from idleonwikibot.core.extract.errors import UnknownIdentifier, UnsupportedConstruct
from idleonwikibot.core.extract.evaluate import Evaluator, parse_number, unescape
from idleonwikibot.core.extract.facts import FactNotFound, is_remembered, remembered
from idleonwikibot.core.extract.locate import JAVASCRIPT, Definition
from idleonwikibot.core.extract.reading import log
from idleonwikibot.core.logic.dispatch import scan
from idleonwikibot.paths import GENERATED_ROOT

#: A literal the game writes: a string, or a number.
Literal = str | int | float


def text_of(node: Node, source: bytes) -> str:
    """The source text a node spans."""
    text = source[node.start_byte : node.end_byte].decode("utf-8", "replace")
    log(node, text)
    return text


def tokens(node: Node, source: bytes) -> list[str]:
    """The text of each leaf under ``node``, in the code's order: what a test on
    how a node is written reads, in place of a pattern over its text."""
    found: list[str] = []
    stack = [node]
    while stack:
        one = stack.pop()
        if one.child_count == 0:
            found.append(source[one.start_byte : one.end_byte].decode("utf-8", "replace"))
        else:
            stack.extend(reversed(one.children))
    return found


def holds_token(node: Node, source: bytes, part: str) -> bool:
    """Whether a leaf under ``node`` holds ``part`` in its text: a name or a
    string it is written with."""
    return any(part in one for one in tokens(node, source))


#: One leaf a run names: its text, any leaf (``None``), or a test on the text.
Piece = str | None | Callable[[str], bool]
#: Leaves written one after another.
Run = tuple[Piece, ...]


def _piece_fits(piece: Piece, token: str, how: str) -> bool:
    """Whether ``token`` is ``piece``: ``how`` is ``"whole"``, or ``"ends"``,
    ``"starts"`` or ``"holds"`` for a piece at a run's edge, which may be part
    of a longer name."""
    if piece is None:
        return True
    if callable(piece):
        return piece(token)
    if how == "ends":
        return token.endswith(piece)
    if how == "starts":
        return token.startswith(piece)
    if how == "holds":
        return piece in token
    return token == piece


def _run_at(run: Run, written: list[str], at: int, anchored: bool) -> bool:
    if at + len(run) > len(written):
        return False
    for offset, piece in enumerate(run):
        token = written[at + offset]
        if len(run) == 1:
            how = "starts" if anchored else "holds"
        elif offset == 0:
            how = "whole" if anchored else "ends"
        elif offset == len(run) - 1:
            how = "starts"
        else:
            how = "whole"
        if not _piece_fits(piece, token, how):
            return False
    return True


def _leading(node: Node, source: bytes, count: int) -> list[str]:
    """The text of the first ``count`` leaves under ``node``."""
    found: list[str] = []
    stack = [node]
    while stack and len(found) < count:
        one = stack.pop()
        if one.child_count == 0:
            found.append(source[one.start_byte : one.end_byte].decode("utf-8", "replace"))
        else:
            stack.extend(reversed(one.children))
    return found


def written(node: Node, source: bytes, *runs: Run, anchored: bool = False) -> bool:
    """Whether ``node`` is written with each run of leaves, in order, anything
    between them: ``Math.min(2, ... KillroyDMG`` is
    ``("Math", ".", "min", "(", "2", ","), ("KillroyDMG",)``. ``anchored``: the
    first run starts the node. A run's edge pieces may be part of a longer
    name, as a name a run ends with may go on (``_customBlock_KillroyDMG``)."""
    if anchored and runs and not _run_at(runs[0], _leading(node, source, len(runs[0])), 0, True):
        return False
    leaves = tokens(node, source)
    at = 0
    for number, run in enumerate(runs):
        first = anchored and number == 0
        if first:
            if not _run_at(run, leaves, 0, True):
                return False
            at = len(run)
            continue
        start = next((one for one in range(at, len(leaves)) if _run_at(run, leaves, one, False)), None)
        if start is None:
            return False
        at = start + len(run)
    return True


def find_written(root: Node, source: bytes, kinds: tuple[str, ...], *runs: Run, anchored: bool = False) -> list[Node]:
    """Every node of ``kinds`` under ``root`` written with ``runs`` (see
    :func:`written`), in the code's order. The nodes are found from where the
    runs' longest name is written, not by walking the tree."""
    names = [piece for run in runs for piece in run if isinstance(piece, str) and piece[:1].isalnum()]
    if not names:
        raise ValueError("written runs need a name to find them by")
    needle = max(names, key=len).encode()
    found: dict[tuple[int, int], Node] = {}
    checked: set[tuple[int, int]] = set()
    at = source.find(needle, root.start_byte, root.end_byte)
    while at != -1:
        node = root.descendant_for_byte_range(at, at + len(needle))
        while node is not None and root.start_byte <= node.start_byte and node.end_byte <= root.end_byte:
            span = (node.start_byte, node.end_byte)
            if node.type in kinds and span not in checked:
                checked.add(span)
                if written(node, source, *runs, anchored=anchored):
                    found[span] = node
            if node == root:
                break
            node = node.parent
        at = source.find(needle, at + 1, root.end_byte)
    return [found[span] for span in sorted(found)]


def unwrapped(node: Node) -> Node:
    """The node inside any parentheses around it."""
    while node.type == "parenthesized_expression" and node.named_children:
        node = node.named_children[-1]
    return node


def literal(node: Node, source: bytes) -> Literal:
    """A string or number literal's value.

    Raises:
        FactNotFound: If the node is anything else. A computed value is not a
            literal, and reading it as one would publish its source text.
    """
    node = unwrapped(node)
    value: Literal
    if node.type == "string":
        value = unescape(text_of(node, source)[1:-1])
    elif node.type == "number":
        value = parse_number(text_of(node, source))
    elif node.type == "unary_expression" and text_of(node, source).startswith("-"):
        inner = literal(node.named_children[-1], source)
        if isinstance(inner, str):
            raise FactNotFound(f"`{text_of(node, source)}` is not a literal")
        value = -inner
    else:
        raise FactNotFound(f"`{text_of(node, source)[:80]}` is not a literal")
    log(node, value)
    return value


@cache
def _compiled(pattern: str) -> Query:
    return Query(JAVASCRIPT, pattern)


def query(root: Node, pattern: str) -> dict[str, list[Node]]:
    """Every capture of a tree-sitter query under ``root``, by capture name.

    Run once per pattern and node while a facts pass is :func:`remembering`:
    one query over the whole bundle takes seconds, and the whole-file readers
    ask many of the same ones.
    """
    found: dict[str, list[Node]] = remembered(
        ("query", pattern, root.type, root.start_byte, root.end_byte),
        lambda: QueryCursor(_compiled(pattern)).captures(root),
    )
    return {name: list(nodes) for name, nodes in found.items()}


def matches(root: Node, pattern: str) -> list[dict[str, Node]]:
    """Every match of a tree-sitter query under ``root``, one capture each.

    Per match rather than per capture name: the capture lists of a pattern
    whose matches nest are each in document order, and zipping them pairs one
    match's first capture with another's second. Shared within a pass as
    :func:`query` is.
    """
    found = matched_quietly(root, pattern)
    for one in found:
        for node in one.values():
            log(node, node.text.decode("utf-8", "replace") if node.text is not None else None)
    return [dict(one) for one in found]


def matched_quietly(root: Node, pattern: str) -> list[dict[str, Node]]:
    """:func:`matches` without logging what it found, for a helper whose
    matches are not values a fact reads (a table of definitions, of aliases).
    The list is shared: copy it before changing it."""
    key = _matches_key(root, pattern)
    if is_remembered(key) is False and _is_bundle(root):
        _match_together(root, pattern)
    return remembered(key, lambda: _matched(root, [pattern])[pattern])


#: The patterns facts passes have asked of a whole bundle, kept between runs:
#: the first such question in a pass runs every one of them as one query, one
#: walk of the tree for all (38 patterns on 1.23: 5 s, where one at a time took 83 s).
WHOLE_BUNDLE_QUERIES = GENERATED_ROOT / "cache" / "whole_bundle_queries.json"

#: Every string literal's text: matched with the others, it is the string index.
FRAGMENTS = "(string (string_fragment) @s)"

#: The smallest tree read as a whole bundle; a pattern parsed to match is far smaller.
_BUNDLE = 1_000_000


def _is_bundle(root: Node) -> bool:
    return root.parent is None and root.end_byte - root.start_byte > _BUNDLE


def _matches_key(root: Node, pattern: str) -> tuple[Any, ...]:
    return ("matches", pattern, root.type, root.start_byte, root.end_byte)


def _matched(root: Node, patterns: list[str]) -> dict[str, list[dict[str, Node]]]:
    """Each pattern's matches under ``root``, from one query holding them all, in
    the order each gives alone."""
    owner: list[str] = []
    for pattern in patterns:
        owner += [pattern] * _compiled(pattern).pattern_count
    found: dict[str, list[dict[str, Node]]] = {pattern: [] for pattern in patterns}
    query = _compiled(patterns[0]) if len(patterns) == 1 else Query(JAVASCRIPT, "\n".join(patterns))
    for index, captures in QueryCursor(query).matches(root):
        if captures:
            found[owner[index]].append({name: nodes[0] for name, nodes in captures.items() if nodes})
    return found


def _match_together(root: Node, pattern: str) -> None:
    """Match ``pattern`` and every pattern asked of a bundle before in one walk,
    and remember each pattern's matches."""
    try:
        known = set(json.loads(WHOLE_BUNDLE_QUERIES.read_text(encoding="utf-8")))
    except (OSError, ValueError):
        known = set()
    if pattern not in known:
        _keep_asked(known | {pattern})
    wanted = [one for one in sorted(known | {pattern, FRAGMENTS}) if not is_remembered(_matches_key(root, one))]
    try:
        found = _matched(root, wanted)
    except QueryError:
        # A pattern kept from an older checkout that this grammar refuses.
        found = {pattern: _matched(root, [pattern])[pattern]}
    for one, matched in found.items():
        remembered(_matches_key(root, one), _constant(matched))


def _constant[T](value: T) -> Callable[[], T]:
    return lambda: value


def _keep_asked(patterns: set[str]) -> None:
    """Write the patterns asked of a bundle, replacing the file whole."""
    WHOLE_BUNDLE_QUERIES.parent.mkdir(parents=True, exist_ok=True)
    temporary = WHOLE_BUNDLE_QUERIES.with_name(f"{WHOLE_BUNDLE_QUERIES.name}.{os.getpid()}")
    temporary.write_text(json.dumps(sorted(patterns), indent=0), encoding="utf-8")
    os.replace(temporary, WHOLE_BUNDLE_QUERIES)


def _strings(root: Node) -> dict[str, list[Node]]:
    """Every string literal under a bundle's root, by its text, in the code's order."""

    def build() -> dict[str, list[Node]]:
        by_text: dict[str, list[Node]] = {}
        for one in matches(root, FRAGMENTS):
            fragment = one["s"]
            if fragment.parent is not None:
                by_text.setdefault((fragment.text or b"").decode("utf-8", "replace"), []).append(fragment.parent)
        return by_text

    return remembered(("strings", root.start_byte, root.end_byte), build)


def strings_equal_to(root: Node, value: str) -> list[Node]:
    """Every string literal under ``root`` whose text is exactly ``value``.

    Under a bundle's root in a pass, read from the index of its strings, in the
    code's order.
    """
    if _is_bundle(root) and is_remembered(("strings", root.start_byte, root.end_byte)) is not None:
        return list(_strings(root).get(value, []))
    escaped = value.replace("\\", "\\\\").replace('"', '\\"')
    captures = query(root, f'((string (string_fragment) @s) (#eq? @s "{escaped}"))')
    return [one.parent for one in captures.get("s", []) if one.parent is not None]


# ----------------------------------------------------------------------
# A dispatch branch


def branch_value(body: Node, source: bytes, key: str) -> Node:
    """The expression a dispatch function returns for ``key``.

    ``body`` is the function's body, as :func:`core.extract.facts.block_body`
    finds it. The branch is located by :func:`core.logic.dispatch.scan`, so a
    branch the logic corpus refuses -- one whose key alone does not decide it
    runs -- is refused here too.

    Raises:
        FactNotFound: If no branch has that key, or it returns nothing.
    """
    function = body.parent
    parameters = function.child_by_field_name("parameters") if function else None
    if parameters is None:
        raise FactNotFound("the block's body is not a function's")
    definition = Definition(
        name="",
        owner="",
        body=body,
        parameters=tuple(text_of(one, source) for one in parameters.named_children),
        offset=body.start_byte,
    )
    for branch in scan(definition, source).taken:
        if branch.key != key:
            continue
        node = branch.body
        while node.type == "statement_block" and len(node.named_children) == 1:
            node = node.named_children[0]
        if node.type == "return_statement" and node.named_children:
            node = node.named_children[0]
        elif not branch.returns_expression:
            raise FactNotFound(f"branch {key!r} does not return a value")
        log(node, text_of(node, source))
        return node
    raise FactNotFound(f"no branch {key!r}")


def function_body(root: Node, source: bytes, block: str) -> Node:
    """The body of ``_customBlock_<block> = function (...) {...}``; the longest if several.

    Raises:
        FactNotFound: If no such function is defined.
    """
    name = f"_customBlock_{block}".encode()
    found: list[Node] = []
    at = source.find(name, root.start_byte, root.end_byte)
    while at != -1:
        named = root.descendant_for_byte_range(at, at + len(name))
        member = named.parent if named is not None else None
        assigned = member.parent if member is not None else None
        right = assigned.child_by_field_name("right") if assigned is not None else None
        body = right.child_by_field_name("body") if right is not None else None
        if (named is not None and named.type == "property_identifier" and named.start_byte == at
                and named.end_byte == at + len(name) and member is not None and member.type == "member_expression"
                and assigned is not None and assigned.type == "assignment_expression"
                and assigned.child_by_field_name("left") == member and right is not None
                and right.type == "function_expression" and body is not None and body.type == "statement_block"):
            found.append(body)
        at = source.find(name, at + 1, root.end_byte)
    if not found:
        raise FactNotFound(f"_customBlock_{block} is not defined as a function")
    return max(found, key=lambda body: body.end_byte - body.start_byte)


# ----------------------------------------------------------------------
# A threshold chain


def threshold_chain(node: Node, source: bytes) -> dict[str, Any]:
    """``5>P?"A":15>P?"B":"C"`` as the value below each threshold, in order.

    Every step compares the same expression ``P`` against a number; the last
    value has no threshold. Returns ``{"reads": P, "steps": [{"below": 5,
    "value": "A"}, ..., {"below": None, "value": "C"}]}``.

    Raises:
        FactNotFound: If a step compares anything but ``number > P`` (or
            ``P < number``), compares a different ``P``, or yields anything but
            a literal.
    """
    steps: list[dict[str, Any]] = []
    reads: str | None = None
    node = unwrapped(node)
    while node.type == "ternary_expression":
        condition = unwrapped(_field(node, "condition"))
        threshold, subject = _compared(condition, source)
        if reads is None:
            reads = subject
        elif subject != reads:
            raise FactNotFound(f"a step compares `{subject}`, not `{reads}`")
        steps.append({"below": threshold, "value": literal(_field(node, "consequence"), source)})
        node = unwrapped(_field(node, "alternative"))
    steps.append({"below": None, "value": literal(node, source)})
    if reads is None:
        raise FactNotFound(f"`{text_of(node, source)[:80]}` is not a chain")
    return {"reads": reads, "steps": steps}


def _compared(condition: Node, source: bytes) -> tuple[float, str]:
    """The number and the expression of ``number > expression``.

    ``12>t||16>t`` is below the larger of the two: either comparison holding
    is the same as the looser one holding.
    """
    if condition.type != "binary_expression":
        raise FactNotFound(f"`{text_of(condition, source)[:80]}` is not a comparison")
    left, right = _field(condition, "left"), _field(condition, "right")
    operator = text_of(_field(condition, "operator"), source)
    if operator == "||":
        (low, first), (high, second) = (
            _compared(unwrapped(left), source),
            _compared(unwrapped(right), source),
        )
        if first != second:
            raise FactNotFound(f"`{text_of(condition, source)[:80]}` compares two values")
        return max(low, high), first
    if operator == ">" and unwrapped(left).type == "number":
        return float(parse_number(text_of(unwrapped(left), source))), text_of(right, source)
    if operator == "<" and unwrapped(right).type == "number":
        return float(parse_number(text_of(unwrapped(right), source))), text_of(left, source)
    raise FactNotFound(f"`{text_of(condition, source)[:80]}` is not `number > value`")


def _field(node: Node, name: str) -> Node:
    child = node.child_by_field_name(name)
    if child is None:
        raise FactNotFound(f"a {node.type} with no {name}")
    return child


# ----------------------------------------------------------------------
# A behaviour's own lists


def behaviour_prototypes(root: Node, source: bytes) -> dict[str, Node]:
    """Every behaviour class's methods, by the class's name.

    The bundle declares a behaviour as ``z["scripts.ActorEvents_481"]=ma,
    ma.__name__="scripts.ActorEvents_481", ma.prototype=E(ta.prototype, {...})``;
    the object literal, the last argument of that call, holds the methods.

    **A name is paired with the next prototype assigned to the same variable.**
    The minifier reuses its short names, and most of the bundle is one
    statement, so neither the variable nor the statement identifies a class on
    its own; the declaration order does, because each class assigns its name
    and then its prototype.
    """
    named = matches(
        root,
        "(assignment_expression left: (member_expression object: (identifier) @owner"
        " property: (property_identifier) @p) right: (string (string_fragment) @name)"
        ' (#eq? @p "__name__"))',
    )
    built = matches(
        root,
        "(assignment_expression left: (member_expression object: (identifier) @owner"
        " property: (property_identifier) @p) right: (call_expression arguments:"
        ' (arguments (object) @methods .)) (#eq? @p "prototype"))',
    )
    by_owner: dict[str, list[tuple[int, Node]]] = {}
    for one in built:
        owner, methods = one["owner"], one["methods"]
        by_owner.setdefault(text_of(owner, source), []).append((owner.start_byte, methods))
    prototypes: dict[str, Node] = {}
    for one in named:
        owner, name = one["owner"], one["name"]
        later = [
            (at, methods)
            for at, methods in by_owner.get(text_of(owner, source), [])
            if at > owner.start_byte
        ]
        if later:
            prototypes[text_of(name, source)] = min(later, key=lambda pair: pair[0])[1]
    return prototypes


def behaviour_prototype(root: Node, source: bytes, name: str) -> Node:
    """The object literal holding one behaviour class's methods.

    Raises:
        FactNotFound: If no class of that name is declared in that shape.
    """
    found = behaviour_prototypes(root, source).get(name)
    if found is None:
        raise FactNotFound(f"no prototype declared for {name}")
    return found


def enclosing_behaviour(prototypes: dict[str, Node], node: Node) -> str:
    """The behaviour class whose prototype holds ``node``.

    Raises:
        FactNotFound: If ``node`` is in no behaviour's prototype.
    """
    for name, methods in prototypes.items():
        if methods.start_byte <= node.start_byte and node.end_byte <= methods.end_byte:
            return name
    raise FactNotFound(f"offset {node.start_byte} is in no behaviour's prototype")


def place_of(prototypes: dict[str, Node], node: Node, source: bytes) -> str:
    """``<behaviour>.<method>`` holding ``node``.

    A method is a pair of a behaviour's prototype, or a static block assigned in
    the sequence that names the behaviour
    (``w.__name__="scripts.ActorEvents_266",w._customBlock_OnPlayStart4=function``).
    A function assigned anywhere else is named alone, ``_customBlock_X``, where
    nothing encloses it; ``?`` where not even that does.
    """
    loose: str | None = None
    current = node
    while current.parent is not None:
        parent = current.parent
        if parent.type == "object":
            for name, methods in prototypes.items():
                key = current.child_by_field_name("key") if current.type == "pair" else None
                if methods == parent and key is not None:
                    return f"{name.removeprefix('scripts.')}.{text_of(key, source)}"
        if parent.type == "assignment_expression":
            left, right = parent.child_by_field_name("left"), parent.child_by_field_name("right")
            field = left.child_by_field_name("property") if left is not None else None
            owner = left.child_by_field_name("object") if left is not None else None
            if right is not None and right.type == "function_expression" and field is not None:
                block = text_of(field, source)
                behaviour = _named_before(parent, text_of(owner, source), source) if owner else None
                if behaviour is not None:
                    return f"{behaviour}.{block}"
                loose = loose or block
        current = parent
    return loose or "?"


#: One sequence's ``__name__`` assignments, by variable: the start byte of each
#: and the behaviour it names, in document order.
_Names = dict[str, tuple[list[int], list[str]]]

def _names_in(sequence: Node, source: bytes) -> _Names:
    """The ``__name__`` assignments in a sequence, by variable."""
    names: _Names = {}
    found = sorted(
        matches(
            sequence,
            "((assignment_expression left: (member_expression object: (identifier) @var property:"
            " (property_identifier) @field) right: (string (string_fragment) @name)) @set"
            ' (#eq? @field "__name__"))',
        ),
        key=lambda one: one["set"].start_byte,
    )
    for one in found:
        starts, behaviours = names.setdefault(text_of(one["var"], source), ([], []))
        starts.append(one["set"].start_byte)
        behaviours.append(text_of(one["name"], source).removeprefix("scripts."))
    return names


def _named_before(assignment: Node, variable: str, source: bytes) -> str | None:
    """The behaviour ``<variable>.__name__`` is set to earlier in ``assignment``'s sequence."""
    current = assignment
    while current.parent is not None and current.parent.type == "sequence_expression":
        current = current.parent
    if current.type != "sequence_expression":
        return None
    names: _Names = remembered(("names", current.start_byte, current.end_byte), lambda: _names_in(current, source))
    starts, behaviours = names.get(variable, ([], []))
    before = bisect_right(starts, assignment.start_byte)
    return behaviours[before - 1] if before else None


#: The account-wide list event prizes and drops raise.
ACCOUNT = "OptionsListAccount"


def account_slot(node: Node, source: bytes) -> int | None:
    """``n`` where ``node`` is ``getGameAttribute("OptionsListAccount")[n]``."""
    node = unwrapped(node)
    if node.type != "subscript_expression":
        return None
    target, index = node.child_by_field_name("object"), node.child_by_field_name("index")
    if target is None or index is None or unwrapped(index).type != "number":
        return None
    if not matches(target, f'((string (string_fragment) @s) (#eq? @s "{ACCOUNT}"))'):
        return None
    value = literal(index, source)
    return value if isinstance(value, int) else None


def raised_by(value: Node, slot: int, source: bytes) -> float | None:
    """``k`` where ``value`` is the slot plus a literal ``k``, rounded or not."""
    value = unwrapped(value)
    if value.type == "call_expression":
        arguments = value.child_by_field_name("arguments")
        if arguments is not None and len(arguments.named_children) == 1:
            value = unwrapped(arguments.named_children[0])
    if value.type != "binary_expression":
        return None
    operator = value.child_by_field_name("operator")
    left, right = value.child_by_field_name("left"), value.child_by_field_name("right")
    if operator is None or left is None or right is None or text_of(operator, source) != "+":
        return None
    numbers = matches(left, "((number) @n)")
    if not any(literal(one["n"], source) == slot for one in numbers) or unwrapped(right).type != "number":
        return None
    return float(literal(right, source))


def pushed_lists(prototype: Node, source: bytes, indexes: tuple[int, ...]) -> dict[int, list[Literal]]:
    """``this._GenINFO[n].push(literal)``, per ``n``, in the order pushed.

    Raises:
        FactNotFound: If an index has no pushes in this prototype, or a push of
            it is not a literal: a list half read is a shorter list, which reads
            as the game's.
    """
    pushes = matches(
        prototype,
        "((call_expression function: (member_expression"
        " object: (subscript_expression object: (member_expression object: (this)"
        " property: (property_identifier) @list) index: (number) @at)"
        " property: (property_identifier) @method) arguments: (arguments) @args)"
        ' (#eq? @list "_GenINFO") (#eq? @method "push"))',
    )
    found: dict[int, list[tuple[int, Literal]]] = {index: [] for index in indexes}
    for push in pushes:
        at, args = push["at"], push["args"]
        index = int(parse_number(text_of(at, source)))
        if index not in found:
            continue
        pushed = args.named_children
        if len(pushed) != 1:
            raise FactNotFound(f"a push to _GenINFO[{index}] with {len(pushed)} arguments")
        found[index].append((args.start_byte, literal(pushed[0], source)))
    for index, values in found.items():
        if not values:
            raise FactNotFound(f"nothing is pushed to _GenINFO[{index}]")
    return {index: [value for _at, value in sorted(values)] for index, values in found.items()}


# ----------------------------------------------------------------------
# Running a drawing expression


class DrawEvaluator(Evaluator):
    """Runs one of the game's drawing expressions over lists already read.

    The data evaluator with the three things a drawing expression adds: an
    actor's own fields through ``this``, the ``+=`` it builds text with, and
    the engine's string helpers (``h.string``, ``c.asNumber``,
    ``y.replace``). Anything else is still refused by the evaluator itself.
    """

    def __init__(self, own: dict[str, Any], scope: dict[str, Any]) -> None:
        collectors: dict[str, Callable[..., Any]] = {
            "string": _js_string,
            "asNumber": _as_number,
            "replace": _replace_all,
        }
        super().__init__(scope=scope, collectors=collectors)
        self.own = own

    def _eval_this(self, node: Node) -> Any:
        return self.own

    def _eval_augmented_assignment_expression(self, node: Node) -> Any:
        target = self._field(node, "left")
        operator = text_of_bytes(self._field(node, "operator"))
        if operator != "+=":
            raise self._unsupported(node)
        value = self.evaluate(target)
        addition = self.evaluate(self._field(node, "right"))
        result = _js_string(value) + _js_string(addition) if isinstance(value, str) or isinstance(addition, str) else value + addition
        self._assign(target, result)
        return result


def run_drawing(node: Node, own: dict[str, Any], scope: dict[str, Any]) -> Any:
    """The value a drawing expression produces, or :class:`FactNotFound`.

    Raises:
        FactNotFound: If the expression uses anything the evaluator refuses.
    """
    try:
        return DrawEvaluator(own, scope).evaluate(node)
    except (UnsupportedConstruct, UnknownIdentifier, KeyError, IndexError, TypeError) as error:
        raise FactNotFound(f"the drawing expression does not run: {error}") from error


def text_of_bytes(node: Node) -> str:
    raw = node.text
    return raw.decode("utf-8", "replace") if raw is not None else ""


def _js_string(value: Any) -> str:
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return "null" if value is None else str(value)


def _as_number(value: Any) -> float:
    return float(value)


def _replace_all(text: Any, old: Any, new: Any) -> str:
    """Haxe's ``StringTools.replace``: every occurrence, not the first."""
    return _js_string(text).replace(_js_string(old), _js_string(new))
