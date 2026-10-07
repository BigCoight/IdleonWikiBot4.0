"""Print a canonical tree as code, and say where in the print each node lies.

Two orders are printed. :func:`canonical_text` writes sorted operands in their
canonical order, which is what a pattern is compared against and what a
refusal quotes. :func:`drawn` writes them in the order the bundle wrote them,
for a person to read and click, and returns each node's character span in the
printed text. The spans nest exactly as the tree does, so the innermost span
under a click is the node clicked.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field

from idleonwikibot.core.logic.canonical import SYMMETRIC, Canon

#: The operators whose operands canonical order may have sorted.
COMMUTATIVE = frozenset({"+", "*"}) | SYMMETRIC

#: Binding strength of each binary operator; higher binds tighter.
PRECEDENCE = {
    "||": 1, "&&": 2, "|": 3, "^": 4, "&": 5,
    "==": 6, "!=": 6, "===": 6, "!==": 6,
    "<": 7, ">": 7, "<=": 7, ">=": 7, "in": 7, "instanceof": 7,
    "<<": 8, ">>": 8, ">>>": 8, "+": 9, "-": 9, "*": 10, "/": 10, "%": 10, "**": 11,
}  # fmt: skip

#: Binding strength of the expressions that are not binary operators.
LOOSE = {"seq": 0, "assign": 1, "ternary": 1, "function": 1}
UNARY = 12

INDENT = "    "


@dataclass
class Drawn:
    """A printed tree: its text, and the character span of every node in it."""

    text: str
    spans: list[tuple[int, int, Canon]] = field(default_factory=list)


def canonical_text(node: Canon, holes: Mapping[tuple[int, int], str] | None = None) -> str:
    """``node`` with sorted operands in canonical order.

    Args:
        holes: Text to print in place of a literal, by the literal's byte span:
            how a pattern is written from captured code.
    """
    printer = _Printer(source_order=False, holes=holes)
    printer.node(node, 0)
    return "".join(printer.parts)


def drawn(node: Canon) -> Drawn:
    """``node`` in the bundle's order, with every node's span in the text."""
    printer = _Printer(source_order=True)
    printer.node(node, 0)
    return Drawn("".join(printer.parts), printer.spans)


class _Printer:
    """One pass over a tree, writing text and recording spans."""

    def __init__(self, source_order: bool, holes: Mapping[tuple[int, int], str] | None = None) -> None:
        self.source_order = source_order
        self.holes = holes or {}
        self.parts: list[str] = []
        self.length = 0
        self.depth = 0
        self.spans: list[tuple[int, int, Canon]] = []

    def write(self, text: str) -> None:
        self.parts.append(text)
        self.length += len(text)

    def node(self, node: Canon, outer: int) -> None:
        """Write ``node`` where an operator of strength ``outer`` holds it."""
        start = self.length
        if node.children and (node.start, node.end) in self.holes:
            # A hole named for a whole term: the term is written as the hole.
            self.write(self.holes[(node.start, node.end)])
            self.spans.append((start, self.length, node))
            return
        bracketed = _strength(node) < outer
        if bracketed:
            self.write("(")
        getattr(self, f"_{node.kind}", self._other)(node)
        if bracketed:
            self.write(")")
        self.spans.append((start, self.length, node))

    def listed(self, nodes: tuple[Canon, ...] | list[Canon], separator: str = ", ") -> None:
        for position, one in enumerate(nodes):
            if position:
                self.write(separator)
            self.node(one, 1)

    def operands(self, node: Canon) -> tuple[Canon, ...]:
        # Only the operands canonical order sorted are put back; a flipped
        # comparison keeps its canonical sides, or `r > e` would print `e > r`.
        if self.source_order and node.kind == "binary" and node.label in COMMUTATIVE:
            return tuple(sorted(node.children, key=lambda one: one.start))
        return node.children

    def _num(self, node: Canon) -> None:
        self.write(self.holes.get((node.start, node.end), node.label))

    _str = _lit = _name = _attr = _num

    def _member(self, node: Canon) -> None:
        self.node(node.children[0], UNARY + 1)
        self.write(f".{node.label}")

    def _index(self, node: Canon) -> None:
        self.node(node.children[0], UNARY + 1)
        self.write("[")
        self.node(node.children[1], 0)
        self.write("]")

    def _call(self, node: Canon) -> None:
        self.write(f"{node.label}(")
        self.listed(node.children)
        self.write(")")

    def _method(self, node: Canon) -> None:
        self.node(node.children[0], UNARY + 1)
        self.write(f".{node.label}(")
        self.listed(node.children[1:])
        self.write(")")

    def _new(self, node: Canon) -> None:
        self.write(f"new {node.label}(")
        self.listed(node.children)
        self.write(")")

    def _binary(self, node: Canon) -> None:
        strength = PRECEDENCE.get(node.label, 1)
        for position, one in enumerate(self.operands(node)):
            if position:
                self.write(f" {node.label} ")
            # The right of a left-associative operator binds one tighter, so
            # `a - (b - c)` keeps its brackets.
            self.node(one, strength + (1 if position else 0))

    def _unary(self, node: Canon) -> None:
        word = node.label.isalpha()
        self.write(f"{node.label} " if word else node.label)
        self.node(node.children[0], UNARY)

    def _update(self, node: Canon) -> None:
        self.node(node.children[0], UNARY)
        self.write(node.label)

    def _assign(self, node: Canon) -> None:
        self.node(node.children[0], UNARY)
        self.write(f" {node.label} ")
        self.node(node.children[1], 0)

    def _ternary(self, node: Canon) -> None:
        condition, consequence, alternative = node.children
        self.node(condition, 2)
        self.write(" ? ")
        self.node(consequence, 1)
        # Drawn, a chain puts each arm on a line of its own, as a reader lists
        # the bands; the canonical text stays one line, which a refusal quotes.
        if self.source_order and alternative.kind == "ternary":
            self.write("\n" + INDENT * (self.depth + 1) + ": ")
        else:
            self.write(" : ")
        self.node(alternative, 0)

    def _seq(self, node: Canon) -> None:
        self.listed(node.children)

    def _array(self, node: Canon) -> None:
        self.write("[")
        self.listed(node.children)
        self.write("]")

    def _object(self, node: Canon) -> None:
        self.write("{")
        self.listed(node.children)
        self.write("}")

    def _pair(self, node: Canon) -> None:
        self.node(node.children[0], 1)
        self.write(": ")
        self.node(node.children[1], 1)

    def _empty(self, node: Canon) -> None:
        return

    def _jump(self, node: Canon) -> None:
        self.write(node.label)

    def _return(self, node: Canon) -> None:
        self.write("return")
        if node.children:
            self.write(" ")
            self.node(node.children[0], 0)

    def _block(self, node: Canon) -> None:
        self.write("{")
        self.depth += 1
        for one in node.children:
            self.write("\n" + INDENT * self.depth)
            self.node(one, 0)
        self.depth -= 1
        self.write("\n" + INDENT * self.depth + "}")

    def _body(self, node: Canon) -> None:
        """A statement's body: a block as it is, a single statement braced."""
        if node.kind == "block":
            self.node(node, 0)
            return
        self.write("{")
        self.depth += 1
        self.write("\n" + INDENT * self.depth)
        self.node(node, 0)
        self.depth -= 1
        self.write("\n" + INDENT * self.depth + "}")

    def _if(self, node: Canon) -> None:
        condition, consequence, alternative = node.children
        self.write("if (")
        self.node(condition, 0)
        self.write(") ")
        self._body(consequence)
        if alternative.kind != "empty":
            self.write(" else ")
            self._body(alternative)

    def _for(self, node: Canon) -> None:
        initializer, condition, step, body = node.children
        self.write("for (")
        self.node(initializer, 0)
        self.write("; ")
        self.node(condition, 0)
        self.write("; ")
        self.node(step, 0)
        self.write(") ")
        self._body(body)

    def _forin(self, node: Canon) -> None:
        left, right, body = node.children
        self.write("for (")
        self.node(left, 0)
        self.write(f" {node.label} ")
        self.node(right, 0)
        self.write(") ")
        self._body(body)

    def _while(self, node: Canon) -> None:
        condition, body = node.children
        self.write("while (")
        self.node(condition, 0)
        self.write(") ")
        self._body(body)

    def _function(self, node: Canon) -> None:
        params, body = node.children
        self.write("function (")
        self.listed(params.children)
        self.write(") ")
        self._body(body)

    def _other(self, node: Canon) -> None:
        self.write(f"{node.label}(")
        self.listed(node.children)
        self.write(")")


def _strength(node: Canon) -> int:
    if node.kind == "binary":
        return PRECEDENCE.get(node.label, 1)
    if node.kind in LOOSE:
        return LOOSE[node.kind] if node.label != "params" else UNARY + 2
    if node.kind == "unary":
        return UNARY
    return UNARY + 2
