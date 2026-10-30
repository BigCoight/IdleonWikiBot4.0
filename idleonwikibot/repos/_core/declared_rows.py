"""The default build: a repository that declares one row section and works nothing out holds that section's rows."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Protocol, TypeIs

from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.declared_sections import row_sections
from idleonwikibot.repos._core.version import Version


class Receives[T: Model](Protocol):
    """A repository that holds ``T`` rows: what the default build adds to."""

    version: Version
    row_key: str | None

    def is_row(self, row: Model) -> TypeIs[T]: ...

    def add_rows(self, rows: Mapping[int, T] | Mapping[str, T], key: str | None = None) -> None: ...


def add_declared_rows[T: Model](repo: Receives[T]) -> None:
    """``repo``'s one declared row section, each row under its field ``row_key`` or its position.

    Raises:
        TypeError: If ``repo`` declares no row section or several (it writes its own ``build``), or the
            section's rows are not the repository's model.
    """
    found = row_sections(type(repo))
    if len(found) != 1:
        raise TypeError(f"{type(repo).__name__} declares {len(found)} row sections; a repository that reads "
                        "other than one writes its own build")
    read = found[0].rows_for(repo)
    rows = {str(key): row for key, row in read.items() if repo.is_row(row)}
    if len(rows) != len(read):
        raise TypeError(f"{type(repo).__name__}'s {found[0].where} rows are not its model")
    repo.add_rows(rows, key=repo.row_key)
