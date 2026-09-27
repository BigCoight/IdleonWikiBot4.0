# Dispatch prompt - Task A51

| | |
| --- | --- |
| **Task** | 51 - A rendering that is wrong, and the check that cannot see it |
| **Brief** | [`.claude/tasks/A51-a-rendering-that-is-wrong.md`](../../tasks/done/A51-a-rendering-that-is-wrong.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) -- six parts now |
| **Status** | **Ready.** Touches `core/logic/rewrite.py` and `core/tools/checks/`. Not beside Task A49, which is in `core/logic/`.  **Worktree: yes** (decision 190) -- writes nothing to `archive/`.|

**Why this matters more than its size.** `ArbitraryCode.CardChanceDaily` renders
a loop whose bound changes every iteration where the game's is fixed -- the
inliner substituted `t = s.h[_]` into a loop whose body reassigns `s`. **The page
says something the game does not do**, and it is published.

**Why no check caught it, and why that is the real finding.** Every check this
project has is a *drop* check or a *value* check. `against_bare` proves nothing
was lost -- and losing a compiler temporary loses nothing it counts. The value
check cannot run this rule at all, since it has effects in a condition. And
`rules_against_the_game` needs a `_customBlock_` counterpart, which this rule has
not got: its `calls` list is empty. **So "0 missing of each kind across all 1,070
rules", the strongest guarantee in the project, is silent here by construction.**

**Why this model.** The fix is small; knowing where to stop is not. The inliner
must **refuse** rather than rewrite, and a worker that makes it cleverer instead
of more careful will produce prettier output carrying the same class of defect
further in. Part C has to be scoped to what is decidable on the parse tree -- a
general "does this mean the same thing" check is the value check, which exists
and already cannot run these rules.

**The three risks worth naming at dispatch.**

1. **Tidying instead of refusing.** A left-behind temporary is the correct answer
   where the inliner cannot keep a value true. **A wrong loop is not.**
2. **Widening into the comma-condition rendering.** Those 21 rules are a
   separate, counted subject. Mixing them in makes the report unreadable.
