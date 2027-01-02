"""A row's lists and repeated fields as a reader follows them: an element goes by its name, a list of plain values is one line, and a value is said once.

A list position is never a name: an element with a name of its own is headed by it, and plain values (items, texts)
are drawn together, before and after. A number keeps its place, as an ordinal, since the place says which it is.

A field worked out from another of the same row (``Meta.follows``) is left out where the other says the same change;
one that differs is drawn.
"""

from __future__ import annotations

import re
from collections import Counter
from collections.abc import Iterator, Mapping
from dataclasses import dataclass

from idleonwikibot.core.diff.presentation.row_style import RowStyle
from idleonwikibot.core.diff.presentation.words import words
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki import template
from idleonwikibot.core.wiki.changelog_page.cells import LISTED, newest_names
from idleonwikibot.core.wiki.changelog_page.fills import filled
from idleonwikibot.core.wiki.history.shapes import Entry, objects, text
from idleonwikibot.core.wiki.part import with_breaks
from idleonwikibot.core.wiki.words import ordinal

_PLACED = re.compile(r"(?:(?P<list>.+) )?(?P<place>\d+)")
_NUMBERS = re.compile(r"[-\d.,]+|\{\{(?:Numdisplay|Chancedisplay)\|[^{}]*\}\}")
_NUMDISPLAY, _PLAIN = re.compile(r"\{\{Numdisplay\|([^{}]*)\}\}"), re.compile(r"-?\d+(?:\.\d+)?")
#: The fields saying how an element's bonus grows.
_CURVE = re.compile(r"(?i)(?:curve|^scaling)$")
_BOTH = ("before", "after")
#: The label of an element's own words: a line of dialogue is its text.
WORDS = "Text"


@dataclass(frozen=True)
class _Level:
    """One model's fields on both sides of a change, by the labels they are drawn under."""

    style: RowStyle
    old: Json
    new: Json
    rename: Mapping[str, str]

    def fields(self) -> dict[str, tuple[_Level, str]]:
        """Each label to the model that holds the field and its key; a lifted model's fields are the holder's."""
        found: dict[str, tuple[_Level, str]] = {}
        for key, below in self.style.nested.items():
            if key in self.style.lifted:
                found |= self.under(key, below).fields()
        for key in self.style.order:
            label = self.style.labels.get(key, key)
            found[self.rename.get(label, label)] = (self, key)
        return found

    def under(self, key: str, below: RowStyle) -> _Level:
        return _Level(below, _held(self.old, key), _held(self.new, key), self.rename)


def _labelled(field: Entry, known: Mapping[str, tuple[_Level, str]]) -> Entry:
    """A list element's field by its model's label, where the comparison wrote its key's words."""
    label = text(field, "label")
    if label in known:
        return field
    said = next((one for one, (_, key) in known.items() if words(key) == label), label)
    return {**field, "label": said}


def _held(value: Json, key: str) -> Json:
    return value.get(key) if isinstance(value, dict) else None


def _at(value: Json, place: int) -> Json:
    return value[place - 1] if isinstance(value, list) and 0 < place <= len(value) else None


def _leaves(field: Entry) -> Iterator[tuple[str, str]]:
    """The before and the after of each line a field draws, at every depth."""
    if "inside" in field:
        for one in objects(field["inside"]):
            yield from _leaves(one)
    else:
        yield text(field, "before"), text(field, "after")


def _numbers(value: str) -> frozenset[float]:
    """Every number of a list of them (``1) 100 · 2) 50000``), or of one drawn value; none where it holds words."""
    parts = [_NUMDISPLAY.sub(r"\1", part.partition(") ")[2] or part) for part in value.split(LISTED)]
    return frozenset(map(float, parts)) if all(_PLAIN.fullmatch(part) for part in parts) else frozenset()


