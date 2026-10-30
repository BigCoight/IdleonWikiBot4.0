"""An override file's table joined onto a combined repository's rows: ``JoinOverride``.

A name the game holds nowhere (a bucket's name, the item a counter counts) is kept in an override
file, one row per thing. ``JoinOverride`` joins those rows onto a :class:`~idleonwikibot.repos._core.combined.Combined`
by a field, as a :class:`~idleonwikibot.repos._core.combined.Join` joins a source repository, and states the
claim the file rests on: **every override row names a row of the build, and every row has its override row**.
A build that breaks either is a problem on the version, naming the rows.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.field_reads import field_value
from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow
from idleonwikibot.repos._core.overrides.files import override_file


def named_in(rename: Mapping[str, str], name: str) -> str:
    """A joined field ``name`` under the combined row's name for it: ``rename``'s, else its own."""
    return rename.get(name, name)


@dataclass(frozen=True)
class JoinOverride:
    """The rows of ``file``'s ``table``, each joined onto the row it names.

    An override row names its row by its field ``by``: the primary's key through ``key`` (``"{}"``), or,
    with ``on``, the value of the primary row's field ``on``. ``fields`` are the override row's attributes
    the combined row takes, under ``rename``'s names where given.
    """

    file: type[OverrideFile]
    table: str
    by: str
    fields: tuple[str, ...]
    key: str = "{}"
    on: str | None = None
    rename: Mapping[str, str] = field(default_factory=dict[str, str])

    def rows(self) -> list[OverrideRow]:
        """The table's rows, as the file holds them."""
        return override_file(self.file).table(self.table)

    def matched(self, primary: Sequence[tuple[str, Model]]) -> tuple[dict[str, OverrideRow], list[str]]:
        """Each primary key's override row, and the claim's breaks: a row naming nothing, a row with none."""
        rows = self.rows()
        if self.on is None:
            named = {self.key.format(field_value(one, self.by)): one for one in rows}
            found = {key: named[key] for key, _ in primary if key in named}
            strays = sorted(set(named) - {key for key, _ in primary})
        else:
            by_value = {field_value(one, self.by): one for one in rows}
            found = {key: by_value[field_value(row, self.on)] for key, row in primary if field_value(row, self.on) in by_value}
            strays = sorted(str(value) for value in set(by_value) - {field_value(row, self.on) for _, row in primary})
        missing = [key for key, _ in primary if key not in found]
        breaks = [f"{self.file.stem}: {self.table} row {one} names no row of this build" for one in strays]
        breaks += [f"{self.file.stem}: no {self.table} row for {key}" for key in missing]
        return found, breaks

