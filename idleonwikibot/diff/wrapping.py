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

#: The operators a line is broken at **inside** a bracket group. The additive
#: ones join here, because inside the brackets the right-nested chain does
#: return to its own depth: ``(1 + (A + (B + C)))`` breaks into ``1``,
#: ``+ (A + ...)`` and so on, one bonus at a time.
DEEP_OPERATORS = (" * ", " / ", " + ", " - ")

#: Where a chain of conditional clauses is broken. `return if A then X else if
#: B then Y else Z` is a list of branches written on one line, and one branch is
#: one mathematical object exactly as one factor of a product is.
CLAUSES = (" else ",)

#: How many times :func:`_deepened` will go down into a line's own brackets. The
#: right-nested sums are long -- ``ResearchStuff.ResearchEXPmulti`` chains 21
#: addends -- so this is a guard against a shape nobody has seen, not a budget.
MAX_DEPTH = 40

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


def wrap(text: str, deep: bool = False) -> str:
    """One rule, broken so that each line carries one read of the game.

    A line that holds fewer than two reads comes back exactly as it was, so the
    great majority of rules render as they always have.

    ``deep`` also goes inside a line's own brackets and along a chain of
    branches -- see :func:`_deepened`. **It is a display step and not a matching
    one**, and the two callers are why. A rule being *shown whole* wants every
    wall broken down; a rule whose changed lines are being *paired* wants the
    two sides to break at the same places. Deepening the pairing cost
    `DamageDealed.Max` and `Spelunk.SpelunkingEfficiency` their term readings,
    because the two builds' lines then split differently -- decision 163's
    warning, in the place where it really applies.
    """
    found: list[str] = []
    for line in text.splitlines():
        found.extend(_wrapped(line, deep))
    return "\n".join(found)


def _wrapped(line: str, deep: bool = False) -> list[str]:
    """One line as the lines it is shown on.

    An unbalanced line is left alone. The renderer breaks a long statement
    across lines -- ``for (r = a.engine`` and then ``b = 0; b < d):`` -- and
    half a statement has no depth to measure, so the bracket test
    :mod:`diff.tokens` already applies to fragments is applied here too.
    """
    if not balanced(line):
        return [line]
    indent = " " * (len(line) - len(line.lstrip())) + CONTINUATION
    pieces = _factors(line)
    body = _body(line)
    # The first factor carries the assignment target, which is the statement's
    # subject and not one of the things being multiplied. Counting it splits
    # `X = 2 * X` -- one bonus doubled -- into two lines.
    judged = [line[max(start, body) : end] for start, end in pieces]
    # Two factors that read, or -- when a rule is being shown whole and every
    # wall is worth breaking -- one factor that reads twice. `cache.X *= i *
    # pow(...) * (1 + (save.TowerInfo[t] - 1) * CustomLists.TowerInfo[t][2] /
    # 100)` is that shape: one factor of three holds both reads, so the product
    # never split and the two reads stayed on one line.
    reading = sum(1 for one in judged if reads_the_game(one))
    crowded = deep and any(_reads(one) > 1 for one in judged)
    if len(pieces) < 2 or (reading < 2 and not crowded):
        # No product to break, which is not the same as nothing to break: a
        # chain of branches is written on one line and holds one bonus per
        # branch. `_deepened` is where the line still gets its turn.
        return _deepened(line, indent) if deep else [line]
    found = [line[pieces[0][0] : pieces[0][1]]]
    for (start, end), one in zip(pieces[1:], judged[1:], strict=True):
        if reads_the_game(one):
            found.append(indent + line[start:end])
        else:
            # A factor that is only arithmetic joins the read above it, which
            # is what keeps `/ 100` under the bonus it is a percentage of.
            found[-1] = f"{found[-1]} {line[start:end]}"
    if not deep:
        return found
    return [out for one in found for out in _deepened(one, indent)]


