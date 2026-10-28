"""Holes made of other holes: a call's arguments read by their own types, a
sum's terms, one of several patterns, a pattern inside the hole's code, a member
of a list the game names.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.holes import HoleRefused, HoleType
from idleonwikibot.facts.shapes.inside import read_hole
from idleonwikibot.facts.shapes.pattern import matches, pattern
from idleonwikibot.facts.shapes.values import table


@dataclass(frozen=True, slots=True)
class Called:
    """A call of a dispatch block with a key and a number, ``Block("key", n)``
    with any further arguments ``0``: ``{"block", "bonus", "number"}``."""

    def read(self, node: Canon) -> dict[str, Json]:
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


def _read_binding(kind: int, binding: Mapping[str, Canon], holes: Mapping[str, HoleType], source: bytes) -> dict[str, Json] | None:
    """Each hole's value from one binding, ``kind`` beside them; None where a hole refuses."""
    values: dict[str, Json] = {"kind": kind}
    try:
        for name, code in binding.items():
            if name not in holes:
                continue
            values[name] = read_hole(holes[name], code, source)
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

    kinds: tuple[tuple[str, Mapping[str, HoleType]], ...]

    def read(self, node: Canon) -> dict[str, Json]:
        return self.read_from(node, b"")

    def read_from(self, node: Canon, source: bytes) -> dict[str, Json]:
        # Imported here: the pattern module parses with the shapes' own names.
        from idleonwikibot.facts.shapes.pattern import matches, pattern

        terms = node.children if node.kind == "binary" and node.label == "+" else (node,)
        base: float | None = None
        read: list[Json] = []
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
    """An array of string literals, read as their values in order. ``holding``
    is a text one of them must hold, ``lacking`` one none may: two lists of one
    screen told apart by what they say."""

    holding: str | None = None
    lacking: str | None = None

    def read(self, node: Canon) -> list[Json]:
        # A named run of an array's items (``[$_, $$$rest]``) is held as a block of them.
        if node.kind not in {"array", "block"} or not node.children or any(one.kind != "str" for one in node.children):
            raise HoleRefused(f"`{text(node)[:60]}` is not an array of strings")
        values = [str(one.value) for one in node.children]
        if self.holding is not None and not any(self.holding in one for one in values):
            raise HoleRefused(f"an array with no {self.holding!r}")
        if self.lacking is not None and any(self.lacking in one for one in values):
            raise HoleRefused(f"an array with {self.lacking!r}")
        return [*values]

    def describe(self) -> str:
        return "an array of strings"


@dataclass(frozen=True, slots=True)
class OneOf:
    """Code that is one of several kinds, read as the first kind -- ``(name,
    pattern, holes)`` -- whose pattern matches it and whose holes read:
    ``{"kind": name, **holes}``, the name under ``key`` (left out where None).
    A pattern that is one hole takes the whole code. With ``spread`` (or
    ``ordered``), the holes are laid out in the order the kind declares them,
    the mapping each hole ``spread`` names laid into the record. Code no kind
    reads refuses."""

    kinds: tuple[tuple[str, str, Mapping[str, HoleType]], ...]
    key: str | None = "kind"
    spread: tuple[str, ...] = ()
    ordered: bool = False

    def read(self, node: Canon) -> dict[str, Json]:
        return self.read_from(node, b"")

    def read_from(self, node: Canon, source: bytes) -> dict[str, Json]:
        # Imported here: the pattern module parses with the shapes' own names.
        from idleonwikibot.facts.shapes.pattern import hold, matches, pattern

        for name, wanted, holes in self.kinds:
            bindings = [{wanted[1:]: node}] if _lone(wanted) else matches(pattern(wanted), node)
            for binding in bindings:
                values = _read_binding(0, binding, holes, source)
                if values is not None:
                    del values["kind"]
                    hold(binding)
                    if self.spread or self.ordered:
                        laid: dict[str, Json] = {}
                        for hole in holes:
                            if hole not in values:
                                continue
                            if hole in self.spread:
                                laid.update(table(values[hole]))
                            else:
                                laid[hole] = values[hole]
                        values = laid
                    return values if self.key is None else {self.key: name, **values}
        raise HoleRefused(f"`{text(node)[:60]}` is none of {', '.join(name for name, _p, _h in self.kinds)}")

    def describe(self) -> str:
        return "one of " + ", ".join(name for name, _pattern, _holes in self.kinds)


@dataclass(frozen=True, slots=True)
class Entry:
    """The entry ``key`` of the mapping ``hole`` reads: ``Entry(Family(), "items")``
    reads ``"X"`` as ``["X"]``."""

    hole: HoleType
    key: str

    def read(self, node: Canon) -> Json:
        return self.read_from(node, b"")

    def read_from(self, node: Canon, source: bytes) -> Json:
        return table(read_hole(self.hole, node, source))[self.key]

    def describe(self) -> str:
        return f"{self.key} of {self.hole.describe()}"


