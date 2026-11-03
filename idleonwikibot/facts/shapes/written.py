"""Holes that read the code as the bundle writes it, not as the canonical tree
sorts it: a formula in the game's own order, a text spliced from literals
and the names standing between them, and code written with its parts named.
Each is given the bundle (``read_from``).
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.holes import HoleRefused, HoleType
from idleonwikibot.facts.shapes.inside import Around

#: The operators a formula may hold.
ARITHMETIC = frozenset({"+", "-", "*", "/"})


@dataclass(frozen=True, slots=True)
class Formula:
    """Arithmetic, written as the bundle orders it: ``(5000 + 800 * L) * pow(1.25, L)``.

    Read from the bundle's own syntax tree, not the canonical one, which sorts
    operands. A number in exponent form is written out (``5e3`` is ``5000``),
    any other as the code writes it; ``+ - * /`` and ``,`` are spaced;
    ``Math.pow`` is ``pow``. Each code that matches a pattern of ``names`` is
    written as its name: ``{"Holes[12][$_]": "L"}`` writes an amplifier's level
    as ``L``. Anything else -- a call, a string, an unnamed term -- refuses.
    """

    names: tuple[tuple[str, str], ...] = ()

    def read(self, node: Canon) -> str:
        raise HoleRefused("a formula needs the bundle it was matched in")

    def read_from(self, node: Canon, source: bytes) -> str:
        if not source:
            raise HoleRefused("a formula needs the bundle it was matched in")
        # Imported here: the pattern module parses with the shapes' own names.
        from idleonwikibot.core.extract.locate import parse
        from idleonwikibot.facts.shapes.pattern import matches, pattern

        code = source[node.start : node.end]
        tree = parse(code)
        statement = tree.root_node.named_children[0] if tree.root_node.named_children else None
        if statement is None or not statement.named_children:
            raise HoleRefused(f"`{text(node)[:60]}` is not an expression")
        named = [(pattern(one), name) for one, name in self.names]

        def written(one: Node) -> str:
            # Imported here, as above.
            from idleonwikibot.core.logic.canonical import canonical

            if named and one.type not in {"number", "parenthesized_expression"}:
                shaped = canonical(one)
                for wanted, name in named:
                    if matches(wanted, shaped):
                        return name
            raw = code[one.start_byte : one.end_byte].decode("utf-8", "replace")
            if one.type == "number":
                if "e" not in raw:
                    return raw
                value = float(raw)
                return f"{value:g}" if "e" not in f"{value:g}" else f"{value:.0f}"
            if one.type == "parenthesized_expression":
                return f"({written(one.named_children[-1])})"
            if one.type == "binary_expression":
                operator = one.child_by_field_name("operator")
                left, right = one.child_by_field_name("left"), one.child_by_field_name("right")
                symbol = operator.type if operator is not None else ""
                if left is None or right is None or symbol not in ARITHMETIC:
                    raise HoleRefused(f"`{raw[:60]}` is not arithmetic")
                return f"{written(left)} {symbol} {written(right)}"
            if one.type == "unary_expression" and raw.startswith("-"):
                return f"-{written(one.named_children[-1])}"
            if one.type == "call_expression":
                called = one.child_by_field_name("function")
                arguments = one.child_by_field_name("arguments")
                name = code[called.start_byte : called.end_byte].decode() if called is not None else ""
                if name in {"Math.pow", "pow"} and arguments is not None:
                    return f"pow({', '.join(written(arg) for arg in arguments.named_children)})"
            raise HoleRefused(f"`{raw[:60]}` reads more than the formula's names")

        return written(statement.named_children[0])

    def describe(self) -> str:
        return "a formula of " + ", ".join(name for _code, name in self.names)


@dataclass(frozen=True, slots=True)
class Spliced:
    """Code as the bundle writes it, spacing and all, with parts rewritten: each
    code matching a pattern of ``names`` is written as its name; each call of a
    block in ``calls`` by its template, ``{0}`` its first argument as written;
    ``Math.max`` is ``max``; a number in exponent form is written out (``5e3``
    is ``5000``). Any other name, call or string refuses: what is left must be
    arithmetic of the names.
    """

    names: tuple[tuple[str, str], ...] = ()
    calls: tuple[tuple[str, str], ...] = ()

    def read(self, node: Canon) -> str:
        raise HoleRefused("spliced code needs the bundle it was matched in")

    def read_from(self, node: Canon, source: bytes) -> str:
        if not source:
            raise HoleRefused("spliced code needs the bundle it was matched in")
        # Imported here: the pattern module parses with the shapes' own names.
        from idleonwikibot.core.extract.locate import parse
        from idleonwikibot.core.logic.canonical import canonical
        from idleonwikibot.facts.shapes.pattern import matches, pattern

        code = source[node.start : node.end]
        tree = parse(code)
        statement = tree.root_node.named_children[0] if tree.root_node.named_children else None
        if statement is None or not statement.named_children:
            raise HoleRefused(f"`{text(node)[:60]}` is not an expression")
        named = [(pattern(one), name) for one, name in self.names]
        templates = dict(self.calls)

        def raw(one: Node) -> str:
            return code[one.start_byte : one.end_byte].decode("utf-8", "replace")

        def written(one: Node) -> str:
            if one.type not in {"number", "parenthesized_expression"}:
                shaped = canonical(one)
                for wanted, name in named:
                    if matches(wanted, shaped):
                        return name
                if one.type == "call_expression" and shaped.label in templates:
                    arguments = one.child_by_field_name("arguments")
                    given = [written(arg) for arg in arguments.named_children] if arguments is not None else []
                    return templates[shaped.label].format(*given)
            if one.type == "member_expression" and raw(one).startswith("Math."):
                return raw(one)[len("Math."):]
            if one.type == "number":
                if "e" not in raw(one):
                    return raw(one)
                value = float(raw(one))
                return f"{value:g}" if "e" in f"{value:g}" else str(int(value))
            if one.type in {"identifier", "property_identifier", "string", "this"}:
                raise HoleRefused(f"`{raw(one)[:60]}` reads more than the code's names")
            if not one.children:
                return raw(one)
            out, at = [], one.start_byte
            for child in one.children:
                out.append(code[at : child.start_byte].decode("utf-8", "replace"))
                out.append(written(child))
                at = child.end_byte
            out.append(code[at : one.end_byte].decode("utf-8", "replace"))
            return "".join(out)

        return written(statement.named_children[0])

    def describe(self) -> str:
        return "code of " + ", ".join(name for _code, name in self.names)


#: A part of written code and its name: a pattern, its holes, and the name as a
#: template of the holes (``("this._GenINFO[$slot]", {"slot": Int()}, "slot{slot}")``).
type NamedPart = tuple[str, Mapping[str, HoleType], str]


@dataclass(frozen=True, slots=True)
class Written:
    """Code as the bundle writes it, spacing collapsed and brackets around one
    name dropped, with each part matching a pattern of ``names`` written as its
    template, filled with what the part's holes read. Nothing refuses: what no
    pattern names is written as the code writes it.
    """

    names: tuple[NamedPart, ...] = ()

    def read(self, node: Canon) -> str:
        raise HoleRefused("written code needs the bundle it was matched in")

    def read_from(self, node: Canon, source: bytes) -> str:
        if not source:
            raise HoleRefused("written code needs the bundle it was matched in")
        # Imported here: the pattern module parses with the shapes' own names.
        from idleonwikibot.core.extract.locate import parse
        from idleonwikibot.core.logic.canonical import canonical
        from idleonwikibot.facts.shapes.pattern import matches, pattern

        code = source[node.start : node.end]
        statement = next(iter(parse(code).root_node.named_children), None)
        if statement is None or not statement.named_children:
            raise HoleRefused(f"`{text(node)[:60]}` is not an expression")
        lone = {one for one, _holes, _template in self.names if one.startswith("$") and one[1:].isidentifier()}
        named = [(one, None if one in lone else pattern(one), holes, template) for one, holes, template in self.names]

        def name_of(one: Node) -> str | None:
            shaped = canonical(one)
            for said, wanted, holes, template in named:
                for binding in [{said[1:]: shaped}] if wanted is None else matches(wanted, shaped):
                    try:
                        return template.format(**{key: hole.read(binding[key]) for key, hole in holes.items()})
                    except HoleRefused:
                        continue
            return None

        def written(one: Node) -> str:
            swapped = name_of(one) if one.type != "parenthesized_expression" else None
            if swapped is not None:
                return swapped
            if not one.children:
                return code[one.start_byte : one.end_byte].decode("utf-8", "replace")
            out, at = [], one.start_byte
            for child in one.children:
                out += [code[at : child.start_byte].decode("utf-8", "replace"), written(child)]
                at = child.end_byte
            out.append(code[at : one.end_byte].decode("utf-8", "replace"))
            return "".join(out)

        return _bare(" ".join(written(statement.named_children[0]).split()))

    def describe(self) -> str:
        return "code naming " + ", ".join(template for _p, _h, template in self.names)


def _bare(said: str) -> str:
    """Brackets around one name dropped, where they are not a call's: ``(h)`` is ``h``."""
    out, at = [], 0
    while at < len(said):
        if said[at] == "(" and (at == 0 or not (said[at - 1].isalnum() or said[at - 1] in "_.")):
            end = said.find(")", at + 1)
            inner = said[at + 1 : end] if end > at + 1 else ""
            if inner and all(one.isalnum() or one == "_" for one in inner):
                out.append(inner)
                at = end + 1
                continue
        out.append(said[at])
        at += 1
    return "".join(out)


