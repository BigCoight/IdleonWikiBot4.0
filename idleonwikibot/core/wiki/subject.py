"""A wiki subject declared in Python: its tables, published as one data page.

A subject is a class: each `Table` (or `Board`) it holds is a table the wiki
draws, declared by the repository its rows come from, the field that keys a
row, and its columns (``columns.py``). Publishing the subject writes
``Module:<Name>/data.json`` with an ``_tables`` block: each table's caption,
columns and rows, which ``Module:GameTable``'s ``p.table`` draws for
``{{#invoke:GameTable|table|<Name>|<table>}}``. A plain table needs no Lua.

**A subject is discovered**, as a repository is: a `Subject` subclass in a
module under the subjects package is published; nothing is registered by hand.

**A field is a method or the row's own.** A column's ``field`` names a method of
the subject, called with the row, before it names the row's attribute: a value
worked out in Python (a cost formula, a duration) is a method, and the data
page carries its result under the method's name. A method sees the whole build
through ``self.source``.

**A row's values are published, never wikitext.** The data page is read by the
Lua kinds of the same names; the subject decides what each value is, the Lua
how it looks.

**A value repeated on rows is published once.** A field the same on every row
of a table goes under ``constant``, one the same on every row a call draws
together (the rows sharing the table's filter values) under ``shared``, and a
list entry that is one value is written as that value; Module:GameTable fills
them back in, and `expanded` reads a declared table's rows as it does.

**Rows sit beside their declaration.** ``_tables.<table>.rows`` cannot clash
with a key an unconverted module still reads from the same page, so a subject's
keys a module of its own still reads (``module_keys``) stay published beside
them: while its articles move to the generic call, or for good where the
module draws what no declaration can say (``Module:Stamps`` reads the item
sources while the page renders).
"""

from __future__ import annotations

import functools
import importlib
import json
import pkgutil
import re
from collections.abc import Callable, Iterable, Mapping
from types import ModuleType
from typing import ClassVar, Protocol, runtime_checkable

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.blocks import (
    Keyed,
    Values,
    rows_from,
    values_tables,
    with_values,
)
from idleonwikibot.core.wiki.curves import PerLevel
from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.fact_missing import FactMissing, needs
from idleonwikibot.core.wiki.listed import Listed
from idleonwikibot.core.wiki.part import (
    UnknownField,
)
from idleonwikibot.core.wiki.row import Derives, Shown, published
from idleonwikibot.core.wiki.sampled import Sampled
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject_checks import _Checks
from idleonwikibot.core.wiki.subject_values import (
    expanded,
)
from idleonwikibot.core.wiki.table import (
    AtLevel,
    Board,
    Declared,
    Drawn,
    Group,
    Highlight,
    LevelBox,
    Notes,
    PageInput,
    PageRow,
    RowSource,
    Sections,
    Table,
    Tabs,
)
from idleonwikibot.core.wiki.upgrade_caps import cap_column
from idleonwikibot.models._core.field_reads import is_class, is_model, own_attributes
from idleonwikibot.models._core.types import ItemId
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.places import Place


