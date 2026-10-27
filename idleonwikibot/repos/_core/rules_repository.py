"""A repository of a system's loose constants: one row read from the entries of ragged sections."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.base import Repository


class RulesRepository[M: Model](Repository[M]):
    """A system's loose constants, read entry by entry from the sections it names."""

    def _entry(self, section: str, index: int) -> list[Any]:
        """Entry ``index`` of ``section``, or empty with a problem recorded."""
        found: list[Any] = self.section(section)
        if index >= len(found):
            self.version.problem(f"{section} has no entry {index}")
            return []
        return list(found[index])
