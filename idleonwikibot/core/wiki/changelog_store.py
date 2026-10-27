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
  values and whole rows, keyed by the comparison's own stable row key), both
  builds' recorded problems and row counts, the unread code facts the older
  build's code does not hold, the names and rows the drawing looked up in the
  newer build, and the digest of the code that compared it.
- **Drawing** (:func:`draw`) builds the page from a stored change alone,
  holding back the repositories :func:`changelog_page_held` names. It never
  reads a capture and never compares, so a restructure (a moved area, a joined
  table, a hidden or renamed field, a hold rule) redraws every build in
  seconds.

**A stored change stands until it is compared again on purpose.** The code
digest it records is shown, never used to discard it: every drawn-layer edit
changes the digest, and a restructure must not cost a re-comparison of every
pair. A change to what is compared (a model, a fact, the comparison itself) is
re-compared with ``wiki-changes --backfill --recompare``.
"""

from __future__ import annotations

import json
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.diff.changelog.patch import build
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
from idleonwikibot.core.wiki.changelog_page.held import UNREAD_FACT
from idleonwikibot.core.wiki.changelog_page.held import held as changelog_page_held
from idleonwikibot.core.wiki.changelog_page.page import (
    Built,
    data_page,
    places_with_rows,
    problems_of,
    row_counts,
)
from idleonwikibot.core.wiki.picture_index import PictureIndex
from idleonwikibot.facts.registry import absent_from
from idleonwikibot.repos._core.overrides import wiki_names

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
    #: Each repository's row count on each build, by class name.
    rows_before: dict[str, int]
    rows_after: dict[str, int] = field(default_factory=dict)
    #: Each build's recorded problems by repository; ``None`` where it kept none.
    problems_before: dict[str, list[str]] | None = None
    problems_after: dict[str, list[str]] | None = None
    #: The code facts the older build failed to read whose anchors its code lacks.
    absent_before: list[str] = field(default_factory=list)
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

    def _kept(self, key: str, ask: Callable[[], str], otherwise: Callable[[], str]) -> str:
        # A build that cannot answer (an early-access build lacking the section
        # a name is read from) is written with the id, as an unresolved build is.
        try:
            value = ask()
        except Exception:  # noqa: BLE001 - a name is a nicety; the id stands in
            value = otherwise()
        self.said[key] = value
        return value

    def item_name(self, internal: str) -> str:
        return self._kept(f"item:{internal}", lambda: self.inner.item_name(internal),
                          lambda: UNRESOLVED.item_name(internal))

    def card_name(self, internal: str) -> str:
        return self._kept(f"card:{internal}", lambda: self.inner.card_name(internal),
                          lambda: UNRESOLVED.card_name(internal))

    def recipe_at(self, tab: int, position: int) -> str:
        return self._kept(f"recipe:{tab}:{position}", lambda: self.inner.recipe_at(tab, position),
                          lambda: UNRESOLVED.recipe_at(tab, position))

    def talent_at(self, index: int) -> str:
        return self._kept(f"talent:{index}", lambda: self.inner.talent_at(index),
                          lambda: UNRESOLVED.talent_at(index))


class _Replayed:
    """A :class:`Names` answering from a stored change's names, the id where it holds none.

    **The wiki's names are applied here, at drawing** (``item_tables.toml``'s
    renames, as :meth:`core.wiki.source.Source.named` applies them): a page the
    wiki renames (``Witch Hat (Halloween 2026)``) is drawn under its new title
    without comparing a single pair again.
    """

    def __init__(self, said: Mapping[str, str]) -> None:
        self.said = said

    def item_name(self, internal: str) -> str:
        return wiki_names().get(f"item:{internal}") or self.said.get(f"item:{internal}", UNRESOLVED.item_name(internal))

    def card_name(self, internal: str) -> str:
        return wiki_names().get(f"item:{internal}") or self.said.get(f"card:{internal}", UNRESOLVED.card_name(internal))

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
    old, new = problems_of(report.old), problems_of(report.new)
    bundle = b""
    if report.old.has_bundle and report.old.archive:
        bundle = report.old.archive.read_bundle(report.old.entry.sha256)
    unread = {
        found.group(1)
        for lines in (old or {}).values()
        for line in lines
        if (found := UNREAD_FACT.search(line))
    }
    stored = Stored(
        old=report.old.label,
        new=report.new.label,
        mode=report.mode,
        code=code_digest(),
        diff=_touched(diff),
        rows_before=row_counts(report.old),
        rows_after=row_counts(report.new),
        problems_before=old,
        problems_after=new,
        absent_before=sorted(fact for fact in unread if bundle and absent_from(fact, bundle)),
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
) -> Built:
    pages = build(stored.diff, None, stored.old, stored.new, value_limit=None, names=names)
    touched = [one.name for one in stored.diff.repos]
    absent = frozenset(stored.absent_before)
    held = changelog_page_held(
        touched, stored.problems_before or {}, stored.problems_after or {}, stored.rows_before,
        stored.rows_after, stored.old, stored.new, old_lacks=lambda fact: fact in absent,
    )
    arrived = frozenset(name for name in touched if not stored.rows_before.get(name))
    built = data_page(
        pages, stored.diff, held, export, pictures, arrived, names,
        places_with_rows(stored.rows_before),
    )
    built.unchecked = [
        label for label, found in ((stored.old, stored.problems_before), (stored.new, stored.problems_after))
        if found is None
    ]
    return built


def draw(stored: Stored, pictures: PictureIndex | None = None) -> Built:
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
        "rows_before": stored.rows_before,
        "rows_after": stored.rows_after,
        "problems_before": stored.problems_before,
        "problems_after": stored.problems_after,
        "absent_before": stored.absent_before,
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
        rows_before=dict(payload["rows_before"]),
        rows_after=dict(payload["rows_after"]),
        problems_before=payload["problems_before"],
        problems_after=payload["problems_after"],
        absent_before=list(payload["absent_before"]),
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
    """Why a stored change cannot be drawn, or ``None`` when it stands.

    Other code having compared it is not a reason (see the module's note):
    :func:`compared_by_other_code` says so, and the caller decides.
    """
    if stored is None:
        return "no stored change"
    if stored.format != FORMAT:
        return f"stored at layout {stored.format}, and this code writes {FORMAT}"
    return None


def compared_by_other_code(stored: Stored) -> bool:
    """Whether the code that compared the pair differs from this checkout's."""
    return stored.code != code_digest()
