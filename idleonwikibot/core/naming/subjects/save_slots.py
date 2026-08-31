"""Every numbered save slot the game touches, with a verdict on each.

The universe is not the atlas and it is not the corpus. It is every
``(container, path)`` the bundle **spells out** -- 2,270 of them on 1.20d,
against 1,421 written and 1,888 read -- because a slot the game only ever reads
is still a slot somebody will meet in a formula, and saying "no route reaches
this" about it is an answer.

**A slot only a loop reaches is not one of them.** ``save.TowerInfo[9 + t]``
under a loop that walks nine slots is met by a reader as the run
``save.TowerInfo[9..17]``, which is the ``slot span`` subject, and never as slot
13. The loops are worth something here all the same: they reach the *write*, and
115 slots that were "read and never written" turn out to be written inside one.

Three routes reach a slot, and only two of them can produce a name:

- **the transcription** (`idleon-efficiency`), which read real cloud saves and
  cites a file and a line. Strong.
- **the game's own writes**, wherever the bundle reaches the slot -- with a
  literal index, through a local holding the container, or at a slot number a
  loop fixes -- and where what goes into the slot is itself named.
  Strong, and rarely available: measured over the corpus, the write inference
  **never produces an English phrase on its own**. What it usually produces is
  the name of the container the value was read from -- ``save.NodeX[9]`` from
  ``SceneEvents_n`` -- and printing that inside a formula is a plausible wrong
  answer where a bare number was honest.
- **the enclosing function or a written neighbour**, which says which *system*
  the slot belongs to. Weak, and it carries no name at all: these rows sit in
  the queue as somewhere to start rather than something to accept.

A slot written only with constants is none of the three. ``x[47] = 10`` says a
ten went in and nothing about what a ten means there, so the shape is counted
and the row is ``unreachable`` with ``constants`` in its ``tried`` list.
"""

from __future__ import annotations

import re
from collections.abc import Iterable

from idleonwikibot.core.extract.indexes import find_indirect_slots
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.writes import (
    SlotWrite,
    find_slot_reads,
    find_slot_writes,
    slot_text,
    writes_by_slot,
)
from idleonwikibot.core.naming.verdicts import (
    Route,
    Row,
    Strength,
    Verdict,
    judge,
)
from idleonwikibot.repos.overrides import PROPOSED, SaveIndex, save_indexes

SUBJECT = "save slot"

#: A read of a save slot in a deciphered rule, however deep. The same shape the
#: annotator matches, so "how many rules read this" is counted over exactly the
#: text a name would appear in.
_SAVE_READ = re.compile(r"\bsave\.(\w+)((?:\[\d+\])+)")
_INDEX = re.compile(r"\[(\d+)\]")

#: The developer's scratch state. A slot filled from one of these is filled from
#: something with no name of its own, so the write says where to look and is not
#: a name to take.
_SCRATCH = ("DNSM", "Dummy")

Slot = tuple[str, tuple[int, ...]]


def _is_scratch(name: str) -> bool:
    return any(name.startswith(prefix) for prefix in _SCRATCH)


def _named_functions(writes: Iterable[SlotWrite]) -> tuple[str, ...]:
    """The developer's own words for the occasions this slot is written on.

    `has_named_function` is the same test the save-slot report uses, so the two
    cannot disagree about which function names are worth printing.
    """
    return tuple(sorted({w.function for w in writes if w.has_named_function}))


def _write_route(writes: list[SlotWrite], container: str) -> Route:
    """That the game's own code reaches this slot, and what it puts there.

    Always a route where anything is written, because **reaching the slot is
    what this route is worth**. Where the value has a name the route carries it
    -- for the word test against a transcription, never as a proposal of its own
    -- and where every write puts in a literal, the slot's own contents or
    scratch state, the route says so and offers no name at all.
    """
    sources = {
        source
        for write in writes
        for source in write.sources
        if source != container and not _is_scratch(source)
    }
    if not sources:
        counter = any(write.sources == (container,) for write in writes)
        shape = (
            "the slot is stepped from its own contents, so it is a running count"
            if counter
            else "every write puts in a literal or scratch state, which names nothing"
        )
        return Route(
            origin="write",
            strength=Strength.STRONG,
            name=None,
            evidence=f"the game writes this slot{_derived(writes)}; {shape}",
            names_alone=False,
        )
    best = sorted(sources)[0]
    quoted = ", ".join(f"`{source}`" for source in sorted(sources)[:3])
    return Route(
        origin="write",
        strength=Strength.STRONG,
        name=best,
        evidence=f"the game writes this slot{_derived(writes)} from {quoted}",
        # What it names is the container the value came out of, not the slot.
        # It corroborates and it never proposes.
        names_alone=False,
    )


def _derived(writes: list[SlotWrite]) -> str:
    """How the slot number was arrived at, where the source does not spell it.

    A write found by resolving a loop's variable is a derived claim about which
    slot was written, and it reads in a report exactly like one the bundle
    spells. Saying which loop is what lets a reviewer check it, and is why the
    reach is carried on the write rather than recomputed here.
    """
    reached = sorted({write.reached for write in writes if write.reached})
    if not reached or any(not write.reached for write in writes):
        return ""
    return f" ({reached[0]})"


