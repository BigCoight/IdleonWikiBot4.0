# Dispatch prompt — Task A08

| | |
| --- | --- |
| **Task** | 08 — Split `cli.py`, collapse the root, clean the codebase |
| **Brief** | [`.claude/tasks/done/A08-codebase-cleanup.md`](../../tasks/done/A08-codebase-cleanup.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready, and it must run alone.** Absorbs Task A02. Three phases: cli split, then the root collapse (decision 102), then the sweep. |

**Why this model.** Two of the three phases are mechanical and one is not. The
root collapse rewrites 722 imports -- zero-risk, because a missed one is an
`ImportError` the tools catch -- but it also re-derives every path root computed
by walking up from `__file__`, and `store/archive.py` is one of them. A root that
resolves one directory off does not raise; it writes a capture somewhere quiet,
into the one part of this project with no second copy. Recognising which parts of
a mechanical change are not mechanical is the judgement being paid for. The
sweep's own rule -- change nothing you cannot say is wrong -- needs the same.


**It must run alone.** Check `git branch` first. The collapse moves every
package and rewrites every import, so a branch open at the same time conflicts
with all of it. Nothing else on the board may be in flight.

**Why this effort.** More than one session, entirely on breadth. A consistency pass over 234 files, three `store/` functions over 60 lines, `tools/port.py` if the maintainer says it has a future, and a full pipeline run diffed both sides.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim -- it is the Standardised Sub-Agent Prompt Template from
`MASTER_STATE.md` with its fields filled and no step removed.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 08 — Split `cli.py`, collapse the root, clean the codebase
BRIEF: .claude/tasks/done/A08-codebase-cleanup.md
       .claude/tasks/done/A02-cli-package.md   (absorbed, do this first)

PHASES: 1 the cli split, 2 the root collapse, 3 the sweep. Land each green
        before starting the next. Steps 2-7 below apply to the task as a whole.

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/foundations.md
   - .claude/context/state/overview.md
   - .claude/context/state/structural.md
   - .claude/context/state/findings.md
   - .claude/context/decisions/app.md
   This list is complete for your task -- the decisions and state notes are split
   by subject and these are the parts that govern you. Read more only if
   something you hit points at it; decisions_log.md and current_state.md are the
   indexes.
   Measure before you believe anything. Plausible assumptions about this game's
   data have been wrong repeatedly, and confidently.

2. ASK BEFORE WRITING CODE. The maintainer guides architecture personally and
   expects a question round and sign-off. Ask your brief's open questions, plus
   anything it did not anticipate. Do not default your way past a decision that
   is genuinely theirs. Nothing open? Say so and continue.

3. RECORD THE ANSWERS. Decisions go in .claude/context/decisions/<subject>.md
   with their reasoning -- the reasoning is what stops a question being reopened.
   Amend your brief to match. If another worker is live, report your decisions
   instead of numbering them; number 46 was claimed twice.
   What the game's own data cannot settle goes to
   docs/questions-for-the-developer.md, with its evidence.

4. BRANCH, THEN EXECUTE to the standards you read in step 1.
       git switch main && git pull --ff-only 2>/dev/null || true
       git switch -c task-08-<short-slug>
   `main` must stay releasable at every moment: a capture taken from it is
   archived and cannot be regenerated (decision 89).
   A behaviour-preserving move stays behaviour-preserving. If a test must change,
   change it deliberately and say what the new expectation is.

5. VERIFY. All three pass, and you paste the output:
       .venv/Scripts/python.exe -m pytest -q
       .venv/Scripts/python.exe -m ruff check .
       .venv/Scripts/python.exe -m mypy
   Touching extraction or export? Also run the real pipeline and report its row
   and problem counts.

6. UPDATE .claude/MASTER_STATE.md -- your task's row, and any new questions.
   Anything you measured goes in .claude/context/state/<subject>.md.

7. COMMIT, MERGE, RELEASE. Only if step 5 passed.
   - `git status`: account for every file.
   - Write changes/A08-<short-slug>.md, in the same commit; format in
     changes/README.md. `bump: minor` for a new capability, `patch` for a fix or
     refactor. `format: true` only if the SHAPE of the exported data changed --
     measure that by exporting one capture with old code and new and comparing
     the keys, do not judge it (decision 96). Never edit RELEASES.md yourself.
   - One commit. Subject names the task; body says what changed and what you
     measured, not which files. `Co-Authored-By:` trailer naming your model.
   - git switch main && git merge --no-ff task-08-<short-slug>
     If main moved while you worked, merge it into your branch first and re-run
     step 5 before merging back.
   - python -m idleonwikibot release
     Not there yet? Task A16 has not landed. Say so, leave the fragment, stop --
     never assign a number by hand.
   - Never push. Never merge a red branch: leave the work on the branch, say so,
     and stop. Unfinished is reported as unfinished, not merged and called done.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know.
```
