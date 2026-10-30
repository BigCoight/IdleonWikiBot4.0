# Dispatch prompt — Task W115 (fresh start), resumed a second time

| | |
| --- | --- |
| **Task** | W115 — Subjects rebuilt on the machinery |
| **Brief** | `.claude/tasks/W115-subjects-rebuilt-on-the-machinery.md` (main) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** (left: the staged library move and 21 failures, Bonuses, the monuments, step 2a, the second stop) |
| **Status** | Resume in a **fresh session** on `task-W115b` in `../wt-W115b`, from its handoff's "Resume here". |

**Why this model.** Opus: the Bonuses pilot rebuilds a generic bonus index, read from many repositories through overrides, as typed repositories that keep its data page's keys. Step 2a folds the five rule kinds and the section kinds into one each and designs the docstring guard. Both are library design done once for every later subject. The 21 failures need cause-finding across the declared kinds, not edits to match.

**Why this effort.** `high`: every file must reach zero on every list, with the live pages matched or each change listed. The judgement runs through the whole task. L: Bonuses, the monuments and step 2a are more than one session.

Everything above is dispatch metadata and is not part of the prompt. Set the effort, then paste the block below verbatim.

---

```
You are the worker on task W115 (fresh start), branch `task-W115b`, in the existing worktree C:\Users\AJZul\Desktop\IdleonWork\wt-W115b. If this session opens in the main checkout, do every edit, commit and test inside wt-W115b (absolute paths, `git -C`), and touch nothing in the main checkout but reads and `output-compare`. Never remove the worktree, never --force, never push, never merge your branch into main (merge main into it first if main has moved). Python is main's `.venv/Scripts/python.exe`.

Read first, in order: `CLAUDE.md`; `.claude/standards/wiki_editing.md` (whole); the brief `.claude/tasks/W115-subjects-rebuilt-on-the-machinery.md` on main (step 2a, with the maintainer's docstring addition); wt-W115b's `.claude/handoff/W115b.md`, its "Resume here" section first (state, the staged move, the 21 failures, next steps: it is the plan); `.claude/context/decisions/subjects-rebuilt.md` (the Bonuses rulings and the fresh-start sections) and main's `.claude/context/decisions/subject-pipeline.md`; `.claude/standards/merge_review.md`; main's `.claude/review/arcade-pilot-review-3.md`; `docs/library.md`; `.claude/logs/W115.md`.

On arrival the handoff and this prompt are uncommitted in the worktree. The removal of `subjects/_core/shared.py` (each helper in its library home, every importer moved) is staged, not committed. The guards refuse any commit until the failures are fixed, so the handoff goes in with that commit.

The work, in the handoff's order:
1. Triage the 21 `check` failures the handoff lists; some may predate the shared move. Rerun `python -m idleonwikibot check` in the background. Fix each at its cause, with a library piece and a test where one is missing. Lower lists, never raise them. Fold any folder a new file leaves with one module. Commit the move with the handoff.
2. The Bonuses pilot, as ruled: `bonus_curves`, `bonus_entries` and `bonus_systems` become `BonusEntryRepo` and `StatListRepo` in `repos/plumbing/bonus_index/`. The reading half of `bonus_systems.toml` moves to `overrides/names/`; page, family and icon stay in `overrides/wiki/`, drawn by a `Shown` row through `core/wiki/bonus_display.py`. Add `ItemTitleRepo`. The data page keeps its keys (`output-compare --subject Bonuses --facts`). The Lamp's lines read its `bonuses` formulas, since `markCurves` is gone. `task-W115` is reference only. `boxes`, `uses` and `editions` leave `_core` with Events, after the stop.
3. The monuments, the last Caverns table (its `stacks` column reads the rebuilt index), then `test_bonus_stacking`.
4. Step 2a: one `Rule(...)` with options for Priced/Stepped/Tested/At/Summed/Answered; one `Section` with options. Every surviving exported kind gets a Reads / Gives / Use when / Not when / Example docstring; a guard test refuses a kind missing a section; `library` writes `docs/declarations.md`, grouped by job. Bring the commit hook under 30 seconds (measure; whole-package scans move to `check` and the workflow). Units as types.
5. The second stop: per pilot, before/after sizes and every list's count; one sandbox pass for Arcade, Caverns and Bonuses with a change list. For the Caverns this includes `Module:Caverns` drawing formulas where it read `curve`, `compounds` and `markCurves`, and the dropped `multi`. Nothing is written to the wiki without the maintainer's go in that session, per change.

The open questions in the handoff go to the maintainer at the stop; ask earlier only if one blocks a table. Fact readers are W111's: ask before editing one (adding a rules_fact declaration to `cavern_rules.py` is the allowed pattern). The newest facts need `extract --facts-only` in main before an output-compare there; that run is the maintainer's to start. Every file reaches zero on every list; never --no-verify, never add a row to an exception list. Run only touched tests, in the background; ruff and mypy per edit. Keep the logs and the handoff current; commit whenever a piece is green. Reports formal and short. Be lean with usage: fewest calls, batched scripts written to files (bash heredocs nested in heredocs break).
```