def without_said(field: Entry, said: set[tuple[str, str]]) -> Entry | None:
    """The field without the lines already ``said``, or ``None`` where none is left. A new row's list of numbers is
    said where each of them is."""
    if "inside" not in field:
        before, after = text(field, "before"), text(field, "after")
        listed = _numbers(after) if not before else frozenset[float]()
        each = {number for was, now in said if not was for number in _numbers(now)}
        return None if (before, after) in said or (listed and listed <= each) else field
    inside = [left for one in objects(field["inside"]) if (left := without_said(one, said)) is not None]
    return {**field, "inside": list(inside)} if inside else None


def _said_once(fields: list[Entry], level: _Level, known: Mapping[str, tuple[_Level, str]]) -> list[Entry]:
    """The fields without those that follow another one's change (``Meta.follows``)."""
    where = [_model_fields(known.get(label := text(one, "label")) or known.get(_list_of(label)), level) for one in fields]
    follows = {name: others for at in (level, *(one for one, _ in known.values()))
               if at.style.model is not None for name, others in at.style.model.meta_options.follows.items()}
    kept: list[Entry] = []
    for one, names in zip(fields, where, strict=True):
        sources = {source for name in names for source in follows.get(name, ())}
        said = {line for other, its in zip(fields, where, strict=True)
                if other is not one and sources & its for line in _leaves(other)}
        if (left := without_said(one, said)) is not None:
            kept.append(left)
    return kept


def _model_fields(at: tuple[_Level, str] | None, level: _Level) -> set[str]:
    """What a drawn field is called on its model, and the row's field that holds the model where that one is lifted."""
    if at is None:
        return set()
    holder, key = at
    names = {_field_name(holder.style, key)}
    if holder is not level:
        names |= {_field_name(level.style, one) for one in level.style.lifted if level.style.nested.get(one) is holder.style}
    return names


def _field_name(style: RowStyle, key: str) -> str:
    fields = {} if style.model is None else dict(zip(style.order, style.model.model_fields, strict=False))
    return fields.get(key, key)


def _list_of(label: str) -> str:
    """The list a placed label is an element of: ``Bonuses 4`` gives ``Bonuses``."""
    return label.rpartition(" ")[0] if _PLACED.fullmatch(label) else ""


def _called(style: RowStyle, element: Json) -> str:
    """What an element is called: its title, its ``name``, or the words its list tells it apart by; else its tier,
    or the item it is of."""
    if not isinstance(element, dict):
        return ""
    own = style.name_of(element) or text(element, "name") or (key if " " in (key := text(element, style.key_field)) else "")
    if own:
        return own
    if isinstance(tier := element.get("tier"), int):
        return f"Tier {tier}"
    item = text(element, "item")
    return text(element, "itemName") or text(element, "category") or newest_names("ItemRepo").get(item, "")


def _name(style: RowStyle, element: Json, among: Json) -> str:
    """An element's own name, or ``""`` where it has none or another of its list shares it."""
    names = Counter(_called(style, one) for one in among) if isinstance(among, list) else Counter[str]()
    name = _called(style, element)
    return with_breaks(filled(name, element)) if name and names[name] <= 1 else ""


def _tier_line(name: str) -> str:
    """The line a tier's own number is drawn as, which its heading says: ``Tier {{Numdisplay|1}}``."""
    return template.inline("Numdisplay", name.removeprefix("Tier ")).join(("Tier ", "")) if name.startswith("Tier ") else ""


def _element(field: Entry, place: int, key: str, level: _Level) -> Entry:
    """A list's element by its name, its own fields tidied."""
    below = level.style.nested.get(key)
    if below is None or "inside" not in field:
        return field
    old, new = _held(level.old, key), _held(level.new, key)
    was, now = _at(old, place), _at(new, place)
    name = _name(below, now, new) if now is not None else _name(below, was, old)
    # A new element's name is its text with the curve in place: the curve's own fields would only repeat it.
    curved = "{" in name and (was is None or now is None)
    inside = [one for one in tidied(objects(field["inside"]), below, was, now, level.rename)
              if not (curved and _CURVE.search(text(one, "label")))
              if not name or f"{text(one, 'label')} {text(one, 'after') or text(one, 'before')}" != _tier_line(name)
              and [said for said in _leaves(one) if any(said)] not in ([("", name)], [(name, "")])]
    if not name and len(inside) == 1 and text(inside[0], "label") == WORDS and "inside" not in inside[0]:
        return {**inside[0], "label": text(field, "label")}
    return {**field, "label": name or text(field, "label"), "inside": list(inside)}


