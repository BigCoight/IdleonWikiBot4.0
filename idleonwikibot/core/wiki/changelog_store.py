"""Stored changes: each build pair's comparison saved once, and every page drawn from it.

Comparing two builds is the one expensive step of a changelog: both captures
re-derived and every repository compared. Everything a reader sees -- the
nested ``Changelog/<build>`` page and the History slices drawn beside it -- is a
regrouping of that comparison: places, short names, joined tables, labels,
hidden fields, sentences, number templates, pictures. So the two are kept
apart:

- **A stored change** is one file per build pair (``<old>__<new>.json`` under
  :func:`root_of`), written by :func:`store` from the comparison and never
  edited by drawing. It holds the data comparison's touched repositories (raw
  values and whole rows, keyed by the comparison's own stable row key), the
  repositories held back on that pair with their reasons, each repository's row
  count on the older build, the names and rows the drawing looked up in the
  newer build, and the digest of the code that compared it.
- **Drawing** (:func:`draw`) builds the page from a stored change alone. It
  never reads a capture and never compares, so a restructure (a moved area, a
  joined table, a hidden or renamed field) redraws every build in seconds.

A stored change compared by other code (:attr:`Stored.code` differs from
:func:`core.store.fingerprint.code_digest`) is stale: :func:`stale` lists it,
and only those pairs are compared again.
"""

from __future__ import annotations

import json
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.diff import changelog
from idleonwikibot.core.diff.data import (
    MISSING,
    ExportDiff,
    FieldChange,
    RepoDiff,
    RowChange,
)
from idleonwikibot.core.diff.subjects import UNRESOLVED, Names
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.store.fingerprint import code_digest
from idleonwikibot.core.store.report import Changelog
from idleonwikibot.core.wiki import changelog_page
from idleonwikibot.core.wiki.picture_index import PictureIndex
from idleonwikibot.facts.registry import absent_from

#: The stored change's own layout. A file written at another is compared again.
FORMAT = 1

#: How a field one side lacks is written, since JSON has no absent value.
_ABSENT = {"$missing": True}


def root_of(exported_root: Path) -> Path:
    """Where the stored changes live: beside the exported builds, never inside one."""
    return exported_root.parent / "history" / "changes"


def file_name(old: str, new: str) -> str:
    return f"{old}__{new}.json"


@dataclass
class Stored:
    """One build pair's comparison, as drawing needs it and nothing more."""

    old: str
    new: str
    mode: str
    #: The code digest of the run that compared the pair.
    code: str
    diff: ExportDiff
    #: Repository -> why the pair's comparison of it cannot be trusted.
    held: dict[str, str]
    #: Each repository's row count on the older build, by class name.
    rows_before: dict[str, int]
    #: Builds whose problems were not recorded, so nothing could be held for them.
    unchecked: list[str] = field(default_factory=list)
    #: Every name the drawing looked up in the newer build (``item:<id>`` ...).
    names: dict[str, str] = field(default_factory=dict)
    #: The newer build's rows a ``name`` rule read: ``Folder/Repo -> key -> row``.
    rows: dict[str, dict[str, Any]] = field(default_factory=dict)
    format: int = FORMAT


class _Recorded:
    """A :class:`Names` that answers from another and remembers every answer."""

    def __init__(self, inner: Names) -> None:
        self.inner = inner
        self.said: dict[str, str] = {}

    def _kept(self, key: str, value: str) -> str:
        self.said[key] = value
        return value

    def item_name(self, internal: str) -> str:
        return self._kept(f"item:{internal}", self.inner.item_name(internal))

    def card_name(self, internal: str) -> str:
        return self._kept(f"card:{internal}", self.inner.card_name(internal))

    def recipe_at(self, tab: int, position: int) -> str:
        return self._kept(f"recipe:{tab}:{position}", self.inner.recipe_at(tab, position))

    def talent_at(self, index: int) -> str:
        return self._kept(f"talent:{index}", self.inner.talent_at(index))


