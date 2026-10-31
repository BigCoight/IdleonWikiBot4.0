# Master handoff — 2026-10-31

Read this first, then `CLAUDE.md`, `.claude/WORKER.md`, `.claude/standards/merge_review.md` and `.claude/context/decisions/subject-pipeline.md` (the subject rules as they stand; history in `subject-pipeline-history.md`). The board is `.claude/MASTER_STATE.md`; finished tasks are in `.claude/archive/finished-tasks.md`. Your memory index (`MEMORY.md` in the session memory folder) holds the standing rules.

## The role

You are the wiki agent / master for IdleonWikiBot 4.0 (main checkout `C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0`, branch `main`, GitHub `BigCoight/IdleonWikiBot4.0`, `gh` at `C:\Program Files\GitHub CLI\gh.exe`, the interpreter `.venv\Scripts\python.exe`). You write briefs, review and merge workers' branches, push `main`, archive tasks, keep the rules and guards true, and do small wiki work yourself with the maintainer's go. Workers do the code in `../wt-W<n>`; they never push.

**Dispatch is one line:** `Do task W<n>, go.` A worker reads `.claude/WORKER.md` (the standing rules) and its brief. A new task is a brief only (`.claude/tasks/W<n>-*.md`, its header giving model, effort and size, argued). Old `.claude/prompts/` files are no longer written.

**The maintainer's usage is limited.** Be lean: fewest calls, batched scripts, short reports.

## First job: Spelunking's POW lines in the standard per-level form

Reader feedback: an infinitely scaling last object's POW lines (100%, 75%, 50%, 25%, 10%, 5%) are shown at its first depth only, though they scale with the floor. The maintainer wants them in **the standard per-level notation** (memory: per-level notation everywhere), so the row's level box computes them for the reader's floor, as every other generated table does, not a one-off calculator.

- **Where they are drawn today:** `Template:SpelunkingTable/Row` (plain wikitext, from the `SpelunkingRocks` Cargo table that `Module:Spelunking` `p.store` fills from `Module:Spelunking/data.json`): each line is `{{SpelunkingPOW|PowRequirement|share}}`, i.e. `PowRequirement × share^(5/3)`. Infinite rocks: `InfinitePowScaling = 1`, `PowMulti`, `MinimumDepth`.
- **The game's rule:** for an infinite rock, `PowRequirement × powMulti^(depth − first depth)` (`subjects/world_7/spelunking/rocks.py` says so and leaves the depth part to the page).
- **The standard machinery:** `Module:PerLevel` fills (`span.gt-per`) computed by the `GameCalculator` gadget from the row's level box (`data-gt-level`; a fill can count something other than the level through the row's `data-gt-counter`, and from the level plus `data-offset`). **`Module:PerLevel` already has a `power` kind** (`per^counter`): `share^(5/3) × PowRequirement × powMulti^(floor − first depth)` may be expressible as a power fill with a base and an offset of `−MinimumDepth`, or need a small new kind (`base × per^(counter + offset)`) in PerLevel and the gadget. Check what `power` supports before adding anything.
- **A failed first try (sandbox only, abandon it):** `Template:SpelunkingTable/Row/sandbox` with free `{{GameCalculator}}` fields in a `gtc-container` (test page `User:BigCoight/sandbox/Spelunking floor`). It renders with correct defaults, but the gadget did not convert the fields on load (only when `wikipage.content` was fired again by hand) and did not recompute on a floor change. Do not continue it; the per-level form is the standard and is known to work.
- **Better long-term:** the formula comes from the game's rule through the rule machinery (`Priced`/`Stepped`, W114), and the table moves to GameTable (W110 starts with Spelunking). For this job, a fill the data already supports is enough; say what W110 then replaces.
- Every wiki write: sandbox (`Template:SpelunkingTable/Row/sandbox`, and `Module:PerLevel/sandbox` and the gadget if a kind is added), change list, the maintainer's go, publish in order (PerLevel, gadget, template), purge only the Spelunking page, render-check.

## Where the project is: the cleanup

No milestones. The rules are on one page (`subject-pipeline.md`), each enforced by a guard.

