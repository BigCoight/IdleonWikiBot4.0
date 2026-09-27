# Dispatch prompt — Task 1

| | |
| --- | --- |
| **Task** | 1 — Port Jelly Operation, and clear the two problems 1.22 added |
| **Brief** | [`.claude/tasks/01-port-jelly-operation-and-clear-the-two-problems-1-22-added.md`](../tasks/01-port-jelly-operation-and-clear-the-two-problems-1-22-added.md) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Ready.** Take a worktree. Brief re-measured 2026-09-22 on the 1.22 capture. |

**Why this model.** A system nothing reads yet, where the costly mistake is a confident wrong name. `JellyUPG`'s six columns are proved by the rules and the brief says so; the eight new `Research` indexes are not, and `save.Research[N]` and `CustomLists.Research[N]` are different things under one word. A cheaper model is likeliest to settle an index by its position, which decision 22 ranks below an admitted gap.

**Why this effort.** `high`, because the judgement is spread through the task rather than front-loaded: each of `Research[45]` to `Research[51]` is traced from its own rule, as it is reached. The repository itself is mechanical — `sushi_station_upgrade_repo.py` reads `SushiUPG` in the same shape — and the two stale declarations are small. **Size L**: a new repository with its wiki page, eight indexes, and two declarations.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim — the Standardised Sub-Agent Prompt
Template from `MASTER_STATE.md` with its fields filled and no step removed.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 1 — Port Jelly Operation, and clear the two problems 1.22 added
BRIEF: .claude/tasks/01-port-jelly-operation-and-clear-the-two-problems-1-22-added.md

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
         git worktree add -b task-01-jelly-operation ../wt-01 HEAD
         cd ../wt-01
   **Never link anything into or out of it. Never remove it. Never `--force`.**
   Write only inside it.

   Otherwise wait for the shared tree, then branch:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
         git switch -c task-01-jelly-operation 2>/dev/null || git switch task-01-jelly-operation

5. EXECUTE to `.claude/standards/coding_style.md`.
   - A behaviour-preserving move stays behaviour-preserving. A test that must
     change, changes deliberately, and you say what the new expectation is.
   - **Commit whenever a piece is green**, not all at the end.
   - **Files that are not yours: leave them exactly alone** -- do not commit,
     stash, clean or move them. Say in your report that they were there.

6. VERIFY. All three pass and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **A test or declaration your change breaks is yours to update.** Finishing
     with `main` red is not finishing.
   - While iterating: `pytest tests/test_<what you touched>.py -n0`, or
     `pytest -m "not archive and not slow"`.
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
   - Write `.claude/changes/01-jelly-operation.md` in the same commit:
     `bump:` minor for a capability, patch for a fix. `format: true` **only if
     the shape of exported data changed -- measure it, do not judge it**: export
     one capture with old code and new and compare the keys. `renderer:` true if
     rendered logic text moved.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - One commit. Subject names the task; body says what changed and what you
     measured. End with `Co-Authored-By:` naming your model.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push. Never upload. Never merge a red branch.**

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
