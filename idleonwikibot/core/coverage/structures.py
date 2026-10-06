"""Literal data written into the game's code: the shapes a table would have been.

A body's literal count does not find data. The bodies with the most literals
draw screens -- a drawing handler holds hundreds of positions and timer
lengths -- and ranking by count puts every one of them above the tables hidden
in code. What finds data is its shape, and this module looks for five:

- **an array** of four or more literals, ``[5, 15, 25, 50]``;
- **a packed string**, four or more numbers in one string the game splits,
  ``"5 15 25 50 150 5555"``;
- **a chain**: three or more arms testing one subject against a literal and each
  yielding a literal, as ``a < 5 ? "Grasslands1" : a < 15 ? ...`` or the same as
  ``if`` / ``else if``;
- **a constant**: a rule whose whole answer is one literal;
- **a run** of four or more statements in a row, each setting or passing one
  string.

**Screen positions are not data.** An array or packed string in a handler that
is an even number of whole numbers reaching 100 or more is a list of ``x, y``
pairs and is set aside, counted, as :attr:`Structure.positions`.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from tree_sitter import Node

#: The fewest items an array or packed string needs to be listed.
FEWEST_ITEMS = 4

#: The fewest arms a chain needs to be listed.
FEWEST_ARMS = 3

#: The fewest statements in a run of strings.
FEWEST_STRINGS = 4

#: How much of a structure's source an entry shows.
SAMPLE = 160

#: A string the game splits into numbers.
_PACKED = re.compile(r"^\s*-?\d+(?:\.\d+)?(?:[ ,]+-?\d+(?:\.\d+)?){3,}\s*$")

_COMPARISONS = frozenset({"<", "<=", ">", ">=", "==", "===", "!=", "!=="})


@dataclass(frozen=True, slots=True)
class Structure:
    """One shape of literal data inside one body."""

    #: ``array``, ``packed``, ``chain``, ``constant`` or ``run``.
    kind: str
    #: How many literal values it holds.
    literals: int
    start: int
    end: int
    #: The byte ranges of its literal values.
    spans: tuple[tuple[int, int], ...]
    #: Its source, cut to :data:`SAMPLE` characters.
    sample: str
    #: True for an array or packed string of screen positions.
    positions: bool = False


@dataclass
class _Finder:
    source: bytes
    handler: bool
    found: list[Structure] = field(default_factory=list)
    claimed: set[tuple[int, int]] = field(default_factory=set)

    def text(self, node: Node) -> str:
        return self.source[node.start_byte : node.end_byte].decode("utf-8", "replace")

    def add(self, kind: str, node: Node, literals: list[Node], values: list[str]) -> None:
        self.add_span(kind, node.start_byte, node.end_byte, literals, values)

    def add_span(
        self, kind: str, start: int, end: int, literals: list[Node], values: list[str]
    ) -> None:
        sample = " ".join(self.source[start:end].decode("utf-8", "replace").split())
        self.found.append(
            Structure(
                kind=kind,
                literals=len(values),
                start=start,
                end=end,
                spans=tuple((one.start_byte, one.end_byte) for one in literals),
                sample=sample[:SAMPLE] + ("..." if len(sample) > SAMPLE else ""),
                positions=self.handler and kind in ("array", "packed") and _positions(values),
            )
        )


def find_structures(body: Node, source: bytes, handler: bool, rule: bool = False) -> list[Structure]:
    """Every structure inside ``body``, outermost first, none counted twice.

    Args:
        handler: Whether ``body`` is a handler, where positions are set aside.
        rule: Whether ``body`` is one rule's branch, which can be a constant.
    """
    finder = _Finder(source, handler)
    if rule:
        value = _returned(body)
        if value is not None and _literal(value):
            finder.add("constant", value, [value], [finder.text(value)])
            return finder.found
    stack = [body]
    while stack:
        node = stack.pop()
        key = (node.start_byte, node.end_byte)
        if key in finder.claimed:
            continue
        if node.type == "array":
            _array(finder, node)
        elif node.type == "string":
            _packed(finder, node)
        elif node.type in ("ternary_expression", "if_statement"):
            _chain(finder, node)
        elif node.type == "statement_block":
            _runs(finder, node)
        stack.extend(reversed(node.named_children))
    return finder.found


def _array(finder: _Finder, node: Node) -> None:
    items = node.named_children
    if len(items) >= FEWEST_ITEMS and all(_literal(one) for one in items):
        finder.add("array", node, items, [finder.text(one) for one in items])


def _packed(finder: _Finder, node: Node) -> None:
    content = finder.text(node)[1:-1]
    if _PACKED.match(content):
        finder.add("packed", node, [node], re.split(r"[ ,]+", content.strip()))


def _chain(finder: _Finder, node: Node) -> None:
    subject: str | None = None
    literals: list[Node] = []
    arms: list[Node] = []
    current: Node | None = node
    while current is not None and current.type in ("ternary_expression", "if_statement"):
        arm = _arm(finder, current)
        if arm is None or (subject is not None and arm[0] != subject):
            break
        subject = arm[0]
        literals += arm[1]
        arms.append(current)
        current = _alternative(current)
    if len(arms) >= FEWEST_ARMS:
        # The arms after the first are the same chain, not chains of their own.
        finder.claimed.update((one.start_byte, one.end_byte) for one in arms[1:])
        finder.add("chain", node, literals, [finder.text(one) for one in literals])


def _arm(finder: _Finder, node: Node) -> tuple[str, list[Node]] | None:
    """The subject an arm tests, and its two literals: the test's and the yield's."""
    condition = node.child_by_field_name("condition")
    consequence = node.child_by_field_name("consequence")
    if condition is None or consequence is None:
        return None
    condition = _unwrapped(condition)
    if condition.type != "binary_expression":
        return None
    operator = condition.child_by_field_name("operator")
    left = condition.child_by_field_name("left")
    right = condition.child_by_field_name("right")
    if operator is None or left is None or right is None:
        return None
    if finder.text(operator) not in _COMPARISONS:
        return None
    if _literal(left) == _literal(right):
        return None
    tested, subject = (left, right) if _literal(left) else (right, left)
    yielded = _yielded(consequence)
    if yielded is None:
        return None
    return " ".join(finder.text(subject).split()), [tested, yielded]


def _yielded(node: Node) -> Node | None:
    """The literal an arm yields: the node itself, or one returned or assigned."""
    node = _unwrapped(node)
    if _literal(node):
        return node
    if node.type == "statement_block" and len(node.named_children) == 1:
        node = node.named_children[0]
    returned = _returned(node)
    if returned is not None:
        return returned if _literal(returned) else None
    assigned = _assigned(node)
    return assigned if assigned is not None and _literal(assigned) else None


def _alternative(node: Node) -> Node | None:
    alternative = node.child_by_field_name("alternative")
    if alternative is None:
        return None
    if alternative.type == "else_clause":
        inner = alternative.named_children
        return inner[0] if inner else None
    return _unwrapped(alternative)


def _runs(finder: _Finder, block: Node) -> None:
    statements: list[Node] = []
    strings: list[Node] = []
    for statement in [*block.named_children, None]:
        value = _string_set(statement) if statement is not None else None
        if statement is not None and value is not None:
            statements.append(statement)
            strings.append(value)
            continue
        if len(strings) >= FEWEST_STRINGS:
            finder.add_span(
                "run",
                statements[0].start_byte,
                statements[-1].end_byte,
                strings,
                [finder.text(one) for one in strings],
            )
        statements, strings = [], []


def _string_set(statement: Node) -> Node | None:
    """The string a statement assigns or passes as its one argument, or None."""
    if statement.type != "expression_statement" or not statement.named_children:
        return None
    expression = statement.named_children[0]
    assigned = _assigned(statement)
    if assigned is not None:
        return assigned if assigned.type == "string" else None
    if expression.type == "call_expression":
        arguments = expression.child_by_field_name("arguments")
        named = arguments.named_children if arguments is not None else []
        if len(named) == 1 and named[0].type == "string":
            return named[0]
    return None


def _returned(node: Node) -> Node | None:
    if node.type != "return_statement" or not node.named_children:
        return None
    return _unwrapped(node.named_children[0])


def _assigned(node: Node) -> Node | None:
    if node.type == "expression_statement" and node.named_children:
        node = node.named_children[0]
    if node.type not in ("assignment_expression", "augmented_assignment_expression"):
        return None
    right = node.child_by_field_name("right")
    return _unwrapped(right) if right is not None else None


def _unwrapped(node: Node) -> Node:
    while node.type == "parenthesized_expression" and node.named_children:
        node = node.named_children[0]
    return node


def _literal(node: Node) -> bool:
    node = _unwrapped(node)
    if node.type in ("number", "string"):
        return True
    if node.type == "unary_expression" and node.named_children:
        return node.named_children[0].type == "number"
    return False


def _positions(values: list[str]) -> bool:
    """Whether these values read as ``x, y`` pairs on a screen."""
    try:
        numbers = [float(one) for one in values]
    except ValueError:
        return False
    whole = all(one.is_integer() for one in numbers)
    return whole and len(numbers) % 2 == 0 and max(numbers) >= 100 and min(numbers) >= -100
