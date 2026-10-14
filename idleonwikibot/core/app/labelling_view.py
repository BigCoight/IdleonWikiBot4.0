"""The labelling screen: a game table into a repository, by clicking.

The page reads one row-shaped section of one build -- ``generated/sections/<label>/``,
which a capture does not archive -- with each column's evidence from
:mod:`core.tools.labelling.evidence`, and either blank labels (a table nothing
reads) or an existing repository's labels as its files declare them. Preview
and save post the labels back; everything they compute is the labelling
package's, so this module only routes and shapes JSON.

**Saving writes the checkout this app runs from**: the model, the repository,
a test, the side lists and a change note. It is a POST, like the command
runner, and like it the app binds to localhost only.
"""

from __future__ import annotations

import importlib
import json
from contextlib import suppress
from dataclasses import asdict, dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

from idleonwikibot.core.app import preparing
from idleonwikibot.core.tools.labelling import check_job, evidence, preview, save
from idleonwikibot.core.tools.labelling.existing import Opened, open_repository
from idleonwikibot.core.tools.labelling.labels import (
    BONUS_SHAPES,
    BONUS_VERDICTS,
    ROUTE_VERDICTS,
    TYPES,
    ColumnLabel,
    TableLabels,
    from_json,
)
from idleonwikibot.core.tools.labelling.render import model_source
from idleonwikibot.paths import PACKAGE_ROOT
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.registry import all_repositories, by_name

#: How many of a section's rows the page shows as a table.
ROWS_SHOWN = 40


@dataclass(frozen=True, slots=True)
class Roots:
    """Where the screen reads a build's sections and exports, and the archive."""

    sections: Path
    exported: Path
    archive: Path


@dataclass(frozen=True, slots=True)
class SectionRow:
    """One row-shaped section in the list the screen opens from."""

    name: str
    rows: int
    width: int
    #: The repositories reading it, by class name; empty for a table nothing reads.
    read_by: list[str]


def section_rows(roots: Roots, label: str) -> list[SectionRow]:
    """Every row-shaped section of a build, and which repositories read each."""
    readers: dict[str, list[str]] = {}
    for repo in all_repositories():
        for name in repo.sections:
            readers.setdefault(name, []).append(repo.__name__)
    found = []
    for path in sorted((roots.sections / label).glob("*.json")):
        if path.stem.startswith("_"):
            continue
        rows = _rows(path)
        if rows is not None:
            width = max((len(row) for row in rows), default=0)
            found.append(SectionRow(path.stem, len(rows), width, sorted(readers.get(path.stem, []))))
    return found


def _rows(path: Path) -> list[list[Any]] | None:
    """A section's rows, or None where it is not rows of values."""
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list) and data and all(isinstance(row, list) for row in data):
        return data
    return None


def section_data(roots: Roots, label: str, section: str) -> list[list[Any]]:
    """One section's rows.

    Raises:
        KeyError: If the build has no such section, or it is not rows of values.
    """
    path = roots.sections / label / f"{section}.json"
    rows = _rows(path) if path.is_file() else None
    if rows is None:
        raise KeyError(
            f"{label} has no row-shaped section {section!r} under {roots.sections}. "
            f"Run `extract --version {label}` if the build is not extracted."
        )
    return rows


@lru_cache(maxsize=4)
def _keys(repo_root: str) -> tuple[dict[str, frozenset[str]], frozenset[str]]:
    return evidence.repository_keys(Path(repo_root))


@lru_cache(maxsize=4)
def _readers(label: str, exported_root: str) -> dict[str, list[str]] | None:
    return evidence.column_readers(label, Path(exported_root))


def section_evidence(roots: Roots, label: str, section: str) -> evidence.SectionEvidence:
    """The evidence for every column of one section."""
    keys, named, readers = preparing.ready(
        "label-evidence",
        (str(roots.exported), label),
        f"Reading the repositories of {label} and the handlers that read its tables",
        lambda: (*_keys(str(roots.exported / label / "repo")), _readers(label, str(roots.exported))),
    )
    return evidence.section_evidence(
        section, section_data(roots, label, section), keys, named, readers,
    )


