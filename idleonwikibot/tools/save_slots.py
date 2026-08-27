"""Work out what each numbered slot of the player's save state is for.

The shipped data cannot say. ``save.OptionsListAccount[369]`` is a slot in a
cloud save, not a row of a table, and the reads only take the value and use it.
The code that knows is the code that *puts something there*, and until this tool
existed nobody had looked at it: the deciphered rules corpus holds 22 indexed
writes, because it holds formulas, which read. The bundle holds eight thousand.

Five kinds of evidence, strongest first, and every proposal says which it rests
on:

1. **What is written.** ``OptionsList[5] = FamilyValuesMap.MinigameHiscores[3]``
   says the slot holds a minigame hiscore. This is the only kind that suggests a
   name on its own.
2. **The shape of the write.** ``x[1] = x[1] + 1`` is a counter, whatever it
   counts. A slot only ever set to 0 or 1 is a flag.
3. **The enclosing function's name**, which survives minification --
   ``_customEvent_EmperorDed`` is the developer's own word for the occasion.
4. **Slots written together**, which are usually one feature.
5. **A name transcribed from `idleon-efficiency`**, which reads real cloud saves.
   Corroboration where it agrees with a write, and a finding where it does not.

Nothing here binds anything. Proposals go to ``docs/save-slots.md`` for a person
to confirm into ``overrides/save_indexes.toml``, and only a confirmed name is
ever printed inside a formula -- decision 22, because ``OptionsListAccount[42]``
admits it is unidentified and ``dailyResetHour`` does not.
"""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.extract.locate import parse
from idleonwikibot.extract.save_keys import SaveEntry, find_save_entries
from idleonwikibot.extract.source import load_bundle
from idleonwikibot.extract.writes import (
    SlotWrite,
    find_slot_reads,
    find_slot_writes,
    slot_text,
    writes_by_slot,
    written_together,
)
from idleonwikibot.repos.overrides import SaveIndex, save_indexes

#: How close two writes must be, in bytes, to count as written together. The
#: bundle is one line, so there are no statements to count; 400 characters is
#: about a dozen assignments of the length these are.
NEIGHBOUR_WINDOW = 400

#: Evidence kinds, strongest first. The order is the brief's and is the order
#: proposals are ranked in.
VALUE, COUNTER, FUNCTION, NEIGHBOUR, HARVEST = (
    "value",
    "counter",
    "function",
    "neighbour",
    "harvest",
)
KINDS = (VALUE, COUNTER, FUNCTION, NEIGHBOUR, HARVEST)


@dataclass(frozen=True, slots=True)
class Proposal:
    """One slot, everything known about it, and what that is worth."""

    container: str
    #: The literal slot numbers, outermost first. ``(11, 37)`` is
    #: ``save.Holes[11][37]``; a flat slot is a one-element path.
    path: tuple[int, ...]
    #: The strongest evidence kind this slot has. See :data:`KINDS`.
    kind: str
    #: A suggested name, or ``None``. Only a value-write or a transcription
    #: suggests one; a counter says something is counted and not what, and
    #: inventing a name from that is decision 24's failure in a new place.
    name: str | None
    #: The named things the writes read, e.g. ``("FamilyValuesMap",
    #: "MinigameHiscores")``.
    sources: tuple[str, ...]
    #: The developer-named functions the writes sit in.
    functions: tuple[str, ...]
    #: Slots written beside this one, as ``Container[index]`` strings.
    neighbours: tuple[str, ...]
    writes: int
    reads: int
    #: The transcribed entry for this slot, when there is one.
    harvested: SaveIndex | None = None
    #: One of ``both``, ``write only``, ``transcription only``, or ``unmatched``.
    agreement: str = ""

    @property
    def slot(self) -> str:
        """``Holes[11][37]``, the way the deciphered logic writes it."""
        return slot_text(self.container, self.path)


@dataclass
class Ceiling:
    """What this method reaches, and what it cannot, in numbers that add up."""

    containers: int = 0
    written: int = 0
    proposed: int = 0
    #: Slots only ever assigned a literal. Nothing that is written has a name, so
    #: nothing can be read off it -- these are counted, never proposed.
    constant_only: int = 0
    #: Of those, the ones only ever set to 0 or 1. Their shape says "flag", which
    #: is worth knowing and is still not a name.
    flags: int = 0
    read_never_written: int = 0
    written_never_read: int = 0
    confirmed: int = 0
    transcribed: int = 0
    reached_by_write: int = 0
    transcription_only: int = 0
    #: Transcribed slots whose name shares no word with what the game writes
    #: there. Raised for a person, not decided.
    unmatched: list[Proposal] = field(default_factory=list)
    #: How many constant-only slots each container holds, worst first.
    constant_by_container: dict[str, int] = field(default_factory=dict)


