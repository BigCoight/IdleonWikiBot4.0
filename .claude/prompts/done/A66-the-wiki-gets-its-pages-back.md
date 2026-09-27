# Dispatch prompt - Task A66

| | |
| --- | --- |
| **Task** | 66 - The wiki gets its pages back |
| **Brief** | [`.claude/tasks/A66-the-wiki-gets-its-pages-back.md`](../../tasks/done/A66-the-wiki-gets-its-pages-back.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. Safe alongside 61 and 63; **overlaps 65** -- see below. |

**Why this model.** Phase 1 looks mechanical and is not: 2,669 files differ from
ours for two unrelated reasons -- our rendering, and the game having changed
since 3.0's export -- and telling those apart one class at a time is the task.
A worker that reports "close enough" has produced nothing checkable. Phase 3 is
small code with real consequences: it writes to a public wiki other people read.

**Why L.** Eleven repositories, 2,669 reference files, a changelog form, and an
uploader that has no prior art in either tree.

**Why now.** The wiki has had no pages from this project since 3.0, and the
maintainer says the JSON uploader is far enough off that this is the path.

**Overlap with 65.** Both read `../IdleonWikiBot3.0-master` and both are about an
outside consumer, but they touch different outputs: 65 is the TypeScript export
and `core/export/`, this is a new `wikitext` output. **They will both want to say
things about 3.0 in `context/state/`.** Runnable together; say what you found so
the other's measurements are not contradicted silently.

**The traps worth naming at dispatch.**

1. **A difference is not a defect.** 3.0's export is from an older build. Every
   difference is either our rendering or the game moving, and only the first is
   yours to fix. Sorting them is most of phase 1.
2. **MediaWiki silently drops a parameter its template does not know.** An
   invented field looks exactly like success. If 3.0's call does not have it, it
   does not go in.
3. **The uploader must not upload by default.** A dry run is the default and the
   flag is explicit. This writes to a public wiki that other people read, and
   there is no undo worth relying on.
4. **Never edit a page the bot did not write**, and never store or print a
   credential. `core/cli/recover.py` is the house precedent -- it takes a
   username, defaults to an environment variable, and never types a password.
5. **Build it to be replaced.** The maintainer's own framing is that the JSON
   uploader is the destination. Nothing outside the serialiser should learn what
   MediaWiki is.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 66 - The wiki gets its pages back
BRIEF: .claude/tasks/A66-the-wiki-gets-its-pages-back.md

Three phases, in order. 3 does not start until 1 has a number behind it.

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/foundations.md -- how a new output joins the
     export, and decision 102 on the package layout.
   - ../IdleonWikiBot3.0-master/exported/wikitext/ -- the reference output.
     Read several, from more than one repository; NpcRepo and ItemRepo are the
     two shapes.
   - ../IdleonWikiBot3.0-master/definitions/ -- the 31 writeWiki methods that
     made it. You are not porting them; you are matching their output.
   - models/ and repos/ -- what you serialise.
   - core/cli/recover.py -- the house pattern for a credential.
   - core/export/ -- how an export artefact is written today.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST, before writing a serialiser.
   - Confirm the counts: 2,669 entity files across 11 repositories, 72 under
     _changes/ in 8 categories. Confirm we emit all 11.
   - **Take one repository end to end first -- NpcRepo, 96 files.** It is small,
     it has both a template call and repeated sub-blocks, and Task A62 just gave
     it world and location, which are literally two of 3.0's parameters. Get
     those 96 as close as they will go before touching ItemRepo's 2,103.
   - **Establish the vintage difference early.** Pick ten entities and say, for
     each field that differs, whether it is our rendering or the game changing.
     If that is not separable, stop and say so before building on it.

3. ASK BEFORE WRITING CODE -- once per phase.
   - Phase 1: bring NpcRepo's 96 files as a diff against 3.0's, with the
     differences sorted into rendering and vintage. **A page rendered beside
     3.0's page**, not a description of the approach.
   - Phase 2: one changelog page in the GenericFlex form beside the app's
     changelog for the same pair, so the same facts can be seen twice.
   - Phase 3: how a page says the bot wrote it, and what a dry run prints.
     **Do not build the upload path until this is answered.**
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with reasoning.
   - Measurements about 3.0 -> `.claude/context/state/`. **Task A65 also reads
     3.0-master**; if your numbers and its disagree, say so rather than
     overwriting.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-66-<short-slug> ../wt-66 HEAD
         cd ../wt-66
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - `../wt-63`, `../wt-64` and any `../wt-65` are other people's. Leave them.

6. EXECUTE, to the standards you read in step 1.
   - **Match 3.0's output; do not improve it.** A better rendering that the
     wiki's templates do not accept is worse than a faithful one.
   - **No invented template parameters.** MediaWiki drops what it does not know,
     silently, and that reads as success.
   - **The uploader does nothing without an explicit flag**, never edits a page
     the bot did not write, and never stores or prints a credential.
   - Nothing outside the serialiser learns what MediaWiki is.
   - **A commit per phase**, reviewable on its own.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **Of 3.0's 2,669 files: how many byte-identical, how many differ**, and
     every class of difference named with which side is right. A number, not an
     impression.
   - **All 11 repositories emit**, file counts beside 3.0's.
   - **One changelog page** in the GenericFlex form, pasted.
   - **A test proves an upload does not happen without the flag**, and another
     that a page the bot did not write is refused.
   - **No credential in the repository** -- say how you checked.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A66-<slug>.md`, then commit and stop.
   - `bump: minor` -- a new export artefact. **`format:` is true** if the export
     gains a tree, measured not judged. **`renderer: false`** unless you touched
     the logic renderer, which this should not.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.** The architect pushes; **the maintainer
     decides when anything reaches the wiki.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **Say which differences you judged to be the
game changing rather than us** -- that list is the one a reader has to trust.
```
