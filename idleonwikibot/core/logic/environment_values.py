"""The values a rule meets in its environment: a save slot not yet read, and the build's sections."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass

from idleonwikibot.core.extract.evaluated import Evaluated, HostValue

#: A slot path: the literal indices after the attribute, outermost first.
Path = tuple[int | str, ...]

#: A value a rule reads or works out: what JSON holds, a save slot not yet read, or a block's answer.
type GameValue = Evaluated


@dataclass(frozen=True, slots=True)
class Fresh(HostValue):
    """A save attribute, or a slot path into one, not yet read: the profile answers it where it ends."""

    attribute: str
    path: Path = ()

    def at(self, key: GameValue) -> Fresh:
        step = int(key) if isinstance(key, int | float) and float(key).is_integer() else str(key)
        return Fresh(self.attribute, (*self.path, step))


def entry_of(held: Mapping[str, GameValue] | Mapping[int, GameValue], step: int | str) -> GameValue:
    """A save map's entry ``step``, keyed as text or as a number; 0 where it holds none."""
    for key, value in held.items():
        if str(key) == str(step):
            return value
    return 0


def entries_set(slots: Mapping[tuple[str, Path], GameValue], slot: Fresh) -> int:
    """The entries the save list ``slot`` holds at least: up to the last one ``slots`` sets in it."""
    depth = len(slot.path)
    steps = [path[depth] for attribute, path in slots
             if attribute == slot.attribute and len(path) > depth and path[:depth] == slot.path]
    return max((one + 1 for one in steps if isinstance(one, int)), default=0)


class Sections(dict[str, GameValue]):
    """The build's sections as ``CustomLists.h`` holds them, each read when a rule first reads it."""

    def __init__(self, section: Callable[[str], GameValue]) -> None:
        super().__init__()
        self._section = section

    def __missing__(self, name: str) -> GameValue:
        value = self._section(name)
        self[name] = value
        return value

    def __contains__(self, name: object) -> bool:
        return True
