"""The per-level check: bonus text on rendered articles that misses the per-level standard.

Standard (decisions 296, 483, 497, 564): a game fill-in mark is drawn as a
per-level fill (`{N per level}`, `{40 × level ÷ (70 + level)}`, the spans
Module:PerLevel writes); `X` only where the value is filled from a save. In
each article's visible text this finds:
  marker  -- a raw game mark `{`, `}` or `$` outside a per-level fill
  X       -- an `X`/`x` placeholder (`+Xx`, `+X%`, `X%`, `+x`)
  broken  -- a fill whose counter is missing (`{min(1, ) + 2 × ÷ (200 + )}`)
A fill written by hand is braces around an expression: a counter word (level,
points, POW, resets...) or an operator the notation uses (× ÷ ^ ⌊ ⌈ log).

A hit is accepted when `.claude/context/state/bonus-sweep-allow.json` lists it:
`{"page": <title>, "kind": "marker" | "X", "text": <a piece of its context>,
"why": <the reason>}`; an entry whose `page` is `*` accepts that text on every
page. The check fails (exit 1) on any hit the list does not accept.

    python .claude/scratch/bonus_sweep.py OUT.json [--pages A|B|C]
"""
import collections
import html
import json
import pathlib
import re
import sys
import time

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

OUT = sys.argv[1]
ALLOW = pathlib.Path(".claude/context/state/bonus-sweep-allow.json")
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


def all_pages():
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
    return sorted(p for p in pages if not p.startswith("Changelog"))


#: A fill Module:PerLevel draws: its span, whatever notation it holds.
SPAN = re.compile(r'<span class="gt-per"[^>]*>.*?</span>', re.S)
#: A fill written by hand: braces around an expression of a counter, or one the notation's operators write.
WRITTEN = re.compile(r"\{[^{}]*(?:\b(?:level|lv|per|by|wish|wishes|tier|rarity)\b|[×÷^⌊⌈]|\blog\()[^{}]*\}", re.I)
#: A fill with its counter missing: an empty argument, or two operators side by side.
BROKEN = re.compile(r"\{[^{}]*(?:\(\s*\)|,\s*\)|[+×÷]\s*\)|[×÷]\s*[×÷])[^{}]*\}")
#: A template's name quoted in a page's text ({{ Outdated }} in a footer): wikitext, not a mark.
QUOTED = re.compile(r"\{\{\s*[\w :/-]+\s*\}\}")
MARKER = re.compile(r"[{}$]")
XPH = re.compile(r"(?:[+\-]\s?[Xx](?=[x%\s]|$)|\b[Xx](?=%)|\b[X](?=x\b))")


def hits(title):
    h = w._call({"action": "parse", "format": "json", "page": title, "prop": "text",
                 "disablelimitreport": "1"})["parse"]["text"]["*"]
    h = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S)
    h = re.sub(r'data-[a-z-]+="[^"]*"|title="[^"]*"', " ", h)  # attributes are not shown text

    def shown(markup):
        return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", markup)))

    # A fill drawn inside a written one is part of it: a missing counter is
    # looked for with the drawn fills in place.
    whole = shown(h)
    out = [("broken", whole[max(0, m.start() - 45):m.end() + 35].strip()) for m in BROKEN.finditer(whole)]
    text = shown(SPAN.sub(" ", h))
    scrubbed = QUOTED.sub(" ", WRITTEN.sub(" ", text))
    for m in MARKER.finditer(scrubbed):
        out.append(("marker", scrubbed[max(0, m.start() - 45):m.end() + 35].strip()))
    for m in XPH.finditer(scrubbed):
        out.append(("X", scrubbed[max(0, m.start() - 45):m.end() + 35].strip()))
    return out


def accepted(title, kind, context, allow):
    return any(one["kind"] == kind and one["page"] in (title, "*") and one["text"] in context for one in allow)


def main():
    allow = json.loads(ALLOW.read_text(encoding="utf-8")) if ALLOW.exists() else []
    pages = sys.argv[sys.argv.index("--pages") + 1].split("|") if "--pages" in sys.argv else all_pages()
    print(len(pages), "pages", flush=True)
    found, kept = collections.defaultdict(list), collections.Counter()
    for i, title in enumerate(pages):
        try:
            for kind, context in hits(title):
                if accepted(title, kind, context, allow):
                    kept[kind] += 1
                else:
                    found[title].append((kind, context))
        except Exception as e:  # noqa: BLE001
            found[title].append(("error", str(e)[:80]))
        if i % 200 == 0:
            print(i, flush=True)
        time.sleep(0.05)
    json.dump(found, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    kinds = collections.Counter(k for v in found.values() for k, _ in v)
    print("accepted by the list:", dict(kept))
    print("pages with a hit the list does not accept:", len(found), dict(kinds))
    sys.exit(1 if found else 0)


if __name__ == "__main__":
    main()
