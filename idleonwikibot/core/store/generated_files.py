"""Every read of a generated file, plain or compacted.

An older build's JSON under ``sections/<v>/`` and ``exported/<v>/{repo,list,logic}/`` is kept gzipped
beside where the plain file was (``x.json`` becomes ``x.json.gz``); the newest
build, ``exported/latest/`` and ``exported/history/`` stay plain. A reader names
the plain path and reads it here, which finds the overlay's copy before the shared
folder's (:func:`paths.reading`) and the plain file before the compacted one. A
path is never opened directly: a compacted file has no plain copy to open.

    text = generated_files.read_text(sections / label / "ItemDefs.json")
    names = [one.stem for one in generated_files.json_files(sections / label)]
"""

from __future__ import annotations

import gzip
import json
import os
from collections.abc import Iterator
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.extract.game_values import Json

#: What a compacted file adds to the plain file's name.
COMPACTED = ".gz"

#: The files a build keeps compacted once it is no longer the newest.
COMPACTS = ".json"


def compacted(path: Path) -> Path:
    """The compacted file of the plain `path`."""
    return path.with_name(path.name + COMPACTED)


def plain(path: Path) -> Path:
    """The plain name of `path`, compacted or not."""
    return path.with_name(path.name.removesuffix(COMPACTED))


def place(path: Path) -> Path:
    """Where a folder or a file that is never compacted is read from (:func:`paths.reading`).

    Raises:
        ValueError: For a JSON file, which may be compacted: it is read with
            :func:`read_json`, :func:`read_text` or :func:`read_bytes`.
    """
    if path.suffix == COMPACTS:
        raise ValueError(f"{path} may be compacted: read it with generated_files.read_json/read_text/read_bytes")
    return paths.reading(path)


def located(path: Path) -> Path | None:
    """The file a reader of `path` opens: the plain one, else the compacted one, else None."""
    found = paths.reading(path)
    if found.is_file():
        return found
    packed = paths.reading(compacted(path))
    return packed if packed.is_file() else None


def exists(path: Path) -> bool:
    """Whether `path` can be read, plain or compacted."""
    return located(path) is not None


def read_bytes(path: Path) -> bytes:
    """`path`'s plain content.

    Raises:
        FileNotFoundError: If neither the plain nor the compacted file exists.
    """
    found = located(path)
    if found is None:
        raise FileNotFoundError(f"{path} (nor {compacted(path).name})")
    data = found.read_bytes()
    return gzip.decompress(data) if found.name.endswith(COMPACTED) else data


def read_text(path: Path) -> str:
    """`path`'s plain content as text."""
    return read_bytes(path).decode("utf-8")


def read_json(path: Path) -> Json:
    """`path`'s JSON."""
    loaded: Json = json.loads(read_bytes(path))
    return loaded


def json_files(directory: Path, *, recursive: bool = False) -> list[Path]:
    """The JSON files a reader of `directory` sees, by their plain names, sorted.

    The overlay's and the shared folder's (:func:`paths.layers`), each named once.
    """
    if not recursive:
        # A repository naming its sections by a prefix asks for this list, so it is read by names alone.
        names = {name.removesuffix(COMPACTED) for layer in paths.layers(directory) if layer.is_dir() for name in os.listdir(layer)}
        return sorted(directory / name for name in names if name.endswith(COMPACTS))
    return sorted({
        directory / plain(one).relative_to(layer)
        for layer in paths.layers(directory)
        for one in _walked(layer)
    })


def _walked(layer: Path) -> Iterator[Path]:
    if not layer.is_dir():
        return
    for pattern in (f"*{COMPACTS}", f"*{COMPACTS}{COMPACTED}"):
        yield from layer.rglob(pattern)


def keep_cache(path: Path, text: str) -> None:
    """Replace a cache file whole: written aside, then renamed over.

    Parallel workers write one at once, and on Windows a rename over a file
    another process is replacing fails. A cache only saves time, so a write that
    loses that race is dropped and the other worker's copy stands.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    aside = path.with_name(f"{path.name}.{os.getpid()}")
    aside.write_text(text, encoding="utf-8")
    try:
        os.replace(aside, path)
    except PermissionError:
        aside.unlink(missing_ok=True)


def compact(path: Path) -> int:
    """Gzip the plain JSON file `path` in place: written, read back and compared, then the plain file removed.

    Returns the bytes saved.

    Raises:
        ValueError: If the compacted file does not read back as the plain one;
            the plain file is then kept.
    """
    data = path.read_bytes()
    target = compacted(path)
    target.write_bytes(gzip.compress(data))
    if gzip.decompress(target.read_bytes()) != data:
        target.unlink()
        raise ValueError(f"{target} does not read back as {path}; the plain file is kept")
    path.unlink()
    return len(data) - target.stat().st_size


#: The folders of a build's export kept compacted once it is older: its rows and its rules.
COMPACTED_EXPORT = ("repo", "list", "logic")


def compactable(sections: Path, exported: Path) -> list[Path]:
    """The plain JSON files of one older build that :func:`compact` compacts: its sections, and its export's :data:`COMPACTED_EXPORT`."""
    found = sorted(sections.glob(f"*{COMPACTS}")) if sections.is_dir() else []
    for folder in COMPACTED_EXPORT:
        if (exported / folder).is_dir():
            found += sorted((exported / folder).rglob(f"*{COMPACTS}"))
    return found
