"""Take the Sources/datarow calls off the hub pages, moving what no route reads.

Reads the hub audit (`hub_audit2.csv`, its path the first argument). A call goes
when the game reads its source (READ), proves it wrong (WRONG), or the item's
own page already holds it (WRITTEN). A MOVE call is first written onto the
item's page as an `{{ItemWrittenSourceStore}}` call with a Category, then
taken off the hub. Kept: a call naming no item, and a call for an item whose
page still draws its Source line from Module:SourcesQuery.

    python retire_datarow.py hub_audit2.csv           dry run; diffs under removals/
    python retire_datarow.py hub_audit2.csv --go

A page is refused when a planned call is not found as often as planned, or its
revision moves before the save.
"""

from __future__ import annotations

import collections
import csv
import difflib
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[3]))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

OUT = HERE.parent / "removals"
HUB_SUMMARY = "Item sources: rows the game's data gives, or that the item's own page holds, removed"
ITEM_SUMMARY = "Item sources: the note about this item moved here from its hub page"
GOES = {"READ", "WRONG", "WRITTEN", "MOVE"}

#: The Type a note is drawn under, by the page it links: the kind's own label
#: where the bot has one, else what the page is.
BY_PAGE = {
    "Gem Shop": "Gem Shop", "Island Expeditions": "Island Expedition", "Forging": "Forge",
    "Arcade": "Minigame Reward", "Fishing Minigame": "Minigame Reward", "Star Signs": "Star Sign",
    "Special Talents": "Talent", "Journeyman": "Talent", "Gold Food Coupon": "Item use",
    "Guild Giftbox": "Item use", "Dungeon Loot Dice": "Dungeon", "Character Creation": "Character Creation",
    "Gaming": "Gaming", "Secrets": "Secret", "Weekly Battles": "Weekly Battle",
    "Twitch Prizes": "Twitch Prize", "Killroy's Slaughterhouse": "Killroy", "Divinity": "Divinity",
    "Butterfly Bar": "Butterfly Bar", "TP Pete": "NPC", "Krunk": "NPC", "Tiki Chief": "NPC",
    "Bandit Bob": "NPC", "Mr Pigibank": "NPC", "Choco Box": "Event", "Giftmas Box": "Event",
    "2021 Giftmas Box": "Event",
}


def category(source: str, link: str, special: str) -> str:
    """The Category for a note that has none."""
    text = html.unescape(html.unescape(f"{source} {link} {special}")).lower()
    page = html.unescape(html.unescape(link)).replace("{{!}}", "|").split("|")[0].split("#")[0].strip()
    if "retired" in text:
        return "Retired"
    if "limited" in text:
        return "Limited"
    if "dungeon" in text or "igloo" in text:
        return "Dungeon"
    if page.startswith("Events") or " event" in f" {text}":
        return "Event"
    if "skull shop" in text:
        return "Skull Shop"
    return BY_PAGE.get(page, page)


def calls(text: str) -> list[tuple[int, int, dict[str, str]]]:
    """Every Sources/datarow call: its span and named parameters, keys as written."""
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
        parts, d, start, i = [], 0, 0, 0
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
            key = key.strip()
            params[key.title() if key.lower() in ("item", "source", "link", "category") else key] = value.strip()
        out.append((m.start(), at, params))
    return out


def cut(text: str, spans: list[tuple[int, int]]) -> str:
    """The text without the spans; a span alone on its line takes the line."""
    for start, end in sorted(spans, reverse=True):
        line_start = text.rfind("\n", 0, start) + 1
        line_end = text.find("\n", end)
        line_end = len(text) if line_end < 0 else line_end
        if text[line_start:start].strip() == "" and text[end:line_end].strip() == "":
            text = text[:line_start] + text[line_end + 1:]
        else:
            text = text[:start] + text[end:]
    return text


def note(item: str, hub: str, params: dict[str, str]) -> str:
    """The item-page call carrying a hub call's source."""
    source = params.get("Source") or hub
    link = params.get("Link") or hub
    special = params.get("SpecialText", "")
    parts = [f"Item={item}", f"Source={source}", f"Link={link}"]
    if special:
        parts.append(f"SpecialText={special}")
    parts.append(f"Category={params.get('Category') or category(source, link, special)}")
    if params.get("EventRules"):
        parts.append(f"EventRules={params['EventRules']}")
    return "{{ItemWrittenSourceStore|" + "|".join(parts) + "}}"


def revision(w: Wiki, page: str) -> tuple[int, str] | None:
    got = w._call({"action": "query", "prop": "revisions", "titles": page,
                   "rvprop": "ids|content", "rvslots": "main"})
    info = next(iter(got["query"]["pages"].values()))
    if "missing" in info:
        return None
    rev = info["revisions"][0]
    return rev["revid"], rev["slots"]["main"]["*"]


