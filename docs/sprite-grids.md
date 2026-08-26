# How each sprite sheet is cut

Generated from `1.20a` by `python -m idleonwikibot sprites --report`.

**198 sheets have a grid** -- 198 worked out from the picture, 0 written down by hand in `overrides/sprite_grids.toml`. **21 do not**, and those are cut into nothing rather than cut wrongly.

Of the ones that were cut, **101 came out clean** and **97 did not look like the cuts known to be right**. Those are listed below, worst first.

The game does not ship the grid. It ships the sheet and the frame count, and the rest is worked out from the picture: the cells past the last frame have to be empty, which refuses almost every wrong answer. Checked against the twenty grids somebody had previously counted by hand for these same sheets -- 20 of 20.

## Still to work out

Open the sheet, count the frames across and down, and add an entry to `overrides/sprite_grids.toml` under the **key** -- that is what an override is written against, and it survives the renames a display name goes through. An entry always wins.

| Monster | Key | Sheet | Why not |
| --- | --- | --- | --- |
| Armadillo | `r0b` | `sprite-2-239.png` | no grid divides 372x360 into 25 frames |
| Axolotl | `Pet12` | `sprite-2-183.png` | no grid divides 666x540 into 21 frames |
| Balloonfish | `w7a5` | `sprite-2-227.png` | no grid divides 500x350 into 32 frames |
| Bronze Champion Troll | `T2a` | `sprite-2-231.png` | no grid divides 220x150 into 34 frames |
| Bubba Supreme | `bubbab` | `sprite-2-219.png` | no grid divides 665x420 into 31 frames |
| Eamsy Earl | `w7a3` | `sprite-2-187.png` | no grid divides 420x390 into 27 frames |
| Eggroll | `w7b4` | `sprite-2-214.png` | no grid divides 720x400 into 27 frames |
| Glowfish | `w7b8` | `sprite-2-207.png` | no grid divides 438x384 into 38 frames |
| Gold Champion Ram | `T1c` | `sprite-2-222.png` | no grid divides 425x275 into 23 frames |
| Kelpfish | `w7b6` | `sprite-2-215.png` | no grid divides 560x360 into 38 frames |
| Lucky Slug | `slugG` | `sprite-2-225.png` | no grid divides 450x350 into 22 frames |
| Magni Pufferfin | `w7b10` | `sprite-2-209.png` | no grid divides 840x560 into 43 frames |
| Neonscale | `w7b6b` | `sprite-2-218.png` | no grid divides 330x250 into 38 frames |
| Pirate Deckhand | `w7b11` | `sprite-2-216.png` | no grid divides 425x275 into 32 frames |
| Pufferblob | `w7a8` | `sprite-2-190.png` | no grid divides 570x300 into 32 frames |
| Santa Snake | `snakeR` | `sprite-2-204.png` | no grid divides 660x250 into 21 frames |
| Silver Champion Troll | `T2b` | `sprite-2-232.png` | no grid divides 360x300 into 34 frames |
| Spirit Reindeer | `reindeer` | `sprite-2-184.png` | no grid divides 475x200 into 33 frames |
| Trench Fish | `w7b1` | `sprite-2-212.png` | no grid divides 665x630 into 24 frames |
| Vanillie | `w4b4b` | `sprite-2-223.png` | no grid divides 665x420 into 26 frames |
| Whallamus | `w7e1` | `sprite-2-202.png` | no grid divides 50x30 into 26 frames |

## Cuts that do not look like the ones known to be right

**97 of 198.** Four things are measured against the envelope of the twenty cuts a human had already worked out by hand -- art running off the sides or top of a cell, empty frames, a frame's shape, and one frame far bigger than its neighbours. A cut outside that envelope is worth looking at; it is **not** proof it is wrong, because twenty samples are a narrow base and a genuinely long monster sits outside the shape band while being cut perfectly.

**These are not written.** A monster sliced down the middle looks exactly like a good animation until somebody opens it, so the GIFs are withheld until the cut is vouched for. Look at the sheet, and write its grid into `overrides/sprite_grids.toml` under the key -- or pass `--include-suspect` to see what the detector did.

