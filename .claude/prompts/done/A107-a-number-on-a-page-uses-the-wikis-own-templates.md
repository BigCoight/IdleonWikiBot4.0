# Dispatch prompt - Task A107

| | |
| --- | --- |
| **Task** | 107 - A number on a page uses the wiki's own templates |
| **Brief** | [`.claude/tasks/A107-a-number-on-a-page-uses-the-wikis-own-templates.md`](../../tasks/done/A107-a-number-on-a-page-uses-the-wikis-own-templates.md) |
| **Model** | **Sonnet** |
| **Effort** | **S** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. |

**Why this model.** The change is one renderer and one condition. The judgement
is where the threshold falls, and the brief names it with the measurements
behind it.

**Why S.** One function, one guard, and a comparison over the written pages.

**Why now.** The maintainer asked, and a changed monster HP currently prints two
34-digit runs side by side in a table cell.

**The traps worth naming at dispatch.**

1. **Which template a value gets is a property of the field, not the value.**
   A `0.5` meaning half a level sent to `Chancedisplay` publishes as `1 in 2`,
   and a `Chance` sent to `Numdisplay` publishes as `0`. Both are wrong and both
   look fine. The changelog already knows the field name -- it prints it in the
   first column.
2. **Nothing below 1 goes through `Numdisplay`.** It renders `0.001` and
   `0.000000002` as **`0`**, and a drop chance reading `0` says *never drops* --
   the same failure task A79 fixed from the other side. This project already
   wrote it down: `wiki/Template_SpelunkingPOW.wiki` says *"renders 0.68 as 0,
   so anything under 1 must not go through it."*
3. **`Numdisplay` errors on scientific notation; `Chancedisplay` does not.**
   `2e-09` is a Lua error in one and `1 in 500 M` in the other.
4. **The wikitext renderer only.** There are four -- terminal, markdown, the app
   and wikitext -- and `Numdisplay` exists on the wiki alone. The other three
   must come out byte-identical.
5. **1.21 will not show the problem.** It is a quiet patch and nothing on its
   pages runs past four digits. Measure on a pair whose numbers are large.
6. **Never a browser.** Read the template with `action=expandtemplates`; walking
   this wiki has taken the application down twice.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 107 - A big number on a page is Numdisplay
BRIEF: .claude/tasks/A107-a-number-on-a-page-uses-the-wikis-own-templates.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - core/wiki/changes.py -- the wikitext changelog renderer.
   - core/wiki/values.py -- `number`, where task A79 put the positional rule, and
     its docstring for why.
   - wiki/Template_SpelunkingPOW.wiki and wiki/Template_SpelunkingShopStore.wiki
     -- what this project already knows about the template.
   - core/diff/changelog_render.py and core/app/templates/changelog_page.html --
     the renderers that must not move.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the brief is the architect's; re-take them.
   - **Expand both templates yourself** -- `Numdisplay` and `Chancedisplay` --
     on a large integer, on `9999`, on `0.68`, on a positional small number and
     on one in scientific notation. Through `action=expandtemplates`. Never a
     browser.
   - **Every field name the changelog prints**, and what kind of number each
     holds. That list is the deliverable's spine.
   - **Render a changelog for a pair whose numbers are large** and keep it. 1.21
     is quiet; find one that is not.
   - Every number that reaches a page today, and how many are below 1.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **The field list**: which fields are probabilities, which are quantities,
     and which are neither. This is a proposal; the maintainer decides it.
   - **Where the threshold falls** for a quantity, with the rendered result
     either side. `9,999` is better than `9999`; `5` is unchanged.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWER.
   - Decision -> `.claude/context/decisions/foundations.md`, with the reasoning
     and the template's measured behaviour.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-107-<short-slug> ../wt-107 HEAD
         cd ../wt-107
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - **Write only inside your own worktree.**
   - **A worktree checks out almost no `generated/`.** Verify against the main
     checkout and say how.

6. EXECUTE, to the standards you read in step 1.
   - **Nothing below 1, and nothing in scientific notation, goes through it.**
   - **Wikitext only.** The other three renderers do not move.
   - **Nothing is uploaded.**
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **A rendered page before and after**, on a pair with large numbers.
   - **No value below 1 reaching `Numdisplay`, and nothing but a probability
     reaching `Chancedisplay`** -- checked over every number on every page, and
     say how many you checked.
   - **The field list**, with what each field holds.
   - **The other three renderers byte-identical.**
   - **A nested template renders inside a `{{patchnote}}` cell**, shown.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A107-<slug>.md`, then commit and stop.
   - `bump: patch`. **`format: false`, `renderer: false`** -- this changes how a
     wiki page writes a number, not the exported shape or the deciphered logic.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**
   - **Residue goes in `.claude/tasks/<slug>.md` with no number**, and you say so
     in your report. The architect numbers it at merge.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know.
```
