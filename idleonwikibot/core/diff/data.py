"""Compare two versions' exported data.

This is the changelog: not which sections exist, but which rows moved and which
of their fields moved. A stamp's cost curve changing is one number in one field
of one row, and finding it by eye across 4,700 rows is not realistic.

Works on the keyed export, so rows are matched by name rather than by position.
That matters because the game inserts rows mid-array: matching positionally
would report every row after an insertion as changed, which is noise that hides
the one row that really did.
"""

from __future__ import annotations

import json
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.repos.renamed import current_keyed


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


@dataclass(frozen=True, slots=True)
class FieldChange:
    """One field of one row."""

    field: str
    before: Any
    after: Any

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
    rows: dict[str, Any] = field(default_factory=dict)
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


def _short(value: Any, width: int = 60) -> str:
    if value is MISSING:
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
    if not root.is_dir():
        raise FileNotFoundError(
            f"No export for version {version}: {root}\n"
            f"Write it first:\n    python -m idleonwikibot export --version {version}"
        )
    return {
        path.relative_to(root).with_suffix("").as_posix(): path
        for path in sorted(root.rglob("*.json"))
    }


def load_keyed(version: str, exported_root: Path) -> dict[str, Any]:
    """A version's whole keyed export, as ``Category/RepoName -> rows``.

    This is the shape the archive stores, so one comparison serves both a
    live ``exported/<v>/repo/`` tree and an archived ``data.json``.

    Raises:
        FileNotFoundError: If that version was never exported.
    """
    return {
        key: json.loads(path.read_text(encoding="utf-8"))
        for key, path in _keyed_exports(version, exported_root).items()
    }


def split_key(key: str) -> tuple[str, str]:
    """``"Worlds/6/JadeEmporiumUpgradeRepo"`` into its category and its name."""
    category, _, name = key.rpartition("/")
    return category, name


def _bodies(
    keys: list[str], old: Mapping[str, Any], new: Mapping[str, Any]
) -> dict[str, Any]:
    """Each key's whole row, preferring the new version's copy of it.

    A removed row has no new copy, so the old one is what there is; a row that
    changed is reported under the new one, which is what a reader is looking at.
    """
    return {key: new[key] if key in new else old[key] for key in keys if key in old or key in new}


def diff_repo(name: str, old: Any, new: Any, category: str = "") -> RepoDiff:
    """Compare one repository's keyed rows."""
    result = RepoDiff(name=name, category=category)
    if not isinstance(old, dict) or not isinstance(new, dict):
        return result

    result.added = sorted(set(new) - set(old))
    result.removed = sorted(set(old) - set(new))
    result.order = list(new) + [key for key in old if key not in new]

    for key in sorted(set(old) & set(new)):
        before, after = old[key], new[key]
        if before == after:
            result.unchanged += 1
            continue
        changes: list[FieldChange] = []
        if isinstance(before, dict) and isinstance(after, dict):
            for name_ in sorted(set(before) | set(after)):
                was = before.get(name_, MISSING)
                now = after.get(name_, MISSING)
                if was != now or was is MISSING or now is MISSING:
                    changes.append(FieldChange(name_, was, now))
        else:
            changes.append(FieldChange("", before, after))
        result.changed.append(RowChange(key, tuple(changes)))
    result.rows = _bodies(
        result.added + result.removed + [row.key for row in result.changed], old, new
    )
    return result


def diff_keyed(
    old: Mapping[str, Any],
    new: Mapping[str, Any],
    old_version: str = "old",
    new_version: str = "new",
    only: str | None = None,
) -> ExportDiff:
    """Compare two merged keyed exports, repository by repository.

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
        if only and only.lower() not in name.lower():
            continue
        if key not in new or key not in old:
            # A repository on one side only still has rows, and they are the
            # whole of what appeared or vanished. Reporting the name alone --
            # which is all this did -- makes the largest event in a patch the
            # least informative line in the report.
            present = new[key] if key in new else old[key]
            rows = present if isinstance(present, dict) else {}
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
