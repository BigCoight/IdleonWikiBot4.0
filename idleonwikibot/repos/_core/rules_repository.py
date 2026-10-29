"""A repository of a system's loose constants: one row read from the entries of ragged sections."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import entry_of


class RulesRepository[M: Model](Repository[M]):
    """A system's loose constants, read entry by entry from the sections it names."""

    def _entry(self, section: str, index: int) -> list[str]:
        """Entry ``index`` of ``section``, a list of text, or empty with a problem recorded."""
        found = entry_of(self.version, Texts, section, index)
        if found is None:
            self.version.problem(f"{section} has no entry {index}")
            return []
        return list(found.values)
