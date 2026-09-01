# Maps, drawn from their own files

**1.20d**, written by `core.tools.scenes.map_picture`; do not hand-edit. Each picture is built from the map file, except for two things it does not state: the ground, and which animation each thing is drawn as. Both come from the map's own compiled behaviour, and every section says how far that reached.

| Map | Ground | Actors | Named by its code | On a default | Regions |
| --- | --- | ---: | ---: | ---: | ---: |
| `GrasslandaTown` | `Plat13.png` | 17 | 13 | 1 | 13 |

---

## GrasslandaTown

`scene-3.mbs`, 960 by 544.

![GrasslandaTown](maps/GrasslandaTown.png)

### Placed from the file

- **17 of 17 actors**, each at the `x` and `y` its record states, at its own scale and angle.
- **5 layers**, drawn back to front by the `order` each one states; 2 of them draw a background picture.
- **13 of 13 regions**, outlined where their points put them.
- the colour behind everything, from the map's own backdrop.

### From the game's code: the ground

`Plat13.png`, which is what the map's own behaviour names it. The map file says nothing about the ground at all.

### Not from the file: how the map arranges itself

`setAnimation` is one of ten calls a map's `init` makes on an actor its file placed. The others move it, resize it, stop it on a frame, take it out of the picture, or change where it sits in the draw order -- and a picture built from the file alone gets every one of them wrong. Only `init` is followed: the same calls elsewhere run while the game is played and are animation rather than layout.

| | |
| --- | ---: |
| actors the map's `init` rearranges | 6 |
| actors it takes out of the picture | 0 |
| actors it stops on a chosen frame | 0 |

| Actor | What its `init` does |
| --- | --- |
| `Scenery 11` | grown by (2, 2) |
| `Scenery 2` | grown by (2, 2) |
| `Scenery 3` | moved to (131, 325), grown by (2, 2) |
| `Scenery 4` | grown by (2, 2) |
| `Scenery 5` | grown by (2, 2) |
| `Scenery 7` | grown by (2, 2) |

### Taken out by the map's own code

Nothing. Every actor the file lists survives its `init`.

### Not from the file: which picture each actor shows

An actor instance names an actor type and nothing else. The picture comes from the map's own compiled behaviour -- `c.getActor(7).setAnimation("Furnace")` -- which is a different source and is counted as one.

| | |
| --- | ---: |
| named outright by the map's code | 13 |
| named twice, because the call is conditional | 1 |
| nothing names one, so the sprite's default is drawn | 1 |
| named something this actor's sprite has not got | 0 |

The conditional ones are drawn as the first candidate and the other is listed. Which it is depends on the state of the game:

- `Scenery 3` -- `AnvilG` or `Anvil`

| Actor | Drawn as |
| --- | --- |
| `StaticBG 13` | `6bg.png` |
| `Backgrounds 14` | `Plat13.png` |
| `NPCs 8` | `Town_Marble` |
| `NPCs 18` | `Bort` |
| `Scenery 1` | `Sewer` |
| `Scenery 2` | `Furnace` |
| `Scenery 3` | `AnvilG` |
| `Scenery 4` | `ShopSmoke` |
| `Scenery 5` | `GrassShopKeep` |
| `Scenery 7` | `StatueMan` |
| `Scenery 11` | `Chest` |
| `NPCs 12` | `Scripticus` |
| `NPCs 15` | `Grasslands_Gary` |
| `NPCs 16` | `Mr_Pigibank` |
| `NPCs 17` | `Builder_Bird` |
| `NPCs 19` | `Clown` |
| `Scenery3 20` | `Event_cardo` |

### Left out

Nothing. Every actor the file lists is in the picture.
