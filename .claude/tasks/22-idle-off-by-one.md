# Task 22 — The idle animations carry a frame that is not theirs

**Status: ready, small, queueable.** The maintainer reported jitter in the idle
GIFs. Measured against the hand-tuned tool at `D:\Projects\GIT\IdleonSprite`,
whose output has been in use and is the reference: **all 114 comparable idle
animations differ**, in two populations.

| Difference, ours minus reference | Monsters |
| --- | ---: |
| **+1 frame** | **94** |
| ours is 1 frame, reference is 5–10 | **18** |
| other (one −1, one +2) | 2 |

## The cause is one line, and it explains both

`sprites/animate.py`:

```python
walking = max(0, min(moving_frame + 1, total))
```

justified in its own docstring as *"`movingFrame` is the last frame of the idle
animation, so walking starts at the one after it"*, with `deathFrame` treated as
a first frame — an asymmetry attributed to the game.

**The asymmetry is not real.** `MovingFrame` is a **count of idle frames**, the
same kind of number as `DeathFrame`. The `+ 1` puts the first walking frame at
the end of every idle, and a walk frame at the end of a loop is exactly the
jitter that was reported.

**The 18 prove it.** Every one has `MovingFrame == 0`, so `frames[:0 + 1]` is a
single static frame — while the reference has a real 5–10 frame animation. With
the `+ 1` gone, `frames[:0]` is empty, which is precisely what this module's own
docstring says should happen: *"`MovingFrame` is 0 for a monster that does not
stand still … then there is no idle animation and the walk is the whole first
stretch."* **The code never implemented the behaviour its docstring describes.**

So: drop the `+ 1`, and make the empty-idle case do what the docstring says.

## Do not fix it by matching frame counts

Two independent signals agree — the reference tool, and the maintainer's eye —
but neither is proof, and a change tuned until two numbers match is how a second
off-by-one gets introduced. Task 18 already corrected this boundary once, in the
other direction, on a measurement that looked convincing.

**Verify by looking.** Open an idle GIF from each population before and after.
The last frame of a wrong idle is visibly a walk pose; that is the check, and no
count can make it.

Then confirm the counts as corroboration, not as the test.

## Watch for

- **The walk boundary moves with it.** Whatever `walking` becomes is also where
  the walk starts, so re-check the walk animations too — Task 18 fixed *"the walk
  started a frame early"* by moving this same line. Both cannot have been right.
- **`DeathFrame` is untouched.** Nothing here suggests it is wrong; do not
  symmetrise it on principle.
- **The two odd ones out** (one −1, one +2) are not explained by this and may be
  their own thing. Name them and say whether they resolve.
- The reference tool has no entry for many monsters. 114 is what can be compared,
  not the whole set — say what the change does to the other sheets.

## Verification

- The `+ 1` population goes to zero difference against the reference.
- The 18 `MovingFrame == 0` monsters get the documented behaviour, and the
  docstring and the code agree afterwards.
- Idle GIFs from both populations are opened and looked at, before and after.
- Walk animations are re-checked, not assumed.
- Tests, ruff, mypy clean.

## If you need more

`sprites/animate.py`'s module docstring for the frame model;
`context/state/assets.md` for what the sprite work has measured so far.
