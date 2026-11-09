# Task W115 — Subjects rebuilt on the machinery

**Model:** Opus · **Effort:** high · **Size:** L

GOAL: every subject is declarations over repositories, built on W114's machinery, and every file the task touches leaves every exception list. Pilots first (the Caverns, Arcade, Bonuses), signed off, then the rest. Takes over W113 (paused; its branch `task-W113` is the read-only "before") and W102's rollout.

RULES: [`context/decisions/subject-pipeline.md`](../context/decisions/subject-pipeline.md) (the rules as they stand; frozen for this task); [`context/decisions/rule-environment-proof.md`](../context/decisions/rule-environment-proof.md) (the signed-off form: `Priced(FACT, "Rule", over=Repo)`, `Stepped(FACT, "Rule", shown=...)`, a rule run against its build through `GameRule.at`); [`standards/merge_review.md`](../standards/merge_review.md).

**A fresh start from `main`** (the maintainer, 2026-10-30), on W116's typed core: game sections only through declared sections (`Section`, `KeyedSection`, `GroupedSection`, `Entries`, `Single`; `docs/sections.md`, `new-repo --section`), overrides only through `override_file(Model)`, typed `Combined` rows, generic `Table`/`Values`/`Shown`, typed rule values (`GameRule.at`). Create a new branch from `main` (`task-W115b`, worktree `../wt-W115b`). `task-W115` and `.claude/handoff/W115-wip.patch` (in `../wt-W115`) are **reference only**: what each Caverns, Arcade and Bonuses table needs (rule, range, pending fact, page rows). Carry from them, one piece at a time with its test: the place indexes (`repos/<area>/<system>/index.py`), `from idleonwikibot.core.wiki import declare as d`, and the page-rows option. **Do not carry** any `Shown` row that computes (`MeasurementShown`, `AmplifierShown`, `MajikShown`), any hand formula, `isinstance`, dict read of a model, or hand-typed table: those were the reason for the restart. The twelve page ranges are classified as the rules page says (a game count read, a game cap a fact, only an endless progression a page option with its own reason).

## What may not happen (each is a failing check or a refused merge)

- **No hand plumbing anywhere**: game code in a string, a rule fed by hand (`bindings=`, `extra=`, `answered(`), `round(`/`or ""`, `getattr`/`hasattr`, `Any`, `cast(`. Allowed only in `facts/`, the extractor, `core/logic/run_rule.py` and the number writer (`tests/test_banned_patterns.py`).
- **No moving.** Counts are per file: a case that leaves one file and appears in another fails the guard. When the guard refuses something, the missing piece goes into the library with a test, and the case is deleted, never relocated.
- **No list grows.** `tests/banned_pattern_cases.toml`, `tests/test_subject_shape.py`'s list, `ratchets.toml` (`subject_shortcuts`, `hand_rules`, `Any`) and the size list only fall. A new file is on none of them.
- **The type checks**: mypy with `Any` refused and strict basedpyright (what Pylance sees) run on the staged files at every commit; a new file holds none of either.
- **Never `--no-verify`.** The commit hook runs the guards on every commit.

## The work

1. **The pilots**, each subject in one commit or a few:
   - Every former View or hand-built repository the subject needs becomes a declared kind: `Priced`, `Stepped`, `Join`, Combined over them, or a plain repository of what the build holds. A value the game holds that no fact reads yet is `pending(..., why="fact: …")` in the repository that runs the rule, listed in the Hardcoded log.
   - The subject file is declarations only (`Table`, `Keyed`, `Values`, `Sampled`), a `Shown` row only for a pure display column.
   - **Done for a subject when** its subject file and every repository and model it reads appear on **no** list (banned cases, subject shape, `hand_rules`, size); `output-compare --subject <Name> --facts` gives identical data pages, or every change is listed (the pilots publish their repositories' keys; each module edit is sandboxed and saved only with the maintainer's go, module before data).