def _together(label: str, elements: list[Entry], most: int) -> list[Entry]:
    """A list's plain values as one line; its numbers each by its place, unless a side holds none.

    Args:
        most: How many elements the longer side's list holds: a list of one has no places.
    """
    sides = {side: [said for one in elements if (said := text(one, side))] for side in _BOTH}
    numbers = all(_NUMBERS.fullmatch(said) for held in sides.values() for said in held)
    if numbers and all(sides.values()) and most > 1:
        return [{**one, "label": f"{label}, {ordinal(int(found['place']))}"} if (found := _PLACED.fullmatch(text(one, "label"))) else one
                for one in elements]
    return [{"label": label, **{side: (" · " if numbers else "<br>").join(held) for side, held in sides.items() if held}}]


def _listed(label: str, elements: list[Entry], key: str, level: _Level) -> list[Entry]:
    """A list's changed elements: the named ones and those with fields each under a heading, the plain ones as one line."""
    if elements and not any(_PLACED.fullmatch(text(one, "label")) for one in elements):
        # A list of one is drawn without its place.
        return [_element({"label": label, "inside": list(elements)}, 1, key, level)]
    held = [_element(one, int(found["place"]), key, level) if (found := _PLACED.fullmatch(text(one, "label"))) else one for one in elements]
    most = max(len(side) if isinstance(side := _held(one, key), list) else 0 for one in (level.old, level.new))
    plain = [one for one in held if "inside" not in one and _PLACED.fullmatch(text(one, "label"))]
    others = [one for one in held if one not in plain]
    return [*(_together(label, plain, most) if plain else []), *others]


def _holding(field: Entry, inside: list[Entry]) -> Entry:
    return {**field, "inside": list(inside)}


def _table(label: str, inside: list[Entry], level: _Level) -> list[Entry]:
    """A held model's fields. One that is only a list draws the list's elements by their bare places."""
    placed = [one for one in inside if text(one, "label").isdigit()]
    fields = tidied([one for one in inside if one not in placed], level.style, level.old, level.new, level.rename)
    lists = [key for key in level.style.order if any(isinstance(_held(side, key), list) for side in (level.old, level.new))]
    return [*fields, *(_listed(label, placed, lists[0], level) if placed and lists else placed)]


def tidied(fields: list[Entry], style: RowStyle, old: Json, new: Json, rename: Mapping[str, str]) -> list[Entry]:
    """A row's drawn fields with its lists' elements named and each change said once.

    Args:
        old: The row as the older build had it, by the exported keys; ``None`` for a new row.
        new: The row as the newer build has it; ``None`` for a removed one.
        rename: The labels the system draws in place of the model's own.
    """
    level = _Level(style, old, new, rename)
    known = level.fields()
    out: list[Entry] = []
    runs: dict[str, list[Entry]] = {}
    for one in _said_once([_labelled(one, known) for one in fields], level, known):
        label = text(one, "label")
        if label not in known and (lone := _list_of(label)) in known:
            runs.setdefault(lone, []).append(one)
            if len(runs[lone]) == 1:
                out.append({"label": lone})
            continue
        if label not in known or "inside" not in one:
            out.append(one)
            continue
        at, key = known[label]
        inside = objects(one["inside"])
        if any(isinstance(_held(side, key), list) for side in (at.old, at.new)):
            listed = _listed(label, inside, key, at)
            out += listed if len(listed) == 1 else [_holding(one, listed)]
        elif (below := at.style.nested.get(key)) is not None and not below.by_key:
            held = _table(label, inside, at.under(key, below))
            out += held if [text(two, "label") for two in held] == [label] else [_holding(one, held)]
        else:
            out.append(one)
    return [drawn for one in out for drawn in (_listed(text(one, "label"), runs[text(one, "label")], known[text(one, "label")][1], known[text(one, "label")][0])
                                               if one.keys() == {"label"} else [one])]
