"""Breaking one long rule line so an ordinary line diff can find the change.

Task 21's whole-rule fallback stopped the term matcher printing ``* (1 +)`` as
a finding, and showing the rule whole is right. It is not enough on its own.
Measured on ``ArbitraryCode.KillPerKill``, 1.19 -> 1.20: the reader was shown
**3,580 characters** to find the **80** that changed, as two unwrapped lines of
1,750 and 1,830 characters. The change is one factor inserted twice --
``* (1 + RoyalG("StatueBon", 2, 0) / 100)`` -- and asked what differed, the
character diff answered with two fragments neither of which is an expression.

**A line carries one read of the game's data or the player's save.** That is
the maintainer's own rule, one level down from where Task 21 applied it. A
formula in this game is a product of bonuses; giving each bonus its own line
means the ordinary line diff isolates an inserted one, and the factors are
already delimited so nothing has to be re-parsed.

What rides along and what gets its own line, from the maintainer's three
worked cases:

===============================================================  ===========
``cache.DNSM.SailzArtiBonusL[25] = 2 * cache.DNSM.SailzArtiBonusL[25]``  one line
``cache.DNSM.HoleozDNm / 500``                                   one line
``return max(0, save.Meals[0][73] - 75) * Summoning2("BonusAmountcook", t, 0)``  two
===============================================================  ===========

Length has nothing to do with it. The first two hold one read each -- a bare
``2`` and a bare ``500`` are arithmetic, not a second bonus -- and the third
holds two. The assignment target is not counted, or the first case would split
on the same name appearing on both sides of its own ``=``.

**This is display only.** ``_rules.json`` is what the logic diff compares and
it is archived; reformatting it would make every capture taken before differ
from every one after, on every rule it touched. Decision 52 describes that
boundary, it cost 260 rules once, and a capture whose bundle Steam has
overwritten cannot be re-derived to undo it.
"""

from __future__ import annotations

import re
from collections.abc import Iterator

from idleonwikibot.diff.tokens import balanced

#: The operators a product is broken at. Only the multiplicative ones: a sum
#: of bonuses is written by the compiler as a right-nested chain that never
#: returns to depth zero, so there is nothing there to break at, and the
#: divisor of a percentage belongs to the bonus above it -- ``/ 100`` on a line
#: of its own is not a mathematical object.
OPERATORS = (" * ", " / ")

#: Names that are arithmetic. A factor holding only these and literals is how a
#: bonus is scaled, not a second bonus.
MATHS = frozenset({
    "max", "min", "pow", "round", "floor", "ceil", "abs", "log", "getLOG",
    "Log2", "sqrt", "randomInt", "randomFloat", "randomFloatBetween",
    "getRandom", "makeRandom",
})

#: Names that are the language, this project's own rendering, or the engine.
#: ``return (`` and ``if (`` read as calls to anything matching a name followed
#: by a bracket, and an engine cast says nothing about what is being cast.
LANGUAGE = frozenset({
    "if", "elif", "else", "then", "for", "return", "and", "or", "not", "in",
    "str", "len", "keys", "range", "indexOf", "push", "__cast", "getBehavior",
    "mapCount", "asNumber", "call", "split", "charAt", "substring", "replace",
    "toUpperCase", "contains", "startswith", "get", "remove", "deepCopyMap",
    "mapContainsValue",
})

#: The containers whose contents are the game's, not a temporary's. The same
#: four prefixes decisions 23 and 65 put on a read, which is what makes this
#: test agree with what the page already says.
READ = re.compile(r"\b(?:save|cache|CustomLists|CustomMaps)\.")

#: Anything shaped like a call. Judged by name against the two lists above;
#: **a name in neither counts as a read**, so a function the next patch
#: introduces gets its own line rather than being folded silently into another.
CALL = re.compile(r"\b([A-Za-z_]\w*)\s*\(")

