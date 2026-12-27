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
pair. A change to what is compared (a model, the comparison itself) is
re-compared with ``wiki-changes --backfill --recompare``: only the pairs a
repository's code moved for are read again (:mod:`core.diff.fingerprints`),
and only the repositories that moved are compared (:func:`compared_again`).
"""

from __future__ import annotations

import json
from collections.abc import Callable, Collection, Iterable, Mapping
from dataclasses import replace
from pathlib import Path
from typing import Any

from idleonwikibot.core.diff import fingerprints
from idleonwikibot.core.diff.changelog.patch import build
from idleonwikibot.core.diff.data import (
    MISSING,
    ExportDiff,
    RepoDiff,
)
from idleonwikibot.core.diff.stored_change import (
    ABSENT,
    FORMAT,
    Stored,
    file_name,
    load,
)
from idleonwikibot.core.diff.subjects import UNRESOLVED, Names
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import ArchivedVersion
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.store.fingerprint import code_digest
from idleonwikibot.core.store.report import Changelog, Comparison
from idleonwikibot.core.wiki.changelog_page.already_held import already_held, without_held
from idleonwikibot.core.wiki.changelog_page.held import UNREAD_FACT, without_unread
from idleonwikibot.core.wiki.changelog_page.held import held as changelog_page_held
from idleonwikibot.core.wiki.changelog_page.page import (
    Built,
    data_page,
    places_with_rows,
    problems_of,
    row_counts,
)
from idleonwikibot.facts._core.registry import absent_from
from idleonwikibot.repos._core.overrides import wiki_names
from idleonwikibot.repos._core.renamed import current_keyed
from idleonwikibot.views.picture_index import PictureIndex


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

    def __init__(self, said: Mapping[str, str], later: Mapping[str, str]) -> None:
        self.said = said
        self.later = later

    def item_name(self, internal: str) -> str:
        said = wiki_names().get(f"item:{internal}") or self.said.get(f"item:{internal}", UNRESOLVED.item_name(internal))
        return self.later.get(internal, said) if said == internal else said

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
    bundle, newer = (
        side.archive.read_bundle(side.entry.sha256) if side.has_bundle and side.archive else b""
        for side in (report.old, report.new))
    unread = {
        found.group(1)
        for lines in (old or {}).values()
        for line in lines
        if (found := UNREAD_FACT.search(line))
    }
    rows = fingerprints.rows_of(current_keyed(report.old.data().values), current_keyed(report.new.data().values))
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
        existed_before=already_held(diff, row_counts(report.old), bundle, newer) if bundle and newer else None,
        rows_digests=rows,
        code_digests=fingerprints.code_of(rows),
    )
    recorded = _Recorded(names)
    export = {key: _ReadRows(rows) for key, rows in report.new.data().values.items()}
    _drawn(stored, None, recorded, export)
    stored.names = dict(sorted(recorded.said.items()))
    stored.rows = {key: dict(rows.read) for key, rows in export.items()
                   if rows.read}
    return stored


def _drawn(
    stored: Stored, pictures: PictureIndex | None, names: Names, export: Mapping[str, Any]
) -> Built:
    touched = [one.name for one in stored.diff.repos]
    absent = frozenset(stored.absent_before)
    held, unread = changelog_page_held(
        touched, stored.problems_before or {}, stored.problems_after or {}, stored.rows_before,
        stored.rows_after, stored.old, stored.new, old_lacks=lambda fact: fact in absent,
    )
    diff, unnamed = without_unread(stored.diff, unread)
    held |= unnamed
    diff, emptied = without_held(diff, stored.existed_before or {})
    held |= dict.fromkeys(emptied, "the older build already held its data")
    pages = build(diff, None, stored.old, stored.new, limit=None, value_limit=None, names=names)
    arrived = frozenset(name for name in touched if not stored.rows_before.get(name))
    built = data_page(
        pages, diff, held, export, pictures, arrived, names,
        places_with_rows(stored.rows_before), {**stored.rows_before, **stored.rows_after},
    )
    built.unchecked = [
        label for label, found in ((stored.old, stored.problems_before), (stored.new, stored.problems_after))
        if found is None
    ]
    return built


def with_older_checked(
    root: Path, stored: Stored, old: ArchivedVersion, new: ArchivedVersion, archive: Archive
) -> Stored:
    """``stored`` saying which of its new rows the older build held, read from both builds' bundles
    and saved where it did not say yet. Unchanged where a bundle is not archived."""
    if stored.existed_before is not None or not (old.has_bundle and new.has_bundle):
        return stored
    bundle, newer = ((one.archive or archive).read_bundle(one.entry.sha256) for one in (old, new))
    said = replace(stored, existed_before=already_held(stored.diff, stored.rows_before, bundle, newer))
    save(root, said)
    return said


def draw(stored: Stored, pictures: PictureIndex | None = None, later: Mapping[str, str] | None = None) -> Built:
    """The build's data page from its stored change alone: no capture read, nothing compared.

    ``later`` is the name a later build gives an item, by its id, for one this build could not name.
    """
    return _drawn(stored, pictures, _Replayed(stored.names, later or {}), stored.rows)


# ----------------------------------------------------------------------
# on disk


def _value(value: Any) -> Any:
    return ABSENT if value is MISSING else value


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
        "held_before": stored.existed_before,
        "names": stored.names,
        "rows": stored.rows,
        "rows_digests": stored.rows_digests,
        "code_digests": stored.code_digests,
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


def save(root: Path, stored: Stored) -> Path:
    root.mkdir(parents=True, exist_ok=True)
    path = root / file_name(stored.old, stored.new)
    text = json.dumps(to_json(stored), ensure_ascii=False, separators=(",", ":"))
    path.write_text(text + "\n", encoding="utf-8", newline="\n")
    return path


def kept(report: Changelog, names: Names, root: Path) -> Stored:
    """Compare once and store: the stored change of ``report``, saved under ``root``."""
    stored = store(report, names)
    save(root, stored)
    return stored


def compared_again(
    old: ArchivedVersion, new: ArchivedVersion, previous: Stored, moved: Collection[str], names: Names, root: Path,
    others: bool = True,
) -> tuple[Stored, frozenset[str]]:
    """A stored pair with the repositories that moved compared afresh, saved under ``root``; and which those were.

    Args:
        moved: The repositories whose code moved (:func:`fingerprints.moved`).
        others: Compare each other repository whose rows moved too, as one that reads a moved one's rows does.
            Without it every other repository keeps all the pair recorded of it.
    """
    before, after = current_keyed(old.data().values), current_keyed(new.data().values)
    rows = fingerprints.rows_of(before, after)
    again = frozenset(moved)
    if others:
        again |= {name for name in {*rows, *previous.rows_digests} if rows.get(name) != previous.rows_digests.get(name)}
    diff = fingerprints.compared(before, after, previous.diff, again)
    made = Comparison(artefact=Artefact.DATA, title="DATA", body="", needs_attention=diff.needs_attention, result=diff)
    stored = store(Changelog(old=old, new=new, comparisons=[made], mode=previous.mode), names)
    if not others:
        def merged[T](was: Mapping[str, T], now: Mapping[str, T]) -> dict[str, T]:
            return {**{name: one for name, one in was.items() if name not in again},
                    **{name: one for name, one in now.items() if name in again}}

        stored = replace(
            stored,
            rows_before=merged(previous.rows_before, stored.rows_before),
            rows_after=merged(previous.rows_after, stored.rows_after),
            problems_before=merged(previous.problems_before or {}, stored.problems_before or {}),
            problems_after=merged(previous.problems_after or {}, stored.problems_after or {}),
            absent_before=sorted({*previous.absent_before, *stored.absent_before}),
            existed_before=None,
            rows_digests=merged(previous.rows_digests, stored.rows_digests),
            code_digests=merged(previous.code_digests, stored.code_digests),
        )
    save(root, stored)
    return stored, again


#: A pair to compare: both builds, why, and the repositories of it to compare (none for every one).
type Pending = tuple[ArchivedVersion, ArchivedVersion, str, frozenset[str]]


def pending(
    pairs: Iterable[tuple[ArchivedVersion, ArchivedVersion]], root: Path, recompare: Collection[str] | None = None,
) -> list[Pending]:
    """The pairs no stored change answers, and with ``recompare`` those holding a repository whose code moved.

    No capture is read to say so. ``recompare`` is the names or patterns to look at, every repository where it is
    empty; ``None`` compares no stored pair again.
    """
    found: list[Pending] = []
    for old, new in pairs:
        stored = load(root, old.label, new.label)
        if (why := stale(stored)) is not None:
            found.append((old, new, why, frozenset()))
        elif stored is not None and recompare is not None and (moved := fingerprints.moved(stored.code_digests, recompare)):
            found.append((old, new, f"{len(moved)} repositories to compare again", moved))
    return found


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
