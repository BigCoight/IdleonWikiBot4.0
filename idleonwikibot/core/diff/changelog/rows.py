"""One changed row as a row line: its new fields and its changed values, collapsed where they share a path."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import replace
from typing import Any

from idleonwikibot.core.diff.changelog.common import PATH, VALUE_LIMIT
from idleonwikibot.core.diff.changelog.one_sided import _fields_of, _one_value
from idleonwikibot.core.diff.changelog.pages import FieldLine, RowLine
from idleonwikibot.core.diff.changelog.values import _value_lines
from idleonwikibot.core.diff.changelog.within import (
    _heading_words,
    _Within,
    _worth_printing,
)
from idleonwikibot.core.diff.data import RepoDiff
from idleonwikibot.core.diff.presentation.row_style import RowStyle
from idleonwikibot.core.diff.subjects import UNRESOLVED, Names


def _named_card(key: str, names: Names) -> str:
    """A card's own name, for a row the item table only calls `DONTFILL`.

    Asked only where nothing else named the row, and self-limiting: the resolver
    hands back the id unchanged for anything that is not a card, so a row that
    is not one keeps its key and nothing has been guessed at.
    """
    found = names.card_name(key)
    return "" if found == key else found


def _new_fields(
    body: Any,
    style: RowStyle,
    limit: int | None = VALUE_LIMIT,
    gone: bool = False,
    names: Names = UNRESOLVED,
) -> tuple[list[FieldLine], int]:
    """What a row a patch added or removed actually is, and what was left out.

    **Nothing the headings already say is written again.** Three fields name a
    row rather than describe it, and each is written above it: the one it is
    titled by, the one it is keyed by, and the one it is grouped by --
    `Fudd Hat`, `EquipmentHats141` and the `Premium Helmet` the table is headed
    with. Repeating them underneath is the parent-row fault one level up, and
    none of the three is *hidden*: each is shown, immediately above, so none is
    counted either.

    Only the fields it has a value for. A new card's monster, effect, category
    and order are what a reader came for; its empty slots are the noise that
    made showing them at all look unaffordable -- `AssetRepo` alone brings 319
    new rows of eleven fields to one page.

    A field holding a container carries what is inside it, for the reason
    :func:`_one_sided` gives: a whole row is one side and nothing is the other,
    so there is no comparison to drive the recursion and the value would
    otherwise be a line of JSON.

    Args:
        gone: Whether the row left rather than arrived, which decides the side
            its values are written on. Passed in rather than the caller
            flipping the lines afterwards, because a flip that reads only the
            top line loses everything nested under it.
    """
    if not isinstance(body, dict):
        return [], 0
    here = _Within(style, names=names, heading=_heading_words(body, style))
    heading = {
        style.title_field,
        style.key_field,
        style.kind_field,
        style.qualify_field,
    } - {""}
    shown = [
        key
        for key in sorted(body, key=style.rank)
        if key not in style.hidden
        and key not in heading
        and _worth_printing(body[key])
    ]
    left_out = sum(1 for key in body if key in style.hidden)
    lines: list[FieldLine] = []
    for key in shown:
        if here.lifts(key) and isinstance(body[key], dict):
            # The block is the row. Only a dict has anything to lift, and
            # dropping the label of a field holding one value would lose it.
            lines.extend(_fields_of(body[key], gone, limit, here.held(key)))
            continue
        one = _one_value(style.label(key), body[key], gone, limit, here.held(key))
        if one is not None:
            lines.append(one)
    return lines, left_out + here.hidden


def _joined(parent: str, child: str) -> str:
    """Two labels of a collapsed wrapper, as one.

    A label that repeats its parent is written once -- that is the whole of
    `Drops` -> `Drops`. A position keeps the spacing a list already uses, so a
    collapsed element reads `Grants 1` and not `Grants -> 1` -- and it keeps it
    however many collapses have already run into that child, which is what
    `A 1 -> B` is against `A -> 1 -> B`.
    """
    if child == parent:
        return parent
    if child.partition(PATH)[0].isdigit():
        return f"{parent} {child}"
    return f"{parent}{PATH}{child}"


def _collapsed(lines: Sequence[FieldLine]) -> tuple[FieldLine, ...]:
    """A container holding exactly one thing, written as the thing.

    `Enemy.drops` holds a whole drop table whose own field is also `drops`,
    which unwrapped writes `Drops`, and then `Drops` again underneath it with
    nothing in between.

    Stated here over the **lines** rather than over the models, because by this
    point the wrapper's other fields may have gone for reasons the model cannot
    see: `EnemyTable` has three, and two of them name the row it is already
    filed under. A wrapper is a wrapper once there is one thing left in it.

    The container's own value is the JSON of what is inside it, which is what
    every renderer already refuses to print when there are lines beneath; the
    collapse keeps the child's value and joins the two labels.
    """
    found = []
    for line in lines:
        inside = _collapsed(line.inside)
        # **A named element is not collapsed away.** `Detonation` is a talent
        # and `Drops` is a wrapper, and only the wrapper is in the reader's way:
        # a name is what they navigate by, and it is where a renderer that can
        # draw the thing puts the picture.
        if len(inside) == 1 and not line.named:
            only = inside[0]
            found.append(replace(only, label=_joined(line.label, only.label)))
            continue
        found.append(replace(line, inside=inside))
    return tuple(found)


def _row_lines(
    repo: RepoDiff,
    style: RowStyle,
    limit: int | None = VALUE_LIMIT,
    names: Names = UNRESOLVED,
) -> list[RowLine]:
    """One repository's rows, in the game's order.

    All of them. Trimming to a page limit is the caller's, so that a count taken
    over these -- how many rows differ only in their shape, say -- is a count
    over the patch rather than over the first screenful of it.

    Added, removed and changed rows are interleaved rather than listed in three
    blocks, because the game's order is what a reader is following and three
    passes down the same table is three chances to lose their place.
    """
    added, removed = set(repo.added), set(repo.removed)
    changed = {row.key: row for row in repo.changed}
    found: list[RowLine] = []
    for key in repo.order:
        if key in added:
            kind = "added"
        elif key in removed:
            kind = "removed"
        elif key in changed:
            kind = "changed"
        else:
            continue
        row = changed.get(key)
        body = repo.rows.get(key)
        if row is None:
            # A row that arrived or vanished whole. It has no before-and-after,
            # so what it *is* is the only thing there is to say -- and saying
            # nothing leaves 387 empty rows on a patch this size.
            lines, hidden = _new_fields(
                body, style, limit, gone=kind == "removed", names=names
            )
            shape_only = False
        else:
            shown = [
                change for change in row.fields if change.field not in style.hidden
            ]
            hidden = len(row.fields) - len(shown)
            # Sorted on the field's exported key, which is what the model's
            # declaration order is in. Sorting on the label instead would order
            # the report alphabetically by an English word, which is nobody's
            # layout.
            shown.sort(key=lambda change: style.rank(change.field))
            here = _Within(
                style, names=names, heading=_heading_words(body, style)
            )
            lines = []
            for change in shown:
                made = _value_lines(
                    style.label(change.field),
                    change.before,
                    change.after,
                    limit=limit,
                    within=here.held(change.field),
                )
                if here.lifts(change.field):
                    # The block is the row, so what is inside it belongs at the
                    # row's own level -- the same raising :func:`_inside` does
                    # one level down. Emptying the label instead leaves the
                    # wrapper standing with nothing in it, and an item whose set
                    # changed headed by a blank line.
                    for line in made:
                        lines.extend(line.inside or (line,))
                    continue
                lines.extend(made)
            hidden += here.hidden
            shape_only = bool(shown) and all(change.shape_only for change in shown)
        name = style.name_of(body) or _named_card(key, names)
        found.append(
            RowLine(
                kind=kind,
                title=name if name != key else "",
                key=key,
                fields=_collapsed(lines),
                hidden=hidden,
                shape_only=shape_only,
                group=style.kind_of(body),
            )
        )
    return found
