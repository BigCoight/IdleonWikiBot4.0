# How each sprite sheet is cut

Generated from `1.20a` by `python -m idleonwikibot sprites --report`.

**198 sheets have a grid** -- 198 worked out from the picture, 0 written down by hand in `overrides/sprite_grids.toml`. **21 do not**, and those are cut into nothing rather than cut wrongly.

Of the ones that were cut, **101 came out clean** and **97 did not look like the cuts known to be right**. Those are listed below, worst first.

The game does not ship the grid. It ships the sheet and the frame count, and the rest is worked out from the picture: the cells past the last frame have to be empty, which refuses almost every wrong answer. Checked against the twenty grids somebody had previously counted by hand for these same sheets -- 20 of 20.

## Still to work out

Open the sheet, count the frames across and down, and add an entry to `overrides/sprite_grids.toml`. An entry always wins.

| Monster | Why not |
| --- | --- |
| `sprite-2-183.png` | no grid divides 666x540 into 21 frames |
| `sprite-2-184.png` | no grid divides 475x200 into 33 frames |
| `sprite-2-187.png` | no grid divides 420x390 into 27 frames |
| `sprite-2-190.png` | no grid divides 570x300 into 32 frames |
| `sprite-2-202.png` | no grid divides 50x30 into 26 frames |
| `sprite-2-204.png` | no grid divides 660x250 into 21 frames |
| `sprite-2-207.png` | no grid divides 438x384 into 38 frames |
| `sprite-2-209.png` | no grid divides 840x560 into 43 frames |
| `sprite-2-212.png` | no grid divides 665x630 into 24 frames |
| `sprite-2-214.png` | no grid divides 720x400 into 27 frames |
| `sprite-2-215.png` | no grid divides 560x360 into 38 frames |
| `sprite-2-216.png` | no grid divides 425x275 into 32 frames |
| `sprite-2-218.png` | no grid divides 330x250 into 38 frames |
| `sprite-2-219.png` | no grid divides 665x420 into 31 frames |
| `sprite-2-222.png` | no grid divides 425x275 into 23 frames |
| `sprite-2-223.png` | no grid divides 665x420 into 26 frames |
| `sprite-2-225.png` | no grid divides 450x350 into 22 frames |
| `sprite-2-227.png` | no grid divides 500x350 into 32 frames |
| `sprite-2-231.png` | no grid divides 220x150 into 34 frames |
| `sprite-2-232.png` | no grid divides 360x300 into 34 frames |
| `sprite-2-239.png` | no grid divides 372x360 into 25 frames |

## Cuts that do not look like the ones known to be right

**97 of 198.** Four things are measured against the envelope of the twenty cuts a human had already worked out by hand -- art running off the sides or top of a cell, empty frames, a frame's shape, and one frame far bigger than its neighbours. A cut outside that envelope is worth looking at; it is **not** proof it is wrong, because twenty samples are a narrow base and a genuinely long monster sits outside the shape band while being cut perfectly.

The GIFs are written either way. Look at the sheet, and if the cut is wrong write the grid into `overrides/sprite_grids.toml`.

