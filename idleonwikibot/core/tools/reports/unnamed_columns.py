"""Which columns of the game's tables are read without anything naming them.

Every model that reads a positional row declares which column each of its fields
comes from. Where the column's meaning was never worked out the field keeps a
neutral name -- ``x1``, ``x7`` -- rather than an invented one, because a minified
name is not a name and a confident wrong one is worse. This module
sweeps for those and turns them into a question the game's own developer can
answer without translation.

**The question is asked per column of a section, not per field.** Two things
follow from that, and both are measured rather than assumed:

* Field names are this project's, so they cannot go in the document that leaves
  it. A section name and a column number are the game's own, so they can.
* ``Owlz`` is read by two models whose unnamed fields sit on the *same three
  columns*. Asked per field that is the same question three times over; asked
  per column it is asked once.

A column is addressed as ``<Section>`` column *n* unless the repository declares
:attr:`Repository.row_path`, in which case the rows are not the section's own
entries and the address says so. ``BigFishBonusRepo`` is one that needs it:
its rows are the comma-separated pieces of ``Spelunky[18]``, and calling those
"columns of ``Spelunky``" would name a column that section has not got.

A row_path with **no delimiter** says the entry is a plain list and a row takes
one value from it. ``SpelunkingHaulRepo`` is that: the twelve drops are three lists read
side by side, so no single entry holds a row and the address names the entry the
value actually comes from.

Models no repository declares as its own are counted but not addressed, because
none of their values is a column of a section's rows: ``PostOfficeExtra`` is one
slot of a group that repeats three times along its row, ``ChapterBonus`` carries
four values beside a curve, and ``Scaling`` holds the two arguments a curve is
called with, which are deliberately unnamed rather than unidentified. Real
questions, and the one mechanism here cannot address any of them, so they are
reported as a count rather than phrased dishonestly.
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.extract.errors import Carried
from idleonwikibot.core.extract.facts import FACTS_SECTION
from idleonwikibot.core.store import generated_files
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import ASKED_KEY
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.declared_sections import declared_sections
from idleonwikibot.repos._core.registry import all_repositories

#: A field whose name says only where it sits. `x` for a column of a row, `i` for
#: a position inside a packed value -- both spellings are in the tree.
PLACEHOLDER = re.compile(r"[xi]\d+")

#: How many rows to sample a column from. Enough to tell a level requirement
#: from a percentage; few enough to stay one line.
SAMPLE_ROWS = 6

#: How long one sampled value may run before it is cut. The game's longer
#: strings are whole sentences.
VALUE_LIMIT = 32

#: How many rows a table needs before "the same value in every row" is a fact
#: about the column rather than about the table. In one row every column is
#: constant and saying so tells a reader nothing; two is barely better. Three is
#: the smallest table this fires on -- `GamingUpgrades` -- and at three the
#: statement is still worth making, because a column that is `1` in all three
#: rows of a table that has only ever had three is exactly the kind of leftover
#: this question is for.
ENOUGH_ROWS = 3


class UnaddressableColumn(Carried, ValueError):
    """A placeholder field whose column nothing states.

    Raised rather than skipped. A field left out of the sweep is a question the
    developer never gets asked, and the document would give no sign that it was
    missing -- so the sweep stops and names the model instead.
    """

    def __init__(self, model: str, field_name: str) -> None:
        super().__init__(
            f"{model}.{field_name} does not say which column it reads. Declare it "
            f"with column(n), or -- if it is not a column of a row -- give the "
            f"repository a row_path."
        )


def _table_name(section: str, row_path: tuple[int, str] | None) -> str:
    """The table a column belongs to, said the way the game's data is shaped.

    Usually the section. Where the rows are not the section's own entries the
    name says where they are instead, because calling those "columns of
    `Spelunky`" would name a column that section has not got.
    """
    if row_path is None:
        return f"`{section}`"
    index, delimiter = row_path
    if not delimiter:
        # The entry is a plain list and a row takes one value from it. The
        # spelunking drops are three such lists read side by side -- the names,
        # the numbers and the colours -- so no one entry holds a whole row and
        # "columns of `Spelunky`" would name columns it has not got.
        return f"`{section}[{index}]`, one value per row,"
    separator = "comma" if delimiter == "," else f"`{delimiter}`"
    return f"`{section}[{index}]`, {separator}-separated,"


@dataclass(frozen=True, slots=True)
class FieldSite:
    """One placeholder field, and where its value comes from."""

    repo: str
    model: str
    name: str
    section: str
    column: int
    row_path: tuple[int, str] | None

    @property
    def qualified(self) -> str:
        return f"{self.model}.{self.name}"


@dataclass
class UnnamedColumn:
    """One column of one section that nothing here can name."""

    section: str
    column: int
    row_path: tuple[int, str] | None
    sites: list[FieldSite] = field(default_factory=list)
    #: That column's value in the first few rows, as the game wrote them.
    sample: list[str] = field(default_factory=list)
    #: The one value this column holds, where it holds the same one in every
    #: row. **A column that never varies is a different question from a column
    #: that varies unreadably**, and asking both as "what does this hold?" wastes
    #: the answer: told that `ArcaneUpg` column 7 is `0` in all 63 rows, the
    #: person who wrote the table can say "reserved" or "dead" in a word. None
    #: where the column varies, or where the section could not be read.
    constant: str | None = None

    @property
    def label(self) -> str:
        """Which position this is, once the table it belongs to has been named."""
        return "column" if self.row_path is None else "value"

    @property
    def address(self) -> str:
        """The column in the game's own terms, with no name of this project's in it.

        A row taking one value from a plain list has no column to number, so
        the address stops at the entry. "column 0" of a list of twelve numbers
        would be a number that means nothing to whoever is asked.
        """
        table = _table_name(self.section, self.row_path)
        if self.row_path is not None and not self.row_path[1]:
            return table.rstrip(",")
        return f"{table} {self.label} {self.column}"


@dataclass
class SectionColumns:
    """Every unnamed column of one section, with the section's own shape."""

    section: str
    row_path: tuple[int, str] | None
    #: Rows, or None when the section is not where the sweep expected it.
    rows: int | None
    #: The row width, when every row is the same width.
    width: int | None
    #: The first row, numbered, so a column can be counted to rather than off.
    first_row: list[str] | None
    columns: list[UnnamedColumn] = field(default_factory=list)

    @property
    def table(self) -> str:
        """This section's rows, named the way :func:`_table_name` names them."""
        return _table_name(self.section, self.row_path)


