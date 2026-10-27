# Maps, drawn from their own files

**1.24**, written by `core.tools.scenes.map_picture`; do not hand-edit. Each picture is built from the map file, except for two things it does not state: the ground, and which animation each thing is drawn as. Both come from the map's own compiled behaviour, and every section says how far that reached.

| Map | Ground | Actors | Named by its code | On a default | Regions |
| --- | --- | ---: | ---: | ---: | ---: |
| `GrasslandaTown` | `PlatE13.png` | 17 | 12 | 2 | 13 |
| `zDesertaTown` | `Plat27.png` | 19 | 15 | 0 | 16 |
| `ySnowaTown` | `Plat55.png` | 21 | 19 | 0 | 20 |
| `xSpaceaaTown` | `Plat106.png` | 21 | 9 | 0 | 11 |
| `wLavaaTown` | `Plat126.png` | 25 | 23 | 0 | 15 |
| `vSpiritaTown` | `Plat153.png` | 20 | 18 | 0 | 18 |
| `uAquaaTown` | `Plat179.png` | 19 | 17 | 0 | 19 |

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

`PlatE13.png`, which is what the map's own behaviour names it. The map file says nothing about the ground at all.

### From the game's code: the sky, and which camera it is

`6bg.png`, hung on this map's `StaticBG`. It is a **parallax layer**: it slides as the player walks, and its slide is exactly its slack over the 960 by 540 view, so the game covers every camera position with it and never shows two copies. A picture of a whole map has to pick one camera -- what is behind a given spot depends on where the player stands -- and this is drawn for the camera at **(0, 2)**, a player in the middle of the map. The rest of the width is the map's own backdrop colour rather than a repeat of the picture.

### Not from the file: how the map arranges itself

`setAnimation` is one of twelve calls a map's `init` makes on an actor its file placed. The others move it, resize it, stop it on a frame, turn its colours, take it out of the picture, or change where it sits in the draw order -- and a picture built from the file alone gets every one of them wrong. Only `init` is followed: the same calls elsewhere run while the game is played and are animation rather than layout.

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

### What this map asks about the player

Every actor below is one the map takes out for some players and not others. **51 of the 54 actors a map hides, it hides conditionally**, so a picture drawn without answering these shows what a map holds rather than what anybody sees.

**No save was read**, so every one of these is drawn.

| Actor | What is asked, and the answer |
| --- | --- |
| `NPCs 8` | drawn; this save cannot answer 3 > NPCdialogue.Town_Marble; removed later by `_event_Updating` when 3<=c.asNumber(a.engine.getGameAttribute("NPCdialogue").h.Town_Marble)&&1==this._HideMarble |
| `Scenery 11` | drawn; this save cannot answer 0 == OptionsListAccount[247] |
| `Scenery 2` | drawn; this save cannot answer 0 == OptionsListAccount[249] |
| `Scenery 7` | drawn; this save cannot answer 3 > NPCdialogue.Town_Marble |
| `Scenery3 20` | drawn; the map would remove it when the event is not running |

### Taken out by the map's own code

Nothing. Every actor the file lists survives its `init`.

### Not from the file: which picture each actor shows

An actor instance names an actor type and nothing else. The picture comes from the map's own compiled behaviour -- `c.getActor(7).setAnimation("Furnace")` -- which is a different source and is counted as one.

| | |
| --- | ---: |
| named outright by the map's code | 12 |
| named twice, because the call is conditional | 1 |
| nothing names one, so the sprite's default is drawn | 2 |
| named something this actor's sprite has not got | 0 |

The conditional ones are drawn as the first candidate and the other is listed. Which it is depends on the state of the game:

- `Scenery 3` -- `AnvilG` or `Anvil`

| Actor | Drawn as |
| --- | --- |
| `StaticBG 13` | `6bg.png` |
| `Backgrounds 14` | `PlatE13.png` |
| `NPCs 8` | `Town_Marble` |
| `NPCs 18` | `TP_Pete` |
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
| `Scenery3 20` | `Wheelz` |

