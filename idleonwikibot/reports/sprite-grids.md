# How each sprite sheet is cut

Generated from `1.20c` by `python -m idleonwikibot sprites --report`.

**219 sheets have a grid** -- 143 worked out from the picture, 76 written down by hand in `overrides/sprite_grids.toml`. **3 do not**, and those are cut into nothing rather than cut wrongly.

Of the ones that were cut, **143 came out clean** and **76 did not look like the cuts known to be right**. Those are listed below, worst first.

The game does not ship the grid. It ships the sheet and the frame count, and the rest is worked out from the picture: the cells past the last frame have to be empty, which refuses almost every wrong answer. Checked against the twenty grids somebody had previously counted by hand for these same sheets -- 20 of 20.

## Sheets that are not here

**19 of 238.** Those sprites ship the picture and nothing can say whose it is, so they are not cut and not listed below. **They are a different worklist**: what is missing is the monster, not the grid, so no entry in `overrides/sprite_grids.toml` will help.

A monster is tied to its sheet by *position* -- the kth animation in the game's resource table belongs to the kth sheet that ships. `extract.resources` reads every animation but stops vouching for the positions at the first record whose shape it cannot hold, because from there it cannot say which sheet it is against (decision 139). Past that point a sheet is named only where somebody has written the pairing into `overrides/sprite_sheets.toml`, and these are the ones nobody has. Some never will be: a few are plain copies of the sheet next door, and that file's header names the ones already identified.

## Still to work out

Open the sheet, count the frames across and down, and add an entry to `overrides/sprite_grids.toml` under the **key** -- that is what an override is written against, and it survives the renames a display name goes through. An entry always wins.

| Monster | Key | Sheet | Why not |
| --- | --- | --- | --- |
| Marble | `Marble` | `sprite-2-157.png` | the sheet cuts into no frames |
| Motherlode | `Motherlode` | `sprite-2-176.png` | the sheet cuts into no frames |
| Prehistrium | `Prehistrium` | `sprite-2-202.png` | the sheet cuts into no frames |

## Cuts that do not look like the ones known to be right

**76 of 219.** Four things are measured against the envelope of the twenty cuts a human had already worked out by hand -- art running off the sides or top of a cell, empty frames, a frame's shape, and one frame far bigger than its neighbours. A cut outside that envelope is worth looking at; it is **not** proof it is wrong, because twenty samples are a narrow base and a genuinely long monster sits outside the shape band while being cut perfectly.

**All of these are written.** Every one has an entry in `overrides/sprite_grids.toml`, which is a vouching as well as a grid: somebody looked at the sheet and said how it divides, so the envelope no longer gets a say.

They stay listed because the audit still measures them. An entry that has gone stale -- a sheet redrawn in a patch, a grid typed wrong -- shows up here rather than nowhere.

Most of the time there is nothing to choose. Of these 76, **44 have exactly one grid that divides the sheet at all**, so the only question is whether that grid is right. Every sheet is shown at the bottom of this page, in the same order.

