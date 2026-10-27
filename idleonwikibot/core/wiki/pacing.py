"""How fast the bot may write to and render on the wiki, across every process on this machine.

The wiki runs on one small server. A write to a widely used page sets off re-rendering of thousands of pages, and a
render (``action=parse``) costs the server about 1.5 s, so a few workers each saving and rendering as fast as they can
cap its CPU. Every call to the wiki passes :func:`wait` with its kind; a kind with a gap waits until that long has
passed since the last call of the same kind **by any process**, so five worktrees running at once pace as one bot.

- ``write``: saves, uploads, purges, Cargo table rebuilds, deletions. :data:`WRITE_GAP` seconds apart.
- ``render``: ``action=parse``, ``expandtemplates``, the Scribunto console. :data:`RENDER_GAP` seconds apart.
- Reads (``query``, ``cargoquery``) are cheap and are not paced.

The gaps can be changed per run with ``IDLEON_WIKI_WRITE_GAP`` and ``IDLEON_WIKI_RENDER_GAP`` (seconds; ``0`` turns a
gap off, as the tests do). The shared state is a small file under the user's home, so every worktree finds it.
"""

from __future__ import annotations

import contextlib
import json
import os
import time
from pathlib import Path

from idleonwikibot.core.wiki.errors import Refused

#: Seconds between two writes to the wiki.
WRITE_GAP = 3.0
#: Seconds between two renders on the wiki.
RENDER_GAP = 0.5

#: API actions that write.
WRITES = frozenset({"edit", "upload", "purge", "cargorecreatetables", "delete", "move", "protect", "import"})
#: API actions that render pages on the server.
RENDERS = frozenset({"parse", "expandtemplates", "scribunto-console"})

#: The shared record of when each kind last ran, and the lock guarding it.
STATE = Path.home() / ".idleonwikibot" / "pace.json"
LOCK = STATE.with_suffix(".lock")
#: A lock older than this is taken to be left by a process that died holding it.
STALE_LOCK = 30.0


def kind_of(action: str) -> str | None:
    """``write``, ``render`` or ``None`` (not paced) for an API action."""
    if action in WRITES:
        return "write"
    if action in RENDERS:
        return "render"
    return None


def gap(kind: str) -> float:
    """The seconds a kind waits after the last call of its kind, from the environment where set."""
    default = WRITE_GAP if kind == "write" else RENDER_GAP
    said = os.environ.get(f"IDLEON_WIKI_{kind.upper()}_GAP", "")
    try:
        return max(0.0, float(said)) if said else default
    except ValueError:
        return default


#: Seconds this process has waited for each kind, so a run can say what the pacing cost it.
WAITED: dict[str, float] = {"write": 0.0, "render": 0.0}


def wait(action: str) -> float:
    """Wait until an ``action`` call may go to the wiki; returns the seconds waited."""
    kind = kind_of(action)
    if kind is None:
        return 0.0
    needed = gap(kind)
    if needed == 0:
        return 0.0
    waited = 0.0
    while True:
        with _locked():
            last = _read().get(kind, 0.0)
            ready = last + needed - time.time()
            if ready <= 0:
                state = _read()
                state[kind] = time.time()
                _write(state)
                WAITED[kind] += waited
                return waited
        pause = min(ready, needed)
        time.sleep(pause)
        waited += pause


class _locked:
    """An exclusive lock between processes, by creating a directory (atomic on every platform)."""

    def __enter__(self) -> None:
        LOCK.parent.mkdir(parents=True, exist_ok=True)
        while True:
            try:
                LOCK.mkdir()
                return
            except PermissionError:
                # Windows refuses to create a directory another thread or process is removing:
                # the lock is still held for that instant.
                time.sleep(0.05)
            except FileExistsError:
                try:
                    if time.time() - LOCK.stat().st_mtime > STALE_LOCK:
                        LOCK.rmdir()
                        continue
                except FileNotFoundError:
                    continue
                time.sleep(0.05)

    def __exit__(self, *_: object) -> None:
        with contextlib.suppress(FileNotFoundError):
            LOCK.rmdir()


def _read() -> dict[str, float]:
    try:
        return {str(k): float(v) for k, v in json.loads(STATE.read_text(encoding="utf-8")).items()}
    except (FileNotFoundError, ValueError, AttributeError):
        return {}


def _write(state: dict[str, float]) -> None:
    STATE.write_text(json.dumps(state), encoding="utf-8")


def admit(call: dict[str, str]) -> float:
    """Let one API call go to the wiki: refused if it asks for something the wiki must never do, then paced.

    Raises:
        Refused: A Cargo rebuild asking for a staging table. Cargo reads any value of
            ``createReplacement``, ``0`` included, as yes, and builds a ``__NEXT`` table
            beside the live one that waits for a switch nobody makes: a table is rebuilt in place.
    """
    if call.get("action") == "cargorecreatetables" and "createReplacement" in call:
        raise Refused("a Cargo table is rebuilt in place: createReplacement is never sent")
    return wait(str(call.get("action", "")))
