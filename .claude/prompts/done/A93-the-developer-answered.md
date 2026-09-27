# Dispatch prompt - Task A93

| | |
| --- | --- |
| **Task** | 93 - The developer answered |
| **Brief** | [`.claude/tasks/A93-the-developer-answered.md`](../../tasks/done/A93-the-developer-answered.md) |
| **Document** | [`docs/developer-notes.md`](../../docs/developer-notes.md) — the developer's own words, verbatim |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. **Absorbs Task A98.** |

**Why this model.** Most of it is transcription, and transcription is not where
this goes wrong. It goes wrong at the three or four places where the document is
cut off, or where the developer contradicts themselves, or where a name is
offered for a column our own measurement says holds one constant. Each of those
is a judgement, and taking the comfortable answer publishes a wrong name with an
author's authority behind it.

**Why M.** 75 columns across 16 tables, plus six tables to check and two
questions to close.

**Why now.** Decision 22 has kept guesses out of the models for a year at the
cost of leaving 173 columns as `x1`. This is the author answering, and it is
43% of them.

**The traps worth naming at dispatch.**

1. **`Titans` 5-8 stay unnamed.** The developer says they were *"gonna be for
   elemental resistence"* and then *"huh i guess i went with something else."*
   Our own measurement says they hold `1` in all 35 rows. **An author's
   uncertainty is not a licence to guess** -- this is the single most tempting
   wrong move in the task.
2. **`filler` is an answer, not a gap.** The developer saying a column holds
   nothing is better information than `x7`, because it says nobody need look
   again. Record it as what it is, and never as unknown.
3. **The document is cut off in three places.** `CosmoUpgrades`, `WeeklySHOP`
   and `AlchemyDescription` end mid-comment. Take what is there; infer nothing
   from where it stops or from a neighbouring table's shape.
4. **This is not a naming sweep.** Task A86 was, and it is done. Rename only what
   the document names, and cite it on every field you touch.
5. **`MainQuests` is task A98's half and the document does not cover it.** It
   asks the same question from the other side: is one call site enough evidence
   to name a field? `x2` had three and was named; `x3[0]` and `x1[1]` have one
   each. Answer it once and apply it both ways.
6. **Check the name against the values.** A column the developer calls `Max LV`
   that holds `0` in every row is a finding worth reporting, not a name to take
   quietly.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 93 - The developer answered
BRIEF: .claude/tasks/A93-the-developer-answered.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - **docs/developer-notes.md, in full.** Its header says what kind of document
     it is and where it is thin. It is the developer's own formatting; do not
     tidy it.
   - reports/questions-for-the-developer.md, questions 3 and 10 -- what it
     answers, and the per-column measurements already taken.
   - core/tools/reports/unnamed_columns.py -- why the question is asked per
     column of a section rather than per field.
   - .claude/context/decisions/foundations.md -- task A86's decisions on telling
     a measured name from an inherited one. This is that machinery's largest
     use.
   - models/base.py -- `column()`, and how a field binds to a position.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the brief is the architect's; re-take them.
   - Which of question 3's columns the document answers, and which it does not.
   - **For every name you are about to take, look at what the column actually
     holds.** A name that disagrees with 35 rows of data is a finding.
   - The six tables the document covers that question 3 never asked about.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **Any name that disagrees with the values**, with both sides shown.
   - **How the citation is recorded on a field**, so a reader can tell a name
     with an author behind it from a derived one.
   - **Whether `ButtonTasks` now folds into `Scaling`**, given question 10 is
     answered -- task A83 left that open deliberately.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with reasoning.
   - **Shrink question 3** to what is still open, and answer question 10.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-93-<short-slug> ../wt-93 HEAD
         cd ../wt-93
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - **Write only inside your own worktree.**
   - **A worktree checks out almost no `generated/`.** Verify against the main
     checkout's data and say how.

6. EXECUTE, to the standards you read in step 1.
   - **Take only what the document names.** Infer nothing.
   - **`Titans` 5-8 stay as they are**, with the reason recorded where the next
     reader meets it.
   - **`filler` is recorded as filler**, distinctly from unknown.
   - **Cite the document on every field you rename.**
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **Names taken, counted against the 75**, and every one you declined with
     its reason.
   - **Question 3's new opening count**, and question 10 answered.
   - **The six unasked tables**: agreeing, or the finding.
   - **A field showing `filler` and a field showing unknown**, side by side.
   - **`format` measured** against a full export either side.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A93-<slug>.md`, then commit and stop.
   - `bump: minor`. **`format:` measured** -- renaming an exported field moves
     it. **`renderer:` measured** -- a renamed rule input changes rendered logic
     text, so check rather than assume.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**
   - **Residue goes in `.claude/tasks/<slug>.md` with no number**, and you say so
     in your report. The architect numbers it at merge.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **List every name you declined and why** --
the maintainer can take a question back to the developer, and that list is what
they would take.
```
