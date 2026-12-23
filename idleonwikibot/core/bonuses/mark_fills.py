"""Where a screen fills the marks of a system's texts: what number a player is shown for ``{``, ``}`` and ``$``.

A screen draws a row's text with its marks replaced: ``replace(text, "}", str(ChapterBonus(t, i)))``
fills ``}`` with the value itself, where another system fills it with ``1 + value/100``. A fill is one
row's where it stands under a test of the row's own number (``if index == 32``, the number the screen
asks the system by), else the whole system's, where the fill, or what it is worked out from, reads the
system's value rule or its list.
"""

from __future__ import annotations

import re
from bisect import bisect_right
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, field

from idleonwikibot.core.bonuses.code_excerpt import depth_of
from idleonwikibot.core.bonuses.game_code import CodeRead, GameCode
from idleonwikibot.core.bonuses.terms import Term
from idleonwikibot.core.logic.blocks import group_of
from idleonwikibot.core.logic.rule_environment import LISTS
from idleonwikibot.core.text import distinct
from idleonwikibot.overrides.constants import bot_parameter

#: A mark replaced in a text.
_FILL = re.compile(r'replace\(.*?(?P<mark>"[{}$]x?")')
#: A test of one number, or of several: ``if index == 32:``, ``elif t in (3, 4):``.
_TESTED = re.compile(r"(?P<asked>[\w.]+(?:\[[^\]]*\])?) (?:==|in) \(?(?P<numbers>-?\d+(?:, -?\d+)*)\)?")
#: A list of the game's a rule reads by an input of its own: ``SpelunkUpg[floor(t)]``.
_LISTED = re.compile(rf"{LISTS}\.(\w+)\[(?:floor|round)?\(?[a-z]\)?\]")
_ASSIGNED = re.compile(r"\s*(?P<name>[\w.]+(?:\[[^\]]*\])?) = ")
#: How far above a fill the value it writes may be worked out.
ABOVE = bot_parameter(30, why="the longest run of statements from a value to the text it fills")


@dataclass(frozen=True, slots=True)
class Fill:
    """One mark's fill: where, the row numbers it is under a test of, and the code it draws its value from."""

    read: CodeRead
    rows: frozenset[int]
    #: What that test compares: the number the screen shows a row by.
    asked: str
    #: The fill's statement, with those just above it that work out what it writes.
    source: str


@dataclass
class MarkFills:
    """Every fill of a mark in a build's screens and events."""

    code: GameCode
    _fills: dict[str, list[Fill]] = field(default_factory=dict[str, list[Fill]], repr=False)

    def of(self, terms: Iterable[Term]) -> list[CodeRead]:
        """The fills of a row read by ``terms``: its own by number, then those its whole system shares."""
        own: list[CodeRead] = []
        shared: list[CodeRead] = []
        for term in terms:
            asked = system_of(term)
            if asked is None:
                continue
            system, number = asked
            call = self.code.written(system)
            lists = self._lists(system)
            for place in sorted(self.code.handlers):
                for fill in self._in(place):
                    if not (call in self.code.texts[place] or any(one in self.code.texts[place] for one in lists)):
                        break
                    one_row = bool(fill.rows) and f"{call}, {fill.asked}" in self.code.texts[place]
                    if one_row and number in fill.rows:
                        own.append(fill.read)
                    elif not one_row and (call in fill.source or any(one in fill.source for one in lists)):
                        shared.append(fill.read)
        return distinct([*own, *shared])

    def _lists(self, system: Term) -> set[str]:
        """The game's lists the system's value rule reads by the row's number, as the code writes them."""
        rule = f"{self.code.block(system)}.{system.args[0]}" if system.args else ""
        return {f"{LISTS}.{group_of(one, 1)}[" for one in _LISTED.finditer(self.code.texts.get(rule, ""))}

    def _in(self, place: str) -> list[Fill]:
        if place not in self._fills:
            self._fills[place] = fills_in(place, self.code.texts[place])
        return self._fills[place]


def system_of(term: Term) -> tuple[Term, int] | None:
    """The call that reads any row of ``term``'s system, and the row's number: ``Spelunk("ChapterBonus", …)`` and 3."""
    if term.kind != "call" or not term.args:
        return None
    head = term.args[:1] if isinstance(term.args[0], str) else ()
    number = next((one for one in term.args[len(head):] if isinstance(one, int)), None)
    return None if number is None else (Term("call", term.name, head), number)


def fills_in(place: str, text: str) -> list[Fill]:
    """Each fill of a mark in one handler's code."""
    lines = text.split("\n")
    starts = _starts(lines)
    out: list[Fill] = []
    for at, line in enumerate(lines):
        found = _FILL.search(line)
        if found is None:
            continue
        mark = starts[at] + found.start("mark")
        asked, rows = _rows(lines, at)
        out.append(Fill(CodeRead(place, mark, mark + len(group_of(found, "mark")), True), rows, asked, _source(lines, at)))
    return out


def _starts(lines: Sequence[str]) -> list[int]:
    starts = [0]
    for line in lines:
        starts.append(starts[-1] + len(line) + 1)
    return starts


def _rows(lines: Sequence[str], at: int) -> tuple[str, frozenset[int]]:
    """What the nearest test above the line ``at`` that names numbers compares, and with which."""
    depth = depth_of(lines[at])
    for above in reversed(lines[:at]):
        if not above.strip() or depth_of(above) >= depth:
            continue
        depth = depth_of(above)
        tested = _TESTED.search(above)
        if tested is not None and above.rstrip().endswith(":"):
            return group_of(tested, "asked"), frozenset(int(one) for one in group_of(tested, "numbers").split(", "))
    return "", frozenset()


def _source(lines: Sequence[str], at: int) -> str:
    """The line ``at`` and each assignment above it, in a block it stands in, whose name it, or one of those, reads."""
    said, depth = lines[at], depth_of(lines[at])
    found: set[str] = set()
    for above in reversed(lines[max(0, at - ABOVE):at]):
        if depth_of(above) > depth:
            continue
        depth = depth_of(above)
        assigned = _ASSIGNED.match(above)
        name = group_of(assigned, "name") if assigned is not None else ""
        if name and name not in found and name in said and _FILL.search(above) is None:
            found.add(name)
            said = f"{above}\n{said}"
    return said


def line_at(text: str, start: int) -> int:
    """The line of ``text`` its character ``start`` is on, from 0."""
    return bisect_right(_starts(text.split("\n")), start) - 1


def fill_code(texts: Mapping[str, str], read: CodeRead) -> str:
    """A fill as a page shows it: the statements that work its value out, then the fill."""
    lines = texts[read.place].split("\n")
    return _source(lines, line_at(texts[read.place], read.start))
