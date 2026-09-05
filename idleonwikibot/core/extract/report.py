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

    #: The section's own name, as the game calls it.
    name: str
    #: The object the data function hangs off in the bundle.
    owner: str
    #: The bundle module it was found in, where that is known.
    module: str | None
    #: Byte offset of the definition, for finding it again in a 24 MB file.
    offset: int
    #: ``"extracted"``, ``"empty"`` or ``"failed"``. A candidate that could not be
    #: evaluated is recorded with its reason and never dropped -- an absent
    #: section and a broken one look identical from the file listing alone.
    status: str
    entries: int = 0
    #: Why it failed, when it did. Always set for ``"failed"``.
    error: str | None = None


@dataclass
class ExtractionReport:
    """Summary of one extraction run."""

    #: The directory this extraction was written into -- a label when `update`
    #: named it, a short hash when `capture`, `sweep` or a re-derivation did.
    #: **Not the build's version.** A capture's human label lives in
    #: `overrides/archive/versions.toml`, keyed by `sha256`, and is the only
    #: place it lives; this says which directory produced the artefact, which is
    #: what a comparison needs in order to say it read the file it meant to.
    extracted_as: str
    source: str
    total_definitions: int
    candidates: int
    extracted: int
    empty: int
    failed: int
    #: Provenance, so two extractions can be shown to come from the same bundle.
    sha256: str | None = None
    build_id: str | None = None
    #: What extracting code made this, from `core.derivation.extracting`. The
    #: bundle above says what went in and this says what came out of it: a
    #: directory that does not record it cannot be told from one written a
    #: month ago, and every command reading it would be reading the old shape
    #: while saying nothing. `None` on a directory written before this existed,
    #: which is treated as unknown rather than as current.
    derived_by: str | None = None
    sections: list[SectionResult] = field(default_factory=list)

    def to_json(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["sections"] = sorted(
            (asdict(section) for section in self.sections),
            key=lambda section: section["name"],
        )
        return payload
