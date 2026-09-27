# Dispatch prompt - Task A59

| | |
| --- | --- |
| **Task** | 59 - The changelog is a document, not a transcript |
| **Brief** | [`.claude/tasks/A59-the-changelog-is-a-document-not-a-transcript.md`](../../tasks/done/A59-the-changelog-is-a-document-not-a-transcript.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready, and it runs AFTER 57.** 57 corrects what the page says; this rearranges it. Running them together means resolving both in one template. |

**Why this model.** Two hard parts and neither is markup. The first is the
element-level diff inside a nested field -- deciding how deep to recurse and
where stopping is honest rather than lazy, on a `drops` list where one changed
entry currently reports nine. The second is that this is a redesign with a
reference: the wiki's format is the target and the temptation is to copy its
markup rather than learn what makes it readable, which is grouping, separation of
new from changed, and one line per field.

**Why L.** Four comparisons, a new render path off `result`, a nested diff, and
a page that has to stay usable at 165 repositories.

**Why now.** The maintainer reads this page every patch day and has now reported
its formatting three times in one sitting.

**Why after 57.** 57 rewrites the same template: it fixes the dead report links,
makes a file's name its title, reorders four version pickers, adds a colour key
and a third image pane. Both tasks in flight means both resolving edits to
`changelog.html`, and 59 would be arranging a page whose corrections have not
landed.

**The traps worth naming at dispatch.**

1. **`body` is not yours to delete.** It is what the CLI prints, and
   `changelog_render.py` is built around it. This task stops the *app* using it.
   A `changelog` run must come out byte-identical.
2. **The facts do not move.** 16 of 165 repositories changed on 1.20b -> 1.20d
   before and after. A rearrangement that changes a count has a bug in it.
3. **The nested diff is where this earns its keep and where it can run away.**
   `drops` keyed by index is tractable; recursing into arbitrary structure
   forever renders a wall. Decide the depth, state the reason.
4. **Do not fetch the wiki.** The maintainer's screenshots are the
   specification, and opening those pages crashed the app once already. Work from
   the brief.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 59 - The changelog is a document, not a transcript
BRIEF: .claude/tasks/A59-the-changelog-is-a-document-not-a-transcript.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/app.md -- the app's rules, including Task A57's,
     which have just landed and are the starting point.
   - core/app/views.py -- ChangelogContext and the four Comparison objects.
   - core/diff/data.py -- ExportDiff, RepoDiff, RowChange, FieldChange.
   - core/app/templates/changelog.html -- what prints `body` today.
   - core/diff/changelog_render.py -- the CLI renderer that must keep working.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE AND LOOK FIRST.
         .venv/Scripts/python.exe -m idleonwikibot app
     Open the changelog for 1.20b -> 1.20d: 16 of 165 repositories changed, and
     the data comparison's `body` is about 34,000 characters of pre-rendered
     text. Read the page as a person trying to find one change.
   - **Capture the CLI's output before you touch anything.**
         .venv/Scripts/python.exe -m idleonwikibot changelog 1.20b 1.20d > before.txt
     It must be byte-identical at the end. Keep it outside the repository.
   - Find the `Glowfish` row in `EnemyRepo` and print its `FieldChange` for
     `drops`. That one value is the whole case for the nested diff.

3. ASK BEFORE WRITING.
   - The maintainer guides this and expects a question round first.
   - **Bring one repository rendered, as a page**, not as a description. Pick a
     repository with added, removed and changed rows so all three appear. A
     layout cannot be judged from prose.
   - **Bring the nested-diff depth as a proposal with the `drops` case shown at
     each depth you considered**, including the one you would refuse.
   - Ask how a page with 165 repositories should open: everything collapsed,
     changed expanded, or the first N. It decides whether the page is usable.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/app.md`, with the reasoning.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-59-<short-slug> ../wt-59 HEAD
         cd ../wt-59
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.

6. EXECUTE, to the standards you read in step 1.
   - **Render from `result`. Leave `body` alone** -- the CLI owns it.
   - **Do not change what any comparison computes.** This renders the same
     facts; if a count moves, you have introduced a bug, not an improvement.
   - **Do not fetch the wiki.** The screenshots in the brief are the spec, and
     loading those pages crashed the app once already.
   - Collapsing and tabbing work without a framework; the app ships no
     dependencies and gains none here.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **`changelog 1.20b 1.20d` is byte-identical to `before.txt`.** Paste the
     diff result.
   - **16 of 165 repositories, before and after.** Paste both.
   - **The `Glowfish` drops case rendered element by element.** Paste it.
   - **A changed field shows old and new on one line**, old struck through, and a
     new entry shows no old side. Paste one of each.
   - **The page does not scroll sideways** and every group collapses cleanly with
     165 repositories present. Name the widths you checked.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.

9. FINISH: write `.claude/changes/A59-<slug>.md`, then commit and stop.
   - `bump: minor`. **`format: false`, `renderer: false`** -- the app renders and
     writes no export artefact. If you find otherwise, measure it and say so.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. Say what you chose not to nest, and why.
```
