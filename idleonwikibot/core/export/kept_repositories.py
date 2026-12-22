"""Built repositories kept between processes and runs, so each is built once per build, code and inputs.

A repository is loaded as it was after ``build()``, where all that it and every repository beneath it read is
unchanged (:mod:`core.export.kept_work`). The repositories it holds are not in its file: each is asked of the
loader, which gives every reader the same instance, as when they are built. What it read and the problems
found while it built are noted again, so a reader's own record comes out the same either way.

**Only the bot's own files are read**: a pickle runs what it holds, and these are written by this module alone.
"""

from __future__ import annotations

import io
import os
import pickle
from pathlib import Path
from typing import override

from idleonwikibot.core.export.kept_work import Asked, Beneath, KeptWork, Work
from idleonwikibot.core.store.fingerprint import newest_first
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.paths import CACHE_ROOT
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.reads import recording
from idleonwikibot.repos._core.version import Version

#: Where built repositories are kept between runs.
KEPT = CACHE_ROOT / "built"

#: How many of one repository's files are kept, the last used first; one more than its records, so no record
#: that stands has lost its file.
FILES = bot_parameter(5, why="one for each record kept_work keeps under a name, and one being written")

_VERSION, _LOADER = "version", "loader"


class Built(Work):
    """What building one repository gave besides its rows, and the file the repository is in."""

    file: str
    problems: list[str] = []


class _Pickler(pickle.Pickler):
    """Writes one repository, naming the others it holds, its version and its loader."""

    def __init__(self, into: io.BytesIO, of: AnyRepository) -> None:
        super().__init__(into, pickle.HIGHEST_PROTOCOL)
        self.of = of

    @override
    def persistent_id(self, obj: object) -> tuple[str, type | None] | None:
        if isinstance(obj, AnyRepository) and obj is not self.of:
            return type(obj).__name__, type(obj)
        if isinstance(obj, Version):
            return _VERSION, None
        return (_LOADER, None) if isinstance(obj, Loader) else None


class _Unpickler(pickle.Unpickler):
    """Reads one repository, asking the loader for the others it holds."""

    def __init__(self, source: io.BytesIO, loader: Loader) -> None:
        super().__init__(source)
        self.loader = loader

    @override
    def persistent_load(self, pid: tuple[str, type | None]) -> object:
        name, held = pid
        if held is not None and issubclass(held, AnyRepository):
            return self.loader.get(held)
        return self.loader.version if name == _VERSION else self.loader


class KeptRepositories:
    """The built repositories one loader takes from, and adds to."""

    def __init__(self, loader: Loader) -> None:
        self.loader = loader
        self.records = KeptWork(loader.version, KEPT, Built, (__name__,))
        self.beneath = Beneath(loader)

    def restore(self, repository: type[AnyRepository]) -> AnyRepository | None:
        """The repository as it was built, with every one beneath it loaded; None where it must be built."""
        name = repository.__name__
        with recording(None):
            held = self.records.find(name, repository.__module__)
            if held is None:
                return None
            try:
                file = self._file(name, held.file)
                content = file.read_bytes()
                # The last used are the ones kept.
                os.utime(file)
            except OSError:
                return None
            for one in held.asked.repositories:
                # One read from another build is none of this loader's.
                if one in held.repositories:
                    self.loader.get(self.records.classes[one])
            found: object = _Unpickler(io.BytesIO(content), self.loader).load()
        if not isinstance(found, repository):
            return None
        for problem in held.problems:
            self.loader.version.problem(problem)
        self.loader.repo_reads[name] = held.asked.reads()
        return found

    def keep(self, built: AnyRepository) -> None:
        """Keep a repository just built."""
        name = type(built).__name__
        if name not in self.records.classes:
            return
        own = self.loader.repo_reads[name]
        below = self.beneath.reads(own.repositories)
        if not below.keys() <= self.records.classes.keys():
            return
        there = [built, *self.beneath.built(below).values()]
        with recording(None):
            into = io.BytesIO()
            try:
                _Pickler(into, built).dump(built)
            except (pickle.PicklingError, TypeError, AttributeError):
                # It holds something that lives in this process only.
                return
            file = f"{os.getpid()}-{id(built):x}.pickle"
            path = self._file(name, file)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(into.getvalue())
            self.records.keep(name, type(built).__module__, Built(
                asked=Asked.of(own), repositories={one: Asked.of(reads) for one, reads in below.items()},
                modules={type(one).__name__: type(one).__module__ for one in there},
                models=sorted({module for one in there for module in self.beneath.models(one)}),
                file=file, problems=self.loader.version.problems_by_repository().get(name, []),
            ))
            for old in newest_first(path.parent.glob("*.pickle"))[FILES:]:
                old.unlink(missing_ok=True)

    def _file(self, name: str, file: str) -> Path:
        return self.records.folder / name / file


def keeping(version: Version) -> Version:
    """``version``, with its repositories loaded where they are kept and kept where they are built."""
    loader = Loader.for_version(version)
    if loader.kept is None:
        loader.kept = KeptRepositories(loader)
    return version


__all__ = ["Built", "KeptRepositories", "keeping"]
