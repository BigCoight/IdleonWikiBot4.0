"""Before and after for one migrated module: every call of Module:<X> on the
articles, rendered with the live module and with the local draft (through
scribunto-console, saving nothing). Every cell of the live render must reach
the draft's render, and the draft may add no error, leaked brace,
<BAD NUMBER>, 1 in INF or repeated calculator id.

    compare_module.py Dungeons [--pages N]
"""

import collections
import html
import re
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

ROOT = Path(__file__).resolve().parents[3]
module = sys.argv[1]
limit = int(sys.argv[sys.argv.index("--pages") + 1]) if "--pages" in sys.argv else 10_000
gametable = (ROOT / "wiki" / "Module_GameTable.lua").read_text(encoding="utf-8")
# The module under test reads the local Module:GameTable draft, inlined in
# place of its require, so a helper not yet published is the one it calls.
draft = (ROOT / "wiki" / f"Module_{module}.lua").read_text(encoding="utf-8").replace(
    "require('Module:GameTable')", "(function()\n" + gametable + "\nend)()")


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


def text(fragment):
    fragment = re.sub(r"<style.*?</style>|<!--.*?-->", "", fragment, flags=re.S)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", fragment)).split())


def cells(h, heads=True):
    body = re.sub(r"<style.*?</style>", "", h, flags=re.S)
    tag = "t[dh]" if heads else "td"
    return [t for t in (text(c) for c in re.findall(rf"<{tag}[^>]*>(.*?)</{tag}>", body, flags=re.S)) if t]


def scan(h):
    body = re.sub(r"<style.*?</style>", "", h, flags=re.S)
    ids = collections.Counter(re.findall(r'id="(calculator-field-[^"]+)"', h))
    return {"errors": h.count('class="error') + h.count("scribunto-error"),
            "leaks": len(re.findall(r"\{\{|\}\}", body)), "bad": h.count("BAD NUMBER"),
            "inf": h.count("1 in INF"), "calcdup": sum(1 for v in ids.values() if v > 1)}


w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))
token = w._call({"action": "query", "meta": "tokens"})["query"]["tokens"]["csrftoken"]
pages, cont = [], {}
while True:
    got = w._call({"action": "query", "list": "embeddedin", "eititle": f"Module:{module}", "eilimit": "500",
                   "einamespace": "0", **cont})
    pages += [p["title"] for p in got["query"]["embeddedin"]]
    if "continue" not in got:
        break
    cont = got["continue"]
pages = pages[:limit]
pat = re.compile(r"\{\{#invoke:\s*" + re.escape(module) + r"\s*\|([^|}]+)([^}]*)\}\}")
checked, problems = 0, []
for i in range(0, len(pages), 50):
    texts = w.read_many(pages[i:i + 50])
    for page in pages[i:i + 50]:
        for m in pat.finditer(texts.get(page) or ""):
            fn, rest = m[1].strip(), m[2]
            before = w._call({"action": "parse", "title": page, "text": m[0], "prop": "text",
                              "contentmodel": "wikitext"}, post=True)["parse"]["text"]["*"]
            args, n = {}, 0
            for part in split(rest):
                k, sep, v = part.partition("=")
                if sep and re.fullmatch(r"\s*[\w ]+\s*", k):
                    args[k.strip()] = v.strip()
                else:
                    n += 1
                    args[str(n)] = part.strip()
            q = ", ".join(f"[ {lua(k)} ] = {lua(v)}" for k, v in args.items())
            # The draft module runs as the console's own; Module:GameTable is the
            # local draft too, loaded in its place.
            question = (f"print(p[ {lua(fn)} ](mw.getCurrentFrame():newChild{{title = {lua(page)}, args = {{{q}}}}}))")
            got = w._call({"action": "scribunto-console", "title": f"Module:{module}", "content": draft,
                           "question": question, "token": token, "clear": "1"}, post=True)
            if got.get("type") != "normal":
                problems.append((page, fn, "console", got.get("message")))
                continue
            after = w._call({"action": "parse", "title": page, "text": got["print"], "prop": "text",
                             "contentmodel": "wikitext"}, post=True)["parse"]["text"]["*"]
            checked += 1
            # Each cell's text as often in the draft's render as in the live
            # one: a table's cells counted as cells, a card's as text.
            whole, after_cells = text(after), collections.Counter(cells(after))
            # Cards print no heading row: a heading cell is not looked for there.
            carded = 'class="gt-up' in after
            missing = [c for c, n in collections.Counter(cells(before, heads=not carded)).items()
                       if after_cells[c] < n and whole.count(c) < n]
            sb, sa = scan(before), scan(after)
            worse = {k: (sb[k], sa[k]) for k in sb if sa[k] > sb[k]}
            if missing or worse:
                problems.append((page, fn, f"{len(missing)} cells missing", missing[:3], worse))
print(f"Module:{module}: {len(pages)} pages, {checked} calls compared, {len(problems)} with a difference")
for one in problems[:20]:
    print(" ", one)
