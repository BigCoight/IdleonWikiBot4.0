"""What a declared table's columns are made of: the part, and how it reads a row.

A **part** is one thing a cell draws from a row: it names the value it reads
and the Lua kind in ``Module:GameTable`` that draws it. A column is a part with
a heading. Parts nest: a text's fills, the line under it, a cost's price while
no level is typed, an item's quantity are parts of their own, drawn from the
same row. The kinds themselves are in ``columns.py``.

**What a part reads.** ``field`` names, in this order, a method of the subject
(called with the row: a value worked out in Python) or an attribute of the row
(a model's field). The value is published in the row under that name, so the
data page carries the model's own field names and the Lua reads them back by
the same name. ``value=`` computes one inline instead, published under the
part's ``field`` or, for a column, its id.

**A part never writes wikitext into the data.** It publishes values; the Lua
kind of the same name draws them. A kind's class refuses an option it does not
know rather than publishing one the Lua ignores.

Any option can be read from the row instead of written once: ``Field("cost_unit")``
publishes the row's value and the Lua reads it per row. ``Noted("link")`` reads
it from an argument of the row's note on the notes page instead: the wiki's own
words where the game has none (a coral's name, a link's target).
"""
from __future__ import annotations

import re
import string
from collections.abc import Callable, Iterator, Mapping, Sequence
from dataclasses import dataclass
from enum import Enum
from typing import TYPE_CHECKING, Any, ClassVar, overload

from pydantic import BaseModel

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.curves import PerLevel
from idleonwikibot.models._core.field_reads import is_listing, is_map
from idleonwikibot.models._core.types import GameText, writes_as_integer

if TYPE_CHECKING:
    from idleonwikibot.core.wiki.table import Drawn


class UnknownField(AttributeError):
    """A part names a field neither the subject nor the row has."""


@dataclass(frozen=True, slots=True)
class Field:
    """An option read from each row instead of written once: ``unit=Field("cost_unit")``."""

    name: str


#: The game's line break, and a run of them with the spaces padding it.
BREAK = "@"
BREAKS = re.compile(r"\s*" + re.escape(BREAK) + r"[\s" + re.escape(BREAK) + r"]*")


def with_breaks(text: str) -> str:
    """The game's text with its ``@`` breaks drawn as ``<br>``: a run as one, none at either end."""
    return BREAKS.sub("<br>", text).strip().removeprefix("<br>").removesuffix("<br>")


@overload
def said(value: str) -> str: ...


@overload
def said(value: object) -> Json: ...


def said(value: object) -> Json:
    """A value as a page shows it: the game's underscores made spaces, numbers plain.

    Text keeps everything else the game wrote, its marks and ``@`` breaks
    included; the Lua draws those. A whole float is written as an integer
    (``160.0`` reaches a page as ``160`` otherwise), and a list or a mapping is
    walked.
    """
    if isinstance(value, GameText):
        return value.raw.replace("_", " ")
    if isinstance(value, str):
        return value.replace("_", " ")
    if isinstance(value, bool) or value is None or isinstance(value, int):
        return value
    if isinstance(value, float):
        return int(value) if writes_as_integer(value) else value
    if isinstance(value, PerLevel):
        curve: dict[str, Json] = dict(value.published())
        return curve
    if is_map(value):
        return {str(key): said(one) for key, one in value.items()}
    if is_listing(value):
        return [said(one) for one in value]
    if isinstance(value, Enum):
        held: object = value.value
        return said(held)
    raise TypeError(
        f"{type(value).__name__} cannot be published as it stands; a list of records "
        f"is a List column, and anything else is a value= or a subject method"
    )


def shown_name(text: str) -> str:
    """A name as a table shows it, the rule ``Module:GameTable``'s ``p.name`` draws by.

    The game's own, except one it writes wholly in capitals (``TRUE ZEN``),
    which is written with each word capitalised; a Roman numeral (``III``) stays
    in capitals. A table keyed by its shown name keys its notes and its level
    boxes by this, so the two copies of the rule must agree.
    """
    if re.search(r"[a-z]", text):
        return text

    def word(match: re.Match[str]) -> str:
        found = match.group(0)
        return found.upper() if re.fullmatch(r"[ivx]+", found) else found[0].upper() + found[1:]

    return re.sub(r"[0-9A-Za-z][0-9A-Za-z']*", word, text.lower())


