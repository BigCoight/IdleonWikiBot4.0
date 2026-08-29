"""Run the real command in a real subprocess, and stream what it prints.

Not the handler in-process, for three reasons and the third is the one that
matters. A crash takes down a worker rather than the server. Output streams
without any capture plumbing. And the app **provably runs what you would have
typed**: :func:`argv_for` builds one argv, :func:`display` renders that same
argv for the page, and the subprocess runs it. There is no second route into the
pipeline for the app to drift down, because there is no second route at all.

**One run at a time.** Two concurrent ``update`` runs would interleave writes
into the archive, which is the one directory with no second copy. The lock is a
refusal rather than a queue: a second run is told what is already going and
declines. A queued ``update`` starting twenty minutes later, against a Steam
install that may have changed underneath it, is worse than one that never
started.

**Every run is recorded**, to ``generated/runs.jsonl``. A terminal has
scrollback; an app that makes these actions one click away has nothing unless it
keeps a record, and needs one more for exactly that reason.
"""

from __future__ import annotations

import json
import os
import shlex
import subprocess
import sys
import threading
import time
from collections.abc import Iterator, Mapping, Sequence
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from idleonwikibot.core.app.commands import ArgSpec, CommandSpec, Kind, Tier
from idleonwikibot.paths import REPO_ROOT, RUN_LOG

#: Form fields that are not arguments: which command to run, and the typed
#: confirmation. Anything else the form sends that is not an argument is an
#: error rather than something to drop.
RESERVED = frozenset({"command", "confirm"})

#: Suffix of the companion field that carries a three-state option's mode.
#: ``markdown__mode`` says which of the three ``markdown`` means.
MODE_SUFFIX = "__mode"

MODE_OMIT = "omit"
MODE_BARE = "bare"
MODE_VALUE = "value"


class ArgumentError(Exception):
    """The form sent something the command cannot be given."""


class ConfirmationError(Exception):
    """A command that writes to the archive was not confirmed by typing."""


class BusyError(Exception):
    """Something is already running, and only one thing runs at a time."""


@dataclass(frozen=True, slots=True)
class Running:
    """What is running now, for the refusal message a second run gets."""

    command_line: str
    started: str


_state_lock = threading.Lock()
_current: Running | None = None


def current() -> Running | None:
    """What is running, or None. Safe to call from any thread."""
    with _state_lock:
        return _current


@contextmanager
def claim(command_line: str) -> Iterator[None]:
    """Hold the one run slot, or refuse.

    Raises:
        BusyError: If a run is already in flight, naming it and when it started
            -- "busy" on its own tells the operator nothing they can act on.
    """
    global _current
    with _state_lock:
        if _current is not None:
            raise BusyError(
                f"{_current.command_line} has been running since "
                f"{_current.started}. One run at a time: two at once would "
                f"interleave writes into the archive."
            )
        _current = Running(command_line, _now())
    try:
        yield
    finally:
        with _state_lock:
            _current = None


def _now() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def display(argv: Sequence[str]) -> str:
    """The argv as you would type it: ``python -m idleonwikibot update --version 1.21``.

    ``argv[0]`` is this interpreter's full path, which is how the subprocess
    finds the same virtualenv the server runs in and is not what anybody types.
    Everything after it is shown exactly as it is passed.
    """
    return shlex.join(["python", *argv[1:]])


def _flag_value(arg: ArgSpec, values: Mapping[str, str]) -> list[str]:
    """A store_true argument: the flag, or nothing."""
    assert arg.flag is not None  # a positional cannot be a bare flag
    return [arg.flag] if values.get(arg.dest, "").strip() else []


def _optional_value(arg: ArgSpec, values: Mapping[str, str]) -> list[str]:
    """A three-state option, whose mode field says which of the three is meant.

    ``logic --markdown`` is the only one: absent means do not write, bare means
    write to the default directory, and a value means write there. All three are
    different, and a text box cannot say which an empty string is.

    Raises:
        ArgumentError: On an unknown mode, or a mode of ``value`` with nothing
            in the box.
    """
    assert arg.flag is not None
    mode = values.get(arg.dest + MODE_SUFFIX, MODE_OMIT).strip() or MODE_OMIT
    raw = values.get(arg.dest, "").strip()
    if mode == MODE_OMIT:
        return []
    if mode == MODE_BARE:
        return [arg.flag]
    if mode == MODE_VALUE:
        if not raw:
            raise ArgumentError(
                f"{arg.flag} was set to take a value but none was given. Choose "
                f"{MODE_BARE!r} for the flag on its own."
            )
        return [arg.flag, raw]
    raise ArgumentError(f"{arg.flag}: unknown mode {mode!r}")


def _positionals(pairs: Sequence[tuple[ArgSpec, str]], name: str) -> list[str]:
    """Positional values in declaration order, refusing a gap.

    argparse fills positionals left to right, so giving ``new`` while leaving
    ``old`` empty does not mean "the second one" -- it puts the value in the
    first. That reads as a typo and runs as a different command, so it is
    refused rather than reordered.

    Raises:
        ArgumentError: On a missing required positional, on a gap, or on a value
            that would be read as an option.
    """
    ordered: list[str] = []
    empty: str | None = None
    for arg, raw in pairs:
        if not raw:
            if arg.required:
                raise ArgumentError(f"{name}: {arg.dest} is required")
            empty = arg.dest
            continue
        if empty is not None:
            raise ArgumentError(
                f"{name}: {arg.dest} was given but {empty} before it was left "
                f"empty. argparse fills positionals left to right, so this "
                f"would put the value in {empty}."
            )
        if raw.startswith("-"):
            raise ArgumentError(
                f"{name}: {arg.dest} is {raw!r}, which would be read as an "
                f"option rather than a value."
            )
        ordered.append(raw)
    return ordered


