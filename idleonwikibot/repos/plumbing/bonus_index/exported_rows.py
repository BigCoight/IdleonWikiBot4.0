"""The rows of the repositories the bonus files name, as their export writes them."""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.exported_data import exported_dump
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos._core.version import Version

#: One repository's rows by key, each as its export writes it.
type ExportedRows = dict[str, dict[str, Json]]


def exported_rows(version: Version, names: set[str]) -> tuple[dict[str, ExportedRows], dict[str, dict[str, int]],
                                                               dict[str, dict[str, Model]]]:
    """Each named repository this build can build: its rows by key as exported, each row's place in the
    ordered view (placeholders counted, as the game indexes the table), and its rows as its models. A
    repository whose sections the build lacks is left out: a system newer than the build. Its models are
    its Combined's where one has it as its primary: its rows with what the Combined joins to them."""
    loader = Loader.for_version(version)
    combined: dict[str, type[AnyRepository]] = {one.primary.__name__: one for one in all_repositories()
                                                 if issubclass(one, Combined)}
    rows: dict[str, ExportedRows] = {}
    places: dict[str, dict[str, int]] = {}
    typed: dict[str, dict[str, Model]] = {}
    for repo_cls in all_repositories():
        if repo_cls.__name__ not in names or not repo_cls(version).sections_present():
            continue
        repo: AnyRepository = loader.get(repo_cls)
        at = {id(row): place for place, row in enumerate(repo.as_list)}
        rows[repo_cls.__name__] = {key: exported_dump(row) for key, row in repo.items()}
        places[repo_cls.__name__] = {key: at[id(row)] for key, row in repo.items()}
        joined = combined.get(repo_cls.__name__)
        typed[repo_cls.__name__] = dict((loader.get(joined) if joined is not None else repo).items())
    return rows, places, typed
