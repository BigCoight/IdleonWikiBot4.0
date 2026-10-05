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
    "Talents": "Drawn on the class pages as talent cards from the game's own scalings; the 'differs' are other rows a name matched.",
    "Post Office": "Each box bonus is drawn per box spent, the same curve counted from the box's threshold (its offset); the list counts the bonus level.",
}
TO_CHECK: dict[str, str] = {}
SETTLED = {
    "Cosmo Upgrades": "Beeg Beeg Forge compounds, `floor(3^level)` (`CosmoBonusQTY`): the list now draws it so.",
    "Cove": "Each upgrade's `$` is its bonus as a discount (`Cglunko_upgCost`): the list now draws it.",
    "Royal Armory": "The `$` rows that follow their own level now come from the repository row, as the Armory page reads them.",
    "Shrines": "The shrine articles say \"15% Base / 3% per Level\" by hand: right, not drawn per level.",
    "Monuments": "The rewards table gives scale and cap, no per-level value; the 'differs' are other rows.",
    "Measurements": "The measurements table gives text and stat, no per-level value; the 'differs' are other rows.",
    "Alchemy Bubbles": "Each cauldron page draws its own Essence bubble (60, or 100 in High-IQ); the 'differs' crossed cauldrons.",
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
    note = NOTES.get(one["system"]) or SETTLED.get(one["system"]) or (
        ("To check: " + TO_CHECK[one["system"]]) if one["system"] in TO_CHECK else "")
    cells = [str(one.get(key) or "") for key in totals]
    lines.append(f"| {one['system']} | {shown} | " + " | ".join(cells) + f" | {note} |")
lines += ["", f"Totals: {totals['same']} same, {totals['differs']} differ, {totals['no per-level']} drawn "
              f"without a per-level value, {totals['no row']} on no page found.", ""]
(here.parents[1] / "context" / "state" / "bonus-pages-audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(lines[-2])