| Monster | Key | Sheet | Size | Grid | Frames | Other grids that fit | What is odd |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| Fallen Meteor | `Meteor` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Fallen%20Meteor.png) | 95x43 | **1 x 1** | 1 | none -- no other grid divides it | art runs off 3.00 cell edges per frame; a frame is 2.21 times as wide as it is tall |
| Lazlo | `totem` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Lazlo.png) | 124x300 | **4 x 4** | 14 | none -- no other grid divides it | art runs off 2.21 cell edges per frame; a frame is 0.41 times as wide as it is tall |
| Grandfrogger | `frogGR` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Grandfrogger.png) | 584x321 | **4 x 3** | 11 | none -- no other grid divides it | art runs off 2.36 cell edges per frame |
| Valenslime | `slimeR` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Valenslime.png) | 300x160 | **6 x 5** | 27 | none -- no other grid divides it | the largest frame is 3.6x the median |
| Penguin | `penguin` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Frostbite%20Tundra/Penguin.png) | 665x288 | **7 x 6** | 42 | none -- no other grid divides it | 2% of the frames are empty; a frame is 1.98 times as wide as it is tall; the largest frame is 3.0x the median |
| Motherlode | `Motherlode` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Motherlode.png) | 125x104 | **1 x 1** | 1 | 5x1, 25x1 | 100% of the frames are empty |
| Dilapidated Slush | `mini3a` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Miniboss/Dilapidated%20Slush.png) | 324x204 | **4 x 3** | 12 | 1x12, 2x6, 3x4, 6x2, 12x1 | art runs off 1.00 cell edges per frame |
| Frog Nest | `frogNest` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Frog%20Nest.png) | 180x132 | **3 x 3** | 8 | 2x4, 4x2 | art runs off 1.00 cell edges per frame |
| Rat | `ratB` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Blunder%20Hills/Rat.png) | 450x160 | **5 x 5** | 25 | 25x1 | a frame is 2.81 times as wide as it is tall |
| Large Fish | `FishBig` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Large%20Fish%20%28sprite-2-156%29.png) | 186x74 | **3 x 2** | 6 | 6x1 | art runs off 0.83 cell edges per frame |
| Lava Slimer | `frogR` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Lava%20Slimer.png) | 540x200 | **5 x 5** | 24 | 3x8, 6x4, 12x2 | a frame is 2.70 times as wide as it is tall |
| Gigafrog | `frogBIG` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Blunder%20Hills/Gigafrog.png) | 660x320 | **6 x 5** | 27 | none -- no other grid divides it | the largest frame is 2.5x the median |
| Crawler | `w5c1` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Smolderin%27%20Plateau/Crawler.png) | 350x175 | **5 x 5** | 22 | none -- no other grid divides it | a frame is 2.00 times as wide as it is tall; the largest frame is 2.1x the median |
| Ghost (sprite-2-132) | `ghost` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Ghost%20%28sprite-2-132%29.png) | 240x196 | **5 x 4** | 19 | none -- no other grid divides it | art runs off 0.68 cell edges per frame |
| Octodar | `w4c2` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Hyperion%20Nebula/Octodar.png) | 540x216 | **6 x 6** | 31 | 4x8 | a frame is 2.50 times as wide as it is tall |
| Suggma | `w5a1` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Smolderin%27%20Plateau/Suggma.png) | 350x145 | **5 x 5** | 22 | none -- no other grid divides it | a frame is 2.41 times as wide as it is tall; the largest frame is 1.6x the median |
| Chromatium Frog | `frogW` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Chromatium%20Frog.png) | 600x200 | **5 x 4** | 17 | none -- no other grid divides it | a frame is 2.40 times as wide as it is tall |
| Wood Mushroom | `mushW` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Blunder%20Hills/Wood%20Mushroom.png) | 300x250 | **5 x 5** | 24 | 12x2, 25x1 | the largest frame is 2.2x the median |
| Axolotl | `Pet12` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Axolotl.png) | 475x200 | **5 x 5** | 21 | none -- no other grid divides it | a frame is 2.38 times as wide as it is tall |
| Purp Mushroom | `mushP` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Hyperion%20Nebula/Purp%20Mushroom.png) | 408x250 | **6 x 5** | 26 | none -- no other grid divides it | the largest frame is 2.1x the median |
| Healing Rune | `rockG` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Healing%20Rune.png) | 156x84 | **3 x 2** | 6 | 1x6, 2x3, 6x1 | art runs off 0.50 cell edges per frame |
| Shielding Rune | `rockB` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Shielding%20Rune.png) | 156x84 | **3 x 2** | 6 | 1x6, 2x3, 6x1 | art runs off 0.50 cell edges per frame |
| Skeleton Rune | `rockS` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Skeleton%20Rune.png) | 156x84 | **3 x 2** | 6 | 1x6, 2x3, 6x1 | art runs off 0.50 cell edges per frame |
| Whallamus | `w7e1` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Whallamus.png) | 660x250 | **6 x 5** | 26 | none -- no other grid divides it | a frame is 2.20 times as wide as it is tall |
| Poppy | `poppy` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Poppy.png) | 672x630 | **7 x 7** | 43 | 3x15 | the largest frame is 2.0x the median |
| Mafioso | `coconut` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Yum-Yum%20Desert/Mafioso.png) | 564x264 | **6 x 6** | 36 | 3x12, 12x3 | a frame is 2.14 times as wide as it is tall |
| Sand Giant | `sandgiant` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Yum-Yum%20Desert/Sand%20Giant.png) | 600x288 | **6 x 6** | 35 | 3x12, 4x9 | 3% of the frames are empty; a frame is 2.08 times as wide as it is tall |
| Pipsqueak | `r0d` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Pipsqueak.png) | 1008x876 | **6 x 6** | 36 | 3x12, 9x4, 12x3, 18x2, 36x1 | the largest frame is 1.9x the median |
| Sir Stache | `stache` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Frostbite%20Tundra/Sir%20Stache.png) | 360x220 | **6 x 5** | 26 | none -- no other grid divides it | the largest frame is 1.9x the median |
| Purgatory Stalker | `w5b2` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Smolderin%27%20Plateau/Purgatory%20Stalker.png) | 200x184 | **5 x 4** | 19 | none -- no other grid divides it | the largest frame is 1.8x the median |
| Soda Can | `w4b2` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Hyperion%20Nebula/Soda%20Can.png) | 300x250 | **6 x 5** | 28 | none -- no other grid divides it | the largest frame is 1.8x the median |
| Slime | `slimeG` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Blunder%20Hills/Slime.png) | 250x100 | **5 x 4** | 19 | none -- no other grid divides it | a frame is 2.00 times as wide as it is tall |
| Mamooth | `mamoth` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Frostbite%20Tundra/Mamooth.png) | 480x200 | **6 x 5** | 26 | none -- no other grid divides it | a frame is 2.00 times as wide as it is tall |
| Quenchie | `glass` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Frostbite%20Tundra/Quenchie.png) | 434x264 | **7 x 6** | 40 | none -- no other grid divides it | the largest frame is 1.8x the median |
| Mashed Potato | `potato` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Yum-Yum%20Desert/Mashed%20Potato.png) | 582x534 | **6 x 6** | 31 | none -- no other grid divides it | the largest frame is 1.8x the median |
| Dreadnaught Captain | `w7b12` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Shimmerfin%20Deep/Dreadnaught%20Captain.png) | 560x360 | **7 x 6** | 29 | 5x6 | the largest frame is 1.8x the median |
| Ice Ball | `Iceball` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Ice%20Ball.png) | 250x280 | **5 x 4** | 20 | 1x20, 2x10, 10x2 | a frame is 0.71 times as wide as it is tall; the largest frame is 1.7x the median |
| Pincermin | `pincermin` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Yum-Yum%20Desert/Pincermin.png) | 300x410 | **5 x 5** | 21 | none -- no other grid divides it | a frame is 0.73 times as wide as it is tall; the largest frame is 1.7x the median |
| Poisonic Frog | `frogP` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Poisonic%20Frog.png) | 280x160 | **5 x 5** | 21 | none -- no other grid divides it | the largest frame is 1.8x the median |
| Cryosnake | `snakeB` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Frostbite%20Tundra/Cryosnake.png) | 350x180 | **5 x 5** | 23 | none -- no other grid divides it | a frame is 1.94 times as wide as it is tall |
| Stiltmole | `w5a5` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Smolderin%27%20Plateau/Stiltmole.png) | 215x325 | **5 x 5** | 22 | none -- no other grid divides it | a frame is 0.66 times as wide as it is tall |
| Crystal Capybara | `Crystal4` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Crystal%20Capybara.png) | 215x325 | **5 x 5** | 22 | none -- no other grid divides it | a frame is 0.66 times as wide as it is tall |
| Dog | `Pet9` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Dog.png) | 280x176 | **4 x 4** | 15 | none -- no other grid divides it | the largest frame is 1.8x the median |
| Bloque | `bloque` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Frostbite%20Tundra/Bloque.png) | 480x210 | **6 x 5** | 26 | 4x7 | a frame is 1.90 times as wide as it is tall |
| Bop Box | `speaker` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Frostbite%20Tundra/Bop%20Box.png) | 420x396 | **6 x 6** | 32 | 3x11 | the largest frame is 1.7x the median |
| King Frog | `frogY` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/King%20Frog.png) | 685x288 | **5 x 4** | 20 | none -- no other grid divides it | a frame is 1.90 times as wide as it is tall |
| Sand Castle | `sandcastle` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Yum-Yum%20Desert/Sand%20Castle.png) | 384x170 | **6 x 5** | 26 | none -- no other grid divides it | a frame is 1.88 times as wide as it is tall |
| Frog | `frogG` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Blunder%20Hills/Frog.png) | 280x120 | **5 x 4** | 20 | 1x20, 2x10, 4x5, 10x2, 20x1 | a frame is 1.87 times as wide as it is tall |
| Lampar | `w5b4` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Smolderin%27%20Plateau/Lampar.png) | 200x275 | **5 x 5** | 24 | none -- no other grid divides it | a frame is 0.73 times as wide as it is tall |
| Snakenhotep | `snakeZ` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Snakenhotep.png) | 540x592 | **5 x 4** | 17 | none -- no other grid divides it | a frame is 0.73 times as wide as it is tall |
| Cactopunk | `cactus` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Cactopunk.png) | 225x305 | **5 x 5** | 22 | none -- no other grid divides it | a frame is 0.74 times as wide as it is tall |
| Baby Boa | `snakeG` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Blunder%20Hills/Baby%20Boa.png) | 350x190 | **5 x 5** | 21 | none -- no other grid divides it | a frame is 1.84 times as wide as it is tall |
| Santa Snake | `snakeR` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Santa%20Snake.png) | 350x190 | **5 x 5** | 21 | none -- no other grid divides it | a frame is 1.84 times as wide as it is tall |
| Shell Snake | `snakeY` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Shell%20Snake.png) | 350x190 | **5 x 5** | 22 | none -- no other grid divides it | a frame is 1.84 times as wide as it is tall |
| Bored Bean | `beanG` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Blunder%20Hills/Bored%20Bean.png) | 460x250 | **5 x 5** | 25 | 1x25 | a frame is 1.84 times as wide as it is tall |
| RIP Tide | `w7d1` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/RIP%20Tide.png) | 924x528 | **7 x 6** | 38 | none -- no other grid divides it | art runs off 0.29 cell edges per frame |
| Wickerlight Spirit | `w6b2b` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Wickerlight%20Spirit.png) | 300x330 | **6 x 5** | 30 | 1x30, 2x15, 3x10, 5x6, 10x3, 15x2, 30x1 | a frame is 0.76 times as wide as it is tall |
| Ghost (sprite-2-63) | `ghost` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Ghost%20%28sprite-2-63%29.png) | 350x260 | **5 x 5** | 25 | 2x13, 25x1 | 4% of the frames are empty |
| Nutto | `acorn` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Blunder%20Hills/Nutto.png) | 400x220 | **5 x 5** | 21 | 2x11 | a frame is 1.82 times as wide as it is tall |
| Crescent Spud | `potatoB` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Crescent%20Spud.png) | 582x534 | **6 x 6** | 31 | none -- no other grid divides it | the largest frame is 1.7x the median |
| Pufferblob | `w7a8` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Shimmerfin%20Deep/Pufferblob.png) | 360x360 | **6 x 6** | 32 | 4x8, 8x4 | 3% of the frames are empty |
| Balloonfish | `w7a5` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Shimmerfin%20Deep/Balloonfish.png) | 564x624 | **6 x 6** | 32 | 2x16, 4x8 | 3% of the frames are empty |
| Shellslug | `w7a4` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Shimmerfin%20Deep/Shellslug.png) | 540x250 | **6 x 5** | 30 | 3x10, 15x2, 30x1 | a frame is 1.80 times as wide as it is tall |
| Domeo Magmus | `mini5a` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Miniboss/Domeo%20Magmus.png) | 400x340 | **4 x 4** | 15 | none -- no other grid divides it | art runs off 0.27 cell edges per frame |
| Demented Spiritlord | `mini6a` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Miniboss/Demented%20Spiritlord.png) | 400x332 | **4 x 4** | 15 | none -- no other grid divides it | art runs off 0.27 cell edges per frame |
| Stilted Seeker | `w4c4` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Hyperion%20Nebula/Stilted%20Seeker.png) | 784x432 | **7 x 6** | 37 | none -- no other grid divides it | the largest frame is 1.6x the median |
| Demon Hound | `caveA` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Demon%20Hound.png) | 651x450 | **7 x 6** | 37 | none -- no other grid divides it | the largest frame is 1.6x the median |
| Bin Goosey | `fm_goose` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Bin%20Goosey.png) | 480x600 | **6 x 6** | 34 | none -- no other grid divides it | a frame is 0.80 times as wide as it is tall |
| Squirrel | `Pet0` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Squirrel.png) | 320x180 | **5 x 5** | 21 | 4x6 | a frame is 1.78 times as wide as it is tall |
| Whale | `Pet4` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Whale.png) | 400x180 | **5 x 4** | 20 | 1x20, 2x10, 4x5, 10x2, 20x1 | a frame is 1.78 times as wide as it is tall |
| Litterfish | `w7a7` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Shimmerfin%20Deep/Litterfish.png) | 560x270 | **7 x 6** | 40 | 4x10, 8x5, 20x2, 40x1 | a frame is 1.78 times as wide as it is tall |
| Thermister | `thermostat` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Frostbite%20Tundra/Thermister.png) | 408x408 | **6 x 6** | 36 | 3x12, 12x3 | the largest frame is 1.6x the median |
| Ice Guard | `iceknight` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Ice%20Guard.png) | 288x320 | **4 x 4** | 16 | 1x16, 2x8, 8x2, 16x1 | art runs off 0.25 cell edges per frame |
| Mutated Mush | `mini4a` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Miniboss/Mutated%20Mush.png) | 484x312 | **4 x 4** | 16 | 2x8 | art runs off 0.25 cell edges per frame |
| Abacus Frog | `fm_frog` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Abacus%20Frog.png) | 636x300 | **6 x 5** | 27 | none -- no other grid divides it | a frame is 1.77 times as wide as it is tall |
| Tremor Wurm | `w5c2` | [open](../../generated/exported/1.20c/images/Enemies/Sprites/Smolderin%27%20Plateau/Tremor%20Wurm.png) | 440x200 | **5 x 4** | 18 | none -- no other grid divides it | a frame is 1.76 times as wide as it is tall |

