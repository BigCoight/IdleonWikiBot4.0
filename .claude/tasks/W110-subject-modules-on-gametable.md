# Task W110 — Every subject module on Module:GameTable, Cargo only where it is queried

**Model:** Opus · **Effort:** high · **Size:** L

GOAL: every `Module:<Subject>` draws its tables from its data page through `Module:GameTable`, publishes no Cargo row nobody queries, and holds no hand-written function for a value the subject could publish; each module changed once, with the maintainer's go. Spelunking first.

RULES: [`standards/wiki_editing.md`](../standards/wiki_editing.md) (widely used pages, sandbox copies, saved once, a go per write; Cargo rebuilt in place), [`context/decisions/subject-pipeline.md`](../context/decisions/subject-pipeline.md), [`standards/merge_review.md`](../standards/merge_review.md). The maintainer, 2026-10-27: Spelunking's module is the old way, and no task covered the Lua side.

Measured 2026-10-27 (`wiki/`, 135 modules): 101 draw through `T.draw` / `T.subject`. About 20 store rows into Cargo; the item, enemy, NPC and quest stores are queried by every item and monster page and stay. `Module:Spelunking` (579 lines) stores a row per rock and per tunnel (`SpelunkingStore`, `SpelunkingTunnelStore`), uses `Module:GameTable` in 9 places, and has a dozen one-value functions (`p.count`, `p.bosses`, `p.tunnels`, `p.upgrades`, `p.chapters`, `p.pageReads`, `p.auto`, `p.autoElixirs`, …).

- **Per module, after W102 has rebuilt its subject** (the row model is then the data page's shape): tables drawn from the data page through `Module:GameTable`; the module keeps only what is the page's own look.
- **Cargo kept only where queried.** Before dropping a store, list every page and module that queries its table (`tables=X`, `cargo.query('X'`) and its transclusion count; a table nobody queries goes, a queried one stays (rebuilt in place, never a staging table).
- **One-value functions become published values** of the subject (a count, a list), read by the page through `Module:GameTable`'s value call, not computed in Lua.
- **Every module on a sandbox copy first**: rendered against the live data page and its readers, a red/green change list, the maintainer's go, saved once. Data page before module where both change.
- Order: Spelunking, then each module as W102 finishes its subject.

READ: `docs/library.md`; `wiki/Module_GameTable.lua` and `Module:GameTable/doc`; `wiki/Module_Spelunking.lua`; a module already on the pattern (`wiki/Module_Arcade.lua` once W102's Arcade send lands).

TOUCH: `wiki/Module_*.lua`, the subjects' published values, `wiki/Template_*Store.wiki` where a store goes, tests.

NOT: the Python subjects' shape (W102); the item, enemy, NPC and quest Cargo tables (queried site-wide).

OPEN QUESTIONS: show the maintainer Spelunking's before and after (rendered pages, the Cargo tables dropped and why) before the second module.

HANDOFF: several sessions; at low context write `.claude/handoff/W110.md` (modules done, Cargo tables dropped or kept with their readers, the next), commit, send `W110 HANDOFF task-W110 <head>`.

DONE WHEN: every subject module rebuilt by W102 is on the pattern; no Cargo table without a reader; each module saved once with its go; the `wiki/` mirror matches live; `.claude/logs/W110.md` written; the ready message sent in the form `standards/merge_review.md` gives.

## Merged in

This task also does these briefs' work; each is done when its own acceptance holds.

- **W89**, [Killroy's Slaughterhouse tables from game data](parts/W89-killroys-slaughterhouse-tables-from-game-data.md): its brief is part of this task, acceptance included.
- **W96**, [Tournament: one reading per build, past seasons kept](parts/W96-tournament-reads-one-reading-and-keeps-past-seasons.md): its brief is part of this task, acceptance included.
