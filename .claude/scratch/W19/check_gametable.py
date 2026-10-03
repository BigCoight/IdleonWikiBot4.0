"""Renders every bot-table call on the articles with the live Module:GameTable
and with the local draft (loaded through scribunto-console, saving nothing),
and scans both: errors, leaked braces, <BAD NUMBER>, 1 in INF, repeated
calculator ids, and the forms drawn."""

import collections
import json
import re
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

ROOT = Path(__file__).resolve().parents[3]
DRAFT = (ROOT / "wiki" / "Module_GameTable.lua").read_text(encoding="utf-8")


def lua(text):
    level = 0
    while f"]{'=' * level}]" in text:
        level += 1
    return f"[{'=' * level}[{text}]{'=' * level}]"


def split(args):
    out, depth, cur = [], 0, ""
    for i, ch in enumerate(args):
        two = args[i:i + 2]
        if two in ("[[", "{{"):
            depth += 1
        if two in ("]]", "}}"):
            depth -= 1
        if ch == "|" and depth == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    out.append(cur)
    return [a for a in out if a.strip()]


def scan(h):
    body = re.sub(r"<style.*?</style>", "", h, flags=re.S)
    ids = collections.Counter(re.findall(r'id="(calculator-field-[^"]+)"', h))
    return {
        "errors": h.count('class="error') + h.count("scribunto-error"),
        "leaks": len(re.findall(r"\{\{|\}\}", body)),
        "bad": h.count("BAD NUMBER"), "inf": h.count("1 in INF"),
        "calcdup": sum(1 for v in ids.values() if v > 1),
        "tables": h.count("<table"), "items": h.count('class="gt-item'),
        "ncards": h.count("gt-ncards"), "boards": h.count('class="gt-cards"'),
    }


calls = json.load(open(sys.argv[1]))
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))
token = w._call({"action": "query", "meta": "tokens"})["query"]["tokens"]["csrftoken"]
seen, rows = set(), []
for call in calls:
    key = (call["module"], call["fn"], call["args"])
    if key in seen:
        continue
    seen.add(key)
    wikitext = "{{#invoke:" + call["module"] + "|" + call["fn"] + call["args"] + "}}"
    before = w._call({"action": "parse", "title": call["page"], "text": wikitext, "prop": "text",
                      "contentmodel": "wikitext"}, post=True)["parse"]["text"]["*"]
    args, n = {}, 0
    for part in split(call["args"]):
        k, sep, v = part.partition("=")
        if sep and re.fullmatch(r"\s*[\w ]+\s*", k):
            args[k.strip()] = v.strip()
        else:
            n += 1
            args[str(n)] = part.strip()
    q = ", ".join(f"[ {lua(k)} ] = {lua(v)}" for k, v in args.items())
    question = (f"package.loaded['Module:GameTable'] = p; package.loaded['Module:{call['module']}'] = nil; "
                f"local s = require('Module:{call['module']}'); "
                f"print(s[ {lua(call['fn'])} ](mw.getCurrentFrame():newChild{{title = {lua(call['page'])}, args = {{{q}}}}}))")
    got = w._call({"action": "scribunto-console", "title": "Module:GameTable", "content": DRAFT,
                   "question": question, "token": token, "clear": "1"}, post=True)
    if got.get("type") != "normal":
        rows.append({"call": key, "page": call["page"], "error": got.get("message")})
        continue
    after = w._call({"action": "parse", "title": call["page"], "text": got["print"], "prop": "text",
                     "contentmodel": "wikitext"}, post=True)["parse"]["text"]["*"]
    rows.append({"call": key, "page": call["page"], "before": scan(before), "after": scan(after)})
json.dump(rows, open(sys.argv[2], "w"), indent=1)
bad = [r for r in rows if "error" in r or any(r["after"][k] > r["before"][k] for k in ("errors", "leaks", "bad", "inf", "calcdup"))]
total = collections.Counter()
for r in rows:
    if "after" in r:
        for k in ("tables", "items", "ncards", "boards"):
            total[k] += r["after"][k]
print("calls", len(rows), "worse", len(bad), dict(total))
for r in bad[:20]:
    print(" ", r["page"], r["call"][:2], r.get("error") or {k: (r["before"][k], r["after"][k]) for k in ("errors", "leaks", "bad", "inf", "calcdup")})