2a. **Simplify before the rollout** (the maintainer, 2026-10-31: keep the architecture, trim what does not pay for itself). After the three pilots, before they are shown:
   - **Readable over declared.** A declaration must remove code, not spread it out. A repository may keep a short `build` (about 15 lines) where that reads more clearly than a chain of declared repositories; the guards still refuse hand joins, untyped reads, unit scaling, code strings and copied fields inside it. Measure **repositories per table** and bring a chain over two or three down (the Arcade's buckets pass through six today: code draws, draws, bucket draws, bucket rewards, grouped, bucket).
   - **Fewer declaration kinds.** Fold the section and fact-reading kinds into one `Section` with options (keyed, grouped, entries, single, from a fact), and the join kinds into one `Join` (a repository, an override file); keep the old names pointing on only until their uses are converted. Each kind's accepted shapes stay documented (`docs/sections.md`).
   - **Every declaration kind says what it is for** (the maintainer, 2026-10-31: "how am I meant to know which to use?"). Each kind a subject or repository declares (`Section` and its options, `FactGroups`/`FactEntries`, `Combined`/`Join`/`JoinOverride`, `Grouped`, `Priced`/`Stepped`/`SteppedRepo`/`Sampled`/`Tested`/`At`/`Summed` or the `Rule` they fold into, `Across`/`Split`/`Chunks`, `Answered`, `Table`/`Keyed`/`Values`/`Shown`, `page_rows`) carries one docstring form: **Reads** (the input: which raw section shape, fact record, rule or repository, with a real example of it), **Gives** (the rows, their model and key), **Use when** and **Not when** (naming the kind to use instead), and **Example** (a real declaration in the repository). A guard test refuses a kind exported to subjects or repositories whose docstring lacks a section. `library` writes `docs/declarations.md` from them: a "which one do I use" page grouped by job (read game data, read a fact, run a rule, join, group, publish), so a worker and the maintainer choose from it, never from the code. Document the kinds that survive the folding, not the ones folded away.
   - **A time budget for the commit hook: under 30 seconds.** Measure where its time goes; the whole-package scans that do not need to run per commit move to `check` and the workflow. The per-file lists stay.
   - **Units as types**: `Percent`, `Fraction` (and others met) are field types, so a field says its unit and only the named conversion moves between them.
   - **Judged by the whole size**: per table, subject + repositories + models in lines and in repositories, before (main before W102) and after.
2. **Shown to the maintainer**: per pilot, before (`task-W113` and `main`) and after, line counts of subject + repositories + models, each list's count before and after. **Stop for sign-off.**
3. **Every other subject**, one per commit, the same "done" test; the rollout's subjects keep their data pages byte-identical through `names={...}` on the `Table`. Each subject's test runs on a cut fixture, never `generated/`.

## The loop

`python -m idleonwikibot check` after each piece (about 30 s without tests; tests only those the change reaches), in the background; `output-compare --subject` once per subject; the touched tests once at READY. Never wait on a run: start the next subject while one checks.

READ: the rules page and the proof above; `docs/library.md` (the repository kinds and subject declarations); `repos/_core/`, `core/wiki/{subject,table,row,sampled}.py`, `core/logic/run_rule.py`; on `task-W113`, its handoff.

TOUCH: `subjects/**`, `repos/**`, `models/**`, their tests, `docs/`. The library only where a missing piece is added with a test.

NOT: fact readers (W111); `core/` reorganisation (W106); wiki writes without a go.

OPEN QUESTIONS: none on the shape. Ask only what the code cannot answer, on real rows; a new design question goes on a list for the pilots' sign-off.

DONE WHEN: the pilots are signed off and every subject meets the "done" test; every list has fallen by what was rebuilt; `.claude/logs/W115.md` written; the ready message sent in the form `standards/merge_review.md` gives (once after the pilots, again after the rollout).

## Taken over from issue #13

- **Arcade Bonus Rotation max columns.** Beside today's max (Omega with the Spirit Reindeer): base max without and with the Reindeer, max with Cosmic without and with it, and Omega without it. Each from `ArcadeBonus` run at its level (the last gold ball level, 101, 102) with `Companions` off and on, never typed. Tick the #13 box when live. See `context/decisions/essence_icons_and_issue_13_items.md`.
