---
task: 18
bump: patch
format: false
---
- **The walking animation was starting one frame early, on every sheet.**
  `movingFrame` is the *last* frame of the idle and `deathFrame` is the *first*
  frame of the death; the split read both as starts, so the walk took a frame
  belonging to the idle.
- **89 monsters had no walking animation at all** because of it. `movingFrame`
  is 0 for them, which left the idle empty, and the code covered that by writing
  the walk out under the idle's name. 1.20a now writes **629** animations rather
  than 610, and a monster like `Chromatium Frog` has all three.
- **The death fade did not fade.** A GIF has one bit of transparency and the
  writer keeps any pixel whose alpha is not exactly zero, so lowering the alpha
  did nothing: five of the six fade frames were identical to the frame before
  them and the sixth was a hard cut. It dissolves now -- an ordered dither takes
  pixels away instead, spread evenly over the sprite and the same every run.

The `format` flag was measured, not judged: this touches only the animations,
and the exported JSON is byte-identical to `3733291`'s -- 0 keys added, 0
removed across all 352 files.

Both were measured rather than argued. `Rat Death.gif` had **693 opaque pixels
in every frame** of its fade; it now reads 693, 564, 470, 349, 218, 125, 0.
Neither fault could be seen in a count: the export reported six fade frames and
wrote six, they just all looked the same, and the walk had the right number of
frames -- the wrong ones.
