# Task A60 — What the .mbs files hold

The app says of every `.mbs` that *"there is no parser for it"*. That has been
false for two of them since Task A10, and the scoping for this task got a third
open far enough to prove the format is tractable. Three phases, and the last two
are the ones with an immediate payoff.

**Everything below was measured on 1.20d, from `archive/bundles/84cff975ded2.js.gz`
and `archive/paks/84cff975ded2.pak`. Re-take it; do not trust it.**

## What is already known

`extract/resources.py` and `extract/scenes.py` decode `resources.mbs` (691
resources) and `scenes.mbs` (159 map names, verified three ways). Both document
the container: gzipped, 36-byte header, word 1 the `.mbs` magic, word 3 the end
of the string pool, word 7 a count, then a directory, then length-prefixed ASCII.

**All three remaining kinds share that header.**

| file | inflated | printable runs |
| --- | ---: | ---: |
| `behaviors.mbs` | 308,631 | 2,576 |
| `scenes.mbs` | 4,692 | already decoded |
| `scene-3.mbs` | 3,712 | 44 |

## Phase 1 — The scene record

161 scene files, 395 to 4,577 bytes, **1,218 scale-pairs** across the corpus.

Inside `scene-3.mbs` (`GrasslandaTown`): layer names (`test2 Copy`, `normal`,
`Drawing`, `Middlee`, `Fronte`), 14 regions at a **64-byte** stride, and actor
instances named `<Type> <id>` — `Scenery 1`, `NPCs 8`, `StaticBG 13`,
`Backgrounds 14`.

**Actor records sit at a 49-byte stride**, found by locating `0x3F800000` (`1.0f`)
pairs — a scale pair 4 bytes apart, once per record:

```
type=53  inst=23  scale=(1,1)  x=661  y=360  layer=4  in-layer=0
type=53  inst=24  scale=(1,1)  x=22   y=315  layer=4  in-layer=1
type=53  inst=26  scale=(1,1)  x=433  y=146  layer=4  in-layer=3
type=83  inst=29  scale=(1,1)  x=156  y=89   layer=5  in-layer=0
```

**And the link to art closes through a table this repository already reads:**

```
actor type 53 -> resources.mbs -> "Scenery", sprite 54 -> sprite-54-*.png  (56 frames)
actor type 83 -> resources.mbs -> "NPCs",    sprite 84 -> sprite-84-*.png (121 frames)
```

The instance names corroborate it independently: `Scenery 1` is
`<actor type name> <instance id>`.

**What is genuinely unknown, and must be reported as unknown:**

- **Which frame** an instance shows. Sprite 54 has 56 and the record does not
  obviously say. `resources.mbs` carries an `Animation` kind; that is the first
  place to look.
- **Depth ordering across layers.** A layer id per actor, and layer names, but
  not their order.
- **The 64-byte region records** — probably collision or trigger zones.
- **One byte of each 49.** Five ints, two floats, five ints accounts for 48.

**Reconstructing a scene is the goal and a rendered one is the proof.** A
recognisable map is a pass; a pixel-accurate one is not required and should not
be claimed. **Decision 22 governs**: an actor placed at a position the file did
not state is worse than an actor left out.

## Phase 2 — NPCs have data and no art

`NpcRepo` holds **121 rows** — `TP Pete`, `Secretkeeper`, `Sprout`, `Town Marble`
— and `NpcHeadRepo` **101**. The exported image tree has `Cards`, `Dungeon`,
`Enemies`, `Item`, `Misc`, `Talents`, `Worlds`, `_other` and **no NPC folder at
all**. `core/sprites/` mentions NPCs nowhere; the GIF export is monsters only.

**`sprite-84-*.png` is 121 files**, ids 0..127 with gaps, and the resource table
calls actor type 83 `NPCs`. 121 files against 121 rows is corroboration and
**not the claim** — decision 24 refuses size coincidence, and the claim here is
the resource table's own word, which is independent of the count.

- **Give NPCs their art**, the way `Enemies/` gets it.
- **The seven missing frames of 128 are a finding**, not a rounding error. Say
  which ids are absent and what that implies about the mapping.
- Whether an NPC is one frame or an animation decides whether this belongs beside
  `images` or beside `sprites`. Measure before choosing.

## Phase 3 — `behaviors.mbs` names things the naming work is still guessing at

Same container, 308,631 bytes inflated, header count 248. Its first strings are
`scene`, `SceneEvents_0`, `Scene Specific Events`, `scripts`, `list`,
`_MonsterAlive`, `MonsterAlive`, `_HeightofMonster` — **behaviour and game
attribute names.**

**45 of the 250 save containers the bundle reads are also named in it**, among
them `AnvilPAstats`, `Atoms`, `AttackLoadout`, `Bubba`, `CauldronP2W`, `Cooking`,
`Divinity`, `DummyList` — and `MonsterAlive`, which Task A56 filed as **reached by
nothing at all**.

This is an evidence source outside the JavaScript, so it is independent of every
route Tasks A50, A55 and A56 built.

- **Walk its directory.** The scoping pass tried strides of 8 and 12 and both
  failed, so its layout differs from the other two. That is the work.
- **A string near a container's name is not a name for a slot.** Whatever this
  yields enters the naming pipeline as `proposed`, with its route recorded, under
  decision 22 — and only if the file actually associates a string with something.
  **"It contains the word" is not evidence.**

## Already decided

Decisions 22, 24 and 94 stand. The archive is read-only here: everything is
decoded **from** `archive/bundles/` and `archive/paks/`, and **nothing is written
into `archive/`**. Nothing is promoted to `confirmed` by machine.

## Acceptance

- **A structured scene per map**, for all 161, with actors resolved to a sprite
  where the resource table resolves them and marked unresolved where it does not.
  Paste the counts.
- **One scene rendered as an image**, beside a screenshot of the same map if you
  can get one. Say plainly what is placed from the file and what is guessed —
  **or that nothing is guessed.**
- **Every unknown listed above is still listed, or answered with evidence.** A
  phase 1 that answers none of them and says so has passed.
- **NPC art is exported and reachable**, and the 7 absent frames of 128 are
  named with what their absence implies.
- **`behaviors.mbs`'s directory is walked**, or the attempt is written up with
  what was tried and what the bytes did — a negative result here is a result, as
  Task A56 was.
- Anything `behaviors.mbs` yields for a save slot arrives as `proposed` with its
  route; nothing is confirmed by machine.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/extract/scenes.py` and `core/extract/resources.py` — the container, both
readers, and the standard of proof the scene table was held to;
`core/extract/pak.py` for reading a packed asset; `core/sprites/` for how
monsters get cut and named; `core/store/images.py` for how the image tree is
laid out; `reports/save-spans.md` and `context/state/` for what Task A56 could not
reach.
