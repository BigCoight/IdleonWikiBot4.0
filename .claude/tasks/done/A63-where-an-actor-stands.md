# Task A63 — Where an actor stands

`core/tools/scenes/map_picture.py` draws a map from `scene-<id>.mbs`. Held
against screenshots of the same three towns, it is wrong in two separate ways,
and only one of them is a placement rule.

**Everything below was measured on 1.20d against five screenshots of three
towns. Re-take it; do not trust it.**

## The screenshots, which are now seven towns

Supplied 2026-09-08 and committed at `.claude/screenshots/`, so a worktree has
them. All **960 x 572**, one per world:

| file | scene | id | town |
| --- | --- | ---: | --- |
| `w1-town.png` | `GrasslandaTown` | 0 | Blunder Hills |
| `w2-town.png` | `zDesertaTown` | 50 | YumYum Grotto |
| `w3-town.png` | `ySnowaTown` | 100 | Frostbite Towndra |
| `w4-town.png` | `xSpaceaaTown` | 150 | Outer World Town |
| `w5-town.png` | `wLavaaTown` | 200 | Magma Rivertown |
| `w6-town.png` | `vSpiritaTown` | 250 | Spirit Village |
| `w7-town.png` | `uAquaaTown` | 300 | Shimmerfin Grove |

**The image is not all map.** Each carries the game window's title bar at the
top and the HUD along the bottom -- neither is drawn by the scene, and a
template search that includes them will match against furniture.

**Four of the seven are new**, and the three the original measurement used are
`w1` to `w3`. The fit that produced the placement rule was *"eleven points in
four groups fitting eight constants"* and was called generous on that basis;
these four towns are what settles it or overturns it. **Say the new counts.**

**`uAquaaTown` moved in 1.21** -- `scene-137.mbs` went from 1,451 to 1,485
bytes in that patch -- so measure it against a 1.21 render, not 1.20d.

## The placement rule, which is now known

A template search located each actor's own frame in each screenshot — every
frame of its animation, both facings, at the size the map's code grows it to —
and reported how far our placement was out. Thirteen matched well enough to use
(error ≤ 25), across four independent groups.

Scoring rules against *absolute* position said every candidate was 36 to 90
pixels out and the one we ship was worst. **That test was wrong.** The camera
offset is itself measured, and an error in it lands on every actor in a shot
equally, so it inflates every rule by the same amount. Removing one constant per
shot and layer, and asking which rule explains the spacing *between* actors:

| rule | mean px out | worst |
| --- | ---: | ---: |
| **origin, grown about the centre** | **0.7** | **1.3** |
| origin, scaled — what we ship | 6.6 | 17.8 |
| origin, unscaled | 10.4 | 26.5 |
| corner, grown about the origin | 12.6 | 36.5 |
| corner, no growth adjustment | 21.4 | 36.2 |

```python
top_left = (x - ox - (g - 1) * w / 2,
            y - oy - (g - 1) * h / 2)
```

The stated position **is** the origin — commit `bb60c08` was right about that —
and growth happens about the **centre of the unscaled frame**. What we ship
scales the origin, which it should not, and omits the centre term. A small edit,
not a revert.

**Eleven points in four groups fitting eight constants is generous.** The result
is far enough clear of the next candidate to act on and is not proof. More
screenshots would settle it; say what the numbers are after re-measuring.

## The other way it is wrong, which is larger

**The map file says what exists. The map's own `init` says how it looks.** A
walk of every `scripts.SceneEvents_<id>` found **1,495 calls on a literal
`getActor(n)`**, and every one joins to an actor the file places:

| call | calls | of those, in `init` | what a picture that ignores it gets wrong |
| --- | ---: | ---: | --- |
| `sendToBack` | 357 | 355 | draw order |
| `setAnimation` | 351 | 351 | which picture — **already read** |
| `setY` | 309 | 277 | position |
| `setX` | 185 | 182 | position |
| `growTo` | 63 | 63 | size |
| `setCurrentFrame` | 62 | 48 | which frame |
| `disableActorDrawing` | 37 | 32 | whether it is drawn at all |
| `recycleActor` | 29 | 27 | whether it exists at all |
| `setZIndex` | 13 | 13 | draw order |
| `setFilter` | 13 | 10 | tint |

