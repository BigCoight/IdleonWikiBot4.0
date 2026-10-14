"""Saying how far along a long command is, without lying about it.

The one hook every long command reports through. Four calls:

- :func:`stages` declares, once, the named stages a command runs in order:
  ``update`` declares ten, ``not-yet-read`` three.
- :func:`stage` starts one of them. Text that is not a declared stage is a
  message, and goes to :func:`note` instead -- a pipeline that hands one
  callback both its stage names and its messages ("no packed asset blob ...;
  assets will not be hashed") can be given :func:`stage` as that callback, and
  a message never shows as the stage the command is on.
- :func:`note` prints a message.
- :func:`counter` counts through a total known before the work starts:
  ``export`` over ~150 repositories, ``images`` over ~15,000 files,
  ``facts-history`` over the archived builds.

**A count is drawn only over a real denominator.** A bar filling at a made-up
rate is a lie about the one thing the reader is watching it for, and a worse
one than silence. ``extract`` discovers its candidates rather than being told
about them, so it reports stages and no count. A stage number is honest where
a guessed fraction is not: the stage list is declared before the first one
starts.

## Two readers

A person at a terminal reads the text this prints, exactly as before: ``  name
...`` for a stage, and a ``[####----] n/total unit`` bar for a count. The app
runs a command as a job with :data:`JOB_ENV` set, and then each report also
prints one :data:`MARKER` line carrying the state as JSON, which the job runner
reads and keeps out of the log. The app never parses the human text, so
rewording a stage cannot stop the page's bar.

## The bar line is rewritten, not appended

On a terminal the count is one ``\\r``-terminated line, so a run over 15,000
files does not produce 15,000 lines of scrollback. Piped -- into a file, or into
the app -- ``\\r`` would make one enormous line, so the bar prints every
:data:`STEPS`-th of the total instead.
"""

from __future__ import annotations

import json
import os
import sys
import time
from dataclasses import dataclass, field
from typing import Any

#: How wide the filled portion of the bar can get.
WIDTH = 24

#: How often a non-terminal run prints the bar, as a fraction of the total. A
#: subprocess piped into the app would otherwise emit one line per repository;
#: at a twentieth, `export` produces twenty lines over its 150.
STEPS = 20

#: Set in a command's environment when the app runs it as a job.
JOB_ENV = "IDLEONWIKIBOT_JOB"

#: The start of a machine line. Nothing a command prints for a person begins
#: with it.
MARKER = "@@progress "

#: The least time between two machine lines for a count. A count over 15,000
#: pictures would otherwise send 15,000 lines to a page that redraws a bar.
MACHINE_INTERVAL = 0.2


@dataclass
class _State:
    """Where the command is: the declared stages, the current one, the count."""

    declared: tuple[str, ...] = ()
    stage: str | None = None
    done: int | None = None
    total: int | None = None
    unit: str | None = None
    now: str = ""
    last_sent: float = 0.0

    def payload(self) -> dict[str, Any]:
        number = self.declared.index(self.stage) + 1 if self.stage in self.declared else None
        return {
            "stage": self.stage,
            "n": number,
            "of": len(self.declared) or None,
            "done": self.done,
            "total": self.total,
            "unit": self.unit,
            "now": self.now,
        }


_state = _State()


def _in_job() -> bool:
    return bool(os.environ.get(JOB_ENV))


def _send(*, force: bool) -> None:
    """Print the machine line, if this is a job and it is time to."""
    if not _in_job():
        return
    clock = time.monotonic()
    if not force and clock - _state.last_sent < MACHINE_INTERVAL:
        return
    _state.last_sent = clock
    print(MARKER + json.dumps(_state.payload()), flush=True)


def stages(*names: str) -> None:
    """Declare the stages this command runs, in the order it runs them.

    Called once, before the first :func:`stage`. A stage that is skipped on
    some runs (``update``'s comparison, with no earlier build) is declared
    anyway: the bar then jumps one, which is true.
    """
    _state.declared = names
    _state.stage = None


def stage(name: str) -> None:
    """Start the stage ``name``; text that is not a declared stage is a note."""
    if name not in _state.declared:
        note(name)
        return
    _state.stage = name
    _state.done = _state.total = _state.unit = None
    _state.now = ""
    print(f"  {name} ...", flush=True)
    _send(force=True)


def note(text: str) -> None:
    """Print a message. It never changes the stage the command is on."""
    print(f"  {text}", flush=True)


@dataclass
class Bar:
    """Progress over a known total.

    Only ever constructed where the total is genuinely known up front. The
    constructor takes it rather than inferring it, so a caller with nothing to
    count cannot accidentally get a bar.
    """

    #: What is being counted, in the reader's words: "repositories", "sheets".
    unit: str
    total: int
    done: int = 0
    #: True when the output is a terminal and the line may be rewritten.
    live: bool = field(default_factory=lambda: sys.stdout.isatty())
    _last_printed: int = -1

    def step(self, name: str = "") -> None:
        """Advance one, and show it if this is a moment worth showing."""
        self.done += 1
        _state.done, _state.total, _state.unit, _state.now = (
            self.done, self.total, self.unit, name,
        )
        _send(force=self.done >= self.total)
        if self.live or self._worth_printing():
            self._emit(name)

    def _worth_printing(self) -> bool:
        """Whether a non-terminal run should print this one.

        Every `total/STEPS`, plus always the last -- a run that stopped one short
        of its total would otherwise never say it finished, which reads exactly
        like a hang.
        """
        if self.done >= self.total:
            return True
        every = max(1, self.total // STEPS)
        if self.done // every == self._last_printed:
            return False
        self._last_printed = self.done // every
        return True

    def _emit(self, name: str) -> None:
        filled = 0 if self.total <= 0 else min(WIDTH, self.done * WIDTH // self.total)
        bar = "#" * filled + "-" * (WIDTH - filled)
        line = f"  [{bar}] {self.done:>5}/{self.total} {self.unit}"
        if name:
            line = f"{line}  {name}"
        if self.live:
            # Padded then carriage-returned, so a shorter name does not leave the
            # tail of a longer one behind on the line.
            print(f"\r{line:<100}", end="", flush=True)
        else:
            print(line, flush=True)

    def finish(self) -> None:
        """Close the line off, so whatever prints next starts on its own."""
        if self.live:
            print(flush=True)


class Counter:
    """A ``(done, total, name)`` callback that draws a :class:`Bar`.

    The shape every counting loop in the package already calls back with
    (``export_all``, ``write_images``, ``write_sprites``, the facts history), so
    the loop owns the iteration and the total arrives with the first call. The
    total is set from that call, never guessed. The line is closed off when the
    count reaches its total, so whatever prints next starts on its own.
    """

    def __init__(self, unit: str) -> None:
        self.bar = Bar(unit, total=0)

    def __call__(self, done: int, total: int, name: str) -> None:
        self.bar.total = total
        self.bar.done = done - 1
        self.bar.step(name)
        if done >= total:
            self.bar.finish()


def counter(unit: str) -> Counter:
    """A callback counting ``unit`` through a total its first call supplies."""
    return Counter(unit)


def reset() -> None:
    """Forget the declared stages and the count. For tests; a command runs once."""
    global _state
    _state = _State()


__all__ = [
    "JOB_ENV",
    "MARKER",
    "STEPS",
    "WIDTH",
    "Bar",
    "Counter",
    "counter",
    "note",
    "reset",
    "stage",
    "stages",
]
