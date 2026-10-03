"""Read-only sweep: bonus text on rendered articles that misses the per-level standard.

Standard (decisions 296, 483, 497, 564): a game fill-in marker is drawn as
`{N per level}`; `X` only where the value is filled from a save; a diminishing
bonus shows its range. This finds, in each article's visible text:
  marker  -- a raw game marker `{`, `}` or `$` outside `{N per level}`
  X       -- an `X`/`x` placeholder (`+Xx`, `+X%`, `X%`, `+x`), for review
"""
import collections
import html
import json
import re
import sys
import time

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

OUT = sys.argv[1]
w = Wiki(DEFAULT_API)


def emb(title):
    out, c = [], {}
    while True:
        r = w._call({"action": "query", "format": "json", "list": "embeddedin", "eititle": title,
                     "einamespace": "0", "eilimit": "500", **c})
        out += [p["title"] for p in r["query"]["embeddedin"]]
        if "continue" not in r:
            return out
        c = r["continue"]


mods, c = [], {}
while True:
    r = w._call({"action": "query", "format": "json", "list": "allpages", "apnamespace": "828",
                 "aplimit": "500", **c})
    mods += [p["title"] for p in r["query"]["allpages"] if p["title"].endswith("/data.json")]
    if "continue" not in r:
        break
    c = r["continue"]
pages = set()
for m in mods:
    pages |= set(emb(m))
cat = json.load(open(".claude/context/state/wiki-tables.json", encoding="utf-8"))
pages |= {t["article"] for t in cat["tables"] if t["kind"] in (1, 2, None)}
pages = sorted(p for p in pages if not p.startswith("Changelog"))
print(len(pages), "pages", flush=True)

PER_LEVEL = re.compile(r"\{[-+]?[\d.,]+(?:e[-+]?\d+)? per level\}")
MARKER = re.compile(r"[{}$]")
XPH = re.compile(r"(?:[+\-]\s?[Xx](?=[x%\s]|$)|\b[Xx](?=%)|\b[X](?=x\b))")
found = collections.defaultdict(list)
for i, title in enumerate(pages):
    try:
        h = w._call({"action": "parse", "format": "json", "page": title, "prop": "text",
                     "disablelimitreport": "1"})["parse"]["text"]["*"]
    except Exception as e:  # noqa: BLE001
        found[title].append(("error", str(e)[:80]))
        continue
    h = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S)
    h = re.sub(r'data-[a-z-]+="[^"]*"|title="[^"]*"', " ", h)  # attributes are not shown text
    text = html.unescape(re.sub(r"<[^>]+>", " ", h))
    text = re.sub(r"\s+", " ", text)
    scrubbed = PER_LEVEL.sub(" ", text)
    for m in MARKER.finditer(scrubbed):
        found[title].append(("marker", scrubbed[max(0, m.start() - 45):m.end() + 35].strip()))
    for m in XPH.finditer(scrubbed):
        found[title].append(("X", scrubbed[max(0, m.start() - 45):m.end() + 35].strip()))
    if i % 200 == 0:
        print(i, flush=True)
    time.sleep(0.05)
json.dump(found, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
kinds = collections.Counter(k for v in found.values() for k, _ in v)
print("pages with a hit:", len(found), dict(kinds))