### Left out

Nothing. Every actor the file lists is in the picture.

---

## zDesertaTown

`scene-29.mbs`, 1600 by 544.

![zDesertaTown](maps/zDesertaTown.png)

### Placed from the file

- **17 of 19 actors**, each at the `x` and `y` its record states, at its own scale and angle.
- **3 layers**, drawn back to front by the `order` each one states; 0 of them draw a background picture.
- **16 of 16 regions**, outlined where their points put them.
- the colour behind everything, from the map's own backdrop.

### From the game's code: the ground

`Plat27.png`, which is what the map's own behaviour names it. The map file says nothing about the ground at all.

### From the game's code: the sky, and which camera it is

`9bg.png`, hung on this map's `StaticBG`. It is a **parallax layer**: it slides as the player walks, and its slide is exactly its slack over the 960 by 540 view, so the game covers every camera position with it and never shows two copies. A picture of a whole map has to pick one camera -- what is behind a given spot depends on where the player stands -- and this is drawn for the camera at **(320, 2)**, a player in the middle of the map. The rest of the width is the map's own backdrop colour rather than a repeat of the picture.

### Not from the file: how the map arranges itself

`setAnimation` is one of twelve calls a map's `init` makes on an actor its file placed. The others move it, resize it, stop it on a frame, turn its colours, take it out of the picture, or change where it sits in the draw order -- and a picture built from the file alone gets every one of them wrong. Only `init` is followed: the same calls elsewhere run while the game is played and are animation rather than layout.

| | |
| --- | ---: |
| actors the map's `init` rearranges | 6 |
| actors it takes out of the picture | 2 |
| actors it stops on a chosen frame | 2 |

| Actor | What its `init` does |
| --- | --- |
| `Scenery 11` | grown by (2, 2) |
| `Scenery 3` | grown by (2, 2) |
| `Scenery 5` | grown by (2, 2) |
| `Scenery 9` | grown by (2, 2) |
| `Scenery2 21` | stopped on frame 0 |
| `Scenery2 22` | stopped on frame 0 |

### What this map asks about the player

Every actor below is one the map takes out for some players and not others. **51 of the 54 actors a map hides, it hides conditionally**, so a picture drawn without answering these shows what a map holds rather than what anybody sees.

**No save was read**, so every one of these is drawn.

| Actor | What is asked, and the answer |
| --- | --- |
| `NPCs 10` | drawn; this save cannot answer 2 > NPCdialogue.Obol_Altar; 2 > NPCdialogue.Obol_Altar; removed later by `_event_Updating` when 2<=c.asNumber(a.engine.getGameAttribute("NPCdialogue").h.Obol_Altar)&&1==this._HideAltar |
| `Scenery 9` | drawn; this save cannot answer 30>m._customBlock_Summoning("HighestLvPlayer",0,0); 2 > NPCdialogue.Obol_Altar |

### Taken out by the map's own code

These are in the map file and a player never sees them: the map hides or recycles them as it loads. They are absent from the picture **on purpose**, which is a different thing from an actor this could not draw.

| Actor | Which call |
| --- | --- |
| `Scenery 1` | `disableActorDrawing` |
| `Scenery 2` | `disableActorDrawing` |

### Not from the file: which picture each actor shows

An actor instance names an actor type and nothing else. The picture comes from the map's own compiled behaviour -- `c.getActor(7).setAnimation("Furnace")` -- which is a different source and is counted as one.

| | |
| --- | ---: |
| named outright by the map's code | 15 |
| named twice, because the call is conditional | 0 |
| nothing names one, so the sprite's default is drawn | 0 |
| named something this actor's sprite has not got | 0 |