| Monster | Key | Grid | Frames | Off the edges | Empty | Shape | Spread | What is odd |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| Crystal Cuttlefish | `Crystal6` | 2 x 11 | 21 | 0.71 | 5% | 9.60 | 1.1 | art runs off 0.71 cell edges per frame; 5% of the frames are empty; a frame is 9.60 times as wide as it is tall |
| Fallen Meteor | `Meteor` | 1 x 1 | 1 | 3.00 | 0% | 2.21 | 1.0 | art runs off 3.00 cell edges per frame; a frame is 2.21 times as wide as it is tall |
| Poppy | `poppy` | 4 x 11 | 43 | 1.67 | 2% | 3.50 | 1.3 | art runs off 1.67 cell edges per frame; 2% of the frames are empty; a frame is 3.50 times as wide as it is tall |
| Coralcave Guardian | `w7a12` | 3 x 11 | 32 | 0.75 | 6% | 5.00 | 1.1 | art runs off 0.75 cell edges per frame; 6% of the frames are empty; a frame is 5.00 times as wide as it is tall |
| RIP Tide | `w7d1` | 4 x 10 | 38 | 1.74 | 0% | 3.24 | 1.2 | art runs off 1.74 cell edges per frame; a frame is 3.24 times as wide as it is tall |
| Lazlo | `totem` | 4 x 4 | 14 | 2.21 | 0% | 0.41 | 1.0 | art runs off 2.21 cell edges per frame; a frame is 0.41 times as wide as it is tall |
| Grandfrogger | `frogGR` | 4 x 3 | 11 | 2.36 | 0% | 1.36 | 1.0 | art runs off 2.36 cell edges per frame |
| Santas Little Helper | `w6c2b` | 16 x 2 | 32 | 1.97 | 0% | 0.26 | 1.1 | art runs off 1.97 cell edges per frame; a frame is 0.26 times as wide as it is tall |
| Bronze Champion Ram | `T1a` | 23 x 1 | 23 | 1.74 | 0% | 0.07 | 1.2 | art runs off 1.74 cell edges per frame; a frame is 0.07 times as wide as it is tall |
| Smoke Devil | `w5b5b` | 4 x 7 | 27 | 1.59 | 4% | 2.19 | 1.1 | art runs off 1.59 cell edges per frame; 4% of the frames are empty; a frame is 2.19 times as wide as it is tall |
| Crystal Glunko | `caveD` | 3 x 11 | 33 | 0.82 | 9% | 3.33 | 1.0 | art runs off 0.82 cell edges per frame; 9% of the frames are empty; a frame is 3.33 times as wide as it is tall |
| Verminous | `fm_rat` | 4 x 8 | 31 | 1.55 | 0% | 2.07 | 1.2 | art runs off 1.55 cell edges per frame; a frame is 2.07 times as wide as it is tall |
| Imperial Ogre | `r0c` | 25 x 2 | 33 | 0.00 | 100% | 0.10 | 0.0 | 100% of the frames are empty; a frame is 0.10 times as wide as it is tall |
| Ancientfish | `w7b9` | 4 x 7 | 27 | 1.11 | 4% | 2.62 | 1.1 | art runs off 1.11 cell edges per frame; 4% of the frames are empty; a frame is 2.62 times as wide as it is tall |
| Pirate Underling | `w7b3` | 16 x 2 | 32 | 0.91 | 19% | 0.14 | 1.8 | art runs off 0.91 cell edges per frame; 19% of the frames are empty; a frame is 0.14 times as wide as it is tall; the largest frame is 1.8x the median |
| Doodlefish | `w7a2` | 6 x 6 | 33 | 1.61 | 0% | 1.75 | 1.2 | art runs off 1.61 cell edges per frame |
| Valenslime | `slimeR` | 6 x 5 | 27 | 0.07 | 0% | 1.56 | 3.6 | the largest frame is 3.6x the median |
| Litterfish | `w7a7` | 8 x 5 | 40 | 1.30 | 12% | 1.09 | 1.4 | art runs off 1.30 cell edges per frame; 12% of the frames are empty |
| Coralcave Crab | `w7a11` | 3 x 9 | 26 | 0.58 | 4% | 3.00 | 1.2 | art runs off 0.58 cell edges per frame; 4% of the frames are empty; a frame is 3.00 times as wide as it is tall |
| Penguin | `penguin` | 7 x 6 | 42 | 0.00 | 2% | 1.98 | 3.0 | 2% of the frames are empty; a frame is 1.98 times as wide as it is tall; the largest frame is 3.0x the median |
| Demonblub | `w7a9` | 7 x 5 | 34 | 1.18 | 9% | 1.09 | 1.4 | art runs off 1.18 cell edges per frame; 9% of the frames are empty |
| Shellslug | `w7a4` | 10 x 3 | 30 | 1.13 | 0% | 0.62 | 1.4 | art runs off 1.13 cell edges per frame; a frame is 0.62 times as wide as it is tall |
| Motherlode | `Motherlode` | 1 x 1 | 1 | 0.00 | 100% | 1.20 | 0.0 | 100% of the frames are empty |
| Glunko The Massive | `slimeB` | 7 x 5 | 33 | 0.00 | 100% | 1.12 | 0.0 | 100% of the frames are empty |
| Noble Clam | `w7a6` | 3 x 9 | 26 | 0.62 | 4% | 2.71 | 1.2 | art runs off 0.62 cell edges per frame; 4% of the frames are empty; a frame is 2.71 times as wide as it is tall |
| Potluck | `luckEvent2` | 6 x 5 | 30 | 1.13 | 7% | 1.07 | 1.4 | art runs off 1.13 cell edges per frame; 7% of the frames are empty |
| Jellofish | `w7b5` | 6 x 6 | 33 | 1.18 | 0% | 1.40 | 1.2 | art runs off 1.18 cell edges per frame |
| Abacus Frog | `fm_frog` | 4 x 7 | 27 | 0.96 | 7% | 1.87 | 1.4 | art runs off 0.96 cell edges per frame; 7% of the frames are empty; a frame is 1.87 times as wide as it is tall |
| Equinox Broadbass | `w7a1` | 5 x 6 | 27 | 1.00 | 0% | 1.92 | 1.2 | art runs off 1.00 cell edges per frame; a frame is 1.92 times as wide as it is tall |
| Koi Fish | `w7b1b` | 4 x 6 | 24 | 0.92 | 8% | 1.91 | 1.3 | art runs off 0.92 cell edges per frame; 8% of the frames are empty; a frame is 1.91 times as wide as it is tall |
| Dilapidated Slush | `mini3a` | 4 x 3 | 12 | 1.00 | 0% | 1.19 | 1.2 | art runs off 1.00 cell edges per frame |
| Mantaray | `w7b7` | 10 x 5 | 44 | 0.95 | 5% | 0.92 | 1.5 | art runs off 0.95 cell edges per frame; 5% of the frames are empty |
| Frog Nest | `frogNest` | 3 x 3 | 8 | 1.00 | 0% | 1.36 | 1.1 | art runs off 1.00 cell edges per frame |
| Pipsqueak | `r0d` | 6 x 6 | 36 | 0.67 | 8% | 2.12 | 1.3 | art runs off 0.67 cell edges per frame; 8% of the frames are empty; a frame is 2.12 times as wide as it is tall |
| Silver Champion Ram | `T1b` | 4 x 6 | 23 | 0.87 | 9% | 1.34 | 1.0 | art runs off 0.87 cell edges per frame; 9% of the frames are empty |
| Rat | `ratB` | 5 x 5 | 25 | 0.00 | 0% | 2.81 | 1.2 | a frame is 2.81 times as wide as it is tall |
| Large Fish | `FishBig` | 3 x 2 | 6 | 0.83 | 0% | 1.68 | 1.0 | art runs off 0.83 cell edges per frame |
| Bin Goosey | `fm_goose` | 6 x 6 | 34 | 0.79 | 3% | 1.00 | 1.1 | art runs off 0.79 cell edges per frame; 3% of the frames are empty |
| Bubba the Seal | `bubba` | 5 x 6 | 30 | 0.67 | 13% | 1.40 | 1.1 | art runs off 0.67 cell edges per frame; 13% of the frames are empty |
| Lava Slimer | `frogR` | 5 x 5 | 24 | 0.00 | 0% | 2.70 | 1.1 | a frame is 2.70 times as wide as it is tall |
| Gigafrog | `frogBIG` | 6 x 5 | 27 | 0.00 | 0% | 1.72 | 2.5 | the largest frame is 2.5x the median |
| Crawler | `w5c1` | 5 x 5 | 22 | 0.09 | 0% | 2.00 | 2.1 | a frame is 2.00 times as wide as it is tall; the largest frame is 2.1x the median |
| Ghost (sprite-2-132) | `ghost` | 5 x 4 | 19 | 0.68 | 0% | 0.98 | 1.5 | art runs off 0.68 cell edges per frame |
| Octodar | `w4c2` | 6 x 6 | 31 | 0.00 | 0% | 2.50 | 1.3 | a frame is 2.50 times as wide as it is tall |
| Suggma | `w5a1` | 5 x 5 | 22 | 0.05 | 0% | 2.41 | 1.6 | a frame is 2.41 times as wide as it is tall; the largest frame is 1.6x the median |
| Chromatium Frog | `frogW` | 5 x 4 | 17 | 0.00 | 0% | 2.40 | 1.5 | a frame is 2.40 times as wide as it is tall |
| Magician Grub | `r0a` | 6 x 5 | 30 | 0.60 | 0% | 0.86 | 1.2 | art runs off 0.60 cell edges per frame |
| Wood Mushroom | `mushW` | 5 x 5 | 24 | 0.00 | 0% | 1.20 | 2.2 | the largest frame is 2.2x the median |
| Purp Mushroom | `mushP` | 6 x 5 | 26 | 0.19 | 0% | 1.36 | 2.1 | the largest frame is 2.1x the median |
| Healing Rune | `rockG` | 3 x 2 | 6 | 0.50 | 0% | 1.24 | 1.2 | art runs off 0.50 cell edges per frame |
| Shielding Rune | `rockB` | 3 x 2 | 6 | 0.50 | 0% | 1.24 | 1.2 | art runs off 0.50 cell edges per frame |
| Skeleton Rune | `rockS` | 3 x 2 | 6 | 0.50 | 0% | 1.24 | 1.2 | art runs off 0.50 cell edges per frame |
| Prehistrium | `Prehistrium` | 1 x 1 | 1 | 0.00 | 0% | 2.16 | 1.0 | a frame is 2.16 times as wide as it is tall |
| Mafioso | `coconut` | 6 x 6 | 36 | 0.06 | 0% | 2.14 | 1.4 | a frame is 2.14 times as wide as it is tall |
| Sand Giant | `sandgiant` | 6 x 6 | 35 | 0.03 | 3% | 2.08 | 1.4 | 3% of the frames are empty; a frame is 2.08 times as wide as it is tall |
| Sir Stache | `stache` | 6 x 5 | 26 | 0.00 | 0% | 1.36 | 1.9 | the largest frame is 1.9x the median |
| Purgatory Stalker | `w5b2` | 5 x 4 | 19 | 0.21 | 0% | 0.87 | 1.8 | the largest frame is 1.8x the median |
| Soda Can | `w4b2` | 6 x 5 | 28 | 0.04 | 0% | 1.00 | 1.8 | the largest frame is 1.8x the median |
| Slime | `slimeG` | 5 x 4 | 19 | 0.11 | 0% | 2.00 | 1.2 | a frame is 2.00 times as wide as it is tall |
| Mamooth | `mamoth` | 6 x 5 | 26 | 0.00 | 0% | 2.00 | 1.2 | a frame is 2.00 times as wide as it is tall |
| Quenchie | `glass` | 7 x 6 | 40 | 0.12 | 0% | 1.41 | 1.8 | the largest frame is 1.8x the median |
| Wickerlight Spirit | `w6b2b` | 6 x 5 | 30 | 0.00 | 13% | 1.17 | 1.1 | 13% of the frames are empty |
| Mashed Potato | `potato` | 6 x 6 | 31 | 0.10 | 0% | 1.09 | 1.8 | the largest frame is 1.8x the median |
| Ice Ball | `Iceball` | 5 x 4 | 20 | 0.20 | 0% | 0.71 | 1.7 | a frame is 0.71 times as wide as it is tall; the largest frame is 1.7x the median |
| Pincermin | `pincermin` | 5 x 5 | 21 | 0.05 | 0% | 0.73 | 1.7 | a frame is 0.73 times as wide as it is tall; the largest frame is 1.7x the median |
| Poisonic Frog | `frogP` | 5 x 5 | 21 | 0.00 | 0% | 1.75 | 1.8 | the largest frame is 1.8x the median |
| Cryosnake | `snakeB` | 5 x 5 | 23 | 0.00 | 0% | 1.94 | 1.2 | a frame is 1.94 times as wide as it is tall |
| Stiltmole | `w5a5` | 5 x 5 | 22 | 0.09 | 0% | 0.66 | 1.2 | a frame is 0.66 times as wide as it is tall |
| Crystal Capybara | `Crystal4` | 5 x 5 | 22 | 0.09 | 0% | 0.66 | 1.1 | a frame is 0.66 times as wide as it is tall |
| Dog | `Pet9` | 4 x 4 | 15 | 0.00 | 0% | 1.59 | 1.8 | the largest frame is 1.8x the median |
| Bloque | `bloque` | 6 x 5 | 26 | 0.08 | 0% | 1.90 | 1.4 | a frame is 1.90 times as wide as it is tall |
| Gold Champion Troll | `T2c` | 6 x 6 | 34 | 0.00 | 9% | 0.90 | 1.1 | 9% of the frames are empty |
| Bop Box | `speaker` | 6 x 6 | 32 | 0.06 | 0% | 1.06 | 1.7 | the largest frame is 1.7x the median |
| King Frog | `frogY` | 5 x 4 | 20 | 0.00 | 0% | 1.90 | 1.2 | a frame is 1.90 times as wide as it is tall |
| Sand Castle | `sandcastle` | 6 x 5 | 26 | 0.12 | 0% | 1.88 | 1.2 | a frame is 1.88 times as wide as it is tall |
| Dreadnaught Captain | `w7b12` | 6 x 5 | 29 | 0.00 | 7% | 1.60 | 1.3 | 7% of the frames are empty |
| Frog | `frogG` | 5 x 4 | 20 | 0.00 | 0% | 1.87 | 1.5 | a frame is 1.87 times as wide as it is tall |
| Glimbo | `w7b3b` | 6 x 6 | 33 | 0.00 | 6% | 1.33 | 1.2 | 6% of the frames are empty |
| Lampar | `w5b4` | 5 x 5 | 24 | 0.00 | 0% | 0.73 | 1.5 | a frame is 0.73 times as wide as it is tall |
| Snakenhotep | `snakeZ` | 5 x 4 | 17 | 0.00 | 0% | 0.73 | 1.0 | a frame is 0.73 times as wide as it is tall |
| Cactopunk | `cactus` | 5 x 5 | 22 | 0.18 | 0% | 0.74 | 1.2 | a frame is 0.74 times as wide as it is tall |
| Baby Boa | `snakeG` | 5 x 5 | 21 | 0.00 | 0% | 1.84 | 1.4 | a frame is 1.84 times as wide as it is tall |
| Shell Snake | `snakeY` | 5 x 5 | 22 | 0.00 | 0% | 1.84 | 1.4 | a frame is 1.84 times as wide as it is tall |
| Bored Bean | `beanG` | 5 x 5 | 25 | 0.00 | 0% | 1.84 | 1.2 | a frame is 1.84 times as wide as it is tall |
| Ghost (sprite-2-63) | `ghost` | 5 x 5 | 25 | 0.00 | 4% | 1.35 | 1.1 | 4% of the frames are empty |
| Nutto | `acorn` | 5 x 5 | 21 | 0.05 | 0% | 1.82 | 1.2 | a frame is 1.82 times as wide as it is tall |
| Crescent Spud | `potatoB` | 6 x 6 | 31 | 0.10 | 0% | 1.09 | 1.7 | the largest frame is 1.7x the median |
| Domeo Magmus | `mini5a` | 4 x 4 | 15 | 0.27 | 0% | 1.18 | 1.1 | art runs off 0.27 cell edges per frame |
| Demented Spiritlord | `mini6a` | 4 x 4 | 15 | 0.27 | 0% | 1.20 | 1.0 | art runs off 0.27 cell edges per frame |
| Stilted Seeker | `w4c4` | 7 x 6 | 37 | 0.11 | 0% | 1.56 | 1.6 | the largest frame is 1.6x the median |
| Demon Hound | `caveA` | 7 x 6 | 37 | 0.00 | 0% | 1.24 | 1.6 | the largest frame is 1.6x the median |
| Squirrel | `Pet0` | 5 x 5 | 21 | 0.00 | 0% | 1.78 | 1.2 | a frame is 1.78 times as wide as it is tall |
| Whale | `Pet4` | 5 x 4 | 20 | 0.10 | 0% | 1.78 | 1.3 | a frame is 1.78 times as wide as it is tall |
| Thermister | `thermostat` | 6 x 6 | 36 | 0.00 | 0% | 1.00 | 1.6 | the largest frame is 1.6x the median |
| Ice Guard | `iceknight` | 4 x 4 | 16 | 0.25 | 0% | 0.90 | 1.0 | art runs off 0.25 cell edges per frame |
| Mutated Mush | `mini4a` | 4 x 4 | 16 | 0.25 | 0% | 1.55 | 1.2 | art runs off 0.25 cell edges per frame |
| Tremor Wurm | `w5c2` | 5 x 4 | 18 | 0.00 | 0% | 1.76 | 1.1 | a frame is 1.76 times as wide as it is tall |

