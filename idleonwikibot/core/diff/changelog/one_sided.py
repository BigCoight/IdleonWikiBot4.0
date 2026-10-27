"""A value present on one side only, as field lines."""

from __future__ import annotations

from dataclasses import replace
from typing import Any

from idleonwikibot.core.diff.changelog.common import (
    ABSENT,
    INTERNAL_NAME,
    VALUE_LIMIT,
    _scalars,
    _short,
)
from idleonwikibot.core.diff.changelog.pages import FieldLine
from idleonwikibot.core.diff.changelog.within import (
    _drawn_as,
    _element_named,
    _first_only,
    _Within,
    _worth_printing,
)
from idleonwikibot.core.diff.presentation.words import words
from idleonwikibot.core.diff.subjects import said_of


def _one_sided(
    label: str,
    before: Any,
    after: Any,
    limit: int | None = VALUE_LIMIT,
    within: _Within | None = None,
) -> tuple[FieldLine, ...]:
    """A container one side has and the other has not, as what is in it.

    A value a patch added or removed has nothing to compare against, so the
    recursion above stops at it and prints the whole thing -- which as a single
    string is a line of JSON, and cut to a limit is a line of JSON severed
    mid-key. What it *is* is the only thing there is to say about it, which is
    what a row that arrived whole has to say, one level down.

    An **object** opens into its fields; a **list** opens into its elements,
    and an element that is an object into that element's fields. Those are the
    two shapes a one-sided value has -- one `Sources` element arriving inside a
    list both captures have, and the whole `Sources` list arriving at once --
    and the second is the one that reaches a page as JSON when nothing opens it.

    **A container among those fields is opened too**, to whatever depth it goes.
    Stopping short writes a map layer as `{"id": 0, "name": "Drawing", "order":
    2, ...}` and an enemy's drops as a line of JSON carrying a `1e-07` that
    nothing formatted. A value a reader cannot use is not a shorter way of
    saying it.

    Each carries its bare field name, not the path: it is *inside* the line
    above it, which already spells the path out, and a renderer that draws
    both would print `Sources [1]` twice on one line.

    Fields it has no value for are left out, for the reason a new row's are:
    a drop nobody linked to a quest carrying a null `questLink` is not news.
    """
    here = within or _Within()
    if isinstance(before, list) != isinstance(after, list):
        whole = before if isinstance(before, list) else after
        if _scalars(whole):
            # Written as the line's own value by :func:`_numbered`. Opening it
            # here as well would print the same list twice, which is the fault
            # a container line printing its children's JSON already was.
            return ()
        return _one_sided_list(whole, isinstance(before, list), limit, here)
    body = before if isinstance(before, dict) else after
    if not isinstance(body, dict) or isinstance(before, dict) == isinstance(after, dict):
        return ()
    return _fields_of(body, isinstance(before, dict), limit, here)


def _fields_of(
    body: dict[str, Any],
    gone: bool,
    limit: int | None,
    within: _Within | None = None,
) -> tuple[FieldLine, ...]:
    """One object's fields, written on whichever side has it.

    The object is an instance of whatever model ``within`` describes, so it is
    that model's ``Meta.hide`` that decides what a changelog leaves out here --
    not the row's. An item's sources are `Source` rows wherever they are held.
    """
    here = within or _Within()
    found: list[FieldLine] = []
    for key in body:
        value = body[key]
        if (
            key == INTERNAL_NAME
            or not _worth_printing(value)
            or here.skip(key)
            or here.repeats_heading(value)
        ):
            continue
        if here.lifts(key) and isinstance(value, dict):
            # The block is the row, so its fields are the row's fields. Only a
            # dict: a lifted field holding one value has nothing to lift and
            # dropping its label would lose the field.
            found.extend(_fields_of(value, gone, limit, here.held(key)))
            continue
        one = _one_value(
            words(key), _first_only(key, value, here), gone, limit, here.held(key)
        )
        if one is not None and here.style is not None and here.style.by_key:
            # A mapping's key names its entry (`Coral reef.max level`), so the
            # entry is not collapsed into what it holds.
            one = replace(one, named=True)
        if one is not None:
            found.append(one)
    return tuple(found)


def _one_value(
    label: str, value: Any, gone: bool, limit: int | None, within: _Within
) -> FieldLine | None:
    """One value, as its own sentence where its model has one and as its parts
    otherwise, or nothing where it has neither.

    A model that says itself in one sentence is written as that sentence and is
    not opened: a drop taken apart is four lines -- item, chance, quantity,
    kind -- and every one of them is a fragment of the same sentence. What the
    sentence is *about* travels with the line, so a renderer that can draw the
    subject does, and one that cannot writes the sentence and loses nothing.

    **A container that opens into nothing is dropped rather than printed.** Its
    own value is a line of JSON -- that is what a container's value *is* -- and
    it opens into nothing exactly when every field inside it was hidden, which
    the row's count already reports. Writing the JSON instead would put back the
    thing the opening exists to remove.
    """
    said = said_of(within.style.model if within.style else None, value, within.names)
    inside = () if said is not None else _opened(value, gone, limit, within)
    if said is None and not inside and _container(value):
        return None
    shown = said.said if said is not None else _short(value, limit)
    return FieldLine(
        label=label,
        before=shown if gone else ABSENT,
        after=ABSENT if gone else shown,
        inside=inside,
        subject=(said, None) if gone else (None, said),
    )


def _container(value: Any) -> bool:
    """Whether a value has things inside it rather than being one thing.

    A list of scalars is not one: :func:`_numbered` writes it on the line
    itself, so the line has a value of its own and is worth keeping.
    """
    return isinstance(value, dict) or (isinstance(value, list) and not _scalars(value))


def _opened(value: Any, gone: bool, limit: int | None, within: _Within) -> tuple[FieldLine, ...]:
    """One field's value as the things inside it, or nothing where it is one value.

    A dict opens into its fields and a list of objects into its elements. A list
    of scalars opens into nothing, because :func:`_numbered` has already written
    it on the line itself, and opening it as well would print it twice.
    """
    if isinstance(value, dict):
        return _fields_of(value, gone, limit, within)
    if isinstance(value, list) and not _scalars(value):
        return _one_sided_list(value, gone, limit, within)
    return ()


def _one_sided_list(
    elements: list[Any],
    gone: bool,
    limit: int | None,
    within: _Within | None = None,
) -> tuple[FieldLine, ...]:
    """A whole list of **objects** one side has, as one entry per element.

    A list of scalars never reaches here: it is one value, numbered, on the
    line the field already has -- see :func:`_numbered`. What is left is a list
    whose elements have fields of their own, and that is a table.

    **Every element.** A count in place of the tail withholds the values a
    reader came for and does not even buy a shorter page: a remainder of one
    costs the line it saves, and it was the *last* element it withheld.

    A field a changelog leaves out is declared on the model, with the reason
    written beside it and the count said on the page. A blanket cap is neither,
    and this is the difference.
    """
    here = within or _Within()
    named = [(_element_named(one, here), one) for one in elements]
    found = []
    for index, (name, one) in enumerate(named):
        line = _one_value(
            name or str(index + 1), one, gone, limit, here.headed(one)
        )
        if line is not None:
            found.append(
                replace(line, named=bool(name), drawn=_drawn_as(name, here))
            )
    return tuple(found)