class _Replayed:
    """A :class:`Names` answering from a stored change's names, the id where it holds none."""

    def __init__(self, said: Mapping[str, str]) -> None:
        self.said = said

    def item_name(self, internal: str) -> str:
        return self.said.get(f"item:{internal}", UNRESOLVED.item_name(internal))

    def card_name(self, internal: str) -> str:
        return self.said.get(f"card:{internal}", UNRESOLVED.card_name(internal))

    def recipe_at(self, tab: int, position: int) -> str:
        return self.said.get(f"recipe:{tab}:{position}", UNRESOLVED.recipe_at(tab, position))

    def talent_at(self, index: int) -> str:
        return self.said.get(f"talent:{index}", UNRESOLVED.talent_at(index))


class _ReadRows(dict[str, Any]):
    """One repository's rows that remembers which a ``name`` rule read."""

    def __init__(self, rows: Mapping[str, Any]) -> None:
        super().__init__(rows)
        self.read: dict[str, Any] = {}

    def get(self, key: str, default: Any = None) -> Any:
        if key in self:
            self.read[key] = self[key]
        return super().get(key, default)


def _touched(diff: ExportDiff) -> ExportDiff:
    """The comparison with only its touched repositories, each with only its touched rows."""
    repos = []
    for one in diff.touched:
        keys = {*one.added, *one.removed, *(row.key for row in one.changed)}
        repos.append(
            RepoDiff(
                name=one.name,
                category=one.category,
                added=list(one.added),
                removed=list(one.removed),
                changed=list(one.changed),
                unchanged=one.unchanged,
                only_in=one.only_in,
                rows={key: row for key, row in one.rows.items() if key in keys},
                order=[key for key in one.order if key in keys],
            )
        )
    return ExportDiff(diff.old_version, diff.new_version, repos)


def store(report: Changelog, names: Names) -> Stored:
    """The stored change of a comparison: the one step that reads both captures.

    Draws the page once to learn which names and rows it looks up in the newer
    build, so a redraw needs neither build again.

    Raises:
        ValueError: If the comparison holds no data comparison.
    """
    diff = report.result(Artefact.DATA)
    if not isinstance(diff, ExportDiff):
        raise ValueError(f"{report.old.label} -> {report.new.label} has no data comparison: {diff}")
    old, new = changelog_page.problems_of(report.old), changelog_page.problems_of(report.new)
    rows_before = changelog_page.row_counts(report.old)
    touched = [one.name for one in diff.repos if one.touched]
    bundle = b""
    if report.old.has_bundle and report.old.archive:
        bundle = report.old.archive.read_bundle(report.old.entry.sha256)
    held = changelog_page.held(
        touched, old or {}, new or {}, rows_before, changelog_page.row_counts(report.new),
        report.old.label, report.new.label,
        old_lacks=lambda fact: bool(bundle) and absent_from(fact, bundle),
    )
    stored = Stored(
        old=report.old.label,
        new=report.new.label,
        mode=report.mode,
        code=code_digest(),
        diff=_touched(diff),
        held=dict(held),
        rows_before=rows_before,
        unchecked=[one.label for one, found in ((report.old, old), (report.new, new)) if found is None],
    )
    recorded = _Recorded(names)
    export = {key: _ReadRows(rows) if isinstance(rows, dict) else rows
              for key, rows in report.new.read(Artefact.DATA).items()}
    _drawn(stored, None, recorded, export)
    stored.names = dict(sorted(recorded.said.items()))
    stored.rows = {key: dict(rows.read) for key, rows in export.items()
                   if isinstance(rows, _ReadRows) and rows.read}
    return stored