## Cut by hand

Nothing yet -- every grid so far came out of the picture.

## Cut automatically (198)

| Monster | Key | Grid |
| --- | --- | --- |
| Abacus Frog | `fm_frog` | 4 x 7 |
| Ancient Golem | `caveC` | 7 x 6 |
| Ancientfish | `w7b9` | 4 x 7 |
| Baba Yaga | `babayaga` | 6 x 5 |
| Baby Boa | `snakeG` | 5 x 5 |
| Baby Troll | `w6a4` | 6 x 6 |
| Bamboo Spirit | `w6b1` | 6 x 6 |
| Beefie | `steakR` | 5 x 5 |
| Biggie Hours | `babaHour` | 6 x 6 |
| Biggole Mole | `w5b6` | 5 x 5 |
| Biggole Wurm | `w4b5` | 5 x 4 |
| Bin Goosey | `fm_goose` | 6 x 6 |
| Bloodbone | `skele2` | 6 x 6 |
| Bloque | `bloque` | 6 x 5 |
| Boop | `poopD` | 5 x 4 |
| Bop Box | `speaker` | 6 x 6 |
| Bored Bean | `beanG` | 5 x 5 |
| Bronze Champion Ram | `T1a` | 23 x 1 |
| Bubba the Seal | `bubba` | 5 x 6 |
| Bunny | `CritterCard7` | 5 x 4 |
| Cactopunk | `cactus` | 5 x 5 |
| Carrotman | `carrotO` | 5 x 5 |
| Ceramic Spirit | `w6c1` | 6 x 6 |
| Cheese Nub | `w5a4` | 5 x 5 |
| Chippy | `Pet5` | 5 x 5 |
| Choccie | `w4b4` | 6 x 5 |
| Chromatium Frog | `frogW` | 5 x 4 |
| Citringe | `w5b3` | 6 x 5 |
| Clammie | `w4c1` | 6 x 5 |
| Cool Bird | `Pet10` | 6 x 5 |
| Copper | `Copper` | 3 x 2 |
| Coralcave Crab | `w7a11` | 3 x 9 |
| Coralcave Guardian | `w7a12` | 3 x 11 |
| Crabcake | `crabcake` | 5 x 5 |
| Crawler | `w5c1` | 5 x 5 |
| Crescent Spud | `potatoB` | 6 x 6 |
| Cryosnake | `snakeB` | 5 x 5 |
| Crystal Candalight | `Crystal5` | 5 x 5 |
| Crystal Capybara | `Crystal4` | 5 x 5 |
| Crystal Carrot | `Crystal0` | 5 x 5 |
| Crystal Cattle | `Crystal2` | 6 x 6 |
| Crystal Crabal | `Crystal1` | 6 x 5 |
| Crystal Custard | `Crystal3` | 5 x 5 |
| Crystal Cuttlefish | `Crystal6` | 2 x 11 |
| Crystal Glunko | `caveD` | 3 x 11 |
| Dedotated Ram | `ram` | 5 x 5 |
| Demented Spiritlord | `mini6a` | 4 x 4 |
| Dementia | `Dementia` | 3 x 2 |
| Demon Genie | `demonP` | 7 x 7 |
| Demon Hound | `caveA` | 7 x 6 |
| Demonblub | `w7a9` | 7 x 5 |
| Dig Doug | `shovelR` | 6 x 6 |
| Dilapidated Slush | `mini3a` | 4 x 3 |
| Dog | `Pet9` | 4 x 4 |
| Domeo Magmus | `mini5a` | 4 x 4 |
| Donut | `w4a3` | 6 x 5 |
| Doodlefish | `w7a2` | 6 x 6 |
| Dr Defecaus | `poopBig` | 5 x 4 |
| Dreadlo | `Dreadlo` | 3 x 2 |
| Dreadnaught Captain | `w7b12` | 6 x 5 |
| Eldritch Croaker | `frogGG` | 5 x 5 |
| Equinox Broadbass | `w7a1` | 5 x 6 |
| Fallen Meteor | `Meteor` | 1 x 1 |
| Fire Spirit | `w5b5` | 6 x 5 |
| Flombeige | `w4c3` | 6 x 5 |
| Floofie | `sheepB` | 7 x 6 |
| Flying Worm | `w4b1` | 6 x 5 |
| Frog | `frogG` | 5 x 4 |
| Frog Nest | `frogNest` | 3 x 3 |
| Frost Flake | `flake` | 6 x 5 |
| Gelatinous Cuboid | `w4b3` | 6 x 5 |
| Ghost (sprite-2-132) | `ghost` | 5 x 4 |
| Ghost (sprite-2-63) | `ghost` | 5 x 5 |
| Gigafrog | `frogBIG` | 6 x 5 |
| Glaciaxus | `iceBossZ` | 4 x 4 |
| Glimbo | `w7b3b` | 6 x 6 |
| Globohopper | `frogD` | 5 x 5 |
| Gloomie Mushroom | `caveB` | 6 x 6 |
| Glublin | `goblinG` | 5 x 5 |
| Glunko Supreme | `slimeBz` | 6 x 6 |
| Glunko The Massive | `slimeB` | 7 x 5 |
| Godshard | `Godshard` | 3 x 2 |
| Gold | `Gold` | 3 x 2 |
| Gold Champion Troll | `T2c` | 6 x 6 |
| Grandfrogger | `frogGR` | 4 x 3 |
| Green Mushroom | `mushG` | 4 x 4 |
| Grumblo | `rocky` | 5 x 4 |
| Healing Rune | `rockG` | 3 x 2 |
| Hedgehog | `Pet11` | 5 x 5 |
| Ice Ball | `Iceball` | 5 x 4 |
| Ice Guard | `iceknight` | 4 x 4 |
| Imperial Ogre | `r0c` | 25 x 2 |
| Iron | `Iron` | 3 x 2 |
| Jellofish | `w7b5` | 6 x 6 |
| King Doot | `babaMummy` | 6 x 5 |
| King Frog | `frogY` | 5 x 4 |
| Koi Fish | `w7b1b` | 4 x 6 |
| Lampar | `w5b4` | 5 x 5 |
| Lantern Spirit | `w6b2` | 6 x 5 |
| Large Fish | `FishBig` | 3 x 2 |
| Lava Slimer | `frogR` | 5 x 5 |
| Lazlo | `totem` | 4 x 4 |
| Leek Spirit | `w6b4` | 6 x 6 |
| Litterfish | `w7a7` | 8 x 5 |
| Lustre | `Lustre` | 3 x 2 |
| Maccie | `w5a2` | 5 x 5 |
| Mafioso | `coconut` | 6 x 6 |
| Magician Grub | `r0a` | 6 x 5 |
| Mallay | `Pet3` | 5 x 4 |
| Mama Troll | `w6b3` | 7 x 7 |
| Mamooth | `mamoth` | 6 x 5 |
| Mantaray | `w7b7` | 10 x 5 |
| Marble | `Marble` | 1 x 1 |
| Mashed Potato | `potato` | 6 x 6 |
| Mechanical Mouse | `Pet7` | 6 x 5 |
| Medium Fish | `FishMed` | 3 x 3 |
| Mimic | `mimicA` | 6 x 6 |
| Minichief Spirit | `w6d2` | 5 x 5 |
| Mister Brightside | `w5a3` | 6 x 5 |
| Molti | `w5b1` | 5 x 5 |
| Moonmoon | `moonman` | 6 x 5 |
| Motherlode | `Motherlode` | 1 x 1 |
| Mr Blueberry | `crabcakeB` | 5 x 5 |
| Mr Pig | `Pet1` | 5 x 5 |
| Mutated Mush | `mini4a` | 4 x 4 |
| Neyeptune | `eye` | 6 x 5 |
| Noble Clam | `w7a6` | 3 x 9 |
| Nutto | `acorn` | 5 x 5 |
| Octodar | `w4c2` | 6 x 6 |
| Panda | `Pet8` | 5 x 4 |
| Penguin | `penguin` | 7 x 6 |
| Pincermin | `pincermin` | 5 x 5 |
| Pipsqueak | `r0d` | 6 x 6 |
| Pirate Underling | `w7b3` | 16 x 2 |
| Plasti Doug | `shovelY` | 6 x 6 |
| Plat | `Plat` | 3 x 2 |
| Poisonic Frog | `frogP` | 5 x 5 |
| Poop | `poopSmall` | 4 x 4 |
| Poppy | `poppy` | 4 x 11 |
| Potluck | `luckEvent2` | 6 x 5 |
| Prehistrium | `Prehistrium` | 1 x 1 |
| Purgatory Stalker | `w5b2` | 5 x 4 |
| Purp Mushroom | `mushP` | 6 x 5 |
| Quenchie | `glass` | 7 x 6 |
| RIP Tide | `w7d1` | 4 x 10 |
| Rat | `ratB` | 5 x 5 |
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
| Sand Castle | `sandcastle` | 6 x 5 |
| Sand Giant | `sandgiant` | 6 x 6 |
| Sandy Pot | `jarSand` | 5 x 5 |
| Santas Little Helper | `w6c2b` | 16 x 2 |
| Sheepie | `sheep` | 7 x 6 |
| Shell Snake | `snakeY` | 5 x 5 |
| Shellslug | `w7a4` | 10 x 3 |
| Shielding Rune | `rockB` | 3 x 2 |
| Silver Champion Ram | `T1b` | 4 x 6 |
| Sir Stache | `stache` | 6 x 5 |
| Skeleton Rune | `rockS` | 3 x 2 |
| Skydoggie Spirit | `w6c2` | 6 x 6 |
| Slime | `slimeG` | 5 x 4 |
| Small Fish | `FishSmall` | 3 x 2 |
| Smoke Devil | `w5b5b` | 4 x 7 |
| Snakenhotep | `snakeZ` | 5 x 4 |
| Snelbie | `snailZ` | 7 x 6 |
| Snowman | `snowball` | 6 x 5 |
| Soda Can | `w4b2` | 6 x 5 |
| Spearfish | `w7a10` | 6 x 5 |
| Sprout Spirit | `w6a1` | 6 x 5 |
| Squirrel | `Pet0` | 5 x 5 |
| Starfire | `Starfire` | 3 x 2 |
| Stilted Seeker | `w4c4` | 7 x 6 |
| Stiltmole | `w5a5` | 5 x 5 |
| Suggma | `w5a1` | 5 x 5 |
| TV | `w4a2` | 6 x 5 |
| Target | `target` | 5 x 5 |
| Thermister | `thermostat` | 6 x 6 |
| Tremor Wurm | `w5c2` | 5 x 4 |
| Tyson | `steak` | 5 x 5 |
| Valenslime | `slimeR` | 6 x 5 |
| Verminous | `fm_rat` | 4 x 8 |
| Void | `Void` | 3 x 2 |
| Walking Stick | `branch` | 5 x 5 |
| Whale | `Pet4` | 5 x 4 |
| Wickerlight Spirit | `w6b2b` | 6 x 5 |
| Wild Boar | `Pet2` | 5 x 5 |
| Wode Board | `plank` | 6 x 6 |
| Wood Mushroom | `mushW` | 5 x 5 |
| Woodlin Spirit | `w6a5` | 6 x 5 |
| Xylobone | `skele` | 6 x 6 |

