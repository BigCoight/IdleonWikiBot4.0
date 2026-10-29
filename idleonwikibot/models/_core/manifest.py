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


class ExtractionManifest(Model):
    """An extraction's manifest (``_manifest.json``, a capture's ``manifest.json``): what it found, and each
    section's outcome.

    ``source`` is absent from the five oldest captures, ``format_version`` from all but the newest six.
    """

    extracted_as: str
    source: str | None = None
    total_definitions: int
    candidates: int
    extracted: int
    empty: int
    failed: int
    sha256: str | None
    build_id: str | None
    format_version: int | None = None
    sections: list[ManifestSection]

    def extracted_sections(self) -> frozenset[str]:
        """The sections this extraction read."""
        return frozenset(one.name for one in self.sections if one.status == "extracted")
