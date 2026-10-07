"""What the "Not yet read" lists set aside because it is not data.

``overrides/names/not_data.toml`` lists sections (by name or pattern) and code
entries (by kind and the beginning of the sample), each with its reason. The
lists leave them out and count them, as they count screen positions.
"""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from fnmatch import fnmatchcase
from functools import cache
from pathlib import Path

from idleonwikibot import paths

NOT_DATA = paths.OVERRIDES_DIR / "names" / "not_data.toml"


@dataclass(frozen=True, slots=True)
class NotData:
    """The entries of the file."""

    #: ``(pattern, why)``.
    sections: tuple[tuple[str, str], ...] = ()
    #: ``(kind, sample prefix, why)``.
    code: tuple[tuple[str, str, str], ...] = ()

    def section(self, name: str) -> bool:
        """Whether the section ``name`` is listed as not data."""
        return any(fnmatchcase(name, pattern) for pattern, _why in self.sections)

    def entry(self, kind: str, sample: str) -> bool:
        """Whether a code entry of this kind and sample is listed as not data."""
        return any(kind == one and sample.startswith(prefix) for one, prefix, _why in self.code)


@cache
def listed(path: Path = NOT_DATA) -> NotData:
    """The file's entries.

    Raises:
        ValueError: If an entry lacks a field or its reason.
    """
    with path.open("rb") as handle:
        data = tomllib.load(handle)
    sections = [(str(one.get("match", "")), str(one.get("why", ""))) for one in data.get("sections", [])]
    code = [
        (str(one.get("kind", "")), str(one.get("sample", "")), str(one.get("why", "")))
        for one in data.get("code", [])
    ]
    bad = [one for one in sections if not all(one)] + [one for one in code if not all(one)]
    if bad:
        raise ValueError(f"{path.name}: every entry needs all its fields and a reason: {bad}")
    return NotData(tuple(sections), tuple(code))
