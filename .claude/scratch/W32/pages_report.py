"""Writes .claude/context/state/bonus-pages-audit.md from the audit's rows, by system."""
import json, pathlib

here = pathlib.Path(__file__).parent
audit = json.loads((here / "bonus-pages-audit.json").read_text(encoding="utf-8"))

# What a look at the page showed by hand, where the audit's matching cannot say.
NOTES = {
    "Passive Stats": "The Dungeons page lists the passives as a hand-written table of maximums; the "
                     "'differs' rows are RNG items the stat's name matched. Not drawn per level.",
    "RNG Items": "Same once the list counts the item's own level (offset −1), as Module:DungeonItems does.",
    "Royal Statues": "Same: `1 + (base + per × (level − 1)) / 100`.",
    "Prayers": "The one 'differs' compares the page's bonus with the list's curse; both agree with the game.",
    "Orblet Market": "Found by name on the cauldron pages (a bubble is also called BARGAIN); the upgrades are on "
                     "Royal Guardian.",
    "Family Bonuses": "Drawn on the class pages; the matches there are other rows.",
    "Talents": "Drawn on the class pages (Module:Talent) without a per-level value; the 'differs' are other rows.",
}
TO_CHECK = {
    "Cosmo Upgrades": "Beeg Beeg Forge: the page draws `3^level`, the list `2 per level`.",
    "Cove": "Active Drops: the page draws a discount (cheaper, 3); the list has no `$` curve for it.",
    "Royal Armory": "Great Guards and Mighty Militia: the page adds a base (25, 4000) the list does not.",
    "Shrines": "The page draws the increment alone (`3 per level`), the list `base − increment + increment per level`.",
    "Monuments": "The page draws `1 + 1%` a level, the list the reward's value a level.",
    "Measurements": "The page draws a `}` of 25 a level (the measured stat's multiplier, maybe), the list the base.",
    "Alchemy Bubbles": "Three bubbles of one name in two cauldrons (Essence Boost): x2 60 against the page's 100.",
}

lines = [
    "# The systems' own pages against the bonus lists",
    "",
    "For each system whose bonus rows carry a curve, the pages that draw it (the page the",
    "list links to, and every page a search finds its rows on, changelogs left out) were",
    "read live, each bonus's row found by name or by the game's text. **Same**: the page",
    "draws the bonus per level and gives the list's value at levels 1, 10 and 100 (its",
    "`{`, its `}` as one plus it over 100 or as `(1 + {per level})`, or its `$`). **No",
    "per-level**: the row is there with no per-level value. **No row**: no page found",
    "lists it. Audit: `.claude/scratch/W32/pages_audit.py`; rows in",
    "`bonus-pages-audit.json` beside it.",
    "",
    "| System | Pages | Same | Differs | No per-level | No row | Note |",
    "| --- | --- | ---: | ---: | ---: | ---: | --- |",
]
totals = {"same": 0, "differs": 0, "no per-level": 0, "no row": 0}
for one in sorted(audit["pages"], key=lambda p: (-(p.get("same") or 0), p["system"])):
    for key in totals:
        totals[key] += one.get(key) or 0
    pages = one["page"].split(", ")
    shown = ", ".join(pages[:3]) + (f" (+{len(pages) - 3})" if len(pages) > 3 else "")
    note = NOTES.get(one["system"]) or (("To check: " + TO_CHECK[one["system"]]) if one["system"] in TO_CHECK else "")
    cells = [str(one.get(key) or "") for key in totals]
    lines.append(f"| {one['system']} | {shown} | " + " | ".join(cells) + f" | {note} |")
lines += ["", f"Totals: {totals['same']} same, {totals['differs']} differ, {totals['no per-level']} drawn "
              f"without a per-level value, {totals['no row']} on no page found.", ""]
(here.parents[1] / "context" / "state" / "bonus-pages-audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(lines[-2])
