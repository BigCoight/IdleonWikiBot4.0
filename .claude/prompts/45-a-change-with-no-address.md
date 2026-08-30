# Dispatch prompt - Task 45

| | |
| --- | --- |
| **Task** | 45 - A change with no address, no colour, and nowhere to go and look |
| **Brief** | [`.claude/tasks/45-a-change-with-no-address.md`](../tasks/45-a-change-with-no-address.md) |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Ordered after Task 43, which produced the 1.20c pages this is measured on. |

**Why this model.** Three of the four parts are small. The one that is not is
deciding **what a location may honestly say**, and it is decision 22 in a new
place: a wrong address is worse than no address, because a reader will go and
look. The specimen also shows why a careless fix makes it worse -- the page says
an edit happened *"9 times"* when the game made **three** changes and the
compiler wrote each of them three times. A worker that adds locations without
noticing that will produce nine confident, wrong addresses.

**Why this effort.** A session. The structure to hang a location on already
exists, the colour machinery already exists and simply never fires, and Part D
reads answers other comparisons already compute.

**The three risks worth naming at dispatch.**

1. **Inventing an address.** A line number is not one -- the rule is re-wrapped
   for display, so a line number describes our layout and moves when the wrapping
   does.
2. **Reporting a compiler repetition as several edits.** True about the
   rendering, false about the game.
3. **Part D becoming a second implementation.** Every count it shows is already
   computed. If it disagrees with the changelog, the changelog is right.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 45 - A change with no address, no colour, and nowhere to go and look
BRIEF: .claude/tasks/45-a-change-with-no-address.md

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
   - Count the edit bullets across all 8 pages and classify each: does an
     enclosing branch exist for it, or does it genuinely have no derivable
     address? That split is the size of Part A.
   - Confirm the diff-fence path fired zero times on this patch.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides architecture and expects a question round first.
   - **Show every option; do not describe it.** Render **the real
     `BoatUpgCostQty` bullet** every way under consideration -- markdown diff
     fence, HTML with three colours, whatever you propose for a "changed" term --
     and put them side by side. A description of a colour scheme cannot be
     judged; a rendered page can.
   - **Part B's real question:** markdown's diff fence has two colours, not
     three. Ask whether "changed" is a third kind at all, or two edits the app
     happens to draw together. **One format must not invent a distinction another
     cannot show**, so decide it on the structure.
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
   - **The rule that governs this task: do not invent an address.** Where the
     enclosing structure is not derivable, say the count and say nothing else --
     which is what the page does today and is correct in that case. **A wrong
     location is worse than a count, because a reader will go and look.**
   - **Collapse a count that is one edit the compiler repeated.** Where you
     cannot establish that, report the number **and say it counts occurrences**,
     so nobody reads nine strings as nine changes.
   - **A location is content, so it goes on `EditLine`**, not into a renderer.
     Two renderers assembling the same sentence is how they come to disagree.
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

9. FINISH: write `.claude/changes/45-<slug>.md`, then commit, merge and release.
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
