---
task: 60
bump: minor
format: true
renderer: false
---
- The `.mbs` files are read through the format's own description of itself. The
  engine that reads them is compiled into the bundle beside them and declares
  every type field by field, so the reader takes those declarations and computes
  each field's address the way the engine does. **165 of 165 packed `.mbs` files
  decode**, across five kinds.
- Two constants found by hand are now derived, and agree: an actor instance is
  **49 bytes**, and an actor type records its sprite **at address 61**. The
  `0xAF9290C0` that looked like a magic number is the hash of the type set, and
  the bundle states it -- so a build that changes its types now fails loudly
  instead of being read at the old addresses.
- **Every map the game ships is decoded**: `_maps.json`, all 161, with 688 of 688
  actors resolved to the sprite their type draws itself with, 496 regions and 530
  layers. Each map's own name agrees with the scene table 161 times of 161.
- **The NPCs have art for the first time**: 121 animations written as GIFs to
  `images/Npc/Sprites/`, 27 of them a single picture, none unresolved. They are
  named by the resource table's own word for them, and cut by the grid each
  animation states rather than by a grid searched for in the pixels.
- **A sheet's filename carries its animation's id, not its position.** Seven NPC
  ids are absent -- 14, 24, 31, 37, 38, 72, 125 -- and the shipped files skip
  exactly the same seven. The declared ids are the file numbers for 61 of 63
  sprites.
- **`behaviors.mbs` names nothing that can be stored.** It is the behaviour
  catalogue -- 248 scripts, 5,029 settings, 2,740 events, 268 blocks -- and its
  ids are per script, so of 766 distinct setting names 6 share a name with a save
  container and none of them names a slot. `reports/behaviours.md` says so with
  the numbers, and nothing from the file enters the naming pipeline.
- `game.mbs` declares 254 game attributes and **all 122 of the 122 containers the
  game indexes are among them** -- the container universe confirmed outside the
  JavaScript. Its lengths are starting values and not extents:
  `MonsterRespawnTime` is declared 12 long and the game indexes slot 468 of it.
- **Which picture each thing on a map shows comes from the map's own code**, not
  from the map file: `c.getActor(7).setAnimation("Furnace")`, joined to the
  instance number the file states. **330 of 688 instances are named**, 15 of them
  twice because the call is conditional; another 310 have one animation to choose
  from; 48 have nothing. It lands in `_maps.json` under `animationFromCode`,
  named for its source.
- **The ground is named the same way.** A map is one painted image and the map
  file does not mention it; the scene states a number and the `Backgrounds` actor
  turns it into `Plat13.png`. **156 of the 161 maps name exactly one**, and it
  lands in `_maps.json` under `platformFromCode`.
- `reports/maps.md` draws **the seven towns**, one per world, on their own ground,
  each with a count of how many of its actors its own code named. An actor is
  placed at its animation's declared **origin**, which is half the width and the
  full height for most things that stand on the ground -- the engine sets the
  physics body's origin to the negative of it. Drawing the frame's corner there
  instead lifts every actor by a different amount per sprite.
- **`_gameattributes`**: the game's 254 declared attributes with what each starts
  as. The field is `startingLength` and not `length` because the game grows them.
- Question 8 of the developer list asks the one thing none of this reaches: which
  picture the 48 remaining things on a map are meant to show.

**Found while verifying, and fixed.** One test in `test_cli.py` pointed
`OVERRIDES_DIR` at a temporary tree and then emptied three named caches while it
was still pointed there, so the next read refilled them from the fake -- leaving
every later test in that process with an override tree holding one invented row
and none of the real ones. It shows up as three unrelated failures in
`test_save_slots.py`, and only when the two files land in the same parallel
worker, which is why adding tests anywhere can surface it. The fix is to put the
real tree back first and then clear *every* cached reader rather than the three
that test knew about, which is what `forget_everything_read` is for.

**What a map holds is keyed by name, so a patch report can say which thing
moved.** A comparison labels a keyed entry by its key and a listed one by its
position: `Actors -> NPCs 18 -> X: 273 -> 254` rather than `Actors [14] -> X`.
Measured first -- a map's layers, actors and regions are each unique within every
map the game ships -- and a repeat is reported rather than dropped. A behaviour's
events stay a list, because four handlers called `Created` on one script is
ordinary.

**How the two flags were measured.** `renderer` is false and measured: 1.20d
deciphered with `main`'s code and with this branch's, 60 files including
`_rules.json`, byte-identical. `format` is the awkward one and is declared true
on the dispatch's rule -- *"true if a new exported artefact appears"* -- because
`images/Npc/Sprites/` did not exist before. **The exported data itself is
unchanged**: 1.20d exported both ways is 330 files, byte for byte identical, and
nothing this task adds is read by any repository. If the flag is meant to warn
only about the keyed export's shape, it should be false; the measurement is here
either way.

**And then the cache settled it.** The re-derivation cache is gated on the format
and renderer counters, so with neither moved it served entries written before the
three repositories existed and the changelog reported no map changes at all,
while printing that it had re-derived. That is decision 223's distortion arriving
through a different door, and it is the concrete case for the bump: `format` is
true, and if the counter does not move at merge the first changelog across this
boundary is wrong in exactly that way.

**Found while measuring, and deliberately not fixed.** The two readers of
`resources.mbs` disagree. The older one finds a record's name by scanning for its
first plain-text run, which for a sprite is its first animation's name: names
agree on 551 of 691 records and differ on **all 63 sprites**, so sprite 2 is
recorded as `mushG` rather than `Monster` and sprite 54 as `h@`. Its animation
scan finds 675 where the declarations hold 855, and vouches for the position of
534. The actor-to-sprite id agrees 63 of 63. Both readers are kept -- the older
one's names are what the archive already holds, and changing them is a change to
shipped data. The new artefacts use the declared reader, because a `spriteName`
of `h@` in a new file would be shipping a name known to be wrong.
