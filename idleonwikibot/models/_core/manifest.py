"""The extraction manifest's section list as the extractor writes it: each section's outcome."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.plain_values import PlainValues


class ManifestSection(Model):
    """One section or fact the extraction tried: where it came from, how it went and why it failed."""

    name: str
    owner: str
    module: str | None
    offset: int
    status: str
    entries: int
    error: str | None
    fact_seconds: dict[str, float] | None = None


class ManifestSections(PlainValues):
    """The manifest's ``sections`` list, in the order the extraction wrote it."""

    values: list[ManifestSection]
