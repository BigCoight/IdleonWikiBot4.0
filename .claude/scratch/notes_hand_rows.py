"""The hand-row test of the notes check: a bonus list's hand row must be traced, and must not stand
for a bonus its list draws.

A hand row is a ``TableNote`` naming a bonus its list does not draw: ``Module:Bonuses`` adds it
under "Not yet read from the game". Each list's stats are read from its call (an article's, or a
``Template:Skillingbonus/`` subpage's), and what each stat draws from ``Module:Bonuses/data.json``.

- **untraced**: a hand row not listed in ``.claude/scratch/W55/hand_rows_kept.json`` (page, list,
  row, reason): every row kept is kept for a reason found in the code.
- **drawn**: a hand row whose name, brackets aside, is a bonus its list now draws, or a note
  giving a drawn row a system: the repository reads it, and the note goes.
"""

from __future__ import annotations

import json
import pathlib
import re
from collections import defaultdict
from typing import Any

from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.core.wiki.notes import note_calls

ROOT = pathlib.Path(__file__).resolve().parents[2]
KEPT = ROOT / ".claude" / "scratch" / "W55" / "hand_rows_kept.json"
DATA = "Module:Bonuses/data.json"
LISTS = re.compile(r"\{\{\s*(?:BonusModifiers|Skillingbonus|#invoke:Bonuses)\s*\|", re.I)


def _calls(text: str) -> list[str]:
    found = []
    for match in LISTS.finditer(text):
        depth, at = 0, match.start()
        for end in range(at, len(text) - 1):
            pair = text[end:end + 2]
            depth += pair == "{{"
            depth -= pair == "}}"
            if depth == 0:
                found.append(text[at:end + 2])
                break
    return found


def _norm(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", re.sub(r"\(.*?\)", "", name.lower()))


def list_stats(wiki: Wiki) -> dict[tuple[str, str], set[str]]:
    """``(notes page, list title) -> stats`` for every bonus list call on the wiki; a bonus the
    call names in ``bonuses=`` is held as ``=<name>``."""
    titles = [p["title"] for p in wiki._call({"action": "query", "format": "json", "list": "embeddedin",
                                              "eititle": "Module:Bonuses", "eilimit": "500"})
              ["query"]["embeddedin"]]
    titles += [p["title"] for p in wiki._call({"action": "query", "format": "json", "list": "allpages",
                                               "apprefix": "Skillingbonus/", "apnamespace": "10",
                                               "aplimit": "500"})["query"]["allpages"]]
    texts: dict[str, str] = {}
    for at in range(0, len(titles), 50):
        texts.update(wiki.read_many(sorted(set(titles))[at:at + 50]))
    found: dict[tuple[str, str], set[str]] = defaultdict(set)
    for title, text in texts.items():
        for call in _calls(text):
            parsed = note_calls(call, call[2:].split("|")[0].strip())[0]
            if not parsed:
                continue
            named = parsed[0].named
            page = named.get("notes") or f"Data:{title.split('/')[0]} Notes"
            stats = {one.strip() for one in named.get("stat", "").split(",") if one.strip()}
            stats |= {"=" + one.strip() for one in named.get("bonuses", "").split(",") if one.strip()}
            found[(page, named.get("title") or named.get("stat") or "")].update(stats)
    return found


def hand_row_flags(wiki: Wiki, texts: dict[str, str], data: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    """Every untraced or drawn hand row, as the notes check reports a flagged note."""
    page_data = (data or {}).get(DATA) or json.loads(wiki.read(DATA))
    drawn = {stat: {_norm(one) for one in held.get("bonuses", [])} for stat, held in page_data["stats"].items()}
    names = {stat: set(held.get("bonuses", [])) for stat, held in page_data["stats"].items()}
    kept = {(one["page"], one["list"], one["row"]) for one in json.loads(KEPT.read_text(encoding="utf-8"))}
    lists = list_stats(wiki)
    flags: list[dict[str, Any]] = []
    for page, text in texts.items():
        for call in note_calls(text)[0]:
            if len(call.args) < 2 or (page, call.args[0]) not in lists:
                continue
            title, row = call.args[0], call.args[1]
            stats = lists[(page, title)]
            one = {"page": page, "template": title, "row": row, "field": "row", "value": row, "line": call.line}
            if f"={row}" in stats or any(row in names.get(stat, set()) for stat in stats):
                # A note on a drawn row sets its cells; one giving it a system is a hand row the
                # list now draws, replacing the game's words with the wiki's.
                if call.named.get("system", "").strip():
                    flags.append(one | {"test": "hand row", "why": "the list draws this bonus from the game"})
                continue
            if any(_norm(row) in drawn.get(stat, set()) for stat in stats):
                flags.append(one | {"test": "hand row", "why": "the list draws this bonus from the game"})
            elif (page, title, row) not in kept:
                flags.append(one | {"test": "hand row", "why": "a hand row not traced in hand_rows_kept.json"})
    return flags
