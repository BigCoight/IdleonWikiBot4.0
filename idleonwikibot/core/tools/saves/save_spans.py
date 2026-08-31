"""What the bundle says about each run of save slots, in the bundle's own words.

A run of slots is read only in bulk, inside a loop, so nothing in the game
attaches a word to one and no naming route this project has reaches one. That is
decided and measured: of the 204 runs on 1.20d, seven are written down by a
person and the rest are ``unreachable``.

**What a reader can still be given is the quotes**, and this gathers them. For
each run: the enclosing functions the developer named, what the slots are
measured against, the constants written into them, the shipped table the
container is aligned to and where the run falls in the partition the container's
own loops cut, and what a real save holds there as a shape.

**Every clause is something the bundle or a save says.** There is no sentence
here about what a loop is *doing*, marked or otherwise, and the reason is the
project's first principle rather than a house style: a written guess about a run
of slots is a plausible-looking value in place of a real one, and the reader
would have no way to tell it from the quotes around it. A reader draws the
conclusion; this supplies what they draw it from.

## What a dossier refuses

- **A name.** Not even the container's, not even the table's. ``TowerInfo[27..53]``
  is the same 27 towers again and the block's role is the unknown; calling it
  "Tower something" would be naming the run after the container it is in.
- **The row's name on a member.** A block as wide as the table the container is
  aligned to is that table's rows offset, and ``save.TowerInfo[27]`` is still not
  "3D Printer" -- it is something *about* the 3D Printer. That is decision 22's
  failure by the wrong-depth route, and this project has already made it once
  with ``Holes[11]``.
- **Silence about a run with nothing.** 77 of the 204 have no named function, no
  aligned table and no comparison, and they say so in the same shape as the rest.
"""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot import paths
from idleonwikibot.core.extract.blocks import Partition, partitions
from idleonwikibot.core.extract.compared import Comparison, find_comparisons
from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.core.extract.indexes import Span, find_indirect_slots
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.paired import find_alignments
from idleonwikibot.core.extract.source import load_bundle
from idleonwikibot.core.extract.writes import (
    GENERIC_FUNCTIONS,
    SlotWrite,
    find_slot_reads,
    find_slot_writes,
)
from idleonwikibot.core.save.evidence import Corpus, load_corpus, shape_of
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.repos.overrides import SaveIndex, save_indexes, save_spans
from idleonwikibot.repos.version import Version

#: How many of a run's functions, comparisons or constants a dossier quotes. Past
#: this the list stops being something a reader checks and becomes something they
#: scroll, and the count is printed beside it either way.
QUOTED = 4


@dataclass(frozen=True, slots=True)
class Dossier:
    """One run of save slots, and every quote the bundle offers about it."""

    container: str
    first: int
    last: int
    #: How many of the bundle's loops walk this exact run.
    sites: int
    #: The functions the developer named, commonest first, with their site
    #: counts. Empty where every site sits in `init` or an anonymous function.
    functions: tuple[tuple[str, int], ...]
    #: Sites in a function whose name says nothing. Counted rather than dropped:
    #: "no named function" and "not looked at" are different answers.
    anonymous: int
    #: The calls these slots are measured against, anchored at :attr:`first`.
    compared: tuple[Comparison, ...]
    #: Shipped tables the container is aligned to, with their row counts.
    tables: tuple[tuple[str, int], ...]
    #: Which block of the container's partition this run is, 1-based, and how
    #: many blocks there are. ``None`` where the run is not a block -- it
    #: overlaps others, so the container has no joint here.
    place: int | None
    blocks: int
    #: True where this block is exactly as wide as a table the container is
    #: aligned to, and at least one other block is too.
    striped: bool
    #: Distinct constants the game writes into these slots, as it spells them.
    #: Only constants: a right-hand side that reads something is quoted as the
    #: thing it read, in :attr:`sources`, because a hundred characters of
    #: minified arithmetic on the page is not a quote a reader can check.
    constants: tuple[str, ...]
    #: The named containers the writes into these slots read from.
    sources: tuple[str, ...]
    #: What the newest real save holds across the run, by kind. Empty where no
    #: save reaches the container.
    shape: tuple[tuple[str, int], ...]
    #: How many of the run's slots carry a recorded name of their own.
    named_members: int
    #: The entry somebody has written down for this run, where there is one.
    recorded: SaveIndex | None

    @property
    def key(self) -> str:
        return f"save.{self.container}[{self.first}..{self.last}]"

    @property
    def width(self) -> int:
        return self.last - self.first + 1

    @property
    def has_evidence(self) -> bool:
        """Whether anything at all in the bundle says something about this run."""
        return bool(self.functions or self.compared or self.tables)


