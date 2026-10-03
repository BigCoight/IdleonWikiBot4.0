"""Evaluates the GameTable/sandbox draft with scribunto-console (saves nothing)
and scans what each call draws, rendered with action=parse."""

import re
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).parent
LUA = (HERE / "Module_GameTable_sandbox.lua").read_text(encoding="utf-8")


def lua(text: str) -> str:
    level = 0
    while f"]{'=' * level}]" in text:
        level += 1
    return f"[{'=' * level}[{text}]{'=' * level}]"


def run(w: Wiki, token: str, fn: str, args: dict[str, str]) -> str:
    lua_args = ", ".join(f"[ {lua(k)} ] = {lua(v)}" for k, v in args.items())
    got = w._call({"action": "scribunto-console", "title": "Module:GameTable/sandbox", "content": LUA,
                   "question": f"=p.{fn}(mw.getCurrentFrame():newChild{{title = 'Draft', args = {{{lua_args}}}}})",
                   "token": token, "clear": "1"}, post=True)
    if got.get("type") != "normal":
        raise SystemExit(f"{fn} {args}: {got.get('message') or got}")
    return str(got["print"] + got["return"])


CALLS = [
    ("preview", {"module": "Tesseract", "fn": "upgrades", "style": s}) for s in ("T1", "U2", "U3", "U2/U3", "U2/T1")
] + [
    ("preview", {"module": "Alchemy", "fn": "vialLevels", "style": s, "caption": "Vials by Level"}) for s in ("T1", "T2", "T3", "T4")
] + [
    ("preview", {"module": "Alchemy", "fn": "charge", "style": "T2", "caption": "Charge Requirement for each bubble"}),
] + [("board", {"style": s, "id": s.replace("/", "")}) for s in ("B1", "B2", "B3", "B3/B2")]

w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))
token = w._call({"action": "query", "meta": "tokens"})["query"]["tokens"]["csrftoken"]
out = HERE / "console"
out.mkdir(exist_ok=True)
for fn, args in CALLS:
    text = run(w, token, fn, args)
    h = w._call({"action": "parse", "title": "User:BigCoight/sandbox/Table Looks", "text": text,
                 "prop": "text", "contentmodel": "wikitext", "disablelimitreport": "1"}, post=True)["parse"]["text"]["*"]
    body = re.sub(r"<style.*?</style>", "", h, flags=re.S)
    name = f"{fn}-{args.get('module', 'Research')}-{args['style'].replace("/", "_")}"
    (out / f"{name}.html").write_text(h, encoding="utf-8")
    print(f"{name:32} chars={len(text):6} html={len(h):6} errors={h.count('class=\"error')} "
          f"leaks={len(re.findall(r'{{|}}', body))} bad={h.count('BAD NUMBER')} inf={h.count('1 in INF')} "
          f"cards={h.count('gtl-card')} rows={h.count('gtl-list-row')} tiles={h.count('gtl-tile\"')} tables={h.count('<table')}")