| Actor | Drawn as |
| --- | --- |
| `StaticBG 13` | `9bg.png` |
| `Backgrounds 14` | `Plat27.png` |
| `NPCs 10` | `Obol_Altar` |
| `Scenery 3` | `DesAnv` |
| `Scenery 5` | `DesShop` |
| `Scenery 9` | `Obols` |
| `Scenery 11` | `Chest` |
| `NPCs 12` | `Cowbo_Jones` |
| `NPCs 15` | `Desert_Davey` |
| `NPCs 16` | `Postboy_Pablob` |
| `NPCs 17` | `Constructor_Crow` |
| `Scenery 18` | `SandWall` |
| `NPCs 19` | `Walupiggy` |
| `NPCs 20` | `Clown` |
| `Scenery2 21` | `Skulls` |
| `Scenery2 22` | `Skull` |
| `Scenery2 23` | `Vote` |

### Left out

Nothing. Every actor the file lists is in the picture.

---

## ySnowaTown

`scene-53.mbs`, 1312 by 896.

![ySnowaTown](maps/ySnowaTown.png)

### Placed from the file

- **21 of 21 actors**, each at the `x` and `y` its record states, at its own scale and angle.
- **4 layers**, drawn back to front by the `order` each one states; 1 of them draw a background picture.
- **20 of 20 regions**, outlined where their points put them.
- the colour behind everything, from the map's own backdrop.

### From the game's code: the ground

`Plat55.png`, which is what the map's own behaviour names it. The map file says nothing about the ground at all.

### From the game's code: the sky, and which camera it is

`16bg.png`, hung on this map's `StaticBG`. It is a **parallax layer**: it slides as the player walks, and its slide is exactly its slack over the 960 by 540 view, so the game covers every camera position with it and never shows two copies. A picture of a whole map has to pick one camera -- what is behind a given spot depends on where the player stands -- and this is drawn for the camera at **(176, 178)**, a player in the middle of the map. The rest of the width is the map's own backdrop colour rather than a repeat of the picture.

### Not from the file: how the map arranges itself

`setAnimation` is one of twelve calls a map's `init` makes on an actor its file placed. The others move it, resize it, stop it on a frame, turn its colours, take it out of the picture, or change where it sits in the draw order -- and a picture built from the file alone gets every one of them wrong. Only `init` is followed: the same calls elsewhere run while the game is played and are animation rather than layout.

| | |
| --- | ---: |
| actors the map's `init` rearranges | 14 |
| actors it takes out of the picture | 0 |
| actors it stops on a chosen frame | 1 |

| Actor | What its `init` does |
| --- | --- |
| `Scenery 10` | grown by (2, 2) |
| `Scenery 11` | grown by (2, 2) |
| `Scenery 12` | grown by (2, 2) |
| `Scenery 13` | grown by (2, 2) |
| `Scenery 14` | grown by (2, 2) |
| `Scenery 16` | grown by (2, 2) |
| `Scenery 18` | grown by (2, 2), stopped on frame 1 |
| `Scenery 4` | grown by (2, 2) |
| `Scenery 5` | grown by (2, 2) |
| `Scenery 8` | grown by (2, 2) |
| `Scenery 9` | grown by (2, 2) |
| `Scenery2 15` | grown by (2, 2) |
| `Scenery2 17` | grown by (2, 2) |
| `Scenery2 19` | grown by (2, 2) |

### What this map asks about the player

Every actor below is one the map takes out for some players and not others. **51 of the 54 actors a map hides, it hides conditionally**, so a picture drawn without answering these shows what a map holds rather than what anybody sees.

**No save was read**, so every one of these is drawn.

| Actor | What is asked, and the answer |
| --- | --- |
| `Scenery 11` | drawn; this save cannot answer 1 > TowerInfo[0] |
| `Scenery 12` | drawn; this save cannot answer 1 > TowerInfo[1] |
| `Scenery 13` | drawn; this save cannot answer 1 > TowerInfo[3] |
| `Scenery 14` | drawn; this save cannot answer 1 > TowerInfo[2] |
| `Scenery 16` | drawn; this save cannot answer 1 > TowerInfo[7] |
| `Scenery 18` | drawn; this save cannot answer 1>p._customBlock_Labb("VIPmembership","0",0,0) |
| `Scenery2 15` | drawn; this save cannot answer 1 > TowerInfo[6] |
| `Scenery2 17` | drawn; this save cannot answer 3 > TowerInfo[7] |
| `Scenery2 19` | drawn; this save cannot answer 1 > TowerInfo[8] |