@dataclass(frozen=True, slots=True)
class Loop:
    """The ``for`` loop whose body this hole is, written as a statement a rule
    runs: ``for(<counter's start>;<test>;<step>){<body>}``, the initializer cut
    to the assignment that starts its counter (the minifier folds earlier
    statements into it). A loop whose body does not ``break`` refuses: the
    loop wanted stops on what it finds.
    """

    def read(self, node: Canon) -> str:
        raise HoleRefused("a loop needs the bundle's tree")

    def read_in(self, node: Canon, source: bytes, root: Node) -> str:
        body = root.descendant_for_byte_range(node.start, node.end)
        while body is not None and body.type != "statement_block":
            body = body.parent
        loop = body.parent if body is not None else None
        if body is None or loop is None or loop.type != "for_statement" or loop.child_by_field_name("body") != body:
            raise HoleRefused("not a loop's body")
        if not _breaks(body):
            raise HoleRefused("a loop that never breaks")
        start, test = loop.child_by_field_name("initializer"), loop.child_by_field_name("condition")
        if start is None or test is None:
            raise HoleRefused("a loop without a start or a test")
        last = start.named_children[-1] if start.type == "sequence_expression" else start
        if last.type != "assignment_expression":
            raise HoleRefused("a loop whose start is not its counter's")
        step = loop.child_by_field_name("increment")

        def raw(one: Node | None) -> str:
            return source[one.start_byte : one.end_byte].decode("utf-8", "replace") if one is not None else ""

        return f"for({raw(last)};{raw(test).rstrip(';')};{raw(step)}){raw(body)}"

    def describe(self) -> str:
        return "a loop that breaks"


