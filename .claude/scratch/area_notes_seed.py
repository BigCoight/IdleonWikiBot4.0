"""Seed Data:Area Notes from the Worlds page's own calls, word for word.

Every `{{AreaSection}}` on Worlds names an area and may give it an ID and a
Link; six `{{Worldtable/row}}` give a colosseum an anchor. This writes one
`{{TableNote|areas|<game name>|...}}` per area holding what only the wiki says:
the ID, the Link, the wiki's own spelling where it differs from the game's,
and a marker position for the two areas the game does not draw. The eleven
World 7 areas the Worlds page lacks get the IDs the maintainer chose.

    python .claude/scratch/area_notes_seed.py DATA.json OUT.wiki

DATA.json is Module:Area/data.json as the bot builds it. The Worlds page is
read live. Refuses if a call's area matches no map, or matches two.
"""

from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

#: The wiki's spelling of an area, where it is not the game's, and the game's.
SPELLINGS = {
    "Castle Interior": "Emperor's Castle",
    "Chillsnap Colosseum": "Coldsnap Colosseum",
    "Amarok Arena": "End Of The Road",
    "Efaunts Tomb": "Efaunt's Tomb",
    "The Ol Straightaway": "The Ol' Straightaway",
}

#: The two areas the game draws no node for, with the wiki's hand-placed
#: centre moved onto the game's picture (the old picture sat about three pixels
#: higher), as the top-left of an area glyph (23 x 18).
MARKERS = {"Spike Surprise": (587, 232), "Heaty Hole": (438, 323)}

#: The World 7 areas the Worlds page lacks, and their IDs (decision 407).
NEW_IDS = [
    ("Deep End of the Koipond", "D13"), ("Minefield", "D14"), ("Pirate Upper Deck", "D15"),
    ("Sushi Perimeter", "D16"), ("Jellofish Fields", "D17"),
    ("Where the Kelp Meets Trench", "D18"), ("Trench Precipice", "D19"),
    ("The Glowing Underbelly", "D20"), ("Ancient Fissure", "D21"),
    ("Pirate Mess Hall", "D22"), ("Dreadnaught Chamber", "D23"),
]

HEAD = """{{MessageBox
| label = PEOPLE
| class = info
| title = Editor-maintained. IdleonWikiBot never writes this page.
| content = Anything the area links and world maps need that the game does not state. [[Module:Area]] reads this page's text: saving it updates every {{tl|Area}} link and every world map.
}}

One <code>{{tl|TableNote}}</code> per line: the table, the row (the map's name as
the game spells it), and each field to give it. See [[Template:TableNote]] for
the parameters.

== How to add a note ==
# Edit this page.
# Add one line inside the table below, before <code><nowiki>|}</nowiki></code>: <code><nowiki>{{TableNote|areas|name|field=text}}</nowiki></code>.
# Save. Every link and map that draws that area shows it.

The table and its fields:
* <code>areas</code>: row = the map's name as the game spells it.
** <code>id</code>: the area's label on its world's map and in its heading on [[Worlds]] (<code>B2</code>).
** <code>link</code>: the page the heading on [[Worlds]] links to.
** <code>name</code>: the wiki's own spelling of the name, where it is not the game's. The heading, the anchor on [[Worlds]] and <code>{{tl|Area}}</code> use it; <code>{{tl|Area}}</code> finds the area by either name.
** <code>x</code>, <code>y</code>: a marker on the world map for a map the game does not draw, as the top-left corner of the area node on the picture.

{{#invoke:Area|problems}}
{| class="wikitable sortable"
! Table !! Row !! Note
"""


def calls(text: str, name: str) -> list[str]:
    out, at = [], 0
    while (start := text.find("{{" + name, at)) >= 0:
        depth, i = 0, start
        while True:
            if text.startswith("{{", i):
                depth, i = depth + 1, i + 2
            elif text.startswith("}}", i):
                depth, i = depth - 1, i + 2
                if depth == 0:
                    break
            else:
                i += 1
        out.append(text[start:i])
        at = i
    return out


def params(call: str) -> dict[str, str]:
    body = call[2:-2]
    parts, depth, cur = [], 0, ""
    i = 0
    while i < len(body):
        if body.startswith(("{{", "[["), i):
            depth += 1
            cur += body[i:i + 2]
            i += 2
        elif body.startswith(("}}", "]]"), i):
            depth -= 1
            cur += body[i:i + 2]
            i += 2
        elif body[i] == "|" and depth == 0:
            parts.append(cur)
            cur, i = "", i + 1
        else:
            cur += body[i]
            i += 1
    parts.append(cur)
    out: dict[str, str] = {}
    for n, part in enumerate(parts[1:], start=1):
        key, eq, value = part.partition("=")
        if eq and re.fullmatch(r"\s*[\w ]+\s*", key):
            out[key.strip()] = value.strip()
        else:
            out[str(n)] = part.strip()
    return out


def main() -> None:
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    games = {one["name"].lower(): one["name"] for one in data["areas"]}
    live = Wiki(DEFAULT_API).read("Worlds") or ""
    notes: dict[str, dict[str, str]] = {}
    order: list[str] = []

    def game_name(wiki: str) -> str:
        game = SPELLINGS.get(wiki, wiki)
        if game.lower() not in games:
            raise SystemExit(f"{wiki!r} matches no map")
        return games[game.lower()]

    for call in calls(live, "AreaSection"):
        got = params(call)
        wiki = html.unescape(got["Area"])
        game = game_name(wiki)
        if game in notes:
            raise SystemExit(f"{wiki!r} is on Worlds twice")
        note: dict[str, str] = {}
        if got.get("ID"):
            note["id"] = got["ID"]
        if got.get("Link"):
            note["link"] = got["Link"]
        if wiki != game:
            note["name"] = wiki
        if wiki in MARKERS:
            x, y = MARKERS[wiki]
            note["x"], note["y"] = str(x - 11), str(y - 9)
        notes[game] = note
        order.append(game)
    for call in calls(live, "Worldtable/row"):
        got = params(call)
        if not got.get("4"):
            continue
        wiki = html.unescape(got["4"])
        game = game_name(wiki)
        if game in notes:
            continue
        notes[game] = {"name": wiki} if wiki != game else {}
        order.append(game)
    for game, ident in NEW_IDS:
        game = game_name(game)
        if game in notes:
            raise SystemExit(f"{game!r} is already on Worlds")
        notes[game] = {"id": ident}
        order.append(game)
    lines = []
    for game in order:
        if not notes[game]:
            continue
        fields = "".join(f"|{k}={v}" for k, v in notes[game].items())
        lines.append(f"{{{{TableNote|areas|{game}{fields}}}}}")
    Path(sys.argv[2]).write_text(HEAD + "\n".join(lines) + "\n|}\n", encoding="utf-8")
    print(f"{len(lines)} notes from {len(order)} areas")


if __name__ == "__main__":
    main()
