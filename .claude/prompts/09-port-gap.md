# Dispatch prompt — Task 09

| | |
| --- | --- |
| **Task** | 09 — Close the port gap from 3.0 |
| **Brief** | [`.claude/tasks/09-port-gap.md`](../tasks/09-port-gap.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Triage and tracker done 2026-08-25; porting ready.** Independent of every other task. The next dispatch is the first porting batch — the item repositories, then the enemy group (decision 58). Shape is settled by decisions 53 and 56–58, so a porting worker asks nothing before starting. |

**Why this model.** The triage is the hard part and it is a judgement task, not a typing one. Deciding whether `EnemyRepo` became `MonsterRepo` means checking sections and fields, and a wrong call records a missing repository as done — the worst outcome available here, and one that hides itself. **This was not hypothetical: the brief itself proposed two renames, and both were wrong.** The same pressure applies to every port — a column mapping that is guessed rather than proven produces data that looks right. This is 'never emit a plausible-looking value' applied to two thirds of the data layer, and it is the task where a cheaper model would most plausibly produce 102 confident wrong answers.

**What the first pass found, and why the model earned its keep.** The brief's own headline numbers were measured against the wrong 3.0 tree — there are two on disk and they differ by 45 repositories. Taking the brief at its word would have produced a tracker that was wrong in the same way as the one it replaced.

**Why this effort.** More than one session before the first repository is even ported, and that is how it went: the whole first session was 165 repositories triaged with evidence per row and the tracker rebuilt to measure coverage rather than generator failures. Porting starts at `ItemRepo` and `SpecificItemRepo`, and neither is small: `SpecificItemRepo` is 20 item subtypes over 11 dependency repositories, 6 of them still unported, and `ItemRepo` sits on 10 dependencies of which **all 10** are unported (two are the wiki repositories decision 3 drops, so it builds without them). Its own L. The batches after it should be sized by the maintainer.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim -- it is the Standardised Sub-Agent Prompt Template from
`MASTER_STATE.md` with its fields filled and no step removed.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 09 — Close the port gap from 3.0
BRIEF: .claude/tasks/09-port-gap.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/foundations.md
   - .claude/context/decisions/port.md
   - .claude/context/state/overview.md
   - .claude/context/state/port.md
   - .claude/context/state/structural.md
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
       git switch -c task-09-<short-slug>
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
   - Write changes/09-<short-slug>.md, in the same commit; format in
     changes/README.md. `bump: minor` for a new capability, `patch` for a fix or
     refactor. `format: true` only if the SHAPE of the exported data changed --
     measure that by exporting one capture with old code and new and comparing
     the keys, do not judge it (decision 96). Never edit RELEASES.md yourself.
   - One commit. Subject names the task; body says what changed and what you
     measured, not which files. `Co-Authored-By:` trailer naming your model.
   - git switch main && git merge --no-ff task-09-<short-slug>
     If main moved while you worked, merge it into your branch first and re-run
     step 5 before merging back.
   - python -m idleonwikibot release
     Not there yet? Task 16 has not landed. Say so, leave the fragment, stop --
     never assign a number by hand.
   - Never push. Never merge a red branch: leave the work on the branch, say so,
     and stop. Unfinished is reported as unfinished, not merged and called done.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know.
```
