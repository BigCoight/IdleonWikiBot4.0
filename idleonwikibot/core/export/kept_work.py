"""Work done on one build, kept with everything it read, and used again while all of that is unchanged.

A page, or the record of what one repository reads, is a function of the build's label, of the code it reaches
and of what it and the repositories beneath it read. :class:`Work` holds those reads beside the result, so the
key can be made again later: kept work stands when each thing it read gives today the content it gave then.
**Work that read a repository no module is known for is never kept**: its code could change unseen.
"""

from __future__ import annotations

import os
import re
from collections.abc import Iterable
from contextlib import suppress
from pathlib import Path

from pydantic import BaseModel, ValidationError

from idleonwikibot.core.export.input_digests import InputDigests
from idleonwikibot.core.store.code_reach import package_reach
from idleonwikibot.core.store.fingerprint import (
    drop_past,
    newest_first,
    place_kept,
    short_key,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.reads import Reads
from idleonwikibot.repos._core.registry import walked_repositories
from idleonwikibot.repos._core.version import Version

#: Raised when what an entry holds, or how its key is made, changes.
FORMAT = "1"

#: How many results are kept under one name, the last used first.
ENTRIES = bot_parameter(4, why="two builds, for the main checkout and one branch in work")


class Asked(BaseModel):
    """:class:`Reads`, as kept work holds it."""

    repositories: list[str] = []
    sections: list[str] = []
    facts: dict[str, bool] = {}
    inputs: list[str] = []

    @classmethod
    def of(cls, reads: Reads) -> Asked:
        return cls(repositories=sorted(reads.repositories), sections=sorted(reads.sections),
                   facts=dict(sorted(reads.facts.items())), inputs=sorted(reads.inputs))

    def reads(self) -> Reads:
        return Reads(set(self.repositories), set(self.sections), dict(self.facts), set(self.inputs))


class Work(BaseModel):
    """A result with all it read."""

    asked: Asked
    #: Each repository beneath it, to what that read; one read from another build is left out.
    repositories: dict[str, Asked] = {}
    #: Each repository built beneath it, to its module, and the modules its rows' models are in.
    modules: dict[str, str] = {}
    models: list[str] = []

    def asks(self) -> list[Asked]:
        """Every record of reads the work rests on."""
        return [self.asked, *self.repositories.values()]

    def named(self) -> set[str]:
        """Every repository the work reads, at any depth."""
        return self.repositories.keys() | {name for one in self.asks() for name in one.repositories}


class Beneath:
    """What the repositories of one loader read, as :class:`Work` holds it."""

    def __init__(self, loader: Loader) -> None:
        self.loader = loader
        #: Each built repository to the modules its rows' models are in, walked once.
        self._models: dict[str, set[str]] = {}

    def reads(self, names: Iterable[str]) -> dict[str, Reads]:
        """What each repository beneath ``names`` read, themselves included."""
        held = self.loader.repo_reads
        found: dict[str, Reads] = {}
        waiting = list(names)
        while waiting:
            name = waiting.pop()
            if name in held and name not in found:
                found[name] = held[name]
                waiting += held[name].repositories
        return dict(sorted(found.items()))

    def built(self, names: Iterable[str]) -> dict[str, AnyRepository]:
        """Those of ``names`` the loader built, by name."""
        wanted = set(names)
        return {name: one for one in self.loader.built() if (name := type(one).__name__) in wanted}

    def models(self, repository: AnyRepository) -> set[str]:
        """The modules the models of a repository's rows are in: a subclass can be one no import reaches."""
        name = type(repository).__name__
        if name not in self._models:
            self._models[name] = {type(row).__module__ for row in repository.as_list}
        return self._models[name]


class KeptWork[M: Work]:
    """The kept results of one kind for one build, each under a name of its own."""

    def __init__(self, version: Version, folder: Path, shape: type[M], machinery: tuple[str, ...]) -> None:
        """
        Args:
            folder: Where this kind is kept: a folder per name, a file per key.
            shape: The kind's result.
            machinery: The modules every result of the kind is made by.
        """
        self.version = version
        self.folder = folder
        self.shape = shape
        self.machinery = machinery
        self.digests = InputDigests(version)
        #: Each known repository, by name.
        self.classes = {one.__name__: one for one in walked_repositories()}
        self._sections: list[str] | None = None

    def find(self, name: str, owner: str) -> M | None:
        """What is kept under ``name``, made by the module ``owner``, where all it read is unchanged."""
        for path in newest_first(self._place(name).glob("*.json")):
            try:
                result = self.shape.model_validate_json(path.read_text(encoding="utf-8"))
            except (OSError, ValidationError):
                continue
            if self._key(result, owner) == path.stem:
                with suppress(OSError):
                    os.utime(path)
                return result
        return None

    def keep(self, name: str, owner: str, result: M) -> None:
        """Keep a result just made, unless it could not be told later whether it stands."""
        key = self._key(result, owner)
        if key is None:
            return
        place = self._place(name)
        place.mkdir(parents=True, exist_ok=True)
        path = place / f"{key}.json"
        partial = place / f"{key}.{os.getpid()}.part"
        partial.write_text(result.model_dump_json(), encoding="utf-8")
        place_kept(partial, path)
        drop_past(place.glob("*.json"), ENTRIES)

    def _place(self, name: str) -> Path:
        return self.folder / re.sub(r"[^A-Za-z0-9]+", "-", name).strip("-")

    def _key(self, result: M, owner: str) -> str | None:
        """The fingerprint of what ``result`` read as it is now; None where a module it needs is not known."""
        reach = package_reach()
        known = {name: one.__module__ for name, one in self.classes.items()} | result.modules
        named = result.named()
        entries = {*self.machinery, owner, *result.models, *(known[one] for one in named if one in known)}
        if not named <= known.keys() or not entries <= reach.files.keys():
            return None
        asks = result.asks()
        return short_key(
            FORMAT, self.version.version, str(self.version.strict), reach.digest(*entries, recorded=True),
            *self.digests.lines(
                {name for one in asks for name in one.sections},
                {name: True for one in asks for name in one.facts},
                {name for one in asks for name in one.inputs},
            ),
            "|listed", *self._listed(named),
        )

    def _listed(self, named: set[str]) -> list[str]:
        """The sections the repositories reading by a section's prefix are given."""
        prefixes = tuple(one for name in named if name in self.classes and (one := self.classes[name].section_prefix))
        if not prefixes:
            return []
        if self._sections is None:
            self._sections = self.version.available_sections()
        return [one for one in self._sections if one.startswith(prefixes)]