def _deepened(line: str, indent: str, depth: int = 0) -> list[str]:
    """One line broken inside its own brackets, if it still holds two reads.

    **Conditional, not blanket**, and that is the whole of the difference from
    what decision 163 measured and rejected. Recursing into every factor made
    `KillPerKill` worse -- 2 marked lines became 5 -- because the two sides then
    split differently and the compiler's right-nested sums never return to depth
    zero at the top level. Inside a bracket group they do, and the only lines
    that reach here are the ones the top-level pass left carrying two reads, so
    a line that is already one object is never touched.

    `ResearchStuff.ResearchEXPmulti` is what it is for: a `return (1 + (A + (B +
    ...)))` chaining 21 bonuses onto one line. The indent does not step per
    level, because a right-nested chain is a list of addends and not twenty
    nestings of anything a reader cares about.
    """
    if depth >= MAX_DEPTH or _reads(line[_body(line) :]) < 2:
        return [line]
    # A chain of branches first, because it is the outer structure: breaking
    # into one branch's brackets while the next branch is still on the line
    # would put the two at different depths on the page. It can come to
    # nothing -- a continuation line that already begins `else` finds only its
    # own leading `else` -- and then the brackets still get their turn.
    clauses = _factors(line, CLAUSES)
    broken = _emitted(line, clauses, len(line), indent, depth)
    if broken is not None:
        return broken
    inner = _group(line)
    if inner is None:
        return [line]
    start, stop = inner
    addends = _chain(line[start:stop])
    if addends is not None and len(addends) > 2:
        return _around(line, start, stop, addends, depth)
    pieces = _factors(line, DEEP_OPERATORS, start, stop)
    if len(pieces) < 2:
        return [line]
    return _around(line, start, stop, [line[at:end] for at, end in pieces], depth)


def _around(
    line: str, start: int, stop: int, parts: list[str], depth: int
) -> list[str]:
    """The bracket on the line that opens it, the parts inside, then the closer.

    The alternative -- what this did first -- keeps the opener on the same line
    as the first part and glues the closer to the last, so `max(` opens and
    three lines later something ends in `)))` with no way to see which bracket
    closed where. **55 lines across the archive's 48 pairs are that shape.**
    A bracket that opens on its own line and closes on its own line is the one
    arrangement where a reader can see the nesting without counting.

    Indented from *this* line rather than from the statement, so a group nested
    inside a product steps in from the line that opened it.
    """
    here = " " * (len(line) - len(line.lstrip()))
    inside = here + CONTINUATION
    found = [line[:start]]
    for one in parts:
        if not one:
            continue
        if reads_the_game(one) or len(found) == 1:
            found.append(inside + one)
        else:
            # A part that is only arithmetic joins the read above it, which is
            # what keeps `/ 100` under the bonus it is a percentage of.
            found[-1] = f"{found[-1]} {one}"
    found.append(here + line[stop:])
    if len(found) < 3 or any(one == line for one in found):
        return [line]
    return [found[0], *(
        out for one in found[1:-1] for out in _deepened(one, inside, depth + 1)
    ), found[-1]]


def _chain(text: str) -> list[str] | None:
    """A right-nested sum as its addends, or ``None`` if the text is not one.

    **This is the one place a bracket the build wrote is dropped, and it is why
    the wrapping is a rewrapping everywhere else.** The compiler writes
    ``A + B + C`` as ``A + (B + (C))``, so `ResearchStuff.ResearchEXPmulti`'s
    twenty-one bonuses arrive with **twenty-one closing brackets stacked on the
    last one** -- and a reader shown that has been shown the machine's
    associativity rather than the game's sum.

    The sum's *own* bracket is kept, and that is not a nicety. The line reads
    ``1 + (A + B + ...) / 100``: flattening that bracket away as well gives
    ``1 + A + B + ... / 100``, which is a different number, because the divisor
    divides the sum and not its last term.

    Only ``+`` chains, never ``-``: ``A - (B + C)`` is ``A - B - C``, and
    redistributing a sign is an edit rather than a rewrap.
    """
    spans = _factors(text, (" + ",))
    if len(spans) < 2:
        return None
    found = [text[at:end] for at, end in spans[:-1]]
    last = text[spans[-1][0] : spans[-1][1]]
    inner = _group(last)
    if last.startswith("+ (") and inner is not None and inner[1] == len(last) - 1:
        deeper = _chain(last[inner[0] : inner[1]])
        if deeper is not None:
            return [*found, "+ " + deeper[0], *deeper[1:]]
    return [*found, last]