### Taken out by the map's own code

Nothing. Every actor the file lists survives its `init`.

### Not from the file: which picture each actor shows

An actor instance names an actor type and nothing else. The picture comes from the map's own compiled behaviour -- `c.getActor(7).setAnimation("Furnace")` -- which is a different source and is counted as one.

| | |
| --- | ---: |
| named outright by the map's code | 19 |
| named twice, because the call is conditional | 0 |
| nothing names one, so the sprite's default is drawn | 0 |
| named something this actor's sprite has not got | 0 |

| Actor | Drawn as |
| --- | --- |
| `StaticBG 2` | `16bg.png` |
| `Backgrounds 1` | `Plat55.png` |
| `NPCs 3` | `Hoggindaz` |
| `Scenery 4` | `Chest` |
| `Scenery 5` | `Shop` |
| `NPCs 6` | `Iceland_Irwin` |
| `NPCs 7` | `Carpenter_Cardinal` |
| `Scenery 8` | `Refinery` |
| `Scenery 9` | `PrayRock` |
| `Scenery 10` | `Workbench` |
| `Scenery 11` | `Printer` |
| `Scenery 12` | `Books` |
| `Scenery 13` | `SaltLick` |
| `Scenery 14` | `Deathnote` |
| `Scenery2 15` | `Drone` |
| `Scenery 16` | `AutoArm` |
| `Scenery2 17` | `TotemMini` |
| `Scenery 18` | `Books` |
| `Scenery2 19` | `AC` |
| `Scenery3 20` | `LilC` |
| `Scenery3 21` | `Hatrack` |

### Left out

Nothing. Every actor the file lists is in the picture.

---

## xSpaceaaTown

`scene-78.mbs`, 2400 by 1024.

![xSpaceaaTown](maps/xSpaceaaTown.png)

### Placed from the file

- **21 of 21 actors**, each at the `x` and `y` its record states, at its own scale and angle.
- **3 layers**, drawn back to front by the `order` each one states; 0 of them draw a background picture.
- **11 of 11 regions**, outlined where their points put them.
- the colour behind everything, from the map's own backdrop.

### From the game's code: the ground

`Plat106.png`, which is what the map's own behaviour names it. The map file says nothing about the ground at all.

### From the game's code: the sky, and which camera it is

`8bg.png`, hung on this map's `StaticBG`. It is a **parallax layer**: it slides as the player walks, and its slide is exactly its slack over the 960 by 540 view, so the game covers every camera position with it and never shows two copies. A picture of a whole map has to pick one camera -- what is behind a given spot depends on where the player stands -- and this is drawn for the camera at **(720, 242)**, a player in the middle of the map. The rest of the width is the map's own backdrop colour rather than a repeat of the picture.

### Not from the file: how the map arranges itself

`setAnimation` is one of twelve calls a map's `init` makes on an actor its file placed. The others move it, resize it, stop it on a frame, turn its colours, take it out of the picture, or change where it sits in the draw order -- and a picture built from the file alone gets every one of them wrong. Only `init` is followed: the same calls elsewhere run while the game is played and are animation rather than layout.

| | |
| --- | ---: |
| actors the map's `init` rearranges | 15 |
| actors it takes out of the picture | 0 |
| actors it stops on a chosen frame | 0 |