@dataclass
class Survey:
    """Every run, the partitions they fall out of, and what the routes reached."""

    version: str
    dossiers: list[Dossier] = field(default_factory=list)
    partition: dict[str, Partition] = field(default_factory=dict)
    #: ``(container, call, key, stride)`` -> sites. A true correspondence at a
    #: stride rather than an offset, refused by the comparison route because it
    #: makes a different claim, and kept here because the shape is the finding.
    strided: dict[tuple[str, str, str | None, int], int] = field(default_factory=dict)
    #: Every comparison found, whether or not it anchors a run. Most do not: the
    #: route reaches 35 containers and only 20 of them have a run at all.
    comparisons: list[Comparison] = field(default_factory=list)
    #: Sites the comparison route threw out because the slot number was not the
    #: call's own argument plus or minus a whole number.
    refused: int = 0
    #: What share of everything reaching that test was thrown out.
    false_positive_rate: float = 0.0

    @property
    def with_nothing(self) -> list[Dossier]:
        return [one for one in self.dossiers if not one.has_evidence]


def survey(
    source: bytes, known: Version | None = None, corpus: Corpus | None = None
) -> Survey:
    """Gather every quote the bundle offers about every run of save slots.

    Args:
        source: The game bundle, as bytes.
        known: The build, for the row counts of the tables a container is
            aligned to. Without it the alignments are still found and their
            widths are not, so no block can be called striped.
        corpus: Real saves. Without them a run reports no shape and a partition
            no length to match, which is a loss of corroboration and not of
            structure.

    Returns:
        One :class:`Dossier` per run, widest container first, and the partitions
        and comparisons they were built from.
    """
    tree = parse(source)
    indirect = find_indirect_slots(tree)
    found = find_comparisons(tree)
    anchored: dict[str, list[Comparison]] = {}
    for comparison in found.found:
        anchored.setdefault(comparison.container, []).append(comparison)
    containers = {container for container, _, _ in indirect.spans}
    cut = partitions(
        indirect.spans, _spelled(tree), _held(corpus, containers)
    )
    tables = _aligned_tables(tree, known)
    written = _writes_by_container(tree, indirect.writes)
    recorded = save_spans()
    members = save_indexes()

    survey_ = Survey(
        version=known.version if known else "",
        partition=cut,
        strided=found.strided,
        comparisons=found.found,
        refused=found.refused,
        false_positive_rate=found.false_positive_rate,
    )
    for span in sorted(indirect.spans):
        survey_.dossiers.append(
            _dossier(
                span,
                indirect,
                anchored.get(span[0], []),
                tables.get(span[0], ()),
                cut[span[0]],
                written.get(span[0], []),
                corpus,
                recorded,
                members,
            )
        )
    return survey_