def _model_placeholders(model: type[Model]) -> list[str]:
    """The fields declared directly on a model whose column is asked about.

    Two kinds: a field still named for its position, and a field the model marks
    ``asked`` -- named, but with nothing the game does settling what it is.
    """
    return [
        name
        for name, field in model.model_fields.items()
        if PLACEHOLDER.fullmatch(name) or _asked(field.json_schema_extra)
    ]


def _asked(extra: Any) -> bool:
    return isinstance(extra, dict) and bool(extra.get(ASKED_KEY))


def _every_model() -> list[type[Model]]:
    """Every model class the repository walk has caused to be imported."""
    found: list[type[Model]] = []
    pending = list(Model.__subclasses__())
    while pending:
        model = pending.pop()
        found.append(model)
        pending.extend(model.__subclasses__())
    return found


def nested_placeholders() -> dict[str, list[str]]:
    """Placeholder fields on models no repository declares as its own.

    A repository declares one model, but some of them *hold* others -- a stamp
    carries a ``StampData``, and a post office slot carries its own row. Those
    inner models have no section column to be addressed by, so they are
    reported as a count in the internal notes rather than made into a question
    that would have to invent one.

    **A subtype is not one of these.** A repository that builds one row class
    per kind puts its columns on the subtypes, which are addressed by exactly
    the same section positions as the base, so they are asked about rather than
    counted -- and the two sets stay disjoint, which is what stops a column
    being both.
    """
    declared = {
        one
        for repo in all_repositories()
        for one in row_models(repo.model_class())
    }
    found: dict[str, list[str]] = {}
    for model in _every_model():
        if model in declared:
            continue
        names = _model_placeholders(model)
        if names:
            found[model.__name__] = names
    return found


def field_sites() -> list[FieldSite]:
    """Every placeholder field in the tree, with the column it reads.

    Raises:
        UnaddressableColumn: If a placeholder field does not declare its column.
            A question that cannot say which column it is about is not a
            question, and dropping it silently would hide the gap.
    """
    sites: list[FieldSite] = []
    for repo in all_repositories():
        if issubclass(repo, Combined):
            continue  # its columns are its sources', asked about there
        for model in row_models(repo.model_class()):
            names = _model_placeholders(model)
            for name in names:
                if name not in model.columns:
                    raise UnaddressableColumn(model.__name__, name)
                sites.append(FieldSite(repo=repo.__name__, model=model.__name__, name=name, section=section_of(repo),
                                       column=model.columns[name], row_path=repo.row_path))
    return sites


def row_models(declared: type[Model]) -> list[type[Model]]:
    """The model a repository declares, and every subtype of it.

    A repository that builds one row class per kind -- `SneakingItemRepo`'s six,
    `SpecificItemRepo`'s twenty -- puts its unnamed columns on the subtypes,
    and asking only the declared base loses every one of them. A column nobody
    asks about is a column nobody names.
    """
    found = [declared]
    stack = [declared]
    while stack:
        for one in stack.pop().__subclasses__():
            if one not in found:
                found.append(one)
                stack.append(one)
    return found


