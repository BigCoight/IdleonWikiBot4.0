# Dispatch prompt - Task A70

| | |
| --- | --- |
| **Task** | 70 - The wiki's own prose comes first |
| **Brief** | [`.claude/tasks/A70-the-wikis-own-prose-comes-first.md`](../../tasks/done/A70-the-wikis-own-prose-comes-first.md) |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. Disjoint from `../wt-63`. **Reads the live wiki; never writes to it.** |

**Why this model.** The fetching is easy. What is not easy is that this task
decides which of two versions of somebody's writing survives, and the failure is
silent: take the stale one and the wiki loses edits nobody will notice are gone.
The absent/empty distinction and the first-character bug are both cases where a
scrape looks like it worked and did not.

**Why M.** One client that already exists, a few thousand pages, and a
comparison.

**Why now.** 66's uploader is built and its prose is a snapshot of a snapshot --
scraped once into 3.0's cache by a bot that has not run in a long time. Every day
that stands, the gap between what we would upload and what the wiki says gets
wider.

**The traps worth naming at dispatch.**

1. **This task never edits the wiki.** `client.py` can log in and edit; that path
   is 66's and the maintainer's. Reading needs no account, so nothing here
   authenticates at all.
2. **Do not drive it with a browser.** The API is what the client speaks, and a
   browser session against these pages has already taken an application down
   once in this project's history. One request at a time, and cache what you get.
3. **The wiki's copy is the right one.** Ours is older by construction. A
   difference is not a conflict to adjudicate -- it is an edit to take.
4. **Absent and empty are different answers**, and `prose.py` says so in its
   docstring. A scrape that flattens them claims every unwritten note was
   checked.
5. **The last scrape ate first characters.** `str.strip("$$NEWLINE$$")` treats
   its argument as a set of characters, so anything starting with `$`, `N`, `E`,
   `W`, `L` or `I` was truncated -- 37 repairs. Check the first character of
   every value you write.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 70 - The wiki's own prose comes first
BRIEF: .claude/tasks/A70-the-wikis-own-prose-comes-first.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/foundations.md -- 66's decisions on the wiki
     export, which this does not reopen.
   - core/wiki/client.py -- the API client, and why reading needs no account.
   - core/wiki/prose.py -- the absent/empty rule, in its own words.
   - core/wiki/export.py and core/wiki/npc.py -- how a page is assembled and
     where the prose is spliced in.
   - The header of overrides/tables/wiki_pages.toml -- the shape, and the
     str.strip story that cost 37 repairs.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the brief is the architect's; re-take them.
   - What we hold: npc 85, item 747, set 686, and nothing for enemies.
   - 3.0's cache for comparison: EnemyNoteRepo 37, ItemNoteRepo 748,
     NpcNoteRepo 76, under ../IdleonWikiBot3.0-master/exported/repo/.
   - **Read ten live pages before building anything**, across npc, item and
     enemy, and say for each whether the wiki's prose matches ours. That tells
     you how stale the cache is, which is the number this task exists for.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **Bring the staleness, measured**: of the ten, how many differ and how.
     A diff of one npc's prose, ours beside the wiki's, is worth more than a
     description of the approach.
   - Ask where the pulled prose lives -- more sections in wiki_pages.toml, or a
     separate file -- and say which you would choose.
   - Ask what a page we generate that does not exist on the wiki should do.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with reasoning.
   - The staleness figures -> `.claude/context/state/`.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-70-<short-slug> ../wt-70 HEAD
         cd ../wt-70
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - `../wt-63` is someone else's tree. Leave it alone.

6. EXECUTE, to the standards you read in step 1.
   - **Read only. Nothing authenticates and nothing edits.**
   - **One request at a time, cached**, so a second run is cheap and a failure
     halfway does not start over. Do not use a browser.
   - **The wiki's prose replaces ours where they differ**, and every difference
     is reported rather than quietly taken.
   - **Absent and empty stay different.**
   - **Check the first character of every value you write.**
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **Pages read, pages that do not exist yet.** Both counts.
   - **Differences by kind**, with a sample of the largest.
   - **Enemy prose carried** -- how many rows, against 3.0's 37.
   - **A test that absent and empty still render differently.**
   - **A test that the write path is never reached.**
   - **How you checked that no value lost its first character.**
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A70-<slug>.md`, then commit and stop.
   - `bump: minor`. **`format:` measured** -- if the wikitext export's content
     changes, say so; the exported *shape* probably does not.
     **`renderer: false`.**
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.** The architect pushes; the maintainer
     decides when anything reaches the wiki.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **Say how stale the cache turned out to be**
-- that number is the reason this task exists and nobody has it yet.
```
