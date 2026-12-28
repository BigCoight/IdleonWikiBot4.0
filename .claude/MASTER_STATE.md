# MASTER STATE — IdleonWikiBot 4.0

Control hub. Read this, then `standards/`, then `context/`, before dispatching
anything.

**A worker touching idleon.wiki reads [`standards/wiki_editing.md`](standards/wiki_editing.md)
whole first.** It holds what may be written, how an edit is built on the live
page and checked, and every Cargo, Scribunto and MediaWiki behaviour the wiki
work has met. Wiki tasks are series **W** on the [wiki task board](#wiki-task-board).

**A worker touching game data reads [`context/game/systems.md`](context/game/systems.md)
first.** It says what each of the game's systems is, **what it is not**, and
which repositories hold it. It exists because two systems sharing a word is the
one mistake nothing here catches: an agent asked to merge repositories proposed
joining companions and breeding, which are different systems in different worlds
that the wiki itself carries a hatnote to separate.

## Executive summary

IdleonWikiBot 4.0 extracts Legends of Idleon's game data from the shipped
JavaScript bundle and publishes it to idleon.info and a wiki. It is a complete
rewrite of 3.0 — same data, new architecture, AST-based rather than regex-based.

**Build state: working and clean.** Re-measured 2026-08-31 after Task A52: **165 repositories**, **41,919 rows**, **2,375 tests** all passing in **35 seconds**, `ruff` clean and `mypy --strict` clean over **683 source files**. Rows are counted the way `archive/<hash>/data.json` counts them -- the keyed export -- but off a fresh `export --version 1.20c`, because 1.20c's capture predates Task A47's 15 repositories and holds the earlier 150 and 41,354. The test count grows by one per capture because `test_export.py` parametrises over archived labels.

**Running the tests.** Never the whole suite: a worker runs the test files its change touches and any test that imports them (the maintainer, 2026-10-04). Bare `pytest` is everything, and only the maintainer starts it. While iterating: `pytest tests/test_<what you touched>.py -n0` for one file, or `pytest -m "not archive and not slow"` for 2,350 of the 2,375 in ~15 seconds. Nothing is deselected by default.

**53 captures**, 1.00 to **1.22**, every one with its bundle and its pak. The archive was destroyed on 2026-08-28 and Task A32 recovered more than was lost by asking Steam for old manifests. It is tracked in git (decision 140) -- **372 files** -- with the paks in LFS. Every capture's manifest now records the directory it was extracted into under `extracted_as` rather than a field called `version` that held a hash 46 times out of 51 as it then stood (decision 218), and **53 of 53 resolve to a label through `versions.toml`**.

Counters, re-measured on 1.20c: porting **130 of 159 (82%)**; **tables the game ships that nothing reads 136 of 310**, from 149; asset families **36 of 305**, with **4 answered outright** and awaiting confirmation; save-slot atlas **227 entries across 22 of the reference's 23 literal-index keys**, from 143 across 5; the page-against-bundle value check **973 of 1,070 rules, 0 disagreements** (Task A37 took it from 865).

**Everything the game does not name now carries a verdict** (Task A50; re-measured after Task A52 on 1.20c): **4,103 rows** across save slots, section indexes, slot spans, rule inputs, asset families, dispatch functions and unread tables — **179 confirmed, 2,004 proposed, 0 rejected, 1,920 reached by no route at all**, and the last of those is the ceiling rather than a silence. Confidence is derived from which independent routes agree: **0.9 x 132, 0.7 x 175, 0.4 x 14, 0.2 x 1,675**. `python -m idleonwikibot naming --report`.

On 1.20c: **314 sections**, **18,390 assets** (5,258 named), **1,069 rules** across 57 logic functions, **32 export problems** (the same 32 as 1.20b, list-identical, and the same 32 after Task A47's 15 new repositories), **`_customBlock_` 57 of 237 covered**, images **17,517 catalogued / 14,988 written** into 8 top-level folders, sprites **216 of 219 sheets cut, 590 GIFs, 3 unresolved** -- the three unresolved are *not* new, 1.20b measures the same.

**The game's own code now runs offline** (Task A38). `harness/` evaluates `N.js` in Node over a real save -- **237 rule functions**, against the 57 the deciphered corpus covers -- and reproduces **130 of 353** answers recorded from a live client exactly. Task A39 then put our deciphered rules against those functions: **1,527 agree and 14 differ**, across 337 rules, which is the first real test the corpus has ever had.

**Four real cloud saves are committed** under `outside_data/`, months apart, with 431 of the game's own recorded answers beside them. Task A35 turned on them and is done.

**The archive was destroyed and is now larger than it ever was.** A junction into it was followed by `git worktree remove --force`; seven captures went. Task A32 then recovered **49 builds from Steam**, every one with its bundle *and* its pak — 2.8 GB on disk, tracked in git (decision 140). 1.19, which could never have come back any other way, is among them.

The "4,683 rows" this line used to carry does not reconcile with anything the
export prints: `python -m idleonwikibot export --version 1.19` now reports **27,471 rows
across the 68 repositories**, 17,936 of which are `AssetRepo` and 2,441
`SpecificItemRepo`. The old figure predates several repositories and its
definition is not recorded, so it is dropped rather than adjusted -- guessing
which subset it meant would be inventing a number.

**This job is three things the maintainer asked for in one message:**

1. Restructure and refactor for readability — split long functions and modules.
2. A way to store the split JSONs per version, so one command fetches the latest
   build and compares it to the last.
3. Possibly a small GUI.

**The finding that reordered those priorities:** the four comparison commands
worked, but three of their four inputs were gitignored, and Steam overwrites the
game bundle in place. Old builds cannot be re-fetched, so every patch that landed
before the archive existed permanently destroyed the ability to compare against
it. Task A01 went first, ahead of the refactor, and is **done**: `python -m idleonwikibot
update --label <n>` now reads the installed build, runs the pipeline, files the
capture, and prints what changed since the last one.

**The finding that shrinks the refactor:** only 20 of 530 functions exceed 40
lines. This codebase does not need a sweeping restructure. Four specific places do.

## Active task board

**Two masters (2026-09-27).** This board is the **bot side**: extraction, repositories, models, export, logic, the pipeline. The **wiki side** — templates, modules, Cargo, pages, publishing — belongs to the wiki agent, **whose work branches from `main`** since `32063b3` merged `item-templates-of-our-own`. Its tasks are series **W** on the [wiki task board](#wiki-task-board) below. Where its branch changes bot-side code, the bot side reviews it at merge.

**Numbering.** Live tasks are numbered from 1, and a number is never reused in its
series. Every task before 2026-09-27 is **series A**: Task 116 is `A116`, its brief
`tasks/done/A116-<slug>.md`, its fragment `changes/A116-<slug>.md`. A bare number
is always the current series. When this series is retired it becomes B.

| # | Task | Prompt | Model | Effort | Size | Status | Files |
| --- | --- | --- | --- | --- | --- | --- | --- |


## Task board

Every task is labelled by its kind, each kind numbered from 1, a number never reused within its kind:

| Prefix | Kind |
| --- | --- |
| **W** | Wiki pages and modules |
| **C** | Cleanup: structure, tests, guards |
| **D** | New game data: repositories, facts, features |
| **L** | Reading the game's logic |
| **T** | Tools and the app |

Tasks filed before 2026-11-03 are **series B**: old `W118` is `B118`, and a W number in a file older than that date means B. Two of them run under their old names until they finish, W121 and W115 (branch `task-W115b`). Briefs folded into a task live in `tasks/parts/`, linked from it.

| # | Task | Prompt | Model | Effort | Size | Status | Files |
| --- | --- | --- | --- | --- | --- | --- | --- |
| W121 | [Changelog and History fixes](tasks/W121-changelog-and-history-fixes.md) | — | **Opus** | **medium** | L | 🟢 Running. Changelog/1.26 live 2026-12-16 (real tables and names only, split by area; fixes merged 743dd14a8). **Session archived 2026-12-22.** Its own branch claude/cool-solomon-336660 (kept as keep/w121-cool-solomon) is unmerged (curve-reading clash with Rule/Mode). Its History half is W25's (2026-12-22). Left: #9: regenerate with the new places, year pages, hats, pet links | changelog, History **Absorbs W132** (briefs in `tasks/parts/`). |
| C1 | [Main's checks green: server tests, old builds, stale citations](tasks/C1-server-tests-pin-their-snapshot-and-the-event-box-prize-rule.md) | — | **Opus** | **medium** | M | **First part merged** (`9741ee419`, 2026-12-23; pages identical): six of main's seven failures fixed, the seventh is W26's. Next: the rest of its handoff. Five server-snapshot tests fail on main (`test_server_data` x3, `test_friend_bonuses`, `test_export` TournamentSeasonRepo): they read the archive's newest snapshot and predate the tournament sections; pin a snapshot, name the missing section. `event_boxes`' `rare` prize rule reads null on all 53 builds; find if any build awards it, else drop it from the fact and tables | `tests/`, `core/extract/server_pass.py`, `facts/misc/event_boxes.py` **Absorbs W126, W129 (7 citations left), W133** (briefs in `tasks/parts/`). |
| T1 | [The app: fast screens and links that open](tasks/T1-app-routes-answer-in-under-two-seconds-on-the-real-archive.md) | — | **Opus** | **medium** | M | — **READY.** The real-archive crawler fails after Tasks 37-38: `/find` 8-32 s, `/facts/code?fact=breeding_rules` 25 s, `/label?version=1.22` 12.5 s, changelog pages and one `/facts` 2.2-2.6 s (the run shared the machine). Measure alone, profile, fix each by a kept result, an index or a job with a bar | `core/app/`, `core/export/find_index.py` **Absorbs W130, W131** (briefs in `tasks/parts/`). |
| T2 | [One generated folder, in main's checkout; a branch writes only its own overlay](tasks/T2-one-generated-folder-with-branch-overlays.md) | — | **Opus** | **high** | L | ⏸ **Part A merged** (2026-11-04: one generated folder, overlays, TypeScript newest only). **Part B after W121** (cache compacted on W121's stamp). Compact main's older builds only once every open worktree has merged main. Session archived; resume with `Do task T2, go.` and `continue from .claude/handoff/T2.md` | `idleonwikibot/paths.py`, every generated reach, docs |
| L1 | [Re-derive the saved corpora, split the files over the cap, and propose names for Jelly's save slots](tasks/L1-re-derive-the-saved-1-21-corpus-and-split-the-oversized-files.md) | — | **Sonnet 5.5** | **medium** + `ultrathink` | L | — **Parts 1, 2, 4 and 6 merged** (2026-11-13); sessions archived. Left: Part 5 (21 text fields), which waits on the maintainer because its sweep is gone; the oversized file the split left; two stale `TaskShopDesc.toml` entries. Residue: `tasks/what-is-left-of-the-saved-corpus-and-the-oversized-files.md` | `core/logic/`, `idleonwikibot/` |
| D3 | [The coverage loops](tasks/D3-port-gap.md) | — | **Opus** | **high** | L | ⏸️ **blocked on the developer** — 130/159 ported; **24 of the 29 outstanding read a ragged index nobody has named**, and the logic cannot name them. Its unblocked halves moved to A47 | `repos/`, `models/`, `overrides/` |
| D2 | [Every repository keeps only the rows the game reaches](tasks/D2-keep-only-the-rows-the-game-reaches.md) | — | **Opus** | **high** | L | — **READY** (Task 21 merged). The maintainer, 2026-10-03: `BRuh` in `Module:Breeding/data.json` is a row the game never shows; leave such rows out of every repository, by the rule the code uses. Inventory every repository's reached rows from Task 11's handlers; keep the reached rows, read from code facts; list the dropped ones with a reason. `TerritoryInfo`: 26 of 29 rows (row 14 is the Pet Arena's fight, which gets its own repository; rows 27–28 are beyond `length − 3`) | `repos/`, `core/extract/` |
| C2 | [Commands reorganised and the long tests split](tasks/C2-a-handful-of-commands.md) | [dispatch](prompts/C2-a-handful-of-commands.md) | **Opus** | **high** | L | ⏸ **After W115.** core/wiki split by job and page builders moved to subjects; core's layer order; core/tools audited; 58 commands grouped under a few verbs, finished one-offs retired, old names pointing on; archiving, issue ticks, sandbox deletion and page moves as commands | `core/cli/**`, `docs/` **Absorbs W109** (briefs in `tasks/parts/`). |
| W1 | [Every subject module on Module:GameTable, Cargo only where it is queried](tasks/W1-subject-modules-on-gametable.md) | [dispatch](prompts/W1-subject-modules-on-gametable.md) | **Opus** | **high** | L | ⏸ **Follows W115, subject by subject; Spelunking first.** Modules drawn through GameTable; Cargo stores kept only where another page queries them; one-value Lua functions become published values; each module sandboxed, saved once with a go | `wiki/Module_*.lua`, stores **Absorbs W89, W96** (briefs in `tasks/parts/`). |
| W115 | [Subjects rebuilt on the machinery](tasks/W115-subjects-rebuilt-on-the-machinery.md) | [dispatch](prompts/W115-subjects-rebuilt-on-the-machinery.md) | **Opus** | **high** | L | ✅ **Closed 2026-12-26** by the maintainer; session archived. Its code is on main, and its last commit's Arcade parts came in with W33. The remaining subjects and the Caverns module are C4's. Left to do after W30 merges: compare its ruled pages (list in `.claude/handoff/W115b.md`) with the live wiki on 1.27a and show the maintainer what still differs | `subjects/**`, `repos/**`, `models/**` |
| W8 | [Page fixes from #6 and #9, the slow Alchemy page, unread bonuses and the cavern respawn bug](tasks/W8-page-fixes-from-issues-6-9-and-the-cavern-respawn-bug.md) | — | **Opus** | **medium** | L | ✅ **Done 2026-12-15**, merged; Weekly Battles and Bonuses (gallery totals, Celestial Skulls) live; #6 box 32 ticked | one page at a time |
| W10 | [Jelly Operation slot sources table](tasks/W10-jelly-operation-slot-sources-table.md) | L1 | **Sonnet 5.5** | **medium** | S | ✅ **Done 2026-12-14**, merged and live; Jelly duplicate tables gone, Feverizer fold live, box 5 ticked | `Jelly`, Jelly Operation repo |
| W13 | [Every stat's factors accounted for: the Bits caller's terms and a coverage check](tasks/W13-every-stats-factors-accounted-for.md) | — | **Opus** | **medium** | L | ✅ **Done 2026-11-13**: merged, Bonuses sent (Gaming Bits and the new Black Stars stat), #13 box ticked | `StatBonusRepo`, `core/logic`, `bonus_terms.toml` |
| W14 | [Hidden caps under doublers, and max-level sources from the game](tasks/W14-hidden-caps-and-max-level-sources.md) | — | **Opus** | **medium** | L | — **Merged and live 2026-11-13**; session archived. Sandbox leftovers to clear: Module:{Farming,SushiStation,Minehead,JellyOperator,Max Level}/sandbox (+ /sandbox/data.json), Module:Gaming/sandbox/data.json, Module:Gaming/test (+ /test/data.json), User:BigCoight/sandbox/Hidden Caps (+ Changes). #13: Land Rank Datadigging with an Organic Label; cap notes on Exotic Market, Palette, Sushi, Minehead and Jelly upgrades; a meal max-level table | Farming, Gaming, Sushi, Minehead, Jelly, Cooking |
| W15 | [Formulas, calculators and new tables from #13](tasks/W15-formulas-calculators-and-new-tables.md) | — | **Opus** | **medium** | L | — **Merged 2026-11-13; live except the Caverns Bravery calculator (Module:Caverns/sandbox2), held until the live Module:Caverns reads the 1.25 data shape.** #13: sword damage, Coral Kid upgrade 4, Polytheism; Tempest weapon and ring ranges; Menagerie bits display; observation colours; the Maroon Four question | Caverns, Coral Kid, Elemental Sorcerer, Wind Walker, Menagerie, Research, Gaming |
| W16 | [Gaming bonus rows without text, formula or calculator; items named by the game's filler](tasks/W16-gaming-bonus-rows-without-text-formula-or-calculator.md) | — | **Opus** | **medium** | M | ✅ **Done 2026-11-21**: merged; Module:PerLevel, Module:Bonuses, Bonuses/Alchemy/Item data and the four W7 material pictures live. Held: Module:ItemSource/data.json (main\'s unrelated event-box changes). Was: #13 follow-up: 19 Gaming bonus rows with no text (11 MSA, Bog Log, King Rat Crowns, POiNG, Immortal Snail, Mutation, Gold Nugget, Log Book, Palette Screen On), Bits Per Achievement and Sprout Value placeholders unfilled; plus a check that fails a row without text. **Part 2:** W7 Spelunking materials (`W7item0..3`) show the game's filler name Strung Jewels on Alchemy bubbles; name them from the haul, then the other filler-named items, with a check | Bonuses, Gaming, Items, Alchemy |
| W17 | [#13's new items: icons, max levels, source tables, formulas and defaults](tasks/W17-new-13-items-icons-max-levels-sources-and-formulas.md) | — | **Opus** | **medium** | L | — **Merged and live 2026-12-01 except item 6** (monument chests: sandbox User:BigCoight/sandbox/Monument Chests, held on Caverns 1.25 data; box 30 open). Open: King Doot text in Gold Ball Gain. #13: Wind Walker misc icons; Silver Jellyfish max levels; Kitchen cost reduction sources; Gold Ball gain sources; Bits per Achievement explained; monument chest level formulas (Caverns hold); Tuttle Card source; Minehead level 1 cost by default | Wind Walker, Menagerie, Cooking, Arcade, Gaming, Caverns, Cards, Minehead |
| W18 | [#13's latest items: Guild Bonuses text, card drop formula, Gaming wording, chips labels, Tuttle on Trapping, Coral Kid transmute, Megalodon trophy](tasks/W18-guild-cards-gaming-sushi-trapping-coral-megalodon-from-13.md) | — | **Opus** | **medium** | L | ✅ **Done 2026-12-14**, merged and live; its Gaming Bonuses lines go out in the 1.26 Bonuses send from main | Guild Bonuses, Cards, Gaming, Sushi Station (+ every card layout), Trapping, Coral Kid, Fishing Minigame |
| W19 | [1.26's new systems: Daily Gifts, the Resource Fund and Ore Munch](tasks/W19-daily-gifts-resource-fund-and-ore-munch.md) | — | **Opus** | **medium** | L | ✅ **Done 2026-12-14**, merged and live (Daily Gifts, Ore Munch, Resource Fund); corrections from a wiki editor moved to W21 | Daily Gifts (new), Resource Fund, Ore Munch, Bonuses |
| W20 | [1.26 data send, and what the update broke](tasks/W20-1-26-data-send-and-what-the-update-broke.md) | — | **Sonnet 5.5** | **medium** | M | ✅ **Done 2026-12-14**, 30 data pages, 46 pictures and 10 animations live; Arcade and Caverns data held (W21 / W115) | Construction, Monsters, Cards, Vault, Event boxes, Changelog |
| W21 | [#13's newest items and the Caverns hold](tasks/W21-caverns-hold-fountain-prisma-exalted-snail-mail-and-card-chances.md) | — | **Opus** | **medium** | L | ✅ **Done 2026-12-16**, merged (32b1731f2) and live; Module:Talent/data.json (Stamp Bonus Multi) not sent yet. #13 boxes 13, 30, 40–47: Caverns data to newest, sword and chest calculators, Fountain, Snail Mail, Slabby Research, Prisma, Exalted, card chances, Luminous Shell icon | Caverns, Gaming, Spelunking, Alchemy, Stamps, Cards |
| W22 | [1.26 leftovers: Worlds page errors, the picture plan's two bugs, what Module:Bonuses doesn't show](tasks/W22-worlds-notes-picture-plan-and-bonuses-display.md) | — | **Sonnet 5.5** | **medium** | M | ✅ **Done 2026-12-14**, merged and live | Worlds, wiki-files, Bonuses |
| W23 | [#14: Rift skull calculator, Ore Muncher names and EXP, Daily Gifts by gift type, Candle odds; the parallel export crash](tasks/W23-rift-skull-calculator-ore-muncher-names-and-exp-daily-gift-groups-candle-odds.md) | W21 (Ore Muncher items) | **Opus** | **medium** | L | ✅ **Done 2026-12-16**: Rift skulls with Drop Rarity, candle odds, gifts by set and the parallel export are live or merged; Ore Muncher names and EXP unblocked; Daily Gifts today-tick gadget (12-week dated rows) in sandbox | The Rift, Ore Muncher, Daily Gifts, Glimmerwick Candle, export |
| T3 | [Sends stop on new problems, unread game data and a stale picture index](tasks/T3-sends-stop-on-new-problems-unread-game-data-and-a-stale-picture-index.md) | — | **Opus** | **medium** | M | ✅ Done 2026-12-16, merged (019e1a43d) | wiki-update, changelog, wiki-pictures |
| T4 | [Cut player, weapon, helmet and skill sprites into named animations](tasks/T4-cut-player-weapon-helmet-and-skill-sprites-into-named-animations.md) | — | **Opus** | **medium** | M | ✅ Done 2026-12-17, merged (96c5080f5) | sprites, store, images |
| D4 | [Read the 1.27 event update (ten refused code facts)](tasks/D4-read-the-1-27-event-update-ten-refused-code-facts.md) | — | **Opus** | **medium** | M | ✅ Done 2026-12-19, merged | facts, event shop, arcade, glimbo, worship data |
| T6 | [Make a full update run take minutes, not an hour](tasks/T6-make-a-full-update-run-take-minutes-not-an-hour.md) | — | **Opus** | **high** | L | ✅ Merged 2026-12-23 (9633fd94c). 1.27a without wiki reads: from scratch 55:13 to 10:19, one repository edited 3:17 to 3:34. `facts-history` ran on main 2026-12-23. Its overlay is deleted | update steps, export cache, changelog, slow facts |
| T5 | [Code reads survive the minifier renaming names](tasks/T5-code-reads-survive-the-minifier-renaming-names.md) | — | **Opus** | **high** | L | **Ready** (after D4 merges): parameters by position, locals renamed and outer aliases resolved in the canonical tree, rules compared canonically; replaces `as_read` | `core/logic/canonical.py`, `core/extract/rule_expressions.py`, `facts/`, changelog |
| C3 | [Data page diffs show only real changes](tasks/C3-data-page-diffs-show-only-real-changes.md) | — | **Opus** | **medium** | M | ⏸ Filed 2026-12-19, held by the maintainer | data page writer, Slab, ItemSource |
| W24 | [Gift Codes' availability and the Portal Requirements separator](tasks/W24-gift-code-availability-and-the-portal-table-separator.md) | — | **Sonnet 5.5** | **medium** | S | ✅ Merged 2026-12-22. The three wiki writes are live. Left: real dates once `docs/steam-manifests.md` lists 1.26 and 1.27. #14's two Arcade boxes are W33's | Daily Gifts, Portal Requirements |
| W25 | [Design the History section from the sandbox](tasks/W25-design-the-history-section-from-the-sandbox.md) | — | **Opus** | **high** | L | ✅ Signed off and merged 2026-12-22. Built by W27 to W30 and L5 | History, `core/wiki/`, `history-design.md` |
| W27 | [History's data, on the present machinery](tasks/W27-history-data-on-the-present-machinery.md) | — | **Opus** | **high** | L | ✅ Merged 2026-12-23 (5cd420029), The Slab on the changelog included. Data not on the wiki: sent by W30 | `core/wiki/history/`, `changelog_store.py`, `renamed.py`, `wiki_changes.py`, History subjects |
| W28 | [The History timeline, drawn on the wiki](tasks/W28-the-history-timeline-drawn-on-the-wiki.md) | — | **Opus** | **medium** | M | ✅ Merged 2026-12-23 (fdc83e4c5). In the sandbox (`User:BigCoight/sandbox/History Timeline/`); released by W30 | `Module_History.lua`, `Template_History` |
| W29 | [Changelog and History entries added by hand](tasks/W29-changelog-entries-added-by-hand.md) | — | **Opus** | **medium** | M | ✅ Merged 2026-12-23 (d48f49008). The changelog half is live; the History half ships with W30 | `Module_Changelog.lua`, `Template_Changelog`, `changelog_notes.py` |
| W30 | [The early builds' page names, and History's release](tasks/W30-early-build-names-and-the-history-release.md) | — | **Sonnet 5.5** | **medium** | M | ✅ Merged and live 2026-12-25: 227 builds' changelogs and History sent, 2,533 articles call History. Merged again 2026-12-27 with the re-send: names for ids, no code or fillers, rows an older build already held left out one by one (3,632 of 50,066; live and merged a third time 2026-12-27), articles showing their three newest builds. 1.27a's facts reread on main. Left: a dead "New on this build" link on Changelog/0.1.75/Areas/Cards; Smithing/Anvil Tab 2 near the include cap; History pages not split by size; no History for dungeon items. Left, each needing a go: the unused `Module:Changelog/EA …` data pages and the sandbox `/test` pages. Dates of 1.25 to 1.27a recorded 2026-12-23 | `wiki_build_names.py`, `wiki_history_calls.py` |
| L5 | [Changelog drafts from the game's logic](tasks/L5-changelog-drafts-from-the-games-logic.md) | — | **Opus** | **medium** | M | ⏸ **After L2's formula parts are on main.** Holds up nothing | `logic_drafts.py`, `core/cli/logic.py` |
| W31 | [Skull bonuses, card set tiers, and the skills an EXP bonus reaches](tasks/W31-skull-bonuses-card-set-tiers-and-the-skills-an-exp-bonus-reaches.md) | — | **Opus** | **medium** | M | ✅ Merged 2026-12-24 (`f01da8aa9`); its pages have been live since 2026-12-23 (#14, three boxes) | Rift, Cards and Legend Talents: facts, repositories, subjects, modules |
| W26 | [Every hidden cap in the game's bonus groups, noted where players see the bonus](tasks/W26-every-hidden-cap-in-the-games-bonus-groups.md) | — | **Opus** | **high** | L | **MERGED and live** 2026-12-26, with issue 14's fixes 2026-12-27 (both boxes ticked): Hidden Caps lists 79 caps. 1.27a's facts reread 2026-12-27. Left: `facts-history` at night. Picked 2026-12-23: every new note but Killroy and the Prehistoric Set (to L4), Prisma ones too, none for penalties held off zero | `facts/plumbing/rules/`, `core/bonuses/`, `views/`, Bonuses and the systems' subjects |
| L6 | [Trace the bugs of issue #2, Part 7, in the game's code](tasks/L6-trace-the-bugs-of-issue-2-part-7-in-the-games-code.md) | — | **Opus** | **medium** | M | ✅ Merged 2026-12-23: six write-ups in `.claude/context/state/issue-2-part-7.md` and a correction to Part 6's Baby Boa. Posted to issue #2, boxes ticked | write-ups only |
| L4 | [Find where the game's text and its code disagree](tasks/L4-find-where-the-games-text-and-code-disagree.md) | — | **Opus** | **high** | L | **Merged** 2026-12-24 (`659a9c89e`): the full run, 168 confirmed code faults ranked for the developer, nothing posted. Four Bonuses texts (Spelunking elixirs) wait for the next Bonuses send. Left: the maintainer's word on Profoun-tain and RNG Oxidizing Layer, and the issue 2 drafts. Checks from known bug shapes, then agents read every bonus; a pilot against issue #2's known bugs is shown first | `core/bonuses/`, `overrides/names/text_effect.toml` |
| W32 | [Plushie pictures, the statue calculator's Enchant Chance, and where each Lens comes from](tasks/W32-plushie-pictures-statue-chances-and-where-lenses-come-from.md) | — | **Opus** | **medium** | M | ✅ Merged and live 2026-12-25, tooltips included. Left: its night runs (`handoff/W32.md`), and the bonus lists drop a grid square's lens count (Research's bonus table) | Daily Gifts, Royal Guardian and Research: facts, repositories, subjects, modules |
| W33 | [Arcade shop bonuses with Guppy](tasks/W33-arcade-bonuses-with-guppy.md) | — | **Opus** | **medium** | S | ✅ Merged and live 2026-12-25. 1.27a's facts reread; its fact history at night. `task-W115b` will conflict in the Arcade files. #14's two Arcade boxes: new with 1.27's Guppy, not #13's older Spirit Reindeer columns. Built in `db409723b` on `task-W115b`; taken out of W115's batch to go live by itself | Arcade: facts, repositories, subject, module |
| W34 | [Where divinity links come from, and a drop rate calculator on Coins](tasks/W34-divinity-link-sources-and-the-drop-rate-calculator.md) | — | **Opus** | **medium** | M | ✅ Merged and live 2026-12-27, both boxes ticked. 1.27a's facts reread on main. #14's two boxes of 2026-12-26; its hidden caps boxes are W26's, its changelog link box W30's | Divinity, Coins: facts, repositories, subjects, modules |
| W35 | [History rows a reader can compare, on every page](tasks/W35-history-rows-a-reader-can-compare.md) | — | **Opus** | **high** | L | 🟢 Running. First part merged 2026-12-29 and live (`Module:History`, 139 data pages): Salt Lick, Stamps, Ninja Knowledge and Jade Emporium costs, renames, new rows. Next: 41 cost systems, one value listed several ways, wrong names and raw columns, the two checks. **Do not send the full History output from main:** a full build differs from live on some 300 pages, in places for the worse (pictures, per-level numbers, item links); cause not found | `core/wiki/changelog_page/`, `core/wiki/history/`, `Module_History.lua`, cost declarations |
| L9 | [Trace the newest bugs of issue #2 in the game's code](tasks/L9-trace-the-newest-bugs-of-issue-2-in-the-games-code.md) | — | **Opus** | **medium** | M | ✅ Merged and posted 2026-12-27, seven boxes ticked; the event pet stays open (the server's side can't be read). The seven boxes of 2026-12-26, Spelunking's shadow strikes, and Coral Kid's volcano giving the wrong minor link. The Prisma and Stamp Tramp box is answered and ticked | write-ups only |
| L7 | [Trace the bugs of issue #2, Part 8, in the game's code](tasks/L7-trace-the-bugs-of-issue-2-part-8-in-the-games-code.md) | — | **Opus** | **medium** | L | ✅ Merged 2026-12-25: 20 write-ups posted to issue 2. Two need more: the screen that shows "QuadillionQuadillion", and the server's ballot time zone. Twenty boxes; L4's findings and the Sailing EXP draft answer some already | write-ups only |
| L8 | [Trace the bugs of issue #2, Part 9, in the game's code](tasks/L8-trace-the-bugs-of-issue-2-part-9-in-the-games-code.md) | — | **Opus** | **medium** | M | ✅ Merged 2026-12-25: ten write-ups, seven settled, one in part (Wurm Highway), two not (Spelunking's missing hole, the rift freeze). Posted to issue 2, the seven settled boxes ticked. Part 10 (two change requests) written up, posted and ticked too | write-ups only |
| C4 | [The whole codebase readable and maintainable by a person](tasks/C4-clean-the-whole-codebase.md) | — | **Opus** | — | XL | **Halted by the maintainer 2026-12-27; continue only on their word.** Example system (Atom Collider): `claude/c4-example-178b0e`, one commit, unfinished. Unused code: `claude/c4-dead-code-73a862`, five commits, 1,960 lines out, not yet compared or checked; its table of commands to decide is uncommitted in worktree `task-w33-436d1b`. Nothing merged. `test_subject_shape` fails on main: events, anvil, item recipe and sailing hold 1 or 2 more hand-coded places than listed; the clean-up rewrites them. One example system through all four layers first, shown to the maintainer. The master runs it with agents: remove and move, clean by area, read as a person. Takes in C2 and W115's remaining subjects | all code |
| L3 | [Trace the bugs of issue #2, Part 6, in the game's code](tasks/L3-trace-the-bugs-of-issue-2-part-6-in-the-games-code.md) | — | **Opus** | **medium** | L | ✅ Merged 2026-12-22: 23 write-ups in `.claude/context/state/issue-2-part-6.md`, 2 not settled by the code. Left: posting to issue #2, with the maintainer's go in its session | write-ups only |
| L2 | [The game's logic on the wiki, named, by system, with its changes](tasks/L2-the-games-logic-on-the-wiki.md) | [dispatch](prompts/L2-the-games-logic-on-the-wiki.md) | **Opus** | **high** | L | ⏸ **Paused** (`wt-W94`), resumes after the cleanup. | logic export, new subject modules and data pages, `logic_ids.toml`, History |


Effort: S under an hour, M a session, L more than one session.

**Order matters.** 01 defines the storage the others build on; 02 and 03 would be
redone if attempted first. 04 is independent and can run in parallel. 05 produces
the renderer 07 serves. 07 is the app the maintainer asked for on 2026-08-24, and
is now done.

### Task A07 is done

Built `app/` (a stdlib `http.server` app: `build_status.py`, `crossref.py`,
`views.py`, `server.py`) and `core/app/templates/` (jinja2), wired in as
`python -m idleonwikibot app`. Verified live against the real archive and the installed
1.19 build in a browser -- changelog (1.18→1.19 matches the CLI's own 278
changed rules, 5/61 repositories), rule browser (997 rules, residue filter
narrows correctly), data browser (61 repositories, 24,261 rows, the new
data↔logic cross-reference links 34 of 61 repositories to at least one rule).
475 tests (32 new), clean over the 34 files this task touched or added.

Both of the brief's own open questions were answered by the maintainer on
2026-08-26 (no minified source in the rule browser; yes, build the data↔logic
link) -- and two more surfaced while building that the brief had not
anticipated, both approved the same day: `logic.rules.RuleRecord` replaces
`_rules.json`'s bare-string rule with `{formula, calls, state, params}`,
because Uses/Reads/Inputs were never actually persisted (only ever rendered to
markdown prose); and `jinja2`, declared in `requirements.txt` but imported
nowhere until now, is used as originally planned rather than swapped for
something else. Full reasoning for all four in `tasks/done/A07-local-app.md`'s
"Open questions" section.

**Not yet numbered.** Another worker (Task 4, porting) was live in the tree at
the same time these were decided; `decisions_log.md`'s own instruction for that
case is to report rather than claim a number, so they are not yet in
`decisions/app.md`.

**One outstanding item this surfaces, not this task's to close:** 1.19's
archived `rules.json` still predates `RuleRecord` (it was captured before this
task ran), so the rule browser currently shows "This capture predates
Uses/Reads/Inputs" for it -- handled gracefully, not a bug, but re-running
`logic --markdown` and re-capturing 1.19 would show the new fields. Folds into
the existing "re-capture 1.19" item below, which was already waiting on Task 4
landing its first porting batch.

**Ordering hazard, resolved.** 03 and 06 both touched `logic/diff.py`; 06
landed first (decision 49) and taught it to normalise both sides so its
reformat cannot masquerade as a game change (decision 40), then 03 moved the
*finished* module -- canonicaliser and all -- into `diff/logic.py` and
`diff/canonical.py`. The `_residue.json` sidecar Task A07's rule browser reads
is untouched by either.

**07 is not blocked on 06, but is much less useful before it.** The rule
browser's residue filter has nothing to filter on until 06 lands (06 is done).

### Task A01 is done

The three things the 2026-08-24 review found outstanding have been closed, and
the review was right about all three.

1. **Tests: 321 → 341.** `tests/test_archive.py` is 18, and `tests/test_diffs.py`
   gained 2 for the key change in `export/diff.py`. They cover capture, an
   uncaptured artefact recorded as `null` rather than `0`, a version with no
   bundle hash, a label held by a different bundle, re-capture replacing in place,
   the no-op re-capture, `--force`, capture-order ordering with labels that sort
   backwards, a missing artefact naming the command that writes it, the blob store
   refusing two pictures under one hash, and the round trip with `sections/` and
   `exported/` deleted.
2. **Git repository: created.** One commit on `main`, no remote, nothing pushed.
   Not the two of decision 35 — the maintainer decided mid-task that the archive is local
   (decision 50), which supersedes the storage half of 25, 34's first clause and
   35 entirely. The archive commit was made, then dropped and its objects pruned;
   the repository is 300.79 KiB.
3. **The board was not updated.** This is that.

`ruff` and `mypy --strict` are clean, mypy now over 228 files rather than 207 —
`store`, `logic` and `export` were added to the `files` list (decision 36), which
closed a gap where `coding_style.md` claimed a coverage `pyproject.toml` did not
have.

Verified against the real pipeline, not only fixtures: 2.32 re-extracted, all five
versions captured, the blob store seeded with 16,232 images, and `changelog`
producing the 1.18 → 1.19 report — 5 of 61 repositories changed, 13 rules changed,
3 rules added, and the asset comparison correctly refusing to run because 1.18 has
no asset list.

**One thing was found and deliberately not done.** 93 historical bundles are still
on disk in `codefiles/`, back to May 2021. Back-filling them is possible and will
never be cheaper, but it is hours of pipeline, ~650 MB of working tree, no assets
for any of them, and many will fail to build against today's models. Decision 37
makes it a separate task rather than a clause in this one.

### The port gap is measured now: 82% ported, and the rest is blocked

**Task 4's porting is finished, in the only sense it can be**: every
repository that can be ported from the fork is ported, and the 29 that remain
each wait on something nobody has answered. 130 of 159 -- 82% -- from 75 (47%)
when the task started.

The batches, in order: the six item leaves plus `SpecificItemRepo`, decision
58's enemy group, six structured-section repositories, eight nested-section task
and shop tables, four that read two sections, nineteen leaves, the NPC group,
seven more leaves, and the four aggregators. Released as 4.12.0 through 4.20.0.

**The scope widened on 2026-08-26.** The maintainer: port everything that is not
blocked; the blocked ones wait on the developer question list. Measured across
the 85 then outstanding, **only 20 were blocked on anything** -- 18 ragged-section
repositories whose indices nobody has named, and 2 more behind them. The other 65
needed no answer anybody was waiting for. "Hand-work" in this tracker has only
ever meant `tools/port --write` cannot emit it, which is a statement about the
generator's one supported shape, not about the difficulty of the port.

Batches are branched, verified, merged and released one at a time (decision 135:
there is one working tree, so a long-held branch blocks every other task).

**There are two 3.0 trees on disk.** `Desktop/IdleonWork/IdleonWikiBot3.0` is the maintainer's
own, 120 repositories, stopped at the 2.28 era.
`Desktop/IdleonWork/IdleonWikiBot3.0-master` is the fork, 165 repositories, current, and a **strict
superset** -- `set(own) - set(fork)` is empty. `reports/still-to-port.md` was always
generated from the fork; the earlier gap analysis used the maintainer's tree. Decision 53 makes
the fork the source and the denominator.

| | 2026-08-25 | item batch | enemy group |
| --- | ---: | ---: | ---: |
| Fork repositories | 165 | 165 | 165 |
| 4.0 repository classes | 61 | 68 | **78** |
| Ported under the same name | 54 | 61 | **70** |
| Renamed, evidenced by a shared section | 4 | 4 | **5** |
| Dropped under decision 3 | 5 | 5 | 5 |
| **Outstanding** | 102 | 95 | **85** |
| **Coverage** | 58 of 160 -- 36% | 65 of 160 -- 41% | **75 of 160 -- 47%** |
| New in 4.0, no source counterpart | 3 | 3 | 3 |

**`ItemRepo` is 14 repositories away, from 19.** Measured through its whole
dependency closure, which is 38 repositories including itself; five of the ten
just ported are in it. The NPC group -- `NpcRepo`, `NpcHeadRepo`, `NpcNoteRepo`,
`QuestNameRepo` -- is now the thing in the way, along with `SourceRepo`,
`AnvilRepo`, `VendorRepo`, `GemShopRepo`, `PostOfficeRepo`, `TaskUnlocksRepo`,
`CustomSourceRepo`, `ItemSetRepo` and `SlabItemSortRepo`. That is the next batch.

**The enemy group was verified row by row against 3.0's own 1.19-era export.**
Four of the ten are identical -- `DropTableRepo` over 49 keys, `SubTableRepo`
over 44, `DungeonEnemyRepo` over 49, `MapPortalsRepo` over 327 -- and every
difference in the other six is a placeholder key 4.0 deliberately does not key
(decision 9), a recorded decision, or a 3.0 defect. The full table is in
`state/port.md`.

Three things it found and fixed: the game splices **26 drops** into its tables
after load and 3.0 carried 22 of them, four attached to the wrong monster;
3.0 discarded **19 of 122 boss attack damage values** to name collisions; and six
monsters were published linking to `Blank`, a monster that does not exist.

**Why the tracker missed them.** `reports/still-to-port.md` recorded what the
auto-generator *tried and could not prove*, not what is missing. Measured by
instrumenting `survey`: of 165 candidates it recorded 38 and dropped **127 before
any record** -- 51 already ported, 34 with dependencies, 12 reading two sections,
17 with non-flat sections, 6 with no section, 4 with an unresolvable alias. It was
stale in the other direction too: three of its 38 entries had already been ported,
because its already-ported test matched *model module stems* and two 4.0 files hold
two repository classes each.

**Three claims in the earlier analysis were wrong**, and all three are the same
mistake -- a plausible reading asserted without checking:

- "26 entries name repositories that exist in neither tree." All 39 exist in the
  fork. The generator cannot emit a name that is not a file in its source.
- "`EnemyRepo` -> `MonsterRepo`?" No: `EnemyRepo` is a nine-dependency aggregator.
  `MonsterRepo` is `EnemyDetailsRepo`, verified by 18 matching fields.
- "`PostOfficeRepo` -> `PostOfficeUpgradeRepo`?" No: `PostOfficeUpgradesRepo`
  already exists in the fork under that exact name, and `PostOfficeRepo` reads a
  different section entirely.

The tracker now refuses to be guessed at: a rename must name a 4.0 repository that
exists and that reads a section the source repository read, or
`tools/port_coverage` raises instead of rendering.

**The fork is a superset by repository, not by field.** Measured across the 145
models both trees share, exactly one is poorer in the fork: `NpcHead`, which lost
`birthWeight`, `starSign` and `mothersMaidenName` -- the three fields decision 4
keeps by name. `NpcHeadRepo` must be ported from the local 3.0 tree, and the tracker
says so on the row.

### Residue sweep, 2026-08-25

Audited every task against its actual state rather than its board row. What the
runners left behind:

**Done, and the board now says so.** Tasks A01 and A06 both still carried
"Status: unblocked" in their briefs. Fixed, with what each left behind.

**Blockers that had already cleared.** 02, 03 and 05 were still marked "after 01";
07 was "after 01, 05"; 08 was "after 02, 03, 04, 06". 01 and 06 are done, so 02,
03 and 05 are **ready now**, 07 waits only on 05, and 08 waits on 02, 03 and 04.

**One new task spawned: 13**, back-filling the 93 historical bundles. Decision 37
identified it and said explicitly it was its own task rather than a clause in 01.

**One finding folded into 08 rather than spawned.** Five files break
one-repository-per-file and one-model-per-file. It is five files, so it does not
deserve a board row, but it is not only style: `core/tools/port/port.py` matched on model
module stems and those doubled-up files made it report three ported repositories
as outstanding.

**One stale number killed.** Task A07's brief still described "4,683 rows". The
executive summary already recorded that figure as irreconcilable with anything the
export prints and dropped it; the brief had not caught up.

**Nothing left in the code.** No `TODO`, `FIXME`, `XXX` or `HACK` anywhere in the
tree. Tests, ruff and mypy all clean.

**The one thing a worker cannot fix.** Tasks A06, 4 and A10 are **entirely
uncommitted** — 49 changed or new files in the working tree, against three commits
in `git log`. `archive/` is gitignored and has no second copy, so the working tree
is currently the only copy of three tasks' work. See the questions below.

### Running tasks in parallel

Work out overlap from the **import graph**, not the Files column. Two tasks that
name different files still collide if one is rewriting an API the other builds on.

**Task A06 landed on 2026-08-25**, so the restriction below has lifted; it is
kept because **Task A11** inherits it almost exactly. While a `logic/` task is in
flight it owns all of `logic/` — `diff.py`, `rewrite.py`,
`report.py`, the new `simplify.py` and `residue.py`, and `tests/test_logic.py`. The
consumers that matter:

```
cli.py           -> diff.sections/.assets/.logic/.data, logic.markdown, logic.report
store/report.py  -> diff.logic.diff_rules, diff.sections, diff.assets, diff.data
store/capture.py -> logic.rules.RULES_FILE
logic/markdown.py-> logic.rules.rules_of, .write_rules
tools/*.py       -> logic.dispatch.branches_of
```

**Rewritten after Task A03.** All four comparisons now live in `diff/`, and the
`_rules.json` reader and writer moved to `logic/rules.py` rather than to
`store/` -- measured, `store/` only ever wanted the filename and the comparison,
while `logic/markdown.py` writes the file as part of the pipeline's own output.

| Alongside 06 | Verdict |
| --- | --- |
| **09** port gap | **Safe.** Nothing in `repos/`, `models/`, `core/tools/port/port.py` imports `logic/`. |
| **10** identification | **`scenes.mbs` is done and 06 has landed**, so the hold on the evidence-mining rounds is lifted. What 10 touched in `extract/` is `pak.py` and a new `scenes.py`, which is the seam with 04 — see below. |
| **04** runner split | ✅ **done**. |
| **02** cli package | **Now safe** — 06 landed and added its CLI surface. |
| **03** diff package | ✅ **done**. |
| **05** changelog | **Now safe** — `store/report.py`'s dependency on `diff.logic` (was `logic.diff`) has settled. |
| **07** | Waits on 05. **08** waits on 02. |

Among 04, 09 and 10 themselves: 09 and 10 touch different files inside `tools/`
and `docs/`, which is fine.

**The 04/10 seam hit exactly as predicted, and was caught in time.** Task A10
committed a fourth pass (`_extract_scenes`, using its new `extract/scenes.py` and
`extract/pak.py`'s `scene_table()`) to `extract/runner.py` on `main` while Task A04
was already mid-flight, working from a read of the pre-Task-10 file. Task A04's
worker caught the drift via `git status`/`git log` before writing anything to
disk that would have overwritten it, and redid the split against the
post-Task-10 file: four passes now, `extract/scene_pass.py` alongside
`resource_pass.py`, `assets_pass.py` and `sections.py`, all the same shape.
Verified byte-identical against a real `extract --version 1.19` both ways —
against the checked-in `sections/1.19` and against a second extraction run from
the pre-split code in a scratch worktree. The near-miss is worth naming for
whoever runs the next parallel pair: the warning in this file said the seam was
coming and it still needed a live `git status` to actually catch it.

**Tasks A11 and A12.** 11 owns `logic/simplify.py`, `logic/rewrite.py` and
`logic/residue.py`, so it conflicts with anything else in `logic/` -- which
`diff/canonical.py`'s `normalise`/`unbracketed` now sit outside of, since 03
moved them out of `logic/diff.py`. 11's output change still has to keep
passing that canonicalisation, wherever it lives; the file just moved. 12 is
disjoint *unless* its open question 1 is answered "rewrite the bodies", which
would put it in `logic/` too. **Run 11 before 12.** Both are safe alongside 09.

### Task A03's diff-package split

Done 2026-08-25, and it hit the same seam-detection story Task A04 did, in the
other direction: `logic/diff.py` had grown from the 374 lines the brief quoted
to 600 by the time this task ran, because Task A06 (which had to land first,
decision 49) added a ~250-line notation canonicaliser. The brief's own
`tokens.py` rationale -- self-contained, fiddly, reusable -- was extended to a
second new module, `diff/canonical.py`, to keep every file in the package
under 250 lines. `write_rules`/`rules_of`/`load_rules`/`RULES_FILE` went to a
new `logic/rules.py` rather than `diff/` or `store/`, the brief's two guesses:
measured by grep, only `logic/markdown.py` calls the writer, and `store/`
wants only a filename constant and the actual comparison. Full reasoning for
all three findings, plus the render-signature question the brief explicitly
asked the worker to decide, is in `decisions_log.md`, "Task A03 — the diff
package, worker's findings".

**One thing this task found and did not fix.** `logic-diff 1.18 1.19` now
reports 278 changed rules rather than the long-quoted 13 -- not a regression
(the canonicaliser moved verbatim), but decision 52's named boundary finally
showing up in a live command: the archive's 1.19 capture is in the
post-Task-06 rule format, 1.18's is not, so the 260 structurally-reformatted
rules read as changed until both sides are re-run through the current
pipeline. 1.18's bundle is not gone -- `idleon1.18.txt` is in the 3.0 fork's
`codefiles/` -- so re-capturing it is possible; it just was not this task's
job. Sharpens the existing "Re-capture 1.19 after Task A06" item below: it is
now visibly wrong in a command output, not only in the archive's stored form.

#### The hazard that has already bitten us

Every worker's steps 3 and 6 write to `context/decisions_log.md` and this file.
Two concurrent workers both appended a decision numbered **46** on 2026-08-24, and
it took a later audit to catch it. Four workers will do worse.

With more than one worker running, **the decisions log is the architect's to
write.** Workers report their decisions and reasoning; the numbering is assigned
once, in one place. A worker that must write it directly should append under a
clearly marked heading rather than claiming a number.

### Deliberately not in scope

- `extract/evaluate.py` (512 lines) and most of `logic/rewrite.py` (480). One
  method per syntax node — long because the grammar is, cohesive, readable top to
  bottom. Splitting them spreads one subject across files for no gain.
- ~~`core/tools/port/port.py`~~ — **no longer out of scope, and `survey` is no longer the
  worst function in the tree.** Task 4 split it into `candidates` / `_spec` /
  `_only_section` / `_model_of` / `_mapping` / `_key`: **104 lines and 37 branches
  became 52 and 7**, and decision 55 answers Task A08's first open question — it is
  not throwaway. `tools` is now in mypy's `files` list, closing the gap decision 36
  left open (241 files, clean).

  Two long functions remain there and are **deliberately** left, both flat
  template-writers rather than logic: `emit` (81 lines, 16 branches, unchanged) and
  `port_coverage.render` (76 lines, 7 branches). Task A08 may disagree; the
  measurement is here so it does not have to re-take it.

**The following are no longer out of scope.** the maintainer put them on the board on
2026-08-25:

- The unported repositories — **Task 4**, and there are far more than 39.
- 325 unidentified asset families, 24 unknown ragged indices, ~~`scenes.mbs`~~
  (done, 318 files named) and the three suspected fork off-by-ones (deferred by
  the maintainer, still open) — **Task A10**.

## Found on patch day -- both fixed by Task A45

Task A43 turned these up and left them, because a patch day that also changes the
code cannot say which of the two moved a number. Both are fixed on `main`.

**Bare `logic` did not honour Rule 4.** `bundle_for` skipped its own resolver
when no label was given, so the newest capture was never asked for and
`cli/logic.py` fell back to the bundle's short hash -- then hunted
`generated/sections/<hash>`. It now says *"no --version given; using the newest
capture: 1.20c"* like the other five. **`extract` shares `bundle_for` and gets
the same fix**, which is what the question about it was: it wants the newest
capture for the same reason, and nothing in it wanted the installed build by
default. Its error message went too -- it suggested `extract --version <hash>`,
which would have created the directory under a hash and made the mess permanent.
See decision 191.

**`sections-diff` named a build the caller did not type.** Fixed by giving
`diff_manifests` the labels, like the other three. **The interesting half was
the manifest and it is reported now**: a manifest recording a version that is
not the label it lives under says so on the report, because
`generated/sections/1.20a/_manifest.json` records itself as `25daf0ee63c5` and
nothing else would have told anybody. See decision 190.

## Questions outstanding

None open. Settled questions and their answers are in `.claude/archive/answered-questions.md`, which agents do not read.

## How a brief is written — decision 107

**A brief is a spec, not a record.** It says what to build, what is already
decided, and what "done" means. Everything else is requested, not assumed.

Target **under 1,200 tokens**. Past that, something in it belongs somewhere else.

### The four parts, and nothing else

1. **What and why** — a paragraph. The finding that motivated it belongs in
   `context/state/findings.md`, not here.
2. **What to build** — the spec, with the measurements that are the verification
   target. Exact numbers stay; they are what the worker checks itself against.
3. **Already decided** — decision *numbers*, not restated reasoning.
   `Decisions 60-64 settle the forks; do not reopen them.` One line.
4. **Acceptance** — testable statements.

Then a short **"if you need more"** index: where the detail lives, so the worker
fetches what it hits rather than reading what it might.

### What stops going in

| Out | Where it goes |
| --- | --- |
| Reasoning behind a settled decision | `context/decisions/<subject>.md`, which the worker already reads |
| The rejected alternatives and why | Same. A brief says which route won |
| "What was built" / "Done, measured" reports | The commit message, and `context/state/` |
| Answered open-question tables | The decision that answered them |
| Out-of-scope inventories | One line naming them, not a table row each |
| Quotes framing a request | The instruction itself, in one line |

**The duplication this fixes is mine.** Decision 102's rejected-routes table was
written into both the decision and Task A08's brief, in the same sitting. The
worker reads both. That is the same mistake as the dispatch prompt restating
`standards/coding_style.md`, one layer up.

### What must not be cut

- **Exact measurements the worker verifies against.** 195 sites, 264 rules, 96
  references -- these are acceptance criteria wearing plain clothes.
- **Named traps.** "This probe also matches `* 1.5`, so the real count is lower."
  A trap costs two lines and saves a wrong result.
- **The firewall between provable and inferred**, wherever a task has both.

A brief that has been compressed until a worker has to guess has not been
compressed, it has been damaged.

### A worker may write one, unnumbered

The template's step 7 lets a task write a brief for residue it found and cannot
do. It carries the same four parts and the same bar as any other, plus two rules
the architect enforces on merge:

- **No number.** The file is `<slug>.md` and the architect numbers and renames
  it. Decision 95's hazard is the reason -- a live worker cannot know what is
  free, and 46 was claimed twice. **Task A60 numbered its own 61 and got away with
  it**, which is the near-miss rather than the precedent.
- **A measurement, not a hunch.** 60's residue brief carried 551 of 691 and
  63 of 63; that is why it was worth keeping. The architect declines one that
  cannot show its numbers, and the finding goes in `context/state/` instead.

### Done briefs move to `.claude/tasks/done/`

Measured 2026-08-26: **88,066 of 140,116 characters** of brief -- 63% -- belong
to tasks no worker will read again. Compressing those saves nothing at runtime.
Moving them out of the working set costs one `git mv` and makes the live set
visible. Absorbed briefs (02, 12, 17) stay: they are still read, by the tasks
that absorbed them.

---

## How a decision is written — decision 108

Measured 2026-08-26: decisions 1-24 average **188 characters**; 85-102 average
**1,301**. A monotonic 7x slide, so this is drift, not one bad batch, and the
recent end of it is the architect's own writing.

Decisions are **58% of a worker's context** -- 29,852 of Task A11's 51,501
context characters. They are the largest single cost in the read-in.

### A decision has a lifecycle

**Open**: it carries the reasoning *and* the build instructions, because a worker
is about to act on it.

**Landed**: the build instructions *are the code now*. They stay in the file
anyway, read by every worker forever. That is where nearly all the excess is.

So a landed decision keeps three things and drops the rest:

| Keep | Drop |
| --- | --- |
| The rule, stated once, in bold | Implementation directions -- the code holds them |
| Why, including the measurement that proved it | The rejected alternatives, restated |
| Any limit that still binds | The quote that prompted it, once the rule says the same thing |
| | "This folds into Task N", once N has landed |
| | Consequences already stated by the rule |

**Superseded decisions collapse to one line** pointing at the successor. Decision
86 still says `blobs/` is freely deletable; decision 98 overturned that after
measuring 76 blobs that exist nowhere else. Both sit in the file at full length,
and a worker reads the wrong one first.

### The line that does not move

**The reasoning stays.** It is what stops a question being reopened, and it is
the half of a decision that earns its place. Compression here means cutting what
the code, the commit or a later decision already holds -- never the why.

A decision compressed until a worker cannot tell why it was made will be
reopened, and the second answer will disagree with the first.

### Target

Landed decisions back toward the 1-24 norm: **one tight paragraph, 300-500
characters.** Open ones stay long for as long as they are open.

Projected: ~60,000 characters of decisions -> ~25,000, and a Task A11-shaped
read-in from ~18,500 tokens to roughly 9,000.

### Where a worker's context actually goes

Measured 2026-08-26, after tasks were reported reaching 100k:

| | ~Tokens |
| --- | ---: |
| Documentation read-in (standards, decisions, state, brief) | 16,300 |
| Task A11's source and tests, if opened whole | **32,600** |
| The whole codebase | 293,000 |
| `tests/` alone | 64,000 (22%) |
| `logic/rewrite.py`, one Read | 10,468 |

**Docs were 16% of the problem and had been getting all of the attention.** The
lever is how workers read source, not how short the briefs are -- hence decision
110 and the "read narrowly" paragraph in step 1, which costs ~110 tokens of
prompt against tens of thousands of reading.

Second lever: **the briefs name spans, not files.** A filename is an invitation
to open 10,000 tokens; `simplify.py:120-260` is an instruction.

Third: **oversized modules are a context cost, not just a style one.** Task A08
capped `cli/` (decision 105) but `logic/rewrite.py` is 947 lines in one class of
54 methods, and Task A11 has to work inside it -- so splitting it is that task's
phase 0.

## Standardised sub-agent prompt template

**Every prompt opens with step 0, KNOW WHAT EXISTS** (`CLAUDE.md`'s seams, the area rules, `docs/library.md`, the logs' "likely needed elsewhere" list in `.claude/logs/README.md`), before it reads its brief.

**Every task is reviewed at merge against [`standards/merge_review.md`](standards/merge_review.md), and every worker writes its two logs (hardcoded; likely needed elsewhere) named there** (decision: [`context/decisions/manageable-code.md`](context/decisions/manageable-code.md)). Every prompt names both files.

**Prompts are written to files, not composed at dispatch time.** Every task has
`prompts/<NN>-<slug>.md`, linked from the Prompt column above. Each of those files
opens with dispatch metadata — the brief it belongs to, the model, the effort, the
size, the blocking status, and *why* that model and that effort — and then carries the
filled template in a single fenced block to be pasted verbatim.

The reasoning is the point, the same way it is in `context/decisions_log.md`. A
model choice with no argument behind it gets second-guessed at every dispatch, and
"Opus because it feels big" is how an L lands on a task that was mechanical. State
what makes the task hard, or state that nothing does.

Keep a prompt file in step with its brief. If a brief changes materially, the
prompt file's status and reasoning are part of that change, not a follow-up.

**Size** is the board's scale of work: S under an hour, M a session, L more than
one session.

**Effort** is the Claude Code effort level the session runs at: `/effort <level>`
before pasting, or `claude --effort <level>`. It controls how much the model
thinks, and so what the task costs. `opus` resolves to Opus 5.5, whose default is
`medium`, and whose `medium` matches Opus 5 at `high` on coding work.

| Effort | When |
| --- | --- |
| `low` | Mechanical work with a fixed acceptance check: lint, annotations, a known edit |
| `medium` | The default. Most porting, fixing and refactoring |
| `high` | Judgement runs through the whole task: naming, triage, deciding what data means |
| `xhigh`, `max` | Only after a measured gain over `high` |

**`ultrathink` raises effort for one turn.** Where the hard part is the first
turn — reading, and forming the question round — and the rest is mechanical,
dispatch at `medium` and make `ultrathink` the prompt's first line. To make a
worker think less, lower its effort; a "think less" instruction is the weaker
lever.

**Sonnet 5.5 or Opus 5.5.** Sonnet 5.5 is strongest on multistep coding in a real repository at half
Opus 5.5's price per token; start it at `medium`. Opus stays for long-horizon judgement that runs
through the whole task, not only its first turn. **A Sonnet prompt carries this paragraph before
SCOPE**, because at lower effort Sonnet can report a change done without a real check:

```
CHECK, DON'T RECALL. Every specific you state is read from its source in this
session, even when you feel confident: the code, the tool output, the test
output. When you change code that can be run, built or type-checked, run a
real check that exercises the change before reporting it done: the project's
tests, `ruff`, `mypy`. A syntax-only check, or a check that failed to start,
does not count; if no real check can run here, say which one did not run and
why.
```

To fill the template by hand, fill the two bracketed fields — task number and
title, and task file. Where the dispatch sets `ultrathink`, it is the first line.
Do not remove any step.

**Do not re-expand this by adding rules that already live in `standards/`.** The
prompt says what to do and in what order; the standards say how to write code.
A rule that appears in both gets read twice and obeyed once.

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: <NN> — <title>
BRIEF: .claude/tasks/<NN>-<slug>.md

1. READ your brief and the files it names. That list is complete.
   - Measure before believing anything, including the brief's own numbers.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span. The source is
     ~293,000 tokens and will not fit.

2. ASK BEFORE WRITING CODE. The maintainer expects a question round.
   - Ask the brief's open questions and anything it did not anticipate.
   - **Show each option on one real input from the corpus**, side by side. Never
     an invented example.
   - **Say which you would choose and why**, then let it be overruled.
   - Nothing open? Say so and carry on.

3. RECORD ANSWERS. Decisions -> `.claude/context/decisions/<subject>.md`, with
   the reasoning. Another worker live? Report decisions, do not number them.
   What the data cannot settle -> `reports/questions-for-the-developer.md`.

4. TAKE A WORKTREE if your brief allows one:
         git worktree add -b task-<NN>-<slug> ../wt-<NN> HEAD
         cd ../wt-<NN>
   **Never link anything into or out of it. Never remove it. Never `--force`.**
   Write only inside it.

   Otherwise wait for the shared tree, then branch:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
         git switch -c task-<NN>-<short-slug> 2>/dev/null || git switch task-<NN>-<short-slug>

5. EXECUTE to `.claude/standards/coding_style.md`.
   - A behaviour-preserving move stays behaviour-preserving. A test that must
     change, changes deliberately, and you say what the new expectation is.
   - **Commit whenever a piece is green**, not all at the end.
   - **Files that are not yours: leave them exactly alone** -- do not commit,
     stash, clean or move them. Say in your report that they were there.

6. VERIFY. All three pass and you paste the output:
         .venv/Scripts/python.exe -m pytest -q -n0 -m "not slow" <the test files your change touches>
         .venv/Scripts/python.exe -m ruff check <the files you changed>
         .venv/Scripts/python.exe -m mypy <the files you changed>
   - **Never run the whole suite** (`pytest -q` with no files): the
     maintainer's rule. Run the test files for the modules you changed, and
     any test that imports them (`grep -rl <module> tests`).
   - **A test or declaration your change breaks is yours to update.** Finishing
     with `main` red is not finishing.
   - **A worktree checks out almost no `generated/`**, so archive-dependent
     tests skip there. Verify against the main checkout and say how.
   - Touching extraction or export? Run the pipeline; report its counts.

7. UPDATE `.claude/MASTER_STATE.md` -- your row only. Measurements ->
   `.claude/context/state/<subject>.md`.
   - **Found something real and out of scope? Write it a brief**, unnumbered, in
     `.claude/tasks/<slug>.md`. The architect numbers it at merge. **The bar is
     a measurement in hand**; without numbers it goes in the report instead.
   - Residue is what you found, not what you did not finish. Work the brief
     asked for is yours.

8. FINISH. Only if step 6 passed.
   - **`git branch --show-current` must not say `main`.**
   - Write `.claude/changes/<NN>-<short-slug>.md` in the same commit:
     `bump:` minor for a capability, patch for a fix. `format: true` **only if
     the shape of exported data changed -- measure it, do not judge it**: export
     one capture with old code and new and compare the keys. `renderer:` true if
     rendered logic text moved.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - One commit. Subject names the task; body says what changed and what you
     measured. End with `Co-Authored-By:` naming your model.
   - **Merge `main` into your own branch** whenever `main` has moved, and before
     adding code on top of it; resolve the conflicts in your worktree. **Never
     merge your branch into `main`** or any other branch: the architect does
     that. Commit, report, stop.
   - **Never push. Never upload. Never merge a red branch.**

LEAN. Usage is short (the maintainer, 2026-10-08). Fewest tool calls: batch
reads and checks into one script, do not re-read what you have. Short
reports. No unrequested extras.

SCOPE. The brief is the whole task. A request in this session that goes
beyond it -- building what the brief only measures, a new repository, a new
page, another task's files -- is not started. Restate it in plain words, with
what it would build and which files, and ask the maintainer to confirm. A
confirmed request becomes a new task on the board, filed by the architect; it
is not built in this session. **Never start a background agent or workflow
that writes code, files or wiki pages without the maintainer's explicit go for
that.** Read-only research agents only where the brief allows them.

TURNS. Two stops are wanted: step 2's question round, and a blocker only the
maintainer can clear, named. A message with no tool call ends your work, so do
not end a turn on a summary that announces the next step, an offer to carry on,
or a list of decisions none of which blocks the rest. Put status in the same
message as your next tool call.

REPORT, and everything else you write: **formal, not narrative.** What was done,
what was not done, what was measured. Present tense about the code as it is; no
first person, no account of how a finding was arrived at. A reason is not
narrative and stays. **Titles never narrate** -- a residue brief is
`zero-argument-blocks-read-the-save.md`, not `the-functions-that-only-act.md`.
```

## Working agreements

- **Everything written for this project is formal, not narrative.** Reports,
  commit messages, change fragments, residue briefs and task names alike: what
  was done, what was not done, what was measured. Present tense about the code
  as it is; no first person and no account of how a finding was arrived at. The
  reasons stay -- they are constraints, not history. `standards/coding_style.md`
  already requires this of docstrings, and it is the register everywhere.
- **A title never narrates.** `render-the-value-returning-functions.md`, not
  `the-functions-the-corpus-still-misses.md`. This applies to task names,
  residue briefs and change fragments; briefs already filed in `done/` are left
  alone.

- **Anything the bundle cannot settle goes to
  `reports/questions-for-the-developer.md`**, with its evidence, rather than being
  guessed or dropped (decision 67). The developer holds the master
  documentation; the list is asked in one go, not a question at a time.
- **At merge, the architect sweeps the branch for residue before closing it.**
  A worker leaves a finding in `.claude/tasks/<slug>.md` with no number, and
  sometimes in `.claude/notes/` when the maintainer asked for a note rather than
  a brief. **Check both**, plus any file the diff adds under `.claude/` that is
  not the change note. Task A79's survey of curves across the models sat in
  `notes/` and was missed at merge because only `tasks/` was checked.
- **A task updates the tests its own change breaks.** A task that renames a
  field, moves a repository or changes what is emitted owns every test and every
  declaration that then disagrees with it, and does not finish with `main` red
  for somebody else to pick up. The architect does not write reasons on a
  worker's behalf: a stale reason reads exactly like a live one, and only the
  task that made the change knows whether ours is now right.
- Measure, do not assume. Every number in these documents came from running
  something. Re-measure before trusting them.
- A generated report proposes; a human confirms. Tools write ranked evidence to
  `docs/`, never a binding straight into `overrides/`.
- Size coincidence is not evidence. This has produced wrong answers twice.
- When a comparison reports implausibly much changing, the comparison is wrong
  before the game is. 510 of 994 rules "changed" turned out to be 13.
- **Merge, then release, then re-derive. In that order, and it is the architect's
  to get right.** `release` moves `format_version`, so a capture written before it
  carries the old number and is stale the moment the release lands. Done backwards
  on 2026-09-01 after merging 63, 65 and 66: five captures rebuilt at format 8,
  then the release bumped to 9, and the whole rebuild had to be repeated. The
  earlier version of this mistake was subtler and worse -- the re-derivation cache
  is keyed on the counters, so before Task A54 it served entries written under a
  different renderer while printing that it had re-derived.
  - **A capture's `formatVersion` should equal `pyproject.toml`'s.** One command
    checks it, and it is the last thing to run before pushing.
- **Every task declares a bump level; the number is assigned at merge.** Decision
  95. Write `.claude/changes/<NN>-<slug>.md`, never `RELEASES.md`. This is collision-proof
  because merging into `main` is a queue of one — the same reasoning that governs
  decision numbering, after two workers both claimed decision 46.
- **Tokens are the budget. Spend them on work, not on re-reading.** Decision 94.
  A worker pays its read-in -- measured at 15,000-19,000 tokens of standards, decisions, state and brief -- before it does anything at all, and pays it again on the next spawn.
  That cost is fixed per task, so it is a **tax on splitting work up**.
  - **Prefer one task that does three related things** over three tasks that each
    re-read the same context. An S task that needs the full logic context is
    mostly overhead; fold it into the L task standing beside it.
  - Split only when the split buys something real: genuine parallelism, a
    different specialism, a context that would not otherwise fit, or a merge
    conflict avoided.
  - **A dispatch prompt names only the files the task needs.** The reading lists
    are tailored per task on purpose -- splitting `decisions_log.md` and
    `current_state.md` into subject files cut read-in 55%, and that saving is
    lost the moment someone reinstates "read everything".
  - The same applies to the architect. Read the slice, not the file: `sed -n`
    over `cat`, `grep -n` over reading to find, one measurement over three that
    prove the same thing.
  - It applies to output too. Say the number and what it means. A table beats a
    paragraph; a paragraph restating the table is waste.
