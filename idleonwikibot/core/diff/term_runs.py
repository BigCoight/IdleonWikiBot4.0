"""Finding the term edits between two spellings of a rule, token run by token run."""

from __future__ import annotations

from dataclasses import dataclass, replace
from difflib import SequenceMatcher

from idleonwikibot.core.diff import reading
from idleonwikibot.core.diff.canonical import mask
from idleonwikibot.core.diff.term_edit import TermEdit
from idleonwikibot.core.logic.tokens import (
    PUNCTUATION,
    balanced,
    meaningful,
    span_text,
    tokenize,
)


def deduped(edits: list[TermEdit]) -> list[TermEdit]:
    """Collapse the same edit repeated, which a two-branch rule produces twice."""
    seen: list[TermEdit] = []
    counts: dict[TermEdit, int] = {}
    for edit in edits:
        if edit not in counts:
            seen.append(edit)
            counts[edit] = 0
        counts[edit] += 1
    return [
        edit if counts[edit] == 1 else replace(edit, repeats=counts[edit])
        for edit in seen
    ]


def _matched(token: str) -> str:
    """One token, as the term matcher sees it.

    The rule-level comparison masks compiler-invented names, because the same
    temporary is `pb` in one build and `qb` in the next. The term-level one did
    not, so a rule that changed for a real reason also reported every temporary
    the compiler happened to renumber -- eight such edits between 1.19 and 1.20,
    none of them anything the game did. Masking here is not a way of hiding
    them: it stops them being called edits in the first place.

    Masked for matching only. What a fragment *shows* is whatever the build
    wrote, because a reader checking the page against the bundle needs to find
    the name that is in it.

    One line, because :func:`diff.canonical.mask` is where the masking lives and
    all three comparison paths reach it: two maskers that disagree hide a rename
    between them.
    """
    return mask(token)


#: A run made only of brackets and commas. Two builds bracket one sum
#: differently, so a run of nothing else is the build talking, not the game.
_JUNK = "".join(PUNCTUATION) + " "


def token_runs(before: str, after: str, punctuation: bool = False) -> list[tuple[str, str]]:
    """Where two pieces of a rule differ, as the text on each side of each run.

    Matched on the meaningful tokens only by default. Brackets and commas are
    where two builds differ without anything changing, and leaving them in
    produces edits that are pure punctuation and splits real edits in two.

    ``punctuation`` is the retry, and it exists for one shape. Dropping the
    punctuation lets ``difflib`` join two insertions that have nothing but a
    ``)`` between them: ``+ CompLV2(153)`` and ``* (1 + 0.15 * CompLV2(54))``
    come back as the single unbalanced run ``+ CompLV2(153)) * (1 + 0.15 *
    CompLV2(54)``. Kept, the two close their own brackets. It is a retry rather
    than the rule because over a whole rule it is the punctuation edits that
    dominate.
    """
    was, now = tokenize(before), tokenize(after)
    if punctuation:
        left = [(token, index) for index, token in enumerate(was)]
        right = [(token, index) for index, token in enumerate(now)]
    else:
        left, right = meaningful(was), meaningful(now)
    matcher = SequenceMatcher(
        None,
        [_matched(token) for token, _ in left],
        [_matched(token) for token, _ in right],
        autojunk=False,
    )
    found: list[tuple[str, str]] = []
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        pair = (span_text(was, left, i1, i2), span_text(now, right, j1, j2))
        if not pair[0].strip(_JUNK) and not pair[1].strip(_JUNK):
            continue
        found.append(pair)
    return found


def line_edits(before: str, after: str) -> list[TermEdit]:
    """What changed between two lines that are nearly the same line.

    The token matcher again, over one pair rather than over the rule. That is
    the whole of Part E: the same matcher that cuts through the middle of a
    ternary lands cleanly here, because within one line the compiler has not
    repeated the product and ``difflib`` has one place to put the run.
    """
    runs = token_runs(before, after)
    if not all(balanced(was) and balanced(now) for was, now in runs):
        wider = token_runs(before, after, punctuation=True)
        if all(balanced(was) and balanced(now) for was, now in wider):
            runs = wider
    found: list[TermEdit] = []
    for was, now in runs:
        if not was:
            found += split_fragment("added", now)
        elif not now:
            found += split_fragment("removed", was)
        else:
            found.append(TermEdit("retuned", was, now))
    return found


#: Why a rule is shown whole rather than term by term. Said out loud wherever
#: it happens: silence here is what let `* (1 +)` be printed in bold as though
#: it were a finding.
NOT_ISOLATED = "the change could not be isolated to a term, so the rule is shown whole"


@dataclass
class Tally:
    """Where a patch's term changes ended up, so the counts can be added up."""

    #: Changes that came out as a sentence.
    read: int = 0
    #: Changes printed as the fragment they are, having no settled reading.
    raw: int = 0
    #: Changes inside a rule shown whole, so not printed as term lines at all.
    whole: int = 0

    @property
    def total(self) -> int:
        return self.read + self.raw + self.whole

    def describe(self) -> str:
        said = f"{self.read} of {self.total} changes read as prose"
        if self.whole:
            said += f", {self.whole} in rules shown whole"
        return said


def split_fragment(kind: str, fragment: str) -> list[TermEdit]:
    """One run of changed tokens as one edit per mathematical object.

    A fragment that does not parse, or that parses into a single term, comes
    back as the one edit it already was. A fragment whose brackets do not close
    is not a term at all and is left whole: it is about to make its rule show
    itself entire, and slicing it further would only make more nonsense.
    """
    pieces = reading.terms(fragment) if balanced(fragment) else None
    if not pieces:
        return [TermEdit(kind, before=fragment) if kind == "removed"
                else TermEdit(kind, after=fragment)]
    return [
        TermEdit(kind, before=piece) if kind == "removed" else TermEdit(kind, after=piece)
        for piece in pieces
    ]


def paired(edits: list[TermEdit]) -> list[TermEdit]:
    """An add and a remove of the same term, reported as the one move it is.

    `CardBonus 14` was reported added and removed in the same rule between 1.19
    and 1.20, and it was neither: it left its own multiplier and joined the
    crystal-spawn pool. Read as two findings the two contradict, and a reader
    takes "Removed" as *this card no longer helps crystal spawn*, which is
    false.

    Same term means naming exactly the same game calls -- see
    :func:`reading.named`. The move takes the removed edit's position, because
    that is where a reader following the old rule expects to find it.
    """
    calls = {
        index: reading.named(edit.before if edit.kind == "removed" else edit.after)
        for index, edit in enumerate(edits)
        if edit.kind in ("added", "removed")
    }
    taken: set[int] = set()
    moves: dict[int, TermEdit] = {}
    for gone, edit in enumerate(edits):
        if edit.kind != "removed" or calls.get(gone) is None:
            continue
        for fresh, other in enumerate(edits):
            if other.kind != "added" or fresh in taken:
                continue
            if calls.get(fresh) != calls[gone]:
                continue
            moves[gone] = TermEdit("moved", edit.before, other.after)
            taken.add(fresh)
            taken.add(gone)
            break
    return [
        moves.get(index, edit)
        for index, edit in enumerate(edits)
        if index not in taken or index in moves
    ]
