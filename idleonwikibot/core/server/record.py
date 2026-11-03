"""The tournament, one compact line per shop day, kept without the game installed.

``record`` signs in, reads ``_TOURNAMENT`` and ``_vars`` and appends the reading to
``archive-server/tournament-history.jsonl``. It needs no game install and writes
no snapshot, so it runs on a machine that holds nothing but the credentials.

**A line is the raw reading.** Companions are ``CompanionDB`` row indexes, as
the server sends them, because the id behind an index is the build's to say
and the repository maps it when it reads the file. A discount is not stored:
it is ``price < base``.

**The raids and the season are kept as the server writes them**: the raid
lineups (``RL``) and rewards (``RR``) as their packed strings, the division
points (``R``) and reward pets (``P``), and from ``_vars`` the season's number
and end. A key the server did not send is left out of the line.

**One line per shop day, ``S``.** A day already in the file adds nothing, and a
day nobody read is absent, never filled in.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from idleonwikibot.core.server import firestore, leaderboards
from idleonwikibot.core.server.auth import Credentials, SignInRefused, id_token
from idleonwikibot.core.server.bridge import TOURNAMENT, VARS
from idleonwikibot.core.server.firestore import Opener, urlopen

#: The history file's name inside the server archive.
HISTORY = "tournament-history.jsonl"

#: Shop rows and level-up rows: the document's columns, in line order.
SHOP = ("I", "B", "A")
LEVEL_UPS = ("LI", "LB", "LA")

#: The tournament document's other fields kept, each under its line key: the
#: tournament day, the raid day, the division points and reward pets, and the
#: raid rewards and lineups, one entry per difficulty.
TOURNAMENT_KEPT = {"T": "t", "RD": "rd", "R": "r", "P": "p", "RR": "rr", "RL": "rl"}

#: The server variables kept: the season's number, its end (seconds since
#: 1970, UTC), the division points, and the Pet Mart's free gem multiplier.
VARS_KEPT = {"tgt_season": "season", "tgt_EoS": "eos", "tgt_req": "req", "GemPM_x": "gem_pm"}


class RecordRefused(Exception):
    """The reading could not be turned into a line; the message says why."""


@dataclass(frozen=True, slots=True)
class Recorded:
    """What a run did."""

    day: int
    #: False when the day was already in the file.
    added: bool
    #: The leaderboards a line was added for.
    boards: tuple[str, ...] = ()


def _rows(fields: dict[str, Any], columns: tuple[str, str, str]) -> list[list[int]]:
    parts = [fields.get(name) or [] for name in columns]
    if len({len(part) for part in parts}) != 1:
        raise RecordRefused(f"{'/'.join(columns)} differ in length")
    return [[int(value) for value in row] for row in zip(*parts, strict=True)]


def line_for(
    document: dict[str, Any], taken: datetime, variables: dict[str, Any] | None = None
) -> dict[str, Any]:
    """The history line one ``_TOURNAMENT`` document, and ``_vars`` where read, make.

    Raises:
        RecordRefused: If the document has no shop day or its columns disagree.
    """
    fields = firestore.decode_document(document)
    day = fields.get("S")
    if not isinstance(day, int):
        raise RecordRefused("_TOURNAMENT has no shop day `S`")
    updated = str(document.get("updateTime") or "")
    line: dict[str, Any] = {
        "day": day,
        "at": taken.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "upd": updated.split(".")[0].removesuffix("Z") + "Z" if updated else None,
        "shop": _rows(fields, SHOP),
        "lvl": _rows(fields, LEVEL_UPS),
    }
    line |= _kept(fields, TOURNAMENT_KEPT)
    if variables is not None:
        line |= _kept(firestore.decode_document(variables), VARS_KEPT)
    return line


def _kept(fields: dict[str, Any], kept: dict[str, str]) -> dict[str, Any]:
    return {key: fields[name] for name, key in kept.items() if fields.get(name) is not None}


def read_lines(path: Path) -> list[dict[str, Any]]:
    """Every line of the history, oldest first. Empty when there is no file."""
    if not path.is_file():
        return []
    text = path.read_text(encoding="utf-8")
    return [json.loads(line) for line in text.splitlines() if line.strip()]


def append(path: Path, line: dict[str, Any]) -> bool:
    """Add ``line`` unless its day is already there. True when it was added."""
    if any(held.get("day") == line["day"] for held in read_lines(path)):
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(line, separators=(",", ":")) + "\n")
    return True


def run(
    credentials: Credentials,
    path: Path,
    opener: Opener = urlopen,
    now: Callable[[], datetime] = lambda: datetime.now(UTC),
) -> Recorded:
    """Sign in, read ``_TOURNAMENT`` and ``_vars``, append the day, then the leaderboards.

    ``_vars`` refused leaves the season out of the line rather than losing the day.

    Raises:
        SignInRefused: If the account could not sign in.
        RecordRefused: If the server refused the document or it has no usable shop.
    """
    opener = firestore.read_only(opener)
    token = id_token(credentials, opener)
    status, body = firestore.get(TOURNAMENT, token, opener)
    if status != 200 or not isinstance(body, dict):
        raise RecordRefused(f"{TOURNAMENT}: the server answered HTTP {status}")
    vars_status, variables = firestore.get(VARS, token, opener)
    held = variables if vars_status == 200 and isinstance(variables, dict) else None
    taken = now()
    line = line_for(body, taken, held)
    added = append(path, line)
    boards = leaderboards.record(
        firestore.decode_document(body),
        token,
        path.with_name(leaderboards.HISTORY),
        taken,
        opener,
    )
    return Recorded(line["day"], added, tuple(boards))


__all__ = ["HISTORY", "RecordRefused", "Recorded", "SignInRefused", "run"]
