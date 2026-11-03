"""The review view: rows to decide, tallied by subject, and recording a decision."""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from typing import Any

from idleonwikibot import paths
from idleonwikibot.core.app.views.common import (
    _load_records,
    picker_versions,
    resolve_label,
)
from idleonwikibot.core.naming.verdicts import BAND_MEANING
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.store.entry import Artefact, VersionEntry

# ----------------------------------------------------------------------
# review
# ----------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class ReviewRow:
    """One proposal, as the review page shows it.

    Everything a decision rests on travels with it. The score is a summary and
    the decision is made on what the routes actually saw, so `evidence` is not
    behind a click.
    """

    subject: str
    key: str
    name: str
    confidence: float
    band: str
    impact: int
    score: float
    source: str
    evidence: str
    contested: bool
    #: False where this subject has no hand-maintained file to write into. The
    #: page says so rather than showing a button that would do nothing.
    storable: bool


@dataclass(frozen=True, slots=True)
class SubjectTally:
    subject: str
    total: int
    confirmed: int
    proposed: int
    rejected: int
    unreachable: int


@dataclass(frozen=True, slots=True)
class ReviewContext:
    label: str
    versions: list[VersionEntry]
    tallies: list[SubjectTally]
    rows: list[ReviewRow]
    subjects: list[str]
    unbuilt: dict[str, str]

    @property
    def rows_json(self) -> list[dict[str, Any]]:
        """The queue as plain data, for the page's own script.

        The page filters and pages client-side for the same reason the rule and
        data browsers do: a served page can hand a browser its own data, and
        every keystroke going to the server would make searching two thousand
        rows feel like reading a database.
        """
        return [asdict(row) for row in self.rows]


#: Bands as a reader needs them, because 0.4 on its own says "less than 0.7"
#: and not "two routes reached this and read it differently". Taken from
#: `verdicts` rather than written again here: this page and `reports/naming.md`
#: describe the same four numbers, and a band worded two ways is one nobody can
#: quote back.
BANDS = BAND_MEANING


#: One built table per capture. Building it parses the whole bundle and walks
#: the corpus, which is most of a minute; a page that did that per click would
#: be unusable, and the archive's bundle for a label does not change.
_REVIEWED: dict[str, Any] = {}


def _sections_for(label: str) -> set[str]:
    """The section names extracted for this build, or none of them.

    An empty set is not a failure here: the ragged-index and unread-table
    subjects have nothing to say without extracted sections, and the other five
    still do. The page says how many subjects it is showing.
    """
    directory = paths.reading(paths.SECTIONS_ROOT / label)
    return {path.stem for path in directory.glob("*.json")} if directory.is_dir() else set()


def review_table(archive: Archive, label: str | None) -> Any:
    """Every row of the verdict table for one capture, built once and kept.

    Raises:
        MissingArtefact: If the capture holds no rules, or has no archived
            bundle to read the game's own writes out of.
        KeyError: If ``label`` names a capture the archive does not hold.
    """
    from idleonwikibot.core.naming import collect

    version = archive.by_label(resolve_label(archive, label, Artefact.RULES))
    if version.label in _REVIEWED:
        return _REVIEWED[version.label]
    if not version.has_bundle or version.archive is None:
        raise MissingArtefact(
            f"{version.label} has no archived bundle, and the game's own writes "
            "are read out of it. Nothing can be judged without one."
        )
    records, _ = _load_records(version)
    source = version.archive.read_bundle(version.entry.sha256)
    table = collect.build(
        version.label, source, records, sections=_sections_for(version.label)
    )
    _REVIEWED[version.label] = table
    return table


def _review_row(row: Any) -> ReviewRow:
    from idleonwikibot.core.naming import store

    return ReviewRow(
        subject=row.subject,
        key=row.key,
        name=row.name or "",
        confidence=row.confidence,
        band=BANDS.get(row.confidence, f"{row.confidence:.1f}"),
        impact=row.impact,
        score=round(row.score, 1),
        source=row.source,
        evidence=row.evidence or row.note,
        contested=row.contested,
        storable=store.storable(row.subject) and bool(row.name),
    )


def review_context(archive: Archive, label: str | None) -> ReviewContext:
    """The review page: the split per subject, then the queue worst first."""
    table = review_table(archive, label)
    return ReviewContext(
        label=table.version,
        versions=picker_versions(archive),
        tallies=[
            SubjectTally(
                subject=one.subject,
                total=one.total,
                confirmed=one.confirmed,
                proposed=one.proposed,
                rejected=one.rejected,
                unreachable=one.unreachable,
            )
            for one in table.tallies()
        ],
        rows=[_review_row(row) for row in table.queue()],
        subjects=table.subjects,
        unbuilt=table.unbuilt,
    )


def record_decision(
    archive: Archive, label: str | None, subject: str, key: str, verdict: str
) -> str:
    """Confirm or reject **one** row, and say what was written where.

    The built table is patched rather than rebuilt: the only row that changed is
    the one just decided, and rebuilding parses the bundle again for a minute to
    learn what this function already knows.

    Raises:
        KeyError: If no proposal in this capture has that subject and key.
        NotStorable: If the subject keeps no hand-maintained file.
        ValueError: If the verdict is not one a person makes.
    """
    from idleonwikibot.core.naming import store
    from idleonwikibot.core.naming.verdicts import Verdict

    table = review_table(archive, label)
    for index, row in enumerate(table.rows):
        if row.subject != subject or row.key != key:
            continue
        if not row.name:
            raise ValueError(
                f"{key} carries evidence and no name, so there is nothing to "
                "confirm or reject. What it needs is somebody to work out what "
                "it holds."
            )
        path = store.decide(
            subject, key, verdict, row.name, source=row.source, evidence=row.evidence
        )
        table.rows[index] = replace(
            row,
            verdict=Verdict(verdict),
            confidence=1.0 if verdict == "confirmed" else 0.0,
        )
        return str(path)
    raise KeyError(f"No proposal in {table.version} for {subject} {key!r}.")
