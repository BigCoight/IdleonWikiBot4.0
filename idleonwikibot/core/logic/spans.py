"""Say which save slots a loop's indexed read actually walks over.

``save.TowerInfo[9 + s]`` inside ``for s in range(floor(save.TowerSlots))`` reads
slots **9 through 8 + save.TowerSlots**. The index alone does not say that; the
span does, and it says it as one term, so the changelog's one-read-per-line
slicing and this agree rather than fight.

**The bound is substituted inline and there is no footnote.** A literal bound
resolves the whole way -- ``range(4)`` with ``[9 + s]`` gives ``[9..12]`` -- and
an expression bound keeps its expression. ``range(N)`` is ``0..N-1``, so the
upper end is ``offset + N - 1`` and a span is never one slot wider than its loop.

## What this refuses, and why the refusals are most of the module

Measured on 1.20a over the rendered statement tree, of **698** ``save.``
subscripts whose index has the loop-variable shape:

| | sites |
| --- | ---: |
| the rule's own input (`t` 447, `i` 51, `s` 6) | **504** |
| assigned earlier in the rule | 109 |
| **a loop variable with a derivable bound** | **62** |
| free variable, no source in the rule | 18 |
| the counter of a loop the range idiom never reached | 5 |

Seven tenths of what looks like a loop variable is the argument the caller
passed. ``save.Ninja[floor(t)]`` is one slot chosen by that argument, not a
range, and a span there would be a confident wrong claim about what the rule
reads -- decision 22's failure with arithmetic in front of it. Naming the input
is what makes those readable, which is `logic.inputs`' job, not this one.

So a span is written only where the tree proves it: the index holds exactly one
variable, that variable is the loop variable of an enclosing ``for … in
range(…)``, the loop body never reassigns it, and the arithmetic around it is an
addition or subtraction of a literal. A multiplied index (``2 * s``) walks over
every other slot and is not a span at all; it is left alone.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from idleonwikibot.core.logic.blocks import Block, Leaf, Statement, _split_top, _uses

#: A converted loop, which is the only kind that says what its variable ranges
#: over. An unconverted ``for (…)`` header is exactly the case where nobody
#: knows, and it stays that way.
_RANGE_HEADER = re.compile(r"^for (\w+) in range\((.+)\):$")

#: A read of the player's save at one subscript, with the brackets balanced by
#: the scan rather than by the pattern. The container is captured because
#: whether a span is worth writing depends on it.
_SAVE_READ = re.compile(r"\bsave\.(\w+)\[")

#: What separates a loop header from the note after it. `#` occurs nowhere in
#: the 1,070 rendered rules, so it cannot be mistaken for anything the game
#: wrote, and it is what a Python-like pseudocode reader expects (decision 39).
#:
#: **One space, not four.** Decision 163 asserts that joining a wrapped line's
#: pieces with a single space rebuilds it word for word, over every rule of the
#: installed build -- which is what makes the wrapping a rewrapping rather than
#: an edit. Any run of two or more spaces breaks that, wrapped or not. Four
#: spaces read better and cost the invariant, so they went.
COMMENT = " # "

#: An index that is one variable, optionally offset by a literal and optionally
#: wrapped in a rounding call. `floor(v)` is `v` for an integer counter, and the
#: compiler writes one round nearly everywhere.
_INDEXED = re.compile(
    r"^(?:(floor|round|ceil)\()?\s*"
    r"(?:(?P<pre>\d+) (?P<preop>[-+]) )?"
    r"(?P<name>[A-Za-z_]\w*)"
    r"(?: (?P<postop>[-+]) (?P<post>\d+))?"
    r"\s*\)?$"
)


@dataclass
class Spans:
    """How many spans were written, and how many were refused and why."""

    written: int = 0
    #: The index named a variable no enclosing `range` loop declares -- an input,
    #: an earlier assignment, or a counter of a loop nothing converted.
    not_a_loop_variable: int = 0
    #: The loop variable is reassigned inside the body, so the span it looks like
    #: it walks is not the span it walks.
    reassigned: int = 0
    #: The index does arithmetic a span cannot describe -- a multiplication, a
    #: second variable, another read.
    not_a_span: int = 0
    #: The span covers the whole of the container it indexes, because the loop
    #: is bounded by that container's own length. Provable and not worth
    #: printing: `save.AnvilPA[0..len(save.AnvilPA) - 1]` says exactly what
    #: `for s in range(len(save.AnvilPA))` said one line above, at five times
    #: the width. 36 of the corpus's 61 provable spans are this.
    whole_container: int = 0


def resolve_spans(statements: list[Statement]) -> tuple[list[Statement], Spans]:
    """Note on each loop which save slots it walks, leaving its reads alone."""
    found = Spans()
    return _walk(statements, {}, found, {}), found


def _walk(
    statements: list[Statement],
    bounds: dict[str, str],
    found: Spans,
    sink: dict[str, list[str]],
) -> list[Statement]:
    """Walk a block, gathering each loop's spans onto that loop's own header.

    ``sink`` collects spans by the loop variable that produced them, so a read
    inside an inner loop that indexes on the *outer* loop's variable is noted on
    the outer loop, which is the one it is true of. Each loop takes its own
    variable's spans off the sink as it closes; anything left belongs further
    out.
    """
    out: list[Statement] = []
    for statement in statements:
        if isinstance(statement, Leaf):
            _collect(statement.text, bounds, found, sink)
            out.append(statement)
            continue
        header = _RANGE_HEADER.match(statement.header)
        inner = dict(bounds)
        variable = ""
        if header is not None:
            variable, bound = header.group(1), header.group(2)
            # A loop that writes its own variable is walking something other
            # than `range(N)` says, so nothing inside it can be spanned by it.
            # Nor does a loop that can stop early: `range(9)` is how far it may
            # go, not how far it goes, and `walks save.X[0..8]` on a loop that
            # breaks at the first zero is a confident claim about eight slots
            # it may never read.
            stops = _reassigned(statement.body, variable) or _breaks(statement.body)
            inner[variable] = "" if stops else bound
        _collect(statement.header, bounds, found, sink)
        body = _walk(statement.body, inner, found, sink)
        out.append(Block(_headline(statement.header, sink.pop(variable, [])), body))
    return out


def _breaks(statements: list[Statement]) -> bool:
    """Whether this loop's own body can stop it early.

    A `break` inside a *nested* loop belongs to that loop and says nothing
    about this one, so nested loops are not looked into.
    """
    for statement in statements:
        if isinstance(statement, Leaf):
            if statement.text.strip() == "break":
                return True
            continue
        if _RANGE_HEADER.match(statement.header) or statement.header.startswith(
            ("for ", "while ")
        ):
            continue
        if _breaks(statement.body):
            return True
    return False


def _headline(header: str, spans: list[str]) -> str:
    """A loop header, with what it walks noted after it.

    The span goes here and not on the read because here is where it is true. At
    one iteration ``save.TowerInfo[9 + s]`` reads **one** slot; the loop as a
    whole reads nine. Writing ``save.TowerInfo[9..17]`` on the read said the
    rule reads nine of them every time round, which is more informative and
    false -- and the same rule two loops down already showed the honest shape,
    because ``save.Meals[0][s]`` needed no resolving and so was left alone.

    Measured on 1.20a: every span the pass can derive sits inside a loop body,
    so the read was the one place a span could appear and the one place it was
    wrong.
    """
    if not spans:
        return header
    return f"{header}{COMMENT}walks {', '.join(spans)}"


def _reassigned(body: list[Statement], variable: str) -> bool:
    """Whether the loop's own variable is written anywhere inside it."""
    for statement in body:
        text = statement.text if isinstance(statement, Leaf) else statement.header
        head = text.split(" = ")[0].strip() if " = " in text else ""
        if head == variable or re.search(rf"(?<![\w.]){re.escape(variable)}\+\+", text):
            return True
        if isinstance(statement, Block) and _reassigned(statement.body, variable):
            return True
    return False


