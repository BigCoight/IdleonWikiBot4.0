"""Writes the W26 first stop to the wiki's sandboxes: the review sheet, its
review module, and the drafts it draws through. Nothing a reader sees changes.

    python .claude/scratch/W26/write_sandbox.py          plan and diffs only
    python .claude/scratch/W26/write_sandbox.py --go     write

A new page is refused if it exists. Module:GameTable/sandbox (W19's draft) is
replaced whole, guarded by its revid. The sheet is rendered with action=parse
after the modules are written and before it is saved; any error stops it.
"""

import difflib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

HERE = Path(__file__).parent
SHEET = "User:BigCoight/sandbox/Card Review"
GO = "--go" in sys.argv
SUMMARY = "W26: review sheet sandbox"

# title, local file, content model, the revid it must still be at (None: new page)
PAGES = [
    (f"{SHEET}/styles.css", "cards.css", "sanitized-css", None),
    ("Module:GameTable/sandbox", "Module_GameTable_sandbox.lua", "", 99646),
    ("Module:Anvil/sandbox", "Module_Anvil_sandbox.lua", "", None),
    ("Module:Events/sandbox", "Module_Events_sandbox.lua", "", None),
    ("Module:Dungeon/sandbox", "Module_Dungeon_sandbox.lua", "", None),
    ("Module:GameTable/review", "Module_GameTable_review.lua", "", None),
]

w = Wiki(DEFAULT_API)


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values())).get("revisions", [None])[0]


def scan(page_html: str) -> list[str]:
    found = re.findall(r'class="[^"]*(?:\berror\b|scribunto-error)[^"]*"[^>]*>(.{0,160})', page_html)
    # The sheet prints each sample's arguments in a <code> caption; those are not a render.
    visible = re.sub(r"<style\b.*?</style>|<code>.*?</code>", "", page_html, flags=re.S)
    found += [f"leak: {m}" for m in re.findall(r".{0,40}(?:\{\{|\|\*\}\}|&lt;BAD NUMBER|1 in INF).{0,40}", re.sub(r"<[^>]+>", "", visible))]
    return found


for title, local, _, base in PAGES:
    new = (HERE / local).read_text(encoding="utf-8")
    now = rev(title)
    if now is not None and (w.read(title) or "").rstrip() == new.rstrip():
        print(f"SAME {title}: already written")
        continue
    if base is None:
        if now is not None:
            raise SystemExit(f"{title} exists; nothing written")
        print(f"NEW {title}: {len(new.splitlines())} lines from {local}")
    else:
        if now is None or now["revid"] != base:
            raise SystemExit(f"{title} is at {now}, not {base}; nothing written")
        old = w.read(title)
        diff = list(difflib.unified_diff(old.splitlines(), new.splitlines(), title, local, lineterm="", n=1))
        print(f"REPLACE {title} (rev {base}, last {now['user']}): {len(diff)} diff lines")
if rev(SHEET) is not None:
    raise SystemExit(f"{SHEET} exists; nothing written")
sheet = (HERE / "sheet.wiki").read_text(encoding="utf-8")
print(f"NEW {SHEET}: {sheet.count('#invoke:GameTable/review')} sample tables")
if not GO:
    raise SystemExit("dry run: nothing written")

w.log_in(*upload.credentials(None, None))
me = w._call({"action": "query", "meta": "userinfo"})["query"]["userinfo"]["name"]
if me.split("@")[0] != "BigCoight":
    raise SystemExit(f"logged in as {me}, not the sandbox's account; nothing written")
for title, local, model, base in PAGES:
    now = rev(title)
    if now is not None and (w.read(title) or "").rstrip() == (HERE / local).read_text(encoding="utf-8").rstrip():
        continue
    if (base is None and now is not None) or (base is not None and now["revid"] != base):
        raise SystemExit(f"{title} moved; stopped before it")
    w.edit(title, (HERE / local).read_text(encoding="utf-8"), SUMMARY, content_model=model)
    print("written", title, rev(title)["revid"])
got = w._call({"action": "parse", "title": SHEET, "text": sheet, "prop": "text|limitreportdata",
               "contentmodel": "wikitext"}, post=True)["parse"]
problems = scan(got["text"]["*"])
limits = {one["name"]: one.get("0") for one in got.get("limitreportdata", [])}
print("render:", len(got["text"]["*"]), "bytes;", {k: v for k, v in limits.items() if "lua" in k or "postexpand" in k})
if problems:
    print("\n".join(problems[:40]))
    raise SystemExit(f"{len(problems)} problems in the sheet's render; sheet not written")
w.edit(SHEET, sheet, SUMMARY)
print("written", SHEET, rev(SHEET)["revid"])
