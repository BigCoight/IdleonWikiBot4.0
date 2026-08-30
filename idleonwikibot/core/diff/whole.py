"""Show a whole rule with the parts that changed marked where they sit.

**The rule is the address.** A changelog bullet can say what changed and cannot
say where without inventing a place -- a plausible wrong answer in the one form
where a reader will go and look and find nothing. Printing the rule underneath
the
bullets, with the changed parts marked in place, means no bullet has to: *"9
times"* stops being a claim a reader has to take on trust and becomes nine marks
they can count.

**The marks go on the text, not down a gutter**, and not git's ``+``/``-``.
A run only the old build has is **removed**, a
run only the new build has is **added**, and a run each build writes differently
is **changed** -- which is `difflib`'s own three non-equal opcodes, one to one,
rather than a fourth category invented here. Drawn as strikethrough, bold and
italic, so the three survive a renderer that has no colour at all; how each one
is drawn is the renderer's business and none of it is decided here.

**The text is the build's own.** Spans are cut out of the original strings by
character offset, never re-joined from tokens: rebuilding
``(2 + cache.DNSM.SailzDN2)`` from its tokens gives
``( 2 + cache.DNSM.SailzDN2 )``, and *the tokens are the build's own and in
order* is a promise this project has already narrowed once.

**Whole is not the same as legible**, which is what :mod:`logic.layout` is for:
a rule's longest line runs to 3,539 characters, and a line diff over two of
those says only that the line moved. Both sides are wrapped one read of the game
per line before they are compared, so the diff lands on the bonus that changed.
The wrapping is display only -- ``_rules.json`` is never touched.

**And the lines are matched with compiler-invented names masked.** Without it a
temporary the compiler renumbered reads as a changed line: `o` became `_` between
1.19 and 1.20 and that alone marked four lines of
``DamageDealed.Max``. The masking is :func:`diff.canonical.masked_line`, the same
one both other paths use: a rename falling between two maskers that disagree
would be invisible.

A line matched that way still *shows* what a build wrote, and it shows the
**new** build's: it is being shown as unchanged, and the version a reader can
look up against the bundle on their disk is the new one.

Above :data:`WHOLE_LIMIT` lines the unchanged runs collapse to a count. The rule
is still shown whole, which is what was asked, and the collapsed lines are said
out loud rather than dropped.

There is one path now and not two. The old ``MarkedLine`` gutter existed for a
rule the term matcher cut through, and it printed into a ` ```diff ` fence that
fired **zero times** across 1.20b to 1.20c. A rule with no term bullets and a
rule with three want the same block underneath them; only the sentence above it
differs.
"""

from __future__ import annotations

import re
from collections.abc import Sequence
from dataclasses import dataclass
from difflib import SequenceMatcher

from idleonwikibot.core.diff.canonical import masked_line
from idleonwikibot.core.logic.highlight import classify, cut, to_ansi
from idleonwikibot.core.logic.layout import wrap
from idleonwikibot.core.logic.tokens import PUNCTUATION, TOKEN, balanced

#: Lines a rule may have before its unchanged runs are collapsed. Measured on
#: 1.20: 1,070 rules, median 1 line, 90th percentile 10, and only 14 above this.
WHOLE_LIMIT = 40

#: Unchanged lines kept either side of a changed one when collapsing.
CONTEXT = 3

#: How long a run of unchanged lines must be before saying its count beats
#: showing it. A run of two costs one line to elide and two to print, and the
#: gap it leaves in the middle of a formula costs more than the line it saved.
#: This only started to matter when every changed rule began printing: before,
#: the collapse ran on the handful of rules the term matcher had cut through.
MIN_ELIDED = CONTEXT + 1

#: What a span of the rule is: text both builds have, text only the new build
#: has, text only the old build has, or text the two builds write differently.
SAME, ADDED, REMOVED, CHANGED = "same", "added", "removed", "changed"

#: How the opcodes of a token diff map onto those. One to one, deliberately: a
#: fourth state would be one this cannot derive, and three is what the marking
#: scheme has.
STATES = {"equal": SAME, "insert": ADDED, "replace": CHANGED}


@dataclass(frozen=True, slots=True)
class MarkedSpan:
    """One run of a rule, and what happened to it.

    ``text`` is cut from whichever build has it -- the new one for everything
    but :data:`REMOVED` -- and it is that build's own characters, spacing
    included.
    """

    #: :data:`SAME`, :data:`ADDED`, :data:`REMOVED` or :data:`CHANGED`.
    state: str
    text: str

    @property
    def changed(self) -> bool:
        return self.state != SAME


