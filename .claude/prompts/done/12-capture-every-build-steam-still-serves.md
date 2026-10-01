# Dispatch prompt — Task 12

| | |
| --- | --- |
| **Task** | 12 — Capture every build Steam still serves, for a full catalogue |
| **Brief** | [`.claude/tasks/12-capture-every-build-steam-still-serves.md`](../tasks/12-capture-every-build-steam-still-serves.md) |
| **Model** | **Opus** |
| **Effort** | **`medium`** — `/effort medium` |
| **Size** | **L** — the sweep alone is hours |
| **Status** | **Ready.** Needs the maintainer twice: a fresh paste of SteamDB's manifest list, and a Steam session for `steamcmd`. |

**Why this model.** The archive is irreplaceable — a mistake here destroyed seven captures once — and three decisions shape it permanently: what storage every pre-banner build gets, how a build with no version is labelled, and what a manifest that adds no new bundle records. Long-running and careful rather than clever.

**Why this effort.** `medium`: the judgement is in the question round (storage, labels, betas) and in explaining the `1a45d0b87905` oddity before sweeping; the sweep itself is the existing command, resumable, checked by `archive list` and `versions.toml` resolving every capture. **Size L**: up to 176 manifests, hours of download.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim — the Standardised Sub-Agent Prompt
Template from `MASTER_STATE.md` with its fields filled and no step removed.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 12 — Capture every build Steam still serves, for a full catalogue
BRIEF: .claude/tasks/12-capture-every-build-steam-still-serves.md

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

4. TAKE A WORKTREE for code changes if your brief allows one. **Captures are filed
   in the main checkout's archive/** -- the sweep writes there, never into a
   worktree's copy, and never through a link. Otherwise:
         git worktree add -b task-12-full-catalogue ../wt-12 HEAD
         cd ../wt-12
   **Never link anything into or out of it. Never remove it. Never `--force`.**
   Write only inside it.

   Otherwise wait for the shared tree, then branch:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
         git switch -c task-12-full-catalogue 2>/dev/null || git switch task-12-full-catalogue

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
   - Write `.claude/changes/12-full-catalogue.md` in the same commit:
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
