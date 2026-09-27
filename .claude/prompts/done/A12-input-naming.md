# Dispatch prompt — Task A12

> **FOLDED INTO TASK 11, 2026-08-26 (decisions 94 and 107). Do not dispatch.**
> The spec was merged into Task A11's brief and this task's own brief was
> retired -- two files a worker read to learn one thing. Dispatch
> [`11`](A11-expression-simplify.md) instead.

---


> **ABSORBED INTO TASK 11, 2026-08-26 (decision 94). Do not dispatch this.**
> The work is unchanged and still has to happen; it runs inside Task A11 so that
> one worker pays the read-in once. Dispatch [`11`](./A11-*.md) instead, and read this
> file's brief as part of it.

---


| | |
| --- | --- |
| **Task** | 12 — Name the logic inputs |
| **Brief** | [`.claude/tasks/A12-input-naming.md`](../../tasks/done/A11-expression-simplify.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready**, but it is a proposal loop like Task A10 — it ends when the maintainer stops confirming, not when the code runs. Three open questions in the brief, including where the name appears at all. |

**Why this model.** This is inference, and the failure mode is silent. All 1,802 input names are minified, so there is no existing convention to match and nothing to check a guess against; `t` means the atom index in one rule and something else in the next. Decision 22 is the whole problem in one line — a confidently wrong good-looking name is worse than `t`, because `t` admits it is unidentified and `atomIndex` on the wrong parameter does not. Weighing four kinds of evidence and declining to propose when none of them holds is exactly where a weaker model produces 1,802 plausible answers.

**Why this effort.** More than one session, and it does not finish. Building the evidence gatherer across four sources is a session on its own; after that it is rounds of twenty proposals, each needing the maintainer's confirmation, with the evidence improving as Task A10 confirms more section indices.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim -- it is the Standardised Sub-Agent Prompt Template from
`MASTER_STATE.md` with its fields filled and no step removed.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 12 — Name the logic inputs
BRIEF: .claude/tasks/done/A11-expression-simplify.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/foundations.md
   - .claude/context/decisions/logic.md
   - .claude/context/decisions/identification.md
   - .claude/context/state/overview.md
   - .claude/context/state/logic.md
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
       git switch -c task-12-<short-slug>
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
   - Write changes/A12-<short-slug>.md, in the same commit; format in
     changes/README.md. `bump: minor` for a new capability, `patch` for a fix or
     refactor. `format: true` only if the SHAPE of the exported data changed --
     measure that by exporting one capture with old code and new and comparing
     the keys, do not judge it (decision 96). Never edit RELEASES.md yourself.
   - One commit. Subject names the task; body says what changed and what you
     measured, not which files. `Co-Authored-By:` trailer naming your model.
   - git switch main && git merge --no-ff task-12-<short-slug>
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
