"""One changed value as field lines: both sides, inside a container, or element by element."""

from __future__ import annotations

import json
from dataclasses import replace
from difflib import SequenceMatcher
from typing import Any

from idleonwikibot.core.diff.changelog.common import (
    ABSENT,
    VALUE_DEPTH,
    VALUE_LIMIT,
    _windowed,
)
from idleonwikibot.core.diff.changelog.one_sided import _one_sided
from idleonwikibot.core.diff.changelog.pages import FieldLine
from idleonwikibot.core.diff.changelog.within import (
    _drawn_as,
    _element_named,
    _Within,
    _worth_printing,
)
from idleonwikibot.core.diff.data import MISSING
from idleonwikibot.core.diff.presentation.words import words
from idleonwikibot.core.diff.subjects import said_of


def _value_lines(
    label: str,
    before: Any,
    after: Any,
    depth: int = 0,
    limit: int | None = VALUE_LIMIT,
    within: _Within | None = None,
) -> list[FieldLine]:
    """One changed field, as the lines it takes to say what changed inside it.

    The difference is looked for *inside* the value -- the field path for an
    object, the index for a list -- and only the leaf that moved is printed. A
    container flattened to one string and cut announces its own change without
    carrying it: a nested object and a long list both print the same prefix on
    both sides.

    Args:
        depth: How many containers have been opened above this one. At
            :data:`VALUE_DEPTH` the value is printed as it stands rather than
            opened further -- see :data:`VALUE_DEPTH`.
        limit: How much of one value is shown, or ``None`` for all of it. A
            renderer whose output a person reads on a screen wants a limit; one
            writing a page wants the value, because an elision on a page is a
            value that looks like a value and is not one.
        within: The style of the model this value belongs to, so that model's
            own ``Meta.hide`` reaches the fields inside it. Absent where nothing
            declares what the value is, and then nothing is hidden.
    """
    here = within or _Within()
    said = _said_pair(label, before, after, here)
    if said is not None:
        return [said]
    if depth < VALUE_DEPTH:
        if isinstance(before, dict) and isinstance(after, dict):
            return _held(label, _inside(before, after, depth, limit, here))
        if isinstance(before, list) and isinstance(after, list):
            return _held(label, _elements(before, after, depth, limit, here))
    was, now = _windowed(before, after, limit)
    return [
        FieldLine(
            label=label,
            before=was,
            after=now,
            inside=_one_sided(label, before, after, limit, here),
        )
    ]


def _said_pair(
    label: str, before: Any, after: Any, within: _Within
) -> FieldLine | None:
    """A value that says itself in one sentence, as that sentence on both sides.

    Where a model has a sentence, comparing two of them is comparing the two
    sentences: ``1100000x Coins (0.5)`` against ``2500000000x Coins (0.5)`` is
    the whole change. Taken apart instead it is four lines each and a report of
    the two that moved, which says the same thing at four times the length and
    without the other two for context.

    Returns None where neither side has a sentence, which is every value whose
    model has not got one.
    """
    model = within.style.model if within.style else None
    was = said_of(model, before, within.names)
    now = said_of(model, after, within.names)
    if was is None and now is None:
        return None
    return FieldLine(
        label=label,
        before=was.said if was else ABSENT,
        after=now.said if now else ABSENT,
        subject=(was, now),
    )


def _held(label: str, inside: list[FieldLine]) -> list[FieldLine]:
    """One field that holds things, as the line the things sit under.

    **A container is a heading, not a path.** A row writes its nested fields
    *under* the field that holds them, whether it arrived whole or changed.
    Written as a path instead -- `Castle Convene -> Active -> Cooldown` -- the
    same data reads two ways depending on which side of the patch it sits on.

    A container has no value of its own to write. Its two sides are whatever is
    inside it, which is what the lines beneath say; every renderer already
    refuses to print a container's own JSON when there are lines under it.
    """
    if not inside:
        return []
    return [FieldLine(label=label, before=ABSENT, after=ABSENT, inside=tuple(inside))]


def _inside(
    before: dict[str, Any],
    after: dict[str, Any],
    depth: int = 0,
    limit: int | None = VALUE_LIMIT,
    within: _Within | None = None,
) -> list[FieldLine]:
    """A nested object, as the fields that moved inside it.

    A field the object's own model hides is skipped and counted here rather
    than further down: the recursion below would otherwise open it and report
    what moved inside a field nobody is being shown.
    """
    here = within or _Within()
    found: list[FieldLine] = []
    for key in sorted(set(before) | set(after)):
        was, now = before.get(key, MISSING), after.get(key, MISSING)
        if was == now and was is not MISSING and now is not MISSING:
            continue
        if here.skip(key):
            continue
        if here.repeats_heading(now) and not _worth_printing(was):
            # The field that named the heading, arriving. A reader has just
            # read it. **Only where nothing was there before**: a value that
            # moved from one name to another is a rename, which is news, and
            # the heading carries only the second half of it.
            continue
        lines = _value_lines(words(key), was, now, depth + 1, limit, here.held(key))
        if here.lifts(key):
            # The block is the row, so what is inside it belongs to this level.
            # A lifted field holding one value has nothing to raise and keeps
            # its own line, which is the only place its label survives.
            for line in lines:
                found.extend(line.inside or (line,))
            continue
        found.extend(lines)
    return found


def _elements(
    before: list[Any],
    after: list[Any],
    depth: int = 0,
    limit: int | None = VALUE_LIMIT,
    within: _Within | None = None,
) -> list[FieldLine]:
    """A list, as the elements that moved.

    Matched with :class:`SequenceMatcher` rather than position for position.
    The game inserts rows mid-array, and that holds one level down: a value
    inserted at the front would otherwise report every element after it as
    changed.

    **Every index that moved is written.** A bulk append is long, and long is
    what it is; replacing its tail with a count leaves a reader knowing that
    something arrived and not what.
    """
    was = [json.dumps(one, ensure_ascii=False, sort_keys=True) for one in before]
    now = [json.dumps(one, ensure_ascii=False, sort_keys=True) for one in after]
    moved: list[tuple[int, Any, Any]] = []
    for tag, i1, i2, j1, j2 in SequenceMatcher(None, was, now, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        for step in range(max(i2 - i1, j2 - j1)):
            here = j1 + step if j1 + step < j2 else i1 + step
            moved.append((
                here,
                before[i1 + step] if i1 + step < i2 else None,
                after[j1 + step] if j1 + step < j2 else None,
            ))
    holds = within or _Within()
    found: list[FieldLine] = []
    for index, old, new in moved:
        # The side that has the element names it: a removal has only the old
        # one. An element nothing names keeps its index, which is then the whole
        # of what is known about where it sat.
        one = new if new is not None else old
        name = _element_named(one, holds)
        lines = _value_lines(
            name or str(index + 1), old, new, depth + 1, limit, holds.headed(one)
        )
        drawn = _drawn_as(name, holds)
        found.extend(
            replace(line, named=bool(name), drawn=drawn) for line in lines
        )
    return found
