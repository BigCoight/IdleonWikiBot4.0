"""The labelling screen: a game table into a repository, by clicking.

The page reads one section of one build -- ``generated/sections/<label>/``,
which a capture does not archive -- measures its shape and offers the presets
it fits (:mod:`core.tools.labelling.shapes`), with each column's analysis from
:mod:`core.tools.labelling.evidence`, and either blank labels (a table nothing
reads) or an existing repository's labels as its files declare them. A changed
shape posts back for its rows and columns. Preview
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
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.tools.labelling import check_job, evidence, preview, save, shapes
from idleonwikibot.core.tools.labelling.existing import Opened, open_repository
from idleonwikibot.core.tools.labelling.labels import (
    BONUS_SHAPES,
    BONUS_VERDICTS,
    ROUTE_VERDICTS,
    TYPES,
    ColumnLabel,
    TableLabels,
    from_json,
    shape_from_json,
)
from idleonwikibot.core.tools.labelling.render import model_source
from idleonwikibot.paths import PACKAGE_ROOT
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.registry import (
    all_repositories,
    by_name,
    walked_repositories,
)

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
    """One section in the list the screen opens from, read as its likeliest shape."""

    name: str
    #: The section's levels, e.g. ``4 x 10-26 x 2``.
    dimensions: str
    #: The likeliest preset, and the rows and columns it reads.
    preset: str
    rows: int
    width: int
    #: The repositories reading it, by class name; empty for a table nothing reads.
    read_by: list[str]


def section_rows(roots: Roots, label: str) -> list[SectionRow]:
    """Every section of a build a preset fits, and which repositories read each."""
    readers: dict[str, list[str]] = {}
    for repo in all_repositories():
        for name in repo.sections:
            readers.setdefault(name, []).append(repo.__name__)
    found = []
    for path in generated_files.json_files(roots.sections / label):
        if path.stem.startswith("_"):
            continue
        data = json.loads(generated_files.read_bytes(path))
        offered = shapes.presets(data)
        try:
            rows = shapes.rows(data, offered[0]) if offered else None
        except shapes.ShapeError:
            rows = None
        if rows is None:
            continue
        found.append(
            SectionRow(
                path.stem,
                dimensions(shapes.dimensions(data)),
                offered[0].preset,
                len(rows),
                max((len(one.cells) for one in rows), default=0),
                sorted(readers.get(path.stem, [])),
            )
        )
    return found


def dimensions(levels: list[shapes.Level]) -> str:
    """A section's levels as sizes, outermost first: ``4 x 10-26 x 2``."""
    sizes = [
        str(one.smallest) if one.smallest == one.largest else f"{one.smallest}-{one.largest}"
        for one in levels
        if one.kind != "value"
    ]
    return " x ".join(sizes) or "one value"


def section_data(roots: Roots, label: str, section: str) -> Any:
    """One section, as the extractor wrote it.

    Raises:
        KeyError: If the build has no such section.
    """
    path = roots.sections / label / f"{section}.json"
    if not generated_files.exists(path):
        raise KeyError(
            f"{label} has no section {section!r} under {roots.sections}. "
            f"Run `extract --version {label}` if the build is not extracted."
        )
    return json.loads(generated_files.read_bytes(path))


@lru_cache(maxsize=4)
def _keys(repo_root: str) -> tuple[dict[str, frozenset[str]], frozenset[str]]:
    return evidence.repository_keys(Path(repo_root))


@lru_cache(maxsize=4)
def _readers(label: str, exported_root: str) -> dict[str, list[str]] | None:
    return evidence.column_readers(label, Path(exported_root))


def section_evidence(
    roots: Roots, label: str, section: str, shape: shapes.Shape, rows: list[shapes.Row]
) -> evidence.SectionEvidence:
    """The analysis of every column of the rows ``shape`` reads from one section."""
    keys, named, readers = preparing.ready(
        "label-evidence",
        (str(roots.exported), label),
        f"Reading the repositories of {label} and the handlers that read its tables",
        lambda: (*_keys(str(roots.exported / label / "repo")), _readers(label, str(roots.exported))),
        expected=6.0,
    )
    return evidence.section_evidence(
        section, [one.cells for one in rows], keys, named, readers, shape,
    )