| Monster | Grid | Frame | Off the edges | Empty | Shape | Spread | What is odd |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| Crystal Cuttlefish | 2 x 11 | 21 frames | 0.71 | 5% | 9.60 | 1.1 | art runs off 0.71 cell edges per frame; 5% of the frames are empty; a frame is 9.60 times as wide as it is tall |
| Fallen Meteor | 1 x 1 | 1 frames | 3.00 | 0% | 2.21 | 1.0 | art runs off 3.00 cell edges per frame; a frame is 2.21 times as wide as it is tall |
| Poppy | 4 x 11 | 43 frames | 1.67 | 2% | 3.50 | 1.3 | art runs off 1.67 cell edges per frame; 2% of the frames are empty; a frame is 3.50 times as wide as it is tall |
| Coralcave Guardian | 3 x 11 | 32 frames | 0.75 | 6% | 5.00 | 1.1 | art runs off 0.75 cell edges per frame; 6% of the frames are empty; a frame is 5.00 times as wide as it is tall |
| RIP Tide | 4 x 10 | 38 frames | 1.74 | 0% | 3.24 | 1.2 | art runs off 1.74 cell edges per frame; a frame is 3.24 times as wide as it is tall |
| Lazlo | 4 x 4 | 14 frames | 2.21 | 0% | 0.41 | 1.0 | art runs off 2.21 cell edges per frame; a frame is 0.41 times as wide as it is tall |
| Grandfrogger | 4 x 3 | 11 frames | 2.36 | 0% | 1.36 | 1.0 | art runs off 2.36 cell edges per frame |
| Santas Little Helper | 16 x 2 | 32 frames | 1.97 | 0% | 0.26 | 1.1 | art runs off 1.97 cell edges per frame; a frame is 0.26 times as wide as it is tall |
| Bronze Champion Ram | 23 x 1 | 23 frames | 1.74 | 0% | 0.07 | 1.2 | art runs off 1.74 cell edges per frame; a frame is 0.07 times as wide as it is tall |
| Smoke Devil | 4 x 7 | 27 frames | 1.59 | 4% | 2.19 | 1.1 | art runs off 1.59 cell edges per frame; 4% of the frames are empty; a frame is 2.19 times as wide as it is tall |
| Crystal Glunko | 3 x 11 | 33 frames | 0.82 | 9% | 3.33 | 1.0 | art runs off 0.82 cell edges per frame; 9% of the frames are empty; a frame is 3.33 times as wide as it is tall |
| Verminous | 4 x 8 | 31 frames | 1.55 | 0% | 2.07 | 1.2 | art runs off 1.55 cell edges per frame; a frame is 2.07 times as wide as it is tall |
| Imperial Ogre | 25 x 2 | 33 frames | 0.00 | 100% | 0.10 | 0.0 | 100% of the frames are empty; a frame is 0.10 times as wide as it is tall |
| Ancientfish | 4 x 7 | 27 frames | 1.11 | 4% | 2.62 | 1.1 | art runs off 1.11 cell edges per frame; 4% of the frames are empty; a frame is 2.62 times as wide as it is tall |
| Pirate Underling | 16 x 2 | 32 frames | 0.91 | 19% | 0.14 | 1.8 | art runs off 0.91 cell edges per frame; 19% of the frames are empty; a frame is 0.14 times as wide as it is tall; the largest frame is 1.8x the median |
| Doodlefish | 6 x 6 | 33 frames | 1.61 | 0% | 1.75 | 1.2 | art runs off 1.61 cell edges per frame |
| Valenslime | 6 x 5 | 27 frames | 0.07 | 0% | 1.56 | 3.6 | the largest frame is 3.6x the median |
| Litterfish | 8 x 5 | 40 frames | 1.30 | 12% | 1.09 | 1.4 | art runs off 1.30 cell edges per frame; 12% of the frames are empty |
| Coralcave Crab | 3 x 9 | 26 frames | 0.58 | 4% | 3.00 | 1.2 | art runs off 0.58 cell edges per frame; 4% of the frames are empty; a frame is 3.00 times as wide as it is tall |
| Penguin | 7 x 6 | 42 frames | 0.00 | 2% | 1.98 | 3.0 | 2% of the frames are empty; a frame is 1.98 times as wide as it is tall; the largest frame is 3.0x the median |
| Demonblub | 7 x 5 | 34 frames | 1.18 | 9% | 1.09 | 1.4 | art runs off 1.18 cell edges per frame; 9% of the frames are empty |
| Shellslug | 10 x 3 | 30 frames | 1.13 | 0% | 0.62 | 1.4 | art runs off 1.13 cell edges per frame; a frame is 0.62 times as wide as it is tall |
| Motherlode | 1 x 1 | 1 frames | 0.00 | 100% | 1.20 | 0.0 | 100% of the frames are empty |
| Glunko The Massive | 7 x 5 | 33 frames | 0.00 | 100% | 1.12 | 0.0 | 100% of the frames are empty |
| Noble Clam | 3 x 9 | 26 frames | 0.62 | 4% | 2.71 | 1.2 | art runs off 0.62 cell edges per frame; 4% of the frames are empty; a frame is 2.71 times as wide as it is tall |
| Potluck | 6 x 5 | 30 frames | 1.13 | 7% | 1.07 | 1.4 | art runs off 1.13 cell edges per frame; 7% of the frames are empty |
| Jellofish | 6 x 6 | 33 frames | 1.18 | 0% | 1.40 | 1.2 | art runs off 1.18 cell edges per frame |
| Abacus Frog | 4 x 7 | 27 frames | 0.96 | 7% | 1.87 | 1.4 | art runs off 0.96 cell edges per frame; 7% of the frames are empty; a frame is 1.87 times as wide as it is tall |
| Equinox Broadbass | 5 x 6 | 27 frames | 1.00 | 0% | 1.92 | 1.2 | art runs off 1.00 cell edges per frame; a frame is 1.92 times as wide as it is tall |
| Koi Fish | 4 x 6 | 24 frames | 0.92 | 8% | 1.91 | 1.3 | art runs off 0.92 cell edges per frame; 8% of the frames are empty; a frame is 1.91 times as wide as it is tall |
| Dilapidated Slush | 4 x 3 | 12 frames | 1.00 | 0% | 1.19 | 1.2 | art runs off 1.00 cell edges per frame |
| Mantaray | 10 x 5 | 44 frames | 0.95 | 5% | 0.92 | 1.5 | art runs off 0.95 cell edges per frame; 5% of the frames are empty |
| Frog Nest | 3 x 3 | 8 frames | 1.00 | 0% | 1.36 | 1.1 | art runs off 1.00 cell edges per frame |
| Pipsqueak | 6 x 6 | 36 frames | 0.67 | 8% | 2.12 | 1.3 | art runs off 0.67 cell edges per frame; 8% of the frames are empty; a frame is 2.12 times as wide as it is tall |
| Silver Champion Ram | 4 x 6 | 23 frames | 0.87 | 9% | 1.34 | 1.0 | art runs off 0.87 cell edges per frame; 9% of the frames are empty |
| Rat | 5 x 5 | 25 frames | 0.00 | 0% | 2.81 | 1.2 | a frame is 2.81 times as wide as it is tall |
| Large Fish | 3 x 2 | 6 frames | 0.83 | 0% | 1.68 | 1.0 | art runs off 0.83 cell edges per frame |
| Bin Goosey | 6 x 6 | 34 frames | 0.79 | 3% | 1.00 | 1.1 | art runs off 0.79 cell edges per frame; 3% of the frames are empty |
| Bubba the Seal | 5 x 6 | 30 frames | 0.67 | 13% | 1.40 | 1.1 | art runs off 0.67 cell edges per frame; 13% of the frames are empty |
| Lava Slimer | 5 x 5 | 24 frames | 0.00 | 0% | 2.70 | 1.1 | a frame is 2.70 times as wide as it is tall |
| Gigafrog | 6 x 5 | 27 frames | 0.00 | 0% | 1.72 | 2.5 | the largest frame is 2.5x the median |
| Crawler | 5 x 5 | 22 frames | 0.09 | 0% | 2.00 | 2.1 | a frame is 2.00 times as wide as it is tall; the largest frame is 2.1x the median |
| Ghost (sprite-2-132) | 5 x 4 | 19 frames | 0.68 | 0% | 0.98 | 1.5 | art runs off 0.68 cell edges per frame |
| Octodar | 6 x 6 | 31 frames | 0.00 | 0% | 2.50 | 1.3 | a frame is 2.50 times as wide as it is tall |
| Suggma | 5 x 5 | 22 frames | 0.05 | 0% | 2.41 | 1.6 | a frame is 2.41 times as wide as it is tall; the largest frame is 1.6x the median |
| Chromatium Frog | 5 x 4 | 17 frames | 0.00 | 0% | 2.40 | 1.5 | a frame is 2.40 times as wide as it is tall |
| Magician Grub | 6 x 5 | 30 frames | 0.60 | 0% | 0.86 | 1.2 | art runs off 0.60 cell edges per frame |
| Wood Mushroom | 5 x 5 | 24 frames | 0.00 | 0% | 1.20 | 2.2 | the largest frame is 2.2x the median |
| Purp Mushroom | 6 x 5 | 26 frames | 0.19 | 0% | 1.36 | 2.1 | the largest frame is 2.1x the median |
| Healing Rune | 3 x 2 | 6 frames | 0.50 | 0% | 1.24 | 1.2 | art runs off 0.50 cell edges per frame |
| Shielding Rune | 3 x 2 | 6 frames | 0.50 | 0% | 1.24 | 1.2 | art runs off 0.50 cell edges per frame |
| Skeleton Rune | 3 x 2 | 6 frames | 0.50 | 0% | 1.24 | 1.2 | art runs off 0.50 cell edges per frame |
| Prehistrium | 1 x 1 | 1 frames | 0.00 | 0% | 2.16 | 1.0 | a frame is 2.16 times as wide as it is tall |
| Mafioso | 6 x 6 | 36 frames | 0.06 | 0% | 2.14 | 1.4 | a frame is 2.14 times as wide as it is tall |
| Sand Giant | 6 x 6 | 35 frames | 0.03 | 3% | 2.08 | 1.4 | 3% of the frames are empty; a frame is 2.08 times as wide as it is tall |
| Sir Stache | 6 x 5 | 26 frames | 0.00 | 0% | 1.36 | 1.9 | the largest frame is 1.9x the median |
| Purgatory Stalker | 5 x 4 | 19 frames | 0.21 | 0% | 0.87 | 1.8 | the largest frame is 1.8x the median |
| Soda Can | 6 x 5 | 28 frames | 0.04 | 0% | 1.00 | 1.8 | the largest frame is 1.8x the median |
| Slime | 5 x 4 | 19 frames | 0.11 | 0% | 2.00 | 1.2 | a frame is 2.00 times as wide as it is tall |
| Mamooth | 6 x 5 | 26 frames | 0.00 | 0% | 2.00 | 1.2 | a frame is 2.00 times as wide as it is tall |
| Quenchie | 7 x 6 | 40 frames | 0.12 | 0% | 1.41 | 1.8 | the largest frame is 1.8x the median |
| Wickerlight Spirit | 6 x 5 | 30 frames | 0.00 | 13% | 1.17 | 1.1 | 13% of the frames are empty |
| Mashed Potato | 6 x 6 | 31 frames | 0.10 | 0% | 1.09 | 1.8 | the largest frame is 1.8x the median |
| Ice Ball | 5 x 4 | 20 frames | 0.20 | 0% | 0.71 | 1.7 | a frame is 0.71 times as wide as it is tall; the largest frame is 1.7x the median |
| Pincermin | 5 x 5 | 21 frames | 0.05 | 0% | 0.73 | 1.7 | a frame is 0.73 times as wide as it is tall; the largest frame is 1.7x the median |
| Poisonic Frog | 5 x 5 | 21 frames | 0.00 | 0% | 1.75 | 1.8 | the largest frame is 1.8x the median |
| Cryosnake | 5 x 5 | 23 frames | 0.00 | 0% | 1.94 | 1.2 | a frame is 1.94 times as wide as it is tall |
| Stiltmole | 5 x 5 | 22 frames | 0.09 | 0% | 0.66 | 1.2 | a frame is 0.66 times as wide as it is tall |
| Crystal Capybara | 5 x 5 | 22 frames | 0.09 | 0% | 0.66 | 1.1 | a frame is 0.66 times as wide as it is tall |
| Dog | 4 x 4 | 15 frames | 0.00 | 0% | 1.59 | 1.8 | the largest frame is 1.8x the median |
| Bloque | 6 x 5 | 26 frames | 0.08 | 0% | 1.90 | 1.4 | a frame is 1.90 times as wide as it is tall |
| Gold Champion Troll | 6 x 6 | 34 frames | 0.00 | 9% | 0.90 | 1.1 | 9% of the frames are empty |
| Bop Box | 6 x 6 | 32 frames | 0.06 | 0% | 1.06 | 1.7 | the largest frame is 1.7x the median |
| King Frog | 5 x 4 | 20 frames | 0.00 | 0% | 1.90 | 1.2 | a frame is 1.90 times as wide as it is tall |
| Sand Castle | 6 x 5 | 26 frames | 0.12 | 0% | 1.88 | 1.2 | a frame is 1.88 times as wide as it is tall |
| Dreadnaught Captain | 6 x 5 | 29 frames | 0.00 | 7% | 1.60 | 1.3 | 7% of the frames are empty |
| Frog | 5 x 4 | 20 frames | 0.00 | 0% | 1.87 | 1.5 | a frame is 1.87 times as wide as it is tall |
| Glimbo | 6 x 6 | 33 frames | 0.00 | 6% | 1.33 | 1.2 | 6% of the frames are empty |
| Lampar | 5 x 5 | 24 frames | 0.00 | 0% | 0.73 | 1.5 | a frame is 0.73 times as wide as it is tall |
| Snakenhotep | 5 x 4 | 17 frames | 0.00 | 0% | 0.73 | 1.0 | a frame is 0.73 times as wide as it is tall |
| Cactopunk | 5 x 5 | 22 frames | 0.18 | 0% | 0.74 | 1.2 | a frame is 0.74 times as wide as it is tall |
| Baby Boa | 5 x 5 | 21 frames | 0.00 | 0% | 1.84 | 1.4 | a frame is 1.84 times as wide as it is tall |
| Shell Snake | 5 x 5 | 22 frames | 0.00 | 0% | 1.84 | 1.4 | a frame is 1.84 times as wide as it is tall |
| Bored Bean | 5 x 5 | 25 frames | 0.00 | 0% | 1.84 | 1.2 | a frame is 1.84 times as wide as it is tall |
| Ghost (sprite-2-63) | 5 x 5 | 25 frames | 0.00 | 4% | 1.35 | 1.1 | 4% of the frames are empty |
| Nutto | 5 x 5 | 21 frames | 0.05 | 0% | 1.82 | 1.2 | a frame is 1.82 times as wide as it is tall |
| Crescent Spud | 6 x 6 | 31 frames | 0.10 | 0% | 1.09 | 1.7 | the largest frame is 1.7x the median |
| Domeo Magmus | 4 x 4 | 15 frames | 0.27 | 0% | 1.18 | 1.1 | art runs off 0.27 cell edges per frame |
| Demented Spiritlord | 4 x 4 | 15 frames | 0.27 | 0% | 1.20 | 1.0 | art runs off 0.27 cell edges per frame |
| Stilted Seeker | 7 x 6 | 37 frames | 0.11 | 0% | 1.56 | 1.6 | the largest frame is 1.6x the median |
| Demon Hound | 7 x 6 | 37 frames | 0.00 | 0% | 1.24 | 1.6 | the largest frame is 1.6x the median |
| Squirrel | 5 x 5 | 21 frames | 0.00 | 0% | 1.78 | 1.2 | a frame is 1.78 times as wide as it is tall |
| Whale | 5 x 4 | 20 frames | 0.10 | 0% | 1.78 | 1.3 | a frame is 1.78 times as wide as it is tall |
| Thermister | 6 x 6 | 36 frames | 0.00 | 0% | 1.00 | 1.6 | the largest frame is 1.6x the median |
| Ice Guard | 4 x 4 | 16 frames | 0.25 | 0% | 0.90 | 1.0 | art runs off 0.25 cell edges per frame |
| Mutated Mush | 4 x 4 | 16 frames | 0.25 | 0% | 1.55 | 1.2 | art runs off 0.25 cell edges per frame |
| Tremor Wurm | 5 x 4 | 18 frames | 0.00 | 0% | 1.76 | 1.1 | a frame is 1.76 times as wide as it is tall |

