---
task: 63
bump: minor
format: false
renderer: false
---
- Map pictures place actors correctly. The rule is `x + origin0X - originX -
  (grow - 1) * width / 2`: an actor's point is its stated position plus the
  origin of its sprite's **default** animation, whatever animation is shown
  hangs from that point by its own origin, and growth is about the shown
  frame's centre. Measured against five screenshots of three towns it is 0.5
  pixels out in x and 1.0 in y, worst case 3.5, over thirteen actors.
- A map's `init` is read for ten calls instead of one. 265 actors are moved by
  `setX`/`setY`, 63 grown by `growTo`, 46 stopped on a frame by
  `setCurrentFrame`, 351 sent to the back of their layer, 4 hidden or recycled
  outright. Every one of them is a statement the map file does not make, and a
  picture built from the file alone got all of them wrong.
- Draw order follows the order `init` makes its calls in, because each
  `sendToBack` puts that actor behind everything at the moment it runs. No map
  sends exactly one actor back and 148 of the 157 that send any send two, so
  keeping only a flag would have settled none of them.
- The maps page now says what a map's own code did to each actor, and names the
  actors it takes out of the picture rather than letting them go missing.

The placement rule was got wrong twice before it was got right, and both wrong
answers looked convincing.

The first came from scoring rules against absolute positions, which ranked the
right rule second-to-last. The camera offset is itself measured, so its error
lands on every actor in a shot equally and inflates every candidate by the same
amount; removing one constant per shot and layer inverted the ranking. The
second was believing the constant that removal had swept aside was camera error.
It was not -- the terrain aligns 1:1, so actors sitting 60 pixels high are 60
pixels high.

What settled it was the engine rather than the screenshots. `createActor` shifts
a scaled actor by `(origin - centre) * (scale - 1)` and `setOriginPoint` defines
that offset as `origin - centre`, which gives the growth term outright. Applying
it left a residual that was **constant per sprite** -- (+26.5, +60) for every
actor of sprite 54 across four different camera positions, (+35.8, +25.2) for
sprite 359 -- and those are the origins of those sprites' default animations,
`Sewer` at (26, 58) and `BoxTrap` at (35, 25). An actor is built from its type's
sprite and keeps that animation's origin; the `setAnimation` in `init` changes
the picture without moving the actor. The remaining two pixels in y were the
measurement's own crop, which took the window's title bar as 30 rows where the
canvas starts at 32.

A conditional call is kept as a candidate and not applied. **51 of the 55 actors
some `init` hides or recycles are hidden inside a branch**, and obeying them all
emptied maps of furniture that is plainly there in a screenshot -- the chest on
`GrasslandaTown` among them. Only the 4 unconditional removals are acted on,
which is the same treatment a conditional `setAnimation` already had.

All 13 `setZIndex` calls take a value the game works out as it runs, such as
`getGameAttribute("OriginPixelActor")[0].getZIndex()`. They are refused rather
than guessed at, so draw order within a layer is the file's order plus the
`sendToBack` calls and nothing else.

`format` was measured by comparing `_maps.json`'s keys before and after: the
arrangement reaches the renderer as properties and no exported key changed.
`renderer` was measured on `_rules.json`, which is byte-identical.

Still unexplained and deliberately not fixed: `NPCs 19` on `GrasslandaTown` is
drawn here and absent from the screenshot, set up unconditionally and removed by
nothing that names it.
