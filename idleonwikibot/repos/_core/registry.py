"""Every repository, discovered by walking the package.

**Nothing is hand-maintained.** A flat list of 70 imports kept in step with the
repository files by hand is also the load order, so a dependency is resolved by
whoever remembers to put the line in the right place.
 Every module under ``repos/`` is imported and any
concrete :class:`Repository` subclass is collected (a page's :class:`View` is not: it is never exported), so adding a data type is one
new file and nothing else. Order does not matter either -- the loader works the
dependency graph out for itself.
"""

from __future__ import annotations

import importlib
import inspect
import pkgutil
from collections.abc import Iterable
from functools import cache
from pathlib import Path

from idleonwikibot import repos
from idleonwikibot.repos._core.base import AnyRepository, Repository
from idleonwikibot.repos._core.declared_sections import declared_sections, row_sections
from idleonwikibot.repos._core.places import PlaceError, folder_of
from idleonwikibot.repos._core.read_inputs import REGISTRY
from idleonwikibot.repos._core.reads import note_input
from idleonwikibot.repos._core.view import View

PACKAGE_ROOT = Path(__file__).resolve().parent
#: The base every repository of rows derives from, as the walk tests it.
REPOSITORY: type[AnyRepository] = Repository


#: The modules of ``repos/`` that hold the machinery, no repository.
SKIPPED = (".base", ".combined", ".registry", ".version", ".overrides", ".published", ".view", ".declared", ".levelled",
           ".grouped", ".override_joins", ".index", ".field_history", ".rule_joins", ".across", ".combined_captures", ".picked", ".stacked", ".bound_rules")


def classes_in[C](paths: Iterable[str], prefix: str, base: type[C], skipped: tuple[str, ...] = ()) -> list[type[C]]:
    """Every subclass of ``base`` defined in a module under ``paths`` (the package ``prefix`` names), but
    those ``skipped`` (by the module name's end), in the order of the walk and of each module's names.

    Raises:
        ImportError: If a module cannot be imported: what it defines would go missing, so it is not swallowed.
    """
    found: list[type[C]] = []
    for info in pkgutil.walk_packages(paths, prefix=prefix):
        if info.name.endswith(skipped):
            continue
        classes: list[tuple[str, type[object]]] = inspect.getmembers(importlib.import_module(info.name), inspect.isclass)
        found += [obj for _, obj in classes if issubclass(obj, base) and obj is not base and obj.__module__ == info.name]
    return found


def all_repositories() -> tuple[type[AnyRepository], ...]:
    """Every concrete repository, sorted by its export folder then name; the walk is recorded.

    Raises:
        ImportError: If a module under ``repos/`` cannot be imported. A repository
            that does not load is a repository whose data silently goes missing, so
            this is not swallowed.
    """
    note_input(REGISTRY)
    return walked_repositories()


@cache
def walked_repositories() -> tuple[type[AnyRepository], ...]:
    """:func:`all_repositories`, walked once and not recorded as a read."""
    found: dict[str, type[AnyRepository]] = {}
    for obj in classes_in(repos.__path__, f"{repos.__name__}.", REPOSITORY, SKIPPED):
        if not inspect.isabstract(obj) and builds_rows(obj) and not issubclass(obj, View):
            found[obj.__name__] = obj

    return tuple(
        sorted(found.values(), key=lambda r: (_folder(r), r.__name__))
    )


def _folder(repository: type[AnyRepository]) -> str:
    """Its export folder, or ``""`` for one with no place (the places test names it)."""
    try:
        return folder_of(repository)
    except PlaceError:
        return ""


def by_name(name: str) -> type[AnyRepository]:
    """Find a repository by class name. No walk is recorded: the repository it gives is, once read.

    Raises:
        KeyError: If no repository has that name.
    """
    for repo in walked_repositories():
        if repo.__name__.lower() == name.lower():
            return repo
    raise KeyError(
        f"No repository named {name!r}. Known: "
        + ", ".join(sorted(r.__name__ for r in walked_repositories()))
    )


def builds_rows(repository: type[AnyRepository]) -> bool:
    """Whether ``repository`` builds rows: by a build of its own, or by the default over its one declared row
    section. A base that declares none and leaves the build to its subclasses (`RulesRepository`) does not."""
    return repository.build is not REPOSITORY.build or len(row_sections(repository)) == 1


def section_readers() -> dict[str, tuple[str, ...]]:
    """Each section's reading repositories, by class name, from what each declares or lists."""
    found: dict[str, set[str]] = {}
    for repository in all_repositories():
        names = {name for name, _optional in declared_sections(repository)} | set(repository.sections)
        for name in names:
            found.setdefault(name, set()).add(repository.__name__)
    return {name: tuple(sorted(held)) for name, held in found.items()}