def _dossier(
    span: Span,
    indirect: Any,
    anchored: list[Comparison],
    tables: tuple[tuple[str, int], ...],
    cut: Partition,
    written: list[SlotWrite],
    corpus: Corpus | None,
    recorded: dict[tuple[str, int, int], SaveIndex],
    members: dict[tuple[str, tuple[int, ...]], SaveIndex],
) -> Dossier:
    """One run's quotes, gathered from everything that reached its container."""
    container, first, last = span
    counted = indirect.span_functions.get(span, {})
    named = sorted(
        ((name, sites) for name, sites in counted.items() if name not in GENERIC_FUNCTIONS),
        key=lambda one: (-one[1], one[0]),
    )
    place = cut.blocks.index((first, last)) + 1 if (first, last) in cut.blocks else None
    return Dossier(
        container=container,
        first=first,
        last=last,
        sites=indirect.spans[span],
        functions=tuple(named),
        anonymous=sum(
            sites for name, sites in counted.items() if name in GENERIC_FUNCTIONS
        ),
        compared=tuple(one for one in anchored if one.offset == first),
        tables=tables,
        place=place,
        blocks=len(cut.blocks),
        striped=_is_striped(cut, first, last, tables),
        constants=_constants(written, first, last),
        sources=_sources(written, first, last),
        shape=_shape(corpus, container, first, last),
        named_members=sum(
            1 for index in range(first, last + 1) if (container, (index,)) in members
        ),
        recorded=recorded.get((container, first, last)),
    )


def _is_striped(
    cut: Partition, first: int, last: int, tables: tuple[tuple[str, int], ...]
) -> bool:
    """Whether this block is one of several as wide as an aligned table's rows.

    One block the width of the table is a size coincidence -- 127 asset families
    matched a table's row count exactly and nearly all of it meant nothing. Two
    blocks of the same width in one container, where that width is the row count
    of a table the game reads at the container's own index, is the container
    holding that table's rows more than once.

    Measured on 1.20d this is true of exactly one container. ``TowerInfo`` has
    three blocks of 27 against a 27-row table; nothing else in the corpus has
    two. The test is written to generalise and the finding is that it does not.
    """
    width = last - first + 1
    if not any(width == rows for _, rows in tables):
        return False
    return sum(1 for other in cut.widths if other == width) >= 2


def _constants(writes: list[SlotWrite], first: int, last: int) -> tuple[str, ...]:
    """The distinct constants the game writes into these slots.

    Quoted as the game spells them. ``-1`` says a slot is cleared and says
    nothing about what it holds when it is not, which is exactly why the value
    is printed rather than read.

    Constants only. One of `TowerInfo[62..65]`'s writes is 150 characters of
    minified arithmetic over three nested calls, and pasting that on the page
    would be a quote nobody checks -- what it read is in :func:`_sources`.
    """
    seen: list[str] = []
    for write in _inside(writes, first, last):
        if write.is_constant and write.value not in seen:
            seen.append(write.value)
    return tuple(seen)


def _sources(writes: list[SlotWrite], first: int, last: int) -> tuple[str, ...]:
    """The named containers the writes into these slots read from."""
    seen: set[str] = set()
    for write in _inside(writes, first, last):
        seen.update(write.sources)
    return tuple(sorted(seen))


def _inside(writes: list[SlotWrite], first: int, last: int) -> list[SlotWrite]:
    """The writes whose outermost index falls in this run."""
    return [
        write
        for write in writes
        if write.path and first <= write.path[0] <= last
    ]


def _shape(
    corpus: Corpus | None, container: str, first: int, last: int
) -> tuple[tuple[str, int], ...]:
    """What the newest real save holds across the run, by kind of value.

    A shape and never a value. What a run holds is the account's, and a number
    printed out of it would be one player's progress standing in for what the
    slot is for -- which is the mistake a real save makes easiest, because a
    number looks like proof.
    """
    if corpus is None:
        return ()
    newest = corpus.evidence(container, ()).newest
    if not newest.reached or not isinstance(newest.value, list):
        return ()
    held = newest.value[first : last + 1]
    counted = Counter(shape_of(one) for one in held)
    return tuple(sorted(counted.items(), key=lambda one: (-one[1], one[0])))


def spelled_shape(shape: tuple[tuple[str, int], ...]) -> str:
    """``16 holding 0 or 1, 11 numbers``, as a sentence can carry it.

    The kinds :func:`save.evidence.shape_of` returns are written for one value
    at a time -- "number", "0 or 1" -- and a count in front of them has to read
    as English or the clause it sits in stops being checkable.
    """
    plural = {"number": "numbers", "text": "strings", "list": "lists", "map": "maps"}
    return ", ".join(
        f"{count} {plural[kind]}" if kind in plural else f"{count} holding {kind}"
        for kind, count in shape
    )


