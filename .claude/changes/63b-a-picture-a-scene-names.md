---
task: 63
bump: patch
format: true
renderer: false
---
- A map picture draws a created actor as **the picture its scene names for it**,
  not as its sprite's default. A scene writes the name into an attribute just
  before making the actor, so `GrasslandaTown` had a campfire at (188, 71) where
  the game has a small creature. 33 of the 376 created actors are named this
  way; the rest still fall back to the default and are counted apart.
- A portal is drawn **the colour its own behaviour gives it**, which depends on
  which map it stands on and which of that map's portals it is. `GrasslandaTown`
  is map 0, so its portal 0 is orange and its other two are green.
- A map carries `number`, the number the game's own code calls it by. It is
  **not** the scene id -- `GrasslandaTown` is scene 3 and map 0 -- and the
  behaviours that pick a sky or a portal's colour test the second one.

The attribute a scene writes a picture into names the actor made **next and
nothing after it**. The game never clears it and the new actor reads it as it
starts, so carrying it forward paints a smile on the three portals
`GrasslandaTown` makes straight afterwards, which name their own picture from
their own settings.

The portal chain is **evaluated rather than copied out**. Both things it tests
are known here -- the map number from `MapName`, the portal id from the settings
the scene pushes -- so 2,400 pairs settle across seven colours, and a table
written down by hand would rot the next time the game adds a world. It is also
not the outermost ternary in that behaviour: that one asks whether the portal is
still locked, which is a saved value, so the chain taken is the largest whose own
test is about the map.

`format` was measured by comparing `_maps.json`'s keys before and after: `number`
on a map and `animationFromCode` on a created actor. `renderer` was measured on
`_rules.json`, which is byte-identical.

Still unexplained and deliberately not invented: `NPCs 19` on `GrasslandaTown` is
drawn here and absent from a screenshot. Around **41 gates across the maps decide
what a given player sees** -- 24 on account options, 12 on a quest or dialogue,
5 on whether an event is running -- and a picture drawn without answering them
shows what exists rather than what anybody sees. On the maintainer's call that is
to be settled against a real save, with each gated actor and its condition named
on the page; nothing here does it yet.
