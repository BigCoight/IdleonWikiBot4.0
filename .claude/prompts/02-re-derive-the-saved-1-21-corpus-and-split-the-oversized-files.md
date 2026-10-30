# Dispatch prompt — Task 2

| | |
| --- | --- |
| **Task** | 2 — Re-derive the saved corpora, split the files over the cap, and propose names for Jelly's save slots |
| **Brief** | [`.claude/tasks/02-re-derive-the-saved-1-21-corpus-and-split-the-oversized-files.md`](../tasks/02-re-derive-the-saved-1-21-corpus-and-split-the-oversized-files.md) |
| **Model** | **Sonnet 5.5** |
| **Effort** | **`medium`**, with `ultrathink` as the prompt's first line — `/effort medium` |
| **Size** | **L** |
| **Status** | **Ready.** Take a worktree; run the suite in the main checkout, where the archive is. |

**Why this model.** Sonnet 5.5 is strongest on multistep agentic coding in a real repository, at half Opus 5.5's price per token, and every part here ends in a mechanical check: generated artefacts byte-identical across a split, the corpus re-derived to a known count, `gather(...).unclassified` empty. The judgement — the reader inventory, the split boundaries, which Jelly save slots a rule settles — is front-loaded into the question round. Its known weakness, reporting a change done without a real check, is what the CHECK paragraph below is for.

**Why this effort.** The judgement is front-loaded — the reader inventory and the split boundaries are decided in the question round — and what follows is mechanical, checked by byte-identical artefacts. So `medium` for the session and `ultrathink` for the first turn. **Size L**, up from M: it absorbed a third residue, and six splits with a verdict on 55 more is more than a session.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim — the Standardised Sub-Agent Prompt
Template from `MASTER_STATE.md` with its fields filled and no step removed.

---

```
ultrathink

You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 2 — Re-derive the saved corpora, split the files over the cap, and propose names for Jelly's save slots
BRIEF: .claude/tasks/02-re-derive-the-saved-1-21-corpus-and-split-the-oversized-files.md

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
         git worktree add -b task-02-corpora-splits-renderer ../wt-02 HEAD
         cd ../wt-02
   **Never link anything into or out of it. Never remove it. Never `--force`.**
   Write only inside it.

   Otherwise wait for the shared tree, then branch:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
         git switch -c task-02-corpora-splits-renderer 2>/dev/null || git switch task-02-corpora-splits-renderer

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
   - **Tests are chosen by what imports the changed files, only**: run
     `python -m idleonwikibot check [the files you changed]`, which runs the test
     files that import a changed module (the import graph). Never find tests with a
     grep across the repository, never pick test files by hand, never run the whole suite.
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
   - Write `.claude/changes/02-corpora-splits-renderer.md` in the same commit:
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

CHECK, DON'T RECALL. Every specific you state is read from its source in this
session, even when you feel confident: the code, the tool output, the test
output. When you change code that can be run, built or type-checked, run a
real check that exercises the change before reporting it done: the project's
tests, `ruff`, `mypy`. A syntax-only check, or a check that failed to start,
does not count; if no real check can run here, say which one did not run and
why.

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