## Every withheld sheet, in order

The same list again as pictures, so checking one is scrolling rather than opening. Each is captioned with what the detector chose and what else would fit.

**Fallen Meteor** `Meteor` -- 95x43, 1 frames, detector chose **1 x 1**

![Fallen Meteor](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Fallen%20Meteor.png)

**Lazlo** `totem` -- 124x300, 14 frames, detector chose **4 x 4**

![Lazlo](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Lazlo.png)

**Grandfrogger** `frogGR` -- 584x321, 11 frames, detector chose **4 x 3**

![Grandfrogger](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Grandfrogger.png)

**Valenslime** `slimeR` -- 300x160, 27 frames, detector chose **6 x 5**

![Valenslime](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Valenslime.png)

**Penguin** `penguin` -- 665x288, 42 frames, detector chose **7 x 6**

![Penguin](../../generated/exported/1.20c/images/Enemies/Sprites/Frostbite%20Tundra/Penguin.png)

**Motherlode** `Motherlode` -- 125x104, 1 frames, detector chose **1 x 1**, also fits 5x1, 25x1

![Motherlode](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Motherlode.png)

**Dilapidated Slush** `mini3a` -- 324x204, 12 frames, detector chose **4 x 3**, also fits 1x12, 2x6, 3x4, 6x2, 12x1

