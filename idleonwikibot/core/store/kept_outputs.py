"""The files one stage of a build's work wrote, kept by what it read, so the same work is done once.

An update reads a build, and the comparison after it derives that build and the one before it again with the
same code. A stage that is a function of the bundle and its code is kept here: its files under a key of its
inputs' content and of the code it reaches (:mod:`core.store.code_reach`). The key names everything the stage
reads; a stage that reads something its caller does not key would be served stale, so a caller keys content,
never a path or a label.
"""

from __future__ import annotations

import os
import shutil
from collections.abc import Callable, Iterable
from pathlib import Path

from pydantic import BaseModel

from idleonwikibot.core.store.code_reach import package_reach
from idleonwikibot.core.store.fingerprint import (
    digest_bytes,
    digest_text,
    newest_first,
    short_key,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.paths import CACHE_ROOT

#: Where stages are kept: one folder per stage, one entry per key.
KEPT = CACHE_ROOT / "stages"

#: Raised when what an entry holds, or how its key is made, changes.
FORMAT = "2"

#: How many entries a stage keeps, the last used first: two builds, for the main checkout and
#: the branches in work.
ENTRIES = bot_parameter(6, why="two builds, for the main checkout and the branches in work")

#: An entry's own file: what the stage reported, and its files' names.
ENTRY = "entry.json"


def folder_digest(folder: Path, leaving: Iterable[str] = ()) -> str:
    """The digest of every file directly in ``folder`` but those named in ``leaving``."""
    out = set(leaving)
    return digest_text(*(f"{one.name}={digest_bytes(one.read_bytes())}"
                         for one in sorted(folder.iterdir()) if one.is_file() and one.name not in out))


def kept[M: BaseModel](
    stage: str, inputs: Iterable[str], code: Iterable[str], into: Path, report: type[M],
    work: Callable[[], tuple[list[Path], M]], root: Path | None = None,
) -> M:
    """``work``'s report, its files written under ``into``: by ``work``, or copied from when it last ran.

    Args:
        stage: The stage's name, which is its folder.
        inputs: The digest of each thing the stage reads.
        code: The modules the stage starts from.
        into: The folder the stage writes; every file ``work`` returns is under it.
        report: What the stage reports.
        work: Does the stage: the files it wrote, and its report.
        root: Where stages are kept; :data:`KEPT` by default.
    """
    key = short_key(FORMAT, stage, package_reach().digest(*code), *inputs)
    entry = (root or KEPT) / stage / key
    found = _restored(entry, into)
    if found is not None:
        return report.model_validate_json(found)
    files, said = work()
    _keep(entry, files, into, said.model_dump_json())
    return said


class _Entry(BaseModel):
    """What an entry holds: its files' places under the folder the stage writes, and what the stage reported."""

    files: list[str]
    report: str


def _restored(entry: Path, into: Path) -> str | None:
    """The entry's report with its files copied under ``into``, or None where there is no whole entry."""
    try:
        held = _Entry.model_validate_json((entry / ENTRY).read_text(encoding="utf-8"))
        for number, name in enumerate(held.files):
            target = into / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(entry / str(number), target)
        # The last used are the ones kept.
        os.utime(entry)
    except (OSError, ValueError):
        return None
    return held.report


def _keep(entry: Path, files: list[Path], into: Path, report: str) -> None:
    # Files are kept by number: an entry sits deep in another tree, and a mirrored path can pass
    # the system's limit.
    building = entry.with_name(f"{entry.name}.{os.getpid()}.new")
    shutil.rmtree(building, ignore_errors=True)
    building.mkdir(parents=True)
    for number, file in enumerate(files):
        shutil.copyfile(file, building / str(number))
    held = _Entry(files=[one.relative_to(into).as_posix() for one in files], report=report)
    (building / ENTRY).write_text(held.model_dump_json(), encoding="utf-8")
    try:
        building.rename(entry)
    except OSError:
        # Another process kept the same work first; the key names its content.
        shutil.rmtree(building, ignore_errors=True)
    whole = [one for one in entry.parent.iterdir() if one.is_dir() and not one.name.endswith(".new")]
    for old in newest_first(whole)[ENTRIES:]:
        shutil.rmtree(old, ignore_errors=True)
