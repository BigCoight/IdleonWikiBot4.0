"""What a hole in a shape may hold, and the value it reads as.

A hole is a named place in a pattern (``$climbChance``) where the code holds the
value a fact wants. Its type says what may stand there and turns the code into
the value: **a hole whose code is out of range refuses rather than reading**,
so a patch that moves a term into the hole's place -- a tier where a chance
was -- is a refusal naming the hole, not a convincing wrong number.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any, Protocol

from idleonwikibot.core.logic.canonical import Canon, text


class HoleRefused(ValueError):
    """The code in a hole is not what the hole's type allows."""


class HoleType(Protocol):
    """Reads the code in one hole, or refuses it."""

    def read(self, node: Canon) -> Any:
        """The value ``node`` holds.

        Raises:
            HoleRefused: If ``node`` is not this type, or is out of its range.
        """
        ...

    def describe(self) -> str:
        """The type, as a refusal and the capture view name it."""
        ...


def _number(node: Canon) -> float:
    if node.kind != "num" or not isinstance(node.value, float):
        raise HoleRefused(f"`{text(node)[:60]}` is not a number")
    return node.value


@dataclass(frozen=True, slots=True)
class Int:
    """A whole number from ``low`` to ``high``, both included."""

    low: int
    high: int

    def read(self, node: Canon) -> int:
        value = _number(node)
        if not value.is_integer() or not self.low <= value <= self.high:
            raise HoleRefused(f"{node.label} is not {self.describe()}")
        return int(value)

    def describe(self) -> str:
        return f"a whole number from {self.low} to {self.high}"


@dataclass(frozen=True, slots=True)
class Number:
    """Any number from ``low`` to ``high``, both included, read as a float."""

    low: float
    high: float

    def read(self, node: Canon) -> float:
        value = _number(node)
        if not self.low <= value <= self.high:
            raise HoleRefused(f"{node.label} is not {self.describe()}")
        return value

    def describe(self) -> str:
        return f"a number from {self.low:g} to {self.high:g}"


@dataclass(frozen=True, slots=True)
class Chance:
    """A probability strictly between 0 and 1."""

    def read(self, node: Canon) -> float:
        value = _number(node)
        if not 0 < value < 1:
            raise HoleRefused(f"{node.label} is not {self.describe()}")
        return value

    def describe(self) -> str:
        return "a chance in (0, 1)"


@dataclass(frozen=True, slots=True)
class Text:
    """A string literal, read as its value. ``choices``, when given, are the only
    values allowed."""

    choices: tuple[str, ...] = ()

    def read(self, node: Canon) -> str:
        if node.kind != "str" or not isinstance(node.value, str):
            raise HoleRefused(f"`{text(node)[:60]}` is not a string")
        if self.choices and node.value not in self.choices:
            raise HoleRefused(f"{node.label} is not one of {', '.join(self.choices)}")
        return node.value

    def describe(self) -> str:
        return "a string" if not self.choices else f"one of {', '.join(self.choices)}"


@dataclass(frozen=True, slots=True)
class Words:
    """A string literal split on ``separator``: the game's packed lists,
    ``"PEARL_VALUE CLAM_COMRADES ...".split(" ")``. At least ``least`` items."""

    separator: str = " "
    least: int = 1

    def read(self, node: Canon) -> list[str]:
        if node.kind != "str" or not isinstance(node.value, str):
            raise HoleRefused(f"`{text(node)[:60]}` is not a string")
        items = node.value.split(self.separator)
        if len(items) < self.least:
            raise HoleRefused(f"{node.label[:60]} splits into {len(items)}, fewer than {self.least}")
        return items

    def describe(self) -> str:
        return f"a list packed with {self.separator!r}"


@dataclass(frozen=True, slots=True)
class Named:
    """A name: an identifier, a game attribute or a called block's name."""

    def read(self, node: Canon) -> str:
        if node.kind not in {"name", "attr", "call"}:
            raise HoleRefused(f"`{text(node)[:60]}` is not a name")
        return node.label

    def describe(self) -> str:
        return "a name"


@dataclass(frozen=True, slots=True)
class Code:
    """Any code, read as its canonical text."""

    def read(self, node: Canon) -> str:
        return text(node)

    def describe(self) -> str:
        return "any code"


