# Task W48 — Issue #5: Quests subpages, NPC page descriptions, and King Rat crown fixes

**Model:** Opus · **Size:** M · **Touches:** the Quests subpages and their module, the NPC infobox's page description, the Gaming subject's King Rat and crown tables and calculators

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** Subjects follow W34's form. **Lean**: fewest calls, short reports.

## Source

GitHub issue #5 on `BigCoight/IdleonWikiBot4.0`, "Claude To-Do List (Part 4)", found 2026-10-13, quoted in short:

1. Every subpage of `Quests` lists its NPCs and their quest table automatically (the quest table only, no dialogue table); hovering an NPC's name shows the `{{Area}}` tooltip of the NPC's location.
2. NPC pages: `<meta name="description">` and `og:description` show the right Location and Number of Quests (today the Location is blank and the count always 0).
3. **Bug**, Gaming, King Rat upgrades' calculators: Upgrade 2 and 3 show "At This Level" wrongly (Upgrade 2 at level 100 is `4.00x`, not `300`; Upgrade 3 at level 77 is `2.54x`, not `154`); Upgrade 1 is right but ends in `%`.
4. Gaming, the tables `Crown Chance By Evolution`, `Where A Found Crown Lands` and `How A Crown Is Found`: evolution counted 1 to 10, not 0 to 9.
5. Gaming, `How A Crown Is Found`: the line on rolls (34.8% a plant, 90% an evolution) explained plainly, with a formula; `Crown Chance By Evolution` clarified, and its calculator taking the number of crowns already found, so it shows the next crown's chance (it is not 100% at 79 crowns).

Items 3 to 5 build on W40's Gaming work (merged 2026-10-12): read its decisions (`context/decisions/gaming_lab_w40.md`) first.

## How it runs

1. **Read-only, a stop**: each item's code lines (the crown roll, the upgrade formulas, the NPC description's source) and the drafts on the sandbox at 375 px and desktop.
2. **Publish** with the maintainer's go per change.

## Acceptance

Each item as quoted, from the game's code, no error at 375 px or desktop; issue #5's boxes ticked on merge. **CHECK, DON'T RECALL.**
