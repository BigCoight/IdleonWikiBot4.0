"""Compare the pages this project writes against a reference export of the same.

The reference is 3.0's ``exported/wikitext``, and the comparison has to be a
count rather than an impression: how many pages are the same byte for byte, and
for the rest, *why* each line differs.

**Most differences are not defects, and four of the reasons are mechanical.**
The reference was produced by a reader that split the game's rows on punctuation
and so lost it from every line it stored; by one that truncated a value's leading
characters; and by one that wrote the word ``Unknown`` where it had no value at
all. Those are named here rather than left for a person to sort by eye, because
there are thousands of them and they would bury the handful that mean something.

What is left over -- a value that is simply different -- is not classified. It is
either the game having changed since the reference was written or this project
rendering it differently, and **nothing in the two files can tell those apart**:
that answer is in the version history, and it is a person's to give.
"""

from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass, field
from difflib import SequenceMatcher
from enum import StrEnum
from pathlib import Path

#: Characters the reference's reader removed from the text it stored. It split
#: the game's rows on these, so every one of them is gone from every line of
#: dialogue it kept -- measured on the reference itself, where the NPC pages hold
#: no semicolon and no double quote at all, and 1,898 apostrophes, which is why
#: the apostrophe is not in this set.
LOST = re.compile(r'[,";]')

#: A line that sets a template parameter, e.g. ``|world=Blunder Hills``.
PARAMETER = re.compile(r"^\|([A-Za-z0-9_]+) ?=(.*)$", re.DOTALL)

#: Parameters holding prose a person wrote on the wiki rather than anything the
#: game says.
PROSE = frozenset({"notes", "description"})

#: What the reference writes into a field it has no value for. It is a word, not
#: an absence, so it reaches the page looking exactly like an answer.
PLACEHOLDER_VALUE = "Unknown"


class Kind(StrEnum):
    """Why one line differs from the reference's line."""

    #: Identical once the reference's lost commas and quotes are ignored.
    PUNCTUATION = "punctuation"
    #: The reference holds a suffix of what this project holds, having lost
    #: leading
    #: characters. Its reader stripped a set of letters, not a prefix.
    TRUNCATION = "truncation"
    #: A parameter holding prose somebody wrote about the thing.
    PROSE = "prose"
    #: The reference states ``Unknown`` where it has no value and this project
    #: writes nothing. A field nobody has filled in, said two ways.
    PLACEHOLDER = "placeholder"
    #: A parameter one side writes and the other leaves out.
    ABSENT = "absent parameter"
    #: Anything else: the values are simply different.
    VALUE = "value"


@dataclass(frozen=True, slots=True)
class Difference:
    """One line that is not the same on both sides."""

    page: str
    kind: Kind
    reference: str
    ours: str


@dataclass
class Report:
    """What comparing two trees of pages found."""

    identical: list[str] = field(default_factory=list)
    differing: list[str] = field(default_factory=list)
    #: Pages the reference has and this project does not write.
    missing: list[str] = field(default_factory=list)
    #: Pages this project writes that the reference does not have.
    added: list[str] = field(default_factory=list)
    differences: list[Difference] = field(default_factory=list)

    @property
    def shared(self) -> int:
        return len(self.identical) + len(self.differing)

    def by_kind(self) -> Counter[Kind]:
        return Counter(one.kind for one in self.differences)

    def pages_by_kind(self) -> dict[Kind, set[str]]:
        found: dict[Kind, set[str]] = {}
        for one in self.differences:
            found.setdefault(one.kind, set()).add(one.page)
        return found

    def explained(self, kinds: frozenset[Kind]) -> list[str]:
        """Pages every one of whose differences is of a kind in ``kinds``.

        A page here is one the reference and this project agree about, once the
        reference's own damage is set aside. It is the number that says whether
        the rendering is right; the byte-identical count says whether the
        reference is reproducible, which is a different question.
        """
        seen: dict[str, set[Kind]] = {}
        for one in self.differences:
            seen.setdefault(one.page, set()).add(one.kind)
        return sorted(page for page, found in seen.items() if found <= kinds)


def parameter_of(line: str) -> tuple[str, str] | None:
    found = PARAMETER.match(line)
    return (found.group(1), found.group(2)) if found else None


def classify(reference: str, ours: str) -> Kind:
    """Name the one reason these two lines differ."""
    theirs_parameter = parameter_of(reference)
    ours_parameter = parameter_of(ours)
    if theirs_parameter and theirs_parameter[0] in PROSE:
        return Kind.PROSE
    if ours_parameter and ours_parameter[0] in PROSE:
        return Kind.PROSE
    if theirs_parameter and theirs_parameter[1] == PLACEHOLDER_VALUE:
        return Kind.PLACEHOLDER
    if not reference or not ours:
        return Kind.ABSENT
    if theirs_parameter and ours_parameter and theirs_parameter[0] != ours_parameter[0]:
        return Kind.ABSENT
    if LOST.sub("", reference) == LOST.sub("", ours):
        return Kind.PUNCTUATION
    if theirs_parameter and ours_parameter:
        theirs_value, ours_value = theirs_parameter[1], ours_parameter[1]
        if theirs_value and ours_value.endswith(theirs_value):
            return Kind.TRUNCATION
    return Kind.VALUE


def compare_page(page: str, reference: str, ours: str) -> list[Difference]:
    """Every line of one page that differs, each with its reason."""
    left = reference.splitlines()
    right = ours.splitlines()
    found: list[Difference] = []
    matcher = SequenceMatcher(None, left, right, autojunk=False)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        theirs = left[i1:i2]
        mine = right[j1:j2]
        for index in range(max(len(theirs), len(mine))):
            a = theirs[index] if index < len(theirs) else ""
            b = mine[index] if index < len(mine) else ""
            found.append(Difference(page, classify(a, b), a, b))
    return found


def compare_tree(reference: Path, ours: Path) -> Report:
    """Compare one repository's directory of pages against the reference's.

    Args:
        reference: A directory of ``.txt`` pages, as 3.0 wrote them.
        ours: The directory this project wrote.
    """
    report = Report()
    theirs = {path.stem: path for path in sorted(reference.glob("*.txt"))}
    mine = {path.stem: path for path in sorted(ours.glob("*.txt"))}

    report.missing = sorted(set(theirs) - set(mine))
    report.added = sorted(set(mine) - set(theirs))

    for name in sorted(set(theirs) & set(mine)):
        want = theirs[name].read_text(encoding="utf-8")
        got = mine[name].read_text(encoding="utf-8")
        if want == got:
            report.identical.append(name)
            continue
        report.differing.append(name)
        report.differences.extend(compare_page(name, want, got))
    return report