@dataclass(frozen=True, slots=True)
class Raw:
    """Any code, read as the bundle writes it: a rule stored to be run
    (:mod:`core.logic.run_rule`) keeps the bundle's own text, which the patch
    report compares build to build."""

    def read(self, node: Canon) -> str:
        raise HoleRefused("a raw hole needs the bundle it was matched in")

    def read_from(self, node: Canon, source: bytes) -> str:
        if not source:
            raise HoleRefused("a raw hole needs the bundle it was matched in")
        return source[node.start : node.end].decode("utf-8", "replace")

    def describe(self) -> str:
        return "code, as written"


@dataclass(frozen=True, slots=True)
class Calls:
    """Every call of ``block`` keyed ``key`` in the code, read as the numbers they
    pass after the key, in the code's order: a sum of upgrades the game writes
    one call per upgrade (``UpgradeQTY 4 + UpgradeQTY 5 + ...``)."""

    block: str
    key: str

    def read(self, node: Canon) -> list[int]:
        calls = sorted(
            (
                one for one in node.walk()
                if one.kind == "call" and one.label == self.block and len(one.children) > 1
                and one.children[0].kind == "str" and one.children[0].value == self.key
            ),
            key=lambda one: one.start,
        )
        values = []
        for one in calls:
            argument = one.children[1]
            if argument.kind != "num" or not isinstance(argument.value, float) or not argument.value.is_integer():
                raise HoleRefused(f"{self.block}({self.key!r}, `{text(argument)[:40]}`) passes no whole number")
            values.append(int(argument.value))
        if not values:
            raise HoleRefused(f"`{text(node)[:60]}` calls no {self.block}({self.key!r})")
        return values

    def describe(self) -> str:
        return f"the {self.block}({self.key!r}) calls"


@dataclass(frozen=True, slots=True)
class Opening:
    """A text the code writes as a string, or as a string with more joined on:
    ``[the string, whether more follows]``. A line the screen finishes with a
    readout (``"...Next_in_" + TimerDisplay(...)``) is the first kind with more."""

    def read(self, node: Canon) -> list[Any]:
        if node.kind == "str" and isinstance(node.value, str):
            return [node.value, False]
        if node.kind == "binary" and node.label == "+" and node.children and node.children[0].kind == "str":
            return [str(node.children[0].value), True]
        raise HoleRefused(f"`{text(node)[:60]}` is no text")

    def describe(self) -> str:
        return "a text, and whether more is joined on"


@dataclass(frozen=True, slots=True)
class Cases:
    """The whole numbers one term is tested against: ``G == 4 || G == 18 || G == 26``
    reads ``[4, 18, 26]``, in the code's order (``||`` keeps it); a single
    ``G == 4`` reads ``[4]``."""

    def read(self, node: Canon) -> list[int]:
        tests = node.children if node.kind == "binary" and node.label == "||" else (node,)
        terms: set[bytes] = set()
        numbers: list[int] = []
        for test in tests:
            sides = test.children if test.kind == "binary" and test.label in {"==", "==="} else ()
            whole = [
                one for one in sides
                if one.kind == "num" and isinstance(one.value, float) and one.value.is_integer()
            ]
            if len(sides) != 2 or len(whole) != 1:
                raise HoleRefused(f"`{text(test)[:60]}` is not a test against a whole number")
            terms.update(one.digest for one in sides if one is not whole[0])
            numbers.append(int(whole[0].value or 0))
        if len(terms) != 1:
            raise HoleRefused(f"`{text(node)[:60]}` tests more than one term")
        return numbers

    def describe(self) -> str:
        return "the numbers one term is tested against"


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

        def written(one: Any) -> str:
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
class Members:
    """A run of assignments to members of one object, read as the members'
    names in order: ``(StarSignsUnlocked.h.The_Buff_Guy = 1, ...)`` with
    ``of="StarSignsUnlocked.h"`` reads ``["The_Buff_Guy", ...]``. With
    ``value``, every assignment must give that literal."""

    of: str
    value: float | str | None = None

    def read(self, node: Canon) -> list[str]:
        items = node.children if node.kind in {"seq", "block"} else (node,)
        names: list[str] = []
        for one in items:
            if one.kind != "assign" or len(one.children) != 2:
                raise HoleRefused(f"`{text(one)[:60]}` is not an assignment")
            target, given = one.children
            if target.kind != "member" or len(target.children) != 1 or text(target.children[0]) != self.of:
                raise HoleRefused(f"`{text(target)[:60]}` is not a member of {self.of}")
            if self.value is not None and given.value != self.value:
                raise HoleRefused(f"`{text(one)[:60]}` does not give {self.value!r}")
            names.append(target.label)
        return names

    def describe(self) -> str:
        return f"assignments to members of {self.of}"


