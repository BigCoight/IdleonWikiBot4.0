"""Compare two versions' exported data.

This is the changelog: not which sections exist, but which rows moved and which
of their fields moved. A stamp's cost curve changing is one number in one field
of one row, and finding it by eye across 4,700 rows is not realistic.

Works on the keyed export, so rows are matched by name rather than by position:
the game inserts rows mid-array, and matching by position would report every row
after an insertion as changed, noise that hides the one row that really did.
"""

from __future__ import annotations

import json
from collections.abc import Mapping
from dataclasses import dataclass, field
from difflib import SequenceMatcher
from pathlib import Path
from typing import TypeIs

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.store import generated_files
from idleonwikibot.models._core.exported_data import ExportedRow, exported_rows
from idleonwikibot.repos._core.renamed import current_keyed

#: One repository's exported rows, by row key.
type Rows = Mapping[str, ExportedRow]
#: A merged keyed export: ``Category/RepoName -> rows``.
type Keyed = Mapping[str, Rows]
type Side = Json | _Missing


class _Missing:
    """A field one side of a comparison does not have at all.

    Distinct from ``None``, and the distinction matters. A field this build's
    models gained is absent on the old side and usually ``None`` on the new one,
    and comparing those two as equal reported the row as changed while showing
    nothing under it -- 18,311 asset rows across one capture pair, every one of
    them a blank entry. A row that says it changed must say what changed.
    """

    def __repr__(self) -> str:
        return "(no such field)"


#: The one instance, so a caller can test for it with ``is``.
MISSING = _Missing()


def missing(value: Json | _Missing) -> TypeIs[_Missing]:
    """Whether a compared side is :data:`MISSING`: it has no such field."""
    return isinstance(value, _Missing)


@dataclass(frozen=True, slots=True)
class FieldChange:
    """One field of one row."""

    field: str
    before: Json | _Missing
    after: Json | _Missing

    @property
    def shape_only(self) -> bool:
        """Whether this says the two sides had different fields, not values.

        Not a change the game made: it is this project's models gaining or
        losing a field between two captures. Counted rather than hidden, because
        the whole point is being able to tell the two apart.
        """
        return self.before is MISSING or self.after is MISSING

    def describe(self) -> str:
        return f"{self.field}: {_short(self.before)} -> {_short(self.after)}"


@dataclass(frozen=True, slots=True)
class RowChange:
    """One row whose fields moved."""

    key: str
    fields: tuple[FieldChange, ...]


@dataclass
class RepoDiff:
    """What changed in one repository."""

    name: str
    category: str = ""
    added: list[str] = field(default_factory=list)
    removed: list[str] = field(default_factory=list)
    changed: list[RowChange] = field(default_factory=list)
    unchanged: int = 0
    #: Set when the repository is present in only one of the two versions.
    only_in: str = ""
    #: Row key -> the whole row, from whichever side has it, for every key this
    #: reports. Two things need it and neither can be answered from the field
    #: list alone: naming a row -- `A0` is the Green Mushroom card, and a report
    #: that only says `A0` makes its reader look the card up -- and saying what
    #: a *new* row is, which is the one thing 387 `new` rows did not say.
    #: Which field carries the name is the model's to declare, so that decision
    #: is made a layer up, in `diff.presentation`.
    rows: dict[str, ExportedRow] = field(default_factory=dict)
    #: Every key in the order the game keeps them, new version first and any
    #: key only the old one had in its own place. Sorting a report
    #: alphabetically puts `A0, A1, A10, A11` in that order, which is nobody's
    #: order; the export is already in the game's.
    order: list[str] = field(default_factory=list)

    @property
    def touched(self) -> bool:
        return bool(self.added or self.removed or self.changed or self.only_in)

    def summary(self) -> str:
        if self.only_in:
            return f"{self.name}: only in {self.only_in}"
        parts = []
        if self.added:
            parts.append(f"+{len(self.added)}")
        if self.removed:
            parts.append(f"-{len(self.removed)}")
        if self.changed:
            parts.append(f"~{len(self.changed)}")
        return f"{self.name}: {' '.join(parts) or 'no change'}"


@dataclass
class ExportDiff:
    """What changed across every repository."""

    old_version: str
    new_version: str
    repos: list[RepoDiff] = field(default_factory=list)

    @property
    def touched(self) -> list[RepoDiff]:
        return [repo for repo in self.repos if repo.touched]

    @property
    def needs_attention(self) -> bool:
        return bool(self.touched)

    def render(self, limit: int = 20, fields: bool = True) -> str:
        lines = [f"Data: {self.old_version} -> {self.new_version}", ""]
        touched = self.touched
        if not touched:
            lines.append("No rows changed in any repository.")
            return "\n".join(lines)

        lines.append(f"{len(touched)} of {len(self.repos)} repositories changed")
        lines.append("")
        for repo in touched:
            lines.append(repo.summary())
            for key in repo.added[:limit]:
                lines.append(f"    + {key}")
            if len(repo.added) > limit:
                lines.append(f"    + ... and {len(repo.added) - limit} more")
            for key in repo.removed[:limit]:
                lines.append(f"    - {key}")
            if len(repo.removed) > limit:
                lines.append(f"    - ... and {len(repo.removed) - limit} more")
            for row in repo.changed[:limit]:
                lines.append(f"    ~ {row.key}")
                if fields:
                    lines.extend(f"        {c.describe()}" for c in row.fields)
            if len(repo.changed) > limit:
                lines.append(f"    ~ ... and {len(repo.changed) - limit} more")
            lines.append("")
        return "\n".join(lines)