![Dilapidated Slush](../../generated/exported/1.20c/images/Enemies/Sprites/Miniboss/Dilapidated%20Slush.png)

**Frog Nest** `frogNest` -- 180x132, 8 frames, detector chose **3 x 3**, also fits 2x4, 4x2

![Frog Nest](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Frog%20Nest.png)

**Rat** `ratB` -- 450x160, 25 frames, detector chose **5 x 5**, also fits 25x1

![Rat](../../generated/exported/1.20c/images/Enemies/Sprites/Blunder%20Hills/Rat.png)

**Large Fish** `FishBig` -- 186x74, 6 frames, detector chose **3 x 2**, also fits 6x1

![Large Fish](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Large%20Fish%20%28sprite-2-156%29.png)

**Lava Slimer** `frogR` -- 540x200, 24 frames, detector chose **5 x 5**, also fits 3x8, 6x4, 12x2

![Lava Slimer](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Lava%20Slimer.png)

**Gigafrog** `frogBIG` -- 660x320, 27 frames, detector chose **6 x 5**

![Gigafrog](../../generated/exported/1.20c/images/Enemies/Sprites/Blunder%20Hills/Gigafrog.png)

**Crawler** `w5c1` -- 350x175, 22 frames, detector chose **5 x 5**

![Crawler](../../generated/exported/1.20c/images/Enemies/Sprites/Smolderin%27%20Plateau/Crawler.png)

**Ghost (sprite-2-132)** `ghost` -- 240x196, 19 frames, detector chose **5 x 4**

![Ghost (sprite-2-132)](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Ghost%20%28sprite-2-132%29.png)

**Octodar** `w4c2` -- 540x216, 31 frames, detector chose **6 x 6**, also fits 4x8

![Octodar](../../generated/exported/1.20c/images/Enemies/Sprites/Hyperion%20Nebula/Octodar.png)

**Suggma** `w5a1` -- 350x145, 22 frames, detector chose **5 x 5**

![Suggma](../../generated/exported/1.20c/images/Enemies/Sprites/Smolderin%27%20Plateau/Suggma.png)

**Chromatium Frog** `frogW` -- 600x200, 17 frames, detector chose **5 x 4**

![Chromatium Frog](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Chromatium%20Frog.png)

**Wood Mushroom** `mushW` -- 300x250, 24 frames, detector chose **5 x 5**, also fits 12x2, 25x1

![Wood Mushroom](../../generated/exported/1.20c/images/Enemies/Sprites/Blunder%20Hills/Wood%20Mushroom.png)

**Axolotl** `Pet12` -- 475x200, 21 frames, detector chose **5 x 5**

![Axolotl](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Axolotl.png)

**Purp Mushroom** `mushP` -- 408x250, 26 frames, detector chose **6 x 5**

![Purp Mushroom](../../generated/exported/1.20c/images/Enemies/Sprites/Hyperion%20Nebula/Purp%20Mushroom.png)

**Healing Rune** `rockG` -- 156x84, 6 frames, detector chose **3 x 2**, also fits 1x6, 2x3, 6x1

![Healing Rune](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Healing%20Rune.png)

**Shielding Rune** `rockB` -- 156x84, 6 frames, detector chose **3 x 2**, also fits 1x6, 2x3, 6x1

![Shielding Rune](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Shielding%20Rune.png)

**Skeleton Rune** `rockS` -- 156x84, 6 frames, detector chose **3 x 2**, also fits 1x6, 2x3, 6x1

![Skeleton Rune](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Skeleton%20Rune.png)

**Whallamus** `w7e1` -- 660x250, 26 frames, detector chose **6 x 5**

![Whallamus](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Whallamus.png)

**Poppy** `poppy` -- 672x630, 43 frames, detector chose **7 x 7**, also fits 3x15

![Poppy](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Poppy.png)

**Mafioso** `coconut` -- 564x264, 36 frames, detector chose **6 x 6**, also fits 3x12, 12x3

![Mafioso](../../generated/exported/1.20c/images/Enemies/Sprites/Yum-Yum%20Desert/Mafioso.png)

**Sand Giant** `sandgiant` -- 600x288, 35 frames, detector chose **6 x 6**, also fits 3x12, 4x9

