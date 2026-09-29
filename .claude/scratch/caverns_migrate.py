"""Move The Caverns' Bell actions, Justice cases and Gambit challenges tables onto Module:Caverns.

    The Caverns/Shallow Caverns        Bell Actions table   -> {{#invoke:Caverns|bellActions|caption=Bell Actions}}
    The Caverns/Glowshroom Tunnels     Justice cases table  -> {{#invoke:Caverns|justiceCases|caption=List of all NPC interactions}}
    The Caverns/Underground Overgrowth Challenges table     -> {{#invoke:Caverns|gambitChallenges|caption=Challenges}}

A comment naming the notes page is added at the top of each page (decision
293). Nothing else is touched.

**Every editor-written cell is carried.** At write time the notes are rebuilt
from the live tables (`caverns_notes_build.py`): each cell the module would not
draw the same from the game's data becomes a CavernsNote line. A page is
refused unless every such line is on Data:Caverns Notes as saved, and under the
rules of `skill_mastery_migrate.py`: no store call in a removed table, store
calls equal before and after, and a second build that changes nothing.

    python .claude/scratch/caverns_migrate.py DATA.json          dry run; diffs under .claude/scratch/caverns_diffs/
    python .claude/scratch/caverns_migrate.py DATA.json --go     write
"""

from __future__ import annotations

import difflib
import pathlib
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from skill_mastery_migrate import STORES, spans  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

SUMMARY = ("Caverns table drawn from game data (Module:Caverns); "
           "editors' notes kept on Data:Caverns Notes")
DIFFS = ROOT / ".claude" / "scratch" / "caverns_diffs"
NOTES = "Data:Caverns Notes"
COMMENT = ("<!-- Some tables on this page are drawn from game data by Module:Caverns. "
           "Notes on their rows are kept on [[Data:Caverns Notes]]; that page says how "
           "to add one. -->\n")

#: Each page, the text that marks its table, and the call that replaces it.
TABLES = [
    ("The Caverns/Shallow Caverns", "|+ Bell Actions",
     "{{#invoke:Caverns|bellActions|caption=Bell Actions}}"),
    ("The Caverns/Glowshroom Tunnels", "|+ List of all NPC interactions",
     "{{#invoke:Caverns|justiceCases|caption=List of all NPC interactions}}"),
    ("The Caverns/Underground Overgrowth", "|+ Challenges",
     "{{#invoke:Caverns|gambitChallenges|caption=Challenges}}"),
]


def build(text: str, marker: str, call: str) -> tuple[str, list[str]]:
    refusals: list[str] = []
    found = [(s, e) for s, e in spans(text) if marker in text[s:e]]
    inner = [(s, e) for s, e in found if not any(o != (s, e) and s <= o[0] and o[1] <= e for o in found)]
    out = text
    if len(inner) > 1:
        refusals.append(f"{len(inner)} tables carry {marker!r}")
    for s, e in inner[:1]:
        if STORES.search(text[s:e]):
            refusals.append("the table holds a store call")
        out = text[:s] + call + text[e:]
    if out != text and COMMENT not in out:
        out = COMMENT + out
    if len(STORES.findall(out)) != len(STORES.findall(text)):
        refusals.append("store calls differ before and after")
    return out, refusals


def carried(data_path: str, w: Wiki) -> list[str]:
    """The notes lines the live tables need that Data:Caverns Notes does not hold."""
    with tempfile.TemporaryDirectory() as folder:
        rebuilt = pathlib.Path(folder) / "notes.wiki"
        subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("caverns_notes_build.py")),
                        data_path, str(rebuilt)], check=True, capture_output=True)
        needed = [line for line in rebuilt.read_text(encoding="utf-8").split("\n")
                  if line.startswith("{{CavernsNote|")]
    saved = set((w.read(NOTES) or "").split("\n"))
    return [line for line in needed if line not in saved]


def main() -> None:
    data_path = sys.argv[1]
    go = "--go" in sys.argv
    w = Wiki(DEFAULT_API)
    missing = carried(data_path, w)
    print(f"{NOTES}: {len(missing)} needed note line(s) not on the page")
    for line in missing[:10]:
        print("    MISSING  " + line[:160])
    DIFFS.mkdir(parents=True, exist_ok=True)
    if go:
        w.log_in(*upload.credentials(None, None))
    for title, marker, call in TABLES:
        got = w._call({"action": "query", "format": "json", "prop": "revisions",
                       "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
        base = next(iter(got["query"]["pages"].values()))["revisions"][0]
        live = w.read(title) or ""
        new, refusals = build(live, marker, call)
        if build(new, marker, call)[0] != new:
            refusals.append("not idempotent")
        if missing:
            refusals.append("notes not carried")
        diff = "".join(difflib.unified_diff(live.splitlines(True), new.splitlines(True), title, title + " (new)"))
        (DIFFS / (title.replace("/", "_").replace(" ", "_") + ".diff")).write_text(diff, encoding="utf-8")
        print(f"{title:36} rev {base['revid']} by {base['user']} bytes {len(live)}->{len(new)} "
              f"stores {len(STORES.findall(live))}->{len(STORES.findall(new))}")
        for one in refusals:
            print("    REFUSED  " + one)
        if refusals or not go or new == live:
            continue
        got = w._call({"action": "query", "format": "json", "prop": "revisions",
                       "titles": title, "rvprop": "ids", "rvlimit": "1"})
        if next(iter(got["query"]["pages"].values()))["revisions"][0]["revid"] != base["revid"]:
            print("    REFUSED  the page moved since it was read")
            continue
        w.edit(title, new, SUMMARY)
        print("    written")


if __name__ == "__main__":
    main()
