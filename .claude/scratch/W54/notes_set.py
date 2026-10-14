"""The notes edits: each call, argument or sentence removed on its page's live text, asserted to occur once.

    python .claude/scratch/W54/notes_set.py [--only PAGE ...] [--go]

Dry by default: writes drafts/<page>.notes.live and .notes.draft and prints each removed line.
"""

from __future__ import annotations

import argparse
import difflib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402


def span(text: str, start: int) -> int:
    """The end of the template call opening at ``start``."""
    depth, at = 0, start
    while at < len(text):
        if text.startswith("{{", at):
            depth, at = depth + 1, at + 2
        elif text.startswith("}}", at):
            depth, at = depth - 1, at + 2
            if depth == 0:
                return at
        else:
            at += 1
    raise ValueError("unclosed call")


def find(text: str, template: str, *keys: str) -> tuple[int, int]:
    """The one call ``{{template|key|key...`` (each key followed by ``|``, ``}`` or a line break)."""
    head = re.escape("{{" + template) + "".join(r"\s*\|\s*" + re.escape(key) for key in keys) + r"\s*(?=[|}\n])"
    found = [m.start() for m in re.finditer(head, text)]
    assert len(found) == 1, (template, keys, len(found))
    return found[0], span(text, found[0])


def drop_call(text: str, template: str, *keys: str) -> str:
    start, end = find(text, template, *keys)
    end += 1 if text[end:end + 1] == "\n" else 0
    return text[:start] + text[end:]


def drop_arg(text: str, template: str, keys: tuple[str, ...], field: str) -> str:
    start, end = find(text, template, *keys)
    call = text[start:end]
    inner, depth, at, cut = call[2:-2], 0, 0, []
    while at < len(inner):  # the top-level pipes of the call
        if inner.startswith("{{", at) or inner.startswith("[[", at):
            depth, at = depth + 1, at + 2
        elif inner.startswith("}}", at) or inner.startswith("]]", at):
            depth, at = depth - 1, at + 2
        else:
            if inner[at] == "|" and depth == 0:
                cut.append(at)
            at += 1
    # The template's name, then each argument with its leading pipe.
    parts = [inner[a:b] for a, b in zip([0, *cut], [*cut, len(inner)])]
    kept = [one for one in parts if not re.match(r"^\|\s*" + re.escape(field) + r"\s*=", one)]
    assert len(kept) == len(parts) - 1, (template, keys, field)
    body = "".join(kept)
    # A call written one argument a line keeps its closing on a line of its own.
    new = "{{" + body.rstrip("\n") + ("\n" if inner.endswith("\n") else "") + "}}"
    # A call left with no field says nothing: it goes.
    if not re.search(r"\|\s*[\w ]+\s*=", new):
        return drop_call(text, template, *keys)
    return text[:start] + new + text[end:]


def edit_call(text: str, template: str, keys: tuple[str, ...], old: str, new: str) -> str:
    start, end = find(text, template, *keys)
    call = text[start:end]
    assert call.count(old) == 1, (template, keys, old[:60])
    return text[:start] + call.replace(old, new) + text[end:]


