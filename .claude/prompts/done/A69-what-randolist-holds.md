# Dispatch prompt - Task A69

| | |
| --- | --- |
| **Task** | 69 - What RANDOlist holds |
| **Brief** | [`.claude/tasks/A69-what-randolist-holds.md`](../../tasks/done/A69-what-randolist-holds.md) |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. Disjoint from `../wt-63`. |

**Why this model.** 58 rows name themselves and that half is nearly mechanical.
The other 51 are the task: they are bare numbers, nothing in the bundle says what
they are, and the tempting move is to write down the name of whatever function
reads them and call the row named. Twelve entries already do exactly that, so the
wrong answer is not hypothetical -- it is the existing state, and a worker will
read it as the pattern to follow.

**Why M.** One section, 115 rows, a route that already exists.

**Why now.** The maintainer asked. And `content` is used 5 times across 153
section-index entries, so this section is the case that shows whether the route
works at all.

**The traps worth naming at dispatch.**

1. **A reader's name is not the row's name.** `performETCaction` reads row 0;
   row 0 is the World 1 monsters. Both facts are worth having and they are not
   the same fact. Do not let the second be replaced by the first.
2. **Do not clear the count.** 51 rows may end unnamed and that is a pass.
   Decision 22: an admitted gap beats a plausible name, and this project has a
   developer list for exactly this.
3. **Never index `RANDOlist` by position.** `stated_version.py` finds the version
   banner by pattern because the row moves whenever the developer adds one
   (decision 174). Naming a row is not a licence to depend on where it sits.
4. **The 24 existing entries are somebody's work.** Establish whether the schema
   can hold a reader's name and a content name together before overwriting any.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 69 - What RANDOlist holds
BRIEF: .claude/tasks/A69-what-randolist-holds.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/identification.md -- decisions 22 and 24.
   - overrides/names/section_indexes/README.md -- what evidence an entry needs
     and what rule, function and content each claim.
   - overrides/names/section_indexes/RANDOlist.toml -- the 24 entries as they
     stand, and RandoListo2.toml beside it.
   - core/naming/verdicts.py:147 -- how the three evidence kinds are ranked.
   - core/store/stated_version.py -- the one thing that reads this section
     today, and its account of why it never indexes by position.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the brief is the architect's; re-take them.
   - 115 rows: 58 all-words, 51 all-numeric, 6 mixed.
   - 24 entries, 12 `function` and 12 `rule`, none `content`.
   - 5 `content` entries across all section-index files against 92 `rule` and
     56 `function`.
   - **Read the 58 before naming any.** A row that looks self-describing and is
     not is the one that will produce a confident wrong name.

3. ASK BEFORE WRITING.
   - The maintainer guides this and expects a question round first.
   - **The schema question first**: can an entry carry both what reads a row and
     what the row is? Show the two shapes against row 0, which has both -- read
     by `performETCaction`, and the World 1 monster list.
   - **Bring ten proposed content names as a table**, with the row's first few
     values beside each, including at least two you are unsure of. A name that
     cannot be judged against the row's own contents is not evidence.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/identification.md`, with reasoning.
   - Rows nothing can name -> `reports/questions-for-the-developer.md`, **with
     their contents shown**, so the developer can answer without opening a file.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-69-<short-slug> ../wt-69 HEAD
         cd ../wt-69
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - `../wt-63` is someone else's tree. Leave it alone.

6. EXECUTE, to the standards you read in step 1.
   - **A row nothing can name stays unnamed.** Reporting 51 unnamed honestly is
     the pass condition, not the failure condition.
   - **Never make anything read this section by index.** Pattern, always.
   - Every content name carries a `note` saying how it was reached.
   - Do not delete an existing entry without the rule for doing so written down
     once, and applied to all 24 rather than case by case.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **All 115 rows have a verdict.** Paste the split: content-named,
     reader-named, unreachable.
   - **The unreachable ones are in the developer list with their contents.**
   - **`content` usage across all section indexes, before and after.**
   - **A test proves nothing new reads `RANDOlist` by index**, and
     `stated_version.py` still finds the banner on every capture that has one.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.
   - If the other ragged sections have the same unused-`content` shape, that is
     a residue brief under step 7 of the template -- unnumbered, with its
     numbers -- not scope you take on here.

9. FINISH: write `.claude/changes/A69-<slug>.md`, then commit and stop.
   - `bump: minor`. **`format:` measured** -- names reaching an exported artefact
     change it; names reaching only the overrides do not. **`renderer:`
     measured**: a section-index name can reach a rendered rule.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **List the rows you could not name and what
you tried** -- with 51 numeric rows, that list is most of the honest answer.
```
