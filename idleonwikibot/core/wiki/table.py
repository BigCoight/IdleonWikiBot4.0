"""What a subject declares: a table, a board, and the options they take.

A `Table` draws a repository's rows (or a subject method's) in columns made of
parts (``columns.py``); a `Board` places each row as a card on a game's board.
Both are written as class attributes of a `Subject` (``subject.py``), which
publishes them.
"""

from __future__ import annotations

import dataclasses
from collections.abc import Callable, Iterator, Mapping, Sequence
from dataclasses import KW_ONLY, dataclass
from typing import TYPE_CHECKING, ClassVar, Protocol

from pydantic import BaseModel
from pydantic.alias_generators import to_camel

from idleonwikibot.core.extract.game_values import Json, JsonLike
from idleonwikibot.core.wiki.part import Noted, Part
from idleonwikibot.core.wiki.sampled import Sampled
from idleonwikibot.models._core.base import Model

if TYPE_CHECKING:
    from idleonwikibot.core.wiki.row import Published
from idleonwikibot.core.wiki.source import Source


class RowSource[R](Protocol):
    """Where a table's rows come from, as it reads them: a repository or View, each row by its key."""

    def items(self) -> Sequence[tuple[str, R]]: ...


class RowOf[R](Protocol):
    """A row model a table's rows are made into (``core/wiki/row.py``): ``Row.of`` over each source row."""

    #: Whether its rows add display columns over the source's row (`Shown`).
    shown: bool

    def columns(self) -> frozenset[str]: ...

    def of(self, one: R, source: Source, /) -> Published: ...


#: A row a table draws: a repository's model, or a record a subject's method makes.
type PageRow = Model | Mapping[str, Json]


@dataclass(frozen=True, slots=True)
class Group:
    """Heading rows: one before each run of rows sharing ``field``'s value.

    ``title`` is a format string over the first row of the run (``"{hand}"``),
    a run whose title is empty taking no heading; ``heads`` maps a column id to
    the heading it takes under this group, where a group repeats the column
    heads with its own words; ``style`` styles the heading cell.
    """

    field: str
    title: str = "{value}"
    heads: dict[str, str] = dataclasses.field(default_factory=dict)
    style: str | None = None


@dataclass(frozen=True, slots=True)
class Tabs:
    """One table per value of ``field``, as tabs: each tab titled by ``title``
    (``{value}`` the value, ``{field}`` a field of the tab's first row)."""

    field: str
    title: str = "{value}"


@dataclass(frozen=True, slots=True)
class Sections:
    """One table per value of ``field``, each under a heading of ``level``
    (``heading`` filled as a tab's title; None for none), with an ``intro`` line
    between, left out where every field it names is empty (a period's banner),
    and an ``outro`` line after; ``sep`` between sections. ``{@name}`` in a
    line is the call's argument ``name``.

    ``picker`` draws GameTable's sections instead (``T.sections``): a card per
    value linking to it, and one collapsible section each, its head the toggle.
    Then ``title`` is the head's text, ``image`` a picture in the head and on
    the card, ``count`` a line after the name (``{n}`` its rows), ``anchor``
    the section's anchor, ``collapsed`` starts it closed and ``stack`` lays a
    row out down a phone; a ``heading`` writes a real heading above each."""

    field: str
    heading: str | None = "{value}"
    intro: str | None = None
    outro: str | None = None
    level: int = 2
    sep: str = "\n\n"
    picker: bool = False
    title: str | None = None
    image: str | None = None
    count: str | None = None
    anchor: str | None = None
    collapsed: bool = False
    stack: bool = False


@dataclass(frozen=True, slots=True)
class Notes:
    """Where a table's notes come from: a page of ``{{TableNote}}`` calls, by default.

    A Cargo-stored note template (``TalentNote``) is declared as it stands,
    with ``template``, ``table`` and ``key``: editors keep writing what they
    write, and the readers of its Cargo table keep reading it. A template of
    the subject's own whose first arguments name a row by several of its
    fields (``TasksNote|<world>|<task>|<tier>``) gives those fields, in order,
    as ``keys``.
    """

    page: str
    template: str = "TableNote"
    table: str | None = None
    key: str | None = None
    keys: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class LevelBox:
    """A board card's level box (``T.levelGroup``): named by ``name``'s field, bounded by ``max``'s.

    ``parts`` is how many of the body's lines it drives, from the first; all
    where left out.
    """

    name: str
    max: str
    parts: int | None = None


