# W115b, resume 4

**Model: Opus 5.5. Effort: high. Size: large (more than one session).**
Why: what is left is design work, not mechanical work. One piece moves the Arcade's history column to the subject side under the new rule. The other is the Bonuses pilot's typed bonus face across about 105 systems, with about 40 hand-written model methods, each needing its read worked out exactly so the data page keys stay byte-identical. Every file must also reach zero on every list. A smaller model or lower effort would take shortcuts the guards refuse.

---

You are the worker on task W115 (fresh start), branch `task-W115b`, in the existing worktree `C:\Users\AJZul\Desktop\IdleonWork\wt-W115b`. If this session opens in the main checkout, do every edit, commit and test inside wt-W115b, using absolute paths and `git -C`. Touch nothing in the main checkout except to read it. Never remove the worktree. Never use `--force` or `--no-verify`. Never push. Never merge your branch into main; merge main into it first when main has moved. Python is main's `.venv/Scripts/python.exe`.

Read these first, in order:
1. `CLAUDE.md`.
2. `.claude/standards/wiki_editing.md`, the whole file.
3. On main, the brief `.claude/tasks/W115-subjects-rebuilt-on-the-machinery.md`: step 2a, with the maintainer's docstring addition.
4. In wt-W115b, `.claude/handoff/W115b.md`. Read "Resume here" first, then "Next, in order": that is the plan.
5. `.claude/context/decisions/subjects-rebuilt.md`, especially its last section, "The Bonuses pilot's reads, formulas and rows" (ruled 2026-10-30), and `.claude/context/decisions/subject-pipeline.md`, especially "No wiki below subjects".
6. `.claude/standards/merge_review.md`.
7. On main, `.claude/review/arcade-pilot-review-3.md`.
8. `docs/library.md`.
9. `.claude/logs/W115.md`.

State on arrival: head is `d0c1c68e0`, the tree is clean, and the gate is green. The Bonuses reference pick is in `git stash` as `stash@{0}` (already applied once, with conflicts resolved). `stash@{1}` and `<old scratchpad>/bonuses-pick.patch` hold the same pick. The old scratchpad is gone with the last session, so use the stash.

The work, in this order:

1. **The Arcade under "no wiki below subjects".** `overrides/wiki/arcade_rotations.toml` says the rotation numbering is the wiki's own. So:
   - `ArcadeShopBonusRepo` keeps each earlier wording by build only.
   - The subject maps each build to its rotation (`through`) as a display column that reads the override.
   - `ArcadeRotationsFile` moves to the subject side, and `repos/world_2/arcade/arcade_overrides.py` leaves the list.
   - Prove it: the Arcade page is byte-identical to head, apart from any change you list.

2. **Bonuses, with a typed face per model, as ruled.** Apply `stash@{0}`, then replace `bonus_reads.toml`'s path language:
   - Add `models/_core/bonus_face.py`. It holds `BonusFace` (name, text, curve, second_curve, brace, tiers, fixed, fixed_raw, marks, dollar_curve, amount, strip, cut_from) and a `GivesBonus` protocol.
   - A typed default covers the common shape: a `name` field, `BonusCurved.bonus_curve` and `dollar_curve`.
   - About 40 special models get a `bonus_face(slot, text)` method.
   - Five reads have no typed field yet:
     - an item's kind-specific blocks;
     - Sneaking's `bonusCurve` and `bonusValue`;
     - the Lamp's marks, which become the `Lamp` Combined's `bonuses` formulas;
     - the Fountain's `$`, which comes from the `Fountain` Combined. Read each face from the Combined whose primary is the grant's repository.
   - The Lamp's and Fountain's formulas publish as strings. `Module:Bonuses` draws a string as a formula fill, in one sandboxed edit at the stop.
   - Repositories hold game data only. System words, pages, family, icons and item types belong to the subject, through `core/wiki/bonus_display.py`.
   - Add `ItemTitleRepo`.
   - The data page keeps its keys. Against main's build it may differ only in the Lamp's 11 and the Fountain's 5 formula rows.
   - `boxes`, `uses` and `editions` leave `_core` with Events, after the stop.

3. **The monuments**, the last Caverns table: their `stacks` column reads the rebuilt index. Then `test_bonus_stacking`.

4. **Step 2a.** Everything below needs doing; the maintainer's addition is the docstring form:
   - One `Rule(...)` with options for Priced, Stepped, Tested, At, Summed and Answered.
   - One `Section` with options.
   - Every surviving exported declaration kind gets a docstring with five sections: Reads, Gives, Use when, Not when, Example. A guard test refuses a kind missing a section.
   - `library` writes `docs/declarations.md`, grouped by job.
   - The commit hook runs in under 30 seconds. Measure it; whole-package scans move to `check` and the workflow.
   - Units are types.

5. **The second stop.**
   - For each pilot, report sizes before and after, and every list's count.
   - Run one sandbox pass for Arcade, Caverns and Bonuses, with a change list. It includes `Module:Arcade`'s picture numbers from the id and its key change, `Module:Caverns`'s formulas, and `Module:Bonuses`'s formula strings.
   - Nothing is written to the wiki without the maintainer's go, in that session, for each change.

How to prove pages:
- Build a scratch copy of 1.24: `cp -r` main's `generated/sections/1.24` into your scratchpad, then run `extract --version 1.24 --facts-only --sections-root <scratch>` from wt-W115b (about 80 seconds).
- Build a subject's page in-process on that copy, from `HEAD` (via `git archive`) and from the tree, and diff the two JSON texts.
- `EXPORTED_ROOT` points at main's `generated/exported`.

Rules that hold throughout:
- Fact readers are W111's: ask before editing one. Adding a `rules_fact` declaration is the allowed pattern.
- Main's `generated/` needs `extract --facts-only` before an `output-compare` there; that run is the maintainer's to start.
- Every touched file reaches zero on every list. Lower lists; never raise them, and never add a row.
- When you edit a file, fold any folder it leaves with one module, in the same commit.
- Run only the tests you touched, in the background. Run ruff and mypy after each edit.
- Ask before architecting: a new design question goes to the maintainer before code.
- Keep the logs and the handoff current, and commit whenever a piece is green.
- Keep reports formal and short.
- Be lean with usage: use few calls, and write batched scripts to files (bash heredocs nested inside heredocs break).
