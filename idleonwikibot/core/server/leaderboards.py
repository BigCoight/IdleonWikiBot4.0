"""The top three of each tournament division and raid tier, one line per change.

``record`` reads six game-wide documents and appends to
``archive-server/leaderboard-history.jsonl``. The names are the players' public
display names, kept on purpose.

**Where the boards are.** ``firebase.js`` reads ``_T_LEAD/T<n>`` and
``_RD_LEAD/R<n>`` with ``n`` the division or tier index, one document each, the
field ``d`` holding the ranked entries (``fetchTournamentLeaderboard`` and
``fetchRaidLeaderboard``, called for every index in the client's init loop in
``ActorEvents_741``). ``n`` is **not** the day: a document is overwritten when
the next tournament or raid ends, so the day comes from ``_TOURNAMENT`` (``T``
for tournaments, ``RD`` for raids) as read in the same run.

**Entry layout.** ``d`` is a list of packed strings, best first:

- tournament: ``"name,points,pet,pet,..."``, each pet one number;
- raid: ``"name:survived,power:pet,flag;pet,flag;..."``, the pets that survived
  (the client's "Pets Survived"), the Pet Power that breaks a tie, and the team.

A name holds no ``,`` or ``:``. Anything else makes the board unreadable.

**A board is read only while its registration is open** (``C`` for tournaments,
``RC`` for raids): the client shows no results while it is closed, and the
documents then still hold the previous standing. A board that cannot be read is
skipped, never filled in.

**Pets are stored as numbers.** Each pet token (``"id,level"``, or one
``;``-separated part of a raid entry) is numbered in ``leaderboard-pets.json``
in order of first sight, and a line holds the numbers. The table only grows; a
number is never reused. An entry is stored as
``[name, score, [pet numbers]]``, and a raid entry adds its Pet Power as a fourth
value.

**A line is appended when the top three differs from the board's last line**,
whatever the day. The day is the one read in the same run; a final standing is
the last line for its day.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from idleonwikibot.core.server import firestore
from idleonwikibot.core.server.firestore import Opener

#: The history file's name inside the server archive.
HISTORY = "leaderboard-history.jsonl"

#: The pet table's file name: pet token -> number, so a line holds numbers.
PETS = "leaderboard-pets.json"

#: Divisions and tiers per kind, and how many places are kept.
BOARDS_PER_KIND = 3
PLACES = 3


@dataclass(frozen=True, slots=True)
class Kind:
    """One kind of board: where it lives and which fields of ``_TOURNAMENT`` go with it."""

    letter: str
    collection: str
    document: str
    day: str
    closed: str


KINDS = (
    Kind("T", "_T_LEAD", "T", "T", "C"),
    Kind("R", "_RD_LEAD", "R", "RD", "RC"),
)


def board_id(kind: Kind, index: int) -> str:
    """``T0``, ``R2``: the kind's letter and the index."""
    return f"{kind.letter}{index}"


def _number(text: str) -> int | float | None:
    """``"12742"`` as 12742, ``"1.5"`` as 1.5; None when it is not a number."""
    try:
        return int(text)
    except ValueError:
        try:
            return float(text)
        except ValueError:
            return None


def _entry(kind: Kind, packed: Any) -> list[Any] | None:
    """One packed entry as ``[name, score, [pet tokens]]`` (raids add the Pet Power)."""
    if not isinstance(packed, str):
        return None
    if kind.letter == "T":
        name, _, rest = packed.partition(",")
        score_text, _, pets = rest.partition(",")
        score = _number(score_text)
        if not name or score is None:
            return None
        return [name, score, [pet for pet in pets.split(",") if pet]]
    parts = packed.split(":", 2)
    if len(parts) != 3 or not parts[0]:
        return None
    survived_text, _, power_text = parts[1].partition(",")
    survived, power = _number(survived_text), _number(power_text)
    if survived is None or power is None:
        return None
    return [parts[0], survived, [pet for pet in parts[2].split(";") if pet], power]


def top_of(kind: Kind, fields: dict[str, Any]) -> list[list[Any]] | None:
    """The top entries of a decoded board document, or None when it cannot be read."""
    entries = fields.get("d")
    if not isinstance(entries, list) or not entries:
        return None
    top: list[list[Any]] = []
    for packed in entries[:PLACES]:
        entry = _entry(kind, packed)
        if entry is None:
            return None
        top.append(entry)
    return top


def read_pets(path: Path) -> dict[str, str]:
    """The pet table, number (as text) -> pet token. Empty when there is no file."""
    if not path.is_file():
        return {}
    table: dict[str, str] = json.loads(path.read_text(encoding="utf-8"))
    return table


def _numbered(top: list[list[Any]], table: dict[str, str]) -> list[list[Any]]:
    """``top`` with each pet token replaced by its number; new tokens extend ``table``."""
    numbers = {token: int(number) for number, token in table.items()}
    out: list[list[Any]] = []
    for name, score, pets, *power in top:
        for token in pets:
            if token not in numbers:
                numbers[token] = len(numbers) + 1
                table[str(numbers[token])] = token
        out.append([name, score, [numbers[token] for token in pets], *power])
    return out


def read_lines(path: Path) -> list[dict[str, Any]]:
    """Every line of the history, oldest first. Empty when there is no file."""
    if not path.is_file():
        return []
    text = path.read_text(encoding="utf-8")
    return [json.loads(line) for line in text.splitlines() if line.strip()]


def record(
    tournament: dict[str, Any],
    token: str,
    path: Path,
    taken: datetime,
    opener: Opener,
) -> list[str]:
    """Read the six boards and append those whose top three changed.

    Args:
        tournament: The decoded ``_TOURNAMENT`` fields, for the days and the
            registration flags.
        token: The ID token.
        path: The history file.
        taken: When the run read the server.
        opener: The network, or a stand-in for it.

    Returns:
        The ids of the boards a line was added for.
    """
    held = read_lines(path)
    pets_path = path.with_name(PETS)
    table = read_pets(pets_path)
    added: list[str] = []
    stamp = taken.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    for kind in KINDS:
        day = tournament.get(kind.day)
        if not isinstance(day, int) or tournament.get(kind.closed) is not False:
            continue
        for index in range(BOARDS_PER_KIND):
            board = board_id(kind, index)
            status, body = firestore.get(
                f"{kind.collection}/{kind.document}{index}", token, opener
            )
            if status != 200 or not isinstance(body, dict):
                continue
            found = top_of(kind, firestore.decode_document(body))
            if found is None:
                continue
            grown = dict(table)
            top = _numbered(found, grown)
            last = next((one for one in reversed(held) if one["board"] == board), None)
            if last is not None and last["top"] == top:
                continue
            line = {"board": board, "day": day, "at": stamp, "top": top}
            held.append(line)
            path.parent.mkdir(parents=True, exist_ok=True)
            if grown != table:
                table = grown
                pets_path.write_text(
                    json.dumps(table, separators=(",", ":"), ensure_ascii=False) + "\n",
                    encoding="utf-8",
                    newline="\n",
                )
            with path.open("a", encoding="utf-8", newline="\n") as handle:
                handle.write(
                    json.dumps(line, separators=(",", ":"), ensure_ascii=False) + "\n"
                )
            added.append(board)
    return added
