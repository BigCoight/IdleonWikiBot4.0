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

import json
import os
import shutil
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from idleonwikibot.core.export.input_digests import InputDigests
from idleonwikibot.core.export.parts import RepoResult
from idleonwikibot.core.store.code_reach import package_reach
from idleonwikibot.core.store.fingerprint import code_digest, digest_text
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.version import Version

#: Raised when what an entry holds, or how its key is made, changes.
FORMAT = 2

#: How many stored exports a repository keeps, the last used first: the latest build's and
#: the one before it, for the main checkout and the branches in work.
KEPT = 6

#: What writes every export, whichever repository it is of.
MACHINERY = ("idleonwikibot.core.export.parts", "idleonwikibot.core.export.cache")

ENTRY = "entry.json"
DATA = "data.ts"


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
        self._entries: dict[str, list[tuple[Path, dict[str, Any]]]] = {}
        self._resolved: dict[str, tuple[Path, dict[str, Any]] | None] = {}
        self.digests = InputDigests(version)

    def candidates(self, name: str) -> list[tuple[Path, dict[str, Any]]]:
        """The stored exports of ``name``, newest first, each with the folder it is in."""
        if name not in self._entries:
            found: list[tuple[Path, dict[str, Any]]] = []
            folders = [
                one for one in (self.root / name).glob("*")
                if (one / ENTRY).is_file() and not one.name.endswith(".new")
            ]
            for folder in sorted(folders, key=lambda one: (one / ENTRY).stat().st_mtime_ns, reverse=True):
                try:
                    held = json.loads((folder / ENTRY).read_text(encoding="utf-8"))
                except (OSError, ValueError):
                    continue
                if held.get("format") == FORMAT:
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
        return reach.digest(*entries) if entries <= reach.files.keys() else code_digest()

    def key(
        self,
        name: str,
        reads: dict[str, Any],
        inputs: Sequence[str],
        models: Sequence[Sequence[str]],
        deps: dict[str, str],
    ) -> str:
        """The fingerprint of one repository's inputs, given what it read.

        Args:
            reads: Its :class:`RepoResult` ``reads``.
            inputs: Its ``inputs``.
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
            *self.digests.lines(reads.get("sections", []), reads.get("facts", {}), inputs),
            "|listed",
            *listed,
            "|deps",
            *(f"{one}={deps[one]}" for one in sorted(deps)),
        )

    def resolve(self, name: str) -> tuple[Path, dict[str, Any]] | None:
        """The stored export of ``name`` whose inputs have not changed, or ``None``.

        An export is usable when the key made now from what it read equals the key
        it was stored under. Its repositories are resolved the same way, so a
        change anywhere below it makes it unusable.
        """
        if name not in self._resolved:
            self._resolved[name] = None
            for folder, held in self.candidates(name):
                deps: dict[str, str] = {}
                for one in held["reads"].get("repositories", []):
                    below = self.resolve(one)
                    if below is None:
                        break
                    deps[one] = below[1]["key"]
                else:
                    if self.key(name, held["reads"], held["inputs"], held["models"], deps) == held["key"]:
                        self._resolved[name] = (folder, held)
                        break
        return self._resolved[name]

    # ------------------------------------------------------------ restore/store

    def restore(self, name: str, kept: tuple[Path, dict[str, Any]], root: Path) -> RepoResult:
        """Write a stored export's files under ``root`` and describe it as a build would."""
        folder, found = kept
        data = folder / DATA
        # An entry kept for a TypeScript export holds its data; one without it is
        # unusable, and the caller builds the repository instead.
        if self.typescript and not data.is_file():
            raise FileNotFoundError(data)
        for number, relative in enumerate(found["files"]):
            target = root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(folder / str(number), target)
        # The newest are the ones kept: an entry in use is not the oldest.
        os.utime(folder / ENTRY)
        return RepoResult(
            name,
            rows=found["rows"],
            keyed=found["keyed"],
            files=list(found["files"]),
            problems=list(found["problems"]),
            outside=list(found["outside"]),
            reads=found["reads"],
            inputs=list(found["inputs"]),
            models=[(a, b) for a, b in found["models"]],
            data=data.read_text(encoding="utf-8") if data.is_file() else None,
        )

    def store(self, result: RepoResult, key: str, root: Path) -> None:
        """Keep a fresh export under its key, replacing the one before."""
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
        (building / ENTRY).write_text(
            json.dumps(
                {
                    "format": FORMAT,
                    "key": key,
                    "rows": result.rows,
                    "keyed": result.keyed,
                    "files": result.files,
                    "problems": result.problems,
                    "outside": result.outside,
                    "reads": result.reads,
                    "inputs": result.inputs,
                    "models": result.models,
                }
            ),
            encoding="utf-8",
        )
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
