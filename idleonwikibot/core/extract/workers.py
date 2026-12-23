"""How many worker processes a step may use, and what a step costs each one.

A worker holds its own copy of whatever it loads, so the count is capped by the
memory the machine has free as well as by its cores. The caller states what one
worker peaks at (measured, in the step's own module) and this returns the count.
"""

from __future__ import annotations

import ctypes
import os

#: Set in the environment while several steps run at once: the parts the machine is split into,
#: one of which a step's workers may fill.
SHARE = "IDLEONWIKIBOT_SHARE"


def free_memory() -> int | None:
    """Bytes of physical memory available now, or ``None`` where the system will not say."""
    if os.name == "nt":

        class Status(ctypes.Structure):
            _fields_ = [
                ("length", ctypes.c_ulong),
                ("load", ctypes.c_ulong),
                ("total", ctypes.c_ulonglong),
                ("free", ctypes.c_ulonglong),
                ("page_total", ctypes.c_ulonglong),
                ("page_free", ctypes.c_ulonglong),
                ("virtual_total", ctypes.c_ulonglong),
                ("virtual_free", ctypes.c_ulonglong),
                ("extended", ctypes.c_ulonglong),
            ]

        status = Status()
        status.length = ctypes.sizeof(status)
        ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status))
        return int(status.free)
    try:
        return int(os.sysconf("SC_AVPHYS_PAGES") * os.sysconf("SC_PAGE_SIZE"))  # type: ignore[attr-defined,unused-ignore]
    except (ValueError, OSError, AttributeError):
        return None


def worker_count(per_worker: int, tasks: int, asked: int | None = None) -> int:
    """How many processes to start.

    Args:
        per_worker: Bytes one worker peaks at.
        tasks: How many tasks there are; more workers than tasks are never started.
        asked: A count the caller was given (``--workers``); it wins, capped by ``tasks``.
            ``1`` is serial, in this process.
    """
    if asked is not None:
        return max(1, min(asked, tasks))
    share = max(1, int(os.environ.get(SHARE, "1")))
    cores = max(1, ((os.cpu_count() or 1) - 1) // share)
    free = free_memory()
    # Half of what is free, so the parent and the machine's other work keep room.
    by_memory = cores if free is None else max(1, free // 2 // share // per_worker)
    return max(1, min(cores, by_memory, tasks))
