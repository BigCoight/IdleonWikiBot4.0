# Dispatch prompt - Task A102

| | |
| --- | --- |
| **Task** | 102 - A sprite is drawn at two pixels to one |
| **Brief** | [`.claude/tasks/A102-a-sprite-is-drawn-at-two-pixels-to-one.md`](../../tasks/done/A102-a-sprite-is-drawn-at-two-pixels-to-one.md) |
| **Model** | **Sonnet** |
| **Effort** | **S** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. |

**Why this model.** The change is a few lines and the acceptance is mechanical
and sharp -- every 2x2 block one solid colour, every dimension exactly doubled.
What needs care is where in the pipeline it goes and not losing task A48's
determinism, and both are named below.

**Why S.** One function, one filter argument, and a test over the written files.

**Why now.** Everything the bot has uploaded is half the size of what the wiki
already holds, so every sprite it writes today has to be replaced later.

**The traps worth naming at dispatch.**

1. **Upscale last, after `_fade` and `_dither`.** The wiki's 2024 files were
   made by doubling a *finished* GIF. Doubling earlier doubles the dither cell
   as well and gives a fade pattern those files do not have.
2. **Nearest-neighbour only.** `Image.NEAREST` -- any interpolating filter
   blurs pixel art, and the 2x2 block check is exactly what catches it.
3. **Task A48's determinism is not to be given back.** 590 animations are
   byte-identical across two runs today, won by finding one unseeded
   `randrange`. Two runs, still identical, is acceptance.
4. **Frame counts and durations must not move.** Task A48 also found Pillow
   drops a frame matching its predecessor *without carrying its duration* --
   16 of 590 animations would silently lose frames. Doubling changes every
   frame's bytes, so re-check that guard rather than assuming it holds.
5. **Nothing is uploaded.** The maintainer replaces the wiki's 1x files
   themselves.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 102 - A sprite is drawn at two pixels to one
BRIEF: .claude/tasks/A102-a-sprite-is-drawn-at-two-pixels-to-one.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - core/sprites/animate.py -- `write`, `framed`, `_fade`, `_dither`,
     `_durations`. `write` is the seam.
   - core/sprites/transparent_gif.py -- the writer task A48 made deterministic,
     and its docstring on why.
   - .claude/tasks/done/A48-* -- what determinism cost to win, and the dropped
     frame Pillow does without saying.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the brief is the architect's; re-take them.
   - **Write the sprites once before changing anything and keep them.** They are
     the before half of every check.
   - The wiki's own files through `api.php` -- `prop=imageinfo`, `iiprop=size`.
     Never a browser; walking that wiki has taken this application down twice.
   - The reference at `D:/Projects/GIT/IdleonSprite/output/`, 772 GIFs at 1x. A
     doubled copy of one should match the wiki's.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **Where the doubling goes**, shown as a diff, with the fade and the dither
     still at native scale.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWER.
   - Decision -> `.claude/context/decisions/foundations.md`, with the reasoning,
     including that the 2x was a manual step from 2024 and is now the bot's.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-102-<short-slug> ../wt-102 HEAD
         cd ../wt-102
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - **Write only inside your own worktree.**
   - **A worktree checks out almost no `generated/`**, and this needs a pak.
     Verify against the main checkout and say how.

6. EXECUTE, to the standards you read in step 1.
   - **Nearest-neighbour, and the doubling happens last.**
   - **Nothing is uploaded.**
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **Every 2x2 block of every written frame is one solid colour** -- all of
     them, not a sample, and say how many frames you checked.
   - **Every animation exactly twice its previous size**, both axes.
   - **Crystal Candalight Idle at 84 x 108**, matching the wiki, and four more.
   - **Two runs, identical files.** Say how many.
   - **Frame counts and durations unchanged** against the copy from step 2.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A102-<slug>.md`, then commit and stop.
   - `bump: patch`. **`format: false`** -- sprites are not the exported data
     shape; say so from the comparison. **`renderer: false`.**
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**
   - **Residue goes in `.claude/tasks/<slug>.md` with no number**, and you say so
     in your report. The architect numbers it at merge.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **Say how many sprites the maintainer now
has to replace on the wiki** -- they are doing that by hand and want the number.
```
