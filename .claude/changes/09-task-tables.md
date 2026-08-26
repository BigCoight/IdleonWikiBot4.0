---
task: 09
bump: minor
format: false
---
- Eight more repositories ported from 3.0, taking coverage to **89 of 160 (56%)** from 81 (51%). The export is now 92 repositories, 411 files, 32,301 keyed rows, 24 problems. `ChapterRepo`, `DiscoveryRepo`, `PetStatRepo`, `PostOfficeRepo`, `TaskDescriptionRepo`, `TaskShopDescRepo`, `TaskUnlocksRepo`, `WeeklyShopRepo`.
- What these eight have in common is that the game nests their rows -- by world, tunnel, shop or chapter -- and the group's *position* is the only thing that says which group a row belongs to. Each row now carries its group, so a consumer no longer has to reconstruct it from the file's shape.
- **Rows 3.0 discarded are kept.** `PostOfficeRepo` threw away any row that was not three columns wide, with the comment "Lava needs to fix this"; measured on 1.20a that is exactly one five-column row per post office, six in total, now carried on the box. `TaskShopDescRepo` keyed only on the group index and passed a whole group of eight rows to a twelve-field model, so five of every six rows never reached the export -- all 48 are there now.
- **A latent 3.0 defect is not reproduced.** `TaskUnlocksRepo` had a bare `return` in the middle of its loop, guarded on an item name: hitting it would have abandoned the whole build, losing every later world as well as the rest of the one it was in. No row on 1.20a trips it, so it never fired.
- Four new problems, all of them real and none of them silent: `TaskDescriptions` ships one row 14 columns wide where the other 115 are 15 (`Achievement_Hunter`, missing its third column); two task names are used twice; and `PetStats` holds a ninth group of 30 four-column rows past its eight worlds, which nothing in the bundle explains, so it is left unread rather than forced into the pet model.
- **`tools/port_coverage` counted eight source repositories under the wrong name.** It keys rows on the fork's file stems but resolves dependency edges on class names, and 8 of the fork's 165 files disagree -- `DiscoveryRepo.py` holds `SpelunkingDiscoveryRepo`, `NPCNoteRepo.py` holds `NpcNoteRepo`. A candidate now carries both, so a repository counts as ported under either. This is worth one point of coverage on its own and it is why `TunnelRepo` read as unblocked when it waits on `DiscoveryRepo`.
- The unnamed-column sweep grew from 74 columns in 21 tables to **93 in 26**, because the new models name what they can prove and leave the rest neutral. Every one carries its section, its column number and six sampled values.

`format` measured as decision 96 asks: eight files new, **zero files present in both changed shape**.
