"""What a hole in a shape may hold, and the value it reads as.

A hole is a named place in a pattern (``$climbChance``) where the code holds the
value a fact wants. Its type says what may stand there and turns the code into
the value: **a hole whose code is out of range refuses rather than reading**,
so a patch that moves a term into the hole's place -- a tier where a chance
was -- is a refusal naming the hole, not a convincing wrong number.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Protocol

from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.models._core.types import spaced

#: A minifier's local, as the code holds it.
_LOCAL = re.compile(r"[A-Za-z_$][\w$]?")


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
    """A whole number, from ``low`` to ``high`` where the game's code fixes
    them, both included; a bound left None is no bound."""

    low: int | None = None
    high: int | None = None

    def read(self, node: Canon) -> int:
        value = _number(node)
        if not value.is_integer() or not _within(value, self.low, self.high):
            raise HoleRefused(f"{node.label} is not {self.describe()}")
        return int(value)

    def describe(self) -> str:
        return f"a whole number{_bounds(self.low, self.high)}"


@dataclass(frozen=True, slots=True)
class Ordinal:
    """A whole number the code counts from 0, read as counted from 1: the
    first tier, rank or row is 1."""

    def read(self, node: Canon) -> int:
        return Int(0).read(node) + 1

    def describe(self) -> str:
        return "a whole number from 0, read from 1"


@dataclass(frozen=True, slots=True)
class Number:
    """Any number, read as a float, from ``low`` to ``high`` where the game's
    code fixes them, both included; a bound left None is no bound."""

    low: float | None = None
    high: float | None = None

    def read(self, node: Canon) -> float:
        value = _number(node)
        if not _within(value, self.low, self.high):
            raise HoleRefused(f"{node.label} is not {self.describe()}")
        return value

    def describe(self) -> str:
        return f"a number{_bounds(self.low, self.high)}"


def _within(value: float, low: float | None, high: float | None) -> bool:
    return (low is None or low <= value) and (high is None or value <= high)


def _bounds(low: float | None, high: float | None) -> str:
    if low is None and high is None:
        return ""
    if high is None:
        return f" from {low:g}"
    if low is None:
        return f" up to {high:g}"
    return f" from {low:g} to {high:g}"


@dataclass(frozen=True, slots=True)
class Coefficient:
    """A product's number: the product of its number terms, or ``none`` where
    it has none (``5 * x`` reads 5; ``x * y`` reads 1)."""

    none: float = 1.0

    def read(self, node: Canon) -> float:
        terms = node.children if node.kind == "binary" and node.label == "*" else (node,)
        numbers = [_number(one) for one in terms if one.kind == "num"]
        if not numbers:
            return self.none
        product = 1.0
        for one in numbers:
            product *= one
        return product

    def describe(self) -> str:
        return "a product's number"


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
    values allowed. ``spaced`` reads the game's underscores as spaces;
    ``suffix`` is an ending the literal must have, read without it;
    ``split_by`` names the hole holding the separator the record splits it on.
    """

    choices: tuple[str, ...] = ()
    spaced: bool = False
    suffix: str | None = None
    split_by: str | None = None

    def read(self, node: Canon) -> str:
        if node.kind != "str" or not isinstance(node.value, str):
            raise HoleRefused(f"`{text(node)[:60]}` is not a string")
        if self.choices and node.value not in self.choices:
            raise HoleRefused(f"{node.label} is not one of {', '.join(self.choices)}")
        value = node.value
        if self.suffix is not None:
            if not value.endswith(self.suffix):
                raise HoleRefused(f"{value[:60]} does not end with {self.suffix}")
            value = value.removesuffix(self.suffix)
        return spaced(value) if self.spaced else value

    def describe(self) -> str:
        return "a string" if not self.choices else f"one of {', '.join(self.choices)}"


