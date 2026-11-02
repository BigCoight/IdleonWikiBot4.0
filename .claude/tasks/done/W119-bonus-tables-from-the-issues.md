# Task W119 — Bonus tables from the issues

**Model:** Opus · **Effort:** medium · **Size:** L — one design (Skillingbonus as module calls) carried to every page that uses it, plus four bonus sections; Opus for the include-size design.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

Issue #9 (To-Do Part 7) and #6 (To-Do Part 5). Read each item on GitHub before starting it.

## The work

1. **`Template:Skillingbonus` to module calls** (#9): pages hit `Pages where template include size is exceeded`; every use becomes a `Module:Bonuses` call. List the pages first (14 used the old template on 2026-10-31).
2. **The Caverns' bonus tables one by one** (#9): once (1) lands, each Caverns bonus table can be called alone and is placed on its cavern's page (Daily Lamp Wishes on `The Caverns/Glowshroom Tunnels#The_Lamp`, and so on).
3. **Equinox** (#9): a bonus section listing every source of Equinox Fill Rate.
4. **Talent Book Library** (#9): "Minimum level can be boosted by" and "Maximum level can be boosted by" in the standard level-bonus tables other pages use.
5. **Royal Guardian#Royal_Armory_Bonuses** (#9): Royal Marble's icon is `Royal_Armory_Upgrade_6.png`, not `_42`; every upgrade picture in the bonus module checked against the game.
6. **"Not yet read" bonuses** (#6): the Skillingbonus output's unread bonuses categorised with their stacking where the code says.
7. **Alchemy page load time** (#6): measure what makes it slow (parse time, include size, the number of module calls) and fix it.

**W115b owns `subjects/all_systems/bonuses.py`, the bonus index (`repos/` and `views/plumbing/bonus_index/`) and `core/wiki/bonus_grants.py`.** Do not edit them: work on the wiki side (`Module:Bonuses`, the templates, the articles) and the pages' own subjects. Where the Bonuses data needs a change, write it up in your report for W115b. Merge `main` into your branch daily.

## Acceptance

No page in `Pages where template include size is exceeded` because of a bonus table; each table drawn from `Module:Bonuses/data.json`; sandboxed with a change list before any live write. **CHECK, DON'T RECALL.**
