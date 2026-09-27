# Dispatch prompt - Task A90

| | |
| --- | --- |
| **Task** | 90 - Two gates before the wiki work |
| **Brief** | [`.claude/tasks/A90-two-gates-before-the-wiki-work.md`](../../tasks/done/A90-two-gates-before-the-wiki-work.md) |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. **Written by the wiki agent as a finding; the acceptance is the architect's.** |

**Why this model.** Both gates loosen what a guard refuses, and both guards were
written for a real reason that is still right. The failure mode is not a crash --
it is overwriting an editor's work on a public wiki with no record that it
happened, which is unrecoverable by us and invisible to them.

**Why M.** Two narrow actions beside existing guards, and a naming fix.

**Why now.** It blocks the wiki work entirely. 58 repositories across 37
articles need all three kinds of write and only one is reachable.

**The traps worth naming at dispatch.**

1. **Do not weaken `only_data` or `is_ours`.** Both refusals are correct for the
   case they were written for, and the docstring's reasoning survives intact
   under create-once. Add a narrower action beside the guard; never loosen it.
2. **A page the bot creates must not carry the marker.** Carrying it makes the
   bot own the page forever, which is the opposite of create-once. `Action.CREATE`
   and `Action.EDIT` already exist in `upload.py` -- the distinction has a home.
3. **`--adopt` is not the tool and is not yours.** Pointing it at `Spelunking`
   would stamp *"this page is generated. Edits here are overwritten."* on 69 KB
   of somebody's prose and lore. Leave it byte-identical.
4. **The one-off edit must not be reachable in bulk.** One page, named
   explicitly, diffed, applied once. A flag that can take a list is the same
   accident with more steps.
5. **Nothing is uploaded by this task.** It builds the ability. The maintainer
   decides when it is used and the wiki agent does the wiki work.
6. **Never walk the wiki with a browser.** `api.php` only; it has taken this
   application down twice.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 90 - Two gates before the wiki work
BRIEF: .claude/tasks/A90-two-gates-before-the-wiki-work.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - core/wiki/data_pages.py -- `only_data` and its docstring. The reasoning it
     gives is still right and your change has to keep all of it.
   - core/wiki/upload.py -- `MARKER`, `is_ours`, `Action.CREATE` / `Action.EDIT`,
     `--adopt`, and `credentials_home`.
   - core/wiki/README.md -- whose the presentation pages are.
   - .claude/notes/wiki-tables-we-could-generate.md -- why this is blocking, and
     the Spelunking numbers.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. The brief's numbers are the wiki agent's; re-take them.
   - What `only_data` refuses today, and what each refusal protects.
   - Every path that reaches a write, and which of the three kinds each serves.
   - **Read `Spelunking`'s wikitext once, through api.php**, so you have seen
     what a one-off article edit would be touching. Never a browser.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **How create-once is expressed** -- a new action, a mode, a parameter --
     shown as a diff rather than described.
   - **What the one-off edit is called, and how it is kept un-bulkable.**
   - **Whether a created presentation page is ever revisited**, and if so by
     what.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with reasoning.
   - Another worker live? Report decisions, do not number them.
   - `../wt-86` and `../wt-88` are other people's trees. Leave them alone.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-90-<short-slug> ../wt-90 HEAD
         cd ../wt-90
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - **Write only inside your own worktree.** Two findings this week were left
     in `main`'s working tree, which is how work goes missing.

6. EXECUTE, to the standards you read in step 1.
   - **Never loosen a guard.** Add a narrower action beside it.
   - **A created page carries no marker.**
   - **`--adopt` unchanged. No article adopted. Nothing uploaded.**
   - **The two-step confirmation stays.** Nothing here makes a run quieter.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **Create-once shown both ways**: a create that works, an edit refused.
   - **A created page read back, carrying no marker.**
   - **The one-off edit: one page, diffed, applied once** -- and a test that
     passing it a list fails.
   - **`--adopt` byte-identical**, and `is_ours` still refusing what it refused.
   - **`credentials_home` says which it is.**
   - **Proof nothing was written to the live wiki.**
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A90-<slug>.md`, then commit and stop.
   - `bump: minor`. **`format: false`, `renderer: false`** -- this changes what
     may be written, not the shape of anything exported.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**
   - **Residue goes in `.claude/tasks/<slug>.md` with no number**, and you say so
     in your report. The architect numbers it at merge.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know.
```
