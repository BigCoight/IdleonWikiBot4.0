# Dispatch prompt - Task A50

| | |
| --- | --- |
| **Task** | 50 - Everything named, and a way to judge it |
| **Brief** | [`.claude/tasks/A50-everything-named.md`](../../tasks/done/A50-everything-named.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) -- and the largest L on this board by a distance |
| **Status** | **Ready.** Ordered after 48 and 49 if either is running.  **Worktree: yes** (decision 190) -- writes nothing to `archive/`.|

**This task inverts the project's default and the worker must understand that
before it starts.** Until now nothing is named unless the evidence proves it;
from here everything carries a proposed name and the evidence is what you sort
by. **That is not a repeal of decision 22** -- 22 is about what *binds*, and
nothing about binding moves. A worker that reads this as "22 is over" will
publish guesses.

**Why this model.** Three different hard things in one task. The naming is
inference at a scale this project has never attempted -- 1,693 bare subscripts
against 124 confirmed names today, so the corpus is about to gain twenty
proposals for every confirmed fact it holds. The confidence model is where that
either becomes useful or becomes noise with a decimal point. And the review
surface removes friction that has been doing real safety work.

**Why this effort.** Several sessions. The store must be settled before a name is
proposed, the naming rounds are open-ended, and the surface cannot be judged
until there are real proposals in it.

**The four risks worth naming at dispatch.**

1. **A fabricated name where no route reaches.** The maintainer settled this:
   **`unreachable` is a verdict**, recorded with the routes tried.
   `save.TowerInfo[9..17]` is the worked example -- one indexed write in the
   whole bundle, and the reference names no `Tower` index.
2. **A confidence score nobody can define.** It must be a written function of
   which routes agree, and **agreement only counts between routes proven
   independent** -- Task A24 checked that for `idleon-efficiency` and any new
   route needs the same check.
3. **Bulk accept.** The numbers will invite it and it must not exist. Slowness
   has been stopping bad names; **evidence in front of the eye replaces it, not a
   threshold.**
4. **A proposal leaking into default output.** Verified closed in three layers
   -- the flag is opt-in, `core/store/` never passes it so the patch-day path
   *cannot* write one into a capture, and a hand run of
   `logic --markdown --with-proposals` prints a loud warning. **Keep all three.**
   The check remains that `logic --markdown` without the flag comes out
   byte-identical.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 50 - Everything named, and a way to judge it
BRIEF: .claude/tasks/A50-everything-named.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/foundations.md -- **decisions 22 and 24 first.**
     This task runs under them, not around them. 22 is about what binds; nothing
     about binding changes here.
   - .claude/context/decisions/identification.md -- every naming route, what
     `idleon-efficiency` is and is not (76c), why the transcription stopped, and
     the proposed/confirmed scheme this generalises.
   - .claude/context/decisions/app.md -- 151 to 153: what the app may do, and how
     a destructive act is confirmed.
   - .claude/context/state/logic.md -- the span, input and corpus measurements.
   - idleonwikibot/reports/ -- unread-sections, save-slots, unknown-indexes,
     asset-families, logic-inputs. The live backlogs.
   - idleonwikibot/overrides/save_indexes.toml and section_indexes.toml -- the
     two files that become folders. Read their headers; they say what they are.
   - That list is complete. `decisions_log.md` and `current_state.md` are indexes.
   - Measure before you believe anything. Plausible assumptions about this
     game's data have been wrong repeatedly, and confidently.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST, every subject, and keep the baseline.
   - Re-count each backlog; the brief's figures are 1.20c and move.
   - **Export the default logic markdown and keep it.** It is the only proof at
     the end that no proposal leaked into output.
   - **Count what is confirmed today**, per subject. That is the denominator the
     proposals will dwarf, and the report must state both.

