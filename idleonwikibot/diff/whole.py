"""Show a whole rule with its changed lines marked.

Term-slicing assumes an expression tree. A rule that is a procedure --
``if save.CurrentMap >= 100 … elif …`` across many branches -- has no tree to
slice, so the term matcher cuts wherever the text diff happened to land and the
fragment that comes out is half an expression: ``RoyalG("StatueBon", 2, 0) /
100) * (1 +)``. Printed in bold as though it were a finding, that is worse than
saying nothing, and counting it (which Task 19 did) is not the same as not
printing it.

**The test is bracket balance.** A fragment whose brackets do not close is not a
term. It is cheap, it is total, and it needs no parse tree. When any edit in a
rule fails it, the rule's per-term lines are dropped and the rule is shown
whole instead: a person can diff two rules by eye, and nobody can do anything
with ``* (1 +)``.

**Whole means one block, not two.** The rule is shown once with each line
marked ``-`` for the old, ``+`` for the new and a space for unchanged, rather
than the old rule and then the new one -- 1,070 rules have a median of 1 line
and a 90th percentile of 10, so this is cheap almost everywhere, but the
largest is 200 lines and printing it twice is 400 lines to find one change in.
Above :data:`WHOLE_LIMIT` the unchanged runs collapse to a count; the rule is
still shown whole, which is what was asked, and the collapsed lines are said
out loud rather than dropped.

**Whole is not the same as legible**, which is what :mod:`diff.wrapping` is
for: a rule's longest line runs to 3,539 characters, and a line diff over two
of those says only that the line moved. Both sides are wrapped one read of the
game per line before they are compared, so the diff lands on the bonus that
changed. The wrapping is display only -- ``_rules.json`` is never touched.

**And the lines are matched with compiler-invented names masked.** Decision 150
did this for the term matcher; this path was built afterwards and did not
inherit it, so a temporary the compiler renumbered read as a changed line. `o`
became `_` between 1.19 and 1.20 and that alone marked four lines of
``DamageDealed.Max`` -- 11 of the 34 changed lines across the nine rules shown
whole, and 19 of ``Spelunk.ShopUpgBonus``'s 38 in the corpus the brief measured.
The masking is :func:`diff.canonical.masked_line`, the same one both other paths
use: a rename falling between two maskers that disagree would be invisible.

A line matched that way still *shows* what a build wrote, and it shows the
**new** build's: it is being shown as unchanged, and the version a reader can
look up against the bundle on their disk is the new one.
"""

from __future__ import annotations

from dataclasses import dataclass
from difflib import SequenceMatcher

from idleonwikibot.diff.canonical import masked_line
from idleonwikibot.diff.wrapping import wrap

#: Lines a rule may have before its unchanged runs are collapsed. Measured on
#: 1.20: 1,070 rules, median 1 line, 90th percentile 10, and only 14 above this.
WHOLE_LIMIT = 40

#: Unchanged lines kept either side of a changed one when collapsing.
CONTEXT = 3


@dataclass(frozen=True, slots=True)
class MarkedLine:
    """One line of a rule shown whole, and what happened to it.

    ``mark`` is ``-`` for a line only the old build has, ``+`` for one only the
    new build has, a space for one both have, and ``…`` for a run of unchanged
    lines that was collapsed -- whose ``text`` is the count rather than a line
    of the rule.
    """

    mark: str
    text: str


def mark(
    before: str, after: str, limit: int = WHOLE_LIMIT, context: int = CONTEXT
) -> tuple[MarkedLine, ...]:
    """One rule, before and after, as a single marked block."""
    old, new = wrap(before).splitlines(), wrap(after).splitlines()
    rows: list[MarkedLine] = []
    for tag, i1, i2, j1, j2 in SequenceMatcher(
        None,
        [masked_line(line) for line in old],
        [masked_line(line) for line in new],
        autojunk=False,
    ).get_opcodes():
        if tag in ("replace", "delete"):
            rows += [MarkedLine("-", line) for line in old[i1:i2]]
        if tag in ("replace", "insert"):
            rows += [MarkedLine("+", line) for line in new[j1:j2]]
        if tag == "equal":
            rows += [MarkedLine(" ", line) for line in new[j1:j2]]
    if max(len(old), len(new)) <= limit:
        return tuple(rows)
    return tuple(_collapsed(rows, context))


def _collapsed(rows: list[MarkedLine], context: int) -> list[MarkedLine]:
    """The same block with its long unchanged runs replaced by their count."""
    keep: set[int] = set()
    for index, row in enumerate(rows):
        if row.mark != " ":
            keep.update(range(max(0, index - context), min(len(rows), index + context + 1)))
    found: list[MarkedLine] = []
    run = 0
    for index, row in enumerate(rows):
        if index in keep:
            if run:
                found.append(MarkedLine("…", f"{run} unchanged lines"))
                run = 0
            found.append(row)
        else:
            run += 1
    if run:
        found.append(MarkedLine("…", f"{run} unchanged lines"))
    return found