T = "TableNote"
CHANGES: dict[str, list] = {
    "Data:Talent notes": [
        *[("call", "TalentNote", (name,)) for name in (
            "Auspicious Aura", "Blood Marrow", "Chaotic Force", "Copper Collector", "Floor Is Lava", "Homing Arrows",
            "Leaf Thief", "Lightning Barrage", "Meat Shank", "Overclocked Energy", "Radiant Chainbolt",
            "Shockwave Slash", "Uwu Rawrrr", "Wired In Power", "Book of the Wise", "Fist of Rage", "Quickness Boots",
            "Tick Tock", "Toilet Paper Postage")],
        ("edit", "TalentNote", ("Crystal Countdown",), "Counts [[Mining]], [[Smithing]], [[Choppin]], [[Fishing]], "
         "[[Alchemy]], [[Catching]], [[Trapping]], [[Construction]], and [[Worship]]. Does not affect W4 or later "
         "skills. ", ""),
        ("edit", "TalentNote", ("Daggerang",), "Hits +1 additional target every 30 levels. ", ""),
        ("edit", "TalentNote", ("King Of The Remembered",), "Not breakpointed. Bonus is multiplied by log10(kill "
         "count), so intermediate values of 500 and 999 for example will contribute differently to the final effect. ",
         ""),
        ("edit", "TalentNote", ("Meteor Shower",), "+1 additional meteor every 10 levels. ", ""),
        ("edit", "TalentNote", ("Pirate Flag",), "Lasts for 6 minutes. ", ""),
        ("edit", "TalentNote", ("Printer Go Brrr",), " +1 hour every 40 levels. Capped at 70% chance for no cooldown, "
         "even if Talent says more than that.", ""),
        ("edit", "TalentNote", ("Refinery Throttle",), "+1 additional cycle every 8 levels. ", ""),
        ("edit", "TalentNote", ("Tenteyecle",), "The cooldown reduction increases by 1 second every 200 levels. This "
         "has a hidden cap of 4 seconds, despite the in-game text. ", ""),
        ("edit", "TalentNote", ("Tornado",), " Gain 1 second of duration every 20 points.", ""),
    ],
    "Data:Tome notes": [
        ("call", "TomeNote", ("Highest Drop Rate Multi",)),
        ("call", "TomeNote", ("Total Coral Reef upgrades",)),
        ("arg", "TomeNote", ("Total Talent Max LV (Tap for more info)",), "display"),
    ],
    "Data:Worship Notes": [("call", T, ("totems", str(n))) for n in range(1, 8)],
    "Data:Dungeons Notes": [("call", T, ("enhancerTypes", str(n))) for n in range(3)],
    "Data:Killroy Notes": [
        *[("call", T, ("Rooms", str(n))) for n in (107, 110, 111)],
        ("arg", T, ("Shop", "5"), "note"),
    ],
    "Data:Tesseract Notes": [("call", T, ("upgrades", "Fractal Tesseract")),
                             ("arg", T, ("upgrades", "Arcanist of All Trades III"), "image")],
    "Data:Minehead Notes": [("arg", T, ("opponents", "22"), "image")],
    "Data:Atom Collider Notes": [("arg", T, ("atoms", "Silicon - Minehead Currency Printer"), "file")],
    "Data:Bubba Notes": [("arg", T, ("bonuses", "3"), "image")],
    "Data:Event Shop Notes": [("arg", T, ("shop", "Storage Chest"), "image"), ("arg", T, ("shop", "Another Page"), "image")],
    "Data:The Rift Notes": [("arg", T, ("challenges", "41"), "picture")],
    "Data:Laboratory Notes": [("arg", T, ("nodes", "No Bubble Left Behind"), "after")],
    "Data:Card Pack Notes": [("arg", T, ("CardPack4:0", "Eldritch Croaker Card"), "note"),
                             ("arg", T, ("CardPack4:2", "Vengeful Grandfrogger Card"), "note"),
                             ("arg", T, ("CardPack4:2", "Eldritch Croaker Card"), "note")],
    "Data:Caverns Notes": [("call", T, ("Bell", "0")), ("call", T, ("Bell", "2")),
                           ("call", T, ("harpStrings", "2")), ("call", T, ("harpStrings", "4")),
                           ("call", T, ("harpStrings", "6"))],
    "Data:Equinox Notes": [("arg", T, ("upgrades", name), "unlocks") for name in (
        "Equinox Dreams", "Liquidvestment", "Laboratory Fuse", "Voter Rights", "Slow Roast Wiz", "Food Lust", "Hmm...")],
}
sys.path.insert(0, str(HERE))
from notes_more import MORE  # noqa: E402

CHANGES.update(MORE)
SUMMARY = "Notes the game's own data now gives, or that contradicted it, removed; the tables draw the game's"


def apply(text: str, changes: list) -> str:
    for one in changes:
        kind = one[0]
        if kind == "call":
            text = drop_call(text, one[1], *one[2])
        elif kind == "swap":
            assert text.count(one[1]) == 1, one[1][:60]
            text = text.replace(one[1], one[2])
        elif kind == "text":
            assert text.count(one[1]) == 1, one[1][:60]
            text = text.replace(one[1], "")
        elif kind == "arg":
            text = drop_arg(text, one[1], one[2], one[3])
        else:
            text = edit_call(text, one[1], one[2], one[3], one[4])
    return text


def revid(wiki: Wiki, title: str) -> dict:
    got = wiki._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                      "rvprop": "ids|user", "rvlimit": "1"})
    return dict(next(iter(got["query"]["pages"].values()))["revisions"][0])


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--go", action="store_true")
    parser.add_argument("--only", nargs="*")
    args = parser.parse_args()
    wiki = Wiki(DEFAULT_API)
    out = HERE / "drafts"
    plan = {}
    for page, changes in CHANGES.items():
        if args.only and page not in args.only:
            continue
        base = revid(wiki, page)
        live = wiki.read(page) or ""
        new = apply(live, changes)
        plan[page] = (base, new)
        stem = page.replace(":", "_").replace("/", "_")
        (out / f"{stem}.notes.live").write_text(live, encoding="utf-8")
        (out / f"{stem}.notes.draft").write_text(new, encoding="utf-8")
        lines = [one for one in difflib.ndiff(live.splitlines(), new.splitlines()) if one[:1] in "-+"]
        print(f"== {page} (rev {base['revid']}, last {base['user']}): {len(changes)} changes, {len(lines)} lines")
    if not args.go:
        return 0
    wiki.log_in(*upload.credentials(None, None))
    pages = json.loads((ROOT / "wiki" / "_pages.json").read_text(encoding="utf-8"))
    for page, (base, new) in plan.items():
        if revid(wiki, page)["revid"] != base["revid"]:
            raise SystemExit(f"{page} moved")
        wiki.edit(page, new, SUMMARY)
        print(f"saved {page}")
        local = next((one.get("file") for one in pages if one.get("title") == page), None)
        if local:
            (ROOT / "wiki" / local).write_text(wiki.read(page) or "", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