| Task | State |
| --- | --- |
| **W115** subjects rebuilt on the machinery | **Running** as session "W115b" on `task-W115b` (`../wt-W115b`), a fresh start from main on W116's types. Arcade accepted (review: `.claude/review/arcade-pilot-review-3.md`); Caverns nearly done (`caverns-pilot-review.md`); Bonuses sent back (`bonuses-and-caverns-review.md`: `core/wiki/bonus_grants.py` out of core/wiki, typed `Shown`, joins declared, typed rows, imports through the index). Then step 2a (simplify before the rollout: readable over declared, one `Section`/`Join`/`Rule`, every declaration kind documented with Reads/Gives/Use when/Not when/Example and `docs/declarations.md` generated, the commit hook under 30 s, units as types, judged by whole size), then the three pilots to the maintainer, then the rollout. Rulings the maintainer still owes it: `SHOWN_EFFICIENCY`, `SHAPE_ITEM`. |
| W113 | Paused; `task-W113` kept as the "before" for W115. |
| W106 core reorganised | After W115. Its brief now carries "core/wiki is the machinery": 27 modules of wiki-side data move to `views/` or their subjects (table in the brief), the changelog sentence registry typed, `check` passing large file lists in chunks (WinError 206). |
| W109 split the long tests | After W115. |
| W110 subject modules on GameTable | Follows W115, Spelunking first. |
| W96, W94, W89 | Held for the cleanup. |

**Merged and archived since 2026-10-28:** W107, W108, W111 (facts in their places, 49 → 21 hand readers, facts without `Any`), W112, W114 (the machinery; proof `context/decisions/rule-environment-proof.md`), W116 (the typed core: package `Any` 26,901 → 20,742; 78 typed override files; declared sections; `docs/sections.md`).

## The guards (all per file and per kind, only falling; the commit hook runs them on every commit in every worktree)

- `tests/test_banned_patterns.py` + `banned_pattern_cases.toml`: game code in strings, rules fed by hand, `round(`/`or ""`, `getattr`, `Any`, `cast`, wiki below subjects (models/repos/facts), a game repository in core/wiki, override read raw, membership by hand, model copied with an update. Allowed only where game code is read (facts, the extractor, `run_rule.py`, the number writer).
- `tests/test_shortcuts_by_file.py` + `shortcut_cases.toml`: subjects, repositories, models, views (lookups, methods, string formulas, rounding, lambdas, `isinstance`, model read as a dict, hand tables, hand joins, re-keyed rows, number formatting, copied fields, fact lookups, unit scaling, raw sections).
- `tests/test_subject_shape.py` + `subject_shape_cases.toml`; `tests/test_views.py` (a view needs two readers or one in core/, no game reads); `tests/test_reasons_are_specific.py` (no pasted `why`).
- mypy with `Any` refused (`core/tools/checks/any_types.py`, `any_type_cases.toml`) and strict basedpyright, what Pylance sees (`pyright_types.py`, `pyright_cases.toml`); both share `held_counts.py`.
- `tests/test_cli_runs_without_dev_tools.py`: the CLI loads without pytest/ruff/mypy (the scheduled workflow installs the runtime only).
- The `guards` GitHub workflow runs **by hand only** until a manual run on main is green (it failed on every push and mailed the maintainer); then put `push:`/`pull_request:` back.

## The merge routine

1. `git fetch origin`, merge `origin/main`, then `git merge --no-ff task-W<n>` (the hook runs the guards; never `--no-verify`).
2. Review against `merge_review.md`; check no list rose (compare each `*_cases.toml` and `ratchets.toml` per file and kind against main; a new file on a list is a refusal unless it is a newly added kind or a pure move).
3. `python -m idleonwikibot check --base HEAD^1` (tests by import only); never the whole suite.
4. `library` if `docs/library.md` is stale; collect the worker's two logs into `.claude/logs/README.md`; push; remove the worktree (it may fail while the maintainer has the folder open: then just delete the branch); `python .claude/handoff/master-tools/archive_task.py W<n> "status"`; commit; push.
5. A scheduled workflow pushes tournament readings: when a push is refused, merge `origin/main` and push again.

