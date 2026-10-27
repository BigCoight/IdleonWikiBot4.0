"""Which shipped sections a repository reads, and what it does when one is missing."""

from __future__ import annotations

import re
import typing
from typing import Any

from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.repos._core.version import Version


class _SectionReads:
    """Reads a repository's sections out of its version."""

    version: Version
    sections: typing.ClassVar[tuple[str, ...]]
    section_prefix: typing.ClassVar[str | None]

    def resolved_sections(self) -> tuple[str, ...]:
        """The sections to read for this version.

        Usually just ``sections``. When ``section_prefix`` is set, the version is
        asked what it actually has, so a module the game adds later is picked up
        without a code change.

        Raises:
            SectionNotFound: If a prefix matches nothing.
        """
        if self.section_prefix is None:
            return self.sections
        matched = [
            name
            for name in self.version.available_sections()
            if name.startswith(self.section_prefix)
        ]
        if not matched:
            raise SectionNotFound(f"{self.section_prefix}*", self.version.version)
        return tuple(sorted(matched, key=_natural_key))

    def section(self, name: str | None = None) -> Any:
        """Load one of this repository's sections.

        Args:
            name: Section to load. Defaults to the first resolved one.

        Raises:
            SectionNotFound: If the section is missing for this version.
                Returning an empty string here loses the section silently.
        """
        if name is None:
            resolved = self.resolved_sections()
            if not resolved:
                raise TypeError(
                    f"{type(self).__name__} declares no sections; pass a name."
                )
            name = resolved[0]
        return self.version.section(name)


def _natural_key(name: str) -> tuple[object, ...]:
    """Sort `X`, `X2`, `X10` in that order rather than `X`, `X10`, `X2`."""
    return tuple(
        int(part) if part.isdigit() else part
        for part in re.split(r"(\d+)", name)
        if part
    )