def _breaks(node: Node) -> bool:
    return node.type == "break_statement" or any(_breaks(one) for one in node.named_children)


@dataclass(frozen=True, slots=True)
class WrittenNumber:
    """A number literal as the bundle writes it: whole where written whole
    (``10`` reads 10), a float otherwise (``3e3`` reads 3000.0), as the
    extraction reads literals."""

    def read(self, node: Canon) -> int | float:
        raise HoleRefused("a written number needs the bundle it was matched in")

    def read_from(self, node: Canon, source: bytes) -> int | float:
        # Imported here: the evaluator's literals are the extraction's own.
        from idleonwikibot.core.extract.evaluate_values import parse_number

        if node.kind != "num" or not source:
            raise HoleRefused(f"`{text(node)[:60]}` is not a number as written")
        return parse_number(source[node.start : node.end].decode())

    def describe(self) -> str:
        return "a number, as written"


@dataclass(frozen=True, slots=True)
class Expression(Around):
    """The largest expression holding the code, as the bundle writes it: no longer
    than ``limit`` bytes, and never past the statement or function it is in."""

    limit: int = 4000

    def read_in(self, node: Canon, source: bytes, root: Node) -> str:
        # Imported here: the anchors read holes, which read this module.
        from idleonwikibot.facts.shapes.anchors import around

        at = root.descendant_for_byte_range(node.start, node.end)
        if at is None:
            raise HoleRefused(f"`{text(node)[:60]}` is not in the bundle's tree")
        held = around(at, self.limit)
        return source[held.start_byte : held.end_byte].decode("utf-8", "replace")