@dataclass(frozen=True, slots=True)
class Within:
    """The holes of the first code inside this code, in the code's order, that
    matches ``pattern`` and whose holes read. With ``absent``, code holding none
    reads each hole as None: a branch that may set the value or not. With
    ``one``, code holding more than one such match refuses."""

    pattern: str
    holes: Mapping[str, HoleType]
    absent: bool = False
    one: bool = False

    def read(self, node: Canon) -> dict[str, Json]:
        return self.read_from(node, b"")

    def read_from(self, node: Canon, source: bytes) -> dict[str, Json]:
        # Imported here: the pattern module parses with the shapes' own names.
        from idleonwikibot.facts.shapes.pattern import hold, matches, pattern

        wanted = pattern(self.pattern)
        found = [(binding, values) for one in sorted(node.walk(), key=lambda one: (one.start, -one.end))
                 for binding in matches(wanted, one)
                 if (values := _read_binding(0, binding, self.holes, source)) is not None]
        if self.one and len(found) > 1:
            raise HoleRefused(f"`{text(node)[:60]}` holds {len(found)} of `{self.pattern[:40]}`, wanted one")
        if found:
            binding, values = found[0]
            del values["kind"]
            hold(binding)
            return values
        if self.absent:
            return dict.fromkeys(self.holes)
        raise HoleRefused(f"`{text(node)[:60]}` holds no `{self.pattern[:40]}`")

    def describe(self) -> str:
        return f"code holding {self.pattern}"


@dataclass(frozen=True, slots=True)
class Is:
    """Whether the code matches ``pattern``: a form told apart from the others
    one collection reads (``pow($_, $_)``)."""

    pattern: str

    def read(self, node: Canon) -> bool:
        # Imported here: the pattern module parses with the shapes' own names.
        from idleonwikibot.facts.shapes.pattern import matches, pattern

        return bool(matches(pattern(self.pattern), node))

    def describe(self) -> str:
        return f"whether it is {self.pattern}"


@dataclass(frozen=True, slots=True)
class MemberOf:
    """A member of one object, read as the member's name: ``DNSM.h.AlchBubbles.h.W8``
    with ``of="DNSM.h.AlchBubbles.h"`` reads ``"W8"``. With ``numbered``, a
    member named that and a number from 0 (``d_4``), read as the number counted
    from 1. ``of`` None is any object; ``length`` a name of that many characters;
    ``owner`` patterns of which the object must match one."""

    of: str | None
    numbered: str | None = None
    length: int | None = None
    owner: tuple[str, ...] = ()

    def read(self, node: Canon) -> Json:
        if node.kind != "member" or len(node.children) != 1 or self.of not in {None, text(node.children[0])}:
            raise HoleRefused(f"`{text(node)[:60]}` is not a member of {self.of}")
        if self.owner and not any(matches(pattern(one), node.children[0]) for one in self.owner):
            raise HoleRefused(f"`{text(node)[:60]}` is a member of none of {', '.join(self.owner)}")
        if self.length is not None and len(node.label) != self.length:
            raise HoleRefused(f"{node.label} is not {self.length} characters")
        if self.numbered is None:
            return node.label
        number = node.label.removeprefix(self.numbered)
        if not node.label.startswith(self.numbered) or not number.isdigit():
            raise HoleRefused(f"{node.label} is not {self.numbered} and a number")
        return int(number) + 1

    def describe(self) -> str:
        return f"a member of {self.of}"