def page_context(roots: Roots, label: str, section: str | None, repo: str | None) -> dict[str, Any]:
    """Everything the page's script starts from, as JSON-ready data.

    Raises:
        KeyError: If the section or repository is unknown.
        ValueError: If the repository is not one table the screen can open.
    """
    opened: Opened | None = None
    if repo:
        opened = open_repository(by_name(repo))
        section = opened.labels.section
    if not section:
        raise KeyError("Name a section or a repository")
    read_by = sorted(one.__name__ for one in all_repositories() if section in one.sections)
    if opened is None and len(read_by) == 1:
        # One repository reads the section: open it, so a save edits it rather
        # than writing a second repository over the same table.
        with suppress(ValueError):
            opened = open_repository(by_name(read_by[0]))
    rows = section_data(roots, label, section)
    found = section_evidence(roots, label, section)
    if opened is not None:
        labels = opened.labels
        declared = {one.index for one in labels.columns}
        labels.columns = sorted(
            [
                *labels.columns,
                *(ColumnLabel(index=i, exported=False) for i in range(found.width) if i not in declared),
            ],
            key=lambda one: one.index,
        )
    else:
        labels = TableLabels(
            name="",
            section=section,
            width=found.width,
            columns=[ColumnLabel(index=i) for i in range(found.width)],
        )
    return {
        "label": label,
        "section": section,
        "mode": "existing" if opened else "new",
        "read_by": read_by,
        "labels": labels.as_json(),
        "evidence": asdict(found),
        "rows": [[evidence.text(cell) for cell in row] for row in rows[:ROWS_SHOWN]],
        "generated_build": opened.generated_build if opened else True,
        "build_source": opened.build_source if opened else "",
        "other_fields": opened.other_fields if opened else [],
        "choices": {
            "types": list(TYPES),
            "bonus_verdicts": list(BONUS_VERDICTS),
            "bonus_shapes": list(BONUS_SHAPES),
            "route_verdicts": list(ROUTE_VERDICTS),
            "areas": _areas(),
            "repositories": sorted(one.__name__ for one in all_repositories()),
        },
    }


def _areas() -> list[str]:
    """The folders under ``models/`` a new model may go in."""
    return sorted(
        path.parent.name
        for path in (PACKAGE_ROOT / "models").glob("*/__init__.py")
        if not path.parent.name.startswith("_")
    )


def _plan(roots: Roots, payload: dict[str, Any]) -> tuple[TableLabels, save.SavePlan, list[list[Any]]]:
    """The labels a page posted, and the save they plan."""
    label = str(payload["label"])
    wanted = from_json(payload["labels"])
    rows = section_data(roots, label, wanted.section)
    found = {one.index: one for one in section_evidence(roots, label, wanted.section).columns}
    if payload.get("mode") == "existing":
        repo: type[Repository[Any]] = by_name(wanted.repository)
        return wanted, save.plan_existing(open_repository(repo), wanted, found), rows
    return wanted, save.plan_new(wanted, rows[0], found), rows


def preview_payload(roots: Roots, payload: dict[str, Any]) -> dict[str, Any]:
    """The diffs, rows and interface a save would write; or why it cannot."""
    try:
        wanted, plan, rows = _plan(roots, payload)
    except save.Refused as refused:
        return {"ok": False, "problems": refused.reasons}
    source = plan.after[plan.model_path] if plan.model_path else model_source(wanted)
    shown = preview.preview(wanted, source, rows)
    return {
        "ok": True,
        "diffs": plan.diffs(),
        "readers": plan.readers,
        "preview": asdict(shown),
    }


def forget_repositories() -> None:
    """Read the repository list again: a save adds or edits a module, and the
    list, built once, would answer ``No repository named`` for it until the app
    restarted."""
    importlib.invalidate_caches()
    all_repositories.cache_clear()
    _keys.cache_clear()
    _readers.cache_clear()


def save_payload(roots: Roots, payload: dict[str, Any]) -> dict[str, Any]:
    """Write the save, and say how to check it with the code now on disk.

    The check -- ruff, mypy, the test, the export, the wiki data -- takes tens
    of seconds, so it is not run here: ``check`` is the argv the caller runs as
    a job.
    """
    try:
        wanted, plan, _ = _plan(roots, payload)
    except save.Refused as refused:
        return {"ok": False, "problems": refused.reasons}
    written = save.write(plan)
    forget_repositories()
    test = next((path for path in written if path.name.startswith("test_")), None)
    return {
        "ok": True,
        "written": [path.as_posix() for path in written],
        "readers": plan.readers,
        "check": check_job.argv(
            plan.python, test, wanted.repository, str(payload["label"]),
            roots.sections, roots.archive,
        ),
    }


__all__ = [
    "Roots",
    "SectionRow",
    "page_context",
    "preview_payload",
    "save_payload",
    "section_rows",
]