class Part:
    """One thing a cell draws from a row.

    Args:
        head: The column's heading: None for a part inside another and for a
            column sitting under the heading before it, ``""`` for a heading
            left empty. A function of the table's rows where the heading says
            something the data holds (``Required For 10 Shimmers``).
        field: The value read: a method of the subject (called with the row)
            or an attribute of the row. Published under this name.
        id: The column's id, which notes name (``{{TableNote|table|row|<id>=}}``).
            Defaults to ``field``; a converted table keeps its live ids.
        value: A function of the row whose result is published, in place of
            reading ``field``.
        before, after: Text written on either side of the drawn value; a
            ``Field`` where it differs by row (a unit).
        bold, italic, small: Wrap the drawn value, ``before`` and ``after`` included.
        then: Parts drawn straight after this one, where each has a value.
        under: Parts drawn on lines of their own below this one, where each has a value.
        empty: What the cell draws when the value is missing; the kind's own
            (a dash for an amount) when left out.
        role, chip, align: Passed to ``T.draw`` for the column as they are.
        cell: Attributes on each of the column's cells (``style="text-align:center"``); a
            ``Field`` where they differ by row (an anchor).
        noted: A `Noted` argument of the row's note that stands for the value where the note sets it.
        trim: The column left out where no drawn row fills it (an article's call keeping some rows).
        may_be_blank: Why the column may hold nothing in any row on some days: it is kept, and the
            check for empty columns passes it. Never published.
    """

    #: The Lua function in ``Module:GameTable``'s ``KINDS`` that draws this part.
    kind: ClassVar[str] = ""
    #: Every kind, by name.
    kinds: ClassVar[dict[str, type[Part]]] = {}
    #: The options this kind publishes beside the common ones.
    options: ClassVar[tuple[str, ...]] = ()

    def __init_subclass__(cls, **kwargs: Any) -> None:
        super().__init_subclass__(**kwargs)
        if not cls.kind:
            return
        if cls.kind in Part.kinds and Part.kinds[cls.kind] is not cls:
            raise TypeError(f"two column kinds are called {cls.kind!r}")
        Part.kinds[cls.kind] = cls

    def __init__(
        self,
        head: str | Callable[[Sequence[Drawn]], str] | None = None,
        field: str | None = None,
        *,
        id: str | None = None,  # noqa: A002 -- the name T.draw and the notes use
        value: Callable[[Drawn], object] | None = None,
        before: str | Field = "",
        after: str | Field = "",
        bold: bool = False,
        italic: bool = False,
        small: bool = False,
        empty: str | None = None,
        role: str | None = None,
        chip: str | None = None,
        align: str | None = None,
        cell: str | None = None,
        noted: Noted | None = None,
        trim: bool = False,
        may_be_blank: str = "",
        then: Sequence[Part] = (),
        under: Sequence[Part] = (),
        **options: Any,
    ) -> None:
        unknown = set(options) - set(self.options)
        if unknown:
            raise TypeError(f"{type(self).__name__} takes no option {', '.join(sorted(unknown))}")
        if value is not None and not (field or id):
            raise TypeError(f"{type(self).__name__}: a value= needs a field= or id= to be published under")
        self.head = head
        self.field = field or (id if value is not None else None)
        self.id = id or field or (_ident(head) if isinstance(head, str) else None)
        self.then, self.under = list(then), list(under)
        self.value = value
        self.common = {
            "before": before, "after": after, "bold": bold, "italic": italic, "small": small,
            "empty": empty, "role": role, "chip": chip, "align": align, "cell": cell, "noted": noted,
            "trim": trim,
        }
        self.may_be_blank = may_be_blank
        self.settings = options

    def parts(self) -> Iterator[Part]:
        """The parts inside this one, each published from the same row."""
        for one in [*self.settings.values(), self.then, self.under]:
            yield from _parts_in(one)

    def publish(self, read: Reader, row: Drawn, into: dict[str, Json]) -> None:
        """Write the values this part and the parts inside it read, into a row's data."""
        if self.field:
            found = self.value(row) if self.value is not None else read(row, self.field)
            into[self.field] = self.prepare(found)
        self.publish_fields(read, row, into)
        self.publish_nested(read, row, into)

    def publish_nested(self, read: Reader, row: Drawn, into: dict[str, Json]) -> None:
        """Write the values the parts inside this one read from the row (its
        options' parts, ``then`` and ``under``; not a list's entries)."""
        for name, one in [*self.settings.items(), ("then", self.then), ("under", self.under)]:
            if name not in self.nested_rows:
                for part in _parts_in(one):
                    part.publish(read, row, into)

    def publish_fields(self, read: Reader, row: Drawn, into: dict[str, Json],
                       only: tuple[str, ...] | None = None) -> None:
        """Write the options this part reads per row (``Field``), its own only."""
        for name, one in [*self.settings.items(), *self.common.items()]:
            if only is None or name in only:
                for found in fields_in(one):
                    into[found.name] = said(read(row, found.name))

    #: Options whose parts read the elements of a list, not the row (a list's ``each``).
    nested_rows: ClassVar[tuple[str, ...]] = ()

    def prepare(self, value: object) -> Json:
        """The value as the data page carries it."""
        return said(value)

    def declaration(self, read: Reader, rows: Sequence[Drawn]) -> dict[str, object]:
        """The part as the data page declares it, for the Lua kind to read."""
        out: dict[str, object] = {"kind": self.kind}
        if self.head is not None:
            out["head"] = self.head(rows) if callable(self.head) else self.head
        if self.id and (self.head is not None or self.id != self.field):
            out["id"] = self.id
        if self.field:
            out["field"] = self.field
        # An empty cell drawn as nothing is said with empty="".
        out |= {name: _declared(value, read, rows) for name, value in self.common.items()
                if value not in (None, "", False) or (name == "empty" and value == "")}
        for name, one in [*self.settings.items(), ("then", self.then), ("under", self.under)]:
            if one or name in self.settings:
                out[name] = _declared(one, read, rows)
        return out


