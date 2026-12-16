"""What holds a data page back from a send besides its own diff, and what a send reports beside it.

**A page that read a code fact the build lacks is held**, the fact named: it would carry nulls
where the fact's values go.

**A page reading a repository that records a problem the previous build did not is held**,
whether or not its rows changed: a repository that reads less than the game holds builds the
same rows, and only its problem says so. The hold stands until the problem is gone or accepted
in ``overrides/wiki/accepted_problems.toml``; a problem the previous build recorded too holds
nothing.

**Game data that changed while no repository reading it changed its export** is counted, and
the entries a page's repositories read are listed (``core/coverage/changed_unread``).
"""

from __future__ import annotations

from collections.abc import Collection, Iterable, Mapping, Sequence

from idleonwikibot.core.wiki.reads_map import ReadsMap
from idleonwikibot.core.wiki.update_plan import SENDS, Entry, State
from idleonwikibot.models.overrides.wiki.accepted_problems import AcceptedProblemsFile
from idleonwikibot.repos._core.overrides.files import override_file


def accepted() -> frozenset[tuple[str, str]]:
    """Each accepted problem, as ``(repository, message)``."""
    return frozenset((one.repository, one.message) for one in override_file(AcceptedProblemsFile).problem)


def problem_holds(
    reads: ReadsMap, titles: Iterable[str], fresh: Mapping[str, Sequence[str]], accepted: Collection[tuple[str, str]]
) -> dict[str, list[str]]:
    """Each page's new problems, ``Repository: message``, from every repository beneath it; accepted ones left out."""
    found: dict[str, list[str]] = {}
    for title in titles:
        lines = [f"{repo}: {message}" for repo in sorted(reads.closure(title).repositories & fresh.keys())
                 for message in fresh[repo] if (repo, message) not in accepted]
        if lines:
            found[title] = lines
    return found


def stale_acceptances(recorded: Mapping[str, Sequence[str]], accepted: Collection[tuple[str, str]]) -> list[str]:
    """The accepted problems the build no longer records, to take out of the file."""
    return [f"{repo}: {message}" for repo, message in sorted(accepted) if message not in recorded.get(repo, ())]


def held(
    entries: Iterable[Entry],
    broken: Mapping[str, Sequence[str]],
    accepted_facts: Collection[str],
    problems: Mapping[str, Sequence[str]],
) -> list[Entry]:
    """The plan with every page a missing fact or a new problem holds marked so, naming why.

    A page an editor saved last stays as it is: that stops the run before any hold matters.
    """
    found: list[Entry] = []
    for one in entries:
        title = one.page.title
        facts = broken.get(title)
        if facts and one.state in SENDS and title not in accepted_facts:
            one = Entry(one.page, State.FACT_MISSING, one.live, f"reads {', '.join(facts)}, which this build lacks")
        elif problems.get(title) and one.state is not State.EDITED:
            one = Entry(one.page, State.NEW_PROBLEM, one.live, "; ".join(problems[title]))
        found.append(one)
    return found


def unread_lines(entries: Mapping[str, Sequence[str]], reads: ReadsMap) -> list[str]:
    """The count of changed but unread entries, and each one a page's repositories read."""
    read: set[str] = set()
    for title in reads.pages:
        read |= reads.closure(title).repositories
    shown = {entry: readers for entry, readers in entries.items() if read & set(readers)}
    lines = [f"{len(entries)} section entries changed while no repository reading them changed its export; "
             f"{len(shown)} are read for a page"]
    lines += [f"  UNREAD {entry} (read by {', '.join(readers)})" for entry, readers in shown.items()]
    return lines
