"""Start the previous build's re-derivation while the new build is being extracted.

``update`` ends by comparing the new build with the one before it, and the one
before it is rebuilt from its archived bundle unless the cache already holds
what today's code makes of it. That rebuild reads nothing the new build writes, so it runs in a
second process from the start, and by the time the comparison asks for it the
cache already holds it (or, if it is still running, the comparison follows it as
it follows any rebuild in flight).

The rebuild is the one :func:`store.rederive.rederive` does; this only chooses
when it starts. Its failure is not this module's to report: the comparison asks
for the rebuild itself and reports what happens then.
"""

from __future__ import annotations

import contextlib
from concurrent.futures import Future, ProcessPoolExecutor
from pathlib import Path

from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.rederive import rederive
from idleonwikibot.core.store.rederived_cache import REDERIVED, served


def _rederive(archive_root: Path, sha256: str) -> None:
    archive = Archive(archive_root)
    entry = next(one for one in archive.entries() if one.sha256 == sha256)
    rederive(archive, entry)


class EarlyPredecessor:
    """The previous build's rebuild, started in another process if it will be needed."""

    def __init__(self, archive: Archive, at_the_time: bool, workers: int, label: str | None = None) -> None:
        self._pool: ProcessPoolExecutor | None = None
        self._future: Future[None] | None = None
        #: The label being rebuilt, or ``None`` when nothing was started.
        self.label: str | None = None
        if at_the_time or workers == 1:
            return
        entries = archive.in_build_order()
        labels = [one.label for one in entries]
        # A build not yet filed is newer than every one that is.
        entries = entries[: labels.index(label)] if label in labels else entries
        if not entries:
            return
        previous = entries[-1]
        if served(REDERIVED / previous.short_hash) or not archive.has_bundle(previous.sha256):
            return
        self._pool = ProcessPoolExecutor(max_workers=1)
        self._future = self._pool.submit(_rederive, archive.root, previous.sha256)
        self.label = previous.label

    def finish(self) -> None:
        """Wait for the rebuild, if one was started; the comparison reads its result from the cache."""
        if self._future is not None:
            with contextlib.suppress(Exception):  # the comparison rebuilds and reports it
                self._future.result()
            self._future = None
        if self._pool is not None:
            self._pool.shutdown()
            self._pool = None
