# Master handoff (2026-12-22)

## Now
- **T6** merged, both parts (9633fd94c). `facts-history` ran on main 2026-12-23 and `test_fact_invariants` passes. Its overlay is deleted.
- **C4** is the maintainer's next priority (2026-12-22): agents allowed, run by the master, plan in `tasks/C4-clean-the-whole-codebase.md`.
- **W26** started 2026-12-23 (`local_5844a214-c4b8-4871-a8ac-9cb62f816c33`, branch `claude/task-w26-20d1a4`): the maintainer picked all its suggestions and it is building the notes; heavy runs wait for W30's evening run. The Menagerie reply is posted on #14. Both go on since the restart. Heavy runs only at night, the maintainer's word: W30 at 11:30 pm, W26 at 12:30 am (2026-12-23). W26's timer was refused by the permission check and needs the maintainer's yes in its own session. L4 follows.
- **History**: the data (W27) and the timeline (W28) are merged, not on the wiki. W29 is merged too. **W30**, the release, started 2026-12-23 (`local_e5bb338c-d81c-4329-beee-dbb2144347c7`, branch `claude/task-w30-d5cce6`) on its dry runs: four gos, and the dates of 1.25 to 1.27a are in (2026-12-23), so its data is redrawn with them. The release sends every changelog page's data again (new wording, `year`, The Slab). Known false arrival: Tempest Gear on 1.00e. L5 (logic drafts) waits for L2's formula parts. C4 needs nobody else writing code.
- **W24** merged and live; the Gift Codes dates are live since 2026-12-23 and the box on #14 is ticked.
- **L6** merged 2026-12-23: issue #2's Part 7 is answered in `context/state/issue-2-part-7.md`. Its seven comments are posted and the boxes ticked.
- **#14, boxes added 2026-12-23:** W31 is running, `local_0aead0e3-fd54-4daa-8c30-5769d06ca860` (skull bonuses, Extreme Resources tiers, the skills two EXP bonuses reach). The Slab on the changelog is built and ships with W30; the box also asks for it in an item's own History, agreed 2026-12-23: only where the item joined the Slab in a later build than it came, or left it. W30 adds it before its redraw.
- **L3** merged; its write-ups are posted on #2.
- **Archived 2026-12-22:** the L3, T4, D4, W24 and W121 sessions. W121's 225 unmerged commits are also on `keep/w121-cool-solomon`.
- **C1** resumed 2026-12-23 (`local_cb672825-61d4-4fe0-a58f-4b7b1157850e`): READY at `6a6d744f9` and reviewed; waits for `output-compare` (a night run), best before W30's redraw because it changes item names on the changelog. The rest of its `handoff/C1.md` follows.
- **L4** started 2026-12-23 (`local_cc3acd0b-4562-4932-b72c-0d0101133d90`), up to the pilot's plan; launches no agents before a go.
- **Disk**: Chrome's leftovers cleared (150 GB). Offered, not answered: compressing `generated`'s big folders after T6 (about 82 GB), removing merged worktrees, moving the old Bot 3.0 copies.

## Live on the wiki for 1.27 (event update, Giftmas 2026)
- 36 data pages, Changelog/1.27 (pets link to Pets), builds.json with 1.27 added by hand, 7 new icons, the ItemData Cargo rebuild (Slab current).
- Events/Giftmas/2026 created and listed on Events/Giftmas. Module:Events/data.json and Module:EventPets/data.json sent (Guppy odds live).
- Module:Worlds: mining nodes use `%s Vein.png`.

## 1.27a (hotfix, 2026-12-20)
- Captured and sent: 7 data pages (Item, Tournament, Leaderboards, PetMart, FriendBonuses, Gaming, EventPets), plus the ItemData Cargo rebuild (The Slab shows Evermine and Wreath Nametags). Changelog/1.27a live 2026-12-21 after C1's fix (one table: the Wreath Nametag text), and 1.27a added to builds.json by hand. Bonuses and Caverns are still held for W115.

## Done since the first handoff
- D4's Daily Gift prize (merged ff98083df), File:Daily Gift.png, Module:Events/data.json, and 3 lines in Module:Events (live revision on 107473; repo copy matches). Events/Giftmas/2026 shows the Daily Gift and Guppy.
- File:Motherlode Vein.png, a redirect to Motherlode Node.png: no red pictures left on Worlds.

## Waiting
- **W115** (`local_e5d3d283-…`, task-W115b at db409723b): the Guppy Arcade columns are READY but not merged. Merge after D4, carefully (it touches rules_fact). It also waits for the maintainer's Go in its own session for the sandbox pass (Module:Arcade and Module:Bonuses plus 12 data pages). Bonuses and Caverns data stay held until that pass.
- **Held from the 1.27 send:** Bonuses, Caverns (above), and Spelunking (text mark count 21 → 23, in C1).
- **Events/Giftmas/2026 announcement:** needs the maintainer to paste the 1.27 patch notes.
- **Older changelogs (1.09–1.26):** companions drawn as monsters on about 290 rows. The maintainer said "just this one for now".

## Filed and held (start only on the maintainer's word)
T5 (code reads survive renames), C3 (data page diffs). Plus C1 items.

## Merged today
T4 (player sprites), D4 (1.27 read), the changelog pet links, the event pet gamble.

## Failing on main, not fixed
- `test_rederive_is_asked_for` (`core/store/player_items.py` not on its list), `test_a_published_page_is_whole[PetMart]` (`offer.discount`), `test_an_unbound_term_is_refused_not_read_as_zero` (an unbound `Companions` is not refused; failed before T6 too), `test_no_catch_swallows_a_refusal`, `test_docs` (one command line of the guide), `test_a_pool_writes_what_one_process_writes` (`problems.json`), `test_no_index_is_left_without_a_place` (`world_7/ore_muncher`).
- `generated/sections/1.27.broken` and `generated/exported/1.27.broken` are the first broken capture. They can be deleted by name once nothing needs them.
- A worktree's overlay holds what a branch built. Main needs the server snapshot files (`_server_vars.json`, `_server_tournament.json`) kept when an overlay is copied in.

## Resume prompt
"You are the master session. Read `.claude/handoff/MASTER.md` and `.claude/MASTER_STATE.md`, then carry on."