## Cut by hand

Nothing yet -- every grid so far came out of the picture.

## Cut automatically (198)

| Monster | Grid |
| --- | --- |
| Green Mushroom | 4 x 4 |
| Red Mushroom | 5 x 4 |
| Dementia | 3 x 2 |
| Crescent Spud | 6 x 6 |
| Lazlo | 4 x 4 |
| Lava Slimer | 5 x 5 |
| Chromatium Frog | 5 x 4 |
| Ice Ball | 5 x 4 |
| Glaciaxus | 4 x 4 |
| Ice Guard | 4 x 4 |
| Soda Can | 6 x 5 |
| Choccie | 6 x 5 |
| Clammie | 6 x 5 |
| Godshard | 3 x 2 |
| Donut | 6 x 5 |
| Biggole Wurm | 5 x 4 |
| TV | 6 x 5 |
| Gelatinous Cuboid | 6 x 5 |
| Flying Worm | 6 x 5 |
| Octodar | 6 x 6 |
| Flombeige | 6 x 5 |
| Stilted Seeker | 7 x 6 |
| Squirrel | 5 x 5 |
| Mr Pig | 5 x 5 |
| Dreadlo | 3 x 2 |
| Wild Boar | 5 x 5 |
| Mallay | 5 x 4 |
| Whale | 5 x 4 |
| Chippy | 5 x 5 |
| Bunny | 5 x 4 |
| Mechanical Mouse | 6 x 5 |
| Panda | 5 x 4 |
| Medium Fish | 3 x 3 |
| Crystal Custard | 5 x 5 |
| Dilapidated Slush | 4 x 3 |
| Starfire | 3 x 2 |
| Mutated Mush | 4 x 4 |
| Eldritch Croaker | 5 x 5 |
| Ghost (sprite-2-132) | 5 x 4 |
| Dog | 4 x 4 |
| Cool Bird | 6 x 5 |
| Hedgehog | 5 x 5 |
| Suggma | 5 x 5 |
| Maccie | 5 x 5 |
| Mister Brightside | 6 x 5 |
| Cheese Nub | 5 x 5 |
| Lustre | 3 x 2 |
| Stiltmole | 5 x 5 |
| Crystal Capybara | 5 x 5 |
| Molti | 5 x 5 |
| Purgatory Stalker | 5 x 4 |
| Citringe | 6 x 5 |
| Lampar | 5 x 5 |
| Fire Spirit | 6 x 5 |
| Biggole Mole | 5 x 5 |
| Crawler | 5 x 5 |
| Tremor Wurm | 5 x 4 |
| Void | 3 x 2 |
| Fallen Meteor | 1 x 1 |
| Rift Slug | 6 x 5 |
| Rift Spooker | 5 x 5 |
| Rift Jocund | 5 x 5 |
| Rift Hivemind | 6 x 6 |
| Rift Stalker | 6 x 5 |
| Large Fish | 3 x 2 |
| Marble | 1 x 1 |
| Sprout Spirit | 6 x 5 |
| Ricecake | 6 x 6 |
| Walking Stick | 5 x 5 |
| River Spirit | 6 x 6 |
| Baby Troll | 6 x 6 |
| Woodlin Spirit | 6 x 5 |
| Bamboo Spirit | 6 x 6 |
| Lantern Spirit | 6 x 5 |
| Mama Troll | 7 x 7 |
| Leek Spirit | 6 x 6 |
| Ceramic Spirit | 6 x 6 |
| Skydoggie Spirit | 6 x 6 |
| Royal Egg | 6 x 5 |
| Minichief Spirit | 5 x 5 |
| Samurai Guardian | 7 x 7 |
| Crystal Candalight | 5 x 5 |
| Domeo Magmus | 4 x 4 |
| Demented Spiritlord | 4 x 4 |
| Motherlode | 1 x 1 |
| Demon Hound | 7 x 6 |
| Gloomie Mushroom | 6 x 6 |
| Ancient Golem | 7 x 6 |
| Mashed Potato | 6 x 6 |
| Glunko The Massive | 7 x 5 |
| Glunko Supreme | 6 x 6 |
| RIP Tide | 4 x 10 |
| Doodlefish | 6 x 6 |
| Noble Clam | 3 x 9 |
| Carrotman | 5 x 5 |
| Demonblub | 7 x 5 |
| Coralcave Crab | 3 x 9 |
| Coralcave Guardian | 3 x 11 |
| Litterfish | 8 x 5 |
| Equinox Broadbass | 5 x 6 |
| Shellslug | 10 x 3 |
| Spearfish | 6 x 5 |
| Pincermin | 5 x 5 |
| Baby Boa | 5 x 5 |
| Prehistrium | 1 x 1 |
| Crystal Cuttlefish | 2 x 11 |
| Bubba the Seal | 5 x 6 |
| Santas Little Helper | 16 x 2 |
| Mantaray | 10 x 5 |
| Ancientfish | 4 x 7 |
| Jellofish | 6 x 6 |
| Dreadnaught Captain | 6 x 5 |
| Pirate Underling | 16 x 2 |
| Koi Fish | 4 x 6 |
| Baba Yaga | 6 x 5 |
| Bronze Champion Ram | 23 x 1 |
| Silver Champion Ram | 4 x 6 |
| Glimbo | 6 x 6 |
| Potluck | 6 x 5 |
| Poppy | 4 x 11 |
| Wickerlight Spirit | 6 x 5 |
| Frog | 5 x 4 |
| Smoke Devil | 4 x 7 |
| Gold Champion Troll | 6 x 6 |
| Abacus Frog | 4 x 7 |
| Crystal Glunko | 3 x 11 |
| Bin Goosey | 6 x 6 |
| Verminous | 4 x 8 |
| Magician Grub | 6 x 5 |
| Nutto | 5 x 5 |
| Imperial Ogre | 25 x 2 |
| Pipsqueak | 6 x 6 |
| Gigafrog | 6 x 5 |
| Rat | 5 x 5 |
| Mimic | 6 x 6 |
| Bored Bean | 5 x 5 |
| Slime | 5 x 4 |
| Glublin | 5 x 5 |
| Thermister | 6 x 6 |
| Sandy Pot | 5 x 5 |
| Demon Genie | 7 x 7 |
| Purp Mushroom | 6 x 5 |
| Mafioso | 6 x 6 |
| Copper | 3 x 2 |
| Crabcake | 5 x 5 |
| Dig Doug | 6 x 6 |
| Wode Board | 6 x 6 |
| Sand Giant | 6 x 6 |
| Sand Castle | 6 x 5 |
| Moonmoon | 6 x 5 |
| Healing Rune | 3 x 2 |
| Shielding Rune | 3 x 2 |
| Tyson | 5 x 5 |
| Iron | 3 x 2 |
| Snelbie | 7 x 6 |
| Small Fish | 3 x 2 |
| Crystal Carrot | 5 x 5 |
| Gold | 3 x 2 |
| Crystal Crabal | 6 x 5 |
| Ghost (sprite-2-63) | 5 x 5 |
| Boop | 5 x 4 |
| Biggie Hours | 6 x 6 |
| King Doot | 6 x 5 |
| Wood Mushroom | 5 x 5 |
| Valenslime | 6 x 5 |
| Bloque | 6 x 5 |
| Poop | 4 x 4 |
| Frost Flake | 6 x 5 |
| Bop Box | 6 x 6 |
| Penguin | 7 x 6 |
| Neyeptune | 6 x 5 |
| Mamooth | 6 x 5 |
| Cryosnake | 5 x 5 |
| Quenchie | 7 x 6 |
| Sir Stache | 6 x 5 |
| Snowman | 6 x 5 |
| Sheepie | 7 x 6 |
| Dr Defecaus | 5 x 4 |
| Xylobone | 6 x 6 |
| Bloodbone | 6 x 6 |
| Skeleton Rune | 3 x 2 |
| Dedotated Ram | 5 x 5 |
| Crystal Cattle | 6 x 6 |
| Floofie | 7 x 6 |
| Shell Snake | 5 x 5 |
| Mr Blueberry | 5 x 5 |
| Plasti Doug | 6 x 6 |
| Poisonic Frog | 5 x 5 |
| Plat | 3 x 2 |
| Frog Nest | 3 x 3 |
| Grandfrogger | 4 x 3 |
| King Frog | 5 x 4 |
| Cactopunk | 5 x 5 |
| Grumblo | 5 x 4 |
| Snakenhotep | 5 x 4 |
| Target | 5 x 5 |
| Globohopper | 5 x 5 |
| Beefie | 5 x 5 |

