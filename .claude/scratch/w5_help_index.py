"""Rebuild the index of notes pages at the foot of Help:Bot Data/Notes.

Reads the live wiki: every ``Data:`` page ending in ``Notes``, the template its
calls use, and the articles that name it in a ``{{TableNotes}}`` box.

    python .claude/scratch/w5_help_index.py            # print the rows
    python .claude/scratch/w5_help_index.py --write    # rewrite the local file
"""

from __future__ import annotations

import collections
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

FILE = Path(__file__).resolve().parents[2] / "wiki" / "Help_Bot_Data_Notes.wiki"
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
#: Not a notes page a table reads.
SKIP = {"Data:NPCNotes"}

wiki = Wiki(DEFAULT_API)


def paged(query: dict[str, str], key: str, cont: str) -> list[dict]:
    out: list[dict] = []
    ask = dict(query)
    while True:
        got = wiki._call(ask)
        out += got["query"][key]
        more = got.get("continue", {}).get(cont, "")
        if not more:
            return out
        ask[cont] = more


def main() -> None:
    pages = [
        p["title"]
        for p in paged(
            {"action": "query", "list": "allpages", "apnamespace": "3000",
             "aplimit": "500"},
            "allpages", "apcontinue",
        )
        if p["title"].endswith(("Notes", "notes")) and p["title"] not in SKIP
    ]
    users = [
        p["title"]
        for p in paged(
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
    bodies = wiki.read_many(pages[:20]) | wiki.read_many(pages[20:40])
    rows = []
    for page in sorted(pages, key=str.lower):
        used = collections.Counter(re.findall(r"\{\{(\w+Note)\|", bodies[page] or ""))
        template = used.most_common(1)[0][0] if used else "?"
        where = KNOWN.get(page) or ", ".join(f"[[{t}]]" for t in drawn[page][:3])
        extra = len(drawn[page]) - 3
        if page not in KNOWN and extra > 0:
            where += f" and {extra} more"
        rows.append(f"|-\n| [[{page}]]\n| {{{{tl|{template}}}}}\n| {where}\n")
    text = "".join(rows)
    if "--write" not in sys.argv:
        print(text)
        return
    current = FILE.read_text(encoding="utf-8")
    start = current.index(HEAD) + len(HEAD)
    end = current.rindex("|}")
    FILE.write_text(current[:start] + text + current[end:], encoding="utf-8", newline="")
    print(f"{len(rows)} rows written to {FILE.name}")


main()
