"""Move Sailing's islands, artifacts and captains tables onto Module:SailingShips.

The three typed tables on the Sailing article are replaced by one `#invoke`
each, as W2's ship tables already are, and a comment naming the notes page is
added at the top of the page (decision 293). Nothing else is touched.

    islands table (… Possible Relics)        -> {{#invoke:SailingShips|islands}}
    artifacts table (Name & Main Effect …)   -> {{#invoke:SailingShips|artifacts}}
    captain bonus table (… Max Effect*)      -> {{#invoke:SailingShips|captains}}

The page is refused under the rules of `skill_mastery_migrate.py`: a store call
in a removed table, a changed store count, a second build that differs, or a
removed cell neither drawn nor listed in EXPECTED_CHANGES.

    python .claude/scratch/sailing_migrate.py DRAWN.json          dry run; diff under .claude/scratch/sailing_diffs/
    python .claude/scratch/sailing_migrate.py DRAWN.json --go     write
"""

from __future__ import annotations

import difflib
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from skill_mastery_migrate import STORES, cells, norm, spans  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

TITLE = "Sailing"
SUMMARY = ("Sailing's islands, artifacts and captains tables drawn from game data "
           "(Module:SailingShips); editors' notes kept on Data:Sailing Notes")
DIFFS = ROOT / ".claude" / "scratch" / "sailing_diffs"
COMMENT = ("<!-- The islands, artifacts and captains tables on this page are drawn from "
           "game data by Module:SailingShips. Notes on their rows are kept on "
           "[[Data:Sailing Notes]]; that page says how to add one. -->\n")

#: Removed text the new tables do not draw, each with where the difference is
#: recorded. A removed cell outside this list refuses the page.
EXPECTED_CHANGES: dict[str, str] = {
    "the artifact's main bonus is sextupled!": "every Transcendent form: the game writes 'sixtupled'",
    "the artifact's main bonus is sexupled!": "one Transcendent form: the game writes 'sixtupled'",
    "+25% shiny pet breed chance per day. stacks until successfully breeding a shiny!":
        "Giants Eye: the game says 'Shiny Mob breed chance'",
    "gives +2 gallery slots for trophies in world 7!": "Deathskull Ancient: ArtifactInfo's form text is drawn",
    "gives +2 gallery slots and makes 1 of them featured grade!": "Deathskull Eldritch: ArtifactInfo's form text is drawn",
    "gives +2 gallery slots and makes both of them featured grade!": "Deathskull Sovereign: ArtifactInfo's form text is drawn",
    "gives +2 gallery slots and makes 1 of them featured grade and 1 of them masterpiece!":
        "Deathskull Omnipotent: ArtifactInfo's form text is drawn",
    "gives +2 gallery slots and makes 1 of them featured grade and 1 of them world class!":
        "Deathskull Transcendent: ArtifactInfo's form text is drawn",
}

#: A live cell's templates as their drawn text: an icon with a label is its
#: label, an icon without one is nothing, and an island row call is its name
#: and its relics (its numbers are compared as drawn numbers, not text).
ICON_TEXT = re.compile(r"\{\{Icons\|[^{}|]*\|text=([^{}|]*)\}\}")
ICON_BARE = re.compile(r"\{\{Icons\|[^{}]*\}\}")
ISLAND_ROW = re.compile(r"^\{\{Sailing/Islandrow\|(.*)\}\}$", re.S)


def readable(cell: str) -> list[str]:
    row = ISLAND_ROW.match(cell)
    if row:
        parts = re.split(r"\|(?![^{]*\}\})", row.group(1))
        return [ICON_BARE.sub("", ICON_TEXT.sub(r"\1", part)) for part in (parts[1], parts[7])]
    return [ICON_BARE.sub("", ICON_TEXT.sub(r"\1", cell))]


def which(table: str) -> str | None:
    if "Possible Relics" in table:
        return "islands"
    if "Name & Main Effect" in table:
        return "artifacts"
    if "Max Effect*" in table:
        return "captains"
    return None


def build(text: str, drawn: dict[str, str]) -> tuple[str, list[str], list[str]]:
    refusals: list[str] = []
    changed: list[str] = []
    out = text
    found = [(s, e, which(text[s:e])) for s, e in spans(text)]
    for s, e, arg in reversed([f for f in found if f[2]]):
        table = text[s:e]
        if STORES.search(table):
            refusals.append(f"{arg}: the table holds a store call")
            continue
        new_text = norm(drawn[arg])
        for cell in [one for raw in cells(table) for one in readable(raw)]:
            n = norm(cell)
            if n and n not in new_text:
                if n in EXPECTED_CHANGES:
                    changed.append(f"{arg}: {cell!r} -> {EXPECTED_CHANGES[n]}")
                else:
                    refusals.append(f"{arg}: removed cell not drawn: {cell!r}")
        out = out[:s] + f"{{{{#invoke:SailingShips|{arg}}}}}" + out[e:]
    if out != text and COMMENT not in out:
        out = COMMENT + out
    if len(STORES.findall(out)) != len(STORES.findall(text)):
        refusals.append("store calls differ before and after")
    return out, changed, refusals


def main() -> None:
    drawn = {k: v["wikitext"] for k, v in json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")).items()}
    go = "--go" in sys.argv
    w = Wiki(DEFAULT_API)

    def revision() -> dict[str, object]:
        got = w._call({"action": "query", "format": "json", "prop": "revisions",
                       "titles": TITLE, "rvprop": "ids|user", "rvlimit": "1"})
        return next(iter(got["query"]["pages"].values()))["revisions"][0]

    base = revision()
    live = w.read(TITLE) or ""
    new, changed, refusals = build(live, drawn)
    if build(new, drawn)[0] != new:
        refusals.append("not idempotent")
    DIFFS.mkdir(parents=True, exist_ok=True)
    diff = "".join(difflib.unified_diff(live.splitlines(True), new.splitlines(True), TITLE, TITLE + " (new)"))
    (DIFFS / "Sailing.diff").write_text(diff, encoding="utf-8")
    calls = len(re.findall(r"\{\{#invoke:SailingShips\|", new)) - len(re.findall(r"\{\{#invoke:SailingShips\|", live))
    print(f"{TITLE} rev {base['revid']} by {base['user']} tables {calls} bytes {len(live)}->{len(new)} "
          f"stores {len(STORES.findall(live))}->{len(STORES.findall(new))}")
    for one in changed:
        print("    changed  " + one)
    for one in refusals:
        print("    REFUSED  " + one)
    if refusals or not go:
        print("not written")
        return
    w.log_in(*upload.credentials(None, None))
    if revision()["revid"] != base["revid"]:
        raise SystemExit("Sailing moved since it was read")
    w.edit(TITLE, new, SUMMARY)
    print("written")


if __name__ == "__main__":
    main()
