"""Batch 2, stage 1: Sailing's and The Caverns' data pages, modules and notes pages.

Edits, each refused unless the live page is the version this branch started
from (or, for a data page, holds every key it held, unchanged) and its revision
has not moved since it was read:

    Module:SailingShips/data.json   gains islands, artifacts, captains
    Module:Caverns/data.json        gains bellActions, justiceCases
    Module:SailingShips             gains islands, artifacts, captains
    Module:Caverns                  gains bellActions, justiceCases, gambitChallenges
    Module:Notes                    ignores calls inside <pre> and <nowiki>

Created with `createonly`: Template:SailingNote, Data:Sailing Notes,
Template:CavernsNote, Data:Caverns Notes, and the sandbox.

    python .claude/scratch/batch2_stage1.py SCRATCH          dry run
    python .claude/scratch/batch2_stage1.py SCRATCH --go     write

SCRATCH holds SailingShips-data.json, Caverns-data.json and sandbox_batch2.wiki.
"""

from __future__ import annotations

import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

SUMMARY = "W6 batch 2: Sailing's and The Caverns' tables drawn from game data"
WIKI = ROOT / "wiki"


def at(commit: str, path: str) -> str:
    return subprocess.run(["git", "-C", str(ROOT), "show", f"{commit}:{path}"],
                          check=True, capture_output=True, text=True, encoding="utf-8").stdout


def main() -> None:
    scratch = pathlib.Path(sys.argv[1])
    go = "--go" in sys.argv
    w = Wiki(DEFAULT_API)
    w.log_in(*upload.credentials(None, None))
    account = w._call({"action": "query", "format": "json", "meta": "userinfo"})["query"]["userinfo"]["name"]
    sandbox = f"User:{account}/sandbox/Sailing and The Caverns"

    edits = [  # title, new text, content model, the live text it must replace (None: a data page)
        ("Module:SailingShips/data.json", (scratch / "SailingShips-data.json").read_text(encoding="utf-8"), "json", None),
        ("Module:Caverns/data.json", (scratch / "Caverns-data.json").read_text(encoding="utf-8"), "json", None),
        ("Module:SailingShips", (WIKI / "Module_SailingShips.lua").read_text(encoding="utf-8"), "",
         at("main", "wiki/Module_SailingShips.lua")),
        ("Module:Caverns", (WIKI / "Module_Caverns.lua").read_text(encoding="utf-8"), "",
         at("main", "wiki/Module_Caverns.lua")),
        ("Module:Notes", (WIKI / "Module_Notes.lua").read_text(encoding="utf-8"), "",
         at("7208589", "wiki/Module_Notes.lua")),
    ]
    creates = [
        ("Template:SailingNote", (WIKI / "Template_SailingNote.wiki").read_text(encoding="utf-8")),
        ("Data:Sailing Notes", (WIKI / "Data_Sailing_Notes.wiki").read_text(encoding="utf-8")),
        ("Template:CavernsNote", (WIKI / "Template_CavernsNote.wiki").read_text(encoding="utf-8")),
        ("Data:Caverns Notes", (WIKI / "Data_Caverns_Notes.wiki").read_text(encoding="utf-8")),
        (sandbox, (scratch / "sandbox_batch2.wiki").read_text(encoding="utf-8")),
    ]
    local = {"Module:SailingShips": "Module_SailingShips.lua", "Module:Caverns": "Module_Caverns.lua",
             "Module:Notes": "Module_Notes.lua", "Template:SailingNote": "Template_SailingNote.wiki",
             "Data:Sailing Notes": "Data_Sailing_Notes.wiki", "Template:CavernsNote": "Template_CavernsNote.wiki",
             "Data:Caverns Notes": "Data_Caverns_Notes.wiki"}

    def revision(title: str) -> dict[str, object] | None:
        got = w._call({"action": "query", "format": "json", "prop": "revisions",
                       "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
        page = next(iter(got["query"]["pages"].values()))
        return page["revisions"][0] if "revisions" in page else None

    plan = []
    for title, text, model, expected in edits:
        base = revision(title)
        live = w.read(title) or ""
        if model == "json":
            old, new = json.loads(live), json.loads(text)
            changed = [k for k in old if k != "_generated" and old.get(k) != new.get(k)]
            added = [k for k in new if k not in old]
            ok = not changed
            what = f"keys added {added}, changed {changed}"
        else:
            ok = live.rstrip() == expected.rstrip()
            what = "live is the branch's starting version" if ok else "LIVE DIFFERS from the starting version"
        print(f"  edit    {title}: rev {base['revid']} by {base['user']}; {what}")
        plan.append((title, text, model, base, ok))
    for title, text in creates:
        print(f"  create  {title}: {'free' if revision(title) is None else 'EXISTS'} ({len(text.encode()):,} bytes)")
    if not all(ok for *_, ok in plan):
        raise SystemExit("refused: a live page is not what this batch was built on")
    if not go:
        print("dry run: nothing was sent")
        return

    for title, text, model, base, _ in plan:
        now = revision(title)
        if now is None or now["revid"] != base["revid"]:
            raise SystemExit(f"{title} moved since it was read")
        w.edit(title, text, SUMMARY, content_model=model)
        print(f"  edited  {title}")
    for title, text in creates:
        answer = w._call({"action": "edit", "format": "json", "title": title, "text": text, "summary": SUMMARY,
                          "bot": "1", "createonly": "1", "token": w._token or ""}, post=True)
        if answer.get("edit", {}).get("result") != "Success":
            raise SystemExit(f"refused: {title}: {answer}")
        print(f"  created {title}")

    for title, text, model in [(t, x, m) for t, x, m, _, _ in plan] + [(t, x, "") for t, x in creates]:
        saved = w.read(title) or ""
        same = json.loads(saved) == json.loads(text) if model == "json" else saved.rstrip() == text.rstrip()
        print(f"  read back {title}: {'same' if same else 'DIFFERS'}")
        if title in local and saved:
            (WIKI / local[title]).write_text(saved + ("" if saved.endswith("\n") else "\n"),
                                             encoding="utf-8", newline="\n")
    for title in (sandbox, "Data:Sailing Notes", "Data:Caverns Notes"):
        html = w._call({"action": "parse", "format": "json", "page": title, "prop": "text",
                        "disablelimitreport": "1"})["parse"]["text"]["*"]
        errors = re.findall(r'class="(?:error|scribunto-error)"[^>]*>(.*?)<', html)
        print(f"  {title}: tables {html.count('<table')}, rows {html.count('<tr')}, errors {len(errors)} "
              f"{errors[:3]}, BAD NUMBER {html.count('BAD NUMBER')}, INF {html.count('1 in INF')}")


if __name__ == "__main__":
    main()
