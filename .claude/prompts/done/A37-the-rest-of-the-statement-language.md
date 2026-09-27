# Dispatch prompt - Task A37

| | |
| --- | --- |
| **Task** | 37 - The 205 rules the value check still cannot run |
| **Brief** | [`.claude/tasks/A37-the-rest-of-the-statement-language.md`](../../tasks/done/A37-the-rest-of-the-statement-language.md) |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready, queueable.** Raised by Task A35 on the maintainer's answer. The remaining 205 are counted and grouped by cause, and `tools/against_bare_values` prints the live list. |

**Why this model.** The mechanical half is small -- a line in `value_bundle.py`
or `value_page.py` per convention. The judgement half is not, and it is the half
that can do damage. Deciding that `shout(x)` and
`save.PixelHelperActor[25].shout(x)` are the same read is a claim about the two
implementations, and a worker who gets it wrong does not produce a failing test:
it produces a rule that now *runs* and now *agrees*, with a real disagreement
normalised away. That is the one failure this whole check exists to catch, and
it looks exactly like success.

**Why this effort.** A session. The tool prints the list ordered by how many
rules each convention is worth, the two large groups are already diagnosed, and
two of the four groups are explicitly out of scope -- the brief says count them
and say so rather than half-building an interpreter with reference semantics.

**The risk worth naming at dispatch.** The number is the temptation. 865 of
1,070 is the visible measure and the two cheapest ways to raise it are both
forbidden by the brief: delete the read-spelling safeguard (it stopped 54 false
disagreements being reported as defects), or widen the statement language until
a rule happens to run. Every construct added is a second chance for the two
implementations to agree about the same mistake, which is the entire reason they
are written apart. **A smaller honest number beats a larger one.**

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 37 - The 205 rules the value check still cannot run
BRIEF: .claude/tasks/A37-the-rest-of-the-statement-language.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/foundations.md
   - .claude/context/decisions/logic.md
   - .claude/context/state/overview.md
   - .claude/context/state/logic.md
   - .claude/context/state/findings.md
   - .claude/tasks/done/A35-the-save-as-an-oracle.md -- this task is its
     leftovers. Read what its five interpreter fixes were each worth, and the
     defect each one prevented.
   - tests/test_statements.py, which holds those five as tests. Do not
     re-derive them.
   - That list is complete. `decisions_log.md` and `current_state.md` are indexes.
   - Measure before you believe anything. Plausible assumptions about this game's
     data have been wrong repeatedly, and confidently.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span. Whole files only
     when you will rewrite them; `grep "def test_"` beats reading test bodies.
     The source is ~293,000 tokens and will not fit.

2. MEASURE FIRST. Before anything else, run and paste:
         .venv/Scripts/python.exe -m idleonwikibot.tools.against_bare_values
   - The brief's table is from 1.20b on 2026-08-29 and moves under you. Its
     grouping is the map; your run is the territory.
   - Work the read-spelling list most-common-first, and report what each
     convention was worth. "Fixed a convention" is not a result; "this
     convention was worth 11 rules" is.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides architecture and expects a question round first.
   - Ask your brief's open questions, plus anything it did not anticipate.
   - **Show every option; do not describe it.** A question is one real input and
     what each option would produce from it, side by side. Take the input from
     the actual corpus, never an invented one -- a made-up example hides exactly
     the awkward cases the question is about. Here that means a real rule id, its
     page spelling and its bundle spelling, and the value each side yields.
   - **Say which you would choose and why**, then let it be overruled.
   - Never default past a decision that is theirs. Nothing open? Say so, carry on.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/logic.md`, **with the reasoning**;
     that is what stops a question being reopened. Amend your brief to match.
   - Another worker live? Report decisions, do not number them -- 46 was claimed
     twice.
   - What the game's data cannot settle -> `docs/questions-for-the-developer.md`.

5. WAIT YOUR TURN, THEN BRANCH.
   - **One working tree**, so a second worker waits rather than running beside
     you. Clear only when both print nothing:
         git status --porcelain
         git branch --list 'task-*' --no-merged main
   - Busy means **queued, not blocked**. Say what you wait for, then re-check:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
   - Branch (safe to re-run). Never `git switch main` holding uncommitted work:
         git switch -c task-37-<short-slug> 2>/dev/null || git switch task-37-<short-slug>

6. EXECUTE, to the standards you read in step 1.
   - **The rule that governs this task: a smaller honest number beats a larger
     one.** Two ways to raise the count are forbidden, and both look like
     progress. Do not weaken the read-spelling check -- it is what stopped 54
     false disagreements. Do not widen the statement language to make a rule
     run -- every construct added is a second chance for the two sides to agree
     about the same mistake.
   - **Every convention you unify needs a test that would fail if it unified two
     reads that are genuinely different.** The dangerous outcome of this task is
     not a crash; it is a rule that quietly starts agreeing.
   - **The 41 non-range loops are a rendering job before they are a checking
     job.** Fix `logic/` so the page states a bound, and the checker follows for
     free. If it does not follow, say so rather than patching the checker.
   - **The 12 object-constructing rules and the 5 that never return are out of
     scope.** Count them, name them, and say what each would actually need.
     Reference semantics in the interpreter is a bigger build than the statement
     runner was, and a rule with effects and no value is a third outcome, not a
     failure.
   - A test that must change, changes deliberately, and you say what the new
     expectation is.
   - **Commit to your branch as you go**, whenever a piece is green.
   - **Files in the tree that are not yours: leave them exactly alone.** Do not
     commit, stash, `git clean`, or move them. Say in your report that they were
     there.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - Re-run `tools.against_bare_values` and paste the after-table beside the
     before-table from step 2. Report **disagreements as prominently as
     agreements**: a rule that newly runs and newly disagrees is the most
     valuable thing this task can produce.
   - Also re-run `tools.rules_against_the_game`; it stood at 1,527 agree / 14
     differ and this task must not move that the wrong way.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.
   - Measurements go to `.claude/context/state/logic.md`.

9. FINISH: write `.claude/changes/A37-<slug>.md`, then commit, merge and release.
   - Format in `changes/README.md`. `format: true` only if the SHAPE of exported
     data changed -- measure it, do not judge it.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
         git switch main && git merge --no-ff task-37-<short-slug>
         python -m idleonwikibot release
   - **Never push.** The architect pushes. **Never merge a red branch.**

Report the rules you could not run, and why, in the same detail as the ones you
could. The ceiling is the deliverable as much as the count is.
```
