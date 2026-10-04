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
    #: Seconds each code fact took to read, by fact name, on the section that
    #: holds them; empty on every other. A fact that slows by a minute shows
    #: here at the merge that caused it.
    fact_seconds: dict[str, float] = field(default_factory=dict)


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
    total_definitions: int
    candidates: int
    extracted: int
    empty: int
    failed: int
    #: Provenance, so two extractions can be shown to come from the same bundle.
    #:
    #: **This, and not a path.** Recording the file the bundle was read from
    #: makes the manifest the one artefact that is not a function of its inputs:
    #: the same bundle derived in two checkouts then gives two manifests,
    #: differing on where the file happened to sit on one machine. The archive
    #: is content-addressed by this hash, so where a copy of that content lived
    #: is not a fact about the capture -- and a reader who wants it is reading a
    #: console line, which still says it. Manifests written before this still
    #: carry the field; nothing reads it but the legacy message in
    #: `store.capture`, which defaults when it is absent.
    sha256: str | None = None
    build_id: str | None = None
    #: The format version this was extracted at. The bundle above says what
    #: went in and this says what shape came out: a directory that does not
    #: record it cannot be told from one written before the last bump, and every
    #: command reading it would read the old shape while saying nothing. `None`
    #: on a directory written before this was recorded, which is treated as
    #: unknown rather than as current.
    format_version: int | None = None
    sections: list[SectionResult] = field(default_factory=list)

    def to_json(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["sections"] = sorted(
            (asdict(section) for section in self.sections),
            key=lambda section: section["name"],
        )
        return payload
