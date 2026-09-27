# Dispatch prompt - Task A58

| | |
| --- | --- |
| **Task** | 58 - The app explains itself |
| **Brief** | [`.claude/tasks/A58-the-app-explains-itself.md`](../../tasks/done/A58-the-app-explains-itself.md) |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** May take a worktree. **Run it after 57** if both are queued -- 57 changes what three of these pages look like and adds a fourth pane to one of them. |

**Why this model.** Documentation fails here by being plausible. The README told
readers for two months to back up a directory that was in git, and every sentence
in it looked fine. This page has to be written from runs, not from reading the
code and describing what it seems to do -- and the "how to populate the fields"
half has no existing text to lean on, so it is written from scratch against files
whose rules differ per file.

**Why M.** One document, but it covers seven routes, five override folders and a
write path, and every claim has to be exercised.

**Why now.** The maintainer asked for it, and the app has grown a review view
that writes to the package, a commands page that can run `update`, and a rule
browser -- none of it written down anywhere.

**Why after 57.** 57 rewrites the changelog's unrenderable block, adds a colour
key, reorders four version pickers and adds a third image pane. Documenting those
pages first means documenting a state about to change -- the same trap that made
the README stale.

**The traps worth naming at dispatch.**

1. **Do not restate `docs/commands.md`.** It is generated from the argument
   parser precisely so it cannot go stale; a hand-written copy of it in another
   file can and will. Link it.
2. **"Which files may I edit" is per file, not per folder.** Every TOML declares
   `WRITTEN BY CODE:` in its own header and the answers differ inside one
   directory. A folder-level generalisation here is wrong in both directions.
3. **The tone to match is `overrides/README.md`**, not the old README. It stayed
   true because it says what a folder *claims*; a page that lists what a folder
   *holds* is stale on the next commit.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 58 - The app explains itself
BRIEF: .claude/tasks/A58-the-app-explains-itself.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - README.md -- the front door this links from, and its house voice.
   - idleonwikibot/overrides/README.md -- the tone to match, and the best
     document in the repository.
   - idleonwikibot/overrides/names/save_indexes/README.md -- what a folder-level
     README looks like when it is done well.
   - core/app/server.py -- every route it answers.
   - core/app/views.py -- what each page is built from.
   - core/naming/store.py:61 -- which subjects the review view can write.
   - docs/architecture.md and docs/commands.md -- what already exists, so you
     link rather than duplicate.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. RUN IT BEFORE YOU DESCRIBE IT.
         .venv/Scripts/python.exe -m idleonwikibot app
   - Open every route and use it. A page you did not open is a page you are
     guessing about.
   - **Confirm one proposal in the review view and look at what changed on
     disk**, then decide whether to keep or revert it -- that write path is the
     part with no documentation at all, and describing it from the code is how
     this page gets a sentence wrong.
   - Establish what each page does with an empty or partial archive. A reader
     following this from a fresh clone has neither a capture nor an export.

3. ASK BEFORE WRITING.
   - The maintainer guides this and expects a question round first.
   - **Bring the outline and one section written in full**, so the voice can be
     judged before the whole page exists.
   - Ask whether the four `overrides/` folders with no README should get one
     here, or in their folders, or not at all. Three of the five are
     undocumented and the answer changes what this page has to carry.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/app.md`, with the reasoning,
     including **what keeps this page true next time**.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-58-<short-slug> ../wt-58 HEAD
         cd ../wt-58
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.

6. EXECUTE, to the standards you read in step 1.
   - **Nothing is asserted that you did not exercise.** Decision 22 applies to
     prose: a confident wrong sentence is worse than an admitted gap. The README
     told readers to back up a directory that was in git, and it read perfectly.
   - **Every sample output is pasted from a run on the current build.**
   - **Do not restate `docs/commands.md`** or `docs/architecture.md`. Link them.
   - **Whether a file may be hand-edited is read from its own header**, per file.
     Do not generalise per folder.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **Every route in server.py is described, and every route described exists.**
     Paste both lists and the comparison.
   - **Every command line in the page runs** -- paste the transcript.
   - **The editable/generated split is measured** -- paste the counts and the
     command that produced them.
   - Every link in the page resolves, and README links to it.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.

9. FINISH: write `.claude/changes/A58-<slug>.md`, then commit and stop.
   - `bump: patch`, **`format: false`, `renderer: false`** -- documentation. If
     you changed code, say so loudly; that was not this task.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **List anything you could not establish and
left out** -- that list is part of the deliverable.
```
