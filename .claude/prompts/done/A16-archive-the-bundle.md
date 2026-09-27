# Dispatch prompt — Task A16

| | |
| --- | --- |
| **Task** | 16 — Archive the game's inputs; build `release` |
| **Brief** | [`.claude/tasks/done/A16-archive-the-bundle.md`](../../tasks/done/A16-archive-the-bundle.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready, and the one to run next.** Absorbs Task A14. Decisions 85–88 and 90 settle the shape; three open questions in the brief, ask before building. |

**Why this model.** The code is small; the reasoning around it is not. This
changes what the archive means -- from "the outputs, kept" to "the input, kept" --
and leaves five captures in two different shapes on purpose, with every reader
needing to handle both. The extract-on-demand path has a trap in it: the obvious
place to cache a regenerated artefact is beside the thing it was regenerated
from, which would put derivable data back into the one directory with no backup
and quietly undo decision 50. A worker that has not internalised why the archive
is local will walk into that.

**Why this effort.** More than a session, and it grew. Gzip on capture, storage
keyed by hash with the label moved to an override table, `relabel` and `forget`,
an `index.json` that records which shape an entry is, the blob cache rebuilt and
decompressed, the extract-on-demand path with its cache, the re-derive mode
decision 90 asks for, and enough testing of the mixed archive to be sure the four
grandfathered captures still compare.

**It is also the bootstrap.** Step 7 of your own prompt ends `python -m idleonwikibot
release`, and that command does not exist until you write it. You are the first
task that can complete step 7 rather than stopping at it, and your own fragment is
the first one `release` will ever consume. Every other task on the board is
waiting on this.

**Time-critical.** 1.20's bundle and pak are on disk now because the maintainer
has that build installed. The next Steam patch takes them, and a capture without
its inputs can never be re-derived. Every patch this task waits through costs one
permanently.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim -- it is the Standardised Sub-Agent Prompt Template from
`MASTER_STATE.md` with its fields filled and no step removed.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 16 — Archive the game's inputs; build `release`
BRIEF: .claude/tasks/done/A16-archive-the-bundle.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/foundations.md
   - .claude/context/decisions/archive.md
   - .claude/context/state/overview.md
   - .claude/context/state/archive.md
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
       git switch -c task-16-<short-slug>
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
   - Write changes/A16-<short-slug>.md, in the same commit; format in
     changes/README.md. `bump: minor` for a new capability, `patch` for a fix or
     refactor. `format: true` only if the SHAPE of the exported data changed --
     measure that by exporting one capture with old code and new and comparing
     the keys, do not judge it (decision 96). Never edit RELEASES.md yourself.
   - One commit. Subject names the task; body says what changed and what you
     measured, not which files. `Co-Authored-By:` trailer naming your model.
   - git switch main && git merge --no-ff task-16-<short-slug>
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
