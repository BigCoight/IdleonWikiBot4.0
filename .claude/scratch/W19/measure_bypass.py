"""Which bot modules still draw tables themselves: every bot module's calls on
articles, a sample of each function's calls rendered with action=parse, and
each table counted as Module:GameTable's (gt-table, gt-up, gt-cards) or its
own. Read-only."""

import collections
import json
import re
import sys
from pathlib import Path

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

ROOT = Path(__file__).resolve().parents[3]
SAMPLE = 3  # calls rendered per module function

modules = sorted(p.stem.removeprefix("Module_") for p in (ROOT / "wiki").glob("Module_*.lua")
                 if p.stem not in ("Module_GameTable",) and "_data" not in p.stem)
w = Wiki(DEFAULT_API)


def embedded(title):
    out, cont = [], {}
    while True:
        got = w._call({"action": "query", "list": "embeddedin", "eititle": title, "eilimit": "500",
                       "einamespace": "0", **cont})
        out += [p["title"] for p in got["query"]["embeddedin"]]
        if "continue" not in got:
            return out
        cont = got["continue"]


report = {}
for module in modules:
    pages = embedded(f"Module:{module}")
    if not pages:
        continue
    # Calls are found on the first pages; a module used through a template is
    # found by parsing the page itself.
    by_fn = collections.defaultdict(list)
    texts = w.read_many(pages[:40])
    pat = re.compile(r"\{\{#invoke:\s*" + re.escape(module) + r"\s*\|([^|}]+)([^}]*)\}\}")
    for page in pages[:40]:
        for m in pat.finditer(texts.get(page) or ""):
            by_fn[m[1].strip()].append((page, m[0]))
    counts = collections.Counter()
    fns = {}
    if by_fn:
        for fn, calls in by_fn.items():
            for page, call in calls[:SAMPLE]:
                h = w._call({"action": "parse", "title": page, "text": call, "prop": "text",
                             "contentmodel": "wikitext"}, post=True)["parse"]["text"]["*"]
                own = len(re.findall(r'<table(?![^>]*\bgt-table)', h))
                gt = len(re.findall(r'<table[^>]*\bgt-table', h)) + h.count('class="gt-up"') + h.count('class="gt-cards')
                counts["own"] += own
                counts["gametable"] += gt
                fns.setdefault(fn, collections.Counter()).update({"own": own, "gametable": gt, "calls": 1})
    else:
        # Called through a template: parse one page whole.
        h = w._call({"action": "parse", "page": pages[0], "prop": "text"})["parse"]["text"]["*"]
        counts["own_on_sample_page"] = len(re.findall(r'<table(?![^>]*\bgt-table)', h))
        counts["via_template"] = 1
    report[module] = {"pages": len(pages), **counts, "fns": {k: dict(v) for k, v in fns.items()}}
    print(f"{module:22} pages={len(pages):5} {dict(counts)}", flush=True)
json.dump(report, open(sys.argv[1], "w"), indent=1)
