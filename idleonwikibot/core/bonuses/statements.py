"""Every row's own words about what it grants, swept out of the repositories.

The sweep reads two things and refuses everything else: the (repository, field)
pairs `overrides/names/bonus_fields.toml` marks `Effect`, and the ones it marks
`Mixed`, which state an effect on some rows and something else on the rest. A
field that carries text and has no entry in that file is **unclassified**, and
is reported rather than read -- the file exists because reading the obvious
field gives you a joke about a croissant and calls it an upgrade.

**A repository whose sections this build does not have is skipped, not failed.**
Content added by a later patch has no section in an earlier one, and a sweep
over the archive would otherwise die on the first old capture.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from idleonwikibot.core.bonuses.text import MARKERS
from idleonwikibot.repos.base import Loader, Repository
from idleonwikibot.repos.overrides import (
    BonusField,
    BonusShape,
    BonusVerdict,
    bonus_fields,
)
from idleonwikibot.repos.registry import all_repositories
from idleonwikibot.repos.version import Version

#: Field names that identify a row rather than describe it. They are excluded
#: from the unclassified guard even when they carry a marker, because they carry
#: it by *quoting* another row: a source's ``reference`` is the recipe it came
#: from, markers and all, and 46 of them would otherwise be reported as bonus
#: text nobody has classified.
IDENTIFIERS = frozenset(
    {"name", "displayName", "key", "path", "reference", "id", "file", "image", "source"}
)

#: Repositories built *out of* this sweep, skipped by name rather than by
#: import. `StatBonusRepo` calls this from its own ``build``, so reaching it here is
#: a dependency cycle the loader refuses; and its rows are the sweep's own
#: output, so reading them back would report the index as unclassified text. The
#: coupling is by name because importing it here is the cycle in another form.
DERIVED = frozenset({"StatBonusRepo"})

#: Leaf names that are asking to be read as an effect. The guard fires on these
#: whether or not the field carries a marker, because `BribeRepo.desc` writes
#: its numbers out and is a bonus all the same.
EFFECTISH = (
    "desc",
    "bonus",
    "effect",
    "reward",
    "requirement",
    "curse",
    "trait",
    "upgrade",
    "label",
)


@dataclass(frozen=True, slots=True)
class Statement:
    """One row's statement of what it grants, in the game's own words."""

    repository: str
    #: The row's key in its repository, which is what a reader looks it up by.
    key: str
    #: What a player sees the row called, or the key where it has no name.
    name: str
    path: str
    shape: BonusShape
    #: What the field this came from was classified as. ``Mixed`` is carried
    #: rather than filtered out, because a match inside one is a proposal and
    #: the matcher needs to know which it is looking at.
    verdict: BonusVerdict
    #: The text exactly as the game wrote it, markers included. **Never
    #: rewritten**: the grouping is a layer over this and the record has to be
    #: checkable against the row.
    text: str


@dataclass
class Sweep:
    """What the sweep found, and what it refused to read."""

    statements: list[Statement] = field(default_factory=list)
    #: Fields carrying text that no entry classifies, and how many rows each
    #: has. A non-empty list is a failure of the override file rather than of
    #: the game, and the report exits non-zero on it.
    unclassified: dict[tuple[str, str], int] = field(default_factory=dict)
    #: Repositories skipped because this build has no section for them.
    absent: list[str] = field(default_factory=list)


def gather(version: Version) -> Sweep:
    """Sweep every buildable repository for the fields that state an effect.

    Args:
        version: The build to read. Repositories are taken from the shared
            loader, so this costs nothing extra where the export has already
            built them.

    Returns:
        The statements, the unclassified fields and the skipped repositories.
        All three are wanted: a sweep reported only by what it found cannot be
        told apart from one that found nothing because it read nothing.
    """
    table = bonus_fields()
    loader = Loader.for_version(version)
    found = Sweep()
    for repo_cls in all_repositories():
        name = repo_cls.__name__
        if name in DERIVED:
            continue
        if not repo_cls(version).sections_present():
            found.absent.append(name)
            continue
        repo: Repository[Any] = loader.get(repo_cls)
        _read(repo, name, table, found)
    return found


def _read(
    repo: Repository[Any],
    name: str,
    table: dict[tuple[str, str], BonusField],
    found: Sweep,
) -> None:
    """One repository's rows, added to the sweep."""
    for key, row in repo.items():
        cells: dict[str, list[str]] = {}
        _walk(row.model_dump(by_alias=True, mode="json"), "", cells)
        shown = str(getattr(row, "display_name", "") or getattr(row, "name", "") or key)
        for path, values in cells.items():
            entry = table.get((name, path))
            if entry is None:
                if _is_candidate(path, values):
                    found.unclassified[name, path] = found.unclassified.get(
                        (name, path), 0
                    ) + len(values)
                continue
            if not entry.readable:
                continue
            found.statements += [
                Statement(
                    repository=name,
                    key=key,
                    name=shown,
                    path=path,
                    shape=entry.shape,
                    verdict=entry.verdict,
                    text=text,
                )
                for text in values
            ]


def _is_candidate(path: str, values: list[str]) -> bool:
    """Whether a field with no entry is one somebody should have classified."""
    leaf = path.rsplit(".", 1)[-1].replace("[]", "")
    if leaf in IDENTIFIERS:
        return False
    if any(word in leaf.lower() for word in EFFECTISH):
        return True
    return any(set(value) & set(MARKERS) for value in values)


def _walk(value: Any, path: str, cells: dict[str, list[str]]) -> None:
    """Every non-empty string in one row, by the path it sits at."""
    if isinstance(value, str):
        if value.strip():
            cells.setdefault(path, []).append(value)
    elif isinstance(value, dict):
        for key, inner in value.items():
            _walk(inner, f"{path}.{key}" if path else str(key), cells)
    elif isinstance(value, list):
        for inner in value:
            _walk(inner, f"{path}[]", cells)
