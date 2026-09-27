# Dispatch prompt - Task A47

| | |
| --- | --- |
| **Task** | 47 - Three loops that are not blocked |
| **Brief** | [`.claude/tasks/A47-three-loops-that-are-not-blocked.md`](../../tasks/done/A47-three-loops-that-are-not-blocked.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Absorbs the unblocked halves of Task 4, whose porting half waits on the developer. |

**Why this model.** Every one of the three loops is inference, and inference is
where this project has been wrong most often and most confidently. **127 asset
families match some table's row count exactly and nearly all of it means
nothing.** The work is not producing proposals -- a tool already does that -- it
is refusing the ones that look right, and saying which evidence each survivor
rests on.

**Why this effort.** Three loops, all open-ended, all reading a different corpus.
The save sweep alone is 23 keys transcribed by hand.

**Why it is worth dispatching now.** The port measured against 3.0 is nearly
exhausted and the rest is blocked -- but `unread-sections.md` measures against
**the game**, and **140 of its 149 unread tables were never within 3.0's reach at
all.** The repositories still to gain are not in 3.0. Two earlier rounds took
this route and moved the game's own coverage 133 -> 150 -> 161, so it is proven
rather than speculative.

**The three risks worth naming at dispatch.**

1. **A confident wrong name.** Decision 22 is the whole task: a name that looks
   like an answer is worse than an admitted gap.
2. **Padding a round.** Rounds run out of evidence before they run out of
   candidates. A short round is the correct result, not an underperforming one.
3. **Treating "149 unread tables" as 149 repositories to build.** Plenty of it is
   interface scaffolding no wiki would show, and the report says so itself.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 47 - Three loops that are not blocked
BRIEF: .claude/tasks/A47-three-loops-that-are-not-blocked.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/foundations.md -- decisions 22 and 24 above all.
     They govern all three loops and they are the difficulty, not the preamble.
   - .claude/context/decisions/identification.md -- the naming rules, what the
     save transcription is, why it stopped at 5 of 28 keys, and what a family
     must show before it is proposed.
   - .claude/context/decisions/port.md -- the model shapes and the settled
     questions. Do not reopen them.
   - .claude/context/state/port.md -- the game-versus-3.0 distinction, and the
     two rounds that already took the unread-tables route.
   - idleonwikibot/reports/unread-sections.md, asset-families.md, save-slots.md
   - That list is complete. `decisions_log.md` and `current_state.md` are indexes.
   - Measure before you believe anything. Plausible assumptions about this
     game's data have been wrong repeatedly, and confidently.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span.

2. RE-MEASURE ALL THREE BEFORE STARTING. Every report is stale: unread-sections
   says 1.20a, save-slots was generated from bundle f189f5ea7665 (1.20b), and the
   board's family count disagrees with its own row. The archive is at 1.20c.
   - State each counter before and after, and say which moved because of your
     work and which because the game changed.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides architecture and expects a question round first.
   - **Show every option; do not describe it.** A proposal is a real table, its
     real first row, the real evidence, and what binding it would produce. Take
     the input from the actual corpus, never an invented one.
   - **Which of the 149 unread tables are worth having is a person's judgement**,
     so bring a shortlist with what each would give the wiki -- not a count.
   - **Say which you would choose and why**, then let it be overruled.
   - Never default past a decision that is theirs. Nothing open? Say so, carry on.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/identification.md` for naming,
     `port.md` for anything about repository shape, **with the reasoning**.
   - What the game's data cannot settle -> the developer question list.
   - Another worker live? Report decisions, do not number them.

5. WAIT YOUR TURN, THEN BRANCH.
   - **One working tree.** Clear only when both print nothing:
         git status --porcelain
         git branch --list 'task-*' --no-merged main
   - Busy means **queued, not blocked**. Say what you wait for, then re-check:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
   - Branch (safe to re-run). Never `git switch main` holding uncommitted work:
         git switch -c task-47-<short-slug> 2>/dev/null || git switch task-47-<short-slug>

6. EXECUTE, to the standards you read in step 1.
   - **The rule that governs all three loops: a name that looks like an answer is
     worse than an admitted gap.** A generated report proposes; the maintainer
     confirms into `overrides/`. Nothing reaches a binding unconfirmed.
   - **A size match is a hint and nothing more.** 127 families match some table's
     row count exactly. `unread-sections.md` prints width matches and says this
     itself in its own header.
   - **A short round is the correct result.** Rounds run out of evidence before
     they run out of candidates; do not pad to twenty.
   - **A save value refutes on its own and supports only beside something the
     code already said.** Four real saves refute 148 proposals and name none.
   - **Sweep the reference exhaustively, key by key**, and transcribe by hand --
     reading rather than parsing is what caught a slot being read two
     incompatible ways in one file. Cite file and line for each.
   - **Say what no method reaches**, rather than leaving it blank. A slot nothing
     can reach is a different fact from one nobody has got to.
   - **Every new repository round-trips through the real pipeline**, with row and
     problem counts. A column it cannot prove keeps a neutral name and reaches
     the developer list.
   - **Regenerate `reports/questions-for-the-developer.md` against 1.20c.** It
     currently says every measurement is from 1.19, and it is the artefact Task
     4 is blocked on -- sending a stale one gets an answer about the wrong build.
   - **Do not re-derive the three deferred off-by-ones** as a fresh finding.
   - **Commit as you go**, a loop at a time.
   - **Files in the tree that are not yours: leave them exactly alone.**

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - Every new repository's row and problem counts from the real pipeline.
   - Every proposal shows its evidence; none rests on a bare size match.
   - The save sweep's agreement rate between the two routes, and what neither
     reaches.
   - The developer list regenerated against 1.20c.
   - All three counters restated, before and after.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, the counters, any new
   questions.
   - Measurements go to `.claude/context/state/` -- the file whose subject they
     are, replacing the number they supersede rather than appending beside it.

9. FINISH: write `.claude/changes/A47-<slug>.md`, then commit, merge and release.
   - `bump: minor` if a repository was added; `patch` otherwise. **`format: true`
     only if the shape of exported data changed -- measure it**, and a new
     repository does change what the export holds.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
         git switch main && git merge --no-ff task-47-<short-slug>
         python -m idleonwikibot release
   - **Never push.** The architect pushes. **Never merge a red branch.**

Report what you could not name, and why, in the same detail as what you could.
The ceiling is the deliverable as much as the counters are.
```