3. ASK BEFORE WRITING CODE. There are three real questions here.
   - **The confidence function.** Bring it as a written rule with **a worked
     example from the real corpus for each band**, not a description. A score
     nobody can define is decision 22 with a decimal point.
   - **What the review view orders by.** Impact times uncertainty is the obvious
     axis; show the first screen under each candidate ordering, with real rows.
   - **The folder layout for the whole of `overrides/`.** The brief proposes five
     -- `names/`, `tables/`, `sprites/`, `layout/`, `archive/` -- with all 30
     files placed. Show the real tree, and say where you disagree. `port_map.toml`
     is the placement worth arguing about.
   - **The split of `save_indexes` and `section_indexes` into per-table files.**
     Show a real file, before and after.
   - **Show every option; do not describe it.** Take the input from the actual
     corpus, never an invented one.
   - **Say which you would choose and why**, then let it be overruled.
   - Never default past a decision that is theirs.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/identification.md`, with the
     reasoning. This changes the naming posture, so say plainly what moved and
     what did not.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190). Your brief allows one, so do not queue.
         git worktree add -b task-50-<short-slug> ../wt-50 HEAD
         cd ../wt-50
   - It checks out its own `archive/`, `exported/latest/`, package and `.claude`
     in about 11 seconds, so you need nothing from the shared tree.
   - **Never link anything into or out of it.** A junction out of a worktree,
     followed by `--force`, is what destroyed the archive once. The tool was
     never the problem.
   - **Never remove it, and never use `--force` on one.** You commit and stop;
     the architect sweeps it.
   - If the worktree cannot be created, fall back to the shared tree and wait:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
         git switch -c task-50-<short-slug> 2>/dev/null || git switch task-50-<short-slug>

6. EXECUTE, in the brief's order: the store, then the naming, then the surface.
   The store comes first because everything writes into it.

   THE RULE OVER ALL OF IT: a proposal is not a name. Only `confirmed` binds,
   confirming stays the maintainer's act, and the default output must not change.

   - **`unreachable` is a verdict and it is the answer where no route reaches.**
     Record which routes were tried. **Do not invent a name to reach 100%** --
     coverage is measured over rows with a verdict, not rows with a name, and a
     run reporting 100% named while fabricating has failed.
   - **Confidence is derived, never assigned**, and **agreement only counts
     between independent routes.** Check independence before letting a new route
     raise a score, the way Task A24 checked it for `idleon-efficiency`.
   - **A size or shape match is not a proposal** (decision 24). 127 asset
     families match some table's row count exactly and nearly all of it meant
     nothing.
   - **`idleon-efficiency` is a second opinion, never a source.** A name from it
     alone stays a proposal; disagreement with our own inference is a finding to
     report, not a tie broken in their favour.
   - **A rejected proposal is never proposed again.** Without that state the
     review queue only grows.
   - **Build no bulk-accept control**, and reject must be as easy as accept.
   - **An edit from the app writes the file a human would edit**, in the same
     format, so the text route keeps working.
   - **The rule browser gains a dropdown of the 57 logic functions**, mirroring
     the data browser's 165-repository one. **The function is the unit, not the
     rule** -- 1,069 in a flat list is not the ask. **Keep the search box**: a
     dropdown serves "I know where I am going" and search serves "I do not".
     **They compose** -- the dropdown narrows to a function, the search filters
     what is shown, and `residue only` works with both. The dropdown carries an
     **"all functions"** entry, which is today's behaviour and is how a reader
     finds a rule when they do not know which function holds it.
   - **A hand edit survives regeneration.** The folder split is what makes that
     possible; prove it by regenerating twice. **`index_atlas.write_overrides`
     already merges rather than replaces, and its docstring records why: five
     hand-worked entries were lost the first time a run replaced the file
     outright. Do not lose that behaviour in the move.**
   - **Moving `overrides/` changes every import path and every reader.** Same
     shape as decision 102's move, same risk: the code fails loudly and **nothing
     tests a document.** Grep the briefs, prompts, decisions and reports.
   - **Every override file's header states whether code writes it**, and what a
     regeneration does to a hand edit. `versions.toml` currently claims to be the
     only written one and **that is false** -- `section_indexes.toml` is written
     too.
   - **Do not promote anything to `confirmed`.**
   - **Keep the three layers that stop a proposal reaching a capture**: the flag
     opt-in, `core/store/` never passing it, and the warning on a hand-run
     `--markdown`. The second is the strongest -- it is an absent code path
     rather than a remembered check -- so do not add a way for the pipeline to
     pass the flag "for completeness".
   - **Commit as you go**, by part and by subject.
   - **Files in the tree that are not yours: leave them exactly alone.**

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **`logic --markdown` without `--with-proposals` is byte-identical** against
     the tree kept in step 2. Paste it. This is the check that the inversion did
     not leak.
   - **The verdict split per subject**: confirmed, proposed, rejected,
     unreachable -- and the unreachable ones with their `tried` lists.
   - The confidence function, written down, with a worked example per band.
   - Regenerate twice; show a hand edit surviving.
   - The review view's first screen, and what it ordered by.
   - **Show that there is no way to accept in bulk**, and what one accept looks
     like end to end.
   - The archived `_rules.json` untouched.

8. UPDATE `.claude/MASTER_STATE.md` -- your row, the counters, any new questions.
   - Measurements go to `.claude/context/state/` -- the file whose subject they
     are, replacing the number they supersede.

9. FINISH: write `.claude/changes/A50-<slug>.md`, then commit, merge and release.
   - `bump: minor` -- the store and the review surface are new capabilities.
     **`format: false`** if nothing confirmed changed, which it should not have;
     measure rather than judge.
   - **Never edit `RELEASES.md`.** You declare a level; the architect's
     merge assigns the number.
   - **You cannot merge from a worktree and must not try.** git refuses --
     `fatal: 'main' is already checked out` -- because the primary tree holds it.
     **Commit, write the fragment, report, and stop.** The architect merges with
     `--no-ff` and runs `release` from `main`. That is decision 95's queue-of-one
     enforced by git rather than remembered.
   - **Never push.** The architect pushes. **Never leave a red branch to merge.**

Report what no route reaches, and why, in the same detail as what you named. The
ceiling is the deliverable as much as the coverage is.
```