![Sand Giant](../../generated/exported/1.20c/images/Enemies/Sprites/Yum-Yum%20Desert/Sand%20Giant.png)

**Pipsqueak** `r0d` -- 1008x876, 36 frames, detector chose **6 x 6**, also fits 3x12, 9x4, 12x3, 18x2, 36x1

![Pipsqueak](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Pipsqueak.png)

**Sir Stache** `stache` -- 360x220, 26 frames, detector chose **6 x 5**

![Sir Stache](../../generated/exported/1.20c/images/Enemies/Sprites/Frostbite%20Tundra/Sir%20Stache.png)

**Purgatory Stalker** `w5b2` -- 200x184, 19 frames, detector chose **5 x 4**

![Purgatory Stalker](../../generated/exported/1.20c/images/Enemies/Sprites/Smolderin%27%20Plateau/Purgatory%20Stalker.png)

**Soda Can** `w4b2` -- 300x250, 28 frames, detector chose **6 x 5**

![Soda Can](../../generated/exported/1.20c/images/Enemies/Sprites/Hyperion%20Nebula/Soda%20Can.png)

**Slime** `slimeG` -- 250x100, 19 frames, detector chose **5 x 4**

![Slime](../../generated/exported/1.20c/images/Enemies/Sprites/Blunder%20Hills/Slime.png)

**Mamooth** `mamoth` -- 480x200, 26 frames, detector chose **6 x 5**

![Mamooth](../../generated/exported/1.20c/images/Enemies/Sprites/Frostbite%20Tundra/Mamooth.png)

**Quenchie** `glass` -- 434x264, 40 frames, detector chose **7 x 6**

![Quenchie](../../generated/exported/1.20c/images/Enemies/Sprites/Frostbite%20Tundra/Quenchie.png)

**Mashed Potato** `potato` -- 582x534, 31 frames, detector chose **6 x 6**

![Mashed Potato](../../generated/exported/1.20c/images/Enemies/Sprites/Yum-Yum%20Desert/Mashed%20Potato.png)

**Dreadnaught Captain** `w7b12` -- 560x360, 29 frames, detector chose **7 x 6**, also fits 5x6

![Dreadnaught Captain](../../generated/exported/1.20c/images/Enemies/Sprites/Shimmerfin%20Deep/Dreadnaught%20Captain.png)

**Ice Ball** `Iceball` -- 250x280, 20 frames, detector chose **5 x 4**, also fits 1x20, 2x10, 10x2

![Ice Ball](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Ice%20Ball.png)

**Pincermin** `pincermin` -- 300x410, 21 frames, detector chose **5 x 5**

![Pincermin](../../generated/exported/1.20c/images/Enemies/Sprites/Yum-Yum%20Desert/Pincermin.png)

**Poisonic Frog** `frogP` -- 280x160, 21 frames, detector chose **5 x 5**

![Poisonic Frog](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Poisonic%20Frog.png)

**Cryosnake** `snakeB` -- 350x180, 23 frames, detector chose **5 x 5**

![Cryosnake](../../generated/exported/1.20c/images/Enemies/Sprites/Frostbite%20Tundra/Cryosnake.png)

**Stiltmole** `w5a5` -- 215x325, 22 frames, detector chose **5 x 5**

![Stiltmole](../../generated/exported/1.20c/images/Enemies/Sprites/Smolderin%27%20Plateau/Stiltmole.png)

**Crystal Capybara** `Crystal4` -- 215x325, 22 frames, detector chose **5 x 5**

![Crystal Capybara](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Crystal%20Capybara.png)

**Dog** `Pet9` -- 280x176, 15 frames, detector chose **4 x 4**

![Dog](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Dog.png)

**Bloque** `bloque` -- 480x210, 26 frames, detector chose **6 x 5**, also fits 4x7

![Bloque](../../generated/exported/1.20c/images/Enemies/Sprites/Frostbite%20Tundra/Bloque.png)

**Bop Box** `speaker` -- 420x396, 32 frames, detector chose **6 x 6**, also fits 3x11

![Bop Box](../../generated/exported/1.20c/images/Enemies/Sprites/Frostbite%20Tundra/Bop%20Box.png)

**King Frog** `frogY` -- 685x288, 20 frames, detector chose **5 x 4**

![King Frog](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/King%20Frog.png)

**Sand Castle** `sandcastle` -- 384x170, 26 frames, detector chose **6 x 5**

![Sand Castle](../../generated/exported/1.20c/images/Enemies/Sprites/Yum-Yum%20Desert/Sand%20Castle.png)

**Frog** `frogG` -- 280x120, 20 frames, detector chose **5 x 4**, also fits 1x20, 2x10, 4x5, 10x2, 20x1

![Frog](../../generated/exported/1.20c/images/Enemies/Sprites/Blunder%20Hills/Frog.png)

**Lampar** `w5b4` -- 200x275, 24 frames, detector chose **5 x 5**

![Lampar](../../generated/exported/1.20c/images/Enemies/Sprites/Smolderin%27%20Plateau/Lampar.png)

**Snakenhotep** `snakeZ` -- 540x592, 17 frames, detector chose **5 x 4**

![Snakenhotep](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Snakenhotep.png)

**Cactopunk** `cactus` -- 225x305, 22 frames, detector chose **5 x 5**

![Cactopunk](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Cactopunk.png)

**Baby Boa** `snakeG` -- 350x190, 21 frames, detector chose **5 x 5**

![Baby Boa](../../generated/exported/1.20c/images/Enemies/Sprites/Blunder%20Hills/Baby%20Boa.png)

**Santa Snake** `snakeR` -- 350x190, 21 frames, detector chose **5 x 5**

![Santa Snake](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Santa%20Snake.png)

**Shell Snake** `snakeY` -- 350x190, 22 frames, detector chose **5 x 5**

![Shell Snake](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Shell%20Snake.png)

**Bored Bean** `beanG` -- 460x250, 25 frames, detector chose **5 x 5**, also fits 1x25

![Bored Bean](../../generated/exported/1.20c/images/Enemies/Sprites/Blunder%20Hills/Bored%20Bean.png)

