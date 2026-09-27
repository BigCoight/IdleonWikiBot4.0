# Dispatch prompt - Task A45

| | |
| --- | --- |
| **Task** | 45 - A change with no address, no colour, and nowhere to go and look |
| **Brief** | [`.claude/tasks/A45-a-change-with-no-address.md`](../../tasks/done/A45-a-change-with-no-address.md) |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Ordered after Task A43, which produced the 1.20c pages this is measured on. |

**The marking scheme is settled** (maintainer, 2026-08-30): the whole rule
prints below the edit details, folded, with the changes marked in place --
removed struck through, new bold and green, changed italic and red, **never
git's `+`/`-` gutter**. That removes the largest question this task would have
had.

**Why this model.** What is left is a judgement the specimen makes plain: the
page reports an edit *"9 times"* where the game made **three** changes and the
compiler wrote each three times. **Showing the rule makes the nine visible; it
does not make nine true.** A worker that ships the marking and leaves the count
has made the wrong number easier to see rather than fixing it.

**Why this effort.** A session. The structure carries the marks already, the
renderers are three and small, and Part D reads answers other comparisons
already compute.

**The three risks worth naming at dispatch.**

1. **Reporting a compiler repetition as several edits.** True about the
   rendering, false about the game.
2. **A marking that vanishes in a renderer with no colour.** These pages are
   tracked and pushed, and **GitHub strips `style` attributes** -- which is
   exactly why the emphasis carries all three states on its own.
3. **Part D becoming a second implementation.** Every count it shows is already
   computed. If it disagrees with the changelog, the changelog is right.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 45 - A change with no address, no colour, and nowhere to go and look
