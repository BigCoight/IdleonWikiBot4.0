"""Many small files written side by side: most of such an export is waiting on the disk, a file at a time."""

from __future__ import annotations

from concurrent.futures import Future, ThreadPoolExecutor
from pathlib import Path

from idleonwikibot.overrides.constants import bot_parameter

#: How many files are written at once.
WRITING = bot_parameter(8, why="where more writes at once stop being faster on one disk")


class Writes:
    """Files being written, all of them on disk once :meth:`finish` returns."""

    def __init__(self) -> None:
        self._pool = ThreadPoolExecutor(WRITING)
        self._begun: list[Future[int]] = []

    def write(self, path: Path, data: bytes) -> None:
        self._begun.append(self._pool.submit(path.write_bytes, data))

    def finish(self) -> None:
        """Wait for every write, and raise what one raised."""
        self._pool.shutdown()
        for one in self._begun:
            one.result()
