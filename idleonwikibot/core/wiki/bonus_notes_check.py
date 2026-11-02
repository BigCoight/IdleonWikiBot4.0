"""Check the notes beside the bonus lists against the data the lists draw. Writes nothing.

    wiki-check bonus-notes

A bonus list (``{{BonusModifiers|title=..|stat=..}}``) draws the bonuses the data holds for its
stat. A note naming a bonus the list does not have **adds** it, matched by the exact name
(``Module:Bonuses``). A note whose row is spelled differently from a bonus the list already
draws (``More coral`` for ``More Coral``) therefore draws the same bonus twice, once from the
game and once by hand. This reports each one, with the notes page to remove it from.

Also reported, apart: a note that names a bonus the data holds under another stat, which the
game's formula for this list does not read.
"""

from __future__ import annotations

import json
import re
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.core.wiki.notes import NoteCall, note_calls
from idleonwikibot.core.wiki.update_checks import read_in_batches
from idleonwikibot.core.wiki.wiki_file_list import loose

#: The templates a bonus list is drawn by.
LIST_TEMPLATES = ("Template:BonusModifiers", "Template:Skillingbonus")
DATA = "Module:Bonuses/data.json"


@dataclass(frozen=True, slots=True)
class Finding:
    """One note row and the bonus it repeats or contradicts."""

    #: ``same list``: the list draws the bonus already. ``other stat``: the data holds the bonus under a stat this
    #: list does not read.
    kind: str
    page: str
    title: str
    notes_page: str
    row: str
    bonus: str

    def render(self) -> str:
        return f"{self.kind}: {self.notes_page}: [{self.title}] {self.row!r} is the bonus {self.bonus!r} ({self.page})"


def bonuses_of(call: NoteCall, data: Mapping[str, Any]) -> set[str]:
    """The bonuses a list call draws: its stats' (and the stats they include) and its ``bonuses=``."""
    stats = data.get("stats", {})
    seen: set[str] = set()
    names: set[str] = set()
    queue = [one.strip() for one in call.named.get("stat", "").split(",") if one.strip()]
    while queue:
        stat = queue.pop()
        if stat in seen or stat not in stats:
            continue
        seen.add(stat)
        names.update(stats[stat].get("bonuses", []))
        queue.extend(stats[stat].get("includes", []))
    names.update(one.strip() for one in call.named.get("bonuses", "").split(",") if one.strip())
    return names


def notes_page_of(page: str, call: NoteCall) -> str:
    """The page a list reads its notes from: ``notes=``, else the article's own, which a template cannot name."""
    if call.named.get("notes"):
        return call.named["notes"]
    return "" if page.startswith("Template:") else f"Data:{page.split('/')[0]} Notes"


def findings(texts: Mapping[str, str | None], notes: Mapping[str, str | None], data: Mapping[str, Any]) -> list[Finding]:
    """Every note row that repeats a bonus its list draws, or names one the list's stat does not read.

    Args:
        texts: Each page that draws bonus lists, by title.
        notes: Each notes page, by title.
        data: ``Module:Bonuses/data.json``, parsed.
    """
    everything: dict[str, str] = {}
    for name in data.get("bonuses", {}):
        everything.setdefault(loose(name), name)
    found: list[Finding] = []
    for page, text in sorted(texts.items()):
        for call in note_calls(text or "", "BonusModifiers")[0]:
            title = call.named.get("title") or call.named.get("stat", "")
            notes_page = notes_page_of(page, call)
            if not notes_page or not notes.get(notes_page):
                continue
            drawn = bonuses_of(call, data)
            by_loose = {loose(name): name for name in drawn}
            for note in note_calls(notes[notes_page] or "")[0]:
                if len(note.args) < 2 or note.args[0].strip() != title or note.args[1].strip() in drawn:
                    continue
                row = note.args[1].strip()
                if loose(row) in by_loose:
                    found.append(Finding("same list", page, title, notes_page, row, by_loose[loose(row)]))
                elif loose(row) in everything and call.named.get("stat"):
                    found.append(Finding("other stat", page, title, notes_page, row, everything[loose(row)]))
    return sorted(set(found), key=lambda one: (one.kind, one.notes_page, one.title, one.row))


#: A stat named in a call of the template or of the module behind it.
STAT_PARAMETER = re.compile(r"\bstat\s*=\s*([^|}\n]+)")


def undrawn(texts: Mapping[str, str | None], data: Mapping[str, Any]) -> list[str]:
    """The stats that hold bonuses, or that another stat includes, which no page draws.

    A stat is drawn when a call on one of ``texts`` names it, or names a stat that includes it.
    ``texts`` are the pages that embed a list template; a module call on another page is not seen.
    """
    stats = data.get("stats", {})
    drawn: set[str] = set()
    for text in texts.values():
        queue = [one.strip() for found in STAT_PARAMETER.findall(text or "") for one in found.split(",")]
        while queue:
            stat = queue.pop()
            if stat in drawn or stat not in stats:
                continue
            drawn.add(stat)
            queue.extend(stats[stat].get("includes", []))
    included = {one for entry in stats.values() for one in entry.get("includes", [])}
    held = {name for name, entry in stats.items() if entry.get("bonuses")}
    return sorted((held | included) - drawn)


def check_all(wiki: Wiki) -> tuple[int, list[Finding], list[str]]:
    """Read the lists, their notes and the live data: the pages that draw lists, what repeats, and the
    stats with bonuses that no page draws."""
    titles = sorted({page for template in LIST_TEMPLATES for page in wiki.embedded_in(template)
                     if not page.startswith("User:")})
    texts = read_in_batches(wiki, titles)
    wanted = sorted({notes_page_of(page, call) for page, text in texts.items()
                     for call in note_calls(text or "", "BonusModifiers")[0]} - {""})
    notes = read_in_batches(wiki, wanted)
    data = json.loads(wiki.read(DATA) or "{}")
    return len(titles), findings(texts, notes, data), undrawn(texts, data)


def check(wiki: Wiki) -> tuple[int, list[Finding]]:
    """Read the lists, their notes and the live data: the pages that draw lists, and what repeats."""
    pages, found, _undrawn = check_all(wiki)
    return pages, found


def run(wiki: Wiki) -> int:
    """Print what repeats. 1 when a bonus is drawn twice."""
    pages, found = check(wiki)
    for one in found:
        print(f"  {one.render()}")
    twice = sum(1 for one in found if one.kind == "same list")
    print(f"{pages} pages draw bonus lists; {twice} note row(s) draw a bonus the list already has, "
          f"{len(found) - twice} name a bonus the list's stat does not read")
    return 1 if twice else 0
