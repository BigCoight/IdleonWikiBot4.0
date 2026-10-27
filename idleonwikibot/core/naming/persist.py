"""Write every proposal that carries a name into the file that can print it.

A route works its answer out from the bundle on every run, and until now that
was the only place the answer lived. ``logic`` reads the hand-maintained files
and nothing else, so a name a route produced could not reach a rendered rule
however many flags were passed -- ``--with-proposals`` printed what somebody had
already typed, which is not what a person asking for proposals is asking for.
This closes that: a run may write its proposals down, and the next ``logic
--with-proposals`` prints them, marked ``?`` like every other proposal.

**Only a proposal that carries a name is written.** Most proposals do not. A
route that reaches a row and has nothing to call it -- the enclosing function,
which says which *system* a slot belongs to and not what it holds -- produces a
row with a verdict, a score and no name, and there are 1,000 of those against
191 named. Writing them would put a thousand entries with an empty ``name``
into files a person is invited to edit by hand, where they would bury the
entries that say something and turn every later diff into a scroll. What they
are is a queue, and the queue is derived.

**Nothing here decides anything.** Every entry is written ``verdict =
"proposed"``, which binds nothing and prints nothing by default; an entry that
already exists is left exactly as it is, because a person may have edited it and
a regeneration that overwrites a person's words is worse than one that writes
nothing at all. Promotion to ``confirmed`` is a person's act, one row at a time,
and no flag here does it in bulk -- which is the tempting wrong answer, since
this module now has every high-confidence name in one list and could accept them
all in a line.
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot.core.naming.store import (
    NotStorable,
    Target,
    blocks,
    quote,
    storable,
    target_for,
)
from idleonwikibot.core.naming.verdicts import Row, Verdict
from idleonwikibot.repos._core import overrides

#: What an entry's ``evidence`` says when the route that produced it recorded
#: none. Never empty: the loader takes an empty string, and an entry that says
#: nothing about why it exists is the one a reviewer cannot act on either way.
_NO_EVIDENCE = "a route proposed this name and recorded no evidence for it"


@dataclass
class Persisted:
    """What one run wrote, and what it deliberately did not.

    The refusals are counted rather than logged away: "wrote 4" on its own
    cannot be checked against a report's proposal count, and the whole point of
    this pass is that the two agree.
    """

    #: Entries appended, per subject.
    written: dict[str, int] = field(default_factory=dict)
    #: Named proposals whose key is already in the file, left alone.
    already_there: int = 0
    #: Proposals with no name -- the row carries a verdict and somewhere to
    #: start, and nothing a file can hold.
    nameless: int = 0
    #: Rows whose subject keeps no hand-maintained file, or whose key is not in
    #: the shape that subject's file uses.
    unstorable: int = 0
    #: The files touched, for a report to print.
    files: set[Path] = field(default_factory=set)

    @property
    def total(self) -> int:
        return sum(self.written.values())


def persist(rows: Iterable[Row]) -> Persisted:
    """Append every named proposal that is not already recorded.

    Args:
        rows: Every row a run produced, in any order. Rows that are not
            proposals are ignored rather than refused: a confirmed row is
            already somebody's word and a rejected one is somebody's word
            against, and neither is this pass's business.

    Returns:
        What was written and what was passed over, by reason.
    """
    found = Persisted()
    for row in rows:
        if row.verdict is not Verdict.PROPOSED:
            continue
        if not row.name:
            found.nameless += 1
            continue
        if not storable(row.subject):
            found.unstorable += 1
            continue
        try:
            target = target_for(row.subject, row.key)
        except NotStorable:
            found.unstorable += 1
            continue
        if _already_there(target):
            found.already_there += 1
            continue
        _append(target, row)
        found.written[row.subject] = found.written.get(row.subject, 0) + 1
        found.files.add(target.path)
    if found.total:
        overrides.load.cache_clear()
    return found


def _already_there(target: Target) -> bool:
    """Whether the file already holds an entry with this key.

    Read as text and matched on the key lines, the same way
    :func:`store.decide` finds the block it rewrites. Parsing the file and
    comparing entries would be tidier and would also have to agree with the
    writer about every spelling the loader accepts -- ``index = 11`` and
    ``path = [11]`` name one slot -- and the two drifting apart writes a second
    entry for a slot that already had one.
    """
    if not target.path.is_file():
        return False
    text = target.path.read_text(encoding="utf-8")
    return any(
        all(line in text[start:end] for line in target.keyed_by)
        for start, end in blocks(text, target.table)
    )


def _append(target: Target, row: Row) -> None:
    """Add one entry in the shape the file's own header tells a person to type.

    Written by appending rather than by rebuilding the file from parsed entries,
    for the reason :mod:`store` gives: a rebuild drops every comment between the
    entries, and in a hand-maintained file those comments are the part that
    cannot be regenerated.
    """
    lines = [
        f"[[{target.table}]]",
        *target.keyed_by,
        f"{target.names} = {quote(row.name or '')}",
        f"verdict = {quote(Verdict.PROPOSED.value)}",
    ]
    if "source" in target.records:
        lines.append(f"source = {quote(row.source)}")
    if "confidence" in target.records:
        lines.append(f"confidence = {row.confidence:g}")
    lines.append(f"evidence = {quote(_why(row) or _NO_EVIDENCE)}")
    addition = "\n".join(lines) + "\n"
    text = target.path.read_text(encoding="utf-8") if target.path.is_file() else ""
    if not text.strip():
        text = target.header
    joined = text.rstrip("\n") + "\n\n" + addition if text.strip() else addition
    target.path.parent.mkdir(parents=True, exist_ok=True)
    target.path.write_text(joined, encoding="utf-8")


def _why(row: Row) -> str:
    """What the routes saw, with the one the name came from first.

    `Row.evidence` joins them in the order the subject ran them, which puts "the
    write puts in a literal, which names nothing" ahead of the pairing the name
    came from. In a report that is a list; in a file a person reads to decide,
    the first clause is the one they weigh.
    """
    ordered = sorted(row.routes, key=lambda route: route.origin != row.source)
    return " · ".join(route.evidence for route in ordered if route.evidence)