| Actor | What its `init` does |
| --- | --- |
| `Scenery 10` | grown by (2, 2) |
| `Scenery 11` | grown by (2, 2) |
| `Scenery 12` | grown by (2, 2) |
| `Scenery 13` | grown by (2, 2) |
| `Scenery 14` | grown by (2, 2), sent to the back |
| `Scenery 15` | grown by (2, 2) |
| `Scenery 16` | grown by (2, 2) |
| `Scenery 17` | grown by (2, 2) |
| `Scenery 3` | grown by (2, 2) |
| `Scenery 4` | grown by (2, 2) |
| `Scenery 5` | grown by (2, 2) |
| `Scenery 6` | grown by (2, 2) |
| `Scenery 7` | grown by (2, 2) |
| `Scenery 8` | grown by (2, 2) |
| `Scenery 9` | grown by (2, 2) |

### What this map asks about the player

Every actor below is one the map takes out for some players and not others. **51 of the 54 actors a map hides, it hides conditionally**, so a picture drawn without answering these shows what a map holds rather than what anybody sees.

Nothing on this map depends on the player.

### Taken out by the map's own code

Nothing. Every actor the file lists survives its `init`.

### Not from the file: which picture each actor shows

An actor instance names an actor type and nothing else. The picture comes from the map's own compiled behaviour -- `c.getActor(7).setAnimation("Furnace")` -- which is a different source and is counted as one.

| | |
| --- | ---: |
| named outright by the map's code | 9 |
| named twice, because the call is conditional | 10 |
| nothing names one, so the sprite's default is drawn | 0 |
| named something this actor's sprite has not got | 0 |

The conditional ones are drawn as the first candidate and the other is listed. Which it is depends on the state of the game:

- `Scenery 10` -- `Kitchen` or `Kitchen2`
- `Scenery 11` -- `Kitchen` or `Kitchen2`
- `Scenery 12` -- `Kitchen` or `Kitchen2`
- `Scenery 3` -- `Kitchen` or `Kitchen2`
- `Scenery 4` -- `Kitchen` or `Kitchen2`
- `Scenery 5` -- `Kitchen` or `Kitchen2`
- `Scenery 6` -- `Kitchen` or `Kitchen2`
- `Scenery 7` -- `Kitchen` or `Kitchen2`
- `Scenery 8` -- `Kitchen` or `Kitchen2`
- `Scenery 9` -- `Kitchen` or `Kitchen2`

| Actor | Drawn as |
| --- | --- |
| `StaticBG 2` | `8bg.png` |
| `Backgrounds 1` | `Plat106.png` |
| `Scenery 14` | `PetNest` |
| `Scenery 3` | `Kitchen` |
| `Scenery 4` | `Kitchen` |
| `Scenery 5` | `Kitchen` |
| `Scenery 6` | `Kitchen` |
| `Scenery 7` | `Kitchen` |
| `Scenery 8` | `Kitchen` |
| `Scenery 9` | `Kitchen` |
| `Scenery 10` | `Kitchen` |
| `Scenery 11` | `Kitchen` |
| `Scenery 12` | `Kitchen` |
| `Scenery 13` | `Menu` |
| `Scenery 15` | `Lab` |
| `Scenery 16` | `Shop4` |
| `Scenery 17` | `Chest` |
| `NPCs 18` | `Gobo` |
| `NPCs 19` | `Nebula_Neddy` |
| `NPCs 20` | `Nebulyte` |
| `Scenery2 21` | `Tome` |

### Left out

Nothing. Every actor the file lists is in the picture.

---

## wLavaaTown

`scene-95.mbs`, 2016 by 1024.

![wLavaaTown](maps/wLavaaTown.png)

### Placed from the file

- **25 of 25 actors**, each at the `x` and `y` its record states, at its own scale and angle.
- **3 layers**, drawn back to front by the `order` each one states; 0 of them draw a background picture.
- **15 of 15 regions**, outlined where their points put them.
- the colour behind everything, from the map's own backdrop.

### From the game's code: the ground

`Plat126.png`, which is what the map's own behaviour names it. The map file says nothing about the ground at all.

### From the game's code: the sky, and which camera it is