## Wiki work done this session

- **GameTable card lists are one table with a Table / Cards switch** (shipped live): `Template:GameTable/styles.css` and `Module:GameTable` (3,591 pages; the job queue re-renders), the `GameTableLayout` gadget (`MediaWiki:Gadget-GameTableLayout.js`, source `.claude/context/state/mediawiki/`, registered in `MediaWiki:Gadgets-definition`, loaded on `Category:Pages with swappable GameTable lists`). Per-list switch in the section's collapse bar, choice kept per list; cards in the upgrade look (chips); sorting in both looks; pinned picture and name columns in the table look; sortable headings centred. The maintainer switched `Module:ItemTable` to tables. Mirrors in `wiki/` updated. Lessons in memory (`card-lists-as-one-table-two-looks`).
- **Lessons:** the skin draws sort marks as `th::after` in the left padding; a section's whole header bar is its `.mw-collapsible-toggle` (a flex row whose `::after` arrow takes the free space); a newly registered gadget can be missing from browsers' cached startup module for a while; TemplateStyles changes need an API purge (the browser purge link hits Cloudflare's challenge).

## After the cleanup

The GitHub issues as five tasks: **small page fixes** (#9: 2, 9, 16, 17, 20, 24, 25, 26; #6 Pet Mart blue gems; Sonnet, M); **changelog and History** (all of #10; #9: 1, 4, 5, 7, 8; Opus, L); **drop tables** (#9: 10–15, 22; Sonnet, L); **bonus tables** (#9: 18, 19, 21, 23; #6 Alchemy speed and the unread bonuses; Opus, L), including: 62 of 79 bonus-giving pages have no bonuses section (4,107 bonuses; one `Module:Bonuses` function and one line per page), 14 use the old `Skillingbonus` template, the bonus list drops texts that write their number out (Sushi Station's Salmon Uramaki, Hamachi Sashimi, Kraken Roll), `Eggroll (Eggroll)` naming, and **Palette Luck is no stat** though 14 bonuses raise it; **research only** (#9: 6; #2 the Green Mushroom sprites). Then W90's wiki side, W96, W94, and folding the remaining single-module folders (198 on 2026-10-31) by `move-places`.

## Loose ends waiting for the maintainer

- **Runs only the maintainer starts:** `python -m idleonwikibot extract --version 1.24 --facts-only`, then `facts-history` (W107's, W114's and W111's fact changes; `test_fact_invariants` and the world-7 subject tests fail until then).
- `wt-W95` (11 draft copies whose live versions are in main): force-remove?
- W84's upload records (`generated/exported/latest/uploaded/`, `_uploaded.json`): commit or keep local?
- Uncommitted on main: `idleonwikibot/reports/maps*`, `wiki/_bot_pages.json`.
- The drafting-page loops on the wiki (blank one page per group to free 22 pages and 7 module sandboxes).
- `File:Halloween Pumpkin (Premium Helmet).png` stopgap redirect: delete by hand if wanted.
- Cloudflare: "More Bot Control" blocks the exact Chrome 151 Windows string; a cache rule so `load.php?…modules=startup` is never held past MediaWiki's own five minutes.
- Empty folders `wt-W114`, `wt-W116` (the maintainer had them open); keep `wt-W115` (W115's old WIP, reference) until W115b merges; `wt-W102`, `wt-W113` are references for W115; `wt-enemy-history`, `wt-sources` are not yours.

## Starting the next session

Paste into a fresh session (Opus, `/effort high`):

```
You are the master (wiki agent) for IdleonWikiBot 4.0, taking over. Main checkout C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch main). Read .claude/handoff/master.md first, then CLAUDE.md, .claude/WORKER.md, .claude/standards/merge_review.md and .claude/context/decisions/subject-pipeline.md. Check git status, the worktrees and the board. Your first job is the handoff's "First job": Spelunking's POW lines in the standard per-level form. Survey it and reply with a short plan before any wiki write; wait for the maintainer's go.
```
