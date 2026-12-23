"""What a trial account holds: what is set, what was taken for granted, and the slots nothing filled."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from idleonwikibot.core.extract.evaluated import HostValue
from idleonwikibot.core.logic.environment_values import Fresh, GameValue, Path

#: What a rule reads a map's entries through, a step of the code and not of the name.
ENTRIES = "h"
#: The name of a map a rule made and has not stored.
LOCAL = "map"


class Engine(HostValue):
    """The game's engine kept in a local (``t = a.engine``): its attributes are read and set through it."""


@dataclass(frozen=True, slots=True)
class GivenCall:
    """A call a trial answers itself: the block, its leading arguments (None for any), and the answer."""

    block: str
    arguments: tuple[int | float | str | None, ...]
    answer: float

    def answers(self, block: str, arguments: Sequence[GameValue]) -> bool:
        """Whether this is that call: an argument the call leaves out is no match."""
        return block == self.block and len(arguments) >= len(self.arguments) and all(
            mine is None or mine == given for mine, given in zip(self.arguments, arguments, strict=False))


@dataclass(slots=True)
class Trial:
    """What a trial takes for granted, filled as its rules run."""

    #: What a term nothing answers reads.
    rest: float = 0
    #: Where in its range a random draw falls, 0 to 1.
    draw: float = 0
    #: The calls answered as the trial sets them, whatever their rule gives.
    calls: tuple[GivenCall, ...] = ()
    #: The terms taken at :attr:`rest`, and the draws made, in the order read.
    assumed: dict[str, None] = field(default_factory=dict[str, None])
    #: The fresh account's values this run read, by term.
    profile: dict[str, tuple[bool, GameValue]] = field(default_factory=dict[str, tuple[bool, GameValue]])
    #: How many rules this run has called.
    called: int = 0
    #: The slots read that nothing sets, by attribute and path.
    read: set[tuple[str, Path]] = field(default_factory=set[tuple[str, Path]])
    #: The unfilled slots the run's rules wrote into, by attribute and path.
    written: dict[tuple[str, Path], GameValue] = field(default_factory=dict[tuple[str, Path], GameValue])


def written_slot(attribute: str, path: Path) -> str:
    """A slot as a trial names it: ``Sailing[3][36]``, ``DNSM.AlchBubbles.Y12``."""
    return attribute + "".join(f"[{step}]" if isinstance(step, int) else f".{step}" for step in path)


@dataclass(frozen=True, slots=True)
class Unfilled(Fresh):
    """An entry of a map the game fills as it plays, or an actor's field, that nothing here filled."""

    def at(self, key: GameValue) -> Unfilled:
        if key == ENTRIES:
            return self
        step = int(key) if isinstance(key, int | float) and float(key).is_integer() else str(key)
        return Unfilled(self.attribute, (*self.path, step))


class UnfilledNumber(float):
    """What an unwritten slot reads, a number that still knows its slot: a rule keeps a map in a local and
    reads into it later (``t = DNSM.h.AlchBubbles``, then ``t.h.Y12``)."""

    slot: Unfilled

    @classmethod
    def of(cls, value: float, slot: Unfilled) -> UnfilledNumber:
        made = cls(value)
        made.slot = slot
        return made


class FilledMap(dict[str, GameValue]):
    """The entries of a map a rule makes or the game recomputes, with where it is held."""

    def __init__(self, at: Unfilled) -> None:
        super().__init__()
        self.at = at
