---
task: 102
bump: patch
format: false
renderer: false
---
- Every animation is now written at **two pixels to one**, nearest-neighbour,
  which is the scale the wiki has held them at since 2024 and the bot has never
  written. 718 GIFs on 1.21, 7,845 frames, **every 2x2 block one solid colour**
  and every animation exactly twice its previous size on both axes.
- The NPC animations are written at the same scale as the monsters. They are cut
  by their own code and would otherwise have been the one folder in `images/`
  still at one.
- Frame counts, durations and byte-reproducibility are unmoved: 718 of 718
  identical across two runs, and no animation gained or lost a frame.

**The 2x was never a resize, which is why no script had one.** Measured over the
2024 files on the wiki: every `Idle` and `Walking` frame is solid in 2x2 blocks
and **every `Death` frame is not** -- their fade dissolves a single pixel at a
time, which happens only where the art was already at two when the fade was
composited over it. Nothing shipping can be read at that scale (0 of 18,454
assets on 1.21, and 0 on each of the other 51 builds held), so nearest-neighbour
doubling is the only route and that fade cannot be reproduced. Ours dissolves in
blocks, and `animate.upscaled` says so.

**The sizes do not match those files and are not meant to.** The 2024 script took
one bounding box over a whole sheet and cropped width only per animation; ours
crops both axes per animation and pads by a pixel. Twice our Candalight idle is
88x96 against the wiki's 84x108. "Exactly twice what the bot wrote yesterday" is
the check that can hold.

`format` measured: the same capture exported both sides, **797 JSON and
TypeScript files, all byte-identical, 0 key sets moved**. `renderer` measured:
1.21 deciphered both sides, **1,498 of 1,499 rules identical as text**. The one
that differs -- `DungAction` -- differs from itself on two runs of *unchanged*
code and is stable under `PYTHONHASHSEED=0`, so it is not this change; it is
written up in `.claude/tasks/a-rule-that-is-not-the-same-twice.md`.
