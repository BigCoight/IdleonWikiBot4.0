"""The last export of each repository, kept to be reused when nothing it read has changed.

A repository's export is a function of the sections and code facts it read, the
repositories it read, whatever else it read (:mod:`repos._core.read_inputs`), and
the code it reaches. Each stored export carries what it read, and a fingerprint of
those inputs' content (:mod:`core.store.fingerprint`). On the next build the same
reads are fingerprinted again against the new sections; if the result matches, the
stored files are the files a rebuild would write.

**A changed input always rebuilds.** The fingerprint covers every section the
repository read, each fact it asked for, the repositories it read (recursively)
and the source its module, its models and the export reach
(:mod:`core.store.code_reach`), so an edit rebuilds the repositories it can change
and those that read them. A repository that read something unrecorded would be
reused wrongly; :func:`core.export.parts.build_one` records every ask made while
it builds, writes and checks.
"""

from __future__ import annotations

import os
import shutil
from collections.abc import Sequence
from pathlib import Path

from pydantic import BaseModel, ValidationError

from idleonwikibot.core.export.input_digests import InputDigests
from idleonwikibot.core.export.kept_work import Asked
from idleonwikibot.core.export.parts import RepoResult
from idleonwikibot.core.store.code_reach import package_reach
from idleonwikibot.core.store.fingerprint import code_digest, digest_text, newest_first
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.reads import Reads
from idleonwikibot.repos._core.version import Version

#: Raised when what an entry holds, or how its key is made, changes.
FORMAT = 3

#: How many stored exports a repository keeps, the last used first: the latest build's and
#: the one before it, for the main checkout and the branches in work.
KEPT = 6

#: What writes every export, whichever repository it is of.
MACHINERY = ("idleonwikibot.core.export.parts", "idleonwikibot.core.export.cache")

ENTRY = "entry.json"
DATA = "data.ts"


class Entry(BaseModel):
    """One stored export: the key it was stored under, what it read, and what the export said of itself."""

    format: int
    key: str
    asked: Asked
    #: The key of each repository it read.
    deps: dict[str, str]
    models: list[tuple[str, str]]
    rows: int = 0
    keyed: int = 0
    files: list[str] = []
    problems: list[str] = []
    outside: list[str] = []


#: A stored export with the folder its files are in.
Kept = tuple[Path, Entry]


def asked_of(result: RepoResult) -> Asked:
    """What a fresh export read."""
    reads = Reads.from_json(result.reads)
    reads.inputs.update(result.inputs)
    return Asked.of(reads)


