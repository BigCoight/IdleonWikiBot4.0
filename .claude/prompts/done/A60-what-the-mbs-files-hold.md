# Dispatch prompt - Task A60

| | |
| --- | --- |
| **Task** | 60 - What the .mbs files hold |
| **Brief** | [`.claude/tasks/A60-what-the-mbs-files-hold.md`](../../tasks/done/A60-what-the-mbs-files-hold.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. **Safe alongside Task A57** -- disjoint source trees; see below. |

**Why this model.** Phase 1 is binary reverse engineering with a standard of
proof to meet, and the failure mode is a plausible reconstruction. A scene that
renders and looks about right, built partly from guesses, is worse than one with
holes in it -- because it will be believed. `extract/scenes.py` sets the bar the
project already holds this kind of work to: the pool parse ended exactly on the
offset the header named, the trailing table matched one for one, and every scene
file agreed with the table 159 times out of 159. **That check overturned a first
reading that looked right.** Phase 3 is the same discipline against a file whose
directory layout is not yet known.

**Why L.** Three phases, 161 files to decode, an art pipeline to extend and a
308 KB binary whose structure two obvious guesses did not fit.

**Why now.** The maintainer asked, and the scoping already got far enough that
the expensive uncertainty is gone: the container is known, the actor record is
49 bytes, and the actor-to-sprite link resolves through a table this repository
already reads.

**Parallel safety.** Task A57 is `core/app/`, `templates/`, `core/diff/data.py`
and `docs/`; the only file it names outside those is `core/store/archive.py`,
read-only. This task is `core/extract/`, `core/sprites/`, `core/store/images.py`
and `overrides/`. **Checked, disjoint.** Both will edit `MASTER_STATE.md` and
`context/state/`, which conflict every time and resolve by keeping both sides --
except the board table, where each worker updates only its own row.

**The traps worth naming at dispatch.**

1. **A rendered scene is persuasive whether or not it is right.** Say what is
   placed from the file and what is not. Decision 22: an actor left out beats an
   actor placed where the bytes did not say.
2. **The measurements in the brief are the scoping pass's, not yours.** The
   49-byte stride, the 121 frames, the 45 containers -- re-take all of them. One
   was found by scanning for `1.0f`, which is a hint and not a specification.
3. **121 sprite frames against 121 NpcRepo rows is corroboration, not the
   claim.** Decision 24 refuses size coincidence. The claim is the resource
   table calling actor type 83 `NPCs`, which owes nothing to the count.
4. **"It contains the word" is not evidence** in phase 3. `behaviors.mbs`
   mentioning `MonsterAlive` names nothing on its own; the file has to associate
   the string with something before it enters the naming pipeline.
5. **Nothing is written into `archive/`.** Everything is decoded out of it.
6. **A negative result is a result.** Task A56 shipped one and it was the right
   call. If `behaviors.mbs`'s directory does not yield, write up what was tried
   and what the bytes did.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 60 - What the .mbs files hold
BRIEF: .claude/tasks/A60-what-the-mbs-files-hold.md

Three phases. 1 and 3 are reverse engineering; 2 is an art pipeline that already
exists and does not cover NPCs. Do 2 whenever it suits -- it does not depend on
the others.

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/identification.md -- decisions 22 and 24, which
     govern every claim this task makes.
   - core/extract/scenes.py -- the container format, AND its docstring's account
     of how the reading was proved. That is the standard you are held to.
   - core/extract/resources.py -- the resource table, the Kind enum, and the
     sprite id it already records for an actor type.
   - core/extract/pak.py -- reading one packed asset out of default.pak.
   - core/sprites/ -- how monsters are cut, named and written.
   - core/store/images.py -- how the exported image tree is laid out.
   - reports/save-spans.md and .claude/context/state/ -- what Task A56 could not
     reach, so phase 3 knows what would be worth finding.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. **Every number in the brief is the scoping pass's. Re-take
   them.** The 49-byte stride was found by scanning for 0x3F800000, which is a
   hint, not a specification -- derive the record layout from the header and the
   directory the way scenes.py does, and say whether the two agree.
   - Decompress from the archive, never from a live install, and never into the
     repository:
         archive/bundles/84cff975ded2.js.gz  +  archive/paks/84cff975ded2.pak
   - Confirm: 161 scene files, the container header on all three kinds, actor
     type 53 -> "Scenery"/sprite 54 and 83 -> "NPCs"/sprite 84, 121 sprite-84
     frames against 121 NpcRepo rows, 45 of 250 save containers named in
     behaviors.mbs.
   - **Check a second scene before generalising from scene-3.**

3. ASK BEFORE WRITING CODE -- once per phase.
   - Phase 1: what a decoded scene should be -- a JSON artefact, a rendered
     picture, or both -- and where it lives. **Bring one scene rendered**, with
     what is placed from the file and what is not, marked.
   - Phase 2: whether NPC art belongs beside `images` (one picture each) or
     beside `sprites` (an animation each). Measure which it is before asking.
   - Phase 3: what you found in the directory, and whether it associates a
     string with anything. Bring the bytes, not a summary of them.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/identification.md` for anything
     about evidence, `archive.md` for anything about what is decoded from a
     capture, with the reasoning.
   - **A format is a decision.** Write the layout down the way scenes.py does --
     a table a stranger could implement from -- including what you could not
     account for.
   - What the data cannot settle -> `reports/questions-for-the-developer.md`.
   - **Task A57 may be running.** Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-60-<short-slug> ../wt-60 HEAD
         cd ../wt-60
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.

6. EXECUTE, to the standards you read in step 1.
   - **Nothing is placed that the file did not state.** A scene with holes is a
     pass; a scene completed by inference is a fail, and it is a fail that looks
     like a success.
   - **Nothing is written into `archive/`.**
   - Anything phase 3 yields for a save slot arrives as `proposed`, with its
     route recorded. Nothing is confirmed by machine.
   - **A commit per phase**, reviewable on its own.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **All 161 scenes decode**, or the ones that do not are listed with what
     stopped them. Paste actor counts, and how many resolve to a sprite.
   - **One scene rendered**, with a sentence saying what is placed from the file
     and what is guessed -- or that nothing is.
   - **The unknowns are listed**: which frame an instance shows, layer depth
     order, the 64-byte region records, the unaccounted byte. Answered with
     evidence, or still open and said so.
   - **NPC art exists in the export**, and the 7 absent frames of 128 are named
     with what their absence implies about the mapping.
   - **behaviors.mbs**: the directory walked, or the attempt written up with what
     was tried and what the bytes did.
   - The test count has not fallen, and a format reader has a test per field it
     claims.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A60-<slug>.md`, then commit and stop.
   - Declare `bump:` yourself. **`format:`** is true if a new exported artefact
     appears; **`renderer:`** is measured, not judged.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **List every field you could not account
for** -- in a format reader that list is the honest half of the deliverable.
```
