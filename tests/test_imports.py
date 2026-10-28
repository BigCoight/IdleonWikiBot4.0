"""Every module in the package imports.

`mypy --strict` does not execute anything, so it sees no circular import at all:
two modules that import each other type check perfectly and fail the moment
either is run. That happened once already, between the asset-family gatherer and
its report, and nothing in the suite noticed because no test imported either.

This also catches a module that survived a rename with a stale import in it, and
anything at module scope that only fails when it actually runs.
"""

from __future__ import annotations

import importlib
import pkgutil

import pytest

import idleonwikibot

#: A `__main__` module runs its command when it is imported: the CLI would parse
#: pytest's own argv and exit, a report would draw and write its files.
ENTRY_POINT = "__main__"

#: Every module under `idleonwikibot/`, found the way the repository registry
#: finds repositories -- by walking, so a new one is covered without being added
#: here.
MODULES = sorted(
    info.name
    for info in pkgutil.walk_packages(
        idleonwikibot.__path__, prefix=f"{idleonwikibot.__name__}."
    )
    if info.name.rsplit(".", 1)[-1] != ENTRY_POINT
)


def test_the_walk_finds_the_whole_package() -> None:
    # A guard on the guard: if the walk ever returned nothing, the test below
    # would pass by having nothing to do.
    assert len(MODULES) > 250
    assert f"{idleonwikibot.__name__}.paths" in MODULES


@pytest.mark.parametrize("module", MODULES)
def test_module_imports(module: str) -> None:
    importlib.import_module(module)
