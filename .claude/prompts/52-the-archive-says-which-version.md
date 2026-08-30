# Dispatch prompt - Task 52

| | |
| --- | --- |
| **Task** | 52 - The archive says which version it holds |
| **Brief** | [`.claude/tasks/52-the-archive-says-which-version.md`](../tasks/52-the-archive-says-which-version.md) |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** May take a worktree -- but see the archive note in step 6. |

**Why this model.** Two of the three parts are judgement, not code. Deciding
whether a label is backfilled or the field is deleted changes what the archive
means; deciding what a renderer's identity *is* determines whether the check can
ever work. And the standing temptation here is the one decision 22 exists to
refuse: 48 captures have no label, and inventing plausible ones would make every
report look complete and be wrong.

**Why M.** The measurement is done. The work is a decision round, a data fix
across 48 tracked files, and one new concept.

**Why now.** Every changelog produced across a renderer change reports our own
formatting as the game's changes -- **247 versus 20** on the last patch. That
number is in a file the maintainer reads.

**The traps worth naming at dispatch.**

1. **`index.stated` is not broken.** It says `1.20` because the bundle says
   `1.20`; that is correct and complete. Do not "fix" it by synthesising a
   suffix -- that manufactures exactly the false precision decision 22 forbids.
2. **`archive/` is tracked in git and LFS holds the paks** (decision 140). A
   backfill is a commit touching 48 captures. **It is not yours to run
   unilaterally.**
3. **The guard already exists.** `diff/sections.py:135` records the manifest's
   disagreement as `provenance` rather than trusting it. Extend that stance;
   duplicating it is the mistake decision 107 names.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 52 - The archive says which version it holds
BRIEF: .claude/tasks/52-the-archive-says-which-version.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/archive.md -- the archive's rules, including 140.
   - .claude/context/state/logic.md, "Two things found while checking the
     changelog" -- the 247/20 measurement and the label table.
   - core/store/stated_version.py -- what the bundle actually states, and the
     21-exact / 28-hotfix-suffix split already measured across 49 captures.
   - core/diff/sections.py:108-140 -- the existing guard, and the comment saying
     why trusting the manifest was wrong.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Do not trust the brief's numbers; re-take them.
   - How many of the 50 manifests carry a real label, and how many a hash.
   - Whether any capture claims `1.20b`, and if none does, what the archive's
     version table is naming.
   - Re-run the changelog both ways across 1.20b -> 1.20c and paste both counts.

3. ASK BEFORE WRITING CODE. There are three questions and all are the
   maintainer's:
   - **Backfill `manifest.version`, or delete it and read the label from one
     place?** Two fields that can disagree is the defect; either answer fixes it.
     Show what each costs.
   - **What does a renderer's identity look like?** None exists. Without one the
     distortion is undetectable. Propose, do not assume.
   - **Refuse, warn, or re-derive automatically** when a comparison spans a
     renderer change? Bring the 247/20 figures to the question.
   Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/archive.md`, with the reasoning.
   - What the data cannot settle -> `reports/questions-for-the-developer.md`,
     named with its section.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-52-<short-slug> ../wt-52 HEAD
         cd ../wt-52
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. That, not the tool, is what destroyed the archive
     once. You commit and stop; the architect sweeps it.

6. EXECUTE, to the standards you read in step 1.
   - **Nothing is invented.** A capture whose label cannot be established is
     reported as unknown. Decision 22: an admitted gap beats a plausible label.
     **48 unknowns reported honestly is a pass; 48 guesses is a fail.**
   - **Do not rewrite `archive/` in place until the maintainer has agreed to the
     specific change.** It is tracked, and this touches 48 captures. Show the
     diff for one capture and get it approved before running it across all.
   - `index.stated` is correct and stays correct. It is `major.minor` because
     that is all the bundle states.
   - Extend the `provenance` guard rather than writing a second one beside it.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **Every capture resolves to a label or is listed as unable to** -- paste the
     count. No capture reports a directory hash as its version.
   - **`1.20b` resolves, or the report says plainly that no capture claims it.**
   - A changelog spanning a renderer change cannot silently report the distorted
     number. Paste both figures under the new behaviour.
   - The test count has not fallen, and there is a test that would have caught a
     manifest holding a hash where a label belongs.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.
   - Measurements go to `.claude/context/state/logic.md`, **replacing** the
     "Two things found while checking the changelog" section rather than
     appending beside it. That section is this task's starting point; when it is
     done, it is history.

9. FINISH: write `.claude/changes/52-<slug>.md`, then commit and stop.
   - Declare `bump:` yourself. If the changelog's behaviour changes across a
     boundary, say so plainly -- that is what lets a later comparison warn
     instead of reporting our change as the game's (decision 96).
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know.
```
