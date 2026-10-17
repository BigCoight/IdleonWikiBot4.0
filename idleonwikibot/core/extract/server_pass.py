"""The game server's values for this build, written beside its data sections.

A build's data is not all in its bundle. The tournament shop, its level-ups and
the server variables are read by the client from the game's server, and
``archive-server/`` keeps what the server said, dated, with the hash of the
bundle that was installed when it was read. This pass takes **the newest
snapshot taken against this bundle** and writes each document it holds as a
section of its own, so a repository reads it the way it reads any other.

Nothing is written for a build no snapshot was taken against, and nothing for a
document the server refused: a section that is absent is a repository that is
skipped, which is the truth about a build whose server values nobody read.

**A section here is a reading, not a table the build ships.** Each one carries
``taken``, the moment the server was read, and ``updated``, the moment the
server says the document last changed.
"""

from __future__ import annotations

import json
from pathlib import Path

from idleonwikibot.core.extract.report import SectionResult
from idleonwikibot.core.server import leaderboards
from idleonwikibot.core.server.bridge import TOURNAMENT, VARS
from idleonwikibot.core.server.record import HISTORY, read_lines
from idleonwikibot.core.server.snapshot import NoSnapshot, every, load, newest

#: Each document read, and the section it is written as.
SECTIONS = {VARS: "_server_vars", TOURNAMENT: "_server_tournament"}

#: The tournament history, which is not a snapshot's document: every day recorded.
HISTORY_SECTION = "_server_tournament_history"

#: The leaderboard history: every line recorded, not a snapshot's document.
LEADERBOARD_SECTION = "_server_leaderboard_history"

#: Every reading of the server variables, from every snapshot: a variable that changes
#: on the server is known by the readings that saw each value, not by the newest alone.
VARS_HISTORY_SECTION = "_server_vars_history"


def _vars_readings(root: Path) -> list[dict[str, object]]:
    """The ``_vars`` document of every snapshot, oldest first, as read."""
    readings: list[dict[str, object]] = []
    for path in every(root):
        found = load(path)
        reading = found.documents.get(VARS)
        if reading is None or reading.document is None:
            continue
        readings.append({
            "taken": found.to_json()["taken"],
            "bundle": found.bundle,
            "updated": reading.document.get("updateTime"),
            "fields": reading.fields or {},
        })
    return readings


def server_pass(
    sha256: str, destination: Path, indent: int, root: Path
) -> list[SectionResult]:
    """Write the newest snapshot for one bundle, one section per document read.

    Args:
        sha256: The bundle's hash. Empty for a bundle read from a loose file
            with no identity, which matches no snapshot.
        destination: This build's sections directory.
        indent: JSON indentation.
        root: The server archive.
    """
    if not sha256:
        return []
    results: list[SectionResult] = []
    days = read_lines(root / HISTORY)
    if days:
        (destination / f"{HISTORY_SECTION}.json").write_text(
            json.dumps({"days": days}, indent=indent, ensure_ascii=False),
            encoding="utf-8",
        )
        results.append(
            SectionResult(
                name=HISTORY_SECTION,
                owner=HISTORY,
                module=None,
                offset=0,
                status="extracted",
                entries=len(days),
            )
        )
    boards = leaderboards.read_lines(root / leaderboards.HISTORY)
    if boards:
        (destination / f"{LEADERBOARD_SECTION}.json").write_text(
            json.dumps(
                {
                    "lines": boards,
                    "pets": leaderboards.read_pets(root / leaderboards.PETS),
                },
                indent=indent,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
        results.append(
            SectionResult(
                name=LEADERBOARD_SECTION,
                owner=leaderboards.HISTORY,
                module=None,
                offset=0,
                status="extracted",
                entries=len(boards),
            )
        )
    readings = _vars_readings(root)
    if readings:
        (destination / f"{VARS_HISTORY_SECTION}.json").write_text(
            json.dumps({"readings": readings}, indent=indent, ensure_ascii=False), encoding="utf-8"
        )
        results.append(
            SectionResult(
                name=VARS_HISTORY_SECTION,
                owner=VARS,
                module=None,
                offset=0,
                status="extracted",
                entries=len(readings),
            )
        )
    try:
        found = newest(root, sha256)
    except NoSnapshot:
        return results
    for path, section in SECTIONS.items():
        reading = found.documents.get(path)
        if reading is None or reading.document is None:
            continue
        fields = reading.fields or {}
        payload = {
            "taken": found.to_json()["taken"],
            "updated": reading.document.get("updateTime"),
            "fields": fields,
        }
        (destination / f"{section}.json").write_text(
            json.dumps(payload, indent=indent, ensure_ascii=False), encoding="utf-8"
        )
        results.append(
            SectionResult(
                name=section,
                owner=path,
                module=None,
                offset=0,
                status="extracted",
                entries=len(fields),
            )
        )
    return results
