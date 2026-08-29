"""Saying how far along a long command is, without lying about it.

Three commands have a real denominator known before the work starts, so three
commands get a bar: ``export`` over ~150 repositories, ``images`` over ~15,000
files, ``sprites`` over 219 sheets. Everything else prints the **name of the
step it is on** and no bar at all.

**That distinction is the whole module** (decision 180). A bar filling at a
made-up rate is a lie about the one thing the reader is watching it for, and it
is a worse lie than silence, because silence does not claim to know. `extract`
is the clearest case: it *discovers* candidates rather than being told about
them, so the total is not known until the walk that produces it has finished --
any bar drawn over it would be drawn over a guess.

## The line is rewritten, not appended

One `\\r`-terminated line, so a run over 15,000 files does not produce 15,000
lines of scrollback. That means the emitter has to know it is talking to a
terminal: piped into a file, `\\r` produces one enormous line, so this falls back
to printing at intervals instead. ``sys.stdout.isatty()`` decides, and the app's
subprocess is not a tty -- it gets the interval form, which is what the browser
renders as ordinary streamed output.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass, field

#: How wide the filled portion of the bar can get.
WIDTH = 24

#: How often a non-terminal run prints, as a fraction of the total. A subprocess
#: piped into the app would otherwise emit one line per repository; at a
#: twentieth, `export` produces twenty lines over its 150.
STEPS = 20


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


def step(name: str) -> None:
    """Report one named step of a command that has no honest denominator.

    The other half of the rule. `update`'s six pipeline stages, `extract`'s
    passes and `changelog`'s four comparisons all report this way: the reader
    learns what is happening now, which is true, rather than how far through it
    is, which nothing here knows.
    """
    print(f"  {name} ...", flush=True)


__all__ = ["Bar", "STEPS", "WIDTH", "step"]
