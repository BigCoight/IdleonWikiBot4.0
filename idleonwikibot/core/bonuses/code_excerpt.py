"""The part of a rule's readable code around one read: what decides what the read does.

The excerpt is the read's own statement under the tests it runs in, then the statements
that read what it is assigned to, and those that limit it later. In a long statement, brackets that do not hold the read
are cut to ``…``: a sum of forty bonuses keeps the one asked about and says how many others
it is added to. What encloses the read (``min``, ``floor``, ``/ 100``) is never cut.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from idleonwikibot.core.logic.blocks import group_of
from idleonwikibot.overrides.constants import bot_parameter

#: A bracket that does not hold the read is cut when it is longer than this.
SHORT = bot_parameter(48, why="the longest bracket an excerpt keeps whole")
#: A statement is cut only past this many characters, and never shown past ``LONGEST``.
PLAIN = bot_parameter(240, why="the longest statement an excerpt keeps whole")
LONGEST = bot_parameter(1100, why="the longest statement an excerpt shows")
#: How many statements that read the assigned value are shown.
FOLLOWED = bot_parameter(3, why="how many later statements an excerpt follows a value into")
#: How many of the later statements that limit the assigned value are shown past those.
CAPPED = bot_parameter(10, why="the damage formula's soft caps on one factor")
#: A sum with no more other terms than this keeps them.
FEW = bot_parameter(2, why="how many other terms of a sum an excerpt keeps")
_ASSIGNED = re.compile(r"(?P<name>[\w.]+(?:\[[^\]]*\])?) [-+*/]?= ")
#: A line that opens a block: a test, a loop.
_OPENS = re.compile(r"(?:if|elif|else|for|while)\b.*:$")


@dataclass
class _Group:
    """A bracket: its opening character, and its text and inner brackets in order."""

    opened: str
    parts: list[str | _Group] = field(default_factory=list)
    holds: bool = False

    def write(self) -> str:
        return self.opened + self.inner() + _CLOSES[self.opened] if self.opened else self.inner()

    def inner(self) -> str:
        return "".join(one if isinstance(one, str) else one.write() for one in self.parts)

    def is_sum(self) -> bool:
        """Whether it adds its parts up and does nothing else with them."""
        plain = "".join(one if isinstance(one, str) else "#" for one in self.parts)
        return self.opened == "(" and " + " in plain and not re.search(r" [*/%<>-] | (?:==|!=|<=|>=|and|or|if|then|else) |, ", plain)


_CLOSES = {"(": ")", "[": "]"}


def _tree(text: str, start: int) -> _Group:
    """The brackets of ``text``, those holding the character at ``start`` marked; quoted text is no bracket."""
    top = _Group("", holds=True)
    stack, quoted, said = [top], False, ""
    for at, char in enumerate(text):
        if at == start:
            for one in stack:
                one.holds = True
        if char == '"':
            quoted = not quoted
        if quoted or char not in "()[]" or (char in ")]" and len(stack) == 1):
            said += char
            continue
        stack[-1].parts.append(said)
        said = ""
        if char in "([":
            inner = _Group(char)
            stack[-1].parts.append(inner)
            stack.append(inner)
        else:
            stack.pop()
    stack[-1].parts.append(said)
    return top


def _flat(group: _Group) -> None:
    """Open each sum written inside a sum, ``(a + (b + c))`` as ``(a + b + c)``."""
    for one in group.parts:
        if isinstance(one, _Group):
            _flat(one)
    if not group.is_sum():
        return
    parts: list[str | _Group] = []
    for at, one in enumerate(group.parts):
        before = group.parts[at - 1] if at else ""
        after = group.parts[at + 1] if at + 1 < len(group.parts) else ""
        alone = isinstance(before, str) and (before == "" or before.endswith(" + ")) \
            and isinstance(after, str) and (after == "" or after.startswith(" + "))
        if isinstance(one, _Group) and alone and one.is_sum():
            parts.extend(one.parts)
        else:
            parts.append(one)
    group.parts = parts


def _members(group: _Group) -> list[list[str | _Group]]:
    """The terms a sum adds, each as its parts."""
    found: list[list[str | _Group]] = [[]]
    for one in group.parts:
        if isinstance(one, _Group):
            found[-1].append(one)
            continue
        first, *others = one.split(" + ")
        found[-1].append(first)
        found.extend([said] for said in others)
    return found


def _cut(group: _Group, marked: str) -> None:
    """Cut what does not hold the read: the other terms of a sum counted, other long brackets to ``…``."""
    if group.is_sum():
        members = _members(group)
        kept = [one for one in members if any(part.holds if isinstance(part, _Group) else marked in part for part in one)]
        if kept and len(members) - len(kept) > FEW:
            group.parts = [f"…{len(members) - len(kept)} other terms…"]
            for member in kept:
                group.parts += [" + ", *member]
    for one in group.parts:
        if not isinstance(one, _Group):
            continue
        if one.holds:
            _cut(one, marked)
        elif len(one.write()) > SHORT:
            one.parts = ["…"]


def cut_statement(line: str, start: int, end: int) -> str:
    """``line`` with what does not hold the read ``start:end`` cut; the read is written between ``»`` and ``«``."""
    closing = _closing(line, start, end)
    marked = f"{line[:start]}»{line[start:end]}{closing}«"
    rest = line[end + len(closing):]
    whole = marked + rest
    if len(whole) > PLAIN:
        tree = _tree(whole, start)
        _flat(tree)
        _cut(tree, "»")
        whole = tree.write()
    if len(whole) <= LONGEST:
        return whole
    at = whole.index("»")
    first, last = max(0, at - LONGEST // 2), at + LONGEST // 2
    return ("…" if first else "") + whole[first:last] + ("…" if last < len(whole) else "")


def _closing(line: str, start: int, end: int) -> str:
    """What is left of a call read up to one of its arguments: to the bracket that closes it."""
    if "(" not in line[start:end] or line[end - 1:end] == ")":
        return ""
    held = 1
    for at in range(end, len(line)):
        held += {"(": 1, ")": -1}.get(line[at], 0)
        if held == 0:
            return line[end:at + 1]
    return ""


def depth_of(line: str) -> int:
    """How far a line is indented."""
    return len(line) - len(line.lstrip(" "))


def _caps(line: str, name: str) -> bool:
    """Whether ``line`` limits the value ``name`` holds: set again from itself through a power or a least."""
    held = line.strip()
    return held.startswith(f"{name} = ") and re.search(r"\b(?:pow|min)\(", held) is not None and name in held[len(name):]


def excerpt(text: str, start: int, end: int) -> str:
    """The code around the read ``start:end`` of ``text``: the tests it runs in, its statement, and the statements
    that read what it is assigned to."""
    lines = text.split("\n")
    at = text.count("\n", 0, start)
    begins = text.rfind("\n", 0, start) + 1
    line = lines[at]
    shown = [cut_statement(line, start - begins, min(end - begins, len(line)))]
    depth = depth_of(line)
    for above in reversed(lines[:at]):
        if above.strip() and depth_of(above) < depth and _OPENS.match(above.strip()):
            shown.insert(0, above if len(above) <= PLAIN else above[:PLAIN] + "…")
            depth = depth_of(above)
    assigned = _ASSIGNED.match(line.strip())
    name = group_of(assigned, "name") if assigned is not None else "this."
    if assigned is not None and not name.startswith("this.") and assigned.end() <= start - begins - depth_of(line):
        said = re.compile(rf"(?<![\w.]){re.escape(name)}(?![\w\[])")
        later = [(one, found) for one in lines[at + 1:] if (found := said.search(one)) is not None]
        for one, found in later[:FOLLOWED]:
            shown.append(cut_statement(one, found.start(), found.end()))
        caps = [one for one, _ in later[FOLLOWED:] if _caps(one, name)]
        if len(later) > FOLLOWED:
            shown.append(f"… {len(later) - FOLLOWED} more statements read {name}" + (", these limit it:" if caps else ""))
        shown += [one if len(one) <= PLAIN else one[:PLAIN] + "…" for one in caps[:CAPPED]]
    return "\n".join(shown)
