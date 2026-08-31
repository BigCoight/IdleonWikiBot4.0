# Dispatch prompt - Task 57

| | |
| --- | --- |
| **Task** | 57 - The changelog page says what it means |
| **Brief** | [`.claude/tasks/57-the-changelog-page-says-what-it-means.md`](../tasks/57-the-changelog-page-says-what-it-means.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** May take a worktree. |

**Why this model.** Most of this is sentences. The page is not wrong about the
facts -- it reports them in an order and a wording that make a correct page read
as a broken one, and *"1,324 bytes before and 1,324 after"* is the example: every
word true, and a reader concludes the tool is broken. Rewriting those well is the
task, and it is the house voice this project has been strict about. The
highlighting half is plumbing, but the decision inside it -- how syntax colour
and diff colour coexist without a green token reading as an added one -- is a
design call, not a wiring one.

**Why L.** Four phases. Two view functions, one template, a colour key, four
ordering fixes, and a picture diff that is new code rather than rewiring.

**Why now.** The maintainer is reading this page every patch day, and reported
both halves within a minute of each other from the rendered output.

**The traps worth naming at dispatch.**

1. **Do not write a second classifier.** `views.py:449` records the reason: a
   JavaScript one would disagree with the Python one about what a token is, and
   nothing would fail when it did. The highlighting is built server-side and
   stays there.
2. **Do not "fix" the facts.** The byte counts are correct; the sentence around
   them is not. A worker that starts computing a different number has
   misunderstood.
3. **Two colour systems on one line, and phase 4 adds a third.** Diff colour says
   what moved, syntax colour says what a token is, and a changed pixel now needs
   a mark of its own. Getting the extract highlighted and leaving green ambiguous
   has made the page worse, not better.
4. **Phase 3 is four one-line changes and one tempting wrong fix.** Build order
   is not a string or semver sort -- the developer renumbered, so `1.19` is newer
   than `2.35`. `in_build_order` reads the recorded order. A worker that writes a
   comparator looks right today, because no `2.x` capture exists, and is wrong the
   moment one is recovered.
5. **The one resized pair is the one that matters in phase 4.** 18 of 19 align
   and will look right whatever you do. Stretching the 19th to match fabricates
   differences across the whole picture and is the failure nobody would catch.
6. **The maintainer has already ruled on two colours** -- the `?blah` proposal
   colour stays, and the comment lines are fine as they are. Neither is a defect
   to tidy.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 57 - The changelog page says what it means
BRIEF: .claude/tasks/57-the-changelog-page-says-what-it-means.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/app.md -- the app's rules, and Task 49's colour
     decisions, which are not reopened.
   - core/app/views.py:317-348 (the unrenderable block) and :449-556 (where
     highlighting is built, and the comment saying why it is built there).
   - core/app/templates/changelog.html:74-101 -- the layout.
   - core/logic/highlight.py -- Kind, classify, to_app.
   - core/app/views.py:40-55 -- the same ordering bug fixed for the default
     version, naming the picker as still wrong. core/store/archive.py:399 for
     in_build_order.
   - core/diff/changelog_render.py -- how the same marks are drawn outside the
     app, so the two do not drift apart.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. LOOK AT THE PAGE BEFORE CHANGING IT.
         .venv/Scripts/python.exe -m idleonwikibot app
     Open the changelog for 1.20b -> 1.20d. It has all five cases live:
     behaviors.mbs, resources.mbs, scenes.mbs, scene-3.mbs (equal byte counts)
     and scene-78.mbs (different ones), plus a rule extract under CookingR.
   - **Click the report links.** Both 404 today; that is phase 1's first item.
   - 1.20b -> 1.20d also has the 19 redrawn pictures phase 4 needs, including the
     one resized pair, assets/graphics/1x/font-734.png.
   - **Narrow the window until the side-by-side wraps.** That is where the
     filename falls below its own pictures, and it is the case a wide desktop
     window hides. Even unwrapped it is wrong: the name sits beside the pair as
     a third column when it should head the entry.
   - Screenshot or describe each case before you touch it, so the after has
     something to be compared against.

3. ASK BEFORE WRITING.
   - The maintainer guides this and expects a question round first.
   - **Bring the new wording as text, for all five cases.** Sentences are the
     deliverable here; a description of an approach to them cannot be judged.
   - **Bring the colour question as a rendered example**, not a description: one
     rule extract, highlighted, containing an added line and a removed line, so
     it can be seen whether green-the-token and green-the-change are
     distinguishable.
   - Where the key lives -- its own page, a disclosure on the changelog, a
     panel -- is the maintainer's call. Show the options.
   - **Phase 4 as a rendered example, not a description.** Highlighted pixels, a
     heat overlay, old-under-new: show them on a real pair and let the
     maintainer choose. Include what the resized pair does.
   - Phase 1: where the three report links should point, given /assets and
     /sprites do not exist and the reports are files under reports/.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/app.md`, with the reasoning.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-57-<short-slug> ../wt-57 HEAD
         cd ../wt-57
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.

6. EXECUTE, to the standards you read in step 1.
   - **One classifier.** `classify`/`to_app` server-side, as now. No JavaScript
     tokeniser, for the reason written at views.py:449.
   - **The key is generated from `Kind`**, not typed out, so a kind added later
     cannot go missing from it.
   - **Do not change what any number means.** The byte counts are right; only
     the sentence around them changes.
   - The two colour systems stay legible together. If they cannot, say so and
     bring it back rather than shipping an ambiguous line.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **All five unrenderable cases, before and after, as text.** Including
     scene-3.mbs, whose two byte counts are equal.
   - **A file's name heads its entry, above the pictures, at every width you
     checked** -- name the widths, and include one narrow enough to wrap.
   - **The changelog's rule extract is highlighted by the same classifier as the
     rule browser.** Paste the CookingR.CookingSPEED extract.
   - **All four version pickers are in build order, newest first**, and a test
     fails if a fifth appears on `archive.entries()`. Paste the dropdown order.
   - **Every link on the page resolves.** Paste the three table links and their
     destinations.
   - **The third pane renders for all 18 same-size pairs**, and the resized pair
     says it cannot be aligned. Paste both cases.
   - **The key covers every `Kind` that can appear**, and a test proves it: add a
     member to `Kind` and the key gains it, or the test fails.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.

9. FINISH: write `.claude/changes/57-<slug>.md`, then commit and stop.
   - `bump: patch` unless you changed what an export holds. **`format: false`,
     `renderer: false`** -- the app renders, it does not write `_rules.json`. If
     you find otherwise, measure it and say so rather than declaring on a guess.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. Quote every sentence you rewrote, old
beside new -- that is the deliverable, not a summary of it.
```
