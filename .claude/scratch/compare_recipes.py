"""Our recipe steps against every hand-written recipe. Read-only.

Compared as data rather than as rendering: this mirrors what the module does to
`ItemRecipeSteps` and asks whether the rows agree with the ones an editor typed.
The Lua itself is checked separately, on a sample, through TemplateSandbox.
"""

from __future__ import annotations

import collections
import html as html_module
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402

WIKI = Wiki(DEFAULT_API)


def pull(tables: str, fields: str, **kw: str) -> list[dict[str, str]]:
    rows, at = [], 0
    while True:
        got = WIKI._call({
            "action": "cargoquery", "format": "json", "tables": tables,
            "fields": fields, "limit": "500", "offset": str(at), **kw,
        }).get("cargoquery", [])
        if not got:
            break
        rows += [one["title"] for one in got]
        at += len(got)
    return rows


def tidy(number: str) -> str:
    got = float(number)
    return str(int(got)) if got.is_integer() else f"{got:g}"


names = {one["InternalName"]: html_module.unescape(one["Name"])
         for one in pull("ItemData", "InternalName,Name")}
steps = collections.defaultdict(list)
for one in pull("ItemRecipeSteps", "Recipe,Ordering,Indent,Item,Quantity",
                **{"order by": "Recipe,Ordering"}):
    steps[one["Recipe"]].append(one)


def leaves(rows: list[dict[str, str]]) -> list[tuple[str, str]]:
    """Leaves summed per item, shallowest first -- the module's own rule."""
    sum_by: dict[str, float] = {}
    depth: dict[str, int] = {}
    place: dict[str, int] = {}
    order: list[str] = []
    for at, one in enumerate(rows):
        after = rows[at + 1] if at + 1 < len(rows) else None
        deeper = after is not None and int(after["Indent"]) > int(one["Indent"])
        if not deeper:
            name = names[one["Item"]]
            indent = int(one["Indent"])
            if name not in sum_by:
                sum_by[name] = 0.0
                order.append(name)
            if name not in depth or indent < depth[name]:
                depth[name] = indent
                place[name] = at
            sum_by[name] += float(one["Quantity"])
    order.sort(key=lambda one: (depth[one], place[one]))
    return [(one, tidy(str(sum_by[one]))) for one in order]


def calls(text: str, template: str) -> list[tuple[str, str]]:
    out = []
    for call in re.findall(r"\{\{" + template + r"\|([^}]*)\}\}", text, re.I):
        parts = [one.strip() for one in call.split("|")]
        if template.lower() == "detrecipe" and len(parts) >= 3:
            out.append((parts[1], parts[2]))
        elif template.lower() == "detrecipe/totals" and len(parts) >= 2:
            out.append((parts[0], parts[1]))
    return out


verdict: collections.Counter[str] = collections.Counter()
examples: list[str] = []
for internal, rows in sorted(steps.items()):
    title = names.get(internal)
    if not title:
        verdict["step list has no item name"] += 1
        continue
    try:
        live = WIKI.read(title)
    except WikiError:
        live = None
    if live is None:
        verdict["no page on the wiki"] += 1
        continue
    theirs = calls(live, "detrecipe")
    their_totals = calls(live, "detrecipe/totals")
    if not theirs:
        verdict["page has no recipe table"] += 1
        continue
    deepest = max(int(one["Indent"]) for one in rows)
    ours = [(names[one["Item"]], tidy(one["Quantity"])) for one in rows]
    kind = "flat" if deepest == 0 else "nested"
    if ours == theirs:
        verdict[f"{kind}: recipe rows identical"] += 1
    else:
        verdict[f"{kind}: recipe rows differ"] += 1
        if len(examples) < 5:
            examples.append(f"--- {title} ({internal}, depth {deepest})\n"
                            f"    live : {theirs}\n    ours : {ours}")
    if leaves(rows) == their_totals:
        verdict[f"{kind}: totals identical"] += 1
    else:
        verdict[f"{kind}: totals differ"] += 1
        ours_t, theirs_t = leaves(rows), their_totals
        same = dict(ours_t) == dict(theirs_t)
        print(f"~~~ {title} ({internal}, depth {deepest}) "
              f"{'same items+amounts, order only' if same else 'REAL DIFFERENCE'}")
        if not same:
            only_ours = [one for one in ours_t if one not in theirs_t]
            only_theirs = [one for one in theirs_t if one not in ours_t]
            print(f"    only ours   : {only_ours}")
            print(f"    only theirs : {only_theirs}")

for one in examples:
    print(one)
print()
for what, count in sorted(verdict.items()):
    print(f"  {what:34} {count}")
