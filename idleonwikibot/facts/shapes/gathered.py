"""Holes that gather values from across their code: a product's number, the
members an object's block names, a chain's limits, a subscript's indexes, a
number written as a string, the numbers a test holds at, the calls a rule makes.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon, and_parts, text
from idleonwikibot.facts.shapes.holes import HoleRefused, HoleType, Raw, number_of


@dataclass(frozen=True, slots=True)
class Coefficient:
    """A product's number: the product of its number terms, or ``none`` where
    it has none (``5 * x`` reads 5; ``x * y`` reads 1)."""

    none: float = 1.0

    def read(self, node: Canon) -> float:
        terms = node.children if node.kind == "binary" and node.label == "*" else (node,)
        numbers = [number_of(one) for one in terms if one.kind == "num"]
        if not numbers:
            return self.none
        product = 1.0
        for one in numbers:
            product *= one
        return product

    def describe(self) -> str:
        return "a product's number"


@dataclass(frozen=True, slots=True)
class Keys:
    """Every member of one object the code reads or writes, by name --
    ``of.Name`` or ``of["57a"]`` -- each once, in the code's order. Code that
    names none refuses."""

    of: str

    def read(self, node: Canon) -> list[Json]:
        named: list[tuple[int, str]] = []
        for one in node.walk():
            if one.kind == "member" and len(one.children) == 1 and text(one.children[0]) == self.of:
                named.append((one.start, one.label))
            elif one.kind == "index" and len(one.children) == 2 and text(one.children[0]) == self.of and one.children[1].kind == "str":
                named.append((one.start, str(one.children[1].value)))
        keys = list(dict.fromkeys(name for _at, name in sorted(named)))
        if not keys:
            raise HoleRefused(f"code naming no member of {self.of}")
        return [*keys]

    def describe(self) -> str:
        return f"the members of {self.of} it names"


@dataclass(frozen=True, slots=True)
class Thresholds:
    """A chain of conditionals each testing ``limit > of``, read as its limits
    in order: ``0.002 > Roll ? a : 0.01 > Roll ? b : c`` reads ``[0.002, 0.01]``.
    The limits must rise, as bands of one draw do."""

    of: str

    def read(self, node: Canon) -> list[Json]:
        limits: list[float] = []
        while node.kind == "ternary" and len(node.children) == 3:
            test = node.children[0]
            if test.kind != "binary" or test.label != ">" or text(test.children[1]) != self.of:
                raise HoleRefused(f"`{text(test)[:60]}` is not a limit on {self.of}")
            limits.append(number_of(test.children[0]))
            node = node.children[2]
        if not limits or limits != sorted(limits):
            raise HoleRefused(f"limits {limits} on {self.of}, not a rising chain")
        return [*limits]

    def describe(self) -> str:
        return f"a rising chain of limits on {self.of}"


@dataclass(frozen=True, slots=True)
class Ranges:
    """A test that a value is in one of several ranges, ``lo <= i && i <= hi
    || ...``, read as every whole number of every range, in order."""

    def read(self, node: Canon) -> list[Json]:
        terms = node.children if node.kind == "binary" and node.label == "||" else (node,)
        found: list[int] = []
        for term in sorted(terms, key=lambda one: one.start):
            ends = sorted(
                number_of(one) for side in term.children if term.kind == "binary" and term.label == "&&"
                for one in side.children if one.kind == "num"
            )
            if len(ends) != 2 or not all(float(one).is_integer() for one in ends):  # noqa: PLR2004 -- a low and a high
                raise HoleRefused(f"`{text(term)[:60]}` is not a range of whole numbers")
            found.extend(range(int(ends[0]), int(ends[1]) + 1))
        return [*found]

    def describe(self) -> str:
        return "ranges of whole numbers"


@dataclass(frozen=True, slots=True)
class Values:
    """A conditional chain's values, each arm's then the last, read as numbers
    (a number or a text of one); with ``last_first``, from the last arm back:
    a chain that tests the highest tier first, read lowest first."""

    last_first: bool = False

    def read(self, node: Canon) -> list[Json]:
        arms: list[Canon] = []
        while node.kind == "ternary" and len(node.children) == 3:  # noqa: PLR2004 -- a test and two branches
            arms.append(node.children[1])
            node = node.children[2]
        arms.append(node)
        values: list[float] = []
        for arm in arms:
            try:
                values.append(float(arm.value) if arm.kind in {"num", "str"} and arm.value is not None else float("nan"))
            except ValueError as error:
                raise HoleRefused(f"`{text(arm)[:60]}` is not a number") from error
            if values[-1] != values[-1]:
                raise HoleRefused(f"`{text(arm)[:60]}` is not a number")
        if len(values) < 2:  # noqa: PLR2004 -- a chain has a test
            raise HoleRefused(f"`{text(node)[:60]}` is no chain of values")
        return [*values[::-1]] if self.last_first else [*values]

    def describe(self) -> str:
        return "a chain's values"


@dataclass(frozen=True, slots=True)
class Indexes:
    """A subscript of ``of``, read as the numbers it indexes by, outermost
    first: ``StampLevel[0][22]`` with ``of="StampLevel"`` reads ``[0.0, 22.0]``."""

    of: str

    def read(self, node: Canon) -> list[Json]:
        found: list[float] = []
        while node.kind == "index" and len(node.children) == 2:  # noqa: PLR2004 -- what is indexed, and by what
            node, at = node.children
            found.insert(0, number_of(at))
        if not found or text(node) != self.of:
            raise HoleRefused(f"`{text(node)[:60]}` is not a subscript of {self.of}")
        return [*found]

    def describe(self) -> str:
        return f"a subscript of {self.of}"


@dataclass(frozen=True, slots=True)
class Spelled:
    """A number the code writes as a string: ``"0.08"`` reads ``0.08``."""

    def read(self, node: Canon) -> float:
        if node.kind != "str" or not isinstance(node.value, str):
            raise HoleRefused(f"`{text(node)[:60]}` is not a string")
        try:
            return float(node.value)
        except ValueError as error:
            raise HoleRefused(f"{node.value[:60]!r} is not a number") from error

    def describe(self) -> str:
        return "a number written as a string"


@dataclass(frozen=True, slots=True)
class Parts:
    """A test of parts joined by ``joined`` (``||`` or ``&&``), each read by
    ``pattern``'s one hole, as the list of their values in the code's order:
    ``"a" == x._MonsterType || "b" == x._MonsterType`` with ``$m == $_._MonsterType``
    reads ``["a", "b"]``. A part the pattern does not read refuses."""

    pattern: str
    holes: Mapping[str, HoleType]
    joined: str = "||"

    def read(self, node: Canon) -> list[Json]:
        # Imported here: links read patterns, which parse with the shapes' own names.
        from idleonwikibot.facts.shapes.links import read_on, tests_of

        parts = tests_of(node) if self.joined == "||" else tuple(and_parts(node))
        found = [read_on(self.pattern, part, self.holes) for part in parts]
        if any(one is None for one in found):
            raise HoleRefused(f"`{text(node)[:60]}` has a part that is not `{self.pattern[:40]}`")
        return [value for one in found if one is not None for value in one.values()]

    def describe(self) -> str:
        return f"parts of {self.pattern} joined by {self.joined}"


@dataclass(frozen=True, slots=True)
class Numbered:
    """A string of ``start`` and a whole number, read whole: ``"a7"`` with
    ``start="a"``; with ``number``, the number alone, ``7``."""

    start: str
    number: bool = False

    def read(self, node: Canon) -> str | int:
        if node.kind != "str" or not isinstance(node.value, str):
            raise HoleRefused(f"`{text(node)[:60]}` is not a string")
        if not node.value.startswith(self.start) or not node.value.removeprefix(self.start).isdigit():
            raise HoleRefused(f"{node.value[:60]} is not {self.start} and a number")
        return int(node.value.removeprefix(self.start)) if self.number else node.value

    def describe(self) -> str:
        return f"{self.start} and a number"


@dataclass(frozen=True, slots=True)
class Holding:
    """The whole numbers from 0 below ``upto`` at which a test of one local holds,
    the test evaluated on its canonical tree: ``4 > d || d == 39`` reads ``[0, 1,
    2, 3, 39]``. ``upto`` is a search limit, not the game's.

    Raises:
        FactNotFound: If the test reads more than one local, or holds anything
            but numbers, the local, comparisons, ``&&`` and ``||``.
    """

    upto: int

    def read(self, node: Canon) -> list[Json]:
        names = {one.label for one in node.walk() if one.kind == "name"}
        if len(names) != 1:
            raise FactNotFound(f"a test over {sorted(names)}: `{text(node)[:80]}`")
        local = names.pop()
        return [value for value in range(self.upto) if _holds(node, local, value)]

    def describe(self) -> str:
        return "the numbers a test holds at"


def _holds(node: Canon, local: str, value: int) -> float | bool:
    """The test, or a side of it, with ``local`` at ``value``.

    Raises:
        FactNotFound: If it holds anything else.
    """
    if node.kind == "num" and isinstance(node.value, float):
        return node.value
    if node.kind == "name" and node.label == local:
        return value
    if node.kind == "binary" and node.label in {"&&", "||"}:
        parts = (bool(_holds(one, local, value)) for one in node.children)
        return all(parts) if node.label == "&&" else any(parts)
    if node.kind == "binary" and node.label in COMPARED and len(node.children) == 2:  # noqa: PLR2004 -- a comparison's sides
        return COMPARED[node.label](*(float(_holds(one, local, value)) for one in node.children))
    raise FactNotFound(f"a test that cannot be evaluated: `{text(node)[:80]}`")


#: The comparisons a test evaluated by :class:`Holding` may make (the canonical tree faces them one way).
COMPARED = {"==": float.__eq__, "!=": float.__ne__, ">": float.__gt__, ">=": float.__ge__}


def _start(node: Canon) -> int:
    return node.start


@dataclass(frozen=True, slots=True)
class Calling:
    """Code that calls a branch ``calls`` names (``(block, key)``), read as a rule as the
    bundle writes it (:class:`~facts.shapes.holes.Raw` with ``inputs``), with each such call
    by its block, key and number, and every other keyed call it makes, its number None where
    it passes none: ``{"inputs", "expression", "calls": [{"block", "key", "number"}],
    "others": [...]}``. Code that calls none refuses."""

    calls: frozenset[tuple[str, str]]

    def _called(self, node: Canon) -> tuple[list[Json], list[Json]]:
        """The calls of ``calls`` with a whole number, and every other keyed call."""
        found: list[Json] = []
        others: list[Json] = []
        for one in sorted(node.walk(), key=_start):
            if one.kind != "call" or not one.children or one.children[0].kind != "str":
                continue
            key = str(one.children[0].value)
            given = one.children[1] if len(one.children) > 1 else None
            number = int(number_of(given)) if given is not None and given.kind == "num" and float(number_of(given)).is_integer() else None
            called: Json = {"block": one.label, "key": key, "number": number}
            (found if (one.label, key) in self.calls and number is not None else others).append(called)
        return found, others

    def read(self, node: Canon) -> Json:
        raise HoleRefused("a calling hole needs the bundle it was matched in")

    def read_from(self, node: Canon, source: bytes) -> Json:
        called, others = self._called(node)
        if not called:
            raise HoleRefused(f"`{text(node)[:60]}` calls none of {sorted(self.calls)}")
        rule = Raw(inputs=True).read_from(node, source)
        if not isinstance(rule, dict):
            raise HoleRefused("a calling hole reads a rule")
        return {**rule, "calls": called, "others": others}

    def describe(self) -> str:
        return f"code calling {', '.join(f'{block}({key!r})' for block, key in sorted(self.calls))}"