@dataclass(frozen=True, slots=True)
class AtLevel:
    """A box over a per-level table (``T.atLevel``): a number N, and each output at N.

    ``outputs`` is each output's label and formula, or the name of a subject
    method returning them (formulas of the build's own numbers; none, no box).
    ``page``: the box is a page field the table's ``formula`` cells read, not a
    calculator of its own. ``inside``: drawn inside the table's section box,
    under its head. ``intro`` and ``hint``: a line above the box and a small one
    under it. ``word``: what the box counts, as a reader says it (``Rank``);
    given, each output shows its formula in those words until a number is typed.
    """

    name: str
    label: str
    outputs: tuple[tuple[str, str], ...] | str
    least: int = 1
    page: bool = False
    inside: bool = False
    intro: str | None = None
    hint: str | None = None
    word: str | None = None


@dataclass(frozen=True, slots=True)
class Highlight:
    """A row's own attributes, chosen by a field's value (a Vault Mastery's colour)."""

    field: str
    styles: Mapping[Json, str]


@dataclass(frozen=True, slots=True)
class PageInput:
    """A number box above a table (``T.pageInput``) that the cost formulas read by its name."""

    name: str
    label: str
    least: int = 0
    most: int | None = None


@dataclass
class Table[R: PageRow = Mapping[str, Json]]:
    """One table a subject declares.

    **A table with no columns is data only**: its subject's module
    (``Module:<Subject>``) holds its layout, and the data page its rows, key,
    filters, notes and the ``values`` the layout reads. The options below past
    ``values`` style a table drawn from the data page's own layout, and are
    written once into a new module's first version (``wiki-module``).

    Args:
        rows: The repository or View whose rows it draws, or the name of a subject
            method returning them (filtered, joined, ordered).
        row: The table's row model (``core/wiki/row.py``): each of ``rows``' rows becomes one
            (``Row.of``), and the data page is written from it.
        key: The field naming a row: what notes match and a level box is named by.
        columns: The parts drawn, in order; none for a table its module lays out.
        fields: For a data-only table: fields each row publishes beyond a
            mapping's own, read as a column reads them (a subject method, else
            the row's own). A row that is not a mapping publishes these alone.
        files: For a data-only table: fields holding a file's name on the
            wiki, each by its rule: a format over the row's fields
            (``"{name} Walking.gif"``; ``{position}`` the row's place, from 1)
            or a function of the row. The bot checks each file before it
            publishes.
        names, hidden, written: For a data-only table: a row field's key on the page where it is not the
            repository's (``{"rocks_to_clear": "rocks"}``); fields left out; fields written at their default too.
        where, order: Only the rows whose field holds (several: all; a dotted path into a held model,
            ``detail.real``); the field (or fields) they are ordered by.
        computed: For a data-only table: fields worked out from the row, each
            by a function of the row.
        records: For a data-only table: a list field whose entries are the
            game's objects, published as records of these fields.
        pictures: For a data-only table: further fields naming a file on the
            wiki (a mapping row's own), which the bot checks before it publishes;
            ``optional_pictures`` those drawn only where the file exists.
        caps: Its rows' repository and the field holding a row's key (or name) there: each carries its `HiddenCaps` note as ``capNote``.
        values: The table's own values, published once: a formula of the
            build's numbers, a heading the game writes. The name of a subject
            method returning them all, or each by its name: a function of the
            table's rows, or the name of a subject method given them. A layout
            reads one as ``{ value = 'name' }``.
        caption: Its title; ``{field}`` in it is filled from the first row drawn
            (a tab's own title, where the article keeps one tab), and the
            field is published. ``{{PAGENAME}}`` is the article's title.
        caption_anchor: An article's caption= is also an anchor on the page.
        filters: Fields an article may keep rows by (``tab=family``), published
            beside the columns' own.
        notes: Its notes: a ``Notes``, a page, False for none; by default the subject's notes
            page, or none where the subject sets ``table_notes = False``.
        form: ``table``, ``upgrade`` or ``numbers`` where the content chooses wrongly;
            ``text`` for paragraphs, each row its columns' text.
        collapsible, collapsed, sortable: The table folds, starts folded, sorts.
        max_level, min_level, level: Fields bounding a row's level box; ``level`` False draws none.
        digits, placeholder: A level box's width and its empty text.
        title: The id of the column naming a row, or False for none.
        per_row: Entries drawn side by side.
        group: Heading rows (`Group`).
        head: False leaves out the heading row.
        head_rows: Rows written as they stand above the data rows (a heading of
            two rows, with ``head=False``), or the name of a subject method
            given the rows that returns them.
        last_row: A row under the data rows written from a note's argument
            (``Noted("display", row="after")``), where the note sets it.
        tabs, sections: One table per value of a field, as tabs or under
            headings (``Tabs``, ``Sections``): one call, several tables.
        template: Each row drawn as a call of this template (an infobox), its
            columns the named arguments by id, in place of a table.
        after_tables: The subject's tables drawn after this one with the same
            call's arguments, each where it draws something (a box's spawns);
            the call's ``also=`` names which, ``no`` for none; ``after_sep``
            stands between them (a blank line).
        skip_empty: Draw nothing where the call keeps no row.
        around_sep: What stands between the table and its intro or footer
            (a line break; a blank line for paragraphs of their own).
        row_sep: What stands between the template form's calls (a line break).
        at_level: A box over the table computing each output at a typed N.
        page_input: A number box over the table its cost formulas read (``promotion``).
        intro, footer: Wikitext drawn before or after the table: text, the
            name of a subject method, or a function, either given the rows
            (``Tier: Bronze 0, Silver 1.``). Templates in it are expanded.
        footer_form: How the footer is drawn: ``italic`` (the default),
            ``small``, or ``lines`` as written (a list).
        range: A field an article keeps rows by with ``from=`` and ``to=`` (``press``).
        classes: Further classes on the table (``Building``).
        class_name: The table's classes as written, in place of those the
            options give (a converted table keeping its live order).
        highlight: Each row's attributes, by a field's value (`Highlight`); across, wide, style, attrs: as ``T.draw`` takes them.

    Reads:
        A repository or view (or a `Sampled`, or a method's rows), and how the page draws it.
    Gives:
        One table of the data page: its rows published by the writer, keyed, with notes and columns.
    Use when:
        A module draws rows as a table.
    Not when:
        A module reads rows by key with no table (`Keyed`) or reads one block of values (`Values`).
    Example:
        ``bonuses = d.Table(arcade.ArcadeShop, key="order", row=ShopBonus)`` (`Arcade`).
    """

    rows: type[RowSource[R]] | str | Sampled
    _: KW_ONLY
    key: str
    row: RowOf[R] | None = None
    columns: Sequence[Part] = ()
    fields: Sequence[str] = ()
    files: Mapping[str, str | Callable[[R], str | None]] = dataclasses.field(default_factory=dict)
    computed: Mapping[str, Callable[[R], JsonLike]] = dataclasses.field(default_factory=dict)
    names: Mapping[str, str] = dataclasses.field(default_factory=dict)
    hidden: Sequence[str] = ()
    written: Sequence[str] = ()
    where: str | tuple[str, ...] | None = None
    order: str | tuple[str, ...] | None = None
    records: Mapping[str, Sequence[str]] = dataclasses.field(default_factory=dict)
    pictures: Sequence[str] = ()
    optional_pictures: Sequence[str] = ()
    caps: tuple[type[RowSource[PageRow]], str] | None = None
    values: str | Mapping[str, str | Callable[[Sequence[R]], JsonLike]] | None = None
    caption: str = ""
    caption_anchor: bool = False
    filters: Sequence[str] = ()
    notes: Notes | str | bool | None = None
    form: str | None = None
    collapsible: bool = False
    collapsed: bool = False
    sortable: bool = False
    max_level: str | None = None
    min_level: str | int | None = None
    level: bool = True
    digits: int | None = None
    placeholder: str | None = None
    title: str | bool | None = None
    per_row: int | None = None
    group: Group | None = None
    head: bool = True
    head_rows: Sequence[str] | str = ()
    last_row: Noted | None = None
    tabs: Tabs | None = None
    sections: Sections | None = None
    template: str | None = None
    after_tables: Sequence[str] = ()
    after_sep: str | None = None
    skip_empty: bool = False
    around_sep: str | None = None
    row_sep: str | None = None
    at_level: AtLevel | None = None
    page_input: PageInput | None = None
    intro: str | Callable[[Sequence[R]], str] | None = None
    footer: str | Callable[[Sequence[R]], str] | None = None
    footer_form: str = "italic"
    range: str | None = None
    classes: str | None = None
    class_name: str | None = None
    highlight: Highlight | None = None
    across: int | None = None
    wide: bool = False
    style: str | None = None
    attrs: str | None = None

    #: The options passed to the Lua as they are, when set.
    PASSED: ClassVar[tuple[str, ...]] = (
        "form", "collapsible", "collapsed", "sortable", "max_level", "min_level", "level", "digits", "footer_form",
        "range",
        "classes", "class_name", "filters", "caption_anchor", "template", "after_tables", "after_sep", "skip_empty", "around_sep",
        "row_sep",
        "placeholder", "title", "per_row", "head", "across", "wide", "style", "attrs",
    )

    def parts(self) -> Iterator[Part]:
        yield from self.columns

    def declared_rows(self) -> bool:
        """Whether its rows are a declared source's, published as they stand: a `Sampled`, ``where``, ``order`` or
        ``names``, or a repository with no row model (a `Shown` row adds columns to it), columns or fields of its own."""
        own_row = self.row is not None and not self.row.shown
        plain = not isinstance(self.rows, Sampled) and not (own_row or self.columns or self.fields or self.computed
                                                            or (self.files and self.row is None))
        return isinstance(self.rows, Sampled) or plain or bool(self.where or self.order or self.names or self.hidden)

    def renamed(self, row: dict[str, Json]) -> dict[str, Json]:
        """A published row with each field in ``names`` under the page's key for it, the ``hidden`` ones left out."""
        page = {to_camel(field): key for field, key in self.names.items()}
        dropped = {to_camel(one) for one in self.hidden}
        return {page.get(key, key): value for key, value in row.items() if key not in dropped}


