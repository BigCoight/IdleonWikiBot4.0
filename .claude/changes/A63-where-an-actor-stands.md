---
task: A63
bump: minor
format: true
renderer: false
---
- **The placement rule holds on four towns it had never seen.** Of 34 actors a
  template search finds across seven screenshots, one town per world, **31 land
  within 2 pixels and 24 within 1** -- with the camera measured off the painted
  ground and nothing else fitted at all. Scored the way the last round scored it,
  one constant per shot removed, the shipped rule is 2.4 px mean against 7.3 for
  the next candidate and 27.5 for the bare corner.
- **The three that miss are the two things a map picture must not follow, and
  both are named.** `GrasslandaTown`'s anvil is one of two animations its `init`
  offers, so the screenshot shows the other; `wLavaaTown`'s three volcanoes are
  stopped on a frame by a handler that is not `init`, and that frame's plume is
  the same shape 25 pixels higher, matching at a score of 0.0.
- **The per-layer offset does not exist, and the residual that suggested one was
  never between layers.** `Scenery`, `Scenery2` and `Scenery3` are actor types:
  122 of the 125 actors across the seven towns are on layer 4 and the other 3 are
  NPCs on layer 5. The old `(19, -19)` against `(29.5, 29.5)` was two types on one
  layer, and under the shipped rule the absolute residual is a pixel, leaving
  nothing for a 19-to-29 pixel term to explain.
- **A map's `init` makes 25 different calls on an actor its file placed, not 10**
  -- 1,496 of them across 161 map behaviours on 1.21. Twelve are now read; the
  other thirteen say nothing a still picture can show.
- **The 10 tints a map applies are drawn.** Every filter an `init` applies is
  `setFilter([createHueFilter(<degrees>)])`, so the actor's colours are turned by
  that many degrees and the page says so. A filter of any other kind is refused
  rather than recorded as a rotation of nothing.
- **`setZIndex` is honoured for the 3 actors it can be, and written down for the
  5 it cannot.** No call in the game gives a number: nine are
  `<some actor>.getZIndex() + 1`, three naming an actor of the same map -- an
  order this can keep -- and five naming the player, who is not on the map.
- **One actor that was missing from its map is drawn.** An `init` that hides an
  actor and shows it again, both unconditionally, is now read in the order the
  calls are made. That moves the actors a map takes out from 55 to 54.
- **The changelog gains a fifth comparison: the maps.** Each changed map is named
  with what moved on it and drawn twice, once out of each capture, with a third
  pane marking every pixel that differs. A patch that changed no map prints
  `No map changed between these two builds.` Measured on 1.20d against 1.21:
  **1 of 161 maps changed**, `uAquaaTown` gaining `NPCs 18`, 7,050 pixels. It
  reads the merged export rather than an artefact of its own, because a capture
  keeps that and not the sections. `--no-map-pictures` keeps the words and skips
  the drawing.
- **The parallax sky is drawn once instead of repeated, because it never repeats
  in the game.** `StaticBG` slides its picture by 240 across a map's whole width
  and 135 down its whole height, and those are exactly the slack of a 1200 by
  675 picture over a 960 by 540 view -- so it covers every camera position and
  shows two copies at none. Repeating it put the picture's first column where
  the game puts its 147th at x 1200 on `uAquaaTown`. Measured against the
  screenshots, the horizontal term lands within a tenth of a pixel on the three
  towns whose search fits. A picture of a whole map now says which camera it is
  drawn for -- the middle one -- since what is behind a given spot depends on
  where the player stands.
- The Clown that `GrasslandaTown` places and nothing removes is now a written
  question for the developer: `zDesertaTown` places the same picture, says no
  more about it, and a screenshot shows that one.

`format` is measured: exporting 1.21's `MapLayoutRepo` with this code against the
stored one gains `actors.tintedFromCode` and `actors.besideFromCode` on every
actor row and loses nothing, across the same 161 rows.

`renderer` is measured the other way: the deciphering path imports 35 modules of
the package and **none of them is one this task changed**, so no rule's text can
differ.

The vertical half of that sky handler is **not** confirmed: the two towns that
could test it are each 9 pixels out, additively, and neither the attachment
offset, nor `_YinitialBG`, nor the title bar, nor the camera accounts for it.
The game's own arithmetic is what ships and the 9 is written down in
`.claude/tasks/the-sky-sits-nine-pixels-high-on-a-tall-map.md` rather than
folded in as a constant. Two screenshots of one tall town at different heights
would settle it.

Two tests fail in this branch and fail identically on `main` at `38d5bbb` --
`test_residue.py::TestTheRealCorpus::test_a_named_engine_class_is_no_longer_a_leaked_namespace`
and `test_a_leaked_namespace_would_come_from_a_function_nobody_has_read`. They are
about the logic corpus and nothing here touches it; they belong to whichever task
last widened it.
