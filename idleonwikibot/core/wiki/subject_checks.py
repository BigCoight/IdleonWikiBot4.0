"""What a subject's tables are checked for before a send: the pictures they name, problems on the notes page, and columns no row fills."""

from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING, Any

from idleonwikibot.core.wiki.columns import Picture
from idleonwikibot.core.wiki.notes import audit, note_calls
from idleonwikibot.core.wiki.subject_declare import _Declaring
from idleonwikibot.core.wiki.subject_values import _collect, _every_part, expanded
from idleonwikibot.core.wiki.table import Declared, Table


class _Checks(_Declaring):
    """Checks a subject's declared tables."""

    if TYPE_CHECKING:

        @classmethod
        def tables(cls) -> dict[str, Declared]: ...


    def pictures(self, optional: bool = False) -> list[str]:
        """Every file a declared picture names, on every row, in order and once each.

        ``optional`` lists instead the files of pictures drawn only where they
        exist (``if_exists``), which a missing file does not stop.
        """
        found: dict[str, None] = {}
        for name, table in self.tables().items():
            if isinstance(table, Table) and not table.columns:
                named = set(table.optional_pictures) if optional else {*table.pictures, *table.files}
                for row in expanded(self.declare(name, table)):
                    _collect(row, named, found)
                continue
            fields = {part.field for part in _every_part(table.parts()) if isinstance(part, Picture) and part.field
                      and bool(part.settings.get("if_exists")) == optional}
            for row in expanded(self.declare(name, table)):
                _collect(row, fields, found)
        return list(found)

    def notes_problems(self, read_page: Callable[[str], str | None]) -> list[str]:
        """The notes on this subject's ``TableNote`` pages that break the notes rule (``notes.audit``).

        Args:
            read_page: A page's text by its title, None where it does not exist.
        """
        by_page: dict[str, dict[str, Any]] = {}
        for name, table in self.tables().items():
            if isinstance(table, Table):
                notes = self.notes_of(table)
                if notes is not None and notes.template == "TableNote":
                    declared = self.declare(name, table)
                    by_page.setdefault(notes.page, {})[name] = declared | {"rows": expanded(declared)}
        found: list[str] = []
        for page, tables in by_page.items():
            text = read_page(page)
            if text is None:
                continue
            calls, unreadable = note_calls(text)
            found += [f"{page}: {one}" for one in unreadable]
            found += audit(tables, calls, page)
        return found

    def empty_columns(self) -> list[str]:
        """``<table>.<column>`` for each declared column no row has a value in.

        On the build the subject is published from, a column with nothing in
        any row is a declaration naming the wrong field, or a field the build
        never fills; either way the table would draw an empty column. A column
        whose value is a note's argument (``noted=``), or a field the table declares
        ``written``, is the notes page's to fill; one declared ``may_be_blank`` states why
        a day can leave it empty.
        """
        empty = []
        for name, table in self.tables().items():
            rows = self.rows_of(table)
            written = table.written if isinstance(table, Table) else ()
            for part in table.parts():
                found = False
                for at, row in enumerate(rows, 1):
                    published: dict[str, Any] = {}
                    part.publish(self.reader_at(at), row, published)
                    if any(value not in (None, "", [], {}) for value in published.values()):
                        found = True
                        break
                # A column the notes fill (a note's argument, or a field the table declares ``written``), or
                # one left out where no row fills it, may be empty.
                if (not found and (part.field or list(part.parts())) and part.common.get("noted") is None
                        and part.field not in written and not part.common.get("trim")
                        and not part.may_be_blank):
                    empty.append(f"{name}.{part.id}")
        return empty