**RIP Tide** `w7d1` -- 924x528, 38 frames, detector chose **7 x 6**

![RIP Tide](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/RIP%20Tide.png)

**Wickerlight Spirit** `w6b2b` -- 300x330, 30 frames, detector chose **6 x 5**, also fits 1x30, 2x15, 3x10, 5x6, 10x3, 15x2, 30x1

![Wickerlight Spirit](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Wickerlight%20Spirit.png)

**Ghost (sprite-2-63)** `ghost` -- 350x260, 25 frames, detector chose **5 x 5**, also fits 2x13, 25x1

![Ghost (sprite-2-63)](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Ghost%20%28sprite-2-63%29.png)

**Nutto** `acorn` -- 400x220, 21 frames, detector chose **5 x 5**, also fits 2x11

![Nutto](../../generated/exported/1.20c/images/Enemies/Sprites/Blunder%20Hills/Nutto.png)

**Crescent Spud** `potatoB` -- 582x534, 31 frames, detector chose **6 x 6**

![Crescent Spud](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Crescent%20Spud.png)

**Pufferblob** `w7a8` -- 360x360, 32 frames, detector chose **6 x 6**, also fits 4x8, 8x4

![Pufferblob](../../generated/exported/1.20c/images/Enemies/Sprites/Shimmerfin%20Deep/Pufferblob.png)

**Balloonfish** `w7a5` -- 564x624, 32 frames, detector chose **6 x 6**, also fits 2x16, 4x8

![Balloonfish](../../generated/exported/1.20c/images/Enemies/Sprites/Shimmerfin%20Deep/Balloonfish.png)

**Shellslug** `w7a4` -- 540x250, 30 frames, detector chose **6 x 5**, also fits 3x10, 15x2, 30x1

![Shellslug](../../generated/exported/1.20c/images/Enemies/Sprites/Shimmerfin%20Deep/Shellslug.png)

**Domeo Magmus** `mini5a` -- 400x340, 15 frames, detector chose **4 x 4**

![Domeo Magmus](../../generated/exported/1.20c/images/Enemies/Sprites/Miniboss/Domeo%20Magmus.png)

**Demented Spiritlord** `mini6a` -- 400x332, 15 frames, detector chose **4 x 4**

![Demented Spiritlord](../../generated/exported/1.20c/images/Enemies/Sprites/Miniboss/Demented%20Spiritlord.png)

**Stilted Seeker** `w4c4` -- 784x432, 37 frames, detector chose **7 x 6**

![Stilted Seeker](../../generated/exported/1.20c/images/Enemies/Sprites/Hyperion%20Nebula/Stilted%20Seeker.png)

**Demon Hound** `caveA` -- 651x450, 37 frames, detector chose **7 x 6**

![Demon Hound](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Demon%20Hound.png)

**Bin Goosey** `fm_goose` -- 480x600, 34 frames, detector chose **6 x 6**

![Bin Goosey](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Bin%20Goosey.png)

**Squirrel** `Pet0` -- 320x180, 21 frames, detector chose **5 x 5**, also fits 4x6

![Squirrel](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Squirrel.png)

**Whale** `Pet4` -- 400x180, 20 frames, detector chose **5 x 4**, also fits 1x20, 2x10, 4x5, 10x2, 20x1

![Whale](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Whale.png)

**Litterfish** `w7a7` -- 560x270, 40 frames, detector chose **7 x 6**, also fits 4x10, 8x5, 20x2, 40x1

![Litterfish](../../generated/exported/1.20c/images/Enemies/Sprites/Shimmerfin%20Deep/Litterfish.png)

**Thermister** `thermostat` -- 408x408, 36 frames, detector chose **6 x 6**, also fits 3x12, 12x3

![Thermister](../../generated/exported/1.20c/images/Enemies/Sprites/Frostbite%20Tundra/Thermister.png)

**Ice Guard** `iceknight` -- 288x320, 16 frames, detector chose **4 x 4**, also fits 1x16, 2x8, 8x2, 16x1

![Ice Guard](../../generated/exported/1.20c/images/Enemies/Sprites/_other/Ice%20Guard.png)

**Mutated Mush** `mini4a` -- 484x312, 16 frames, detector chose **4 x 4**, also fits 2x8

![Mutated Mush](../../generated/exported/1.20c/images/Enemies/Sprites/Miniboss/Mutated%20Mush.png)

**Abacus Frog** `fm_frog` -- 636x300, 27 frames, detector chose **6 x 5**

![Abacus Frog](../../generated/exported/1.20c/images/Enemies/Sprites/Companion/Abacus%20Frog.png)

**Tremor Wurm** `w5c2` -- 440x200, 18 frames, detector chose **5 x 4**

![Tremor Wurm](../../generated/exported/1.20c/images/Enemies/Sprites/Smolderin%27%20Plateau/Tremor%20Wurm.png)


## Cut by hand

