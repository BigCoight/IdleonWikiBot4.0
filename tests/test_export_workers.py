"""An export across several worker processes: the same files as one process, and a worker's
error carried back to the export as itself."""

from __future__ import annotations

import ast
import importlib
from collections.abc import Iterator
from pathlib import Path

import pytest
from conftest import MakesBuild

import idleonwikibot
from idleonwikibot.core.export import run
from idleonwikibot.core.export.run import export_all
from idleonwikibot.core.export.ts_export import UnsupportedType
from idleonwikibot.core.extract.errors import Carried
from idleonwikibot.core.extract.game_values import NotThatShape
from idleonwikibot.repos.enemies.deathnote.death_note_monster_repo import (
    DeathNoteMonsterRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_harp.harp_note_repo import HarpNoteRepo

#: Two registered repositories a one-section build holds: a worker finds each by its name.
BUILT = (DeathNoteMonsterRepo, HarpNoteRepo)


@pytest.fixture(autouse=True)
def two_repositories(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(run, "all_repositories", lambda: list(BUILT))


def _files(root: Path) -> dict[str, str]:
    return {str(one.relative_to(root)): one.read_text(encoding="utf-8") for one in sorted(root.rglob("*.json"))}


def test_two_workers_write_what_one_process_writes(tmp_build: MakesBuild, tmp_path: Path) -> None:
    version = tmp_build(DeathNoteMobs=[["slimeG", "frogG"], ["w4b2"]])
    alone = export_all(version, tmp_path / "alone", workers=1, newest=False)
    shared = export_all(version, tmp_path / "shared", workers=2, newest=False)
    assert alone.built
    assert [one.name for one in shared.built] == [one.name for one in alone.built]
    assert _files(tmp_path / "shared") == _files(tmp_path / "alone")


def test_a_worker_error_comes_back_as_itself(tmp_build: MakesBuild, tmp_path: Path) -> None:
    version = tmp_build(DeathNoteMobs=7)
    with pytest.raises(NotThatShape, match="DeathNoteMobs is int"):
        export_all(version, tmp_path / "out", workers=2, newest=False)


def test_an_unexpressed_type_survives_the_trip_back_from_a_worker() -> None:
    error = UnsupportedType("Draw", "first", object)
    # What unpickling calls, as the error's reduction names it.
    rebuild, arguments = error.__reduce__()
    carried = rebuild(*arguments)
    assert type(carried) is type(error)
    assert str(carried) == str(error)


def _defines_init(path: Path) -> list[str]:
    """The classes ``path`` defines with an ``__init__`` of their own."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return [one.name for one in tree.body if isinstance(one, ast.ClassDef)
            and any(isinstance(part, ast.FunctionDef) and part.name == "__init__" for part in one.body)]


def _errors(kind: type[BaseException]) -> Iterator[type[BaseException]]:
    for one in kind.__subclasses__():
        yield one
        yield from _errors(one)


def test_every_error_with_its_own_constructor_crosses_processes() -> None:
    package = Path(idleonwikibot.__file__).parent
    constructed: set[tuple[str, str]] = set()
    for path in sorted(package.rglob("*.py")):
        names = _defines_init(path)
        if names:
            module = ".".join(path.relative_to(package.parent).with_suffix("").parts)
            importlib.import_module(module)
            constructed |= {(module, name) for name in names}
    uncarried = sorted(f"{one.__module__}.{one.__qualname__}" for one in set(_errors(BaseException))
                       if (one.__module__, one.__qualname__) in constructed and not issubclass(one, Carried))
    assert not uncarried, f"an error with its own constructor derives from Carried (core/extract/errors.py): {uncarried}"