def _collect(
    text: str, bounds: dict[str, str], found: Spans, sink: dict[str, list[str]]
) -> None:
    """Note every span this line's save reads prove, against their loop variable.

    Scanned even where no loop is open, because the refusals are the number
    worth reporting: a variable-indexed save read outside every converted loop
    is the case where a span would have been a guess, and counting it is what
    makes "62 provable of 698 that look provable" a measurement.
    """
    if "save." not in text:
        return
    for match in _SAVE_READ.finditer(text):
        close = _closing(text, match.end() - 1)
        if close is None:
            continue
        container = f"save.{match.group(1)}"
        reached = _span(text[match.end() : close], container, bounds, found)
        if reached is None:
            continue
        variable, span = reached
        noted = f"{container}[{span}]"
        # Two reads of the same slots are one fact about the loop.
        if noted not in sink.setdefault(variable, []):
            sink[variable].append(noted)


def _closing(text: str, opening: int) -> int | None:
    """The index of the ``]`` matching the ``[`` at ``opening``, or None."""
    depth = 0
    for position in range(opening, len(text)):
        if text[position] == "[":
            depth += 1
        elif text[position] == "]":
            depth -= 1
            if depth == 0:
                return position
    return None


def _span(
    inner: str, container: str, bounds: dict[str, str], found: Spans
) -> tuple[str, str] | None:
    """``(loop variable, "9..12")`` for one subscript, or None if unprovable.

    The variable comes back with the span because the span is a statement about
    *that loop*, and the caller has to know which header to write it on.

    Counts its own refusals, because the count is the honest ceiling and the
    thing most worth reporting about this pass.
    """
    matched = _INDEXED.match(inner.strip())
    if matched is None:
        if _mentions_a_bound(inner, bounds):
            found.not_a_span += 1
        return None
    name = matched.group("name")
    if name in ("floor", "round", "ceil"):
        return None
    if name not in bounds:
        found.not_a_loop_variable += 1
        return None
    bound = bounds[name]
    if not bound:
        found.reassigned += 1
        return None
    offset = _offset(matched)
    if offset is None:
        found.not_a_span += 1
        return None
    upper = _upper(offset, bound)
    if not (str(offset).isdigit() and upper.isdigit()) and _uses_container(bound, container):
        # The loop runs the length of the very container being indexed, so the
        # span is "all of it" -- which the `for` header already said, in a
        # quarter of the characters. Measured: 36 of the 61 provable spans, and
        # the worst of them reads `save.Ribbon[28..27 + (len(save.Ribbon) - 28)]`.
        # A span has to narrow what a reader knows or it is not worth its width.
        found.whole_container += 1
        return None
    found.written += 1
    return name, f"{offset}..{upper}"


