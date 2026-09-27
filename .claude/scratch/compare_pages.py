"""Our generated blocks against the live article, structure by structure.

Read-only. Ours is rendered at the article's own title, so `{{PAGENAME}}` and
the item lookup resolve exactly as they would on the page itself; nothing is
saved and the article is only read.

Compared as drawn rows rather than as wikitext: the question is what a reader
would see change.
"""

from __future__ import annotations

import collections
import html as html_module
import json
import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402

WIKI = Wiki(DEFAULT_API)
OURS = "{{ItemSources}}\n{{ItemRecipe}}\n{{ItemSections}}\n{{ItemUsedIn}}"


def flat(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text)
    text = html_module.unescape(html_module.unescape(text))
    text = re.sub(r"\s+", " ", text).replace("\xa0", " ").strip()
    # `∞` is this project's spelling of the hand-written `Lots`. Comparing the
    # two as different would drown every real difference in a rename.
    return text.replace("∞", "Lots")


def tables(page: str, caption: str) -> list[list[str]]:
    """Rows of every table whose caption matches, as flattened cell lists."""
    out = []
    for table in re.findall(r"<table.*?</table>", page, re.S):
        cap = re.search(r"<caption[^>]*>(.*?)</caption>", table, re.S)
        if caption and not (cap and caption.lower() in flat(cap.group(1)).lower()):
            continue
        rows = []
        for row in re.findall(r"<tr.*?</tr>", table, re.S):
            cells = [flat(c) for c in re.findall(r"<t[dh].*?</t[dh]>", row, re.S)]
            cells = [c for c in cells if c]
            if cells:
                rows.append(" | ".join(cells))
        if rows:
            out.append(rows)
    return out


def recipe_rows(page: str) -> list[str]:
    """The two tables of the recipe tabber, and no more.

    **Only the first two.** The block is a `<div>` and matching to the next
    heading runs past it wherever nothing follows -- on our render that swallows
    the sections and the used-in table, and every recipe reads as longer than
    the article's. That is what made 34 of them look different.
    """
    at = page.find('<div class="detrecipe"')
    if at < 0:
        return []
    out = []
    for table in re.findall(r"<table.*?</table>", page[at:], re.S)[:2]:
        for row in re.findall(r"<tr.*?</tr>", table, re.S):
            cells = [flat(c) for c in re.findall(r"<td.*?</td>", row, re.S)]
            if any(cells):
                out.append(" | ".join(cells))
    return out


def sources_shown(page: str) -> set[str]:
    """Every page the Source row of the infobox links to."""
    got = re.search(r'data-source="Sources".*?</div>', page, re.S)
    if not got:
        return set()
    return {one for one in re.findall(r'title="([^"]+)"', got.group(0))}


picks = json.loads(pathlib.Path(".claude/scratch/type_pages.json").read_text(encoding="utf-8"))
verdict: collections.Counter[str] = collections.Counter()
examples: dict[str, list[str]] = collections.defaultdict(list)


def note(what: str, detail: str) -> None:
    verdict[what] += 1
    if len(examples[what]) < 4:
        examples[what].append(detail)


for at, one in enumerate(picks, start=1):
    title = one["name"]
    if not one["live"]:
        verdict["no article to compare"] += 1
        continue
    try:
        live = WIKI._call({"action": "parse", "format": "json", "page": title,
                           "prop": "text"})["parse"]["text"]["*"]
    except WikiError:
        verdict["article would not parse"] += 1
        continue
    ours = WIKI._call({"action": "parse", "format": "json", "title": title,
                       "text": OURS, "contentmodel": "wikitext", "prop": "text"},
                      post=True)["parse"]["text"]["*"]
    if "scribunto-error" in ours:
        note("our block errors", title)
        continue

    mine = tables(ours, "Detailed Drop Details")
    theirs = tables(live, "Detailed Drop Details")
    m = mine[0][1:] if mine else []
    t = theirs[0][1:] if theirs else []
    if m == t:
        verdict["drop table identical"] += 1 if (m or t) else 0
    elif not t and m:
        note("drop table: only we have one", f"{title}: {len(m)} rows")
    elif t and not m:
        note("drop table: only they have one", f"{title}: {len(t)} rows")
    else:
        only_mine = [r for r in m if r not in t]
        only_theirs = [r for r in t if r not in m]
        unnamed = [r for r in only_mine if r.startswith("—")]
        named = [r for r in only_mine if not r.startswith("—")]
        if named or only_theirs:
            note("drop table differs",
                 f"{title}: ours only {named[:2]} | theirs only {only_theirs[:2]}")
        if unnamed and not named and not only_theirs:
            note("drop table: ours adds rows whose source it cannot name",
                 f"{title}: {len(unnamed)} row(s)")

    m, t = recipe_rows(ours), recipe_rows(live)
    if m == t:
        verdict["recipe identical"] += 1 if (m or t) else 0
    elif not t and m:
        note("recipe: only we have one", f"{title}: {len(m)} rows")
    elif t and not m:
        note("recipe: only they have one", f"{title}: {len(t)} rows")
    else:
        note("recipe differs", f"{title}: ours {len(m)} rows, theirs {len(t)}")

    mine = tables(ours, "is used in")
    theirs = tables(live, "is used in")
    m = sorted(mine[0][1:]) if mine else []
    t = sorted(theirs[0][1:]) if theirs else []
    if m == t:
        verdict["used-in identical"] += 1 if (m or t) else 0
    elif not t and m:
        note("used-in: only we have one", f"{title}: {len(m)} rows")
    elif t and not m:
        note("used-in: only they have one", f"{title}: {len(t)} rows")
    else:
        only_mine = [r for r in m if r not in t]
        only_theirs = [r for r in t if r not in m]
        note("used-in differs",
             f"{title}: +{len(only_mine)} -{len(only_theirs)} "
             f"| ours {only_mine[:1]} theirs {only_theirs[:1]}")

    if at % 40 == 0:
        print(f"  ...{at}/{len(picks)}")

print()
for what, count in verdict.most_common():
    print(f"  {what:34} {count}")
print()
for what in sorted(examples):
    print(f"--- {what}")
    for one in examples[what]:
        print(f"      {one[:180]}")