def _ident(head: str) -> str | None:
    """A column id from its heading: ``Level Requirement`` -> ``level_requirement``."""
    found = re.sub(r"[^0-9a-z]+", "_", head.lower()).strip("_")
    return found or None


#: A reader of a row's fields: a subject method or the row's own attribute.
@dataclass(frozen=True, slots=True)
class Noted:
    """An option, or a part's value (``noted=``), read from an argument of the row's
    note: ``Noted("coralName")``. ``table`` and ``key`` read another table's note,
    keyed by a field of the row (``Noted("name", table="bonuses", key="bonus")``);
    ``format`` writes the argument into words, ``{}`` standing for it
    (``"{} Spice.png"``); ``page`` reads another subject's notes page, written
    with ``template`` where it is a note template laid out as TableNote is
    (``SailingNote``); ``row`` names the note's row outright (``after``);
    ``args`` are further arguments for a note that is a template call
    (``"|32|Cooking#Meals"`` sizes a meal's ``{{Icons}}`` and links it)."""

    arg: str
    table: str | None = None
    key: str | None = None
    format: str | None = None
    page: str | None = None
    template: str | None = None
    row: str | None = None
    args: str | None = None


#: How a part reads a row's field: the subject's method of that name, else the row's own.
type Reader = Callable[[Drawn, str], object]


def fields_in(one: object) -> Iterator[Field]:
    """The options read per row anywhere in an option's value, a part's own excluded."""
    if isinstance(one, Field):
        yield one
    elif isinstance(one, Noted):
        if one.key:
            yield Field(one.key)
    elif is_map(one):
        for each in one.values():
            yield from fields_in(each)
    elif is_listing(one):
        for each in one:
            yield from fields_in(each)


def _parts_in(one: object) -> Iterator[Part]:
    if isinstance(one, Part):
        yield one
    elif is_map(one):
        for each in one.values():
            yield from _parts_in(each)
    elif is_listing(one):
        for each in one:
            yield from _parts_in(each)


def _declared(one: object, read: Reader, rows: Sequence[Drawn]) -> object:
    if isinstance(one, Part):
        return one.declaration(read, rows)
    if isinstance(one, Field):
        return {"field": one.name}
    if isinstance(one, Noted):
        return {"note": one.arg} | {name: getattr(one, name) for name in ("table", "key", "format", "page", "template", "row",
                                                                   "args")
                                     if getattr(one, name)}
    if is_map(one):
        return {str(key): _declared(each, read, rows) for key, each in one.items()}
    if is_listing(one):
        return [_declared(each, read, rows) for each in one]
    return one


class RowFields(dict[str, Json]):
    """The row's fields for a file-name rule, read on demand."""

    def __init__(self, read: Reader, row: Drawn) -> None:
        super().__init__()
        self.read, self.row = read, row

    def __missing__(self, key: str) -> Json:
        return said(self.read(self.row, key))


def named_in(formats: Sequence[str]) -> Iterator[str]:
    """The fields a format string names: ``"{class}"`` -> ``class``."""
    for one in formats:
        for _text, name, _spec, _conversion in string.Formatter().parse(one):
            if name:
                yield name


def entries_of(value: object, field: str) -> list[object]:
    """A field's entries as a part walks them: a list or tuple, or nothing for an empty or missing one.

    Raises:
        TypeError: For a value that holds no entries.
    """
    if not value:
        return []
    if is_listing(value):
        return [*value]
    raise TypeError(f"{field} holds {type(value).__name__}, not a list of entries")


def records_of(value: object, field: str) -> list[Drawn]:
    """A field's entries that are records, each drawn as a row of its own (:func:`entries_of`).

    Raises:
        TypeError: For an entry that is neither a model nor a map.
    """
    found: list[Drawn] = []
    for one in entries_of(value, field):
        if not isinstance(one, (BaseModel, Mapping)):
            raise TypeError(f"{field} holds a {type(one).__name__} entry, not a record")
        found.append(one)
    return found


def entry_reader(entry: object, name: str) -> object:
    if isinstance(entry, Mapping):
        return entry[name]
    return getattr(entry, name)
