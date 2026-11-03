"""A field's earlier values, read from the stored changes of the builds that changed it.

Where the game keeps showing an older value until a rotation turns over (the Arcade Shop words
its bonuses by rotation), a page shows each row's earlier values beside today's, each through the
last rotation that showed it. The earlier value is the stored change's ``before`` for the build
pair a hand-kept file names (``build``, the build ``before`` it, its ``first_rotation``): it is
never re-derived from an older capture, and it arrives typed as the repository's model declares the
field (the game's text as a GameText). **A stored change that is missing is a problem**, which
holds the page; ``wiki-changes --backfill`` stores it.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Annotated, Protocol

from pydantic import TypeAdapter

from idleonwikibot import paths
from idleonwikibot.core.diff.stored_change import load, root_of
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.versions import build_position
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.earlier_value import EarlierValue, StoredValue
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.version import Version


class FirstShown(Protocol):
    """A build that changes what a page shows, the build before it, and the first rotation it shows."""

    @property
    def build(self) -> str: ...
    @property
    def before(self) -> str: ...
    @property
    def first_rotation(self) -> int: ...


def earlier_values[M: Model](version: Version, repository: type[Repository[M]], field: str,
                             rotations: Sequence[FirstShown]) -> dict[str, list[EarlierValue]]:
    """By ``repository``'s row key, ``field``'s earlier values from each of ``rotations`` the build
    ``version`` has reached, in release order."""
    here = build_position(version.version)
    root = generated_files.place(root_of(paths.EXPORTED_ROOT))
    declared = repository.model_class().model_fields[field]
    typed: TypeAdapter[StoredValue] = TypeAdapter(Annotated[(declared.annotation, *declared.metadata)] if declared.metadata else declared.annotation)
    found: dict[str, list[EarlierValue]] = {}
    for rotation in sorted(rotations, key=lambda one: build_position(one.build)):
        if build_position(rotation.build) > here:
            continue
        stored = load(root, rotation.before, rotation.build)
        if stored is None:
            version.problem(f"{repository.__name__}.{field}: no stored change from {rotation.before} to "
                            f"{rotation.build}; wiki-changes --backfill stores it")
            continue
        for diff in stored.diff.repos:
            if diff.name != repository.__name__:
                continue
            for change in diff.changed:
                for one in change.fields:
                    if one.field == field and not one.shape_only:
                        found.setdefault(change.key, []).append(EarlierValue(
                            through=rotation.first_rotation - 1,
                            before=typed.validate_python(one.before), after=typed.validate_python(one.after)))
    return found
