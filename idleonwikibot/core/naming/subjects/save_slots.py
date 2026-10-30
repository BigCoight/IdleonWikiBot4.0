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
from collections.abc import Iterable, Mapping
from dataclasses import replace

from tree_sitter import Tree

from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.core.extract.indexes import find_indirect_slots
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.paired import find_alignments
from idleonwikibot.core.extract.writes import (
    Slot,
    SlotWrite,
    find_slot_reads,
    find_slot_writes,
    slot_text,
    writes_by_slot,
)
from idleonwikibot.core.naming.subjects import aligned
from idleonwikibot.core.naming.verdicts import (
    Route,
    Row,
    Strength,
    Verdict,
    judge,
    words,
)
from idleonwikibot.core.save.evidence import Corpus
from idleonwikibot.models._core.plain_values import Shipped
from idleonwikibot.repos._core.declared_sections import value_of
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.overrides import PROPOSED, SaveIndex, save_indexes
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo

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


def rules_reading(rules: Mapping[str, str]) -> dict[Slot, set[str]]:
    """Which deciphered rules read each slot, by name.

    Kept apart from :func:`corpus_reads`, which counts the same reads: one
    answers how much a name would change and the other what the game calls the
    place it is read in, and a single walk returning both would make the second
    look like a by-product of the first.
    """
    found: dict[Slot, set[str]] = {}
    for name, formula in rules.items():
        for match in _SAVE_READ.finditer(formula):
            steps = [int(step) for step in _INDEX.findall(match.group(2))]
            for depth in range(len(steps)):
                found.setdefault(
                    (match.group(1), tuple(steps[: depth + 1])), set()
                ).add(name)
    return found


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
    entry: SaveIndex | None,
    container: str,
    slot_writes: list[SlotWrite],
    rules: set[str],
) -> tuple[list[Route], list[str]]:
    """The evidence for one slot, and which routes found nothing.

    Four routes: somebody's transcription, the constant a write assigns, the
    function the write sits in, and the deciphered rules that read it. A slot
    nothing writes has none of the middle two.
    """
    routes: list[Route] = []
    tried: list[str] = []
    if entry is not None:
        routes.append(_transcription_route(entry))
    else:
        tried.append("idleon-efficiency")

    named_by_rule = _rule_route(rules, entry)
    if named_by_rule is not None:
        routes.append(named_by_rule)

    if not slot_writes:
        tried.append("write")
        return routes, tried

    written = _write_route(slot_writes, container)
    routes.append(written)
    if written.name is None:
        tried.append("constants")
    enclosing = _function_route(slot_writes)
    if enclosing:
        routes.append(_agreement(enclosing, entry))
    else:
        tried.append("function")
    return routes, tried


def _agreement(enclosing: Route, entry: SaveIndex | None) -> Route:
    """Say where the function a slot is written in agrees with its name.

    The enclosing function names the *system* and not the thing, which is why it
    never proposes and never scores. What it can do is agree: a slot transcribed
    from somebody's cloud save as `Emperor kills` and written by
    `_customEvent_EmperorDed` has been reached twice -- by a route that read a
    real save and by the game's own code -- and the two said the same word.

    **It is recorded and it does not move the score.** A function name sharing no
    word is not a disagreement -- most of them say nothing about what the slot
    holds -- so treating the two as a contested pair would demote the majority
    for the silence the route is expected to keep.
    """
    return _said_too(enclosing, entry, words(enclosing.evidence))


def _said_too(route: Route, entry: SaveIndex | None, where: set[str]) -> Route:
    """One route, with the words it shares with a transcribed name written on it."""
    if entry is None or not entry.name:
        return route
    shared = words(entry.name) & where
    if not shared:
        return route
    said = ", ".join(f"`{word}`" for word in sorted(shared))
    return replace(
        route, evidence=f"{route.evidence}, which agrees with the name on {said}"
    )


def _rule_route(rules: set[str], entry: SaveIndex | None) -> Route | None:
    """That the deciphered rules reading this slot are named for the same thing.

    A rule's name is the game's own -- ``Sailing``, ``WorshipStuff`` -- so a slot
    read there and transcribed as `Highest boat slot unlocked` has the same two
    routes agreeing that the function route gives, one step further out. It is
    only worth carrying **where the two share a word**: every slot the corpus
    touches is read by some rule, and a route that fires on all of them says
    nothing about any of them.
    """
    if entry is None or not entry.name or not rules:
        return None
    where: set[str] = set()
    for rule in rules:
        where |= words(rule)
    if not words(entry.name) & where:
        return None
    listed = ", ".join(f"`{rule}`" for rule in sorted(rules)[:3])
    return _said_too(
        Route(
            origin="rule",
            strength=Strength.WEAK,
            name=None,
            evidence=f"read by the deciphered rule {listed}",
            names_alone=False,
        ),
        entry,
        where,
    )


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


