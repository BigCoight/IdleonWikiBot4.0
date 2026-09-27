# Dispatch prompt - Task A79

| | |
| --- | --- |
| **Task** | 79 - The changelog reads like a debug dump |
| **Brief** | [`.claude/tasks/A79-the-changelog-reads-like-a-debug-dump.md`](../../tasks/done/A79-the-changelog-reads-like-a-debug-dump.md) |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. |

**Why this model.** The mechanism is built; what is not built is the rule for
using it, and the failure mode of getting that rule wrong is a changelog that
quietly stops reporting a real change. That is the judgement the task is for.

**Why M.** Two small code changes and a proposal the maintainer has to be able
to read and overrule.

**Why now.** The maintainer looked at a rendered page and called it disgusting.
The page is the specification.

**The traps worth naming at dispatch.**

1. **Never open the wiki in a browser.** It has taken this application down
   twice. Read the sandbox page through `api.php` with
   `action=query&prop=revisions&rvslots=main` and the client's own user agent;
   plain `action=raw` returns 403.
2. **Hiding must not reach the export.** The maintainer said so directly. It is
   already true structurally -- `core/export/` imports nothing from `core.diff`
   -- so your job is to prove it with a test, not to arrange it.
3. **Task A80 has landed since the brief was written.** No source quotes the
   engine any more and `Drop: w7b9` reads `Drop: Ancientfish`. The sample page in
   the brief is pre-80: **re-render before believing it.** `reference` is still
   not yours to hide -- the 696 sources that stay nameless are admitted gaps, and
   hiding one is decision 22 undone quietly.
4. **"It changed a lot" is not a reason to hide.** 1,528 rows of `Slab order`
   already collapse into one sentence that says what it collapsed. That is the
   good behaviour, not the bad one.
5. **Task A76 removed the elision on purpose.** Do not bring a limit back to fix
   the long parent row. Remove the parent row's *value*; its children already
   carry it.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 79 - The changelog reads like a debug dump
BRIEF: .claude/tasks/A79-the-changelog-reads-like-a-debug-dump.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - core/diff/presentation.py:1-31 -- all three Meta keys, in their own words,
     including why a hidden field is counted rather than dropped.
   - core/diff/changelog.py:430-521 -- _value_lines, _one_sided, _fields_of.
     This is where the parent and its children are both produced.
   - core/wiki/changes.py:136 -- the renderer that draws both.
   - overrides/layout/changelog_pages.toml -- the house style for a file of
     declared exceptions, each with its reason. Yours should read like it.
   - models/item/source.py -- what `origin` and `runtime` are for.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the brief is the architect's; re-take them.
   - **Fetch User:BigCoight/sandbox through api.php. Never a browser.**
   - **Render one ItemRepo changelog page yourself before changing anything**
     and keep it. It is the before half of the only proof that matters.
   - How many models declare `Meta.hide` today, and which fields would go in it.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **The hide list, as a proposal with a reason on every entry.** The
     maintainer decides what is hidden.
   - **The parent-row fix, shown as a rendered before-and-after** of the same
     page, not described.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with reasoning.
   - Another worker live? Report decisions, do not number them.
   - `../wt-70` is someone else's tree. Leave it alone.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-79-<short-slug> ../wt-79 HEAD
         cd ../wt-79
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - **A worktree checks out almost no `generated/`**, so a test that
     parametrises over captures collects almost nothing there. Verify against
     the main checkout's data and say how.

6. EXECUTE, to the standards you read in step 1.
   - **Hiding is a changelog concern and must never touch the export.**
   - **Do not hide `reference`.** Task A80 fixed it at the source; what remains
     nameless is admitted, and hiding an admission is worse than showing it.
   - **No limit comes back.** No page carries an ellipsis.
   - **A hidden field stays counted** in all four renderers.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **The rendered ItemRepo page, before and after, both pasted in full.**
   - **A test that the export is byte-identical with fields hidden.**
   - **No row prints a value its own children repeat** -- how you checked.
   - **No ellipsis on any page**, and a collapse line shown intact.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A79-<slug>.md`, then commit and stop.
   - `bump: minor`. **`format:` measured** -- the exported repo JSON should be
     unchanged, which is the point; say so from the comparison rather than
     assuming it. **`renderer: false`.**
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **Lead with the rendered page**, before and
after -- that is what was asked for and everything else is supporting evidence.
```