def _function_route(writes: list[SlotWrite]) -> Route | None:
    """The system a slot belongs to, from the functions that write it."""
    functions = _named_functions(writes)
    if not functions:
        return None
    listed = ", ".join(f"`{name}`" for name in functions[:3])
    more = f" and {len(functions) - 3} more" if len(functions) > 3 else ""
    return Route(
        origin="function",
        strength=Strength.WEAK,
        name=None,
        evidence=f"written in {listed}{more}",
    )


def _transcription_route(entry: SaveIndex) -> Route:
    return Route(
        origin=entry.source,
        strength=Strength.STRONG,
        name=entry.name,
        evidence=entry.evidence,
    )


def corpus_reads(formulas: Iterable[str]) -> dict[Slot, int]:
    """How many deciphered rules read each slot, counting every depth.

    A read of ``save.Holes[11][37]`` counts for ``Holes[11]`` as well as for
    ``Holes[11][37]``, unlike the bundle-side counter: here the question is how
    many rules a *name* would appear in, and a name on the row is printed on
    every read that passes through it.
    """
    counted: dict[Slot, int] = {}
    for formula in formulas:
        seen: set[Slot] = set()
        for match in _SAVE_READ.finditer(formula):
            steps = [int(step) for step in _INDEX.findall(match.group(2))]
            for depth in range(len(steps)):
                seen.add((match.group(1), tuple(steps[: depth + 1])))
        for slot in seen:
            counted[slot] = counted.get(slot, 0) + 1
    return counted


def _routes(
    entry: SaveIndex | None, container: str, slot_writes: list[SlotWrite]
) -> tuple[list[Route], list[str]]:
    """The evidence for one slot, and which routes found nothing.

    Three routes: somebody's transcription, the constant a write assigns, and
    the function the write sits in. A slot nothing writes has none of them.
    """
    routes: list[Route] = []
    tried: list[str] = []
    if entry is not None:
        routes.append(_transcription_route(entry))
    else:
        tried.append("idleon-efficiency")

    if not slot_writes:
        tried.append("write")
        return routes, tried

    written = _write_route(slot_writes, container)
    routes.append(written)
    if written.name is None:
        tried.append("constants")
    enclosing = _function_route(slot_writes)
    if enclosing:
        routes.append(enclosing)
    else:
        tried.append("function")
    return routes, tried


def _spoken_row(key: str, entry: SaveIndex, routes: tuple[Route, ...], impact: int) -> Row:
    """A slot a person has spoken about.

    Their word replaces the derived judgement rather than being averaged with
    it, and a rejected name stays in the row so nothing proposes it again.
    """
    return Row(
        subject=SUBJECT,
        key=key,
        name=entry.name,
        verdict=Verdict(entry.verdict),
        confidence=1.0 if entry.verdict == "confirmed" else 0.0,
        source=entry.source,
        routes=routes,
        impact=impact,
    )


def _judged_row(
    key: str, routes: tuple[Route, ...], tried: list[str], impact: int
) -> Row:
    """A slot nobody has spoken about, judged on its routes."""
    verdict = judge(list(routes))
    return Row(
        subject=SUBJECT,
        key=key,
        name=verdict.name,
        verdict=verdict.verdict,
        confidence=verdict.confidence,
        source=verdict.source,
        routes=routes,
        tried=tuple(tried) if verdict.verdict is Verdict.UNREACHABLE else (),
        impact=impact,
        contested=verdict.contested,
    )


def collect(source: bytes, formulas: Iterable[str]) -> list[Row]:
    """Every save slot the bundle touches, judged.

    Args:
        source: The game bundle, as bytes.
        formulas: The deciphered rules' text, for the impact count.

    Returns:
        One row per ``(container, path)``, in no particular order. The review
        view sorts; this only decides.
    """
    tree = parse(source)
    spelled = find_slot_writes(tree)
    indirect = find_indirect_slots(tree)
    writes = writes_by_slot(spelled + indirect.writes)
    reads = find_slot_reads(tree)
    recorded = save_indexes()
    impact = corpus_reads(formulas)

    # The universe is the slots a *reader* meets: the ones the bundle spells.
    # A slot only a loop reaches is met as a run -- the rendered rule says
    # `save.TowerInfo[9 + t]` under a header saying it walks `[9..17]`, and never
    # `save.TowerInfo[13]` -- so the runs are the `slot span` subject and adding
    # 1,683 rows here for them would bury every slot anybody can name. What the
    # loops are worth *here* is that they reach the write: a slot spelled in a
    # read and written only inside a loop used to have no route at all.
    rows: list[Row] = []
    for slot in sorted(set(writes_by_slot(spelled)) | set(reads)):
        container, path = slot
        entry = recorded.get(slot)
        routes, tried = _routes(entry, container, writes.get(slot, []))
        key = f"save.{slot_text(container, path)}"
        reads_of_it = impact.get(slot, 0)
        if entry is not None and entry.verdict != PROPOSED:
            rows.append(_spoken_row(key, entry, tuple(routes), reads_of_it))
        else:
            rows.append(_judged_row(key, tuple(routes), tried, reads_of_it))
    return rows
