"""Read-only: sort every hub-page Sources/datarow call for retiring the template.

Reads, beside this file: the data page (`ItemSource-data.json`), the item list
(`items_live.json`) and the hub pages to read (`datarow.json`); writes
`hub_audit2.csv`, which `retire_datarow.py` takes.

READ     a read row of the call's route names the same source (a named box,
         pack, talent or sign by its name; an edition alone only when the call
         names no box of its own)
WRONG    a whole source the game reads (a card pack, an obol stack) that the
         call names and that never gives the item
WRITTEN  the item's own page already holds the note (WrittenSourceData)
MOVE     none of these: the note moves to the item's page before the call goes
NOITEM   the call names no item
"""
import collections
import csv
import html
import json
import re
import sys
from pathlib import Path

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

S = Path(__file__).parent
sys.path.insert(0, str(S))
rows = json.loads((S / "ItemSource-data.json").read_text(encoding="utf-8"))["sources"]
#: An item's name, lowercased, to every item carrying it: names repeat.
items = collections.defaultdict(list)
for i in json.loads((S / "items_live.json").read_text(encoding="utf-8")):
    items[html.unescape(i["Name"]).lower()].append(i["InternalName"])
pages = [p for p in json.loads((S / "datarow.json").read_text(encoding="utf-8"))["calls"]
         if not p.startswith("User:")]
read = collections.defaultdict(list)
for r in rows:
    read[r["item"]].append(r)

GENERIC = {"event", "events", "giftmas", "summer", "break", "anniversary", "valentslimes",
           "valenslimes", "day", "easter", "falloween", "spring", "splendor", "ios", "release",
           "idle", "skilling", "crossover", "the", "and", "3rd", "4th", "5th", "2020", "2021",
           "2022", "2023", "2024", "2025", "2026", "boxes", "box", "steam", "launch"}
YEARS = re.compile(r"20\d\d")


def words(text):
    text = html.unescape(html.unescape(text or "")).lower().replace("'", "").replace("’", "")
    return {w for w in re.findall(r"[a-z0-9]+", text) if len(w) > 2}


ORDINAL_YEARS = (("3rd anniversary", "anniversary 2024"), ("4th anniversary", "anniversary 2025"),
                 ("5th anniversary", "anniversary 2026"))


def editions(text):
    """The text as an edition reads: a page path's slashes as spaces, an
    ordinal anniversary as its year."""
    text = html.unescape(html.unescape(text or "")).replace("/", " ").replace("{{!}}", " ")
    low = text.lower()
    for nth, year in ORDINAL_YEARS:
        if nth in low:
            low += " " + year
    return " ".join(low.split())


def calls(text):
    """Every Sources/datarow call: its span and named parameters."""
    out = []
    for m in re.finditer(r"\{\{\s*[Ss]ources/datarow", text):
        depth, at = 0, m.start()
        while at < len(text):
            if text.startswith("{{", at):
                depth += 1
                at += 2
                continue
            if text.startswith("}}", at):
                depth -= 1
                at += 2
                if depth == 0:
                    break
                continue
            at += 1
        body = text[m.start() + 2: at - 2]
        parts, d, start = [], 0, 0
        i = 0
        while i < len(body):
            two = body[i:i + 2]
            if two in ("{{", "[["):
                d += 1
                i += 2
                continue
            if two in ("}}", "]]"):
                d -= 1
                i += 2
                continue
            if body[i] == "|" and d == 0:
                parts.append(body[start:i])
                start = i + 1
            i += 1
        parts.append(body[start:])
        params = {}
        for part in parts[1:]:
            key, _, value = part.partition("=")
            params[key.strip().title() if key.strip().lower() in ("item", "source", "link", "category") else key.strip()] = value.strip()
        out.append((m.start(), at, params))
    return out


KINDS = [
    ("loot dice", {"Dungeon"}), ("worship", {"Worship"}), ("island", {"IslandExpedition"}),
    ("journeyman", {"Talent"}), ("special talent", {"Talent"}), ("star sign", {"StarSign"}),
    ("random event", {"RandomEvent"}), ("hyper obol", {"ItemUse"}), ("gold food coupon", {"ItemUse"}),
    ("card pack", {"CardPack"}), ("obol stack", {"ItemUse"}), ("obol", {"ObolCombining"}),
    ("gem shop", {"GemShop", "Bundle", "LimitedSpecial"}),
    ("events", {"EventBox", "EventMinigame", "LimitedSpecial", "Crossover"}),
    ("level up gift", {"Bubble"}), ("alchemy", {"LiquidShop", "Bubble"}), ("arcade", {"Arcade"}),
    ("dungeon", {"Dungeon", "FlurboShop"}), ("trapping", {"Trapping"}),
    ("smithing", {"AnvilProduce", "Recipe"}), ("guild", {"ItemUse"}), ("giant monster", {"Drop"}),
    ("forging", {"Forge"}), ("mining", {"Mining"}), ("choppin", {"Choppin"}), ("catching", {"Catching"}),
    ("killroy", {"SkullShop"}), ("weekly", {"WeeklyShop"}), ("crossover", {"Crossover"}),
]
#: A hub call's item name as the game spells it: the hubs' misspellings, and a
#: Gem Shop offer's title where the call names the offer rather than the item.
TYPOS = {
    "Baller Nametag": "Balling Nametag", "Blueberry Icecream": "Blubbery Icecream",
    "Diamon Horns": "Diamond Horns", "Elemental Sorcerer Hat": "Ele Sorcerer Pointed Hat",
    "Eye Owe Ess Keychain": "Eye Owe Ess Chain", "Ghost Card": "Ghost (Event) Card",
    "Giftmas Blobuylte Card": "Giftmas Blobulyte Card", "Golden Kebab": "Golden Kebabs",
    "Golden Nomwhich": "Golden Nomwich", "Golden of Obol Cards": "Golden Obol of Cards",
    "Pardoned Turkey Hat": "Pardoned Turkey",
}
#: Kinds a call must name: one item has several packs, boxes, talents or signs.
NAMED = {"CardPack", "ItemUse", "EventBox", "Talent", "StarSign", "Bubble"}
COMPLETE = sorted({r["name"] for r in rows if r["kind"] == "CardPack" or (
    r["kind"] == "ItemUse" and r.get("origin") == "ObolStackRepo")}, key=len, reverse=True)

