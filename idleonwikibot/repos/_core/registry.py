"""Every repository, discovered by walking the package.

**Nothing is hand-maintained.** A flat list of 70 imports kept in step with the
repository files by hand is also the load order, so a dependency is resolved by
whoever remembers to put the line in the right place.
 Every module under ``repos/`` is imported and any
concrete :class:`Repository` subclass is collected, so adding a data type is one
new file and nothing else. Order does not matter either -- the loader works the
dependency graph out for itself.
"""

from __future__ import annotations

import importlib
import inspect
import pkgutil
from functools import cache
from pathlib import Path
from typing import Any

from idleonwikibot import repos
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import PlaceError, folder_of

PACKAGE_ROOT = Path(__file__).resolve().parent


@cache
def all_repositories() -> tuple[type[Repository[Any]], ...]:
    """Every concrete repository, sorted by its export folder then name.

    Raises:
        ImportError: If a module under ``repos/`` cannot be imported. A repository
            that does not load is a repository whose data silently goes missing, so
            this is not swallowed.
    """
    found: dict[str, type[Repository[Any]]] = {}

    for info in pkgutil.walk_packages(repos.__path__, prefix=f"{repos.__name__}."):
        if info.name.endswith((".base", ".combined", ".registry", ".version", ".overrides", ".published")):
            continue
        module = importlib.import_module(info.name)
        for _, obj in inspect.getmembers(module, inspect.isclass):
            if (
                issubclass(obj, Repository)
                and obj is not Repository
                and not inspect.isabstract(obj)
                and obj.__module__ == info.name
            ):
                found[obj.__name__] = obj

    # Imported here: a fact module may name a repository's model, and the
    # facts are walked only once every written repository is in.
    from idleonwikibot.facts.registry import all_facts
    from idleonwikibot.repos._core.published import published_repositories

    for made in published_repositories(all_facts()):
        if made.__name__ in found:
            raise TypeError(
                f"{made.__name__} is both written in repos/ and published by a fact"
            )
        found[made.__name__] = made

    return tuple(
        sorted(found.values(), key=lambda r: (_folder(r), r.__name__))
    )


def _folder(repository: type[Repository[Any]]) -> str:
    """Its export folder, or ``""`` for one with no place (the places test names it)."""
    try:
        return folder_of(repository)
    except PlaceError:
        return ""


def by_name(name: str) -> type[Repository[Any]]:
    """Find a repository by class name.

    Raises:
        KeyError: If no repository has that name.
    """
    for repo in all_repositories():
        if repo.__name__.lower() == name.lower():
            return repo
    raise KeyError(
        f"No repository named {name!r}. Known: "
        + ", ".join(sorted(r.__name__ for r in all_repositories()))
    )
