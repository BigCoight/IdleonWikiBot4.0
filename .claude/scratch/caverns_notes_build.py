"""Build Data:Caverns Notes from the live tables: every editor-written cell, word for word.

The Justice cases table, the Bell actions table and the Gambit challenges
table on the live subpages are read cell by cell. A cell the module would draw
the same from the game's data (compared without case, spacing or picture size)
gets no note; every other cell is written as a CavernsNote argument exactly as
the live page has it. The Gambit table is the editors' throughout.

    python .claude/scratch/caverns_notes_build.py DATA.json OUT.wiki
"""

from __future__ import annotations

import json
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

JUSTICE = {
    "c": ("Justice_CourtCoins", "Court Coins", None),
    "h": ("Justice_Popularity", "Popularity", None),
    "m": ("Justice_MentalHealth", "Mental Health", None),
    "d": ("Justice Dismissal", "Dismissals", None),
    "r": ("Monument_Chest", "Chest", 32),
}


#: The notes page above its table: what it is, and how to add a note.
HEAD = """{{MessageBox
| label = PEOPLE
| class = info
| title = Editor-maintained. IdleonWikiBot never writes this page.
| content = Anything The Caverns' Bell, Justice and Gambit tables need that the game does not state. [[Module:Caverns]] reads this page's text: saving it updates every table that draws the row.
}}

One <code>{{tl|CavernsNote}}</code> per line. The first argument is the table
(<code>Bell</code>, <code>Justice</code>, <code>JusticeNpc</code> or
<code>Gambit</code>); the second is the row: the Bell action's number (0 is
Ring), the Justice case's number, the number of the person bringing cases, or
the Gambit challenge's name. That pair is what the tables join on. See
[[Template:CavernsNote]] for the parameters.

== How to add a note ==
# Edit this page.
# Add one line inside the table below, before <code><nowiki>|}</nowiki></code>:
#* the table: <code>Bell</code>, <code>Justice</code>, <code>JusticeNpc</code> or <code>Gambit</code>;
#* the row: a number from the table's order, or the challenge's name for <code>Gambit</code>;
#* for <code>Justice</code>: <code>text=</code>, <code>approve=</code> or <code>reject=</code> to replace that cell, <code>note=</code> to fill the Notes cell;
#* for <code>Bell</code> and <code>JusticeNpc</code>: <code>display=</code> to show your wording instead of the game's;
#* for <code>Gambit</code>: <code>description=</code> and <code>challenge=</code>.
# Save. Every table that draws that row shows the note.

Example from this page:
<pre>{{CavernsNote|Justice|48|note=Can approve without the necessary coins}}</pre>

A line that matches nothing in the tables, or a call missing its closing
<code><nowiki>}}</nowiki></code>, is shown in red under the tables that read this page.

{| class="wikitable sortable"
! Table !! Row !! Display !! Text !! Approve !! Reject !! Note !! Description !! Challenge
"""


def written(value: float) -> str:
    return f"{value:.0f}" if value == int(value) else f"{value:.6f}".rstrip("0")


def verdict(effects: list[dict]) -> str:
    """As Module:Caverns draws a verdict."""
    lines = []
    for one in effects:
        file, name, size = JUSTICE.get(one["currency"], (None, one["currency"], None))
        amount = ("+" if one["amount"] > 0 else "") + written(one["amount"]) + ("x" if one["scaled"] else "")
        shown = f"[[File:{file}.png|link={'|' + str(size) + 'px' if size else ''}]] " if file else ""
        lines.append(f"{amount} {shown}{name}")
    return "<br>".join(lines)


def same(a: str, b: str) -> bool:
    def n(t: str) -> str:
        t = re.sub(r"\[\[File:([^|\]]*)\|[^\]]*\]\]", lambda m: m.group(1).replace("_", " ").lower(), t)
        t = re.sub(r"<br\s*/?>", " ", t, flags=re.I)
        t = t.lower().replace("dismissals", "dismissal")
        return re.sub(r"[\s.!]+", "", t)
    return n(a) == n(b)


def table_of(text: str, marker: str) -> str:
    at = text.find(marker)
    start = text.rfind("\n{|", 0, at) + 1
    return text[start:text.find("\n|}", at)]