def shaped(roots: Roots, label: str, section: str, shape: shapes.Shape) -> dict[str, Any]:
    """The rows and column analysis one shape reads, as the page draws them.

    Raises:
        ShapeError: If the section is not that shape.
    """
    rows = shapes.rows(section_data(roots, label, section), shape)
    found = section_evidence(roots, label, section, shape, rows)
    return {
        "shape": asdict(shape),
        "evidence": asdict(found),
        "rows": [
            {"place": list(one.place), "cells": [evidence.text(cell) for cell in one.cells]}
            for one in rows[:ROWS_SHOWN]
        ],
    }


def rows_payload(roots: Roots, payload: dict[str, Any]) -> dict[str, Any]:
    """The rows and columns of a shape the page changed to; or why it does not fit."""
    shape = shape_from_json(payload.get("shape") or {})
    try:
        return {"ok": True, **shaped(roots, str(payload["label"]), str(payload["section"]), shape)}
    except shapes.ShapeError as error:
        return {"ok": False, "problems": [str(error)]}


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
    data = section_data(roots, label, section)
    offered = shapes.presets(data)
    shape = opened.labels.shape if opened else (offered[0] if offered else shapes.Shape())
    try:
        drawn = shaped(roots, label, section, shape)
    except shapes.ShapeError as error:
        drawn = {"shape": asdict(shape), "evidence": None, "rows": [], "problem": str(error)}
    width = drawn["evidence"]["width"] if drawn["evidence"] else 0
    if opened is not None:
        labels = opened.labels
        declared = {one.index for one in labels.columns}
        labels.columns = sorted(
            [
                *labels.columns,
                *(ColumnLabel(index=i, exported=False) for i in range(width) if i not in declared),
            ],
            key=lambda one: one.index,
        )
    else:
        labels = TableLabels(
            name="",
            section=section,
            width=width,
            columns=[ColumnLabel(index=i) for i in range(width)],
            shape=shape,
        )
    return {
        "label": label,
        "section": section,
        "mode": "existing" if opened else "new",
        "read_by": read_by,
        "labels": labels.as_json(),
        **drawn,
        "dimensions": [asdict(one) for one in shapes.dimensions(data)],
        "presets": [asdict(one) for one in offered],
        "generated_build": opened.generated_build if opened else True,
        "build_source": opened.build_source if opened else "",
        "other_fields": opened.other_fields if opened else [],
        "choices": {
            "types": list(TYPES),
            "bonus_verdicts": list(BONUS_VERDICTS),
            "bonus_shapes": list(BONUS_SHAPES),
            "route_verdicts": list(ROUTE_VERDICTS),
            "areas": _areas(),
            "presets": list(shapes.PRESETS),
            "separators": list(shapes.SEPARATORS),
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


def _plan(
    roots: Roots, payload: dict[str, Any]
) -> tuple[TableLabels, save.SavePlan, list[shapes.Row]]:
    """The labels a page posted, and the save they plan."""
    label = str(payload["label"])
    wanted = from_json(payload["labels"])
    data = section_data(roots, label, wanted.section)
    try:
        rows = shapes.rows(data, wanted.shape)
    except shapes.ShapeError as error:
        raise save.Refused([str(error)]) from None
    analysed = section_evidence(roots, label, wanted.section, wanted.shape, rows)
    found = {one.index: one for one in analysed.columns}
    if payload.get("mode") == "existing":
        repo: type[AnyRepository] = by_name(wanted.repository)
        return wanted, save.plan_existing(open_repository(repo), wanted, found), rows
    return wanted, save.plan_new(wanted, data, found), rows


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
    walked_repositories.cache_clear()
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
    "dimensions",
    "page_context",
    "preview_payload",
    "rows_payload",
    "save_payload",
    "section_rows",
]