@dataclass
class Board[R: PageRow = Mapping[str, Json]]:
    """A game's board (``T.cards``): each row a card at its place.

    Args:
        rows: The repository, or a subject method returning the cards in the game's order.
        key: The field naming a card.
        row, column: Fields placing it (from 0).
        half: A field true for a card set half a card to the right.
        label: A field labelling its tile and key line, in place of its number.
        style: A field holding the card's own CSS.
        body: The parts drawn on the card, one line each.
        level_box: A `LevelBox` over the body's lines.
        columns: The board's width in cards; the widest row when left out.
        id: The board's anchor, unique on the page.
        compact: Tiles and a key at every width.
        notes: Read the subject's notes page, a part reading a card's note.
        filters: Fields an article keeps cards by (``page=1``).
        at_level: A box over the board computing each output at a typed N.
    """

    rows: type[RowSource[R]] | str
    _: KW_ONLY
    key: str
    row: str
    column: str
    body: Sequence[Part]
    id: str  # noqa: A003
    caption: str = ""
    half: str | None = None
    label: str | None = None
    style: str | None = None
    level_box: LevelBox | None = None
    columns: int | None = None
    compact: bool = False
    notes: bool = False
    at_level: AtLevel | None = None
    filters: Sequence[str] = ()

    def parts(self) -> Iterator[Part]:
        yield from self.body


#: A row a table draws, as a subject reads it: a source's model, a published row model, or a record.
type Drawn = BaseModel | Mapping[str, Json] | Published


#: A table or board of any row, as a subject's machinery reads it.
type Declared = Table[PageRow] | Board[PageRow]


__all__ = ["AtLevel", "Board", "Declared", "Drawn", "Group", "LevelBox", "Notes", "PageRow", "Published", "RowSource",
           "Sections", "Table", "Tabs"]
