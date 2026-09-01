---
task: 63
bump: minor
format: true
renderer: false
---
- Map pictures place actors correctly. An actor's point is **the centre of its
  sprite's default frame**, whatever animation is shown hangs from that point by
  its own origin, and growth is about the shown frame's centre:
  `x + w0/2 - originX - (grow - 1) * width / 2`. Measured against five
  screenshots of three towns it is 0.5 pixels out in x and 1.0 in y, worst case
  3.5, over thirteen actors.
- A map's `init` is read for ten calls instead of one: 265 actors are moved, 63
  grown, 46 stopped on a chosen frame, 351 sent to the back of their layer, 4
  taken out of the picture. Draw order follows the order the calls are made in.
- An **actor type resizes its own instances**, which no map mentions. Every NPC
  doubles itself, so all 121 of them were drawn at half size; `Scenery3` doubles
  only the pictures it names, `Event_cardo` among them.
- A map **creates actors its file never placed** -- 2 portals are placed across
  all 161 map files and hundreds are made as the map loads. 376 that state a
  literal position are drawn, and each carries the settings pushed for it, so a
  portal faces the way the map that made it asked: **22 of 40 are flipped**.
- A map's **sky is hung on its `StaticBG`** exactly as the ground is hung on
  `Backgrounds` -- both sprites are two pixels square. 157 of 161 maps get one.
  Backgrounds are tiles and are repeated: `ySnowaTown` is 1312 by 896 and its
  declared background is 600 by 540.
- `_maps.json` and `MapLayoutRepo` carry all of it, each field named for its
  source, so a patch that moves furniture in `init` reaches the changelog. The
  file's own `x` and `y` are kept as the file's beside them.
- New `core.tools.scenes.map_diff` draws every map whose row changed, once out
  of each build's own capture, with a third pane marking every pixel that moved.
  1.20a against 1.20d: **2 of 161 maps changed**, `GrasslandaTown` by 11,652
  pixels.

The placement rule was got wrong twice before it was got right, and both wrong
answers looked convincing.

The first came from scoring rules against absolute positions, which ranked the
right rule second-to-last: the camera offset is itself measured, so its error
lands on every actor in a shot equally and inflates every candidate by the same
amount. The second was believing the constant that removal had swept aside was
camera error. It was not -- the terrain aligns 1:1, so actors sitting 60 pixels
high are 60 pixels high.

What settled it was the engine rather than the screenshots. `createActor` shifts
a scaled actor by `(origin - centre) * (scale - 1)` and `setOriginPoint` defines
that offset as `origin - centre`. Applying it left a residual **constant per
sprite**, which is the centre of each sprite's default frame. Sprites 54 and 359
have their default animation's origin exactly at its centre, so they could not
tell the two readings apart and the wrong one was chosen; the NPCs settled it,
because sprite 84's default `TP_Pete` has its origin at the foot, 16.5 below the
centre, and every NPC was drawn that far into the ground until this used the
centre.

**Two guards on a self-growth are opposites and telling them apart is what makes
either usable.** `"Secretkeeper" != this._NPCname` holds for every NPC but one
and is the type speaking; `1 == this._FlipPortal` holds only where a map says
so. Reading the second as the type's own turned every portal in the game back to
front. A guard that asks an instance's own value to *equal* something is refused
now, and the value that settles it rides along with the creation instead.

**A test always runs, so a call inside one is not conditional.** The minifier
packs whole runs of statements into an `if` condition -- `GrasslandaTown` makes
its three portals inside one 387 expressions long -- and treating the whole `if`
as a guard left every map without a way out of it. Which child the walk came up
through decides it: the condition of an `if` or a ternary and the left of an
`&&` always run.

A conditional call is kept as a candidate and not applied. **51 of the 55 actors
some `init` hides or recycles are hidden inside a branch**, and obeying them all
emptied maps of furniture a screenshot plainly shows.

`growTo` sets a scale and does not multiply one, so the three sources are a
precedence and not a product: two actors are grown by both their type and their
map, and multiplying drew them at four times size.

`format` was measured by comparing `_maps.json`'s keys before and after: eleven
were added -- `movedToFromCode`, `grownFromCode`, `frameFromCode`,
`orderFromCode`, `removedFromCode`, `maybeRemovedFromCode`,
`backgroundFromCode`, and `createdFromCode` with its four. `renderer` was
measured on `_rules.json`, which is byte-identical.

Still unexplained and deliberately not invented: `NPCs 19` on `GrasslandaTown`
is drawn here and absent from a screenshot, set up unconditionally and removed
by nothing that names it. 40 of the 303 portal creations in the bundle state a
literal position and the rest are not drawn. All 13 `setZIndex` calls take a
value the game works out as it runs.