@dataclass(frozen=True, slots=True)
class Words:
    """A string literal split on ``separator``: the game's packed lists,
    ``"PEARL_VALUE CLAM_COMRADES ...".split(" ")``. At least ``least`` items."""

    separator: str = " "
    least: int = 1
    #: Each item read as a number.
    numbers: bool = False
    #: A list closed by a separator: the empty item after it is no item.
    closed: bool = False

    def read(self, node: Canon) -> list[Any]:
        if node.kind != "str" or not isinstance(node.value, str):
            raise HoleRefused(f"`{text(node)[:60]}` is not a string")
        items = node.value.split(self.separator)
        if self.closed and items and items[-1] == "":
            items.pop()
        if len(items) < self.least:
            raise HoleRefused(f"{node.label[:60]} splits into {len(items)}, fewer than {self.least}")
        if self.numbers:
            try:
                return [float(one) for one in items]
            except ValueError as error:
                raise HoleRefused(f"{node.label[:60]} holds an item that is not a number") from error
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
    report compares build to build. With ``inputs``, read as a rule:
    ``{"inputs": [the minifier's locals it reads], "expression": text}``.
    ``uncast`` drops the ``0|`` the minifier writes to make an index whole."""

    inputs: bool = False
    uncast: bool = False

    def read(self, node: Canon) -> str:
        raise HoleRefused("a raw hole needs the bundle it was matched in")

    def read_from(self, node: Canon, source: bytes) -> Any:
        if not source:
            raise HoleRefused("a raw hole needs the bundle it was matched in")
        written = source[node.start : node.end].decode("utf-8", "replace")
        if self.uncast:
            written = written.removeprefix("0|")
        if not self.inputs:
            return written
        locals_ = sorted(
            (one.start, one.label) for one in node.walk() if one.kind == "name" and _LOCAL.fullmatch(one.label)
        )
        return {"inputs": list(dict.fromkeys(name for _at, name in locals_)), "expression": written}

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
    ``G == 4`` reads ``[4]``. ``sort`` reads them from least to most."""

    sort: bool = False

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
        return sorted(numbers) if self.sort else numbers

    def describe(self) -> str:
        return "the numbers one term is tested against"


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
class Keys:
    """Every member of one object the code reads or writes, by name --
    ``of.Name`` or ``of["57a"]`` -- each once, in the code's order. Code that
    names none refuses."""

    of: str

    def read(self, node: Canon) -> list[str]:
        named: list[tuple[int, str]] = []
        for one in node.walk():
            if one.kind == "member" and len(one.children) == 1 and text(one.children[0]) == self.of:
                named.append((one.start, one.label))
            elif one.kind == "index" and len(one.children) == 2 and text(one.children[0]) == self.of and one.children[1].kind == "str":
                named.append((one.start, str(one.children[1].value)))
        keys = list(dict.fromkeys(name for _at, name in sorted(named)))
        if not keys:
            raise HoleRefused(f"code naming no member of {self.of}")
        return keys

    def describe(self) -> str:
        return f"the members of {self.of} it names"


@dataclass(frozen=True, slots=True)
class Thresholds:
    """A chain of conditionals each testing ``limit > of``, read as its limits
    in order: ``0.002 > Roll ? a : 0.01 > Roll ? b : c`` reads ``[0.002, 0.01]``.
    The limits must rise, as bands of one draw do."""

    of: str

    def read(self, node: Canon) -> list[float]:
        limits: list[float] = []
        while node.kind == "ternary" and len(node.children) == 3:
            test = node.children[0]
            if test.kind != "binary" or test.label != ">" or text(test.children[1]) != self.of:
                raise HoleRefused(f"`{text(test)[:60]}` is not a limit on {self.of}")
            limits.append(_number(test.children[0]))
            node = node.children[2]
        if not limits or limits != sorted(limits):
            raise HoleRefused(f"limits {limits} on {self.of}, not a rising chain")
        return limits

    def describe(self) -> str:
        return f"a rising chain of limits on {self.of}"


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