class ExportCache:
    """Stored exports under ``root``, one folder per repository."""

    def __init__(
        self,
        root: Path,
        version: Version,
        typescript: bool,
        classes: dict[str, type[AnyRepository]],
    ) -> None:
        self.root = root
        self.version = version
        self.typescript = typescript
        self.classes = classes
        self._entries: dict[str, list[Kept]] = {}
        self._standing: dict[str, dict[str, Kept]] = {}
        #: The key each export restored this run is stored under.
        self.restored: dict[str, str] = {}
        self.digests = InputDigests(version)

    def candidates(self, name: str) -> list[Kept]:
        """The stored exports of ``name``, newest first, each with the folder it is in."""
        if name not in self._entries:
            found: list[Kept] = []
            entries = [one for one in (self.root / name).glob(f"*/{ENTRY}") if not one.parent.name.endswith(".new")]
            for entry in newest_first(entries):
                folder = entry.parent
                try:
                    held = Entry.model_validate_json(entry.read_text(encoding="utf-8"))
                except (OSError, ValidationError):
                    continue
                if held.format == FORMAT:
                    found.append((folder, held))
            self._entries[name] = found
        return self._entries[name]

    # ------------------------------------------------------------------ keys

    def _code(self, name: str, models: Sequence[Sequence[str]]) -> str:
        """The digest of the code ``name``'s export reaches; of the whole package where a part of it
        is defined outside the package, whose imports are not read."""
        reach = package_reach()
        owner = self.classes.get(name)
        entries = {*MACHINERY, *(module for module, _qualified in models), *([owner.__module__] if owner else [])}
        return reach.digest(*entries, recorded=True) if entries <= reach.files.keys() else code_digest()

    def key(
        self,
        name: str,
        asked: Asked,
        models: Sequence[Sequence[str]],
        deps: dict[str, str],
    ) -> str:
        """The fingerprint of one repository's inputs, given what it read.

        Args:
            asked: What it read.
            models: Its row ``models``: a subclass can be defined where its module does not reach.
            deps: The key of each repository it read.
        """
        version = self.version
        prefix = getattr(self.classes.get(name), "section_prefix", None)
        listed = (
            [one for one in version.available_sections() if one.startswith(prefix)]
            if prefix
            else []
        )
        return digest_text(
            str(FORMAT),
            self._code(name, models),
            name,
            str(version.strict),
            str(self.typescript),
            *self.digests.lines(asked.sections, asked.facts, asked.inputs),
            "|listed",
            *listed,
            "|deps",
            *(f"{one}={deps[one]}" for one in sorted(deps)),
        )

    def resolve(self, name: str) -> Kept | None:
        """The stored export of ``name`` whose inputs have not changed, the newest where several stand, or ``None``."""
        return next(iter(self.standing(name).values()), None)

    def standing(self, name: str) -> dict[str, Kept]:
        """Every stored export of ``name`` whose inputs have not changed, by its key, newest first.

        An export stands when the key made now from what it read equals the key it was stored under, and each
        repository it read still stands under the key it had then: a change anywhere below it makes it unusable.
        Two can stand for the same inputs, having recorded different reads, and an export made from either is as good. One that read a repository this build has none of is never used again.
        """
        if name not in self._standing:
            found = self._standing[name] = {}
            for folder, held in self.candidates(name):
                if (held.deps.keys() == set(held.asked.repositories)
                        and all(key in self.standing(one) for one, key in held.deps.items())
                        and self.key(name, held.asked, held.models, held.deps) == held.key):
                    found[held.key] = (folder, held)
        return self._standing[name]

    # ------------------------------------------------------------ restore/store

    def restore(self, name: str, kept: Kept, root: Path) -> RepoResult:
        """Write a stored export's files under ``root`` and describe it as a build would."""
        folder, found = kept
        data = folder / DATA
        # An entry kept for a TypeScript export holds its data; one without it is
        # unusable, and the caller builds the repository instead.
        if self.typescript and not data.is_file():
            raise FileNotFoundError(data)
        for number, relative in enumerate(found.files):
            target = root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(folder / str(number), target)
        # The newest are the ones kept: an entry in use is not the oldest.
        os.utime(folder / ENTRY)
        self.restored[name] = found.key
        return RepoResult(
            name,
            rows=found.rows,
            keyed=found.keyed,
            files=found.files,
            problems=found.problems,
            outside=found.outside,
            reads=found.asked.reads().as_json(),
            inputs=found.asked.inputs,
            models=found.models,
            data=data.read_text(encoding="utf-8") if data.is_file() else None,
        )

    def store(self, result: RepoResult, key: str, deps: dict[str, str], root: Path) -> None:
        """Keep a fresh export under its key, with the key of each repository it read."""
        # Files are kept under their number in the entry's list and not under
        # their export path: that path is already long, and the cache sits
        # inside another tree, so a mirrored layout runs past Windows' limit.
        folder = self.root / result.name / key[:12]
        # Named for this process: several exports (builds re-derived side by
        # side) may store the same entry at once.
        building = folder.with_name(f"{key[:12]}.{os.getpid()}.new")
        shutil.rmtree(building, ignore_errors=True)
        building.mkdir(parents=True, exist_ok=True)
        for number, relative in enumerate(result.files):
            shutil.copyfile(root / relative, building / str(number))
        if result.data is not None:
            (building / DATA).write_text(result.data, encoding="utf-8")
        entry = Entry(format=FORMAT, key=key, asked=asked_of(result), deps=deps, models=result.models, rows=result.rows,
                      keyed=result.keyed, files=result.files, problems=result.problems, outside=result.outside)
        (building / ENTRY).write_text(entry.model_dump_json(), encoding="utf-8")
        shutil.rmtree(folder, ignore_errors=True)
        try:
            building.rename(folder)
        except OSError:
            # Another process stored the same entry first; the key names its
            # content, so that one is this one.
            shutil.rmtree(building, ignore_errors=True)
            if not folder.is_dir():
                raise
        self._entries.pop(result.name, None)
        for old, _ in self.candidates(result.name)[KEPT:]:
            shutil.rmtree(old, ignore_errors=True)