| Monster | Key | Grid |
| --- | --- | --- |
| Crescent Spud | `potatoB` | 6 x 6 |
| Lazlo | `totem` | 4 x 4 |
| Lava Slimer | `frogR` | 5 x 5 |
| Chromatium Frog | `frogW` | 5 x 4 |
| Ice Ball | `Iceball` | 5 x 4 |
| Ice Guard | `iceknight` | 4 x 4 |
| Soda Can | `w4b2` | 6 x 5 |
| Octodar | `w4c2` | 6 x 6 |
| Stilted Seeker | `w4c4` | 7 x 6 |
| Squirrel | `Pet0` | 5 x 5 |
| Whale | `Pet4` | 5 x 4 |
| Dilapidated Slush | `mini3a` | 4 x 3 |
| Mutated Mush | `mini4a` | 4 x 4 |
| Ghost (sprite-2-132) | `ghost` | 5 x 4 |
| Dog | `Pet9` | 4 x 4 |
| Suggma | `w5a1` | 5 x 5 |
| Stiltmole | `w5a5` | 5 x 5 |
| Crystal Capybara | `Crystal4` | 5 x 5 |
| Purgatory Stalker | `w5b2` | 5 x 4 |
| Lampar | `w5b4` | 5 x 5 |
| Crawler | `w5c1` | 5 x 5 |
| Tremor Wurm | `w5c2` | 5 x 4 |
| Fallen Meteor | `Meteor` | 1 x 1 |
| Large Fish | `FishBig` | 3 x 2 |
| Domeo Magmus | `mini5a` | 4 x 4 |
| Demented Spiritlord | `mini6a` | 4 x 4 |
| Motherlode | `Motherlode` | 1 x 1 |
| Demon Hound | `caveA` | 7 x 6 |
| Mashed Potato | `potato` | 6 x 6 |
| Axolotl | `Pet12` | 5 x 5 |
| RIP Tide | `w7d1` | 7 x 6 |
| Pufferblob | `w7a8` | 6 x 6 |
| Litterfish | `w7a7` | 7 x 6 |
| Pincermin | `pincermin` | 5 x 5 |
| Baby Boa | `snakeG` | 5 x 5 |
| Shellslug | `w7a4` | 6 x 5 |
| Whallamus | `w7e1` | 6 x 5 |
| Santa Snake | `snakeR` | 5 x 5 |
| Dreadnaught Captain | `w7b12` | 7 x 6 |
| Frog | `frogG` | 5 x 4 |
| Balloonfish | `w7a5` | 6 x 6 |
| Poppy | `poppy` | 7 x 7 |
| Wickerlight Spirit | `w6b2b` | 6 x 5 |
| Nutto | `acorn` | 5 x 5 |
| Abacus Frog | `fm_frog` | 6 x 5 |
| Bin Goosey | `fm_goose` | 6 x 6 |
| Pipsqueak | `r0d` | 6 x 6 |
| Gigafrog | `frogBIG` | 6 x 5 |
| Rat | `ratB` | 5 x 5 |
| Bored Bean | `beanG` | 5 x 5 |
| Slime | `slimeG` | 5 x 4 |
| Thermister | `thermostat` | 6 x 6 |
| Purp Mushroom | `mushP` | 6 x 5 |
| Mafioso | `coconut` | 6 x 6 |
| Sand Giant | `sandgiant` | 6 x 6 |
| Sand Castle | `sandcastle` | 6 x 5 |
| Healing Rune | `rockG` | 3 x 2 |
| Shielding Rune | `rockB` | 3 x 2 |
| Ghost (sprite-2-63) | `ghost` | 5 x 5 |
| Wood Mushroom | `mushW` | 5 x 5 |
| Valenslime | `slimeR` | 6 x 5 |
| Bloque | `bloque` | 6 x 5 |
| Bop Box | `speaker` | 6 x 6 |
| Penguin | `penguin` | 7 x 6 |
| Mamooth | `mamoth` | 6 x 5 |
| Cryosnake | `snakeB` | 5 x 5 |
| Quenchie | `glass` | 7 x 6 |
| Sir Stache | `stache` | 6 x 5 |
| Skeleton Rune | `rockS` | 3 x 2 |
| Shell Snake | `snakeY` | 5 x 5 |
| Poisonic Frog | `frogP` | 5 x 5 |
| Frog Nest | `frogNest` | 3 x 3 |
| Grandfrogger | `frogGR` | 4 x 3 |
| King Frog | `frogY` | 5 x 4 |
| Cactopunk | `cactus` | 5 x 5 |
| Snakenhotep | `snakeZ` | 5 x 4 |

## Cut automatically (143)

