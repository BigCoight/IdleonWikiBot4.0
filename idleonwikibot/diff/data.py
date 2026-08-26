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


@dataclass(frozen=True, slots=True)
class FieldChange:
    """One field of one row."""

    field: str
    before: Any
    after: Any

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
    text = json.dumps(value, ensure_ascii=False) if not isinstance(value, str) else value
    text = text.replace("\n", " ")
    return text if len(text) <= width else text[: width - 1] + "…"


def _keyed_exports(version: str, exported_root: Path) -> dict[str, Path]:
    """Every keyed export for a version, as ``Category/RepoName -> path``.

    Keyed on the path relative to ``repo/`` rather than on the bare stem,
    because the stem loses the category and some categories are two deep:
    ``Misc/Equinox/DreamChallengeRepo`` would otherwise arrive as
    ``DreamChallengeRepo`` with a category of ``Equinox``. The archive stores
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
    """``"Worlds/6/JadeUpgradeRepo"`` into its category and its name."""
    category, _, name = key.rpartition("/")
    return category, name


def diff_repo(name: str, old: Any, new: Any, category: str = "") -> RepoDiff:
    """Compare one repository's keyed rows."""
    result = RepoDiff(name=name, category=category)
    if not isinstance(old, dict) or not isinstance(new, dict):
        return result

    result.added = sorted(set(new) - set(old))
    result.removed = sorted(set(old) - set(new))

    for key in sorted(set(old) & set(new)):
        before, after = old[key], new[key]
        if before == after:
            result.unchanged += 1
            continue
        changes: list[FieldChange] = []
        if isinstance(before, dict) and isinstance(after, dict):
            for name_ in sorted(set(before) | set(after)):
                was, now = before.get(name_), after.get(name_)
                if was != now:
                    changes.append(FieldChange(name_, was, now))
        else:
            changes.append(FieldChange("", before, after))
        result.changed.append(RowChange(key, tuple(changes)))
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
    """
    result = ExportDiff(old_version=old_version, new_version=new_version)
    for key in sorted(set(old) | set(new)):
        category, name = split_key(key)
        if only and only.lower() not in name.lower():
            continue
        if key not in new:
            result.repos.append(
                RepoDiff(name=name, category=category, only_in=old_version)
            )
            continue
        if key not in old:
            result.repos.append(
                RepoDiff(name=name, category=category, only_in=new_version)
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
