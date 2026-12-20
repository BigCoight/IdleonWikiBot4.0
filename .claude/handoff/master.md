# Master handoff (2026-12-20)

## Live on the wiki for 1.27 (event update, Giftmas 2026)
- 36 data pages, Changelog/1.27 (pets link to Pets), builds.json with 1.27 added by hand, 7 new icons, the ItemData Cargo rebuild (Slab current).
- Events/Giftmas/2026 created and listed on Events/Giftmas. Module:Events/data.json and Module:EventPets/data.json sent (Guppy odds live).
- Module:Worlds: mining nodes use `%s Vein.png`.

## Running now
- **Hotfix update** (Steam build of 2026-12-20 13:17, likely 1.27a): `update --wiki-reads` started from main, with its log in `IdleonWork/hotfix-update.log`. When it finishes, read the step lines and "what broke", then the changelog (`generated/exported/<label>/changelog.md`). Dry-run `wiki-update --version <label>` and bring the maintainer the go. Pages from an older build need `--include`. Don't use a timeout under 60 minutes on a send: the checks before saving take about 50 minutes for the item pages.

## Done since the first handoff
- D4's Daily Gift prize (merged ff98083df), File:Daily Gift.png, Module:Events/data.json, and 3 lines in Module:Events (live revision on 107473; repo copy matches). Events/Giftmas/2026 shows the Daily Gift and Guppy.
- File:Motherlode Vein.png, a redirect to Motherlode Node.png: no red pictures left on Worlds.

## Waiting
- **W115** (`local_e5d3d283-…`, task-W115b at db409723b): the Guppy Arcade columns are READY but not merged. Merge after D4, carefully (it touches rules_fact). It also waits for the maintainer's Go in its own session for the sandbox pass (Module:Arcade and Module:Bonuses plus 12 data pages). Bonuses and Caverns data stay held until that pass.
- **Held from the 1.27 send:** Bonuses, Caverns (above), and Spelunking (text mark count 21 → 23, in C1).
- **Events/Giftmas/2026 announcement:** needs the maintainer to paste the 1.27 patch notes.
- **Older changelogs (1.09–1.26):** companions drawn as monsters on about 290 rows. The maintainer said "just this one for now".

## Filed and held (start only on the maintainer's word)
T5 (code reads survive renames), T6 (update in minutes), C3 (data page diffs). Plus C1 items.

## Merged today
T4 (player sprites), D4 (1.27 read), the changelog pet links, the event pet gamble.

## Generated-data notes
- `generated/sections/1.27.broken` and `generated/exported/1.27.broken` are the first broken capture. They can be deleted by name once nothing needs them.
- A worktree's overlay holds what a branch built. Main needs the server snapshot files (`_server_vars.json`, `_server_tournament.json`) kept when an overlay is copied in.

## Resume prompt
"You are the master session. Read `.claude/handoff/MASTER.md` and `.claude/MASTER_STATE.md`, then carry on."
