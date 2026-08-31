"""How the runs a loop walks cut a save container up, and where they do not.

:mod:`extract.indexes` says which slots move together: 204 runs on 1.20d, across
**53 containers**. Read one container's runs at once and they say something the
runs on their own do not -- where the container's own joints are.
``save.TowerInfo``'s five runs are ``[0..26] [27..53] [54..61] [62..65]
[66..92]``, they meet end to end, they cover 93 slots, and a real save holds 93.
Nothing was built to say that and it falls out of the runs for nothing.

**A block is a stretch of slots the same runs walk.** The boundaries are the run
edges, so a container whose runs are disjoint has its runs as its blocks --
``TowerInfo``'s five -- and one whose runs nest has as many blocks as there are
distinct ends: ``MonsterAlive`` is walked from slot 1 to each of 31 different
stopping points, which is one region read to varying depths and not 31 features.
The count is the honest output in both cases and a reader can tell them apart by
looking at the widths.

## What tiling is worth, and what it is not

**38 of the 53 tile** -- their runs cover ``0`` to the highest slot any of them
reaches, with no hole. **14 of those 38 end exactly where the newest real save's
list ends**: `AchieveReg` at 420, `PrayersUnlocked` at 25, `TowerInfo` at 93,
`ForgeItemOrder` and `ForgeItemQuantity` at 48. That is corroboration from
outside the bundle -- the save was written by the server -- and it is the only
thing here that is.

Tiling is **not** evidence that the blocks mean anything. A container the game
walks from 0 to the end in two loops tiles, and so does one it walks in eleven.
What tiling rules out is a missing region, which is why the gaps are the other
half of the output rather than a footnote.

## A gap is a result, and it says which kind it is

Measured on 1.20d, the 15 containers with a gap have 28 holes between them, and
they are two different things:

- **the slots are read one at a time.** ``Divinity[0..11]`` is a hole in the
  runs and all twelve slots are spelled at a literal index elsewhere in the
  bundle; ``OptionsListAccount``'s 140-slot opening hole has 132 of them spelled.
  Nothing is missing -- the loops simply do not walk that part.
- **nothing reaches them at all.** ``CogOrder[109..227]``, ``Printer[0..4]``,
  ``MonsterAlive[0]``, ``Number2Letter[25]``. These are the ceiling in the small,
  and they are the ones worth a person's time.

So a gap carries the count of its slots the bundle spells, and the distinction
is the count rather than a judgement.
"""

from __future__ import annotations

from collections.abc import Collection, Mapping
from dataclasses import dataclass

from idleonwikibot.core.extract.indexes import Span


@dataclass(frozen=True, slots=True)
class Gap:
    """A stretch inside a container's extent that no run walks."""

    first: int
    last: int
    #: How many of these slots the bundle spells at a literal index somewhere
    #: else. The whole gap means the loops do not walk a region the game reads
    #: slot by slot; none of it means nothing reaches the region at all.
    spelled: int

    @property
    def width(self) -> int:
        return self.last - self.first + 1

    @property
    def unreached(self) -> int:
        """Slots in this gap that nothing in the bundle reaches."""
        return self.width - self.spelled


@dataclass(frozen=True, slots=True)
class Partition:
    """One container's blocks, its gaps, and what a real save holds there."""

    container: str
    #: ``(first, last)`` per block, in order. Never empty: a container is here
    #: because at least one run walks it.
    blocks: tuple[tuple[int, int], ...]
    gaps: tuple[Gap, ...]
    #: How many runs the blocks were derived from, which is what a reader checks
    #: a surprising block count against.
    runs: int
    #: What the newest real save holds in this container, or ``None`` where no
    #: save reaches it. Neither support nor refutation when ``None``.
    held: int | None

    @property
    def top(self) -> int:
        """The highest slot any run reaches."""
        return self.blocks[-1][1]

    @property
    def tiles(self) -> bool:
        """Whether the runs cover ``0`` to :attr:`top` with no hole."""
        return not self.gaps

    @property
    def matches_a_save(self) -> bool:
        """Whether the runs tile the container to exactly a real save's length."""
        return self.tiles and self.held == self.top + 1

    @property
    def widths(self) -> tuple[int, ...]:
        return tuple(last - first + 1 for first, last in self.blocks)

    @property
    def shape(self) -> str:
        """``[0..26] [27..53] …``, as a reader would write the partition out."""
        return " ".join(f"[{first}..{last}]" for first, last in self.blocks)


def partitions(
    runs: Mapping[Span, int],
    spelled: Mapping[str, Collection[int]] | None = None,
    held: Mapping[str, int] | None = None,
) -> dict[str, Partition]:
    """Cut every container its loops walk into blocks, and find the gaps.

    Args:
        runs: Every run and how many sites walk it, from
            :attr:`indexes.Indirect.spans`. How many sites is not read here: a
            block is where the runs meet, and a run one site walks bounds the
            container exactly as firmly as one twenty sites walk.
        spelled: Per container, the slot numbers the bundle names at a literal
            index. Used only to say which kind each gap is; without it every gap
            reports nothing spelled, which understates what is reached.
        held: Per container, how many entries the newest real save holds.
            Optional -- a checkout without the saves still gets the partition
            and loses only the corroboration.

    Returns:
        One :class:`Partition` per container, keyed by container name.
    """
    reached = spelled or {}
    lengths = held or {}
    by_container: dict[str, list[tuple[int, int]]] = {}
    for container, first, last in runs:
        by_container.setdefault(container, []).append((first, last))
    found: dict[str, Partition] = {}
    for container, walked in by_container.items():
        blocks = _blocks(walked)
        found[container] = Partition(
            container=container,
            blocks=blocks,
            gaps=_gaps(blocks, reached.get(container, ())),
            runs=len(walked),
            held=lengths.get(container),
        )
    return found


def _blocks(runs: list[tuple[int, int]]) -> tuple[tuple[int, int], ...]:
    """The stretches of slots the same runs walk, in order.

    Cut at every run's first slot and one past its last: those are exactly the
    points where the set of runs covering a slot changes, so the stretches
    between them are the widest ones a reader can say one thing about.
    """
    cuts = sorted({edge for first, last in runs for edge in (first, last + 1)})
    return tuple(
        (first, following - 1)
        for first, following in zip(cuts, cuts[1:], strict=False)
        if any(start <= first <= end for start, end in runs)
    )


def _gaps(
    blocks: tuple[tuple[int, int], ...], spelled: Collection[int]
) -> tuple[Gap, ...]:
    """Every stretch from slot 0 to the last block that no block covers.

    Counted from 0 rather than from the first block deliberately. A container
    whose runs start at 20 has twenty slots the loops do not reach, and calling
    that "no gap" because the runs are contiguous among themselves would report
    ``FarmUpg`` as tiling a container it walks four fifths of.
    """
    known = set(spelled)
    found: list[Gap] = []
    edge = 0
    for first, last in blocks:
        if first > edge:
            reached = sum(1 for slot in range(edge, first) if slot in known)
            found.append(Gap(edge, first - 1, reached))
        edge = last + 1
    return tuple(found)
