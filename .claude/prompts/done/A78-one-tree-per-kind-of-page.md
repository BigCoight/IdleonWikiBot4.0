# Dispatch prompt - Task A78

| | |
| --- | --- |
| **Task** | 78 - One tree per kind of page |
| **Brief** | [`.claude/tasks/A78-one-tree-per-kind-of-page.md`](../../tasks/done/A78-one-tree-per-kind-of-page.md) |
| **Model** | **Sonnet** |
| **Effort** | **S** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. |

**Why this model.** A move with a clear acceptance: the same pages under
different paths. The one judgement in it -- whether an empty `logic/` should
exist -- is named in the brief and is a sentence, not a design.

**Why S.** Two writers, one uploader, and thirteen modules that name the tree.

**Why now.** The layout is settled while only two kinds of page exist. A third is
coming, and the rule that separates them today is a leading underscore.

**The traps worth naming at dispatch.**

1. **This changes paths and nothing else.** A page's content and its published
   title are byte-identical afterwards. If a title moves, something has been
   misunderstood.
2. **The shape below `changes/` stays.** `<Category>/<Repo>.txt` came from 3.0
   and Task A76's comparison against its 72 reference files depends on it. Only
   the parent directory is renamed.
3. **The underscore rule goes, and its job has to be done by something.**
   `repo/` and `changes/` both publish, to different page-name schemes. The
   uploader currently infers "not pages" from a name; it should be told which
   tree it is walking.
4. **A worktree checks out almost no `generated/`.** Task A77 made a missing build
   skip rather than fail, so a green worktree here proves less than it looks --
   verify the export against the main checkout's data and say how.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 78 - One tree per kind of page
BRIEF: .claude/tasks/A78-one-tree-per-kind-of-page.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - core/wiki/export.py:111 -- writes the entity tree.
   - core/cli/wiki.py:212 -- writes the changelog tree; :318-330 is the
     uploader's walk and the underscore rule.
   - core/wiki/changes.py:70 -- the filing convention, in its own words.
   - overrides/layout/changelog_pages.toml -- Task A76's list of which
     repositories publish. You are not changing it.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST.
   - The current tree: ten repository directories and `_changes/`.
   - **Keep a copy of the export before you touch it.** It is how you prove
     afterwards that only paths moved.
   - How many modules name `wikitext`, and whether the path is already a
     constant anywhere.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **Whether `logic/` is created empty or not created at all**, with your
     reason. A directory that always exists and is always empty claims something
     writes it.
   - How the uploader learns which tree it is walking -- an argument, a type, a
     table -- shown as a diff rather than described.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decision -> `.claude/context/decisions/foundations.md`, with the reasoning.
   - Another worker live? Report decisions, do not number them.
   - `../wt-70` is someone else's tree. Leave it alone.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-78-<short-slug> ../wt-78 HEAD
         cd ../wt-78
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.

6. EXECUTE, to the standards you read in step 1.
   - **Paths move; content and titles do not.**
   - **The shape below `changes/` is unchanged** -- `<Category>/<Repo>.txt`.
   - **Delete the underscore rule** rather than leaving it as a second guard.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **Every page compared by title and content against the copy you kept** --
     same set, same text, different paths. A count is not the proof.
   - **The uploader's page list is unchanged**, and it no longer reads a name to
     decide what a directory is.
   - **Task A76's comparison against 3.0's 72 files reports the same numbers.**
   - Say whether you verified against the main checkout's data or the worktree's.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A78-<slug>.md`, then commit and stop.
   - `bump: patch`. **`format:` measured** -- the exported tree's paths change,
     which a consumer reading the directory sees, so measure rather than assume.
     **`renderer: false`.**
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know.
```
