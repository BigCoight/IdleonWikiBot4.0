"""Rows the game ships and never shows a player, declared with their reason.

A repository lists them as a condition on one of its row's fields, never as row
indices: ``NeverShown("name", "BRuh", "...")`` leaves out every row whose
``name`` is ``BRuh``, in this build and the next, wherever the row moves. The
reason is part of the declaration, so the record of why a row is missing is
the same data that removes it.

A never-shown row is left out of **both** views. That differs from a
placeholder, which stays in the ordered view because the game indexes past it:
a row declared here is one the game reaches by no index a player can see.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class NeverShown:
    """A row the game never shows: the field, the value it holds, and why."""

    #: The row model's field, by its Python name.
    field: str
    #: The value that marks the row, compared as text with the field's value.
    value: str
    #: What in the game keeps the row from a player, in one line.
    reason: str

    def matches(self, row: Any) -> bool:
        """Whether this row is the one declared.

        Raises:
            AttributeError: If the row has no such field. A misspelt field
                would otherwise leave every row in, which reads as a
                declaration that worked.
        """
        return str(getattr(row, self.field)) == self.value


__all__ = ["NeverShown"]