@dataclass(frozen=True, slots=True)
class MarkedRow:
    """One line of a rule shown whole, in spans.

    ``elided`` stands in for a run of unchanged lines that was collapsed, and
    then ``spans`` is empty: the row is the count rather than a line of the
    rule. Carried as a count rather than as a span so that no renderer has to
    tell a line of the rule from a remark about one.
    """

    spans: tuple[MarkedSpan, ...] = ()
    elided: int = 0

    @property
    def text(self) -> str:
        """The line as it reads, marks discarded."""
        return "".join(span.text for span in self.spans)


def marked(
    before: str, after: str, limit: int = WHOLE_LIMIT, context: int = CONTEXT
) -> tuple[MarkedRow, ...]:
    """One rule, with every changed part marked where it sits."""
    old = wrap(before, deep=True).splitlines()
    new = wrap(after, deep=True).splitlines()
    rows: list[MarkedRow] = []
    for tag, i1, i2, j1, j2 in SequenceMatcher(
        None,
        [masked_line(line) for line in old],
        [masked_line(line) for line in new],
        autojunk=False,
    ).get_opcodes():
        if tag == "equal":
            rows += [MarkedRow((MarkedSpan(SAME, line),)) for line in new[j1:j2]]
        elif tag == "insert":
            rows += [MarkedRow((MarkedSpan(ADDED, line),)) for line in new[j1:j2]]
        elif tag == "delete":
            rows += [MarkedRow((MarkedSpan(REMOVED, line),)) for line in old[i1:i2]]
        else:
            # The whole block at once rather than line against line. The deep
            # wrap can split the two sides differently -- `) < 1000000` on one
            # side against `)` and `* cache.DNSM.SailzCR < 1000000` on the other
            # -- and pairing those by line reports text as removed that only
            # moved down a line.
            rows += _rows(_spans("\n".join(old[i1:i2]), "\n".join(new[j1:j2])))
    if max(len(old), len(new)) <= limit:
        return tuple(rows)
    return tuple(_collapsed(rows, context))


def runs(rows: tuple[MarkedRow, ...]) -> tuple[MarkedSpan, ...]:
    """The changed runs of a marked rule, as a reader would count them.

    This is where a repeat count comes from. *"9 times"* on
    ``Sailing.BoatUpgCostQty`` used to be counted by the term matcher and
    printed above a rule the reader could not check it against; counted here,
    the number and the marks are one thing and cannot come apart.

    Two rules, both of them undoing something the display did rather than
    something the game did:

    * **Runs separated only by whitespace are one run.** The wrap splits a
      contiguous insertion across lines, and that is a line break, not a second
      edit.
    * **A run made only of brackets is not a change.** Two builds bracket the
      same sum differently. The term matcher has always dropped these -- see
      :data:`tokens.PUNCTUATION`, whose whole reason is this -- and counting
      them here is what made the two disagree on 28 rules of 267 rather than 12.
    """
    found: list[MarkedSpan] = []
    joined = False
    for row in rows:
        for span in row.spans:
            if not span.changed:
                if span.text.strip():
                    joined = False
                continue
            if joined and found and found[-1].state == span.state:
                found[-1] = MarkedSpan(
                    span.state, f"{found[-1].text} {span.text.strip()}"
                )
            else:
                found.append(MarkedSpan(span.state, span.text.strip()))
            joined = True
    return tuple(one for one in found if not _bracketing(one.text))


#: ANSI for a terminal that has colour: green for new, red for changed, and a
#: strikethrough with no colour for removed -- the same three the written page
#: draws with tags, because the marking is one thing and only the drawing of it
#: is each renderer's own.
ANSI = {
    ADDED: ("[1;32m", "[0m"),
    REMOVED: ("[9m", "[0m"),
    CHANGED: ("[3;31m", "[0m"),
}


