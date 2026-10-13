"""Stats the game computes inline in a screen's or an event's code, not in a stat block.

Most stats are a branch of a ``_customBlock_`` function (:mod:`stat_formulas`).
A few are computed where they are used: the Alchemy screen counts its bubble
slots in its own loop, the shrine code decides whether a shrine keeps its EXP.
Each is stored here as a rule of the ``Screen`` block, in the record shape of
``stat_formulas``, so `StatBonusRepo` reads its terms like any other stat's.

Each site is named by the game's own term it holds (:data:`SITES`), and its
rule is the expression around that term: from the term out to the first
``,``, ``;``, assignment or bracket that encloses it. The terms are what the
rule is read for; the expression keeps them in the code's own words.

**A hand reader**: a shape reads holes inside a pattern, not the whole
expression enclosing a term, and these expressions differ in shape.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.misc.stat_formulas import StatFormulasRecord

#: The block the rules are filed under.
BLOCK = "Screen"
#: Each rule, by its branch name, and the game's term that marks its site.
SITES: dict[str, str] = {
    # The Alchemy screen: 2 bubble slots with the bribe, 3 with the Pet Arena bonus too.
    "BubbleSlots": r'_customBlock_GetBribeBonus\("15"\)\?',
    # The shrines gain EXP away from their map with the legend talent.
    "ShrineAwayExp": r'_customBlock_Thingies\("LegendPTS_bonus",38,0\)',
    # A moved shrine keeps its EXP with the Jade Emporium upgrade.
    "ShrineMoveExp": r'_customBlock_Ninja\("EmporiumBonus",19,0\)',
    # A crafted item's rolled stats: up to +12 with the bribe, +4 without.
    "CraftedStatRoll": r'randomInt\(1\+6\*\w+\._customBlock_GetBribeBonus\("28"\)',
    # Worship Tower Defence's starting points.
    "WorshipStartPoints": r'BoxRewards\.h\["18c"\]',
}
OPEN, CLOSE = "([{", ")]}"


def _skip_string(text: str, at: int, step: int) -> int:
    """The index past the string literal whose quote is at ``at``, walking by ``step``."""
    quote, at = text[at], at + step
    while 0 <= at < len(text) and text[at] != quote:
        at += step
    return at + step


def _is_assignment(text: str, at: int) -> bool:
    return text[at] == "=" and text[at - 1] not in "=!<>" and text[at + 1] != "="


#: Calls that only wrap a value; a term inside one belongs to the expression around it.
WRAPPERS = frozenset({"asNumber", "round", "min", "max", "floor", "ceil", "pow"})


def _opens_group(text: str, at: int) -> bool:
    """Whether the ``(`` at ``at`` groups (after an operator) or wraps a value (a :data:`WRAPPERS` call)."""
    before = at - 1
    while before >= 0 and text[before] == " ":
        before -= 1
    if before < 0 or text[before] in "+-*/%&|!<>=?:(,":
        return True
    name = re.search(r"[\w.$]+$", text[:before + 1])
    return name is not None and name.group(0).rsplit(".", 1)[-1] in WRAPPERS


def enclosing(text: str, start: int, end: int) -> str:
    """The expression enclosing ``text[start:end]``: out through grouping brackets and value
    wrappers to the first separator, assignment or other bracket that is not closed inside it."""
    held = text[start:end]
    depth, opened, at = 0, 0, start - 1
    while at >= 0:
        char = text[at]
        if char in "\"'":
            at = _skip_string(text, at, -1)
            continue
        if char in CLOSE:
            depth += 1
        elif char in OPEN:
            if depth == 0:
                if char == "(" and _opens_group(text, at):
                    opened += 1
                else:
                    break
            else:
                depth -= 1
        elif depth == 0 and (char in ",;" or _is_assignment(text, at)):
            break
        at -= 1
    left = at + 1
    depth = opened + sum(held.count(one) for one in OPEN) - sum(held.count(one) for one in CLOSE)
    at = end
    while at < len(text):
        char = text[at]
        if char in "\"'":
            at = _skip_string(text, at, 1)
            continue
        if char in OPEN:
            depth += 1
        elif char in CLOSE:
            if depth == 0:
                break
            depth -= 1
        elif depth == 0 and char in ",;":
            break
        at += 1
    return text[left:at].strip()


def read_screen_formulas(root: Node, source: bytes) -> Record:
    """Each site's rule; a site the build lacks, or holds twice, is refused by name.

    Raises:
        FactNotFound: If no site is found at all.
    """
    text = source.decode("utf-8", errors="replace")
    rules: dict[str, object] = {}
    refused: dict[str, str] = {}
    for name, pattern in SITES.items():
        found = list(re.finditer(pattern, text))
        if len(found) != 1:
            refused[f"{BLOCK}.{name}"] = f"{pattern} occurs {len(found)} times"
            continue
        rules[name] = {"inputs": [], "statements": [], "expression": enclosing(text, *found[0].span())}
    if not rules:
        raise FactNotFound("screen formulas: none of the sites is in this build")
    return {"blocks": {BLOCK: rules}, "refused": refused}


SCREEN_FORMULAS = Fact(
    name="screen_formulas",
    at=WHOLE_FILE,
    about="stats the game computes inline in a screen's or an event's code",
    read=read_screen_formulas,
    gives=StatFormulasRecord,
)