Only `setAnimation` is read today. So an actor the code moves is drawn at a
position the game overrides, one the code recycles is drawn though the player
never sees it, and 63 actors are drawn at half the size they appear.

`growTo` factors seen: **60 of `(2, 2)`**, one `(-2, 2)`, one `(-1, 1)`, one
`(15.75, 1)`. A negative factor is a **flip**, not a negative size.

`init` runs once as the map loads, so what it says is the arrangement a picture
should show. Calls outside `init` run while the game is played and are animation
rather than layout — the counts above are given both ways for that reason, and
**the picture should follow `init` only**.

## What was already settled, and is not to be re-litigated

From earlier work with the maintainer, with the screenshots on screen:

- **The level signs are not switched off.** `Lv 22` and `Lv 7` are painted into
  the terrain art, and a player past them does not see them because **an actor
  is drawn over them** — proved by cropping art and screenshot at one offset.
  Nothing needs to hide them; something needs to be drawn in front of them.
- **The doggy is a pet, not a map actor.** `Dog_Bone` on `ForestB` is the only
  thing of its kind anywhere. It is absent from the file because it is not in it.
- **`NPCs 19` is absent and unexplained.** It is set up unconditionally and
  removed by nothing that names it. The maintainer's reading is that it serves
  new players before World 2's arcade exists. Leave it drawn; say it is
  unexplained.
- The terrain aligns 1:1 with the screenshots, and the game's canvas starts 32
  pixels down from the top of the window.

## What is not known and must not be guessed

The per-layer constant. Under the corner rule the residual differs between the
`Scenery` and `Scenery2` layers of one shot — `(19, -19)` against `(29.5, 29.5)`
— which is more than a camera error can be, since both were measured in the same
screenshot. Either layers carry an offset we do not read, or the terrain fit is
worse than its score says. **The terrain fits were 90.3, 100.1 and 86.2 on the
W1 and W2 shots against 49.4 and 42.0 on W3**, so the W1/W2 cameras are the
least trustworthy numbers in the set.

Find it or write it down. A per-layer fudge that makes one picture look right is
exactly the kind of plausible wrong value decision 22 exists to stop.

## Acceptance

- **The placement rule re-measured**, and the table above re-taken. If more than
  thirteen actors match after the other fixes land — they should, since actors
  drawn in the wrong place match badly — say the new count.
- **`init` read for the calls above**, in `extract/scene_code.py`, attributed to
  scenes the same way `find_scene_animations` already does, and reaching the
  renderer as fields on `Actor` that never read as things the map file states.
- **A recycled or drawing-disabled actor is not drawn**, and is counted and named
  on the page as deliberately absent rather than missing.
- **`sendToBack` and `setZIndex` change the draw order**, or a stated reason they
  cannot be honoured.
- **`growTo` applied**, negative factors as flips.
- **All seven screenshots compared against the render, before and after**, with
  the per-actor error in pixels. The number that matters is how many actors are
  within a few pixels, and it goes in the report. **Four towns are evidence the
  rule has not seen**; if it does not hold on them, that is the result.
- **The scene renderer reaches the changelog.** `core/tools/scenes/map_diff.py`
  and `map_picture.py` are built, tested and imported by nothing but their own
  tests: there is no command and the changelog has four sections, none of them
  scenes. **Wire it in once the per-actor error is small**, and not before -- a
  picture captioned *this is what the place looks like now* is worse than no
  picture when every actor sits seven pixels out. Say which section it becomes
  and what a patch that changed no map prints.
- The page says which of an actor's properties came from the file and which from
  `init`. They are different sources and the page already keeps that distinction
  for animations; keep it for the rest.
- `renderer:` is measured, not judged. It will be true.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/tools/scenes/map_picture.py` for the renderer and its docstring, which
states the origin rule this task corrects. `core/extract/scene_code.py` for how
a call is attributed to a scene by containment in its `prototype` assignment —
the same walk serves every call in the table. `core/extract/maps.py` for `Actor`
and the comment on why code-sourced fields are kept apart from file-sourced
ones. The maintainer's five screenshots and the scratch measurement scripts
described in the change fragment.
