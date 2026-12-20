# Master handoff (2026-12-19)

## Live on the wiki for 1.27 (event update, Giftmas 2026)
- 36 data pages, Changelog/1.27 (pets link to Pets), builds.json with 1.27 added by hand, 7 new icons, the ItemData Cargo rebuild (Slab current).
- Events/Giftmas/2026 created and listed on Events/Giftmas. Module:Events/data.json and Module:EventPets/data.json sent (Guppy odds live).
- Module:Worlds: mining nodes use `%s Vein.png`.

## Waiting
- **D4** (session `local_b22f4f8c-…`, branch claude/d4-event-pet): building The Ticket's Daily Gift prize (`ActionBlock("GiveGiftbox")` on arms 1 and 2). On READY: merge, run extract --facts-only, export and wiki-data --only Events for 1.27 on main, dry-run Module:Events/data.json (plus a Module:Events edit if any), then ask the maintainer for the go.
- **W115** (`local_e5d3d283-…`, task-W115b at db409723b): the Guppy Arcade columns are READY but not merged. Merge after D4, carefully (it touches rules_fact). It also waits for the maintainer's Go in its own session for the sandbox pass (Module:Arcade and Module:Bonuses plus 12 data pages). Bonuses and Caverns data stay held until that pass.
- **Held from the 1.27 send:** Bonuses, Caverns (above), and Spelunking (text mark count 21 → 23, in C1).
- **Motherlode Vein.png** upload: asked, no answer yet.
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