def _emitted(
    line: str, pieces: list[tuple[int, int]], tail: int, indent: str, depth: int
) -> list[str] | None:
    """The pieces as lines, with anything after ``tail`` kept on the last.

    ``None`` when the split came to nothing, so the caller can try another way
    of breaking the line. Two things count as nothing: a piece with no content,
    and a piece handed back unchanged. The second is the one that matters -- a
    continuation line beginning ``else`` finds its own leading ``" else "`` and
    splits into a blank and itself, which recursed forty deep and emitted forty
    blank lines before the depth cap caught it.
    """
    if len(pieces) < 2:
        return None
    found = [line[: pieces[0][1]]]
    for at, end in pieces[1:]:
        one = line[at:end]
        if reads_the_game(one):
            found.append(indent + one)
        else:
            found[-1] = f"{found[-1]} {one}"
    found[-1] += line[tail:]
    if len(found) < 2 or any(not one.strip() or one == line for one in found):
        return None
    return [out for one in found for out in _deepened(one, indent, depth + 1)]


def _reads(text: str) -> int:
    """How many reads of the game a fragment carries."""
    return len(READ.findall(text)) + sum(
        1 for name in CALL.findall(text) if name not in MATHS and name not in LANGUAGE
    )


def _group(line: str) -> tuple[int, int] | None:
    """The inside of the line's one outermost bracket group, if it has one.

    ``None`` when it has none or more than one: two groups at the top level
    means the top-level pass already had somewhere to break, and breaking into
    the first of them would put its closing bracket on a different line from
    the second group's opener. An empty pair is not a group -- ``Dungon()``
    opens and closes with nothing in it, and taking that as the group left the
    real one unbroken.
    """
    found: list[tuple[int, int]] = []
    opened = None
    for index, char, depth in _scan(line):
        if depth or char not in "([)]":
            continue
        if char in "([":
            opened = index
        elif opened is not None:
            if index > opened + 1:
                found.append((opened + 1, index))
            opened = None
    return found[0] if len(found) == 1 else None


def _body(line: str) -> int:
    """Where the statement's right-hand side starts, or 0 if it has no target."""
    for index, char, depth in _scan(line):
        if char != "=" or depth or line[index : index + 2] in ("==", "=>"):
            continue
        if index and line[index - 1] in "=!<>":
            continue
        return index + 1
    return 0


def _factors(
    line: str,
    operators: tuple[str, ...] = OPERATORS,
    start: int = 0,
    stop: int | None = None,
) -> list[tuple[int, int]]:
    """Where each factor of ``line[start:stop]`` begins and ends.

    The spans abut across the single space the operator was cut at, so joining
    the pieces back with one space rebuilds the line exactly -- which is what
    keeps this a rewrapping rather than an edit.

    ``start`` and ``stop`` bound one bracket group's contents, for
    :func:`_deepened`. The depth breaks are taken relative to whatever depth the
    span opens at, so a group's own brackets do not read as nesting.
    """
    stop = len(line) if stop is None else stop
    cuts: list[int] = []
    skip = 0
    base: int | None = None
    for index, _, depth in _scan(line):
        if not start <= index < stop:
            continue
        if base is None:
            base = depth
        if index < skip or depth != base or index == start:
            continue
        for operator in operators:
            if line.startswith(operator, index):
                cuts.append(index)
                skip = index + len(operator)
                break
    spans, at = [], start
    for cut in cuts:
        spans.append((at, cut))
        at = cut + 1
    spans.append((at, stop))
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
