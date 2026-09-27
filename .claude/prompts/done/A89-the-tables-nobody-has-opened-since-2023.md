# Dispatch prompt - Task A89

| | |
| --- | --- |
| **Task** | 89 - The tables nobody has opened since 2023 |
| **Brief** | [`.claude/tasks/A89-the-tables-nobody-has-opened-since-2023.md`](../../tasks/done/A89-the-tables-nobody-has-opened-since-2023.md) |
| **Note** | [`.claude/notes/wiki-tables-we-could-generate.md`](../../notes/wiki-tables-we-could-generate.md) — the survey, read it first |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. |

**Why this model.** The survey removed the discovery, so what is left is
judgement: which tables we should replace, which are somebody's hand-work that
generating would destroy, and one table the note itself says it has not
confirmed. Every wrong answer here reaches a public wiki.

**Why M.** One table shown end to end, a proposal for the rest, and a five-row
fix.

**Why now.** `SlabOrder` was last edited **2023-01-20** and 16 pages read it.

**The traps worth naming at dispatch.**

1. **`AreaData` must not be generated whole.** `x`, `y`, `Size` and the two
   colour columns are hand-placed so the world map draws correctly. Generating
   them wrecks the map. Only `Area`, `World` and `ID` are ours.
2. **Accurate is not the same as ours.** `Items`, `Cards`, `Stamps` and
   `AnvilCraft` were measured and are current -- `AnvilCraft` agrees on all 410
   rows. They are listed in the note so nobody measures them again. Do not.
3. **`DefenseList` is unconfirmed and the note says so.** It reads like a curve,
   and task A83 has just moved curves into `models/common/scaling.py`. Confirm we
   hold it before proposing it; "we do not hold this" is a perfectly good answer.
4. **Never walk the wiki with a browser.** The sweep used `action=cargotables`,
   `cargofields`, `cargoquery`, `list=search`, `prop=revisions` and
   `prop=transcludedin`, all read-only. Do the same. A browser session against
   these pages has taken this application down twice.
5. **Nothing is uploaded.** Reading needs no account; publishing is the
   maintainer's decision, as it was for 66 and 76.
6. **A derived column looks exactly like a stale one**, and a normaliser can
   invent a disagreement. The note has both worked examples -- 411 rows that
   were not wrong, and 27 that were 6.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 89 - The tables nobody has opened since 2023
BRIEF: .claude/tasks/A89-the-tables-nobody-has-opened-since-2023.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - **.claude/notes/wiki-tables-we-could-generate.md, in full.** It is the
     survey this task rests on: every table with its rows, its storing page, its
     last-edit date and what reads it, plus what was measured and found current.
   - core/wiki/data_pages.py -- how a data page and its store template are made.
   - core/wiki/client.py -- the read-only API client, and why reading needs no
     account.
   - .claude/context/decisions/foundations.md -- 66's and 76's decisions on what
     gets published, which this does not reopen.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the note is somebody else's; re-take them.
   - The 32 tables, which ten are ours, and the one-page/per-page split.
   - `SlabOrder`: its 1,847 rows against ours, by row and value.
   - **Read one table's storing page in full before proposing anything**, so you
     have seen the shape you are replacing.
   - Through `api.php` only. Never a browser.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **Which tables you would replace, and which you would leave**, with the
     reason on each. This is a proposal; the maintainer decides.
   - **`DefenseList`: do we hold it?** Answer before it appears on any list.
   - **`SlabOrder` shown end to end**, ours beside the wiki's.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with reasoning.
   - Measurements -> `.claude/context/state/wiki.md`.
   - Another worker live? Report decisions, do not number them.
   - `../wt-86` is someone else's tree. Leave it alone.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-89-<short-slug> ../wt-89 HEAD
         cd ../wt-89
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - **Write only inside your own worktree.** The last note of this kind was
     found untracked in `main`'s working tree, which is how work goes missing.
   - **A worktree checks out almost no `generated/`.** Verify against the main
     checkout's data and say how.

6. EXECUTE, to the standards you read in step 1.
   - **Nothing is uploaded.** Read-only, throughout.
   - **`AreaData`'s hand-placed columns are not generated.**
   - **Do not re-measure what the note found current.**
   - **Know what a column means before calling it wrong.**
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **`SlabOrder` compared row by row and value by value**, both counts.
   - **The proposal**: each one-page table, replace or leave, with its reason.
   - **`DefenseList` answered** either way.
   - **The five achievement renames**, as a five-row change.
   - **Proof nothing was written to the wiki.**
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A89-<slug>.md`, then commit and stop.
   - `bump: minor`. **`format:` measured** -- new wikitext output makes it true.
     **`renderer: false`.**
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**
   - **Residue goes in `.claude/tasks/<slug>.md` with no number**, and you say so
     in your report. The architect numbers it at merge.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **Say which tables you would leave alone
and why** -- that half is as much the answer as the ones you would replace.
```
