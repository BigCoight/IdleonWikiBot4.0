"""``docs/declarations.md``: which declaration to use, by job, from each kind's own docstring.

Each kind a repository or a subject declares states, in its docstring, what it **Reads**, what it
**Gives**, **Use when**, **Not when** (naming the kind to use instead) and an **Example** of a real
declaration. The page lists them by job; ``library`` writes it, and a guard refuses a kind whose
docstring lacks a part.
"""

from __future__ import annotations

import inspect
import re
from typing import Protocol

from idleonwikibot.core.wiki.blocks import Keyed, Values
from idleonwikibot.core.wiki.listed import Listed
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.sampled import Sampled, page_rows
from idleonwikibot.core.wiki.table import Table
from idleonwikibot.paths import REPO_ROOT
from idleonwikibot.repos._core.across import Across, Chunks, Split
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.declared import Answered, SteppedRepo
from idleonwikibot.repos._core.fact_groups import FactEntries, FactGroups
from idleonwikibot.repos._core.grouped import Grouped, GroupedRepo
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.joined_view import JoinedView
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos._core.section import Section


class Kind(Protocol):
    """A declaration kind, a class or a function: its name and its docstring."""

    __name__: str
    __doc__: str | None


#: Every kind a repository or a subject declares, by the job it does, in the order a worker chooses.
JOBS: dict[str, tuple[Kind, ...]] = {
    "Read the game's data": (Section, Across, Split, Chunks),
    "Read a code fact": (FactGroups, FactEntries),
    "Run a rule": (Rule, Mode, SteppedRepo, Answered),
    "Join": (Combined, Join, JoinedView),
    "Group": (Grouped, GroupedRepo),
    "Publish a page": (Table, Keyed, Listed, Values, Shown, Sampled, page_rows),
}
#: The parts every kind's docstring states, in order.
PARTS = ("Reads", "Gives", "Use when", "Not when", "Example")
PAGE = REPO_ROOT / "docs" / "declarations.md"
#: A docstring section's heading: one of the form's, or another (``Raises:``, ``Args:``) that ends a part.
_HEADING = re.compile(r"^([A-Z][a-z]+(?: [a-z]+)?):\s*$", re.MULTILINE)


def name_of(kind: Kind) -> str:
    """A kind's name as a declaration writes it."""
    return kind.__name__


def doc_of(kind: Kind) -> str:
    """A kind's docstring, cleaned; a kind with none states no part."""
    return inspect.cleandoc(kind.__doc__) if kind.__doc__ else ""


def parts_of(kind: Kind) -> dict[str, str]:
    """A kind's docstring parts by title, each part's text joined into one line."""
    doc = doc_of(kind)
    headings = list(_HEADING.finditer(doc))
    found: dict[str, str] = {}
    for at, heading in enumerate(headings):
        title = heading.group(1)
        if title not in PARTS:
            continue
        end = headings[at + 1].start() if at + 1 < len(headings) else len(doc)
        found[title] = " ".join(line.strip() for line in doc[heading.end():end].splitlines() if line.strip())
    return found


def missing() -> dict[str, list[str]]:
    """Each kind whose docstring lacks a part, with the parts it lacks."""
    return {name_of(kind): lacking for kinds in JOBS.values() for kind in kinds
            if (lacking := [part for part in PARTS if part not in parts_of(kind)])}


def summary_of(kind: Kind) -> str:
    """A kind's first paragraph, as one line."""
    return " ".join(doc_of(kind).split("\n\n", 1)[0].split())


def page() -> str:
    """The page's text."""
    lines = ["# Declarations", "", "Which declaration to use, by job. Each entry is the kind's own docstring "
             "(written by `library` from it, so it cannot drift).", ""]
    for job, kinds in JOBS.items():
        lines += [f"## {job}", ""]
        for kind in kinds:
            parts = parts_of(kind)
            lines += [f"### `{name_of(kind)}`", "", summary_of(kind), ""]
            lines += [f"- **{part}**: {parts[part]}" for part in PARTS if part in parts]
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def write() -> int:
    """Write the page; its number of lines."""
    text = page()
    PAGE.write_text(text, encoding="utf-8")
    return text.count("\n")