def plain(rows: tuple[MarkedRow, ...], colour: bool) -> list[str]:
    """A marked rule as lines of text, with ANSI where there is colour to use.

    Without colour the marks are dropped rather than replaced by a ``+``/``-``
    gutter. A piped or redirected run is one whose output is going into a file
    where escape codes are noise, so the caller decides, and what it decides is
    whether the terminal it is writing to can show them.
    """
    found: list[str] = []
    for row in rows:
        if row.elided:
            found.append(f"... {row.elided} unchanged lines")
            continue
        if not colour:
            found.append(row.text)
            continue
        # The same kinds the pages and the app draw, from the same classifier.
        # The mark's own escape opens around the run, so a changed term reads
        # as changed *and* still says what it is made of.
        runs = cut(classify(row.text), [len(span.text) for span in row.spans])
        line = ""
        for span, pieces in zip(row.spans, runs, strict=True):
            if not span.changed:
                line += to_ansi(pieces)
                continue
            indent = len(span.text) - len(span.text.lstrip())
            head, inside = cut(pieces, [indent, len(span.text) - indent])
            opened, closed = ANSI[span.state]
            line += f"{to_ansi(head)}{opened}{to_ansi(inside)}{closed}"
        found.append(line)
    return found


def flatten(text: str) -> str:
    """One fragment, with its whitespace levelled, for comparing two of them.

    A marked run carries the build's own spacing and a term fragment carries
    :func:`reading.tidy`'s. They are the same fragment and they are not the same
    string, so a count matched on the raw text would miss on the layout alone.
    """
    return " ".join(text.split())


def _bracketing(text: str) -> bool:
    """Whether a run is brackets and commas and nothing else."""
    tokens = TOKEN.findall(text)
    return bool(tokens) and all(one in PUNCTUATION for one in tokens)


def _spans(old: str, new: str) -> list[MarkedSpan]:
    """A token diff of two blocks, as spans over their original characters.

    Offsets rather than tokens, because the tokeniser does not know how the
    build spaced what it wrote. A cursor walks the new text and every gap
    between one run and the next -- whitespace, newlines, indentation -- is
    emitted as :data:`SAME`, so nothing is dropped and nothing is respaced.
    """
    left = list(TOKEN.finditer(old))
    right = list(TOKEN.finditer(new))
    codes = SequenceMatcher(
        None,
        [one.group() for one in left],
        [one.group() for one in right],
        autojunk=False,
    ).get_opcodes()
    found: list[MarkedSpan] = []
    cursor = 0
    for index, (tag, i1, i2, j1, j2) in enumerate(codes):
        if tag == "insert":
            j1, j2 = _slid(right, j1, j2, _room(codes, index, cursor=True))
        elif tag == "delete":
            i1, i2 = _slid(left, i1, i2, _room(codes, index, cursor=False))
        if tag == "delete":
            head = right[j1].start() if j1 < len(right) else len(new)
            found.append(MarkedSpan(SAME, new[cursor:head]))
            cursor = head
            found.append(MarkedSpan(REMOVED, old[left[i1].start(): left[i2 - 1].end()]))
            continue
        start, end = right[j1].start(), right[j2 - 1].end()
        found.append(MarkedSpan(SAME, new[cursor:start]))
        found.append(MarkedSpan(STATES[tag], new[start:end]))
        cursor = end
    found.append(MarkedSpan(SAME, new[cursor:]))
    return _merge(found)


def _room(
    codes: Sequence[tuple[str, int, int, int, int]], index: int, cursor: bool
) -> int:
    """How far a run may slide before it would run into another change.

    Only into the equal block that follows it. Sliding past that would move the
    run through text one of the two builds does not have, which is no longer a
    slide.
    """
    if index + 1 >= len(codes):
        return 0
    tag, i1, i2, j1, j2 = codes[index + 1]
    if tag != "equal":
        return 0
    return (j2 - j1) if cursor else (i2 - i1)


def _slid(
    tokens: list[re.Match[str]], start: int, end: int, room: int
) -> tuple[int, int]:
    """Slide a run along equal neighbouring tokens until its brackets close.

    ``difflib`` puts a run wherever it lands, and where the same token sits on
    both edges it can land a rotation away from the edit anybody would describe.
    ``Thingies.EventTimeToNextFreeClaimio`` gained
    ``+ 86400 * max(0, save.OptionsListAccount[484] - 9)`` and came out marked
    as ``) + 86400 * max(0, save.OptionsListAccount[484] - 9`` -- **half an
    expression, which is exactly what :func:`tokens.balanced` refuses in a
    bullet** and had no business being highlighted as a finding either.

    Rotating is lossless: a run whose first token equals the token after it
    covers the same characters shifted by one, and the diff it belongs to is
    unchanged. So the run is slid, one token at a time, and kept at the first
    position whose brackets close. **A run that never closes stays where
    ``difflib`` put it** rather than being widened to swallow text neither build
    changed.
    """
    text = [one.group() for one in tokens]
    if balanced(" ".join(text[start:end])):
        return start, end
    for step in range(1, room + 1):
        if text[start + step - 1] != text[end + step - 1]:
            break
        if balanced(" ".join(text[start + step: end + step])):
            return start + step, end + step
    return start, end