class Subject(_Checks):
    """A wiki subject: its declared tables, published to ``Module:<name>/data.json``.

    Attributes a subclass may set:
        name: The wiki's name for it, the module's (``ZenithMarket``); the class name by default.
        notes: Its notes page; ``Data:<Name, spaced> Notes`` by default.
        on_request: Built only when a run names its page (``--only``): a page
            read from builds a checkout may not hold.
        place: Where its page is filed: a system of ``places.toml``, or
            ``Place(ALL_SYSTEMS)`` for a page about many. A test checks the page
            reads a repository of that system.
    """

    name: ClassVar[str] = ""
    notes: ClassVar[str] = ""
    on_request: ClassVar[bool] = False
    place: ClassVar[Place | None] = None
    #: The module function building the whole page's payload, for a subject whose
    #: tables read slices of one payload (:attr:`_built`).
    built_by: ClassVar[Callable[[Source, str], dict[str, Json]] | None] = None

    def __init__(self, source: Source, version: str) -> None:
        self.source = source
        self.version = version


    @functools.cached_property
    def _built(self) -> dict[str, Json]:
        """What :attr:`built_by` makes of this build, without its ``_generated`` stamp; built once."""
        built_by = type(self).built_by
        if built_by is None:
            raise TypeError(f"{type(self).__name__} reads _built and names no built_by")
        found = built_by(self.source, self.version)
        found.pop("_generated", None)
        return found
    @classmethod
    def wiki_name(cls) -> str:
        return cls.name or cls.__name__

    @classmethod
    def notes_page(cls) -> str:
        if cls.notes:
            return cls.notes
        return "Data:" + re.sub(r"(?<=[a-z])(?=[A-Z])", " ", cls.wiki_name()) + " Notes"

    @classmethod
    def title(cls) -> str:
        return f"Module:{cls.wiki_name()}/data.json"

    def call_for(self, function: str, args: str, page: str | None = None) -> tuple[str, str]:
        """The declared table, and its arguments, an article's call of the old
        module's ``function`` with ``args`` (``|group=talents``) on ``page`` becomes.
        Most keep both; a subject whose module drew several tables through one
        function says which here, from the build where it must (a column's place),
        and from the page where the old module read its title."""
        return function, args

    @classmethod
    def tables(cls) -> dict[str, Declared]:
        """Every table and board the subject declares, in the order written."""
        found: dict[str, Declared] = {}
        for klass in reversed(cls.__mro__):
            for name, value in own_attributes(klass).items():
                if isinstance(value, (Table, Board)):
                    found[name] = value
        return found

    @classmethod
    def blocks(cls) -> dict[str, Keyed | Listed]:
        """Every keyed map and top-level list the subject declares, in the order written."""
        return {name: value for klass in reversed(cls.__mro__) for name, value in own_attributes(klass).items()
                if isinstance(value, (Keyed, Listed))}

    @classmethod
    def page_values(cls) -> dict[str, Values]:
        """Every block of page values the subject declares, in the order written."""
        return {name: value for klass in reversed(cls.__mro__) for name, value in own_attributes(klass).items()
                if isinstance(value, Values)}

    def module_keys(self) -> dict[str, Json]:
        """Keys a module of the subject's own reads from the same page; none by default."""
        return {}

    def payload(self) -> dict[str, Json]:
        """The data page's content."""
        generated: dict[str, Json] = {"by": "IdleonWikiBot", "from": self.version, "notice": NOTICE}
        out: dict[str, Json] = {"_generated": generated}
        for name, block in self.blocks().items():
            if isinstance(block, Listed):
                rows = block.published(self.source)
                out[block.under or name] = rows
                generated |= block.counted(self.source, rows)
            else:
                out[block.under or name] = block.published(self.source)
        out |= self.module_keys()
        declared: dict[str, Json] = {name: self.declare(name, table) for name, table in self.tables().items()}
        for name, entry in values_tables(self.source, self.page_values()).items():
            declared[name] = with_values(declared[name], entry, name) if name in declared else entry
        if declared:
            out["_tables"] = declared
        return out

    def page(self) -> DataPage:
        return DataPage(
            title=self.title(),
            text=json.dumps(self.payload(), ensure_ascii=False, indent=1, default=_typed) + "\n",
            content_model=JSON_MODEL,
            filename=f"{self.wiki_name()}-data.json",
        )

    def read(self, row: Drawn, name: str) -> object:
        """A field of a row: this subject's method of that name, else the row's own, its derived values included;
        an item's id (`ItemId`) as the item's name on the wiki; a `Shown` row's source row's field where the
        display row has none of that name.

        Raises:
            UnknownField: Naming the field, when neither has it. A column that
                reads nothing is a mistake in the declaration, never a blank cell.
        """
        declared: object = getattr(type(self), name, None)
        if callable(declared) and name not in own_attributes(Subject):
            method: object = getattr(self, name)
            if isinstance(method, RowMethod):
                return method(row)
        if isinstance(row, Mapping):
            if name in row:
                return row[name]
        elif hasattr(row, name):
            found: object = getattr(row, name)
            return self.source.item_name(found) if isinstance(found, ItemId) else found
        elif isinstance(row, Derives) and name in (derived := row.derived()):
            return derived[name]
        if isinstance(row, Shown) and (held := row.source_row()) is not None:
            # A display row's column reads its source row's field where it declares none of that name.
            return self.read(held, name)
        raise UnknownField(f"{type(self).__name__}: no method or row field {name!r} ({type(row).__name__})")

    def rows_of(self, table: Declared) -> list[Drawn]:
        """A table's rows: its method's, or its repository's, one per key in the repository's order.

        **Keyed, not the ordered list.** A repository's ``as_list`` keeps every
        row the game ships, placeholders included (Research's observations hold
        37 unnamed ``Name`` slots under one key); a table keys its rows, and two
        rows under one key would share a level box and a note.
        """
        if isinstance(table.rows, str):
            return self._method_rows(table.rows)
        source = table.rows
        if isinstance(table, Table) and table.declared_rows() or isinstance(source, Sampled):
            return self.declared_rows(table, source)
        rows = [one for _key, one in self.source.repo(_repository(source)).items()]
        if isinstance(table, Table) and table.row is not None:
            # A column table's columns read the row's own fields; a data-only table's rows are published.
            made = [table.row.of(one, self.source) for one in rows]
            return [*made] if table.columns else [one.published(self.source.item_name) for one in made]
        return [*rows]

    def _data_row(self, table: Table[PageRow], row: Drawn, position: int) -> dict[str, Json]:
        """A data-only table's row, with its ``capNote`` (:func:`core.wiki.upgrade_caps.cap_column`) where the table
        names its rows' repository in ``caps``."""
        out: dict[str, Json] = super()._data_row(table, row, position)
        return out if table.caps is None else {**out, **cap_column(self.source, table.caps[0], self.read(row, table.caps[1]))}

    def _method_rows(self, name: str) -> list[Drawn]:
        """The rows the subject's method of that name makes: models, or records of its own."""
        made: Iterable[object] = getattr(self, name)()
        return [_drawn(one, name) for one in made]

    def declared_rows(self, table: Declared, source: type[RowSource[PageRow]] | Sampled) -> list[Drawn]:
        """A declared source's rows (:func:`core.wiki.blocks.rows_from`): published as they stand for a
        data-only table, through a `Shown` row where one is named; a column table's rows as models."""
        if not isinstance(table, Table):
            return [*rows_from(self.source, _loaded(source))]
        found = rows_from(self.source, _loaded(source), table.where, table.order)
        if table.columns:
            return [table.row.of(one, self.source) for one in found] if table.row is not None else [*found]
        shown = table.row if table.row is not None and table.row.shown else None
        return [table.renamed(published(one, shown, self.source, table.written)) for one in found]


