"""After a send: the saved pages equal the plan, and every page transcluding them parses clean.

    python .claude/context/drafts-W67/after_send.py <changed title>...
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, ".")
sys.path.insert(0, ".claude/scratch/W67")
from diff_pages import same  # noqa: E402

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

w = Wiki(DEFAULT_API)
plan = {one["title"]: one for one in json.loads(Path(".claude/scratch/W67/plan.json").read_text(encoding="utf-8"))}
readers: set[str] = set()
for title in sys.argv[1:]:
    saved, one = w.read(title), plan[title]
    if one["kind"] == "data":
        ok = same(json.loads(saved), json.loads(one["new"]))
    else:
        ok = saved.replace("\r\n", "\n").rstrip("\n") == one["new"].replace("\r\n", "\n").rstrip("\n")
    print(f"{title}: saved text {'equals' if ok else 'DIFFERS FROM'} the plan")
    got = w._call({"action": "query", "format": "json", "list": "embeddedin", "eititle": title, "eilimit": "500"})
    readers |= {page["title"] for page in got["query"]["embeddedin"]}
bad = 0
for title in sorted(readers):
    body = w._call({"action": "parse", "page": title, "prop": "text", "format": "json"}, post=True).get("parse", {})
    html = body.get("text", {}).get("*", "")
    warnings = body.get("parsewarnings", [])
    marks = {k: html.count(k) for k in ('class="error"', "scribunto-error", "<pre", "BAD NUMBER", "1 in INF") if html.count(k)}
    leaked = len(re.findall(r"\{\{|\|\*\}\}", re.sub(r"<style.*?</style>", "", html, flags=re.S)))
    if marks or warnings or leaked:
        bad += 1
        print(f"   {title}: {marks} leaked {leaked} warnings {warnings[:2]}")
print(f"{len(readers)} transcluding pages parsed, {bad} with a mark")
