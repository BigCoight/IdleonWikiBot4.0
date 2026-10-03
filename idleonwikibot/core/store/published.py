"""When Valve published each build, read from the transcribed manifest list.

A capture records the Steam depot manifest it came from (`VersionEntry.manifest`),
and `docs/steam-manifests.md` gives every manifest's publish time as SteamDB lists
it. Joined, they date a build: **the day a build was published is the day what it
ships went live**, which no capture records about itself (`captured` is when the
archive looked at the build, and a recovery run captures fifty in an afternoon).

A capture with no manifest id, or one the list does not hold, has no date. Nothing
is inferred from the order of the list or the capture time: two manifests published
the same week fit either of two captures equally well.
"""

from __future__ import annotations

from datetime import datetime
from functools import cache
from pathlib import Path

from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.store.sweep import parse_list
from idleonwikibot.paths import DOCS_ROOT

#: The hand-transcribed list of every manifest of the depot.
MANIFESTS = DOCS_ROOT / "steam-manifests.md"


@cache
def _published(path: Path) -> dict[str, datetime]:
    if not path.is_file():
        return {}
    return {row.gid: row.when for row in parse_list(path.read_text(encoding="utf-8"))}


def published(entry: VersionEntry, manifests: Path = MANIFESTS) -> datetime | None:
    """When the capture's manifest was published (UTC), or None if nothing says."""
    if not entry.manifest:
        return None
    return _published(manifests).get(str(entry.manifest))
