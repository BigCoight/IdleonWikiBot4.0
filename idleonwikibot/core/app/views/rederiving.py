"""Whether two builds can be compared as kept, or one must be rederived first."""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.core.extract.errors import Carried
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import ArchivedVersion
from idleonwikibot.core.store.rederive import SECONDS_PER_BUILD, needs_rederiving
from idleonwikibot.core.store.rederived_cache import read_pair
from idleonwikibot.core.store.report import AT_THE_TIME, REDERIVED


@dataclass(frozen=True, slots=True)
class Rederiving:
    """A comparison whose re-derivation has to be built before it can be shown."""

    old_label: str
    new_label: str
    #: Which side is behind and what this code writes, in one sentence.
    why: str
    #: Roughly how long the build will take, in seconds. Measured, and shown as
    #: an estimate: the three stages are unequal enough that counting them would
    #: fill a bar at a rate unrelated to the wait.
    seconds: int
    #: False when the builds are already re-derived and only the comparison
    #: itself is to be built and kept.
    rederive: bool = True


class NeedsRederiving(Carried):
    """This pair has no usable re-derivation cached, so the page must build one."""

    def __init__(self, pending: Rederiving) -> None:
        super().__init__(pending.why)
        self.pending = pending


def comparable(
    archive: Archive, old_label: str | None, new_label: str | None
) -> tuple[ArchivedVersion, ArchivedVersion, str]:
    """The pair a comparison page should draw, and which question it answers.

    **The app never runs the pipeline inside a request.** A re-derivation is
    minutes and 124 MB per build, and a second route into the pipeline would not
    hold the one-run-at-a-time lock in `app.runner`, so a page view could
    interleave with an `update` writing into `archive/`. So this serves the
    cache, which answers in milliseconds, and raises where the cache cannot --
    leaving the route to run the real command through the runner that does hold
    the lock, and to show the page while it does.

    Raises:
        NeedsRederiving: If the pair is behind and nothing usable is cached.
        KeyError, ValueError: See `store.archive.Archive.resolve_pair`.
    """
    old, new = archive.resolve_pair(old_label, new_label)
    why = needs_rederiving((old, new))
    if why is None:
        return old, new, AT_THE_TIME
    ready = read_pair(archive, (old, new))
    if ready is None:
        raise NeedsRederiving(
            Rederiving(old.label, new.label, why, SECONDS_PER_BUILD * 2)
        )
    return ready[0], ready[1], REDERIVED
