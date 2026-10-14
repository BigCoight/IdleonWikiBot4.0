"""Slow values a page needs, made once in the background instead of inside a request.

Some of what a page reads takes seconds the first time and nothing after: a
build's bundle parsed (about ten seconds), a section's column evidence (about
four), a build's rule browser (about two). A request that made one of these
itself would hang the page for that long. :func:`ready` makes it in a thread
instead and waits only briefly; when the value is not ready by then it raises
:class:`Preparing`, which the server answers with a page saying what is being
prepared that reloads itself -- or, from ``/api``, a 202 the page's script
asks again on.

**Only a request is answered "preparing".** Inside :func:`answering` -- the
server wraps every request in it -- a value not made within :data:`WAIT`
raises :class:`Preparing`. A making that **holds the interpreter** -- a
bundle's parse runs in C and holds it for seconds, so no other thread runs --
is started a moment after the ask that wanted it, which answers "preparing" at
once and is sent first. Anywhere else -- a command, a test -- :func:`ready`
waits for the value, as a plain call would.

**One value per family is held.** A family is one kind of value: a parsed
bundle is about a gigabyte, so asking for another build's replaces the one
held, as the capture view always has. A making that fails is forgotten, so the
next ask tries again, and the failure is raised to the ask that finds it.
"""

from __future__ import annotations

import threading
import time
from collections.abc import Callable, Hashable, Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass, field
from typing import Any

#: How long a request waits for a value already being made.
WAIT = 0.5

#: How long a making waits before it starts, so the "preparing" answer that
#: asked for it is sent first.
DELAY = 0.3

_in_request: ContextVar[bool] = ContextVar("in_request", default=False)


@contextmanager
def answering() -> Iterator[None]:
    """Mark the code inside as answering a request: :func:`ready` will not wait long."""
    token = _in_request.set(True)
    try:
        yield
    finally:
        _in_request.reset(token)


class Preparing(Exception):
    """The value is being made; ask again shortly."""

    def __init__(self, what: str) -> None:
        super().__init__(what)
        self.what = what


@dataclass
class _Family:
    key: Hashable | None = None
    value: Any = None
    done: threading.Event = field(default_factory=threading.Event)
    error: BaseException | None = None


_lock = threading.Lock()
_families: dict[str, _Family] = {}


def _make(family: _Family, make: Callable[[], Any], delay: float) -> None:
    time.sleep(delay)
    try:
        family.value = make()
    except BaseException as error:  # noqa: BLE001 - handed to whoever asks next
        family.error = error
    finally:
        family.done.set()


def ready[T](
    family: str, key: Hashable, what: str, make: Callable[[], T], *, holds: bool = False
) -> T:
    """The value for ``key``, made once in the background.

    Args:
        family: The kind of value. One per family is held.
        key: Which one: a build's label, with whatever else it depends on.
        what: What is being made, in the reader's words, for the page.
        make: Makes the value. Called once per key, in its own thread.
        holds: True when ``make`` holds the interpreter for long stretches.

    Raises:
        Preparing: Inside :func:`answering`, when the value is still being made.
        BaseException: Whatever ``make`` raised, once; the next ask makes again.
    """
    request = _in_request.get()
    with _lock:
        held = _families.get(family)
        started = held is None or held.key != key
        if started:
            held = _families[family] = _Family(key)
            delay = DELAY if request and holds else 0.0
            threading.Thread(
                target=_make, args=(held, make, delay), name=f"prepare-{family}", daemon=True
            ).start()
    assert held is not None
    if request and ((started and holds) or not held.done.wait(WAIT)):
        raise Preparing(what)
    held.done.wait()
    if held.error is not None:
        with _lock:
            if _families.get(family) is held:
                del _families[family]
        raise held.error
    value: T = held.value
    return value


def forget(family: str) -> None:
    """Drop the held value of ``family``, so the next ask makes it again."""
    with _lock:
        _families.pop(family, None)


__all__ = ["DELAY", "WAIT", "Preparing", "answering", "forget", "ready"]