@dataclass(frozen=True, slots=True)
class FirstSentence:
    """The first text the code assigns to ``target`` that is a sentence -- at
    least ``least`` characters, with a lower-case letter -- in the code's order;
    None where it assigns none. A screen's readouts (``YOU_HAVE_``) are passed
    over."""

    target: str
    least: int = 40

    def read(self, node: Canon) -> str | None:
        assigned = sorted(
            (
                one for one in node.walk()
                if one.kind == "assign" and len(one.children) == 2 and one.children[0].label == self.target
                and one.children[1].kind == "str" and isinstance(one.children[1].value, str)
            ),
            key=lambda one: one.start,
        )
        for one in assigned:
            said = str(one.children[1].value)
            if len(said) >= self.least and any(char.islower() for char in said):
                return said
        return None

    def describe(self) -> str:
        return f"the first sentence assigned to {self.target}"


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

        def raw(one: Any) -> str:
            return code[one.start_byte : one.end_byte].decode("utf-8", "replace")

        def written(one: Any) -> str:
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


@dataclass(frozen=True, slots=True)
class Called:
    """A call of a dispatch block with a key and a number, ``Block("key", n)``
    with any further arguments ``0``: ``{"block", "bonus", "number"}``."""

    def read(self, node: Canon) -> dict[str, Any]:
        arguments = node.children
        if node.kind != "call" or len(arguments) < 2 or arguments[0].kind != "str":
            raise HoleRefused(f"`{text(node)[:60]}` is not a block called with a key and a number")
        number = arguments[1]
        if number.kind != "num" or not isinstance(number.value, float) or not number.value.is_integer():
            raise HoleRefused(f"`{text(node)[:60]}` passes no whole number")
        if any(one.kind != "num" or one.value != 0 for one in arguments[2:]):
            raise HoleRefused(f"`{text(node)[:60]}` passes more than 0 after its number")
        return {"block": node.label, "bonus": arguments[0].value, "number": int(number.value)}

    def describe(self) -> str:
        return "a block called with a key and a number"


def _lone(wanted: str) -> bool:
    """Whether a pattern is one named hole, which takes the whole term."""
    return wanted.startswith("$") and wanted[1:].isidentifier()


def _read_binding(kind: int, binding: Mapping[str, Canon], holes: Mapping[str, Any], source: bytes) -> dict[str, Any] | None:
    """Each hole's value from one binding, ``kind`` beside them; None where a hole refuses."""
    values: dict[str, Any] = {"kind": kind}
    try:
        for name, code in binding.items():
            if name not in holes:
                continue
            hole = holes[name]
            reading = getattr(hole, "read_from", None)
            values[name] = reading(code, source) if reading is not None else hole.read(code)
    except HoleRefused:
        return None
    return values


