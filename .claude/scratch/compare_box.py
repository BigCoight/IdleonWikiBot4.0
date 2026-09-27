"""The new box against the one on the article. Read-only, nothing saved."""

from __future__ import annotations

import collections
import html as H
import json
import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402

WIKI = Wiki(DEFAULT_API)


def box(page: str) -> list[str]:
    """Every label/value pair the infobox draws, plus its title and tabs."""
    got = re.search(r"<aside[^>]*portable-infobox.*?</aside>", page, re.S)
    if not got:
        return []
    inside = got.group(0)
    out = []
    title = re.search(r'class="[^"]*pi-title"[^>]*>(.*?)</h2>', inside, re.S)
    if title:
        out.append("TITLE: " + re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", title.group(1))).strip())
    for tab in re.findall(r'class="pi-tab-link[^"]*"[^>]*>([^<]*)<', inside):
        out.append("TAB: " + tab)
    for block in re.findall(r'<div class="pi-item pi-data.*?</div>\s*</div>', inside, re.S):
        label = re.search(r'class="pi-data-label[^"]*"[^>]*>(.*?)</h3>', block, re.S)
        value = re.search(r'class="pi-data-value[^"]*"[^>]*>(.*?)</div>', block, re.S)
        def flat(x):
            return re.sub(r"\s+", " ", H.unescape(H.unescape(re.sub(r"<[^>]+>", " ", x)))).strip()
        out.append(f"{flat(label.group(1)) if label else '?'}: {flat(value.group(1)) if value else ''}")
    return out


picks = json.loads(pathlib.Path(".claude/scratch/type_pages.json").read_text(encoding="utf-8"))
verdict: collections.Counter[str] = collections.Counter()
examples: dict[str, list[str]] = collections.defaultdict(list)
for at, one in enumerate(picks, start=1):
    if not one["live"]:
        verdict["skipped: article has no {{InfoItem}}"] += 1
        continue
    title = one["name"]
    try:
        live = WIKI._call({"action": "parse", "format": "json", "page": title,
                           "prop": "text"})["parse"]["text"]["*"]
    except WikiError:
        continue
    ours = WIKI._call({"action": "parse", "format": "json", "title": title,
                       "text": "{{ItemInfobox}}", "contentmodel": "wikitext",
                       "prop": "text"}, post=True)["parse"]["text"]["*"]
    m, t = box(ours), box(live)
    # The Source row is the one we changed on purpose; compare the rest apart
    # from it so a deliberate change does not hide an accidental one.
    def slabless(rows):
        return [re.sub(r"^TITLE: \d+ ", "TITLE: ", r) for r in rows]
    if [r for r in m if r.startswith("TITLE")] != [r for r in t if r.startswith("TITLE")]:
        if slabless(m) != slabless(t):
            pass
        verdict["slab number differs (ours is the game's order)"] += 1
    m, t = slabless(m), slabless(t)
    m_src = [r for r in m if r.startswith("Source:")]
    t_src = [r for r in t if r.startswith("Source:")]
    m = [r for r in m if not r.startswith("Source:")]
    t = [r for r in t if not r.startswith("Source:")]
    if m_src != t_src:
        verdict["Source row differs (deliberate)"] += 1
    if not m:
        verdict["ours drew no box"] += 1
        continue
    if m == t:
        verdict["identical"] += 1
    else:
        only_m = [r for r in m if r not in t]
        only_t = [r for r in t if r not in m]
        key = "differs"
        verdict[key] += 1
        if len(examples[key]) < 10:
            examples[key].append(f"{title}: ours {only_m[:2]} | theirs {only_t[:2]}")
    if at % 50 == 0:
        print(f"  ...{at}/{len(picks)}")

print()
for what, count in verdict.most_common():
    print(f"  {what:36} {count}")
for what, rows in examples.items():
    print(f"\n--- {what}")
    for one in rows:
        print(f"    {one[:190]}")
