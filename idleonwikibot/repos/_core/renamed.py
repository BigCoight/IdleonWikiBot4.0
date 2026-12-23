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

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.exported_data import ExportedRow
from idleonwikibot.models.overrides.names.renamed import RenamedFile
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.places import folder_by_name


def renamed_repositories() -> dict[str, str]:
    """Old repository class name -> current one."""
    return dict(override_file(RenamedFile).repositories)


def stored_repositories() -> dict[str, str]:
    """Every old class name a stored comparison may hold -> the repository that says its rows today."""
    return {**override_file(RenamedFile).stored, **renamed_repositories()}


def renamed_fields() -> dict[str, dict[str, str | dict[str, str]]]:
    """Current repository class name -> {old field path: current key}.

    A value that is itself a table holds the renames for one kind of row, keyed
    ``field=value``: ``{"kind=charm": {"x1": "charmNumber"}}``.
    """
    return {repo: dict(fields) for repo, fields in override_file(RenamedFile).fields.items()}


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


def current_keyed(keyed: Mapping[str, Mapping[str, ExportedRow]]) -> dict[str, dict[str, ExportedRow]]:
    """A whole keyed export, as ``Category/RepoName -> rows``, under current names.

    A combined repository the capture predates is joined from the sources it
    stored (:func:`repos.combined.recompose`).

    Raises:
        ValueError: If two of the capture's repositories arrive at one current
            name. Keeping either would silently drop the other's rows.
    """
    renames = renamed_repositories()
    fields = renamed_fields()
    out: dict[str, dict[str, ExportedRow]] = {}
    for key, rows in keyed.items():
        current = current_key(key)
        if current in out:
            raise ValueError(
                f"{key!r} and another repository in the same capture both read as "
                f"{current!r}. `overrides/names/renamed.toml` renames one onto the other."
            )
        name = current.rpartition("/")[2]
        out[current] = {
            row_key: {field: _current_values(value, renames) for field, value in row.items()}
            for row_key, row in _current_rows(rows, fields.get(name, {})).items()
        }
    from idleonwikibot.repos._core.combined_captures import (
        combined_repositories,
        recompose,
    )

    return recompose(out, combined_repositories())


def current_values(values: ExportedRow, row: ExportedRow, repository: str) -> ExportedRow:
    """Some of a row's fields under today's names, ``row`` being the whole row, which says what kind it is.

    Args:
        repository: The row's repository, by its current name.
    """
    renames = renamed_repositories()
    named = _rename_path(values, _for_row(row, renamed_fields().get(repository, {})))
    return {field: _current_values(value, renames) for field, value in named.items()}


def _current_values(value: Json, renames: Mapping[str, str]) -> Json:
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


def _current_rows(rows: Mapping[str, ExportedRow], fields: Mapping[str, str | dict[str, str]]) -> Mapping[str, ExportedRow]:
    """Every row with its renamed fields under their current keys."""
    if not fields:
        return rows
    return {key: _rename_path(row, _for_row(row, fields)) for key, row in rows.items()}


def _for_row(row: ExportedRow, fields: Mapping[str, str | dict[str, str]]) -> dict[str, str]:
    """The renames that apply to one row: the plain ones and its kind's."""
    plain = {path: new for path, new in fields.items() if isinstance(new, str)}
    for condition, renames in fields.items():
        if isinstance(renames, dict):
            field, _, value = condition.partition("=")
            if str(row.get(field)) == value:
                plain.update(renames)
    return plain


def _rename_path(value: Mapping[str, Json], fields: Mapping[str, str]) -> dict[str, Json]:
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
    # Both sides of a comparison are read through here, so a row already under
    # today's names must come through untouched. Which it is shows in whether it
    # still holds a name that only the old side uses: with a swap, the names
    # that are also a new name prove nothing either way.
    stale = set(here) - set(here.values())
    if not stale & set(value):
        here = {}
    out: dict[str, Json] = {}
    for name, item in value.items():
        if f"{name}[]" in deeper and isinstance(item, list):
            item = [_rename_path(one, deeper[f"{name}[]"]) if isinstance(one, dict) else one for one in item]
        elif name in deeper and isinstance(item, dict):
            item = _rename_path(item, deeper[name])
        out[here.get(name, name)] = item
    return out