#: What a continuation line is indented by, beyond its statement's own indent.
CONTINUATION = "    "


def reads_the_game(text: str) -> bool:
    """Whether a fragment reaches the game's data or the player's save.

    Args:
        text: One factor of a product, as it is written in the rule.
    """
    if READ.search(text):
        return True
    return any(name not in MATHS and name not in LANGUAGE for name in CALL.findall(text))


def wrap(text: str) -> str:
    """One rule, broken so that each line carries one read of the game.

    A line that holds fewer than two reads comes back exactly as it was, so the
    great majority of rules render as they always have.
    """
    found: list[str] = []
    for line in text.splitlines():
        found.extend(_wrapped(line))
    return "\n".join(found)


def _wrapped(line: str) -> list[str]:
    """One line as the lines it is shown on.

    An unbalanced line is left alone. The renderer breaks a long statement
    across lines -- ``for (r = a.engine`` and then ``b = 0; b < d):`` -- and
    half a statement has no depth to measure, so the bracket test
    :mod:`diff.tokens` already applies to fragments is applied here too.
    """
    if not balanced(line):
        return [line]
    pieces = _factors(line)
    if len(pieces) < 2:
        return [line]
    body = _body(line)
    # The first factor carries the assignment target, which is the statement's
    # subject and not one of the things being multiplied. Counting it splits
    # `X = 2 * X` -- one bonus doubled -- into two lines.
    judged = [line[max(start, body) : end] for start, end in pieces]
    if sum(1 for one in judged if reads_the_game(one)) < 2:
        return [line]
    indent = " " * (len(line) - len(line.lstrip())) + CONTINUATION
    found = [line[pieces[0][0] : pieces[0][1]]]
    for (start, end), one in zip(pieces[1:], judged[1:], strict=True):
        if reads_the_game(one):
            found.append(indent + line[start:end])
        else:
            # A factor that is only arithmetic joins the read above it, which
            # is what keeps `/ 100` under the bonus it is a percentage of.
            found[-1] = f"{found[-1]} {line[start:end]}"
    return found


def _body(line: str) -> int:
    """Where the statement's right-hand side starts, or 0 if it has no target."""
    for index, char, depth in _scan(line):
        if char != "=" or depth or line[index : index + 2] in ("==", "=>"):
            continue
        if index and line[index - 1] in "=!<>":
            continue
        return index + 1
    return 0


def _factors(line: str) -> list[tuple[int, int]]:
    """Where each depth-zero factor of the line begins and ends.

    The spans abut across the single space the operator was cut at, so joining
    the pieces back with one space rebuilds the line exactly -- which is what
    keeps this a rewrapping rather than an edit.
    """
    cuts = []
    skip = 0
    for index, _, depth in _scan(line):
        if index < skip or depth or not index:
            continue
        for operator in OPERATORS:
            if line.startswith(operator, index):
                cuts.append(index)
                skip = index + len(operator)
                break
    spans, start = [], 0
    for cut in cuts:
        spans.append((start, cut))
        start = cut + 1
    spans.append((start, len(line)))
    return spans


def _scan(line: str) -> Iterator[tuple[int, str, int]]:
    """Each character with the bracket depth it sits at, quotes respected.

    Depth is reported *outside* the bracket for both an opener and its closer,
    so a factor's own brackets never look like nesting to the caller. Only
    ``(`` and ``[`` count, matching :func:`diff.tokens.balanced`: an annotated
    call carries the game's own text -- ``ArcadeBonus(63 = +{% Research)`` --
    and a brace in it does not close.
    """
    depth = 0
    quote = ""
    for index, char in enumerate(line):
        if quote:
            yield index, char, depth
            if char == quote:
                quote = ""
        elif char in "\"'":
            quote = char
            yield index, char, depth
        elif char in "([":
            yield index, char, depth
            depth += 1
        elif char in ")]":
            depth -= 1
            yield index, char, depth
        else:
            yield index, char, depth
