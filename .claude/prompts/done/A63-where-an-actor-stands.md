# Dispatch prompt - Task A63

| | |
| --- | --- |
| **Task** | 63 - Where an actor stands |
| **Brief** | [`.claude/tasks/A63-where-an-actor-stands.md`](../../tasks/done/A63-where-an-actor-stands.md) |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | Ready. Branch `task-63-where-an-actor-stands` and `../wt-63` already exist. |

**Why this model.** The output is a picture, and a picture is persuasive whether
or not it is right. Every failure here looks like a rendering bug and is a
reading bug, and the last round of this task produced a rule that made the
picture *look* better while ranking worst of seven -- because the actors it
improved were the ones the code moves anyway. Telling those apart needs somebody
who will re-measure rather than look.

**Why M.** The rule is already found and the call list is already enumerated;
this is reading nine more calls with a walk that exists, threading them onto
`Actor`, and one arithmetic correction. The comparison against the screenshots
is what fills the session.

**Why now.** The maintainer supplied the screenshots and wants the render to
match them. The placement correction is a three-line edit sitting behind a
measurement that is finished.

**The traps worth naming at dispatch.**

1. **Absolute position is the wrong thing to fit.** The camera offset is measured,
   not known, and its error lands on every actor in a shot equally. Fitting rules
   to absolute positions ranked the correct rule *second-to-last*; removing one
   constant per shot and layer ranked it first at 0.7px against 6.6. Any new rule
   must be scored the same way or the answer inverts.
2. **A template match always returns its best offset, however bad.** An actor
   half behind another scores 60 and lands anywhere. Threshold it, and say how
   many passed -- a verdict resting on thirteen actors should say thirteen.
3. **Search every frame and both facings.** A first attempt searched frame 0
   facing right at declared size and matched nothing, including actors plainly in
   the picture. The game shows whichever frame the animation is on and faces the
   actor whichever way it is going.
4. **`init` only.** 309 `setY` calls exist and 277 are in `init`; the other 32
   run while the game is played and are animation, not layout. A picture that
   honours those is drawing a moment, not a map.
5. **A negative `growTo` is a flip.** One `(-2, 2)` and one `(-1, 1)`. Taking the
   absolute value silently mirrors two actors the wrong way.
6. **The level signs are not a bug.** They are painted into the terrain and
   covered by an actor. If they still show after this, the actor that covers them
   is missing or behind -- do not add a rule that hides them.
7. **The per-layer residual is not yours to fudge.** Find it or write it down.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 63 - Where an actor stands
BRIEF: .claude/tasks/A63-where-an-actor-stands.md

The map file says what exists. The map's init says how it looks. We read one
call of the ten and place what we do read with the wrong arithmetic.

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/foundations.md -- decisions 22, 24, 90.
   - core/tools/scenes/map_picture.py -- the renderer, AND its docstring,
     which states the origin rule this task corrects.
   - core/extract/scene_code.py -- how a call is attributed to a scene.
   - core/extract/maps.py -- Actor, and why code-sourced fields are kept
     apart from file-sourced ones.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. **Every number in the brief is a scoping pass's. Re-take
   them.**
   - 1,495 calls on a literal getActor(n); the per-call table.
   - The rule fit, scored with one constant removed per shot and layer, not
     against absolute position.
   - 13 actors matched at error <= 25. Say the number you get.

3. ASK BEFORE WRITING CODE.
   - Whether sendToBack and setZIndex can be honoured against the file's own
     layer ordering, or only one of them can.
   - What to do with setFilter's 13 tints.
   - Bring the per-layer residual and say what you think it is.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/archive.md`, with the reasoning.
   - What the data cannot settle -> `reports/questions-for-the-developer.md`,
     named with its section. `NPCs 19` belongs there.

5. THE WORKTREE ALREADY EXISTS (decision 190):
         ../wt-63, branch task-63-where-an-actor-stands
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - `../wt-64` and `../wt-65` are other people's trees. Leave them alone.

6. EXECUTE, to the standards you read in step 1.
   - init only. Calls outside it are animation, not layout.
   - A negative growTo is a flip.
   - Nothing is written into `archive/`.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - The five screenshots against the render, before and after, per-actor
     error in pixels, and how many actors land within a few.
   - Look at the pictures. The measurement says where things are; only the
     picture says whether the map reads as the place.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only.

9. FINISH: write `.claude/changes/A63-<slug>.md`, then commit and stop.
   - Declare `bump:` yourself. **`renderer:`** will be true; measure it anyway.
     **`format:`** is measured, not judged.
   - **Never edit `RELEASES.md`.**
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **Say what the per-layer residual turned
out to be** -- if it is still unexplained, say that; that answer is the
deliverable.
```
