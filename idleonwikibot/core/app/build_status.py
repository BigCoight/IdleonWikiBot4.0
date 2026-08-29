"""Whether the installed build is already in the archive.

Decision 31 rejected an ``update`` button in the app: background execution,
progress streaming and a run that dies halfway are most of the work and none of
the value. What removes most of the reason to want one anyway is simply saying
when the install has moved on -- "new build, not yet captured" -- and naming the
command that captures it, which is all this module does.
"""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.core.extract.source import GameNotFound, load_bundle
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import VersionEntry


@dataclass(frozen=True, slots=True)
class BuildStatus:
    """What the installed game looks like next to the archive."""

    #: False when no Steam install could be found at all.
    found: bool
    #: The installed bundle's hash, when one was found.
    sha256: str | None = None
    #: The capture already holding this bundle, if there is one.
    captured: VersionEntry | None = None
    #: Why the install could not be read, when it could not.
    error: str | None = None

    @property
    def up_to_date(self) -> bool:
        return self.found and self.captured is not None


def check(archive: Archive) -> BuildStatus:
    """Compare the installed bundle's hash against the archive's register."""
    try:
        source = load_bundle()
    except GameNotFound as error:
        return BuildStatus(found=False, error=str(error))
    return BuildStatus(
        found=True, sha256=source.sha256, captured=archive.find(source.sha256)
    )