def _aligned_tables(
    tree: Any, known: Version | None
) -> dict[str, tuple[tuple[str, int], ...]]:
    """Per container, the shipped tables it is aligned to and their row counts."""
    found: dict[str, list[tuple[str, int]]] = {}
    for alignment in find_alignments(tree):
        rows = 0
        if known is not None:
            try:
                held = known.section(alignment.table)
            except (SectionNotFound, FileNotFoundError, OSError):
                held = None
            rows = len(held) if isinstance(held, list) else 0
        found.setdefault(alignment.container, []).append((alignment.table, rows))
    return {container: tuple(sorted(rows)) for container, rows in found.items()}


def _writes_by_container(
    tree: Any, indirect: list[SlotWrite]
) -> dict[str, list[SlotWrite]]:
    """Every write the bundle makes to a save slot, keyed by container.

    Both routes together -- the literal indexes and the ones a loop fixes --
    because a run is walked by a loop and the loop is where its writes are.
    """
    found: dict[str, list[SlotWrite]] = {}
    for write in [*find_slot_writes(tree), *indirect]:
        found.setdefault(write.container, []).append(write)
    return found


def _spelled(tree: Any) -> dict[str, set[int]]:
    """Which slots of each container the bundle names at a literal index."""
    found: dict[str, set[int]] = {}
    for write in find_slot_writes(tree):
        found.setdefault(write.container, set()).add(write.path[0])
    for container, path in find_slot_reads(tree):
        found.setdefault(container, set()).add(path[0])
    return found


def _held(corpus: Corpus | None, containers: set[str]) -> dict[str, int]:
    """How many entries the newest real save holds in each container."""
    if corpus is None:
        return {}
    found: dict[str, int] = {}
    for container in containers:
        newest = corpus.evidence(container, ()).newest
        if newest.reached and isinstance(newest.value, list):
            found[container] = len(newest.value)
    return found


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--bundle", type=Path, help="An explicit N.js; defaults to the Steam install."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=paths.REPORTS_ROOT / "save-spans.md",
        help="Where to write the report.",
    )
    parser.add_argument(
        "--saves",
        type=Path,
        default=paths.SAVES_ROOT,
        help="Real cloud saves, for the shape a run holds and a container's length.",
    )
    parser.add_argument(
        "--version",
        default="",
        help="Which build's tables to read row counts from; defaults to the newest.",
    )
    arguments = parser.parse_args()

    source = load_bundle(arguments.bundle)
    known = Version(arguments.version or _sections_for(source.sha256), strict=False)
    corpus = load_corpus(arguments.saves, known)
    found = survey(source.data, known, corpus)

    # Imported here rather than at the top: the report module reads this one's
    # shapes, so a module-level import would be a cycle.
    from idleonwikibot.core.tools.saves.save_span_report import write_report

    write_report(arguments.output, found, source.short_hash)
    print(
        f"{len(found.dossiers)} runs, {len(found.with_nothing)} with no evidence "
        f"at all -> {arguments.output}"
    )


def _sections_for(sha256: str) -> str:
    """Which extracted version belongs to the bundle in hand.

    A block is called striped against a *shipped* table's row count, so reading
    another build's tables would size this bundle's blocks against some other
    patch's rows. The version is looked up from the bundle's own hash rather
    than defaulted, and a bundle nothing has captured is an error naming the
    command that fixes it.

    Raises:
        SystemExit: If the archive does not know this bundle, or its sections
            have been cleaned away.
    """
    for entry in Archive().entries():
        if entry.sha256 != sha256:
            continue
        for name in (entry.label, entry.directory):
            if (paths.SECTIONS_ROOT / name).is_dir():
                return name
    raise SystemExit(
        f"No extracted sections for bundle {sha256[:12]}. Run "
        f"`python -m idleonwikibot extract --version <label>` first, or pass "
        f"--version to read another build's row counts."
    )


if __name__ == "__main__":
    main()
