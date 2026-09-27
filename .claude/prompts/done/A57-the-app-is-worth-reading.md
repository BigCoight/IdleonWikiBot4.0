# Dispatch prompt - Task A57

| | |
| --- | --- |
| **Task** | 57 - The app is worth reading |
| **Brief** | [`.claude/tasks/A57-the-app-is-worth-reading.md`](../../tasks/done/A57-the-app-is-worth-reading.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. **Safe alongside Task A56** -- disjoint source trees; see below. |

**Why these are one task.** All six phases edit `core/app/` and most of them edit
`templates/changelog.html`. Split, they would spend their time resolving each
other's conflicts in one file, and the documentation phase would describe a page
the next task was about to rewrite -- which is exactly how the README went stale.
Absorbs 58 and 59 (decision 94).

**Why this model.** Three of the six end in a judgement. Where a dead link should
point. How deep an element-level diff recurses before it renders a wall. How
three colour systems -- diff, syntax, changed-pixel -- share one page without a
green token reading as an added line. The markup is the easy part.

**Why L.** Six phases, a new render path off `result`, a nested diff that does
not exist yet, a picture diff, and a document written from runs.

**Why now.** The maintainer reads this page every patch day and reported five
separate things off it in one sitting.

**Parallel safety.** Task A56 touches `core/extract/`, `core/naming/`,
`overrides/names/save_indexes/` and `reports/save-spans.md`, and nothing under
`core/app/`. **Checked, disjoint.** Both will edit `MASTER_STATE.md` and
`context/state/`, which conflict every time two tasks run and are resolved by
keeping both sides -- except the board table, where each worker updates only its
own row.

**The traps worth naming at dispatch.**

1. **`body` is not yours to delete.** It is what the CLI prints and
   `changelog_render.py` is built around it. This stops the *app* using it; a
   `changelog` run must come out byte-identical.
2. **The facts do not move.** 16 of 165 repositories on 1.20b -> 1.20d, before
   and after. A rearrangement that changes a count has a bug in it.
3. **The nested diff is where this earns its keep and where it runs away.**
   `drops` keyed by index is tractable; arbitrary recursion renders a wall.
4. **The one resized pair is the whole risk in phase 5.** 18 of 19 align and look
   right whatever you do. Stretching the 19th fabricates differences across the
   entire picture and nobody would catch it.
5. **Do not write a second classifier**, and **do not write a version
   comparator.** Both reasons are recorded in the code: `views.py:449` and the
   renumbering that makes `1.19` newer than `2.35`.
6. **Do not fetch the wiki.** The screenshots in the brief are the specification.
   Opening those pages crashed the app once already.
7. **Phase 6 is written last and from runs.** The README told readers for two
   months to back up a directory that was in git, and every sentence read fine.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 57 - The app is worth reading
BRIEF: .claude/tasks/A57-the-app-is-worth-reading.md

Six phases, in order. 1-2 are corrections that survive any layout, 3 is the
rearrangement, 4-5 decorate the new structure, 6 writes it down.

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/app.md -- the app's rules, and Task A49's colour
     decisions, which are not reopened.
   - core/app/views.py:40-55 (ordering, and the comment naming the picker as the
     half that was missed), :317-348 (the unrenderable block), :449-556
     (highlighting, and why it is built server-side).
   - core/diff/data.py -- ExportDiff, RepoDiff, RowChange, FieldChange.
   - core/app/templates/changelog.html -- what prints `body` today.
   - core/diff/changelog_render.py -- the CLI renderer that must keep working.
   - core/logic/highlight.py -- Kind, classify, to_app.
   - core/store/archive.py:399 -- in_build_order.
   - idleonwikibot/overrides/README.md -- phase 6's tone.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE AND LOOK FIRST.
         .venv/Scripts/python.exe -m idleonwikibot app
     Open the changelog for 1.20b -> 1.20d. It carries every case: the three
     .mbs tables, scene-3.mbs with equal byte counts, scene-78.mbs with
     different ones, 19 redrawn pictures including the one resized pair
     (assets/graphics/1x/font-734.png), a rule extract under CookingR, and 16 of
     165 repositories changed.
   - **Click the report links.** Both 404 today; that is phase 1's first item.
   - **Narrow the window until the side-by-side wraps**, where a file's name
     falls below its own pictures.
   - **Capture the CLI's output before you touch anything**, outside the repo:
         .venv/Scripts/python.exe -m idleonwikibot changelog 1.20b 1.20d > <scratch>/before.txt
   - Print the Glowfish row's FieldChange for `drops`. That one value is the
     whole case for the nested diff.

3. ASK BEFORE WRITING -- once per phase, at the point you reach it. The
   maintainer guides this and expects a question round.
   - Phase 1: where the three report links should point, given /assets and
     /sprites do not exist and the reports are files under reports/. **Bring the
     new wording as text** -- sentences are the deliverable, and a description of
     an approach to them cannot be judged.
   - Phase 3: **one repository rendered, as a page**, with added, removed and
     changed rows all present. And the nested-diff depth as a proposal showing
     the `drops` case at each depth you considered, including the one you refuse.
     Ask how a page with 165 repositories should open.
   - Phase 4: **a rendered example**, not a description -- one rule extract with
     an added and a removed line, so it can be seen whether green-the-token and
     green-the-change are distinguishable. Where the key lives is the
     maintainer's call; show the options.
   - Phase 5: highlighted pixels, a heat overlay, old-under-new -- show them on a
     real pair, including what the resized pair does.
   - Phase 6: the outline and one section in full, so the voice can be judged.
     Ask whether the three README-less overrides folders get one here, in their
     folders, or not at all.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/app.md`, with the reasoning,
     including what keeps phase 6's page true next time.
   - **Task A56 may be running.** Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-57-<short-slug> ../wt-57 HEAD
         cd ../wt-57
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.

6. EXECUTE, to the standards you read in step 1.
   - **Render from `result`. Leave `body` alone** -- the CLI owns it.
   - **Do not change what any comparison computes.** If a count moves, that is a
     bug you introduced, not an improvement.
   - **One classifier**, server-side, for the reason at views.py:449. **No
     version comparator** -- in_build_order reads the recorded order.
   - **The picture does not lie**: a resized pair says it cannot be aligned.
   - **Do not fetch the wiki.** The brief's screenshots are the specification.
   - Collapsing and tabbing without a framework; the app ships no dependencies
     and gains none here.
   - Phase 6: nothing asserted that you did not exercise; every sample pasted
     from a run; whether a file may be hand-edited is read from its own header,
     per file, never generalised per folder.
   - **A commit per phase**, reviewable on its own.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **`changelog 1.20b 1.20d` is byte-identical to before.txt.** Paste the diff.
   - **16 of 165 repositories, before and after.** Paste both.
   - **Every link on the page resolves.** Paste the three and their destinations.
   - **scene-3.mbs before and after**, whose two byte counts are equal.
   - **All four version pickers in build order, newest first**, and a test that
     fails if a fifth appears on archive.entries(). Paste the dropdown order.
   - **The Glowfish drops case rendered element by element**, with the depth
     limit and its reason.
   - **A file's name heads its entry at every width you checked** -- name them,
     including one narrow enough to wrap.
   - **The rule extract highlighted by the same classifier as the rule browser**,
     and a key generated from Kind: add a member and the key gains it, or a test
     fails.
   - **The third pane for all 18 same-size pairs**, and the resized pair saying
     it cannot be aligned. Paste both.
   - **Every route in server.py is described in docs/app.md and every route
     described exists.** Paste both lists. Every command line in it runs.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A57-<slug>.md`, then commit and stop.
   - `bump: minor`. **`format: false`, `renderer: false`** -- the app renders and
     writes no export artefact. If you find otherwise, measure it and say so
     rather than declaring either flag on a guess.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. Quote every sentence you rewrote, old beside
new, and say what you chose not to nest and why.
```
