"""How a finished build becomes the entry, and what is not an entry at all.

A run does not write into ``generated/cache/rederived/<bundle hash>/``. It
builds into a sibling and the finished directory takes that name with a rename,
because **the app's run lock is the app's alone** -- a ``changelog`` typed in a
terminal neither takes it nor is seen by it, so two runs building one capture is
the ordinary case rather than something only two terminals could arrange. Built
in place, what results is whichever file each run wrote last: four artefacts,
the right counters, and a mixture that :func:`rederived_cache.complete` and
:func:`rederived_cache.stale` both pass.

**A lock is the wrong answer here and was ruled out.** The second run would have
to wait five minutes or refuse, and refusing is what the page offering the
comparison exists not to do. Renaming costs nothing at 124 MB, every run's work
is whole whether or not it ends up at the name, and a run that dies leaves a
directory nobody can mistake for an entry.

**An entry is named by a bundle's short hash and nothing else here is.** Twelve
hex characters hold no dot, so a directory whose name has one belongs to a run
-- building, or displaced and about to go -- and :func:`rederived_cache.is_entry`
is where every reader asks.
"""

from __future__ import annotations

import os
import time
from itertools import count
from pathlib import Path

from idleonwikibot.core.store.rederived_cache import (
    REDERIVED,
    Removed,
    is_entry,
    remove_entry,
)

#: What a directory beside an entry is for: one a run is building into, and one
#: a finished build has displaced and is about to remove.
BUILDING = "building"
REPLACED = "replaced"

#: Tells one build from another inside a single process. The pid alone is not
#: enough: two builds of one capture at the same time is what the whole
#: arrangement is for, and two of them in one process -- two threads -- would
#: share a name and write into each other, which is the fault being fixed.
_BUILDS = count(1)

#: How many times a swap will fail to take the entry's name before giving up,
#: and how long it waits between tries. Two things make it fail and both pass:
#: another run taking the name in the same instant, and -- on Windows, where a
#: directory holding an open file cannot be renamed -- a reader part way through
#: the entry it is replacing. Three seconds is many times either.
_SWAPS = 30
_PAUSE = 0.1


def beside(work: Path, purpose: str) -> Path:
    """A sibling of one entry, named so that nothing can read it as an entry.

    **A name is never handed out twice.** Each build gets its own directory, so
    no two can write into one, and the last to finish is the one whose work the
    entry holds -- whole. That also means nothing here reclaims an abandoned
    one: the name a dead run held cannot be produced again, and a live run's
    name is indistinguishable from it. :func:`part_builds` reports them instead.
    """
    return work.with_name(f"{work.name}.{purpose}-{os.getpid()}-{next(_BUILDS)}")


def part_builds(root: Path = REDERIVED) -> list[Path]:
    """Directories a run was building into and did not finish, oldest first.

    A run that dies leaves one. Reported rather than removed: the name carries
    the process id of a run that may still be going, and a pid is reused, so
    nothing here can tell a live build from an abandoned one. Bytes nobody can
    account for are worse than bytes a listing names.
    """
    if not root.is_dir():
        return []
    return sorted(
        one
        for one in root.iterdir()
        if one.is_dir() and not one.is_symlink() and not is_entry(one)
    )


class Contended(Exception):
    """A finished build could not take the entry's name, so it did not take it.

    Either other runs kept taking it, or something kept reading the entry it
    would have replaced for longer than a build is willing to wait. The build
    itself is whole and is still there under its own name.
    """


def swap_in(built: Path, work: Path) -> Removed:
    """Give a finished build the entry's name, by rename and never by copy.

    Two renames with nothing between them: whatever is at the name is renamed
    aside, the finished build takes the name, and the displaced directory is
    removed afterwards a file at a time. A reader arriving at any moment finds
    the old entry whole or the new entry whole, and a run whose pipeline died
    never had its work at the name at all.

    **Removing what is there first is the tempting wrong answer.**
    :func:`remove_entry` walks 124 MB one file at a time, and for the whole of
    that the name holds nothing -- so a reader arriving during it is told the
    build is not cached and starts its own 145 seconds, which is the wait this
    cache exists to remove.

    **Neither rename can be made atomic with the question before it**, and a
    third run finishing in that gap is what the retry is for: the name goes to
    whichever run is last to take it, every entry it displaces is whole, and
    what is removed afterwards is every one of them.

    Returns:
        What removing the displaced entries took out, reported under the
        entry's own name rather than the temporary ones they were renamed to.

    Raises:
        Contended: If other runs took the name repeatedly. Nothing has moved.
        NotOurs: If a displaced entry holds a link. The swap is already done by
            then, so the entry in place is a finished one either way and what is
            left behind is a named directory rather than a mixture.
        OSError: If a rename cannot happen -- on Windows, because something
            still has a file in the entry open.
    """
    displaced: list[Path] = []
    for _attempt in range(_SWAPS):
        if work.is_dir():
            aside = beside(work, REPLACED)
            try:
                work.rename(aside)
            except FileNotFoundError:
                # Another run displaced it between the question and the rename.
                continue
            except PermissionError:
                # Windows: a reader has a file in it open. It will not have it
                # open for long -- an entry is read and closed, never held.
                time.sleep(_PAUSE)
                continue
            displaced.append(aside)
        try:
            built.rename(work)
        except FileExistsError:
            # And another run took the name between the two renames. Its entry
            # is whole, and so is this one; the name goes to whoever is last.
            continue
        break
    else:
        raise Contended(
            f"{built.name} is built and whole, and could not be moved to "
            f"{work.name} in {_SWAPS} tries: another run keeps taking that name, "
            f"or something is holding the entry there open."
        )
    total = Removed(entries=[], files=0, bytes=0)
    for aside in displaced:
        gone = remove_entry(aside)
        total = total + Removed(
            entries=[work.name], files=gone.files, bytes=gone.bytes
        )
    return total
