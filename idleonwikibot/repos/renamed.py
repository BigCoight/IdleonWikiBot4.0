"""Reading a stored capture under today's repository and field names.

A repository's exported file is named after its class, and a row's keys are its
model's fields, so renaming either changes what a capture stored before the
rename is called. The archive keeps each capture exactly as it was written and
has no second copy, so nothing in it is rewritten. Instead every comparison of
two captures reads both through :func:`current_keyed`, which puts an old name
under its current one: a renamed repository or field then compares as the same
thing it is, rather than as one removed and another added.

The record is ``overrides/names/renamed.toml``, written by hand in the change
that renames. A name not in it is taken to be current.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from idleonwikibot.repos.overrides import load


def _record() -> dict[str, Any]:
    return load("renamed")


def renamed_repositories() -> dict[str, str]:
    """Old repository class name -> current one."""
    return dict(_record().get("repositories", {}))


def renamed_fields() -> dict[str, dict[str, str]]:
    """Current repository class name -> {old field path: current key}."""
    return {repo: dict(fields) for repo, fields in _record().get("fields", {}).items()}


def current_repository(name: str) -> str:
    """A repository's current class name, given the name any capture used."""
    return renamed_repositories().get(name, name)


def current_key(key: str) -> str:
    """``Category/RepoName`` under the repository's current name.

    Only the name moves. A category is where the export files a repository,
    and a rename that also moved it would be recorded as a new category here
    rather than guessed.
    """
    category, _, name = key.rpartition("/")
    current = current_repository(name)
    return f"{category}/{current}" if category else current


def current_keyed(keyed: Mapping[str, Any]) -> dict[str, Any]:
    """A whole keyed export, as ``Category/RepoName -> rows``, under current names.

    Raises:
        ValueError: If two of the capture's repositories arrive at one current
            name. Keeping either would silently drop the other's rows.
    """
    out: dict[str, Any] = {}
    for key, rows in keyed.items():
        current = current_key(key)
        if current in out:
            raise ValueError(
                f"{key!r} and another repository in the same capture both read as "
                f"{current!r}. `overrides/names/renamed.toml` renames one onto the other."
            )
        name = current.rpartition("/")[2]
        out[current] = _current_rows(rows, renamed_fields().get(name, {}))
    return out


def _current_rows(rows: Any, fields: Mapping[str, str]) -> Any:
    """Every row with its renamed fields under their current keys."""
    if not fields or not isinstance(rows, dict):
        return rows
    return {key: _rename_path(row, fields) for key, row in rows.items()}


def _rename_path(value: Any, fields: Mapping[str, str]) -> Any:
    for path, new in fields.items():
        value = _renamed(value, path.split("."), new)
    return value


def _renamed(value: Any, steps: list[str], new: str) -> Any:
    """``value`` with the field at ``steps`` under ``new``, wherever it occurs.

    A step ending ``[]`` descends into each element of a list. A step that
    finds nothing to descend into leaves the value as it is: a capture stored
    before a field existed has nothing to rename.
    """
    if not isinstance(value, dict):
        return value
    step, rest = steps[0], steps[1:]
    if not rest:
        if step not in value or new in value:
            return value
        return {(new if key == step else key): item for key, item in value.items()}
    listed = step.endswith("[]")
    name = step.removesuffix("[]")
    if name not in value:
        return value
    inner = value[name]
    if listed and isinstance(inner, list):
        inner = [_renamed(item, rest, new) for item in inner]
    elif not listed:
        inner = _renamed(inner, rest, new)
    return {**value, name: inner}
