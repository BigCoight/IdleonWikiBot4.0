"""What one extraction run found, and what happened to each candidate.

Split out of ``runner.py`` so the section, asset and resource passes can all
report through the same two shapes without importing the orchestrator that
calls them.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class SectionResult:
    """What happened to one candidate section."""

    name: str
    owner: str
    module: str | None
    offset: int
    status: str  # "extracted" | "empty" | "failed"
    entries: int = 0
    error: str | None = None


@dataclass
class ExtractionReport:
    """Summary of one extraction run."""

    version: str
    source: str
    total_definitions: int
    candidates: int
    extracted: int
    empty: int
    failed: int
    #: Provenance, so two extractions can be shown to come from the same bundle.
    sha256: str | None = None
    build_id: str | None = None
    sections: list[SectionResult] = field(default_factory=list)

    def to_json(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["sections"] = sorted(
            (asdict(section) for section in self.sections),
            key=lambda section: section["name"],
        )
        return payload
