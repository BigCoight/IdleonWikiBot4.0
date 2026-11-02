# Task W121 — Changelog and History fixes

**Model:** Opus · **Effort:** medium · **Size:** L — the drops display, sub drop tables and "Introduced" need design; the rest are fixes in one area.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

All of issue #10 (History Fixes) and four items of #9. Read both on GitHub (`gh issue view 10`, `gh issue view 9`, `--repo BigCoight/IdleonWikiBot4.0`), screenshots included, before starting.

## The work

From #10, every item:
- `EAx.xxx` labels renamed `0.x.xx`; the 2021-and-later changelog pages' dates matched to Steam builds for the right labels.
- A version with one changed table opens that table when the version opens; sub-collapses inside the three nested levels where a table splits (Alchemy Bubbles by cauldron, and vials).
- Tables keyed by enemies but not about them (Breeding, Mobs, Rift) off the enemy histories.
- Drops: no chip per drop index; an added, removed or changed drop said once (a chance change shown as the whole drop); sub-drop-table drops shown with their rolls and chance (`n x DropTableN (chance)`), as the enemy subject draws them.
- "Introduced": a thing new on the first history page that sees it was released that patch; one changed on the earliest build says it predates the Steam release; Green Mushroom's "before 1.00" fixed now that older builds exist.
- Liquids and components (`Liquid 4`, `Summon 4`) drawn as the wiki draws them (`{{ItemDisplay|Water Droplets}}`), aligned.
- `User:BigCoight/sandbox/History/Full/Bronze_Div_Ring_history` working.
- A formula change also shows its value at level 100 (or the max level where known), so a nerf or buff reads at a glance.
- The Gold Pocketwatch price changes (30 to 50, 50 to 60) in the changelog.
- An item's sources in its history, a drop table named (DropTable1) and not expanded.

From #9:
- PR #11 is merged: regenerate the changelog pages with the categories from the updated `places.toml`.
- The year pages (`Changelog/2026` and the rest) link every available changelog, generated.
- New hats (`EquipmentHats#`) in every changelog that added them.
- Pet names in changelogs link to `Pets`, not an enemy page.

Build 1.25 is captured; its changelog is in `generated/exported/1.25/`. W115b is rebuilding subjects in `../wt-W115b`: merge `main` into your branch daily.

## Acceptance

Each item shown on a regenerated page in the bot sandbox with a change list before any live write; no hand-typed game value. **CHECK, DON'T RECALL.**

## Merged in

This task also does these briefs' work; each is done when its own acceptance holds.

- **W132**, [Settle the label-table rows for O2.28, O2.32 and O2.35, whose bundles no archive holds](parts/W132-label-table-rows-for-bundles-no-archive-holds.md): its brief is part of this task, acceptance included.
