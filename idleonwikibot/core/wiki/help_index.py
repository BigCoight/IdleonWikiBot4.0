"""Rebuild the index of notes pages at the foot of Help:Bot Data/Notes.

Reads the live wiki: every ``Data:`` page ending in ``Notes``, the template its
calls use, and the articles that name it in a ``{{TableNotes}}`` box.

    wiki-help-index            # print the rows
    wiki-help-index --write    # rewrite the local file
"""

from __future__ import annotations

import collections
import re
from pathlib import Path
from typing import Any

from idleonwikibot.core.wiki.client import Wiki

FILE = Path(__file__).resolve().parents[3] / "wiki" / "Help_Bot_Data_Notes.wiki"
HEAD = "! Notes page !! Template !! Drawn on\n"

#: Notes pages that no ``{{TableNotes}}`` box names, and where they are drawn.
KNOWN = {
    "Data:Area Notes": "[[Worlds]]",
    "Data:Companion notes": "[[Pets]]",
    "Data:Gem shop notes": "[[Gem Shop]]",
    "Data:Spelunking Notes": "[[Spelunking]]",
    "Data:Talent notes": "the class pages, such as [[Warrior]]",
    "Data:Tome notes": "[[The Tome]]",
}
#: A year's changelog entries, drawn on the pages of the builds published in it.
YEAR = re.compile(r"Data:Changelog (\d{4}) Notes")
#: Not a notes page a table reads.
SKIP = {"Data:NPCNotes"}


def paged(wiki: Wiki, query: dict[str, str], key: str, cont: str) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    ask = dict(query)
    while True:
        got = wiki._call(ask)
        out += got["query"][key]
        more = got.get("continue", {}).get(cont, "")
        if not more:
            return out
        ask[cont] = more


def build(wiki: Wiki) -> tuple[str, int]:
    """The index rows as wikitext, and how many there are."""
    pages: list[str] = [
        p["title"]
        for p in paged(
            wiki,
            {"action": "query", "list": "allpages", "apnamespace": "3000",
             "aplimit": "500"},
            "allpages", "apcontinue",
        )
        if p["title"].endswith(("Notes", "notes")) and p["title"] not in SKIP
    ]
    users = [
        p["title"]
        for p in paged(
            wiki,
            {"action": "query", "list": "embeddedin", "eititle": "Template:TableNotes",
             "eilimit": "500"},
            "embeddedin", "eicontinue",
        )
        if p["ns"] == 0
    ]
    drawn: dict[str, list[str]] = collections.defaultdict(list)
    for at in range(0, len(users), 20):
        for title, text in wiki.read_many(users[at : at + 20]).items():
            for call in re.findall(r"\{\{\s*TableNotes\s*\|([^}]*)\}\}", text or ""):
                for name in (a.strip() for a in call.split("|")):
                    if name:
                        drawn[f"Data:{name} Notes"].append(title)
    bodies: dict[str, str | None] = {}
    for at in range(0, len(pages), 20):
        bodies |= wiki.read_many(pages[at : at + 20])
    rows = []
    for page in sorted(pages, key=str.lower):
        used = collections.Counter(re.findall(r"\{\{(\w+Note|Changelog)\|", bodies[page] or ""))
        template = used.most_common(1)[0][0] if used else "?"
        where = KNOWN.get(page) or ", ".join(f"[[{t}]]" for t in drawn[page][:3])
        if year := YEAR.fullmatch(page):
            where = year.expand(r"The changelog page of each build of [[Changelog/\1|\1]]")
        extra = len(drawn[page]) - 3
        if page not in KNOWN and extra > 0:
            where += f" and {extra} more"
        rows.append(f"|-\n| [[{page}]]\n| {{{{tl|{template}}}}}\n| {where}\n")
    text = "".join(rows)
    return text, len(rows)


def write(text: str) -> None:
    """Replace the rows in the local notes page with ``text``."""
    current = FILE.read_text(encoding="utf-8")
    start = current.index(HEAD) + len(HEAD)
    end = current.rindex("|}")
    FILE.write_text(current[:start] + text + current[end:], encoding="utf-8", newline="")