def _self_referential(write: SlotWrite, container: str) -> bool:
    """True when the value is the slot's own contents, adjusted."""
    return write.sources == (container,)


def _counter_shaped(writes: list[SlotWrite], container: str) -> bool:
    """True when the slot is stepped up or down from its own value."""
    return any(
        _self_referential(write, container) and not write.is_constant
        for write in writes
    )


def _flag_shaped(writes: list[SlotWrite]) -> bool:
    """True when the slot is only ever set to 0 or 1."""
    return all(write.is_constant for write in writes) and {
        write.value for write in writes
    } <= {"0", "1"}


def _foreign_sources(writes: list[SlotWrite], container: str) -> tuple[str, ...]:
    """Named things the writes read that are not the slot's own container."""
    found: list[str] = []
    for write in writes:
        for source in write.sources:
            if source != container and source not in found:
                found.append(source)
    return tuple(found)


#: The developer's scratch state. `DNSM` is a cache of calculated values, not
#: save data (decision 65), and `Dummy` is this codebase's word for a temporary.
#: A slot filled from one of these is filled from something with no name of its
#: own, so the write is evidence of where to look and not a name to take.
SCRATCH = ("DNSM", "DummyNumbersStatManager", "Dummy")


def _is_scratch(name: str) -> bool:
    return name.startswith(SCRATCH)


def _suggested(sources: tuple[str, ...]) -> str | None:
    """A name for a slot the game fills from something named.

    The last source is the one that means something: a write of
    ``FamilyValuesMap.MinigameHiscores[3]`` reaches the container first and the
    part of it second, and it is the part that says what the slot holds.

    Nothing is suggested when that last source is scratch state. ``x[211] =
    DNSM.something`` says the value was computed and cached before being stored,
    which is worth knowing and is not a name -- offering "DNSM" as one would be
    decision 22 in a new costume.
    """
    if not sources:
        return None
    last = sources[-1]
    return None if _is_scratch(last) else last


def _named_functions(writes: list[SlotWrite]) -> tuple[str, ...]:
    found: list[str] = []
    for write in writes:
        if write.has_named_function and write.function not in found:
            found.append(write.function)
    return tuple(found)


def _kind_of(
    sources: tuple[str, ...],
    writes: list[SlotWrite],
    container: str,
    functions: tuple[str, ...],
    neighbours: tuple[str, ...],
    harvested: SaveIndex | None,
) -> str | None:
    """The strongest evidence a slot has, or ``None`` if it has none worth a row.

    A slot only ever assigned a literal is deliberately not proposed, whatever
    else is true of it. Nothing that goes in has a name, so there is nothing to
    read off; its enclosing function and its neighbours would still produce a row
    and the row would say nothing. Those are counted in the ceiling instead,
    which is what makes "unnameable this way" a measured number rather than a
    shrug.
    """
    if writes and all(write.is_constant for write in writes) and harvested is None:
        return None
    # Counter-shape is checked first even though a value-write is the stronger
    # evidence in general. A slot the game steps up from its own contents *is* a
    # running count, and stays one whatever a second write seeded it with:
    # `OptionsList[1]` is incremented in `_event_Attacks` and also set from
    # `OptionsListAccount[0] - 1`, and calling it "OptionsListAccount" because of
    # the second write would name it after the place a starting value came from.
    if _counter_shaped(writes, container):
        return COUNTER
    if sources:
        return VALUE
    if functions:
        return FUNCTION
    if neighbours:
        return NEIGHBOUR
    if harvested is not None:
        return HARVEST
    return None


#: A word shorter than this carries no signal -- "the", "own", "max" match each
#: other's names by accident.
MIN_WORD = 4


def _words(text: str) -> set[str]:
    """Lower-case words, splitting camel case as well as punctuation.

    ``MoneyBANK`` has to come apart into ``money`` and ``bank`` or it never
    matches "Most money held in storage", and the pair get reported as
    contradicting each other when they are the same answer twice.
    """
    parts = re.findall(r"[A-Z]+(?![a-z])|[A-Z][a-z]+|[a-z]+", text)
    return {part.lower() for part in parts if len(part) >= MIN_WORD}