def _short(value: Json | _Missing, width: int = 60) -> str:
    if isinstance(value, _Missing):
        return repr(value)
    text = json.dumps(value, ensure_ascii=False) if not isinstance(value, str) else value
    text = text.replace("\n", " ")
    return text if len(text) <= width else text[: width - 1] + "…"


def _keyed_exports(version: str, exported_root: Path) -> dict[str, Path]:
    """Every keyed export for a version, as ``Category/RepoName -> path``.

    Keyed on the path relative to ``repo/`` rather than on the bare stem,
    because the stem loses the category and some categories are two deep:
    ``Misc/Equinox/EquinoxChallengeRepo`` would otherwise arrive as
    ``EquinoxChallengeRepo`` with a category of ``Equinox``. The archive stores
    the same keys, so a comparison reads the same either side.
    """
    root = exported_root / version / "repo"
    if not generated_files.place(root).is_dir():
        raise FileNotFoundError(
            f"No export for version {version}: {root}\n"
            f"Write it first:\n    python -m idleonwikibot export --version {version}"
        )
    return {
        path.relative_to(root).with_suffix("").as_posix(): path
        for path in generated_files.json_files(root, recursive=True)
    }


def load_keyed(version: str, exported_root: Path) -> dict[str, dict[str, ExportedRow]]:
    """A version's whole keyed export, as ``Category/RepoName -> rows``.

    This is the shape the archive stores, so one comparison serves both a
    live ``exported/<v>/repo/`` tree and an archived ``data.json``.

    Raises:
        FileNotFoundError: If that version was never exported.
    """
    return {
        key: exported_rows(generated_files.read_text(path))
        for key, path in _keyed_exports(version, exported_root).items()
    }


def split_key(key: str) -> tuple[str, str]:
    """``"Worlds/6/JadeEmporiumUpgradeRepo"`` into its category and its name."""
    category, _, name = key.rpartition("/")
    return category, name


def _bodies(keys: list[str], old: Rows, new: Rows) -> dict[str, ExportedRow]:
    """Each key's whole row, preferring the new version's copy of it.

    A removed row has no new copy, so the old one is what there is; a row that
    changed is reported under the new one, which is what a reader is looking at.
    """
    return {key: new[key] if key in new else old[key] for key in keys if key in old or key in new}


#: A removed row of a table keyed by position keeps its old position under this prefix,
#: so it is never taken for the new row now at that position.
OLD_POSITION = "old "


def _positional(*sides: Rows) -> bool:
    """Whether every key on both sides is a position (``"0"``, ``"1"``, ...)."""
    return all(key.isdigit() for side in sides for key in side) and any(sides)


def _position_fields(*sides: Rows) -> frozenset[str]:
    """The fields that hold their row's position on every row of both sides (``index``)."""
    rows = [(key, row) for side in sides for key, row in side.items()]
    if not rows:
        return frozenset()
    names = set.intersection(*(set(row) for _, row in rows))
    return frozenset(name for name in names if all(str(row[name]) == key for key, row in rows))


def _content(row: ExportedRow, positions: frozenset[str]) -> ExportedRow:
    """A row without the fields that only repeat its position."""
    if not positions:
        return row
    return {name: value for name, value in row.items() if name not in positions}


def _alike(old: ExportedRow, new: ExportedRow) -> float:
    """The share of fields two rows hold equal, from 0 to 1."""
    names = set(old) | set(new)
    return sum(old.get(one, MISSING) == new.get(one, MISSING) for one in names) / len(names) if names else 1.0


def aligned(old: Rows, new: Rows, positions: frozenset[str] = frozenset()) -> dict[str, str]:
    """Which old row each new row is, for a table keyed by position: new key -> old key.

    Rows are paired by their content, not their position, so a row the game
    inserts mid-list is one new row and the rows after it are unchanged. A run
    of differing rows as long on both sides is paired by position (renamed in
    place); in a run that grew or shrank, a row pairs with the next one holding
    at least half its fields equal, and the rest are new or removed.
    """
    olds = [(key, _content(old[key], positions)) for key in old]
    news = [(key, _content(new[key], positions)) for key in new]
    said = [json.dumps(row, sort_keys=True, default=str) for _, row in olds]
    says = [json.dumps(row, sort_keys=True, default=str) for _, row in news]
    pairs: dict[str, str] = {}
    for kind, i1, i2, j1, j2 in SequenceMatcher(None, said, says, autojunk=False).get_opcodes():
        if kind == "equal" or (kind == "replace" and i2 - i1 == j2 - j1):
            pairs.update((news[j][0], olds[i][0]) for i, j in zip(range(i1, i2), range(j1, j2), strict=True))
        elif kind == "replace":
            at = j1
            for i in range(i1, i2):
                best = _closest(olds[i][1], news, at, j2)
                if best is not None:
                    pairs[news[best][0]] = olds[i][0]
                    at = best + 1
    return pairs