def discover(package: ModuleType) -> list[type[Subject]]:
    """Every `Subject` subclass defined in a module under ``package``, by page title.

    Only a class defined in the module it is found in counts, so a subject
    imported by another module is published once. The order is the titles', not
    the modules': moving a subject to another folder leaves the manifest as it was.
    """
    return sorted(defined_in(package, Subject), key=_title)


def defined_in[T](package: ModuleType, base: type[T]) -> list[type[T]]:
    """Every subclass of ``base`` defined in a module under ``package``, in the modules' order."""
    found: list[type[T]] = []
    for info in sorted(pkgutil.walk_packages(package.__path__, package.__name__ + "."), key=_module_name):
        module = importlib.import_module(info.name)
        for value in own_attributes(module).values():
            if (is_class(value) and issubclass(value, base) and value is not base
                    and value.__module__ == module.__name__):
                found.append(value)
    return found


def _module_name(info: pkgutil.ModuleInfo) -> str:
    return info.name


def _title(subject: type[Subject]) -> str:
    return subject.title()


@runtime_checkable
class RowMethod(Protocol):
    """A subject's method that reads one field of a row."""

    def __call__(self, row: Drawn, /) -> object: ...


__all__ = ["AtLevel", "Board", "FactMissing", "Group", "Highlight", "Keyed", "LevelBox", "Notes", "PageInput", "Sections", "Subject", "Table",
           "Tabs", "Values", "discover", "expanded", "needs"]


def _typed(value: object) -> object:
    """A typed value a module key holds, as the data page carries it: a curve as its data."""
    if isinstance(value, PerLevel):
        return value.published()
    raise TypeError(f"Object of type {type(value).__name__} is not JSON serializable")


def _repository(rows: type[RowSource[PageRow]]) -> type[AnyRepository]:
    """A table's source class as the build loads it: a repository or a View.

    Raises:
        TypeError: For a class that is neither.
    """
    if not issubclass(rows, AnyRepository):
        raise TypeError(f"{rows.__name__} is not a repository")
    return rows


def _loaded(rows: type[RowSource[PageRow]] | Sampled) -> type[AnyRepository] | Sampled:
    """A declared source as a block reads it: a `Sampled`, or a repository class."""
    return rows if isinstance(rows, Sampled) else _repository(rows)


def _drawn(one: object, method: str) -> Drawn:
    """One of a method's rows.

    Raises:
        TypeError: For a row that is neither a model nor a record.
    """
    if is_model(one):
        return one
    if isinstance(one, Mapping):
        return one
    raise TypeError(f"{method} makes a {type(one).__name__}, not a row")