def _drawn(
    stored: Stored, pictures: PictureIndex | None, names: Names, export: Mapping[str, Any]
) -> changelog_page.Built:
    pages = changelog.build(stored.diff, None, stored.old, stored.new, value_limit=None, names=names)
    arrived = frozenset(one.name for one in stored.diff.repos if not stored.rows_before.get(one.name))
    built = changelog_page.data_page(
        pages, stored.diff, stored.held, export, pictures, arrived, names,
        changelog_page.places_with_rows(stored.rows_before),
    )
    built.unchecked = list(stored.unchecked)
    return built


def draw(stored: Stored, pictures: PictureIndex | None = None) -> changelog_page.Built:
    """The build's data page from its stored change alone: no capture read, nothing compared."""
    return _drawn(stored, pictures, _Replayed(stored.names), stored.rows)


# ----------------------------------------------------------------------
# on disk


def _value(value: Any) -> Any:
    return _ABSENT if value is MISSING else value


def _read_value(value: Any) -> Any:
    return MISSING if value == _ABSENT else value


def to_json(stored: Stored) -> dict[str, Any]:
    return {
        "format": stored.format,
        "old": stored.old,
        "new": stored.new,
        "mode": stored.mode,
        "code": stored.code,
        "held": stored.held,
        "unchecked": stored.unchecked,
        "rows_before": stored.rows_before,
        "names": stored.names,
        "rows": stored.rows,
        "repos": {
            one.name: {
                "category": one.category,
                "unchanged": one.unchanged,
                "only_in": one.only_in,
                "added": one.added,
                "removed": one.removed,
                "changed": [
                    [row.key, [[f.field, _value(f.before), _value(f.after)] for f in row.fields]]
                    for row in one.changed
                ],
                "rows": one.rows,
                "order": one.order,
            }
            for one in stored.diff.repos
        },
    }


def from_json(payload: Mapping[str, Any]) -> Stored:
    repos = [
        RepoDiff(
            name=name,
            category=one["category"],
            added=list(one["added"]),
            removed=list(one["removed"]),
            changed=[
                RowChange(key, tuple(FieldChange(f, _read_value(b), _read_value(a)) for f, b, a in fields))
                for key, fields in one["changed"]
            ],
            unchanged=one["unchanged"],
            only_in=one["only_in"],
            rows=dict(one["rows"]),
            order=list(one["order"]),
        )
        for name, one in payload["repos"].items()
    ]
    return Stored(
        old=payload["old"],
        new=payload["new"],
        mode=payload["mode"],
        code=payload["code"],
        diff=ExportDiff(payload["old"], payload["new"], repos),
        held=dict(payload["held"]),
        rows_before=dict(payload["rows_before"]),
        unchecked=list(payload["unchecked"]),
        names=dict(payload["names"]),
        rows={key: dict(rows) for key, rows in payload["rows"].items()},
        format=payload["format"],
    )


def save(root: Path, stored: Stored) -> Path:
    root.mkdir(parents=True, exist_ok=True)
    path = root / file_name(stored.old, stored.new)
    text = json.dumps(to_json(stored), ensure_ascii=False, separators=(",", ":"))
    path.write_text(text + "\n", encoding="utf-8", newline="\n")
    return path


def load(root: Path, old: str, new: str) -> Stored | None:
    """The pair's stored change, or ``None`` where none is stored."""
    path = root / file_name(old, new)
    if not path.is_file():
        return None
    return from_json(json.loads(path.read_text(encoding="utf-8")))


def kept(report: Changelog, names: Names, root: Path) -> Stored:
    """Compare once and store: the stored change of ``report``, saved under ``root``."""
    stored = store(report, names)
    save(root, stored)
    return stored


def stale(stored: Stored | None) -> str | None:
    """Why a stored change must be compared again, or ``None`` when it stands."""
    if stored is None:
        return "no stored change"
    if stored.format != FORMAT:
        return f"stored at layout {stored.format}, and this code writes {FORMAT}"
    if stored.code != code_digest():
        return "compared by other code (its models, repositories, facts or overrides differ)"
    return None