3. **Reporting the blind spot as an estimate.** Cross the real lists.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 51 - A rendering that is wrong, and the check that cannot see it
BRIEF: .claude/tasks/A51-a-rendering-that-is-wrong.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/logic.md -- the inline-map entry for what Task A29
     fixed, and **why it stopped at statement position**. That boundary is why
     this defect survived, and decision 46 is the seam it stopped at.
   - .claude/context/state/logic.md -- the 97 rules the value check cannot run,
     and the current numbers for all four checks.
   - core/logic/rewrite.py -- the inliner.
   - core/tools/checks/against_bare.py -- the shape a structural check takes
     here, and the reason it cannot see this one.
   - That list is complete.
   - Measure before you believe anything. Plausible assumptions about this
     game's data have been wrong repeatedly, and confidently.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST, and the first measurement is the blind spot.
   - **How many rules are checked by nothing?** Cross the 97 the value check
     cannot run against the rules `rules_against_the_game` compared. A rule in
     neither has no check of any kind. **Report that number before anything
     else** -- it reframes the task.
   - Read `ArbitraryCode.CardChanceDaily` in the bundle yourself and satisfy
     yourself the brief's reading is right. If it is not, say so.
   - Count the self-assignment sites corpus-wide.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides architecture and expects a question round first.
   - **Show every option; do not describe it.** For the inliner's refusal, show
     `CardChanceDaily` rendered under each candidate rule, in full.
   - **Say what the refusal costs elsewhere** -- how many rules gain a
     left-behind temporary, with two or three shown.
   - **Say which you would choose and why**, then let it be overruled.
   - Never default past a decision that is theirs.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/logic.md`, with the reasoning.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190). Your brief allows one, so do not queue.
         git worktree add -b task-51-<short-slug> ../wt-51 HEAD
         cd ../wt-51
   - It checks out its own `archive/`, `exported/latest/`, package and `.claude`
     in about 11 seconds, so you need nothing from the shared tree.
   - **Never link anything into or out of it.** A junction out of a worktree,
     followed by `--force`, is what destroyed the archive once. The tool was
     never the problem.
   - **Never remove it, and never use `--force` on one.** You commit and stop;
     the architect sweeps it.
   - If the worktree cannot be created, fall back to the shared tree and wait:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
         git switch -c task-51-<short-slug> 2>/dev/null || git switch task-51-<short-slug>

6. EXECUTE, to the standards you read in step 1.
   - **The rule that governs this task: the inliner refuses, it does not
     rewrite.** Do not substitute a value whose base is reassigned within the
     scope the substitution lands in. Where it cannot keep the value true it
     leaves the temporary alone, and the rule reads `t = ...` above the loop --
     which is what the game wrote. **A left-behind temporary is not a defect; a
     wrong loop is.**
   - **Extend Task A29's target rule to expression position**, but measure the
     cost first: 29 found that *dropping* the assignment there emptied an operand
     and left a rule ending on a bare `or`. The fix is **do not substitute into
     the target**, not **drop the assignment**.
   - **Part C is scoped to what is decidable on the tree** -- a loop's bound, and
     a name substituted into a scope that reassigns its base. **Do not attempt a
     general meaning check**; that is the value check, it exists, and it already
     cannot run these rules.
   - **Do not touch the 21 comma-effect conditions.** Separate subject.
   - **Part E: 11 of 30 redrawn assets on 1.20b -> 1.20c are not pictures** --
     6 fonts and 5 `.mbs` -- and all 11 are queued for an `<img>` preview that
     renders *"not decodable yet (archived as gzip -- Task A14)"*. **Task A14 does
     not exist**, the reason is wrong, and "yet" promises a fix that is not
     coming. Worse, it loses news: `scene-3.mbs` and `scene-78.mbs` changed, and
     two maps changing rendered as two broken image slots. **A non-image is a
     changed file, not a failed preview**, and each kind has an answer the
     project already holds: **a font renders as its `.png` companion** and says
     whether the glyphs moved or only the spacing (measured: 2 of 5 redrawn, 3
     respaced only); **a scene is named** -- `_scenes.json` says `scene-3` is
     `GrasslandaTown` and `scene-78` is `xSpaceaaTown`; **a table points at the
     report that would show what moved.** Where a picture genuinely cannot be
     shown the message names the remedy, never a task number.
   - **Part F: a redrawn image opens large on click, in the app.** No lightbox
     library -- stdlib, jinja2 and the tokens and focus states Task A42 added.
     Both halves, keyboard closes it.
   - **Part D: `new/` collects sections and never prints them**, while sprite
     sheets -- also empty -- answers in full. **Every group answers, including
     with "none".** And a **logic function that arrived whole** is not the same
     statement as rules added to an existing one: `RoyalG` came with 63. **Read
     that split off the changelog rather than deriving it again** -- `new/` is a
     view, and its own page says the changelog wins.
   - **Say how many rules `_rules.json` gains or loses.** It is archived and
     `logic-diff` compares it.
   - **Commit as you go**, by part.
   - **Files in the tree that are not yours: leave them exactly alone.**

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **The blind-spot count**, stated first, with how it was derived.
   - `CardChanceDaily` rendered beside the bundle's source, with a fixed bound.
   - The self-assignment gone corpus-wide; how many sites.
   - The new check run over all 1,070 rules, **reporting what it found including
     zero**, which is a real result.
   - How many rules changed in `_rules.json`, and `against_bare` still **0
     missing** of each kind.

8. UPDATE `.claude/MASTER_STATE.md` -- your row, any new questions.
   - Measurements go to `.claude/context/state/logic.md`.

9. FINISH: write `.claude/changes/A51-<slug>.md`, then commit, merge and release.
   - `bump: patch` for the fix; **`format: false`** -- this is rendering, and
     `_rules.json`'s shape does not change even though its content may.
   - **Never edit `RELEASES.md`.** You declare a level; the architect's
     merge assigns the number.
   - **You cannot merge from a worktree and must not try.** git refuses --
     `fatal: 'main' is already checked out` -- because the primary tree holds it.
     **Commit, write the fragment, report, and stop.** The architect merges with
     `--no-ff` and runs `release` from `main`. That is decision 95's queue-of-one
     enforced by git rather than remembered.
   - **Never push.** The architect pushes. **Never leave a red branch to merge.**

Report what the new check found, including nothing, in the same detail as what
you fixed. A page that does not lie about a loop is the deliverable.
```