@dataclass(frozen=True, slots=True)
class Arms:
    """A run of arms, each testing ``tested == n`` (or several such joined by
    ``||``) with ``&&`` or ``? :``, read as ``{str(n): [each literal the arm
    assigns to ``sets``, in order]}``. Code that tests something else is no
    arm; an arm giving only ``skip`` is left out. Two arms testing one row,
    an arm setting no literal, or a run with no arm refuse."""

    tested: str
    sets: str
    skip: str | None = None

    def read(self, node: Canon) -> dict[str, Json]:
        found: dict[str, list[str]] = {}
        for rows, texts in self._arms(node):
            for row in rows:
                if str(row) in found:
                    raise HoleRefused(f"two arms test row {row} of {self.tested}")
                if texts != [self.skip]:
                    found[str(row)] = texts
        if not found:
            raise HoleRefused(f"`{text(node)[:60]}` holds no arm testing {self.tested}")
        return {name: [*texts] for name, texts in found.items()}

    def _arms(self, node: Canon) -> list[tuple[list[int], list[str]]]:
        if node.kind in {"seq", "block"}:
            return [arm for one in node.children for arm in self._arms(one)]
        if node.kind == "ternary" and len(node.children) == 3:  # noqa: PLR2004 -- a test and two branches
            test, then, rest = node.children
            rows = self._rows(test)
            return ([(rows, self._texts(then))] if rows else []) + self._arms(rest)
        if node.kind == "binary" and node.label == "&&" and len(node.children) == 2:  # noqa: PLR2004 -- a test and its arm
            rows = self._rows(node.children[0])
            return [(rows, self._texts(node.children[1]))] if rows else []
        return []

    def _rows(self, test: Canon) -> list[int]:
        if test.kind == "binary" and test.label == "||":
            both = [self._rows(one) for one in sorted(test.children, key=lambda one: one.start)]
            return [row for one in both for row in one] if all(both) else []
        if test.kind == "binary" and test.label == "==" and len(test.children) == 2:  # noqa: PLR2004 -- two sides
            sides = {text(one): one for one in test.children}
            number = next((one for one in test.children if one.kind == "num"), None)
            if self.tested in sides and number is not None and isinstance(number.value, float):
                return [int(number.value)]
        return []

    def _texts(self, arm: Canon) -> list[str]:
        texts = [
            str(one.children[1].value) for one in sorted(arm.walk(), key=lambda one: one.start)
            if one.kind == "assign" and len(one.children) == 2 and text(one.children[0]) == self.sets  # noqa: PLR2004
            and one.children[1].kind == "str"
        ]
        if not texts:
            raise HoleRefused(f"an arm sets no {self.sets}: `{text(arm)[:80]}`")
        return texts

    def describe(self) -> str:
        return f"arms testing {self.tested}"


@dataclass(frozen=True, slots=True)
class Bands:
    """A conditional chain on one value, ``limit > of ? a : limit2 > of ? b : c``,
    read as ``[{"below": limit, **arm}, ..., {"below": None, **last}]``, each
    arm read by ``arm`` (a hole reading a mapping, :class:`OneOf` or
    :class:`Within`). A test on anything else, or an arm it refuses, refuses."""

    of: str
    arm: HoleType

    def read(self, node: Canon) -> list[Json]:
        return self.read_from(node, b"")

    def read_from(self, node: Canon, source: bytes) -> list[Json]:
        reading = getattr(self.arm, "read_from", None)

        def arm(code: Canon) -> dict[str, Json]:
            read: Json = reading(code, source) if reading is not None else self.arm.read(code)
            return dict(table(read))

        bands: list[dict[str, Json]] = []
        while node.kind == "ternary" and len(node.children) == 3:  # noqa: PLR2004 -- a test and two branches
            test, then, node = node.children
            limit = test.children[0] if test.kind == "binary" and test.label == ">" and len(test.children) == 2 else None  # noqa: PLR2004
            if limit is None or limit.kind != "num" or self.of not in text(test.children[1]):
                raise HoleRefused(f"`{text(test)[:60]}` is not a limit on {self.of}")
            bands.append({"below": int(limit.value) if isinstance(limit.value, float) and limit.value.is_integer() else limit.value, **arm(then)})
        if not bands:
            raise HoleRefused(f"`{text(node)[:60]}` is no chain on {self.of}")
        return [*bands, {"below": None, **arm(node)}]

    def describe(self) -> str:
        return f"bands of {self.of}"


@dataclass(frozen=True, slots=True)
class Steps:
    """A conditional chain read arm by arm: each test by ``test`` and each arm
    by ``then`` (``(pattern, holes)``), as rows under ``into``; the last arm,
    by ``final`` (``then`` where None), under ``last``: its one hole's value,
    or its holes where it has several. A test or arm they do not read
    refuses."""

    test: tuple[str, Mapping[str, HoleType]]
    then: tuple[str, Mapping[str, HoleType]]
    into: str
    last: str
    final: tuple[str, Mapping[str, HoleType]] | None = None

    def read(self, node: Canon) -> dict[str, Json]:
        from idleonwikibot.facts.shapes.anchors import read_wanted

        rows: list[Json] = []
        while node.kind == "ternary" and len(node.children) == 3:  # noqa: PLR2004 -- a test and two branches
            test, then = read_wanted(self.test, node.children[0]), read_wanted(self.then, node.children[1])
            if test is None or then is None:
                raise HoleRefused(f"`{text(node.children[0])[:60]}` is not an arm of the chain")
            rows.append({**test, **then})
            node = node.children[2]
        last = read_wanted(self.final or self.then, node)
        if not rows or not last:
            raise HoleRefused(f"`{text(node)[:60]}` does not end the chain")
        return {self.into: rows, self.last: next(iter(last.values())) if len(last) == 1 else last}

    def describe(self) -> str:
        return f"a chain of {self.test[0]}"