@dataclass(frozen=True, slots=True)
class Terms:
    """A sum read term by term, in the code's order: ``{"base", "terms"}``, the
    base the sum of its number terms (None where there is none), each other term
    the holes of the first of ``kinds`` -- ``(pattern, holes)`` -- it matches,
    with ``"kind"`` its place in ``kinds``; a pattern that is one hole
    (``"$call"``) takes the whole term. A term no kind reads refuses."""

    kinds: tuple[tuple[str, Mapping[str, Any]], ...]

    def read(self, node: Canon) -> dict[str, Any]:
        return self.read_from(node, b"")

    def read_from(self, node: Canon, source: bytes) -> dict[str, Any]:
        # Imported here: the pattern module parses with the shapes' own names.
        from idleonwikibot.facts.shapes.pattern import matches, pattern

        terms = node.children if node.kind == "binary" and node.label == "+" else (node,)
        base: float | None = None
        read: list[dict[str, Any]] = []
        for term in sorted(terms, key=lambda one: one.start):
            if term.kind == "num" and isinstance(term.value, float):
                base = (base or 0.0) + term.value
                continue
            values = next(
                (
                    one for at, (wanted, holes) in enumerate(self.kinds)
                    for binding in ([{wanted[1:]: term}] if _lone(wanted) else matches(pattern(wanted), term))
                    if (one := _read_binding(at, binding, holes, source)) is not None
                ),
                None,
            )
            if values is None:
                raise HoleRefused(f"the term `{text(term)[:60]}` is none of the kinds read")
            read.append(values)
        return {"base": base, "terms": read}

    def describe(self) -> str:
        return "a sum of " + ", ".join(wanted for wanted, _holes in self.kinds)


@dataclass(frozen=True, slots=True)
class Strings:
    """An array of string literals, read as their values in order."""

    def read(self, node: Canon) -> list[str]:
        if node.kind != "array" or not node.children or any(one.kind != "str" for one in node.children):
            raise HoleRefused(f"`{text(node)[:60]}` is not an array of strings")
        return [str(one.value) for one in node.children]

    def describe(self) -> str:
        return "an array of strings"


@dataclass(frozen=True, slots=True)
class OneOf:
    """Code that is one of several kinds, read as the first kind -- ``(name,
    pattern, holes)`` -- whose pattern matches it and whose holes read:
    ``{"kind": name, **holes}``. A pattern that is one hole takes the whole code.
    Code no kind reads refuses."""

    kinds: tuple[tuple[str, str, Mapping[str, Any]], ...]

    def read(self, node: Canon) -> dict[str, Any]:
        return self.read_from(node, b"")

    def read_from(self, node: Canon, source: bytes) -> dict[str, Any]:
        # Imported here: the pattern module parses with the shapes' own names.
        from idleonwikibot.facts.shapes.pattern import matches, pattern

        for name, wanted, holes in self.kinds:
            bindings = [{wanted[1:]: node}] if _lone(wanted) else matches(pattern(wanted), node)
            for binding in bindings:
                values = _read_binding(0, binding, holes, source)
                if values is not None:
                    values["kind"] = name
                    return values
        raise HoleRefused(f"`{text(node)[:60]}` is none of {', '.join(name for name, _p, _h in self.kinds)}")

    def describe(self) -> str:
        return "one of " + ", ".join(name for name, _pattern, _holes in self.kinds)


@dataclass(frozen=True, slots=True)
class Within:
    """The holes of the first code inside this code, in the code's order, that
    matches ``pattern`` and whose holes read."""

    pattern: str
    holes: Mapping[str, Any]

    def read(self, node: Canon) -> dict[str, Any]:
        return self.read_from(node, b"")

    def read_from(self, node: Canon, source: bytes) -> dict[str, Any]:
        # Imported here: the pattern module parses with the shapes' own names.
        from idleonwikibot.facts.shapes.pattern import matches, pattern

        wanted = pattern(self.pattern)
        for one in sorted(node.walk(), key=lambda one: (one.start, -one.end)):
            for binding in matches(wanted, one):
                values = _read_binding(0, binding, self.holes, source)
                if values is not None:
                    del values["kind"]
                    return values
        raise HoleRefused(f"`{text(node)[:60]}` holds no `{self.pattern[:40]}`")

    def describe(self) -> str:
        return f"code holding {self.pattern}"


@dataclass(frozen=True, slots=True)
class MemberOf:
    """A member of one object, read as the member's name: ``DNSM.h.AlchBubbles.h.W8``
    with ``of="DNSM.h.AlchBubbles.h"`` reads ``"W8"``."""

    of: str

    def read(self, node: Canon) -> str:
        if node.kind != "member" or len(node.children) != 1 or text(node.children[0]) != self.of:
            raise HoleRefused(f"`{text(node)[:60]}` is not a member of {self.of}")
        return node.label

    def describe(self) -> str:
        return f"a member of {self.of}"
