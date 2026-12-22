"""A changed list's elements paired by what each is, not by where it sits.

An element is paired with the one of the same identity (the item it names, else its name): a reward that
changed is one line, two different rewards are one lost and one gained, and an element that only moved
places is no line. Elements with no identity pair by position within their run.
"""

from __future__ import annotations

import json
from collections.abc import Callable, Sequence
from difflib import SequenceMatcher

from idleonwikibot.core.extract.game_values import Json

#: One replaced run of a list: its old and its new index range.
type Run = tuple[range, range]
#: An element that moved: where it is, and what it was and is; ``None`` for a side without it.
type Moved = tuple[int, Json | None, Json | None]


def _runs(before: Sequence[Json], after: Sequence[Json]) -> list[Run]:
    was, now = ([json.dumps(one, ensure_ascii=False, sort_keys=True) for one in side] for side in (before, after))
    return [(range(i1, i2), range(j1, j2)) for tag, i1, i2, j1, j2
            in SequenceMatcher(None, was, now, autojunk=False).get_opcodes() if tag != "equal"]


def paired(before: Sequence[Json], after: Sequence[Json], named: Callable[[Json], str]) -> list[Moved]:
    """A list's elements that changed, came or left, in the order they sit.

    Matched with :class:`SequenceMatcher` first, since the game inserts rows mid-array.

    Args:
        named: An element's name, ``""`` where nothing names it.
    """

    def identity(one: Json) -> str:
        item = one.get("item") if isinstance(one, dict) else None
        return f"item {item}" if isinstance(item, str) and item else named(one)

    runs = _runs(before, after)
    olds = {at: identity(before[at]) for old, _ in runs for at in old}
    news = {at: identity(after[at]) for _, new in runs for at in new}
    pairs: list[tuple[int, int]] = []
    for at, mine in list(olds.items()):
        there = next((one for one, name in news.items() if mine and name == mine), None)
        if there is not None:
            pairs.append((at, there))
            del olds[at], news[there]
    for old, new in runs:
        unnamed = [at for at in old if olds.get(at) == ""]
        for at, there in zip(unnamed, [at for at in new if news.get(at) == ""], strict=False):
            pairs.append((at, there))
            del olds[at], news[there]
    moved: list[Moved] = [(there, before[at], after[there]) for at, there in pairs if before[at] != after[there]]
    moved += [(at, before[at], None) for at in olds]
    moved += [(at, None, after[at]) for at in news]
    order = sorted(range(len(moved)), key=[at for at, _, _ in moved].__getitem__)
    return [moved[one] for one in order]
