# Dispatch prompt - Task A52

| | |
| --- | --- |
| **Task** | 52 - What we say about a build is true |
| **Brief** | [`.claude/tasks/A52-what-we-say-about-a-build-is-true.md`](../../tasks/done/A52-what-we-say-about-a-build-is-true.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** May take a worktree. Absorbs 53, the README rewrite and the slot spans (decision 94). |

**Why these are one task.** Not because they touch the same files -- they barely
do -- but because they are the same defect wearing four costumes: **the project
asserts things about itself that are not true, or declines to say anything at
all.** Labels that name the wrong build, an art export that differs from itself,
a README describing a codebase that no longer exists, and seven slot spans the
renderer detects and cannot name. A worker who has just established what the
archive actually guarantees is the right one to write the README section about
it, and is the wrong one to spawn twice.

**Why this model.** Four of the five phases end in a judgement, not code:
whether a label is backfilled or the field deleted, what a renderer's identity
*is*, what the README is for, and which evidence is allowed to name a span. The standing temptation is exactly the one
decision 22 refuses -- 48 captures have no label, and inventing plausible ones
makes every report look complete and be wrong.

**Why L.** Five phases, five question rounds, a data change across 48 tracked
captures, a 378-line document re-derived line by line, and a schema widened
under 4,095 existing entries.

**Why now.** `archive capture` is filing sprite exports that cannot be
regenerated, every changelog across a renderer change blames the game for our
formatting, and the README tells a new reader to back up a directory that is in
git.

**The traps worth naming at dispatch.**

1. **`index.stated` is not broken.** It says `1.20` because the bundle says
   `1.20`. "Fixing" it by synthesising a suffix manufactures the false precision
   decision 22 forbids.
2. **Byte-stable is not the goal for the GIFs; byte-stable with the same picture
   is.** A worker that makes the palette deterministic and the colours wrong
   passes every check except the one that matters, and nobody notices until a
   monster looks off.
3. **The README fails by being edited rather than re-derived.** A plausible
   number is exactly the kind that has been wrong since 1.19.
4. **Phase 4 runs last and that is not negotiable.** Written first, it documents
   a state the earlier phases are about to change.
5. **Idleon Efficiency's `*Repo.ts` files are built from THIS bot.** Naming a
   span from one is our own data handed back to us as though it were
   corroboration. Only `data/domain/world-*/**.tsx`, where IE reads the save
   itself, is evidence. **The scoping pass for phase 5 fell into exactly this
   and had to withdraw a name it had called confirmed.**

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 52 - What we say about a build is true
BRIEF: .claude/tasks/A52-what-we-say-about-a-build-is-true.md

This task has five phases. Do 1-4 in order; phase 4 depends on the first three
having settled. Phase 5 is independent and may be done at any point.

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/archive.md -- the archive's rules, including 140.
   - .claude/context/state/logic.md, "Two things found while checking the
     changelog" -- the 247/20 measurement and the label table.
   - .claude/context/state/structural.md -- the GIF finding, and the
     asset-family bug it is NOT an instance of.
   - core/store/stated_version.py -- what the bundle states about itself.
   - core/diff/sections.py:108-140 -- the existing guard and why it was needed.
   - core/sprites/transparent_gif.py -- whole file, before Phase 3. It is 181
     lines and you are changing its algorithm; its docstring argues against you.
   - idleonwikibot/overrides/README.md -- current, and the house tone for Phase 4.
   - idleonwikibot/overrides/names/save_indexes/README.md -- what evidence an
     entry needs, before Phase 5.
   - repos/overrides.py:210-236 -- the entry model Phase 5 has to widen.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST, per phase. Do not trust the brief's numbers; re-take them.
   - How many manifests carry a real label, how many a hash, and what claims
     `1.20b`.
   - The changelog both ways across 1.20b -> 1.20c.
   - Encode the same frames twice and diff; then seed and repeat. **Keep a
     pre-change export of 20+ GIFs** across idle, walking and death -- it is the
     only proof at the end that the picture did not move.
   - Run every command line the README prints. One that errors is a finding.

3. ASK BEFORE WRITING CODE -- once per phase, at the point you reach it. The
   maintainer guides architecture and expects a question round.
   - Phase 1: backfill `manifest.version`, or delete it and read the label from
     one place? Show what each costs.
   - Phase 2: what does a renderer's identity look like? None exists, and without
     one the distortion is undetectable. Then: refuse, warn, or re-derive?
   - Phase 3: **show the options as diffs, not descriptions** -- a deterministic
     search for an unused colour, and a `Random` seeded from frame content. Name
     what the transparency colour must satisfy, so the choice is judged against
     the constraint and not against taste.
   - Phase 4: a full tour, or a front door pointing at `docs/commands.md`? Bring
     **both as real drafts of the same two sections.** Bring the list of commands
     you would leave out, with a reason each.
   - Phase 5: how a span is spelled in an override and how it reads in the
     rendered logic. Show both against a real rule, not described.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/archive.md` for phases 1-3,
     `foundations.md` for phase 4, with the reasoning.
   - **The GIF module docstring is part of the deliverable.** It says the
     algorithm is untouched. After this that is false. Say what changed and why,
     so the next reader does not restore the bug as a fidelity fix.
   - Phase 4's decision includes **what keeps the README true next time**. A doc
     that needs every task to update it is the thing that just failed.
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
   - **Nothing is invented, in code or in prose.** Decision 22: an admitted gap
     beats a plausible claim. 48 unknown labels reported honestly is a pass;
     48 guesses is a fail. A README sentence you did not check comes out.
   - `index.stated` is correct and stays correct.
   - Extend the `provenance` guard rather than writing a second beside it.
   - **The picture does not move** in Phase 3. Module-global seeding is not
     acceptable. Follow the `random.Random(20260829)` convention that exists.
   - **Do not rewrite `archive/` in place until the maintainer has approved the
     diff for one capture.** It is tracked, and this touches 48.
   - Phase 4: every sample output block is pasted from a run you did, on the
     current build. Adapting an old block is how the stale ones got there. Do not
     restate `docs/` in the README -- one subject, one home.
   - **Phase 5: only IE's own save-data readings are evidence.**
     `data/domain/world-*/**.tsx` interprets the save and counts.
     `data/domain/data/*Repo.ts` is generated from THIS bot and is circular --
     a name taken from there is our own data handed back to us. Commented-out
     lines do not count either. **The scoping pass for this phase was fooled by
     exactly this and had to withdraw a confirmed name.** An unnamed span is a
     pass; a guessed one is a fail.
   - **A commit per phase**, reviewable on its own.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - Every capture resolves to a label or is listed as unable to -- paste the
     count. No capture reports a hash as its version. `1.20b` resolves or is
     plainly reported as claimed by nothing.
   - A changelog across a renderer change cannot silently report the distorted
     number. Paste both figures under the new behaviour.
   - **Two full sprite runs, 590 of 590 byte-identical** -- the whole export,
     twice, into two roots. Paste the count.
   - **The picture is unchanged**: your 20+ kept GIFs match frame for frame.
     `reports/sprite-grids.md` and the console summary diff clean.
   - **Every one of the 7 slot spans has a verdict**, with the source that settled
     it named. Spans with no save-data evidence are `unreachable` and listed in
     the developer question list. **No name traces to a `*Repo.ts`** -- say how
     you checked. The 4,095 single-index entries still load and still bind.
   - Every README command line runs -- paste the transcript. Every number, with
     how it was checked, as a table. Every `--help` command documented or
     omitted with a reason. Every `docs/` file linked.
   - The test count has not fallen, and there are new tests that would have
     caught two of these: the same frames encoded twice are equal, and a manifest
     holding a hash where a label belongs.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.
   - Measurements go to `.claude/context/state/logic.md`, **replacing** the "Two
     things found while checking the changelog" section rather than appending
     beside it, and to `structural.md` for the GIF result.

9. FINISH: write `.claude/changes/A52-<slug>.md`, then commit and stop.
   - Declare `bump:` yourself. Say plainly in the fragment that **every GIF's
     bytes move once**, so the next comparison across this boundary is expected
     to show art churn that is not the game's.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **List every README claim you removed
because you could not verify it** -- that list is as much the deliverable as the
new text.
```