def save(w: Wiki, page: str, revid: int, text: str, summary: str) -> bool:
    check = w._call({"action": "query", "prop": "revisions", "titles": page, "rvprop": "ids"})
    if next(iter(check["query"]["pages"].values()))["revisions"][0]["revid"] != revid:
        return False
    w.edit(page, text, summary)
    return True


def old_infobox_pages(w: Wiki) -> set[str]:
    """Articles whose infobox Source line still comes from Module:SourcesQuery."""
    out, more = set(), {}
    while True:
        got = w._call(dict({"action": "query", "list": "embeddedin",
                            "eititle": "Module:SourcesQuery", "eilimit": "500"}, **more))
        out |= {x["title"].lower() for x in got["query"]["embeddedin"]}
        if "continue" not in got:
            return out
        more = got["continue"]


def main() -> None:
    audit = Path(sys.argv[1])
    go = "--go" in sys.argv
    w = Wiki(DEFAULT_API)
    if go:
        w.log_in(*upload.credentials(None, None))
    keep_for = old_infobox_pages(w)
    rows = list(csv.DictReader(audit.open(encoding="utf-8")))
    OUT.mkdir(exist_ok=True)
    diffs, refused = [], []

    # Moves first: a hub call goes only once its note stands on the item page.
    moved: set[tuple[str, str]] = set()
    by_item: dict[str, list[tuple[str, dict[str, str]]]] = collections.defaultdict(list)
    for row in rows:
        if row["group"] == "MOVE" and row["item"].lower() not in keep_for:
            by_item[row["item"]].append((row["page"], json.loads(row["params"])))
    for item, hubs in sorted(by_item.items()):
        got = revision(w, item)
        if got is None:
            refused.append(f"{item}: no item page")
            continue
        revid, text = got
        lines = text.split("\n")
        anchor = max((i for i, l in enumerate(lines) if "ItemWrittenSourceStore" in l), default=None)
        if anchor is None:
            anchor = next((i for i, l in enumerate(lines) if l.strip().startswith("{{ItemInfobox")), None)
        if anchor is None:
            refused.append(f"{item}: no place for the note")
            continue
        new_lines = [note(item, hub, params) for hub, params in hubs]
        lines[anchor + 1:anchor + 1] = new_lines
        new = "\n".join(lines)
        diffs += difflib.unified_diff(text.splitlines(), new.splitlines(), item, item, n=1, lineterm="")
        if go and not save(w, item, revid, new, ITEM_SUMMARY):
            refused.append(f"{item}: moved")
            continue
        moved |= {(hub, json.dumps(params, sort_keys=True)) for hub, params in hubs}

    # Then the hubs.
    planned: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for row in rows:
        if row["group"] not in GOES or row["item"].lower() in keep_for:
            continue
        params = json.loads(row["params"])
        key = json.dumps(params, sort_keys=True)
        if row["group"] == "MOVE" and (go and (row["page"], key) not in moved):
            continue
        planned[row["page"]][key] += 1
    pages_done = calls_done = 0
    for page, wanted in sorted(planned.items()):
        got = revision(w, page)
        if got is None:
            refused.append(f"{page}: missing")
            continue
        revid, text = got
        found = collections.defaultdict(list)
        for start, end, params in calls(text):
            found[json.dumps(params, sort_keys=True)].append((start, end))
        spans, problems = [], []
        for key, count in wanted.items():
            if len(found[key]) < count:
                problems.append(f"{key[:80]}: {len(found[key])} calls for {count} rows")
                continue
            spans += found[key][:count]
        if problems:
            refused.append(f"{page}: " + "; ".join(problems))
            continue
        new = cut(text, spans)
        # A noinclude the removals emptied goes with them.
        empty = r"<noinclude>\s*</noinclude>"
        if not re.search(empty, text):
            new = re.sub(empty, "", new)
        diffs += difflib.unified_diff(text.splitlines(), new.splitlines(), page, page, n=1, lineterm="")
        if go:
            if not save(w, page, revid, new, HUB_SUMMARY):
                refused.append(f"{page}: moved")
                continue
        pages_done += 1
        calls_done += len(spans)
    (OUT / "hub_datarow.diff").write_text("\n".join(diffs), encoding="utf-8")
    (OUT / "hub_datarow.refused.txt").write_text("\n".join(refused), encoding="utf-8")
    print(f"moves: {len(by_item)} item pages; hubs: {pages_done} pages, {calls_done} calls"
          + (" written" if go else " (dry run)") + f"; refused: {refused}")


if __name__ == "__main__":
    main()
