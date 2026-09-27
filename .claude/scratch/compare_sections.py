"""Every kind-specific section against the hand-written call. Read-only.

Compared as parameters rather than as rendering: the module builds a template
call and so does an editor, and the question is whether the arguments agree.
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

STAMP = [("stype", "EffectCode"), ("ftype", "ScalingFunc"), ("x1", "ScalingX1"),
         ("x2", "ScalingX2"), ("i4", "UpgradeInterval"),
         ("i6", "MaterialCostBase"), ("i7", "MaterialCostGrowth"),
         ("i8", "CoinCostBase"), ("i9", "CoinCostGrowth"),
         ("i10", "OverlevelSkill"), ("i11", "UpgradeText"),
         ("i12", "MaterialTextOffset")]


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


def tidy(value: str | None) -> str:
    got = (value or "").strip()
    try:
        number = float(got)
    except ValueError:
        return html_module.unescape(got)
    return str(int(number)) if number.is_integer() else f"{number:g}"


names = {one["InternalName"]: html_module.unescape(one["Name"])
         for one in pull("ItemData", "InternalName,Name")}


def call_args(text: str, template: str) -> dict[str, str] | None:
    """The named arguments of the first `{{template|...}}` call on a page."""
    found = re.search(r"\{\{" + template + r"\s*\|(.*?)\}\}", text, re.I | re.S)
    if found is None:
        return None
    out: dict[str, str] = {}
    for at, part in enumerate(found.group(1).split("|")):
        key, sep, value = part.partition("=")
        out[key.strip() if sep else str(at)] = value.strip() if sep else part.strip()
    return out


verdict: collections.Counter[str] = collections.Counter()
shown = 0

# ---- stamps -------------------------------------------------------------
for row in pull("StampData", "Item,MaterialItem," + ",".join(b for _, b in STAMP)):
    title = names.get(row["Item"])
    if not title:
        verdict["stamp: no name"] += 1
        continue
    try:
        live = WIKI.read(title)
    except WikiError:
        live = None
    theirs = call_args(live or "", "stampdata")
    if theirs is None:
        verdict["stamp: page has no stampdata"] += 1
        continue
    ours = {key: tidy(row[column]) for key, column in STAMP}
    ours["material"] = names.get(row["MaterialItem"] or "", row["MaterialItem"] or "")
    theirs = {key: tidy(value) for key, value in theirs.items() if key != "0"}
    if ours == theirs:
        verdict["stamp: identical"] += 1
    else:
        verdict["stamp: differs"] += 1
        if shown < 4:
            shown += 1
            bad = {key for key in set(ours) | set(theirs)
                   if ours.get(key) != theirs.get(key)}
            print(f"--- {title}: {[(k, theirs.get(k), ours.get(k)) for k in sorted(bad)]}")

# ---- statues, golden foods ----------------------------------------------
for table, template, columns in (
    ("StatueData", "Statuedata", ("BonusPerLevel", "Effect")),
    ("GoldenFoods", "Gfoodbonus", ("Amount", "Effect")),
):
    for row in pull(table, "Item," + ",".join(columns)):
        title = names.get(row["Item"])
        if not title:
            verdict[f"{table}: no name"] += 1
            continue
        try:
            live = WIKI.read(title)
        except WikiError:
            live = None
        theirs = call_args(live or "", template)
        if theirs is None:
            verdict[f"{table}: page has no call"] += 1
            continue
        ours = {"0": tidy(row[columns[0]]), "1": tidy(row[columns[1]])}
        theirs = {key: tidy(value) for key, value in theirs.items()}
        if ours == theirs:
            verdict[f"{table}: identical"] += 1
        else:
            verdict[f"{table}: differs"] += 1
            if shown < 8:
                shown += 1
                print(f"--- {title}: live {theirs} | ours {ours}")

for what, count in sorted(verdict.items()):
    print(f"  {what:34} {count}")