def argv_for(spec: CommandSpec, values: Mapping[str, str]) -> list[str]:
    """The full argv for one command, or raise saying what the form got wrong.

    Positionals go before options. That is not cosmetic: ``logic``'s
    ``--markdown`` takes an optional value, so a positional after it would be
    swallowed as that value and the command would run against the wrong
    function.

    Raises:
        ArgumentError: On a field the command does not have, a missing required
            argument, or a positional that cannot be placed.
    """
    known = {arg.dest for arg in spec.args}
    modes = {
        arg.dest + MODE_SUFFIX
        for arg in spec.args
        if arg.kind is Kind.OPTIONAL_VALUE
    }
    unknown = sorted(set(values) - known - modes - RESERVED)
    if unknown:
        raise ArgumentError(
            f"{spec.name} has no argument called {', '.join(unknown)}. The form "
            f"is generated from the parser, so this is a bug rather than a typo."
        )

    positional: list[tuple[ArgSpec, str]] = []
    options: list[str] = []
    for arg in spec.args:
        raw = values.get(arg.dest, "").strip()
        if arg.kind is Kind.FLAG:
            options.extend(_flag_value(arg, values))
        elif arg.kind is Kind.OPTIONAL_VALUE:
            options.extend(_optional_value(arg, values))
        elif arg.positional:
            positional.append((arg, raw))
        elif raw:
            assert arg.flag is not None
            options.extend([arg.flag, raw])
        elif arg.required:
            raise ArgumentError(f"{spec.name}: {arg.flag} is required")

    return [
        sys.executable,
        "-m",
        "idleonwikibot",
        *spec.path,
        *_positionals(positional, spec.name),
        *options,
    ]


def _forced(spec: CommandSpec, values: Mapping[str, str]) -> bool:
    """Whether ``--force`` is ticked.

    ``--force`` is never a checkbox that can be ticked in passing: ticking it
    pulls the whole run up to typed confirmation, whatever tier the command sits
    in otherwise.
    """
    return any(
        arg.dest == "force" and values.get(arg.dest, "").strip()
        for arg in spec.args
        if arg.kind is Kind.FLAG
    )


def confirmation_phrase(spec: CommandSpec, values: Mapping[str, str]) -> str | None:
    """What must be typed before this runs, or None if nothing need be.

    The capture's own label, not an OK button -- typing ``1.21`` is an act about
    *this* capture, where clicking OK is an act about nothing. A command with no
    label field falls back to its own name, which is still something the
    operator has to have read.
    """
    if spec.tier is not Tier.WRITES_ARCHIVE and not _forced(spec, values):
        return None
    for dest in spec.confirm_by:
        typed = values.get(dest, "").strip()
        if typed:
            return typed
    return spec.name


def check_confirmation(spec: CommandSpec, values: Mapping[str, str]) -> None:
    """Refuse unless the confirmation phrase was typed back exactly.

    Raises:
        ConfirmationError: If it was not.
    """
    wanted = confirmation_phrase(spec, values)
    if wanted is None:
        return
    if values.get("confirm", "").strip() != wanted:
        raise ConfirmationError(
            f"{spec.name} writes to the archive, which has no second copy. "
            f"Type {wanted!r} to confirm."
        )


def _record(
    log_path: Path, argv: Sequence[str], exit_code: int, started: str, elapsed: float
) -> None:
    """Append one line to the run log, and never fail the run over it."""
    entry = {
        "started": started,
        "elapsed": round(elapsed, 2),
        "exit_code": exit_code,
        "command": display(argv),
    }
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry) + "\n")


def recent_runs(limit: int = 20, log_path: Path | None = None) -> list[dict[str, object]]:
    """The last few runs, newest first. An absent log is no runs, not an error."""
    log_path = log_path or RUN_LOG
    if not log_path.is_file():
        return []
    lines = log_path.read_text(encoding="utf-8").splitlines()
    out: list[dict[str, object]] = []
    for line in reversed(lines):
        if len(out) == limit:
            break
        if line.strip():
            out.append(json.loads(line))
    return out


def execute(argv: Sequence[str], log_path: Path | None = None) -> Iterator[str]:
    """Run argv, yielding the command line, then output as it arrives, then a summary.

    The command line is the stream's own first line rather than something the
    page renders separately, so what is shown and what ran cannot come apart.

    ``PYTHONUNBUFFERED`` goes in the environment rather than ``-u`` in the argv:
    without it the child buffers its stdout when it is a pipe and a ten-minute
    ``update`` delivers everything at the end, which is the whole thing this is
    for. Putting it in the environment keeps the argv exactly what a person
    would type.

    The log path is resolved here rather than in the signature so that a test
    can redirect it: a default argument is bound once, at import, and a suite
    that appended to the real ``generated/runs.jsonl`` would be writing into
    the developer's own history.
    """
    log_path = log_path or RUN_LOG
    line = display(argv)
    yield f"$ {line}"
    started = _now()
    clock = time.monotonic()
    process = subprocess.Popen(
        list(argv),
        cwd=REPO_ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
        env={**os.environ, "PYTHONUNBUFFERED": "1"},
    )
    assert process.stdout is not None
    try:
        for output in process.stdout:
            yield output.rstrip("\n")
    finally:
        process.stdout.close()
        exit_code = process.wait()
    elapsed = time.monotonic() - clock
    _record(log_path, argv, exit_code, started, elapsed)
    yield f"[exit {exit_code}, {elapsed:.1f}s]"
