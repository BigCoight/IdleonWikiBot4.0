"""What a repository reads besides sections, facts and repositories, by a name a stored export keeps.

A stored export is reused while everything it read is the same (:mod:`core.export.cache`), so each such read
is noted as it happens and digested again before the next reuse:

- a file (a history file, the archive's register), by its place in the generated folder or the checkout, so
  the same name means the same file in a branch's overlay and in the main checkout;
- one part of a JSON file, where the rest says nothing the reader takes;
- the files of a folder that fit a pattern, by their names;
- another build's sections, all of them;
- whether the build holds a section;
- the build's own label, where a row carries it;
- every fact, where a repository reads the facts section as it is;
- a walk of every repository or every fact, whose result any file of the package can change.
"""

from __future__ import annotations

import json
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.fingerprint import (
    code_digest,
    digest_bytes,
    digest_file,
    digest_json,
    digest_text,
)
from idleonwikibot.repos._core.reads import note_input

#: The build's label.
LABEL = "label"
#: The facts section, whole.
EVERY_FACT = "every fact"
#: A walk of the registry: every repository, or every fact.
REGISTRY = "registry"

#: A join worked out once for many readers, by its name: what it read is told beside the reader's own reads.
JOIN = "join "

_SECTION, _FILE, _PART, _LISTING, _FOLDER = "section ", "file ", "part ", "listing ", "folder "
_GENERATED, _CHECKOUT = "generated:", "checkout:"


def note_section_asked(name: str) -> None:
    """Record that whether the build holds section ``name`` was asked."""
    note_input(f"{_SECTION}{name}")


def note_file(path: Path) -> None:
    """Record that ``path`` was read, or looked for."""
    note_input(f"{_FILE}{_named(path)}")


def note_part(path: Path, *keys: str) -> None:
    """Record that only what ``keys`` lead to in the JSON file ``path`` was read, or looked for."""
    note_input(f"{_PART}{_named(path)}|{'|'.join(keys)}")


def note_listing(folder: Path, pattern: str) -> None:
    """Record that the files of ``folder`` fitting ``pattern`` were listed."""
    note_input(f"{_LISTING}{_named(folder)}|{pattern}")


def note_folder(folder: Path) -> None:
    """Record that any of the JSON files directly in ``folder`` may have been read."""
    note_input(f"{_FOLDER}{_named(folder)}")


def section_asked(name: str) -> str | None:
    """The section an input asks after, or None where it is another kind of input."""
    return name.removeprefix(_SECTION) if name.startswith(_SECTION) else None


def digest_of(name: str) -> str:
    """The digest of what a file, a listing, a folder or a registry walk gives now.

    Raises:
        ValueError: If ``name`` is none of those: the build's own, which its reader digests.
    """
    if name.startswith(_FILE):
        return _file_digest(_place(name.removeprefix(_FILE)))
    if name.startswith(_PART):
        place, *keys = name.removeprefix(_PART).split("|")
        return _part_digest(_place(place), keys)
    if name.startswith(_LISTING):
        folder, _, pattern = name.removeprefix(_LISTING).rpartition("|")
        return digest_text(*sorted(one.name for one in generated_files.place(_place(folder)).glob(pattern)))
    if name.startswith(_FOLDER):
        files = generated_files.json_files(_place(name.removeprefix(_FOLDER)))
        return digest_text(*(f"{one.name}={digest_bytes(generated_files.read_bytes(one))}" for one in files))
    if name == REGISTRY:
        return code_digest()
    raise ValueError(f"{name!r} is no file, listing, folder or registry walk")


def _file_digest(path: Path) -> str:
    if path.is_relative_to(paths.GENERATED_ROOT):
        return digest_bytes(generated_files.read_bytes(path)) if generated_files.exists(path) else "absent"
    return digest_file(path)


def _part_digest(path: Path, keys: list[str]) -> str:
    if not generated_files.exists(path):
        return "absent"
    found: Json = json.loads(generated_files.read_bytes(path))
    for key in keys:
        if not isinstance(found, dict) or key not in found:
            return "absent part"
        found = found[key]
    return digest_json(found)


def _named(path: Path) -> str:
    for root in (paths.OVERLAY_ROOT, paths.GENERATED_ROOT, paths.SHARED_GENERATED_ROOT):
        if root is not None and path.is_relative_to(root):
            return f"{_GENERATED}{path.relative_to(root).as_posix()}"
    if path.is_relative_to(paths.REPO_ROOT):
        return f"{_CHECKOUT}{path.relative_to(paths.REPO_ROOT).as_posix()}"
    return path.as_posix()


def _place(name: str) -> Path:
    if name.startswith(_GENERATED):
        return paths.GENERATED_ROOT / name.removeprefix(_GENERATED)
    if name.startswith(_CHECKOUT):
        return paths.REPO_ROOT / name.removeprefix(_CHECKOUT)
    return Path(name)