w = Wiki(DEFAULT_API)
written = collections.defaultdict(list)
off = 0
while True:
    got = w._call({"action": "cargoquery", "tables": "WrittenSourceData",
                   "fields": "Item,Source,Link,SpecialText,Category", "limit": "500",
                   "offset": str(off)})["cargoquery"]
    for x in got:
        written[html.unescape(x["title"]["Item"]).lower()].append(x["title"])
    off += 500
    if len(got) < 500:
        break


def same_note(a, b):
    """Two labels for one source: the specific words of one hold the other's,
    or, naming no box, they share an edition year."""
    # `Only` qualifies a source and names none: "iOS Only" is not "Retired Pack/iOS Only".
    wa, wb = words(a) - GENERIC - {"only"}, words(b) - GENERIC - {"only"}
    if wa and wb:
        return wa <= wb or wb <= wa
    if not wa and not wb:
        return bool(set(YEARS.findall(editions(a))) & set(YEARS.findall(editions(b)))) or words(a) == words(b)
    return False


out_rows, counts = [], collections.Counter()
for page in pages:
    text = w.read(page) or ""
    for start, end, one in calls(text):
        name = html.unescape(one.get("Item", ""))
        name = TYPOS.get(name, name)
        source = one.get("Source") or page
        link = one.get("Link") or page
        shown = link.split("|")[-1]
        label = " ".join(x for x in (source, one.get("SpecialText", ""), shown) if x)
        ids = items.get(name.lower(), [])
        it = ids[0] if ids else None
        group, matched = "", ""
        if not it:
            group = "NOITEM"
        else:
            kinds = next((k for key, k in KINDS if key in (label + " " + page).lower()), set())
            specific = words(shown) - GENERIC
            box_words = words(shown) if specific else words(label + " " + page)
            for r in [r for i in ids for r in read.get(i, [])]:
                if r["kind"] not in kinds:
                    continue
                rn = words(r.get("name") or "")
                if r["kind"] in NAMED:
                    by_name = bool(rn) and rn <= box_words
                    by_edition = (r["kind"] == "EventBox" and not (words(label) - GENERIC)
                                  and any(e and e.lower() in editions(label + " " + page)
                                          for e in (r.get("when") or "").split(", ")))
                    # The game names no edition for the Spring Baggie; its
                    # description calls it the Spring Event's box.
                    by_edition = by_edition or (r.get("name") == "Spring Baggie" and not r.get("when")
                                                and not (words(label) - GENERIC) and "spring" in label.lower())
                    if not (by_name or by_edition):
                        continue
                group, matched = "READ", f"{r['kind']}: {r.get('name') or ''}"
                break
            if not group:
                wrong = next((n for n in COMPLETE if words(n) and words(n) <= words(label + " " + page)), "")
                if wrong:
                    group, matched = "WRONG", f"{wrong} never gives it"
            if not group:
                hit = next((x for x in written.get(name, []) + written.get(name.lower(), [])
                            # Cargo spells an empty optional `None`.
                            if same_note(" ".join(v for v in (x["Source"], x["SpecialText"], (x["Link"] or "").replace("|", " "))
                                                  if v and v != "None"), label)), None)
                if hit:
                    group, matched = "WRITTEN", f"{hit['Source']} | {hit['Link']}"
                else:
                    group = "MOVE"
        counts[group] += 1
        out_rows.append([page, name, label, json.dumps(one, ensure_ascii=False), group, matched])

with (S / "hub_audit2.csv").open("w", newline="", encoding="utf-8") as h:
    cw = csv.writer(h)
    cw.writerow(["page", "item", "label", "params", "group", "matched"])
    cw.writerows(out_rows)
print(dict(counts))
by_page = collections.defaultdict(collections.Counter)
for r in out_rows:
    by_page[r[0]][r[4]] += 1
for page, c in sorted(by_page.items(), key=lambda kv: -sum(kv[1].values())):
    print(f"{sum(c.values()):4} {page:40} {dict(c)}")