def _mentions_a_bound(inner: str, bounds: dict[str, str]) -> bool:
    return any(_uses(inner, name) for name in bounds)


def _uses_container(bound: str, container: str) -> bool:
    """Whether the loop's bound is measured off the container being indexed."""
    return container in bound


def _offset(matched: re.Match[str]) -> int | None:
    """The literal added to the loop variable, or None if it is subtracted from.

    ``9 + s`` and ``s + 9`` are both an offset of 9. ``9 - s`` is not an offset
    at all: it counts *down*, so the slots are the same set walked backwards and
    the span would have to be written the other way round. Rare enough to refuse
    rather than reason about.
    """
    pre, preop = matched.group("pre"), matched.group("preop")
    post, postop = matched.group("post"), matched.group("postop")
    if pre is not None and post is not None:
        return None
    if pre is not None:
        return int(pre) if preop == "+" else None
    if post is not None:
        return int(post) if postop == "+" else -int(post)
    return 0


def _upper(offset: int, bound: str) -> str:
    """``offset + bound - 1``, written the shortest way that is still exact."""
    if bound.isdigit():
        return str(offset + int(bound) - 1)
    shift = offset - 1
    # An inclusive `i <= N` loop arrives here as `range(N + 1)`, and printing
    # `0..N + 1 - 1` would leave a reader doing arithmetic the pass could have
    # done. Only a literal at the top level is folded, so `len(x + 1)` is not
    # mistaken for one.
    parts = _split_top(bound, " + ")
    if len(parts) >= 2 and parts[-1].strip().isdigit():
        shift += int(parts[-1].strip())
        bound = " + ".join(parts[:-1]).strip()
    if shift == 0:
        return bound
    return f"{shift} + {bound}" if shift > 0 else f"{bound} - {-shift}"
