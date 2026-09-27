# Dispatch prompt — Task 6

| | |
| --- | --- |
| **Task** | 6 — Review Task 5's repositories, build the Caverns repositories, and read the code-literal tables the wiki needs |
| **Brief** | [`.claude/tasks/06-read-the-code-literal-tables-the-wiki-needs.md`](../tasks/06-read-the-code-literal-tables-the-wiki-needs.md) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Ready now.** Worktree `../wt-06` exists on branch `task-06-code-literals`, which already carries Task 5's merge (`00bf19b`). |

**Why this model.** It first reviews 41 repositories nobody has read, where the failure is a column named by its position. Then reading values out of code is new to this project, and the costly mistake is a plausible value from the wrong place: `_GenINFO` is a scratch list reused across actors, so an index that looks right can belong to another writer. The pass's shape is also a design question that has to be put to the maintainer well.

**Why this effort.** `high`: the judgement recurs through the whole task — whether each of Task 5's columns is proved, and which function writes each code-literal family — rather than sitting in the first turn. **Size L, at the top of it**: a review of 41 repositories, 14 new Caverns repositories and the fields the wiki reads raw, then a new extraction pass and six families, the largest 655 rows across 44 tables. If the review turns up more than fixes, the maintainer may split the literal pass into its own task.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim — the Standardised Sub-Agent Prompt
Template from `MASTER_STATE.md` with its fields filled and no step removed.

---

```
You are a worker agent on IdleonWikiBot 4.0. Your working tree is
C:\Users\AJZul\Desktop\IdleonWork\wt-06 -- cd there before reading anything.
The main checkout, C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0, holds the
archive and generated data you verify against; its copy of this brief is older.

TASK: 6 — Review Task 5's repositories, build the Caverns repositories, and read the code-literal tables the wiki needs
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\wt-06\.claude\tasks\06-read-the-code-literal-tables-the-wiki-needs.md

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

4. YOUR WORKTREE EXISTS: C:\Users\AJZul\Desktop\IdleonWork\wt-06, on branch
   task-06-code-literals, which already holds Task 5's merge. cd there first.
   **Never link anything into or out of it. Never remove it. Never `--force`.**
   Write only inside it.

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
   - Write `.claude/changes/06-code-literals.md` in the same commit:
     `bump:` minor for a capability, patch for a fix. `format: true` **only if
     the shape of exported data changed -- measure it, do not judge it**: export
     one capture with old code and new and compare the keys. `renderer:` true if
     rendered logic text moved.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - One commit. Subject names the task; body says what changed and what you
     measured. End with `Co-Authored-By:` naming your model.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push. Never upload. Never merge a red branch.**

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