`24bg.png`, hung on this map's `StaticBG`. It is a **parallax layer**: it slides as the player walks, and its slide is exactly its slack over the 960 by 540 view, so the game covers every camera position with it and never shows two copies. A picture of a whole map has to pick one camera -- what is behind a given spot depends on where the player stands -- and this is drawn for the camera at **(528, 242)**, a player in the middle of the map. The rest of the width is the map's own backdrop colour rather than a repeat of the picture.

### Not from the file: how the map arranges itself

`setAnimation` is one of twelve calls a map's `init` makes on an actor its file placed. The others move it, resize it, stop it on a frame, turn its colours, take it out of the picture, or change where it sits in the draw order -- and a picture built from the file alone gets every one of them wrong. Only `init` is followed: the same calls elsewhere run while the game is played and are animation rather than layout.

| | |
| --- | ---: |
| actors the map's `init` rearranges | 3 |
| actors it takes out of the picture | 0 |
| actors it stops on a chosen frame | 1 |

| Actor | What its `init` does |
| --- | --- |
| `Scenery 3` | grown by (15.75, 1), stopped on frame 1 |
| `Scenery 5` | grown by (2, 2) |
| `Scenery2 14` | sent to the back |

### What this map asks about the player

Every actor below is one the map takes out for some players and not others. **51 of the 54 actors a map hides, it hides conditionally**, so a picture drawn without answering these shows what a map holds rather than what anybody sees.

**No save was read**, so every one of these is drawn.

| Actor | What is asked, and the answer |
| --- | --- |
| `Scenery2 20` | drawn; this save cannot answer 0 == Sailing[3][7] |
| `Scenery3 24` | drawn; this save cannot answer 0 == OptionsListAccount[433]; 0 == OptionsListAccount[433] |
| `Scenery3 25` | drawn; this save cannot answer 0 == OptionsListAccount[433]; 0 == OptionsListAccount[433] |

### Taken out by the map's own code

Nothing. Every actor the file lists survives its `init`.

### Not from the file: which picture each actor shows

An actor instance names an actor type and nothing else. The picture comes from the map's own compiled behaviour -- `c.getActor(7).setAnimation("Furnace")` -- which is a different source and is counted as one.

| | |
| --- | ---: |
| named outright by the map's code | 23 |
| named twice, because the call is conditional | 0 |
| nothing names one, so the sprite's default is drawn | 0 |
| named something this actor's sprite has not got | 0 |

| Actor | Drawn as |
| --- | --- |
| `StaticBG 2` | `24bg.png` |
| `Backgrounds 1` | `Plat126.png` |
| `Scenery2 14` | `Volcane` |
| `Scenery 3` | `Waterline` |
| `Scenery2 4` | `Map` |
| `Scenery 5` | `Chest` |
| `Scenery2 6` | `Loot` |
| `Scenery2 7` | `Computer` |
| `Scenery2 8` | `Altare` |
| `Scenery2 9` | `Volcane` |
| `Scenery2 10` | `Volcane` |
| `Scenery2 11` | `Volcane` |
| `Scenery2 12` | `Volcane` |
| `Scenery2 13` | `Volcane` |
| `Scenery2 15` | `Volcane` |
| `Scenery2 16` | `Volcane` |
| `Scenery2 17` | `Volcane` |
| `Scenery2 18` | `Volcane` |
| `Scenery2 19` | `Slab` |
| `Scenery2 20` | `BlobG` |
| `Scenery2 21` | `Moleoo` |
| `NPCs 22` | `Muhmuguh` |
| `NPCs 23` | `Lava_Larry` |
| `Scenery3 24` | `CoralBoi` |
| `Scenery3 25` | `CoralBowl` |

### Left out

Nothing. Every actor the file lists is in the picture.

---

## vSpiritaTown

`scene-115.mbs`, 2912 by 1024.

![vSpiritaTown](maps/vSpiritaTown.png)

### Placed from the file

- **20 of 20 actors**, each at the `x` and `y` its record states, at its own scale and angle.
- **3 layers**, drawn back to front by the `order` each one states; 0 of them draw a background picture.
- **18 of 18 regions**, outlined where their points put them.
- the colour behind everything, from the map's own backdrop.