def _merge(spans: list[MarkedSpan]) -> list[MarkedSpan]:
    """Adjacent spans of one state, said once. Empty spans are dropped."""
    found: list[MarkedSpan] = []
    for span in spans:
        if not span.text:
            continue
        if found and found[-1].state == span.state:
            found[-1] = MarkedSpan(span.state, found[-1].text + span.text)
        else:
            found.append(span)
    return found


def _rows(spans: list[MarkedSpan]) -> list[MarkedRow]:
    """Spans of one block, cut into one row per line of the new side."""
    rows: list[MarkedRow] = []
    row: list[MarkedSpan] = []
    for span in spans:
        pieces = span.text.split("\n")
        for index, piece in enumerate(pieces):
            if index:
                rows.append(MarkedRow(tuple(_merge(row))))
                row = []
            if piece:
                row.append(MarkedSpan(span.state, piece))
    rows.append(MarkedRow(tuple(_merge(row))))
    return rows


#: How alike two lines must be before one is read as a rewrite of the other
#: rather than as an unrelated pair. Measured on the logic changelog: 47 changed
#: line pairs are more than 80% identical, and a factor appended inside a
#: `max(1, ...)` -- which the top-level wrapping cannot reach -- is what nearly
#: all of them are.
NEARLY = 0.8


def changes(
    before: str, after: str, nearly: float = NEARLY
) -> list[tuple[str, str]]:
    """Every changed line, paired with the line it rewrote where one is near.

    ``("", line)`` is an insertion and ``(line, "")`` a deletion; a pair is a
    line and the near-identical line it replaced. This is the wrapped, masked
    line diff of :func:`marked` again, gathered for a caller that wants to read
    *inside* one of those pairs rather than print both whole.

    Pairing matters because the wrapping stops at the top level. A factor
    appended inside ``max(1, ...)`` leaves two 200-character lines that differ
    by ``* (1 + Companions(170 = Magician Grub))``, and printing both is the
    whole change said twice. Given the pair, an ordinary token match over those
    two lines alone finds the factor -- where the same match over the whole rule
    cuts through the middle, because the compiler repeats the product and
    ``difflib`` has too many places to land.

    Greedy, and best-first within a block: each new line takes the unclaimed old
    line it most resembles. A block rarely holds more than a handful.
    """
    old, new = wrap(before).splitlines(), wrap(after).splitlines()
    found: list[tuple[str, str]] = []
    for tag, i1, i2, j1, j2 in SequenceMatcher(
        None,
        [masked_line(line) for line in old],
        [masked_line(line) for line in new],
        autojunk=False,
    ).get_opcodes():
        if tag == "equal":
            continue
        found += _paired_block(old[i1:i2], new[j1:j2], nearly)
    return found


def _paired_block(
    gone: list[str], fresh: list[str], nearly: float
) -> list[tuple[str, str]]:
    """One block of the line diff, with its near-identical lines matched up."""
    taken: set[int] = set()
    found: list[tuple[str, str]] = []
    for line in fresh:
        best, score = None, nearly
        for index, other in enumerate(gone):
            if index in taken:
                continue
            ratio = SequenceMatcher(None, other, line).ratio()
            if ratio > score:
                best, score = index, ratio
        if best is None:
            found.append(("", line.strip()))
            continue
        taken.add(best)
        found.append((gone[best].strip(), line.strip()))
    found += [
        (line.strip(), "") for index, line in enumerate(gone) if index not in taken
    ]
    return found


def _collapsed(
    rows: list[MarkedRow], context: int, least: int = MIN_ELIDED
) -> list[MarkedRow]:
    """The same block with its long unchanged runs replaced by their count."""
    keep: set[int] = set()
    for index, row in enumerate(rows):
        if any(span.changed for span in row.spans):
            keep.update(
                range(max(0, index - context), min(len(rows), index + context + 1))
            )
    found: list[MarkedRow] = []
    run: list[MarkedRow] = []

    def flush() -> None:
        if len(run) >= least:
            found.append(MarkedRow(elided=len(run)))
        else:
            found.extend(run)
        run.clear()

    for index, row in enumerate(rows):
        if index in keep:
            flush()
            found.append(row)
        else:
            run.append(row)
    flush()
    return found
