"""Wind Walker/Enemies Drops onto Module:WindWalker.

Each world's box holds a medallion line and a Cargo query drawing its enemies
through {{TempestEnemyRow}}. In each box:

    {{#invoke:TempestForm|GetMedallionDrop|<world>}}  -> {{#invoke:WindWalker|medallion|world=<world>}}
    {{#cargo_query: ... }}                              -> {{#invoke:WindWalker|drops|world=<world>|also=<bosses>}}

`also` names the monsters the live box shows that the game places on no map
(bosses and minibosses): the world the page gives them is the editors'.

    python .claude/scratch/swap_windwalker_drops.py DATA.json          dry run: diff and sandbox text to the scratch
    python .claude/scratch/swap_windwalker_drops.py DATA.json --box    also writes the sandbox page
    python .claude/scratch/swap_windwalker_drops.py DATA.json --go     writes the article (revision guarded)
"""

from __future__ import annotations

import difflib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import call_end  # noqa: E402

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

PAGE = "Wind Walker/Enemies Drops"
#: The page's boxes in order, and the world each draws.
WORLDS = ("Blunder Hills", "Yum-Yum Desert", "Frostbite Tundra", "Hyperion Nebula", "Smolderin' Plateau",
          "Spirited Valley")
OUT = ROOT / ".claude" / "scratch" / "table_swap_diffs"


def live_names(w: Wiki) -> list[set[str]]:
    """The monsters each live box shows, by box."""
    html = w._call({"action": "parse", "format": "json", "page": PAGE, "prop": "text"})["parse"]["text"]["*"]
    heads = [m.start() for m in re.finditer(r"headerimg", html)] + [len(html)]
    found = [(m.start(), m.group(1)) for m in
             re.finditer(r'<h3><span class="mw-headline" id="[^"]*"><a [^>]*>([^<]+)</a>', html)]
    return [{name for at, name in found if heads[k] <= at < heads[k + 1]} for k in range(len(heads) - 1)]


def main() -> None:
    data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    unplaced = {one["name"] for one in data["drops"]["unplaced"]}
    w = Wiki(DEFAULT_API)
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": PAGE, "rvprop": "ids|user"})
    base = next(iter(got["query"]["pages"].values()))["revisions"][0]
    live = w.read(PAGE) or ""
    shown = live_names(w)
    medallions = list(re.finditer(r"\{\{#invoke:TempestForm\|GetMedallionDrop\|[^}]*\}\}", live))
    queries = [m for m in re.finditer(r"\{\{#cargo_query:", live)]
    if not (len(medallions) == len(queries) == len(shown) == len(WORLDS)):
        raise SystemExit(f"refused: {len(medallions)} medallion calls, {len(queries)} queries, {len(shown)} boxes, "
                         f"{len(WORLDS)} worlds")
    edits = []
    for world, medallion, query, names in zip(WORLDS, medallions, queries, shown):
        also = sorted(names & unplaced)
        edits.append((medallion.start(), medallion.end(), f"{{{{#invoke:WindWalker|medallion|world={world}}}}}"))
        edits.append((query.start(), call_end(live, query.start()),
                      f"{{{{#invoke:WindWalker|drops|world={world}" + (f"|also={', '.join(also)}" if also else "")
                      + "}}"))
        print(f"{world:20} live {len(names):3}  bosses carried: {also}")
    new = live
    for start, end, text in sorted(edits, reverse=True):
        new = new[:start] + text + new[end:]
    if "cargo_query" in new or "TempestForm" in new:
        raise SystemExit("refused: a Cargo query or TempestForm call is left")
    OUT.mkdir(parents=True, exist_ok=True)
    diff = "".join(difflib.unified_diff(live.splitlines(True), new.splitlines(True), PAGE, PAGE + " (new)"))
    (OUT / "Wind_Walker_Enemies_Drops.diff").write_text(diff, encoding="utf-8")
    print(f"{PAGE}: rev {base['revid']} by {base['user']}, bytes {len(live)} -> {len(new)}")
    if "--box" in sys.argv or "--go" in sys.argv:
        w.log_in(*upload.credentials(None, None))
    if "--box" in sys.argv:
        account = w._call({"action": "query", "format": "json", "meta": "userinfo"})["query"]["userinfo"]["name"]
        box = f"User:{account}/sandbox/W6 Wind Walker Drops"
        text = (f"W6 stage 1 sandbox for [[{PAGE}]]: the page as the swap writes it, drawn from "
                f"[[Module:WindWalker/data.json]].\n\n" + new)
        w.edit(box, text, "W6: tables drawn from game data (stage 1: sandbox)")
        print(f"  written {box}")
    if "--go" in sys.argv:
        got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": PAGE, "rvprop": "ids"})
        if next(iter(got["query"]["pages"].values()))["revisions"][0]["revid"] != base["revid"]:
            raise SystemExit(f"refused: {PAGE} moved since it was read")
        w.edit(PAGE, new, "Wind Walker tables drawn from game data (Module:WindWalker)")
        print(f"  written {PAGE}")


if __name__ == "__main__":
    main()
