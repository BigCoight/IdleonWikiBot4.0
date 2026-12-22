"""The changelog entries editors add: every ``{{Changelog}}`` call on the ``Data:Changelog <year> Notes`` pages.

The changelog page draws them itself (``Module:Changelog``); the bot reads them for the History alone. An entry
counts on the page of the year its build was published, as it does on the wiki. The pages' text as last read is
kept on this machine, so a run that does not read the wiki leaves no entry out.
"""

from __future__ import annotations

import json
import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path

from pydantic import TypeAdapter

from idleonwikibot.core.store import generated_files
from idleonwikibot.core.wiki.changelog_page.titles import former_name
from idleonwikibot.core.wiki.changes import wiki_label
from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.core.wiki.notes import NoteCall, note_calls
from idleonwikibot.models._core.types import spaced

#: The notes page of the builds published in a year, and the template its calls are to.
PAGE = "Data:Changelog {} Notes"
TEMPLATE = "Changelog"
#: Where the pages' text as last read is kept, beside the stored comparisons.
KEPT = "changelog_notes.json"

_KEPT = TypeAdapter(dict[str, str])


@dataclass(frozen=True)
class Added:
    """One entry as it is written on its notes page."""

    #: The build, by its label.
    build: str
    group: str
    before: str = ""
    after: str = ""
    #: The What column's text; ``""`` where the last heading of the group says it.
    what: str = ""
    #: The article whose History also shows it; ``""`` where none is named.
    page: str = ""
    #: Its notes page and line, for a message.
    where: str = ""


@dataclass
class Entries:
    """Every entry, in the order written, and what is wrong with the calls that are none."""

    added: list[Added] = field(default_factory=list[Added])
    problems: list[str] = field(default_factory=list[str])


def same_name(build: str) -> str:
    """A build's name as it is compared: ``EA1.91a`` is ``0.1.91a``, whatever its case (``Module:Changelog``'s rule)."""
    return re.sub(r"^ea\s*(\d+\.\d)", r"0.\1", build.strip().lower())


def _article(title: str) -> str:
    """A title as the wiki names the page: spaces for underscores, its first letter a capital."""
    said = spaced(title).strip()
    return said[:1].upper() + said[1:]


def _problem(named: Mapping[str, str], build: str | None, year: str, years: Mapping[str, str]) -> str:
    """What is wrong with a call, or ``""``."""
    if not named.get("version"):
        return "version is missing"
    if build is None:
        return f"no changelog page is of the build {named['version']}"
    if years.get(build) != year:
        return f"{build} belongs on {PAGE.format(years.get(build, '<year>'))}"
    if not named.get("group"):
        return "group is missing"
    return "" if named.get("before") or named.get("after") else "neither before nor after is given"


def _added(call: NoteCall, build: str, where: str) -> Added:
    said = call.named
    return Added(build, said["group"], said.get("before", ""), said.get("after", ""), said.get("what", ""),
                 _article(said.get("page", "")), where)


def entries(pages: Mapping[str, str], years: Mapping[str, str]) -> Entries:
    """The entries on the notes pages.

    Args:
        pages: Each notes page's text, by its title.
        years: The year each build with a changelog page was published, by label.
    """
    names = {same_name(name): label for label in years for name in (former_name(label), wiki_label(label), label) if name}
    found = Entries()
    for year in sorted(set(years.values())):
        title = PAGE.format(year)
        calls, unread = note_calls(pages.get(title, ""), TEMPLATE)
        found.problems += [f"{title} {one}" for one in unread]
        for call in calls:
            build = names.get(same_name(call.named.get("version", "")))
            where = f"{title} line {call.line}"
            if problem := _problem(call.named, build, year, years):
                found.problems.append(f"{where}: {problem}")
            elif build is not None:
                found.added.append(_added(call, build, where))
    return found


def read(wiki: Wiki, years: Sequence[str], folder: Path) -> dict[str, str]:
    """Each year's notes page from the wiki, kept in ``folder``; a year without one has none.

    Raises:
        WikiError: If the wiki cannot be read.
    """
    found = wiki.revisions([PAGE.format(year) for year in sorted(set(years))])
    pages = {title: one.text for title, one in found.items() if one is not None}
    folder.mkdir(parents=True, exist_ok=True)
    (folder / KEPT).write_text(json.dumps(pages, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    return pages


def kept(folder: Path) -> dict[str, str] | None:
    """The notes pages as last read, or ``None`` where no run has read them."""
    path = folder / KEPT
    return _KEPT.validate_json(generated_files.read_bytes(path)) if generated_files.exists(path) else None
