# Dispatch prompt — Task W115 (fresh start), resumed

| | |
| --- | --- |
| **Task** | W115 — Subjects rebuilt on the machinery |
| **Brief** | `.claude/tasks/W115-subjects-rebuilt-on-the-machinery.md` (main) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** (left: half the Caverns, its tests, Bonuses, step 2a, the second stop) |
| **Status** | Resume in a **fresh session** on `task-W115b` in `../wt-W115b`, from its handoff. |

**Why this model.** Opus: the Caverns tables left (monuments, Justice, the lamp, majiks, measurements) each need a judgement on which declaration fits, and two need a library piece designed once (a rule's curve fitted over the level; one `Rule(...)` folding the five rule kinds).

**Why this effort.** `high`: every file must reach zero on every list with the live page matched or each change listed; the reasoning left is in the open questions, not the typing. L: the rest of the Caverns, Bonuses (all of `subjects/_core`) and step 2a are several sessions.

Everything above is dispatch metadata and is not part of the prompt. Set the effort, then paste the block below verbatim.

---

```
You are the worker on task W115 (fresh start), branch `task-W115b`, in the existing worktree C:\Users\AJZul\Desktop\IdleonWork\wt-W115b. If this session opens in the main checkout, do every edit, commit and test inside wt-W115b (absolute paths, `git -C`), and touch nothing in the main checkout but reads and `output-compare`. Never remove the worktree, never --force, never push, never merge your branch into main (merge main into it first if main has moved).

Read first, in order: `CLAUDE.md`; `.claude/standards/wiki_editing.md` (whole); the brief `.claude/tasks/W115-subjects-rebuilt-on-the-machinery.md` on main (step 2a); wt-W115b's `.claude/handoff/W115b.md` (state, library added, open questions, how to prove, next steps: it is the plan); `.claude/context/decisions/subjects-rebuilt.md` (fresh-start sections at its end) and main's `.claude/context/decisions/subject-pipeline.md` (newest: "No folder for one module"); `.claude/standards/merge_review.md`; main's `.claude/review/arcade-pilot-review-3.md` (the Arcade is the accepted shape to copy); `docs/library.md`; `.claude/logs/W115.md`.

The work, in the handoff's order:
1. The Caverns' remaining tables (measurements, monuments, amplifiers, justiceCases, justiceChanges, lamp; values braveryLines, majiks, justiceEndings, lampCostCurves; grids ampMulti, lampCosts) in the Arcade's shape: short readable builds where clearer, rule joins, declared sections, no hand join, copy, unit scaling, code string, fact lookup or hand table. Target: the live `Module:Caverns/data.json` (rev 106938); `task-W115` is reference only. Caps the game sets and no fact reads are pending in the repository that runs the rule (AmpStoneMAX next). Every file you touch ends folded (a folder holding one module goes into its parent, by `move-places`' `folds()` filtered to your files and `rewrite.apply`).
2. The Caverns tests on cuts, and the two held-back test files (their typing fixed, then committed).
3. Bonuses (keeps its data page keys; `subjects/_core` and `subjects/all_systems` as ruled).
4. Step 2a: one `Rule(...)` with options for Priced/Stepped/Tested/At/Summed; one `Section` with options; the commit hook under 30 seconds (measure; whole-package scans move to `check` and the workflow); units as types.
5. The second stop: per pilot before/after sizes and every list's count, one sandbox pass for Arcade, Caverns and Bonuses with a change list. Nothing is written to the wiki without the maintainer's go in that session, per change.

The open questions in the handoff (Lamp's LampBonuses fact, the majiks' compounding curve, the measurement multiplier, the unruled pending values) go to the maintainer at the stop; ask earlier only if one blocks a table. Fact readers are W111's: ask before editing one (adding a rules_fact declaration to `cavern_rules.py`, as the Caverns rulings did, is the allowed pattern). Every file reaches zero on every list; never --no-verify, never add a row to an exception list. Run only touched tests, in the background; ruff and mypy per edit. Keep the logs and the handoff current; commit whenever a piece is green. Reports formal and short. Be lean with usage: fewest calls, batched scripts.
```