### From the game's code: the ground

`Plat153.png`, which is what the map's own behaviour names it. The map file says nothing about the ground at all.

### From the game's code: the sky, and which camera it is

`27bg.png`, hung on this map's `StaticBG`. It is a **parallax layer**: it slides as the player walks, and its slide is exactly its slack over the 960 by 540 view, so the game covers every camera position with it and never shows two copies. A picture of a whole map has to pick one camera -- what is behind a given spot depends on where the player stands -- and this is drawn for the camera at **(976, 242)**, a player in the middle of the map. The rest of the width is the map's own backdrop colour rather than a repeat of the picture.

### Not from the file: how the map arranges itself

`setAnimation` is one of twelve calls a map's `init` makes on an actor its file placed. The others move it, resize it, stop it on a frame, turn its colours, take it out of the picture, or change where it sits in the draw order -- and a picture built from the file alone gets every one of them wrong. Only `init` is followed: the same calls elsewhere run while the game is played and are animation rather than layout.

| | |
| --- | ---: |
| actors the map's `init` rearranges | 9 |
| actors it takes out of the picture | 0 |
| actors it stops on a chosen frame | 0 |

| Actor | What its `init` does |
| --- | --- |
| `Scenery 5` | grown by (2, 2) |
| `Scenery2 15` | moved to (161, 770) |
| `Scenery2 16` | moved to (208, 769) |
| `Scenery2 17` | moved to (243, 769) |
| `Scenery2 18` | moved to (279, 769) |
| `Scenery2 19` | moved to (316, 769) |
| `Scenery2 20` | moved to (350, 769) |
| `Scenery2 21` | moved to (390, 769) |
| `Scenery2 24` | moved to (428, 769) |

### What this map asks about the player

Every actor below is one the map takes out for some players and not others. **51 of the 54 actors a map hides, it hides conditionally**, so a picture drawn without answering these shows what a map holds rather than what anybody sees.

**No save was read**, so every one of these is drawn.

| Actor | What is asked, and the answer |
| --- | --- |
| `Scenery2 13` | drawn; this save cannot answer 0==m._customBlock_Ninja("EmporiumBonus",1,0) |
| `Scenery2 14` | drawn; this save cannot answer 0==m._customBlock_Ninja("EmporiumBonus",22,0) |
| `Scenery2 24` | drawn; this save cannot answer 0==m._customBlock_Spelunk("DoWeHaveLoreN1",4,0) |
| `Scenery3 25` | drawn; this save cannot answer 0 == OptionsListAccount[475] |

### Taken out by the map's own code

Nothing. Every actor the file lists survives its `init`.

### Not from the file: which picture each actor shows

An actor instance names an actor type and nothing else. The picture comes from the map's own compiled behaviour -- `c.getActor(7).setAnimation("Furnace")` -- which is a different source and is counted as one.

| | |
| --- | ---: |
| named outright by the map's code | 18 |
| named twice, because the call is conditional | 0 |
| nothing names one, so the sprite's default is drawn | 0 |
| named something this actor's sprite has not got | 0 |

| Actor | Drawn as |
| --- | --- |
| `StaticBG 2` | `27bg.png` |
| `Backgrounds 1` | `Plat153.png` |
| `Scenery 5` | `Chest` |
| `Scenery2 9` | `Compost` |
| `Scenery2 10` | `Stall` |
| `Scenery2 11` | `W6shop` |
| `Scenery2 12` | `Moneybags` |
| `Scenery2 13` | `bs` |
| `Scenery2 14` | `BN` |
| `Scenery2 15` | `SummStonePed` |
| `Scenery2 16` | `SummStonePed` |
| `Scenery2 17` | `SummStonePed` |
| `Scenery2 18` | `SummStonePed` |
| `Scenery2 19` | `SummStonePed` |
| `Scenery2 20` | `SummStonePed` |
| `Scenery2 21` | `SummStonePed` |
| `NPCs 22` | `Lafu_Shi` |
| `NPCs 23` | `Spirit_Sungmin` |
| `Scenery2 24` | `SummStonePed` |
| `Scenery3 25` | `bs2` |

