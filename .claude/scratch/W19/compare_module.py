"""Before and after for one migrated module: every call of Module:<X> on the
articles, rendered with the live module and with the local draft (through
scribunto-console, saving nothing). Every cell of the live render must reach
the draft's render, and the draft may add no error, leaked brace,
<BAD NUMBER>, 1 in INF or repeated calculator id.

    compare_module.py Dungeons [--pages N] [--page-arg NAME]

--page-arg passes the article's title as NAME= where a call gives none: in
the console the current title is the module's, not the article's.
--subpage runs the console as Module:<X>/<article>, so a module reading the
title's last segment (ItemLookup) reads the article's name.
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
page_arg = sys.argv[sys.argv.index("--page-arg") + 1] if "--page-arg" in sys.argv else None
limit = int(sys.argv[sys.argv.index("--pages") + 1]) if "--pages" in sys.argv else 10_000
gametable = (ROOT / "wiki" / "Module_GameTable.lua").read_text(encoding="utf-8")
# The module under test reads the local Module:GameTable draft, inlined in
# place of its require, so a helper not yet published is the one it calls.
draft = (ROOT / "wiki" / f"Module_{module}.lua").read_text(encoding="utf-8").replace(
    "require('Module:GameTable')", "(function()\n" + gametable + "\nend)()")


def lua(text):
    # Level 1 at least: Lua 5.1 refuses [[ inside a [[...]] string.
    level = 1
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
    # A console render carries its own parser's strip markers, which the second
    # parse cannot resolve; on a page they resolve in the one parse.
    fragment = re.sub(r"\?'\"`UNIQ--[\w-]+-QINU`\"'\?", "", fragment)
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
def embedded(title, namespace):
    out, cont = [], {}
    while True:
        got = w._call({"action": "query", "list": "embeddedin", "eititle": title, "eilimit": "500",
                       "einamespace": namespace, **cont})
        out += [p["title"] for p in got["query"]["embeddedin"]]
        if "continue" not in got:
            return out
        cont = got["continue"]


def read_all(titles):
    texts = {}
    for at in range(0, len(titles), 50):
        texts.update(w.read_many(titles[at:at + 50]))
    return texts


def fill(text, args):
    """A template's text with its {{{params}}} filled from one call's args."""
    def one(m):
        name, _, default = m[1].partition("|")
        return args.get(name.strip(), default)
    previous = None
    while previous != text:
        previous, text = text, re.sub(r"\{\{\{([^{}]*)\}\}\}", one, text)
    return text


pat = re.compile(r"\{\{#invoke:\s*" + re.escape(module) + r"\s*\|([^|}]+)([^}]*)\}\}")
pages = embedded(f"Module:{module}", "0")[:limit]
texts = read_all(pages)
# The calls: each article's own, and each a template makes for the articles
# calling it, its parameters filled from the article's call.
calls = [(page, m[0]) for page in pages for m in pat.finditer(texts.get(page) or "")]
# A template's own page does not list the module it invokes inside
# <includeonly>; a source search finds it.
found = w._call({"action": "query", "list": "search", "srsearch": f'insource:"#invoke:{module}"',
                 "srnamespace": "10", "srlimit": "100", "srwhat": "text"})["query"]["search"]
for template in [one["title"] for one in found]:
    body = w.read(template) or ""
    body = re.sub(r"<noinclude>.*?</noinclude>", "", body, flags=re.S)
    if not re.search(r"\{\{#invoke:\s*" + re.escape(module) + r"\s*\|", body):
        continue
    name = template.split(":", 1)[1]
    head = "[" + name[0].upper() + name[0].lower() + "]" + re.escape(name[1:]).replace(r"\ ", "[ _]")
    call_pat = re.compile(r"\{\{\s*" + head + r"\s*(\|[^{}]*)?\}\}")
    for page in pages:
        for m in call_pat.finditer(texts.get(page) or ""):
            args, n = {}, 0
            for part in split((m[1] or "")[1:]):
                k, sep, v = part.partition("=")
                if sep and re.fullmatch(r"\s*[\w ]+\s*", k):
                    args[k.strip()] = v.strip()
                else:
                    n += 1
                    args[str(n)] = part.strip()
            # The template's text with this call's parameters filled; each
            # call in it read to its balancing braces.
            filled = fill(body, args)
            for found in re.finditer(r"\{\{#invoke:\s*" + re.escape(module) + r"\s*\|", filled):
                depth, at = 0, found.start()
                while at < len(filled):
                    if filled.startswith("{{", at):
                        depth, at = depth + 1, at + 2
                    elif filled.startswith("}}", at):
                        depth, at = depth - 1, at + 2
                        if depth == 0:
                            break
                    else:
                        at += 1
                calls.append((page, filled[found.start():at]))
checked, problems = 0, []
for page, call in calls:
    # The call split at its top-level pipes: the function, then its arguments.
    inner = call[2:-2] if call.startswith("{{") and call.endswith("}}") else ""
    parts = split(inner) if inner else []
    if len(parts) < 2:
        problems.append((page, call[:60], "a call the check cannot read"))
        continue
    for _ in [None]:
        if True:
            fn, rest = parts[1].strip(), "".join("|" + one for one in parts[2:])
            before = w._call({"action": "parse", "title": page, "text": call, "prop": "text",
                              "contentmodel": "wikitext"}, post=True)["parse"]["text"]["*"]
            args, n = {}, 0
            for part in split(rest):
                k, sep, v = part.partition("=")
                if sep and re.fullmatch(r"\s*[\w ]+\s*", k):
                    args[k.strip()] = v.strip()
                else:
                    n += 1
                    args[str(n)] = part.strip()
            if page_arg and page_arg not in args:
                args[page_arg] = page
            q = ", ".join(f"[ {lua(k)} ] = {lua(v)}" for k, v in args.items())
            # The draft module runs as the console's own; Module:GameTable is the
            # local draft too, loaded in its place.
            question = (f"print(p[ {lua(fn)} ](mw.getCurrentFrame():newChild{{title = {lua(page)}, args = {{{q}}}}}))")
            got = w._call({"action": "scribunto-console", "title": f"Module:{module}/{page}" if "--subpage" in sys.argv else f"Module:{module}", "content": draft,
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
            # Cards print no heading row, and no chip for a field with no data
            # (a dash): neither is looked for there.
            carded = 'class="gt-up' in after
            missing = [c for c, n in collections.Counter(cells(before, heads=not carded)).items()
                       if after_cells[c] < n and whole.count(c) < n and not (carded and c in ('—', '-'))
                       # maths markup's characters spaced differently by the layout
                       and whole.replace(' ', '').count(c.replace(' ', '')) < n]
            sb, sa = scan(before), scan(after)
            worse = {k: (sb[k], sa[k]) for k in sb if sa[k] > sb[k]}
            if missing or worse:
                problems.append((page, fn, f"{len(missing)} cells missing", missing[:3], worse))
print(collections.Counter(p[1] for p in problems)); print(f"Module:{module}: {len(pages)} pages, {checked} calls compared, {len(problems)} with a difference")
for one in problems[:20]:
    print(" ", one)
