"""Which written sources the bot already publishes from the game.

A source the bot reads from the game and a source an editor wrote for the same
thing are the same fact twice. This says how many of the written rows are
already covered, so the transcription can leave those alone. Read-only.
"""

from __future__ import annotations

import collections
import html as H
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)


def ask(tables: str, fields: str, where: str = "", join: str = ""):
    out, at = [], 0
    while True:
        one = {"action": "cargoquery", "format": "json", "tables": tables,
               "fields": fields, "where": where, "limit": "500", "offset": str(at)}
        if join:
            one["join_on"] = join
        got = WIKI._call(one)
        rows = [r["title"] for r in got.get("cargoquery", [])]
        out += rows
        at += len(rows)
        if len(rows) < 500:
            return out


def words(said: str) -> set[str]:
    """The meaningful words of a label, for matching one against another."""
    said = H.unescape(said or "").lower()
    return {w for w in "".join(c if c.isalnum() else " " for c in said).split()
            if len(w) > 2}


# What the bot publishes, by item name.
ours: dict[str, list[str]] = collections.defaultdict(list)
for row in ask("ItemSourceData,ItemData",
               "ItemData.Name=Name,ItemSourceData.SourceName=Source,"
               "ItemSourceData.Kind=Kind",
               join="ItemSourceData.Item=ItemData.InternalName"):
    ours[H.unescape(row["Name"] or "")].append(H.unescape(row["Source"] or ""))

written = ask("ExtraSourceData", "Item,Source,Category")
print(f"{len(written)} written rows; the bot publishes sources for {len(ours)} items\n")

covered: collections.Counter[str] = collections.Counter()
examples: dict[str, list[str]] = collections.defaultdict(list)
for row in written:
    item = H.unescape(row["Item"] or "")
    said = H.unescape(row["Source"] or "")
    kind = H.unescape(row["Category"] or "") or "(no category)"
    mine = ours.get(item, [])
    hit = [one for one in mine if words(said) and words(said) <= words(one)
           or words(one) and words(one) <= words(said)
           or len(words(said) & words(one)) >= 2]
    covered[(kind, bool(hit))] += 1
    if hit and len(examples[kind]) < 3:
        examples[kind].append(f"{item}: written {said!r} ~ ours {hit[0]!r}")

kinds = sorted({k for k, _ in covered})
print(f"{'category':22} {'already ours':>13} {'not ours':>10}")
for kind in kinds:
    yes, no = covered[(kind, True)], covered[(kind, False)]
    print(f"{kind:22} {yes:>13} {no:>10}")
print(f"{'TOTAL':22} {sum(covered[(k, True)] for k in kinds):>13} "
      f"{sum(covered[(k, False)] for k in kinds):>10}")
for kind in kinds:
    if examples[kind]:
        print(f"\n  {kind} already covered, e.g.:")
        for one in examples[kind]:
            print(f"     {one}")