def section_of(repo: type[AnyRepository]) -> str:
    """The section a repository's unnamed columns belong to.

    Most repositories with placeholder fields read exactly one section, and then
    there is nothing to choose. A repository that reads several must name the one
    its rows come from with :attr:`Repository.columns_from` -- picking the first
    would address a column of whichever section happened to be declared first,
    which is a plausible-looking wrong answer rather than an admitted gap.

    Raises:
        ValueError: If the repository reads several sections without saying which
            its columns are in, or names one it does not read.
    """
    sections = _row_sections(repo)
    if repo.columns_from is not None:
        if repo.columns_from not in sections:
            raise ValueError(f"{repo.__name__} says its columns are in {repo.columns_from!r}, which is not one of the "
                             f"sections it reads ({', '.join(sections)}).")
        return repo.columns_from
    if len(sections) != 1:
        raise ValueError(f"{repo.__name__} reads {len(sections)} sections, so which one its unnamed columns belong "
                         "to is not stated. Set `columns_from` before asking about them.")
    return sections[0]


def _row_sections(repo: type[AnyRepository]) -> tuple[str, ...]:
    """Its required sections but the code facts (no rows); with none, those it declares optional."""
    required = tuple(name for name in repo.sections if name != FACTS_SECTION)
    return required or tuple(sorted({name for name, optional in declared_sections(repo) if optional}))


def _rows_of(data: Any, row_path: tuple[int, str] | None) -> list[list[str]] | None:
    """The section's rows as the repository reads them, or None if unreadable.

    **A row_path with no delimiter means the entry is already the value**, so
    each entry is a row of one. `SpelunkingHaulRepo` declares that: its twelve drops are
    three lists read side by side, and no single entry holds a row. Splitting on
    an empty string raises rather than handing the entry back, so the two cases
    are separated here and not left to `str.split`.
    """
    if row_path is not None:
        index, delimiter = row_path
        if not isinstance(data, list) or not 0 <= index < len(data):
            return None
        entries = data[index]
        if not isinstance(entries, list):
            return None
        if not delimiter:
            return [[str(entry)] for entry in entries]
        return [str(entry).split(delimiter) for entry in entries]
    if not isinstance(data, list):
        return None
    return _flatten([row for row in data if isinstance(row, list)])


def _flatten(rows: list[list[Any]]) -> list[list[str]]:
    """Rows, with a section that groups its rows unwrapped to the rows themselves.

    ``CardStuff`` is a list of *sets*, each a list of cards, and its repository
    flattens the sets away. Detected from the shape rather than declared: a
    level whose every entry is itself a list of lists is a grouping, and one
    whose entries are values is the row. Guessing this the other way round would
    sample a whole card set as though it were one column.
    """
    while rows and all(
        row and all(isinstance(value, list) for value in row) for row in rows
    ):
        rows = [inner for row in rows for inner in row]
    return [list(row) for row in rows]


def _shorten(value: object) -> str:
    text = value if isinstance(value, str) else json.dumps(value)
    if len(text) <= VALUE_LIMIT:
        return text
    return text[: VALUE_LIMIT - 1].rstrip() + "…"


def unnamed_columns(version: str, sections_root: Path) -> list[SectionColumns]:
    """Every unnamed column, grouped by the section it belongs to.

    Sample values come from the section as the game shipped it rather than from
    the export, so what the developer reads is what they wrote, with no
    coercion of this project's between the two.
    """
    grouped: dict[tuple[str, int], UnnamedColumn] = {}
    order: list[tuple[str, int]] = []
    for site in field_sites():
        key = (site.section, site.column)
        if key not in grouped:
            grouped[key] = UnnamedColumn(site.section, site.column, site.row_path)
            order.append(key)
        grouped[key].sites.append(site)

    by_section: dict[str, list[UnnamedColumn]] = defaultdict(list)
    for key in order:
        by_section[key[0]].append(grouped[key])

    found: list[SectionColumns] = []
    for section in sorted(by_section):
        columns = sorted(by_section[section], key=lambda one: one.column)
        path = sections_root / version / f"{section}.json"
        rows = (
            _rows_of(json.loads(generated_files.read_bytes(path)), columns[0].row_path)
            if generated_files.exists(path)
            else None
        )
        path_of = columns[0].row_path
        if rows is None:
            found.append(SectionColumns(section, path_of, None, None, None, columns))
            continue
        widths = {len(row) for row in rows}
        for one in columns:
            one.sample = [
                _shorten(row[one.column])
                for row in rows[:SAMPLE_ROWS]
                if one.column < len(row)
            ]
            held = {str(row[one.column]) for row in rows if one.column < len(row)}
            fixed = len(held) == 1 and len(rows) >= ENOUGH_ROWS
            one.constant = _shorten(held.pop()) if fixed else None
        found.append(
            SectionColumns(
                section=section,
                row_path=path_of,
                rows=len(rows),
                width=widths.pop() if len(widths) == 1 else None,
                first_row=[_shorten(v) for v in rows[0]] if rows else None,
                columns=columns,
            )
        )
    return found