def _aligned_names(
    tree: Tree, known: Version | None, corpus: Corpus | None
) -> dict[Slot, list[Route]]:
    """Every slot a shipped table names, through the index the game shares.

    The alignment is a fact about the whole container, and the name is a fact
    about one row of the table it is aligned to, so this is where the two meet:
    one route per slot, carrying the row's name and the sites behind the pairing.

    A slot named here **enters the universe** even where the bundle never spells
    its number. That is the difference between this and a run a loop walks: a run
    is met as a run, and a slot the shipped table names is met as itself, with a
    name a person can accept or turn down.
    """
    if known is None:
        return {}
    found: dict[Slot, list[Route]] = {}
    shipped = Loader.for_version(known).get(DisplayNameRepo)
    for alignment in find_alignments(tree):
        try:
            rows = value_of(known, Shipped, alignment.table).values
        except (SectionNotFound, FileNotFoundError, OSError):
            continue
        names = aligned.named_rows(rows)
        if not names:
            continue
        held = len(rows) if isinstance(rows, list) else 0
        corroborated, reaches = aligned.corroboration(corpus, alignment.container, held)
        for index, name in names.items():
            if reaches is not None and index >= reaches:
                # A real save holds fewer entries than the table has rows, and a
                # value refutes on its own. The table names a row the player's
                # container does not reach, so this slot is not that row.
                continue
            spoken, said = aligned.spoken(name, shipped)
            routes = [aligned.route_for(alignment, spoken, said)]
            if corroborated is not None:
                routes.append(corroborated)
            found.setdefault((alignment.container, (index,)), []).extend(routes)
    return found


def collect(
    source: bytes,
    rules: Mapping[str, str],
    known: Version | None = None,
    corpus: Corpus | None = None,
) -> list[Row]:
    """Every save slot the bundle touches, judged.

    Args:
        source: The game bundle, as bytes.
        rules: The deciphered corpus, rule name to formula. The text is the
            impact count; the names are the game's own word for where a slot is
            read, which is what a transcribed name is checked against.
        known: The build, for reading the shipped tables the paired-index route
            names slots out of. Without it that route does not run: it has the
            alignments and no rows to read names from.
        corpus: Real saves, to check an alignment's shape against. Optional --
            a save's length corroborates a pairing the code already made, and
            refutes the tail of one the container is too short for.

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
    impact = corpus_reads(rules.values())
    read_by = rules_reading(rules)

    # The universe is the slots a *reader* meets: the ones the bundle spells.
    # A slot only a loop reaches is met as a run -- the rendered rule says
    # `save.TowerInfo[9 + t]` under a header saying it walks `[9..17]`, and never
    # `save.TowerInfo[13]` -- so the runs are the `slot span` subject and adding
    # 1,683 rows here for them would bury every slot anybody can name. What the
    # loops are worth *here* is that they reach the write: a slot spelled in a
    # read and written only inside a loop otherwise has no route at all.
    paired = _aligned_names(tree, known, corpus)

    # A slot somebody has already ruled on stays in the universe whether or not
    # a route still reaches it. Without this a decision disappears the day the
    # route that raised it is changed: three `StampLevelMAX` names were turned
    # down and a fixed route then dropped the rows, so the split reported no
    # rejections on the run after somebody made the first three.
    spoken = {
        slot for slot, entry in recorded.items() if entry.verdict != PROPOSED
    }

    rows: list[Row] = []
    for slot in sorted(set(writes_by_slot(spelled)) | set(reads) | set(paired) | spoken):
        container, path = slot
        entry = recorded.get(slot)
        routes, tried = _routes(
            entry, container, writes.get(slot, []), read_by.get(slot, set())
        )
        routes += paired.get(slot, [])
        key = f"save.{slot_text(container, path)}"
        reads_of_it = impact.get(slot, 0)
        if entry is not None and entry.verdict != PROPOSED:
            rows.append(_spoken_row(key, entry, tuple(routes), reads_of_it))
        else:
            rows.append(_judged_row(key, tuple(routes), tried, reads_of_it))
    return rows
