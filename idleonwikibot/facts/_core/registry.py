"""Every fact declared in this package, found by walking it.

A fact is a module-level :class:`~core.extract.facts.Fact` in any module under
:mod:`facts`; declaring one is the whole of registering it. The facts pass reads
what this returns, and nothing lists a fact by hand.
"""

from __future__ import annotations

import importlib
import pkgutil
from collections.abc import Iterator
from functools import cache
from types import ModuleType

from pydantic import BaseModel

from idleonwikibot import facts as package
from idleonwikibot.core.extract.facts import Fact
from idleonwikibot.repos._core.read_inputs import REGISTRY
from idleonwikibot.repos._core.reads import note_input


class DuplicateFact(Exception):
    """Two declarations share one name, and one record could hold only one."""


def discover(root: ModuleType) -> tuple[Fact[BaseModel], ...]:
    """Every fact declared under the package ``root``, sorted by name.

    A fact imported into a second module is the same object and counted once.

    Raises:
        DuplicateFact: If two different declarations share a name.
    """
    found: dict[str, Fact[BaseModel]] = {}
    for module, fact in _held(root):
        if found.setdefault(fact.name, fact) is not fact:
            raise DuplicateFact(f"two facts are named {fact.name!r}; one is in {module}")
    return tuple(found[name] for name in sorted(found))


def _held(root: ModuleType) -> Iterator[tuple[str, Fact[BaseModel]]]:
    """Every fact each module under ``root`` holds, its own or imported, with the module's name."""
    for info in pkgutil.walk_packages(root.__path__, prefix=f"{root.__name__}."):
        for value in vars(importlib.import_module(info.name)).values():
            if isinstance(value, Fact):
                yield info.name, value


def all_facts() -> tuple[Fact[BaseModel], ...]:
    """Every fact under :mod:`facts`, sorted by name; the walk is recorded."""
    note_input(REGISTRY)
    return _facts()


@cache
def _facts() -> tuple[Fact[BaseModel], ...]:
    return discover(package)


def declaring_modules() -> dict[str, tuple[str, ...]]:
    """Every module that holds each fact, by the fact's name: the one that declares it, and those importing it."""
    found: dict[str, tuple[str, ...]] = {}
    for module, fact in _held(package):
        if module not in found.get(fact.name, ()):
            found[fact.name] = (*found.get(fact.name, ()), module)
    return found


def absent_from(name: str, source: bytes) -> bool:
    """Whether a build's code holds none of fact ``name``'s anchors: the code it
    reads is not in that build, rather than there and not read.

    A fact with no anchor, or one no module declares, is never called absent.
    """
    from idleonwikibot.facts.shapes.anchors import anchors_in

    try:
        anchors = anchors_in(fact_named(name).read)
    except KeyError:
        return False
    return bool(anchors) and not any(needle in source for one in anchors for needle in one.needles())


def fact_named(name: str) -> Fact[BaseModel]:
    """The fact filed under ``name``.

    Raises:
        KeyError: If no fact has that name, listing the nearest.
    """
    for fact in _facts():
        if fact.name == name:
            return fact
    near = sorted(one.name for one in _facts() if name[:4] in one.name)
    raise KeyError(f"no fact is named {name!r}" + (f"; near: {', '.join(near)}" if near else ""))