| Monster | Key | Grid |
| --- | --- | --- |
| Ancient Golem | `caveC` | 7 x 6 |
| Ancientfish | `w7b9` | 6 x 5 |
| Armadillo | `r0b` | 5 x 5 |
| Baba Yaga | `babayaga` | 6 x 5 |
| Baby Troll | `w6a4` | 6 x 6 |
| Bamboo Spirit | `w6b1` | 6 x 6 |
| Beefie | `steakR` | 5 x 5 |
| Biggie Hours | `babaHour` | 6 x 6 |
| Biggole Mole | `w5b6` | 5 x 5 |
| Biggole Wurm | `w4b5` | 5 x 4 |
| Bloodbone | `skele2` | 6 x 6 |
| Boop | `poopD` | 5 x 4 |
| Bronze Champion Ram | `T1a` | 5 x 5 |
| Bronze Champion Troll | `T2a` | 6 x 6 |
| Bubba Supreme | `bubbab` | 6 x 6 |
| Bubba the Seal | `bubba` | 6 x 5 |
| Bunny | `CritterCard7` | 5 x 4 |
| Carrotman | `carrotO` | 5 x 5 |
| Ceramic Spirit | `w6c1` | 6 x 6 |
| Cheese Nub | `w5a4` | 5 x 5 |
| Chippy | `Pet5` | 5 x 5 |
| Choccie | `w4b4` | 6 x 5 |
| Citringe | `w5b3` | 6 x 5 |
| Clammie | `w4c1` | 6 x 5 |
| Cool Bird | `Pet10` | 6 x 5 |
| Copper | `Copper` | 3 x 2 |
| Coralcave Crab | `w7a11` | 6 x 5 |
| Coralcave Guardian | `w7a12` | 6 x 6 |
| Crabcake | `crabcake` | 5 x 5 |
| Crystal Candalight | `Crystal5` | 5 x 5 |
| Crystal Carrot | `Crystal0` | 5 x 5 |
| Crystal Cattle | `Crystal2` | 6 x 6 |
| Crystal Crabal | `Crystal1` | 6 x 5 |
| Crystal Custard | `Crystal3` | 5 x 5 |
| Crystal Cuttlefish | `Crystal6` | 5 x 5 |
| Crystal Glunko | `caveD` | 6 x 6 |
| Dedotated Ram | `ram` | 5 x 5 |
| Dementia | `Dementia` | 3 x 2 |
| Demon Genie | `demonP` | 7 x 7 |
| Demonblub | `w7a9` | 6 x 6 |
| Dig Doug | `shovelR` | 6 x 6 |
| Donut | `w4a3` | 6 x 5 |
| Doodlefish | `w7a2` | 6 x 6 |
| Dr Defecaus | `poopBig` | 5 x 4 |
| Dreadlo | `Dreadlo` | 3 x 2 |
| Eamsy Earl | `w7a3` | 6 x 5 |
| Eggroll | `w7b4` | 6 x 5 |
| Eldritch Croaker | `frogGG` | 5 x 5 |
| Equinox Broadbass | `w7a1` | 6 x 5 |
| Fire Spirit | `w5b5` | 6 x 5 |
| Flombeige | `w4c3` | 6 x 5 |
| Floofie | `sheepB` | 7 x 6 |
| Flying Worm | `w4b1` | 6 x 5 |
| Frost Flake | `flake` | 6 x 5 |
| Gelatinous Cuboid | `w4b3` | 6 x 5 |
| Glaciaxus | `iceBossZ` | 4 x 4 |
| Glimbo | `w7b3b` | 6 x 6 |
| Globohopper | `frogD` | 5 x 5 |
| Gloomie Mushroom | `caveB` | 6 x 6 |
| Glowfish | `w7b8` | 7 x 6 |
| Glublin | `goblinG` | 5 x 5 |
| Glunko Supreme | `slimeBz` | 6 x 6 |
| Glunko The Massive | `slimeB` | 6 x 6 |
| Godshard | `Godshard` | 3 x 2 |
| Gold | `Gold` | 3 x 2 |
| Gold Champion Ram | `T1c` | 5 x 5 |
| Gold Champion Troll | `T2c` | 6 x 6 |
| Green Mushroom | `mushG` | 4 x 4 |
| Grumblo | `rocky` | 5 x 4 |
| Hedgehog | `Pet11` | 5 x 5 |
| Imperial Ogre | `r0c` | 6 x 6 |
| Iron | `Iron` | 3 x 2 |
| Jellofish | `w7b5` | 6 x 6 |
| Kelpfish | `w7b6` | 7 x 6 |
| King Doot | `babaMummy` | 6 x 5 |
| Koi Fish | `w7b1b` | 5 x 5 |
| Lantern Spirit | `w6b2` | 6 x 5 |
| Leek Spirit | `w6b4` | 6 x 6 |
| Lucky Slug | `slugG` | 5 x 5 |
| Lustre | `Lustre` | 3 x 2 |
| Maccie | `w5a2` | 5 x 5 |
| Magician Grub | `r0a` | 6 x 5 |
| Magni Pufferfin | `w7b10` | 7 x 7 |
| Mallay | `Pet3` | 5 x 4 |
| Mama Troll | `w6b3` | 7 x 7 |
| Mantaray | `w7b7` | 7 x 7 |
| Marble | `Marble` | 1 x 1 |
| Mechanical Mouse | `Pet7` | 6 x 5 |
| Medium Fish | `FishMed` | 3 x 3 |
| Mimic | `mimicA` | 6 x 6 |
| Minichief Spirit | `w6d2` | 5 x 5 |
| Mister Brightside | `w5a3` | 6 x 5 |
| Molti | `w5b1` | 5 x 5 |
| Moonmoon | `moonman` | 6 x 5 |
| Mr Blueberry | `crabcakeB` | 5 x 5 |
| Mr Pig | `Pet1` | 5 x 5 |
| Neonscale | `w7b6b` | 7 x 6 |
| Neyeptune | `eye` | 6 x 5 |
| Noble Clam | `w7a6` | 6 x 5 |
| Panda | `Pet8` | 5 x 4 |
| Pirate Deckhand | `w7b11` | 6 x 6 |
| Pirate Underling | `w7b3` | 6 x 6 |
| Plasti Doug | `shovelY` | 6 x 6 |
| Plat | `Plat` | 3 x 2 |
| Poop | `poopSmall` | 4 x 4 |
| Potluck | `luckEvent2` | 6 x 5 |
| Prehistrium | `Prehistrium` | 1 x 1 |
| Red Mushroom | `mushR` | 5 x 4 |
| Ricecake | `w6a2` | 6 x 6 |
| Rift Hivemind | `rift4` | 6 x 6 |
| Rift Jocund | `rift3` | 5 x 5 |
| Rift Slug | `rift2` | 6 x 5 |
| Rift Spooker | `rift1` | 5 x 5 |
| Rift Stalker | `rift5` | 6 x 5 |
| River Spirit | `w6a3` | 6 x 6 |
| Royal Egg | `w6d1` | 6 x 5 |
| Samurai Guardian | `w6d3` | 7 x 7 |
| Sandy Pot | `jarSand` | 5 x 5 |
| Santas Little Helper | `w6c2b` | 6 x 6 |
| Sheepie | `sheep` | 7 x 6 |
| Silver Champion Ram | `T1b` | 5 x 5 |
| Silver Champion Troll | `T2b` | 6 x 6 |
| Skydoggie Spirit | `w6c2` | 6 x 6 |
| Small Fish | `FishSmall` | 3 x 2 |
| Smoke Devil | `w5b5b` | 6 x 5 |
| Snelbie | `snailZ` | 7 x 6 |
| Snowman | `snowball` | 6 x 5 |
| Spearfish | `w7a10` | 6 x 5 |
| Spirit Reindeer | `reindeer` | 6 x 6 |
| Sprout Spirit | `w6a1` | 6 x 5 |
| Starfire | `Starfire` | 3 x 2 |
| TV | `w4a2` | 6 x 5 |
| Target | `target` | 5 x 5 |
| Trench Fish | `w7b1` | 5 x 5 |
| Tyson | `steak` | 5 x 5 |
| Vanillie | `w4b4b` | 6 x 5 |
| Verminous | `fm_rat` | 6 x 6 |
| Void | `Void` | 3 x 2 |
| Walking Stick | `branch` | 5 x 5 |
| Wild Boar | `Pet2` | 5 x 5 |
| Wode Board | `plank` | 6 x 6 |
| Woodlin Spirit | `w6a5` | 6 x 5 |
| Xylobone | `skele` | 6 x 6 |

