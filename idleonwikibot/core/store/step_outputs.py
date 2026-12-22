"""A step's outputs on disk: moved aside while the step runs, put back when it fails, and taken over from elsewhere."""

from __future__ import annotations

import os
import shutil
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from idleonwikibot.overrides.constants import bot_parameter

#: The suffix an output carries while its step runs.
ASIDE = ".previous"

#: How many files of an output are removed at once.
REMOVING = bot_parameter(8, why="where more unlinks at once stop being faster on one disk")


def restore(output: Path) -> bool:
    """Put back the copy a step that died left aside; True if there was one."""
    if not aside(output).exists():
        return False
    remove(output)
    aside(output).rename(output)
    return True


def take_over(output: Path, source: Path) -> None:
    """Make ``output`` what ``source`` is, by a rename: gone where ``source`` holds nothing."""
    restore(output)
    if output.exists():
        output.rename(aside(output))
    if source.exists():
        output.parent.mkdir(parents=True, exist_ok=True)
        source.rename(output)
    remove(aside(output))


def roll_back(outputs: tuple[Path, ...]) -> None:
    for output in outputs:
        remove(output)
        if aside(output).exists():
            aside(output).rename(output)


def aside(output: Path) -> Path:
    return output.with_name(output.name + ASIDE)


def remove(path: Path) -> None:
    """Remove one declared output, never following a link."""
    if path.is_symlink() or path.is_file():
        path.unlink()
    elif path.exists():
        # A build's pictures are thousands of files, and each unlink waits on the disk.
        files = [Path(folder) / name for folder, _folders, names in os.walk(path) for name in names]
        with ThreadPoolExecutor(REMOVING) as pool:
            list(pool.map(os.unlink, files))
        shutil.rmtree(path)
