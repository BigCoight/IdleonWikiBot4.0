"""A job's child process and its files: starting, ending, the logs and the run log.

The operating-system half of :mod:`app.jobs`. A child is started with
:data:`core.cli.progress.JOB_ENV` set, so it reports progress for the app, and
in its own process group, so :func:`kill` can end every process it started --
``facts-history`` reads its builds in a pool of worker processes, and ending
only the parent would leave them reading.
"""

from __future__ import annotations

import json
import os
import re
import signal
import subprocess
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from idleonwikibot.core.cli.progress import JOB_ENV

#: How many job logs are kept, newest first.
KEPT_LOGS = 100


def start(argv: Sequence[str], cwd: Path) -> subprocess.Popen[str]:
    """Start ``argv`` in ``cwd`` with its output piped back, line by line.

    ``PYTHONUNBUFFERED`` goes in the environment rather than ``-u`` in the
    argv: piped, a child buffers its output and a ten-minute ``update`` would
    deliver everything at the end. Putting it in the environment keeps the
    argv exactly what a person would type.
    """
    options: dict[str, Any] = {"start_new_session": True}
    if sys.platform == "win32":
        options = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP}
    return subprocess.Popen(  # noqa: S603 - argv built by this package
        list(argv),
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
        bufsize=1,
        env={**os.environ, "PYTHONUNBUFFERED": "1", "PYTHONIOENCODING": "utf-8", JOB_ENV: "1"},
        **options,
    )


def kill(process: subprocess.Popen[str]) -> None:
    """End the process and every process it started."""
    if sys.platform == "win32":
        subprocess.run(  # noqa: S603 - a fixed system tool and a pid
            ["taskkill", "/F", "/T", "/PID", str(process.pid)],  # noqa: S607
            capture_output=True,
            check=False,
        )
    else:
        os.killpg(process.pid, signal.SIGTERM)


def prune(log_root: Path, keep: int) -> None:
    """Remove all but the newest ``keep`` logs. Names start with their time."""
    logs = sorted(log_root.glob("*.log"))
    for old in logs[: max(0, len(logs) - keep)]:
        old.unlink(missing_ok=True)


def read_log(log_root: Path, name: str) -> str:
    """A finished job's log by its file name.

    Raises:
        KeyError: For a name that is not a log in ``log_root``; a path is never
            followed out of it.
    """
    if not re.fullmatch(r"[0-9]{8}-[0-9]{6}-[a-z0-9-]+\.log", name):
        raise KeyError(f"no such job log: {name}")
    path = log_root / name
    if not path.is_file():
        raise KeyError(f"no such job log: {name} (the newest {KEPT_LOGS} are kept)")
    return path.read_text(encoding="utf-8", errors="replace")


def append_run(run_log: Path, entry: dict[str, Any]) -> None:
    """Add one finished job's line to the run log."""
    run_log.parent.mkdir(parents=True, exist_ok=True)
    with run_log.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry) + "\n")


def recent_runs(run_log: Path, limit: int = 20) -> list[dict[str, Any]]:
    """The run log's last ``limit`` entries, newest first; none for no log."""
    if not run_log.is_file():
        return []
    out: list[dict[str, Any]] = []
    for line in reversed(run_log.read_text(encoding="utf-8").splitlines()):
        if len(out) == limit:
            break
        if line.strip():
            out.append(json.loads(line))
    return out


__all__ = ["KEPT_LOGS", "append_run", "kill", "prune", "read_log", "recent_runs", "start"]