BRIEF: .claude/tasks/A45-a-change-with-no-address.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/foundations.md -- decision 22 above all: a
     plausible wrong answer is worse than an admitted gap. This task is that
     rule applied to a location.
   - .claude/context/decisions/app.md -- 145 to 149 for what a changelog may
     say, 163 and 164 for the one-term bar and the whole-rule fallback, and Task
     26's entry for the `, twice` rule this revisits. Read 26's reason before
     deciding it has expired.
   - .claude/context/state/logic.md -- the one-term bar tables, so you know what
     the term path was built to fix.
   - core/diff/changelog.py -- `EditLine`, `RuleLine`, and the module docstring
     saying content is assembled on the structure and not in the renderers.
   - core/diff/whole.py -- `MarkedLine` and `mark()`, the marking that works.
   - core/diff/changelog_render.py -- line 172, the diff fence that never fired.
   - core/app/views.py -- the third renderer.
   - That list is complete. `decisions_log.md` and `current_state.md` are indexes.
   - Measure before you believe anything. Plausible assumptions about this
     project have been wrong repeatedly, and confidently.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST, on the real pages.
   - Read `generated/exported/1.20c/changelog/logic/Sailing.md` and the rule it
     is about, `generated/exported/1.20c/logic/Sailing.md`. **Work out for
     yourself why the page says 9 and the game changed 3** before writing
     anything. If you get a different number, say so -- the brief's is a reading
     of one rule and it is a hypothesis like any other.
   - Count the edit bullets across all 8 pages, and how many report a repeat
     count. For each of those, establish whether the count is places or
     occurrences. That split is the size of the count fix.
   - Confirm the diff-fence path fired zero times on this patch, and say what it
     is for once the whole rule prints under every changed rule -- it may now be
     redundant, and that is worth reporting rather than leaving two paths.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides architecture and expects a question round first.
   - **Show every option; do not describe it.** Where something is genuinely
     open, render **the real `BoatUpgCostQty` page** each way and put them side by
     side. A description cannot be judged; a rendered page can.
   - **The marking scheme is settled and is not open**: removed is struck
     through, new is bold and green, changed is italic and red, colour added with
     a `<span style>` the emphasis survives without. Not git's `+`/`-`. Ask about
     what implementing it turns up, not about the scheme.
   - **Part D's real question:** a directory of copies is browsable and
     duplicates bytes; a manifest plus links is cheap and needs something to open
     it. **Show both, with the real 79 new assets in them.**
   - **Say which you would choose and why**, then let it be overruled.
   - Never default past a decision that is theirs. Nothing open? Say so, carry on.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/app.md`, with the reasoning.
   - Another worker live? Report decisions, do not number them.

5. WAIT YOUR TURN, THEN BRANCH.
   - **One working tree.** Clear only when both print nothing:
         git status --porcelain
         git branch --list 'task-*' --no-merged main
   - Busy means **queued, not blocked**. Say what you wait for, then re-check:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
   - Branch (safe to re-run). Never `git switch main` holding uncommitted work:
         git switch -c task-45-<short-slug> 2>/dev/null || git switch task-45-<short-slug>

6. EXECUTE, to the standards you read in step 1.
   - **The rule that governs this task: the rule is the address.** Print it
     below the edit details, marked in place, folded in a `<details>` block, once
     per rule and not once per edit. **Do not invent a location in prose** -- a
     wrong one is worse than none, because a reader will go and look.
   - **The marking must survive a renderer with no colour.** GitHub strips
     `style`, and these pages are tracked and pushed there. Check it.
   - **Collapse a count that is one edit the compiler repeated.** Where you
     cannot establish that, report the number **and say it counts occurrences**,
     so nobody reads nine strings as nine changes.
   - **The marking is content, so it goes on the structure**, not into a
     renderer. How it is drawn is each renderer's business; *what changed* is
     not. Two renderers deciding that separately is how they come to disagree.
   - **Part D is a view, never a second implementation.** Read what the
     comparisons already computed. If it disagrees with the changelog, the
     changelog is right and you have found a defect -- report it, do not paper
     over it.
   - **Part D must not hide unnamed art.** 75% of the game's pictures have no
     repository behind them; show the internal name where there is no display
     name.
   - **Report new sprite sheets and say which produced animations.** A new
     monster whose grid cannot be derived is one override line away, and listing
     only the ones that cut cleanly hides it.
   - **Part C is measurement only.** Report what the 12 edits would look like as
     marked blocks; **do not change the threshold.**
   - **Part E is two small defects Task A43 found.** Bare `logic` resolves the
     installed build by hash instead of the newest capture, and its error then
     suggests a command that would make the mess permanent -- Rule 4 is
     implemented in five commands of six. And `sections-diff 1.20b 1.20c` prints
     `1.20a -> 1.20c`, reading the label out of the manifest's provenance rather
     than using the one it was given: **the right comparison under the wrong
     name, which a reader cannot detect.** Check the other three diffs too.
   - **Do not change what a rule says.** This is presentation; `_rules.json` is
     archived and comparing it is what the diff does.
   - **Commit as you go**, a part at a time.
   - **Files in the tree that are not yours: leave them exactly alone.**

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - Re-run `changelog 1.20b 1.20c` and paste `Sailing.md` before and after.
   - The `BoatUpgCostQty` bullet names **three branches**, or states plainly that
     it is counting occurrences.
   - Report the split across all 12 edits: how many carry an address, how many
     say why they have none.
   - Paste one edit rendered by all three renderers, and confirm they agree about
     what kinds exist.
   - `new/` exists for 1.20c, its counts match the changelog's, and you paste its
     listing.
   - **The archived `_rules.json` is byte-identical.**

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.
   - Measurements go to `.claude/context/state/logic.md`.

9. FINISH: write `.claude/changes/A45-<slug>.md`, then commit, merge and release.
   - `bump: minor` -- `new/` is a capability the export did not have.
   - **`format: false`** unless the shape of exported data changed; a new
     directory beside the others is not a change to an existing artefact's shape,
     but measure rather than judge.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
         git switch main && git merge --no-ff task-45-<short-slug>
         python -m idleonwikibot release
   - **Never push.** The architect pushes. **Never merge a red branch.**

Report what you could not give an address to, and why, in the same detail as what
you could. A reader who can go and check the change is the deliverable.
```
