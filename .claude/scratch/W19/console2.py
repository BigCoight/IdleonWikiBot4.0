"""Evaluates the GameTable/sandbox draft with scribunto-console (saves nothing)
and scans each call's render."""

import collections
import re
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).parent
LUA = (HERE / "Module_GameTable_sandbox.lua").read_text(encoding="utf-8")


def lua(text):
    level = 0
    while f"]{'=' * level}]" in text:
        level += 1
    return f"[{'=' * level}[{text}]{'=' * level}]"


CALLS = [
    ("preview", {"module": "Tesseract", "fn": "upgrades"}),
    ("preview", {"module": "Tesseract", "fn": "upgrades", "style": "table"}),
    ("preview", {"module": "Alchemy", "fn": "vialLevels", "caption": "Vials by Level"}),
    ("preview", {"module": "Alchemy", "fn": "charge", "caption": "Charge"}),
    ("preview", {"module": "Alchemy", "fn": "vials", "caption": "Vials"}),
    ("board", {"style": "B3", "id": "b3"}),
]
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))
token = w._call({"action": "query", "meta": "tokens"})["query"]["tokens"]["csrftoken"]
for fn, args in CALLS:
    q = ", ".join(f"[ {lua(k)} ] = {lua(v)}" for k, v in args.items())
    got = w._call({"action": "scribunto-console", "title": "Module:GameTable/sandbox", "content": LUA,
                   "question": f"=p.{fn}(mw.getCurrentFrame():newChild{{title = 'Draft', args = {{{q}}}}})",
                   "token": token, "clear": "1"}, post=True)
    if got.get("type") != "normal":
        raise SystemExit(f"{fn} {args}: {got.get('message') or got}")
    text = str(got["print"] + got["return"])
    h = w._call({"action": "parse", "title": "User:BigCoight/sandbox/Table Looks", "text": text, "prop": "text",
                 "contentmodel": "wikitext"}, post=True)["parse"]["text"]["*"]
    body = re.sub(r"<style.*?</style>", "", h, flags=re.S)
    ids = collections.Counter(re.findall(r'id="(calculator-field-[^"]+)"', h))
    print(f"{fn} {args.get('fn', '')} {args.get('style', 'auto'):6} errors={h.count('class=\"error')} "
          f"leaks={len(re.findall(r'{{|}}', body))} bad={h.count('BAD NUMBER')} inf={h.count('1 in INF')} "
          f"items={h.count('class=\"gtl-item\"')} ncards={h.count('gtl-ncards')} tables={h.count('<table')} "
          f"labels={h.count('gtl-cell-label')} tiles={h.count('class=\"gtl-tile\"')} calc x{sorted(set(ids.values()))}")