### Left out

Nothing. Every actor the file lists is in the picture.

---

## uAquaaTown

`scene-137.mbs`, 2912 by 1024.

![uAquaaTown](maps/uAquaaTown.png)

### Placed from the file

- **19 of 19 actors**, each at the `x` and `y` its record states, at its own scale and angle.
- **3 layers**, drawn back to front by the `order` each one states; 0 of them draw a background picture.
- **19 of 19 regions**, outlined where their points put them.
- the colour behind everything, from the map's own backdrop.

### From the game's code: the ground

`Plat179.png`, which is what the map's own behaviour names it. The map file says nothing about the ground at all.

### From the game's code: the sky, and which camera it is

`32bg.png`, hung on this map's `StaticBG`. It is a **parallax layer**: it slides as the player walks, and its slide is exactly its slack over the 960 by 540 view, so the game covers every camera position with it and never shows two copies. A picture of a whole map has to pick one camera -- what is behind a given spot depends on where the player stands -- and this is drawn for the camera at **(976, 242)**, a player in the middle of the map. The rest of the width is the map's own backdrop colour rather than a repeat of the picture.

### Not from the file: how the map arranges itself

`setAnimation` is one of twelve calls a map's `init` makes on an actor its file placed. The others move it, resize it, stop it on a frame, turn its colours, take it out of the picture, or change where it sits in the draw order -- and a picture built from the file alone gets every one of them wrong. Only `init` is followed: the same calls elsewhere run while the game is played and are animation rather than layout.

| | |
| --- | ---: |
| actors the map's `init` rearranges | 2 |
| actors it takes out of the picture | 0 |
| actors it stops on a chosen frame | 0 |

| Actor | What its `init` does |
| --- | --- |
| `Scenery 4` | grown by (2, 2) |
| `Scenery3 3` | grown by (2, 2) |

### What this map asks about the player

Every actor below is one the map takes out for some players and not others. **51 of the 54 actors a map hides, it hides conditionally**, so a picture drawn without answering these shows what a map holds rather than what anybody sees.

Nothing on this map depends on the player.

### Taken out by the map's own code

Nothing. Every actor the file lists survives its `init`.

### Not from the file: which picture each actor shows

An actor instance names an actor type and nothing else. The picture comes from the map's own compiled behaviour -- `c.getActor(7).setAnimation("Furnace")` -- which is a different source and is counted as one.

| | |
| --- | ---: |
| named outright by the map's code | 17 |
| named twice, because the call is conditional | 0 |
| nothing names one, so the sprite's default is drawn | 0 |
| named something this actor's sprite has not got | 0 |

| Actor | Drawn as |
| --- | --- |
| `StaticBG 2` | `32bg.png` |
| `Backgrounds 1` | `Plat179.png` |
| `Scenery3 3` | `Shoppy7` |
| `Scenery 4` | `Chest` |
| `NPCs 5` | `Humble_Hugh` |
| `Scenery3 6` | `Fishie5` |
| `Scenery3 7` | `Fishie1` |
| `Scenery3 8` | `Fishie2` |
| `Scenery3 9` | `Fishie3` |
| `Scenery3 10` | `Fishie0` |
| `Scenery3 11` | `Fishie4` |
| `Scenery3 12` | `butler` |
| `Scenery3 13` | `Whale` |
| `Scenery3 14` | `Ballot2` |
| `Scenery3 15` | `Research_Desk` |
| `NPCs 16` | `Toobus_Goobus` |
| `Scenery3 17` | `Research_Paper` |
| `NPCs 18` | `Wavey_Wayne` |
| `Scenery3 19` | `LilMena` |

### Left out

Nothing. Every actor the file lists is in the picture.