def _agreement(kind: str, sources: tuple[str, ...], harvested: SaveIndex | None) -> str:
    """Whether the two routes reached this slot, and whether they said the same.

    The mismatch test is deliberately weak: the two share no word of four
    letters or more. It raises a slot for a person to look at and settles
    nothing -- a disagreement is a finding, not a tie to break by preferring
    either side. Expect most of what it raises to be compatible after all: the
    container a value came from is often the *system* a slot belongs to rather
    than the slot's own meaning, so "Highest snail level" and `GamingSprout` sit
    in this list agreeing with each other.
    """
    if harvested is None:
        return "write only"
    if kind == HARVEST:
        return "transcription only"
    if kind == VALUE and sources and not (_words(harvested.name) & _words(sources[-1])):
        return "unmatched"
    return "both"


def propose(
    bundle: bytes,
    recorded: dict[tuple[str, tuple[int, ...]], SaveIndex] | None = None,
) -> tuple[list[Proposal], Ceiling, list[SaveEntry]]:
    """Every slot with evidence behind it, ranked, with the ceiling beside it.

    Args:
        bundle: The game's ``N.js``.
        recorded: What is already written down in ``overrides/save_indexes.toml``.
            Passed in rather than read here so a test can state its own atlas:
            asserting on the real one makes every unit test in this module change
            whenever somebody adds a name to it.
    """
    tree = parse(bundle)
    writes = find_slot_writes(tree)
    reads = find_slot_reads(tree)
    grouped = writes_by_slot(writes)
    neighbours = written_together(writes, NEIGHBOUR_WINDOW)
    recorded = save_indexes() if recorded is None else recorded

    ceiling = Ceiling(
        containers=len({key[0] for key in grouped} | {key[0] for key in reads}),
        written=len(grouped),
        read_never_written=len(set(reads) - set(grouped)),
        written_never_read=len(set(grouped) - set(reads)),
        confirmed=sum(1 for entry in recorded.values() if entry.is_confirmed),
        transcribed=len(recorded),
    )

    proposals: list[Proposal] = []
    for key in sorted(set(grouped) | set(recorded)):
        container, path = key
        sites = grouped.get(key, [])
        sources = _foreign_sources(sites, container)
        functions = _named_functions(sites)
        near = tuple(slot_text(*other) for other in sorted(neighbours.get(key, ())))
        harvested = recorded.get(key)
        kind = _kind_of(sources, sites, container, functions, near, harvested)
        if sites and all(site.is_constant for site in sites):
            ceiling.constant_only += 1
            ceiling.constant_by_container[container] = (
                ceiling.constant_by_container.get(container, 0) + 1
            )
            if _flag_shaped(sites):
                ceiling.flags += 1
        if kind is None:
            continue
        agreement = _agreement(kind, sources, harvested)
        proposal = Proposal(
            container=container,
            path=path,
            kind=kind,
            # Only a value-write suggests a name. A counter's seed write
            # names where a starting number came from, not what is counted.
            name=harvested.name
            if harvested
            else (_suggested(sources) if kind == VALUE else None),
            sources=sources,
            functions=functions,
            neighbours=near,
            writes=len(sites),
            reads=reads.get(key, 0),
            harvested=harvested,
            agreement=agreement,
        )
        proposals.append(proposal)
        if agreement == "unmatched":
            ceiling.unmatched.append(proposal)
        if harvested is not None and agreement in ("both", "unmatched"):
            ceiling.reached_by_write += 1
        elif harvested is not None:
            ceiling.transcription_only += 1

    ceiling.proposed = len(proposals)
    proposals.sort(key=lambda p: (KINDS.index(p.kind), -p.reads, p.container, p.path))
    return proposals, ceiling, find_save_entries(tree)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--bundle", type=Path, help="An explicit N.js; defaults to the Steam install."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=paths.DOCS_ROOT / "save-slots.md",
        help="Where to write the report.",
    )
    arguments = parser.parse_args()

    source = load_bundle(arguments.bundle)
    proposals, ceiling, keys = propose(source.data)

    # Imported here rather than at the top: the report module reads this
    # one's evidence kinds, so a module-level import would be a cycle.
    from idleonwikibot.tools.save_slot_report import write_report

    write_report(arguments.output, proposals, ceiling, keys, source.short_hash)
    print(
        f"{ceiling.proposed} proposals from {ceiling.written} written slots "
        f"-> {arguments.output}"
    )


if __name__ == "__main__":
    main()