def cells_of(row: str) -> list[str]:
    body = row.strip()
    body = body[1:] if body.startswith("|") else body
    return [c.strip() for c in re.split(r"\|\|(?![^\[]*\]\])", body)]


def main() -> None:
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    w = Wiki(DEFAULT_API)
    lines: list[str] = []

    # Justice cases.
    live = w.read("The Caverns/Glowshroom Tunnels") or ""
    table = table_of(live, "List of all NPC interactions")
    rows, npc = [], None
    for raw in table.split("\n|-")[1:]:
        cells = cells_of(raw)
        if cells and "rowspan" in cells[0]:
            npc = cells[1].split("|", 1)[1].strip()
            cells = cells[2:]
        elif cells and cells[0].startswith("[[File:Justice npc"):
            # An NPC with one case has no rowspan: its picture and name open the row.
            npc = cells[1]
            cells = cells[2:]
        rows.append({"npc": npc, "cells": (cells + ["", "", "", ""])[:4]})
    cases = data["justiceCases"]
    used: set[int] = set()
    npc_names: dict[int, str] = {}
    unpaired = []
    for row in rows:
        text = row["cells"][0]
        best, score = None, 0.0
        for case in cases:
            if case["case"] in used:
                continue
            r = SequenceMatcher(None, re.sub(r"\s+", " ", text.lower()),
                                re.sub(r"[{}]", "x", case["text"].lower())).ratio()
            if r > score:
                best, score = case, r
        if best is None or score < 0.8:
            unpaired.append(row)
            continue
        used.add(best["case"])
        if row["npc"] and row["npc"] != best["npc"]:
            npc_names[best["npcIndex"]] = row["npc"]
        args = {}
        if not same(text, re.sub(r"[{}]", "X", best["text"])):
            args["text"] = text
        if not same(row["cells"][1], verdict(best["approve"])):
            args["approve"] = row["cells"][1]
        if not same(row["cells"][2], verdict(best["reject"])):
            args["reject"] = row["cells"][2]
        if row["cells"][3]:
            args["note"] = row["cells"][3]
        if args:
            lines.append("{{CavernsNote|Justice|" + str(best["case"]) + "".join(
                f"|{k}={v}" for k, v in args.items()) + "}}")
    for index, name in sorted(npc_names.items()):
        lines.insert(0, f"{{{{CavernsNote|JusticeNpc|{index}|display={name}}}}}")
    print(f"justice: {len(rows)} live rows, {len(used)} paired, {len(unpaired)} unpaired, "
          f"{sum(1 for l in lines if '|Justice|' in l)} case notes, {len(npc_names)} name notes")
    for row in unpaired:
        print("   UNPAIRED", row)

    # Bell actions.
    shallow = w.read("The Caverns/Shallow Caverns") or ""
    bell = table_of(shallow, "Bell Actions")
    bell_lines = []
    for index, raw in enumerate(bell.split("\n|-")[1:]):
        cells = cells_of(raw)
        text = cells[1] if len(cells) > 1 else ""
        game = data["bellActions"][index]["text"]
        if not same(text, game):
            bell_lines.append(f"{{{{CavernsNote|Bell|{index}|display={text}}}}}")
    print(f"bell: {len(bell_lines)} notes")

    # Gambit challenges: every row is the editors'.
    overgrowth = w.read("The Caverns/Underground Overgrowth") or ""
    gambit = table_of(overgrowth, "|+ Challenges")
    gambit_lines = []
    for raw in gambit.split("\n|-")[1:]:
        cells = cells_of(raw)
        if len(cells) >= 3:
            gambit_lines.append(f"{{{{CavernsNote|Gambit|{cells[0]}|description={cells[1]}|challenge={cells[2]}}}}}")
    print(f"gambit: {len(gambit_lines)} rows")

    head = HEAD
    body = ["<!-- The Bell's actions: the editors' wording, with icons and the tables of bonuses and chances. -->",
            *bell_lines,
            "<!-- The Justice monument: names the wiki spells differently, and each case's cells the editors wrote. -->",
            *lines,
            "<!-- The Gambit cavern's challenges: the game writes none of this table. -->",
            *gambit_lines]
    Path(sys.argv[2]).write_text(head + "\n".join(body) + "\n|}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