def _closest(row: ExportedRow, news: list[tuple[str, ExportedRow]], start: int, end: int) -> int | None:
    """The first of ``news[start:end]`` most like ``row``, if it holds at least half its fields equal."""
    best, score = None, -1.0
    for at in range(start, end):
        alike = _alike(row, news[at][1])
        if alike > score:
            best, score = at, alike
    return best if score >= 0.5 else None


def _realigned(old: Rows, new: Rows) -> tuple[dict[str, ExportedRow], frozenset[str]]:
    """``old`` under the keys of the new rows they are, and the table's position fields.

    A table keyed by anything but position is returned as it is.
    """
    if not _positional(old, new):
        return dict(old), frozenset()
    positions = _position_fields(old, new)
    pairs = aligned(old, new, positions)
    paired = set(pairs.values())
    out = {new_key: old[old_key] for new_key, old_key in pairs.items()}
    out.update((OLD_POSITION + key, row) for key, row in old.items() if key not in paired)
    return out, positions


def diff_repo(name: str, old: Rows, new: Rows, category: str = "") -> RepoDiff:
    """Compare one repository's keyed rows.

    **A table keyed by position is aligned by content first** (:func:`aligned`):
    the game inserts and drops rows mid-list, and comparing by position would
    report every row after one as changed. A field that only repeats the row's
    position is not a change when the row moved.
    """
    result = RepoDiff(name=name, category=category)
    old, positions = _realigned(old, new)

    result.added = sorted(set(new) - set(old))
    result.removed = sorted(set(old) - set(new))
    result.order = list(new) + [key for key in old if key not in new]

    for key in sorted(set(old) & set(new)):
        before, after = old[key], new[key]
        if before == after or (positions and _content(before, positions) == _content(after, positions)):
            result.unchanged += 1
            continue
        changes: list[FieldChange] = []
        for name_ in sorted(set(before) | set(after)):
            was = before.get(name_, MISSING)
            now = after.get(name_, MISSING)
            if name_ in positions:
                continue
            if was != now or was is MISSING or now is MISSING:
                changes.append(FieldChange(name_, was, now))
        result.changed.append(RowChange(key, tuple(changes)))
    result.rows = _bodies(
        result.added + result.removed + [row.key for row in result.changed], old, new
    )
    return result


def diff_keyed(
    old: Keyed,
    new: Keyed,
    old_version: str = "old",
    new_version: str = "new",
    only: str | None = None, names: frozenset[str] | None = None,
) -> ExportDiff:
    """Compare two merged keyed exports, repository by repository; ``names`` limits it to those repositories.

    Both sides are ``Category/RepoName -> rows``, which is what a live export
    directory and an archived ``data.json`` both reduce to. Rows come out ordered
    by category then name, the order :func:`repos.registry.all_repositories`
    uses, so the report reads down the world tree rather than across it.

    **Both sides are read under today's names first.** A capture stored before a
    repository or a field was renamed carries the old name, and comparing it as
    written reports the rename as a whole repository removed and another added.
    """
    old, new = current_keyed(old), current_keyed(new)
    result = ExportDiff(old_version=old_version, new_version=new_version)
    for key in sorted(set(old) | set(new)):
        category, name = split_key(key)
        if (only and only.lower() not in name.lower()) or (names is not None and name not in names):
            continue
        if key not in new or key not in old:
            # A repository on one side only still has rows, and they are the
            # whole of what appeared or vanished. Reporting the name alone --
            # which is all this did -- makes the largest event in a patch the
            # least informative line in the report.
            rows = new[key] if key in new else old[key]
            side = new_version if key in new else old_version
            gone = key not in new
            result.repos.append(
                RepoDiff(
                    name=name,
                    category=category,
                    only_in=side,
                    added=[] if gone else sorted(rows),
                    removed=sorted(rows) if gone else [],
                    rows=dict(rows),
                    order=list(rows),
                )
            )
            continue
        result.repos.append(diff_repo(name, old[key], new[key], category=category))
    return result


def diff_exports(
    old_version: str,
    new_version: str,
    exported_root: Path,
    only: str | None = None,
) -> ExportDiff:
    """Compare two versions' exports, repository by repository."""
    return diff_keyed(
        load_keyed(old_version, exported_root),
        load_keyed(new_version, exported_root),
        old_version=old_version,
        new_version=new_version,
        only=only,
    )
