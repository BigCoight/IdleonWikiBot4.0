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

from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import folder_by_name


def _record() -> dict[str, Any]:
    return load("renamed")


def renamed_repositories() -> dict[str, str]:
    """Old repository class name -> current one."""
    return dict(_record().get("repositories", {}))


def renamed_fields() -> dict[str, dict[str, Any]]:
    """Current repository class name -> {old field path: current key}.

    A value that is itself a table holds the renames for one kind of row, keyed
    ``field=value``: ``{"kind=charm": {"x1": "charmNumber"}}``.
    """
    return {repo: dict(fields) for repo, fields in _record().get("fields", {}).items()}


def current_repository(name: str) -> str:
    """A repository's current class name, given the name any capture used."""
    return renamed_repositories().get(name, name)


def current_key(key: str) -> str:
    """``Folder/RepoName`` under the repository's current name and folder.

    A capture keeps the folder its export wrote. A repository that exists
    today is read under the folder its place gives now, so a system moved to
    another area compares as itself; one that no longer exists keeps its old
    folder.
    """
    category, _, name = key.rpartition("/")
    current = current_repository(name)
    folder = folder_by_name(current) or category
    return f"{folder}/{current}" if folder else current


def current_keyed(keyed: Mapping[str, Any]) -> dict[str, Any]:
    """A whole keyed export, as ``Category/RepoName -> rows``, under current names.

    A combined repository the capture predates is joined from the sources it
    stored (:func:`repos.combined.recompose`).

    Raises:
        ValueError: If two of the capture's repositories arrive at one current
            name. Keeping either would silently drop the other's rows.
    """
    renames = renamed_repositories()
    fields = renamed_fields()
    out: dict[str, Any] = {}
    for key, rows in keyed.items():
        current = current_key(key)
        if current in out:
            raise ValueError(
                f"{key!r} and another repository in the same capture both read as "
                f"{current!r}. `overrides/names/renamed.toml` renames one onto the other."
            )
        name = current.rpartition("/")[2]
        out[current] = _current_values(_current_rows(rows, fields.get(name, {})), renames)
    from idleonwikibot.repos._core.combined import combined_repositories, recompose

    return recompose(out, combined_repositories())


def _current_values(value: Any, renames: Mapping[str, str]) -> Any:
    """``value`` with every string that is exactly an old repository's name renamed.

    Rows name repositories as data -- an item's source says which repository
    it came from -- and a capture stored before a rename says the old name. A
    string equal to an old class name is taken to be that repository: the names
    all end in ``Repo`` and are the game's words run together, so a value that
    happens to equal one by accident is not a case that arises.
    """
    if isinstance(value, str):
        return renames.get(value, value)
    if isinstance(value, dict):
        return {key: _current_values(item, renames) for key, item in value.items()}
    if isinstance(value, list):
        return [_current_values(item, renames) for item in value]
    return value


def _current_rows(rows: Any, fields: Mapping[str, Any]) -> Any:
    """Every row with its renamed fields under their current keys."""
    if not fields or not isinstance(rows, dict):
        return rows
    return {key: _rename_path(row, _for_row(row, fields)) for key, row in rows.items()}


def _for_row(row: Any, fields: Mapping[str, Any]) -> dict[str, str]:
    """The renames that apply to one row: the plain ones and its kind's."""
    plain = {path: new for path, new in fields.items() if isinstance(new, str)}
    if not isinstance(row, dict):
        return plain
    for condition, renames in fields.items():
        if isinstance(renames, dict):
            field, _, value = condition.partition("=")
            if str(row.get(field)) == value:
                plain.update(renames)
    return plain


def _rename_path(value: Any, fields: Mapping[str, str]) -> Any:
    """``value`` with every renamed field under its current key.

    The renames at one level are applied together, not one after another, so a
    swap reads correctly: ``x1 -> x`` beside ``x -> y`` moves both, where
    applying them in turn would move ``x1`` onto ``x`` and then carry it on to
    ``y``.
    """
    here: dict[str, str] = {}
    deeper: dict[str, dict[str, str]] = {}
    for path, new in fields.items():
        step, _, rest = path.partition(".")
        if rest:
            deeper.setdefault(step, {})[rest] = new
        else:
            here[step] = new
    if not isinstance(value, dict):
        return value
    # Both sides of a comparison are read through here, so a row already under
    # today's names must come through untouched. Which it is shows in whether it
    # still holds a name that only the old side uses: with a swap, the names
    # that are also a new name prove nothing either way.
    stale = set(here) - set(here.values())
    if not stale & set(value):
        here = {}
    out: dict[str, Any] = {}
    for key, item in value.items():
        name = str(key)
        if f"{name}[]" in deeper and isinstance(item, list):
            item = [_rename_path(one, deeper[f"{name}[]"]) for one in item]
        elif name in deeper:
            item = _rename_path(item, deeper[name])
        out[here.get(name, name)] = item
    return out
