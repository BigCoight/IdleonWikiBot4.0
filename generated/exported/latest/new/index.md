# What 1.21 brought

Against **1.20d**, the capture before it. Everything here is read off that comparison; if it disagrees with [the changelog](../changelog.md), the changelog is right.

| What | |
| --- | ---: |
| art | 64 |
| logic rules | 2 |
| companion | 2 |
| death note | 5 |
| gem shop | 2 |
| task description | 7 |
| task shop desc | 6 |
| account wide quest | 1 |
| main quest | 1 |
| npc head | 1 |
| npc | 1 |
| quest name | 1 |
| sushi station upgrade | 1 |

## Art (64)

**1 of 64** have a name a repository knows. The rest are shown by the name the game's own code calls the file, which is unique.

The pictures are copied into `images/` beside this page, in `generated/exported/1.21/new/`. **They are not committed**, so the links below resolve on the machine that ran the capture and nowhere else -- `exported/latest/` carries this page without them.

| Name | Internal name | Bytes | Picture |
| --- | --- | ---: | --- |
| -- | `JellyBG_0.png` | 23,460 | *not a picture* |
| -- | `JellyCellBG.png` | 826 | *not a picture* |
| -- | `MfaceT185.png` | 107 | *not a picture* |
| -- | `MfaceT186.png` | 107 | *not a picture* |
| -- | `MfaceT187.png` | 107 | *not a picture* |
| -- | `MfaceT188.png` | 107 | *not a picture* |
| -- | `MfaceT189.png` | 107 | *not a picture* |
| -- | `MfaceT190.png` | 107 | *not a picture* |
| -- | `SushiUpg45.png` | 769 | *not a picture* |
| -- | `TaskAchBoard7.png` | 7,451 | *not a picture* |
| -- | `TaskAchBorder7.png` | 565 | *not a picture* |
| -- | `TaskAchG1.png` | 1,592 | *not a picture* |
| -- | `TaskAchG10.png` | 730 | *not a picture* |
| -- | `TaskAchG11.png` | 1,868 | *not a picture* |
| -- | `TaskAchG12.png` | 1,625 | *not a picture* |
| -- | `TaskAchG13.png` | 1,778 | *not a picture* |
| -- | `TaskAchG14.png` | 1,583 | *not a picture* |
| -- | `TaskAchG15.png` | 1,507 | *not a picture* |
| -- | `TaskAchG16.png` | 1,556 | *not a picture* |
| -- | `TaskAchG17.png` | 1,658 | *not a picture* |
| -- | `TaskAchG18.png` | 1,410 | *not a picture* |
| -- | `TaskAchG19.png` | 1,136 | *not a picture* |
| -- | `TaskAchG2.png` | 1,515 | *not a picture* |
| -- | `TaskAchG20.png` | 790 | *not a picture* |
| -- | `TaskAchG21.png` | 1,106 | *not a picture* |
| -- | `TaskAchG22.png` | 1,661 | *not a picture* |
| -- | `TaskAchG23.png` | 1,503 | *not a picture* |
| -- | `TaskAchG24.png` | 1,638 | *not a picture* |
| -- | `TaskAchG25.png` | 2,067 | *not a picture* |
| -- | `TaskAchG26.png` | 1,530 | *not a picture* |
| -- | `TaskAchG27.png` | 1,353 | *not a picture* |
| -- | `TaskAchG28.png` | 1,337 | *not a picture* |
| -- | `TaskAchG29.png` | 1,532 | *not a picture* |
| -- | `TaskAchG3.png` | 1,230 | *not a picture* |
| -- | `TaskAchG30.png` | 1,569 | *not a picture* |
| -- | `TaskAchG31.png` | 1,845 | *not a picture* |
| -- | `TaskAchG32.png` | 1,905 | *not a picture* |
| -- | `TaskAchG33.png` | 1,178 | *not a picture* |
| -- | `TaskAchG34.png` | 1,746 | *not a picture* |
| -- | `TaskAchG35.png` | 1,154 | *not a picture* |
| -- | `TaskAchG4.png` | 1,537 | *not a picture* |
| -- | `TaskAchG5.png` | 1,444 | *not a picture* |
| -- | `TaskAchG6.png` | 1,844 | *not a picture* |
| -- | `TaskAchG7.png` | 1,491 | *not a picture* |
| -- | `TaskAchG8.png` | 1,639 | *not a picture* |
| -- | `TaskAchG9.png` | 1,222 | *not a picture* |
| -- | `TaskBGB7.png` | 93 | *not a picture* |
| -- | `TaskBGBb7.png` | 93 | *not a picture* |
| -- | `TaskBGC7.png` | 54,224 | *not a picture* |
| -- | `TaskBGD7.png` | 486 | *not a picture* |
| -- | `TaskBGE7.png` | 6,975 | *not a picture* |
| -- | `TaskBar7.png` | 99 | *not a picture* |
| -- | `TaskBoard7.png` | 1,766 | *not a picture* |
| -- | `TaskBuy7.png` | 2,117 | *not a picture* |
| -- | `TaskNPCshad7.png` | 375 | *not a picture* |
| -- | `TaskRet7.png` | 2,262 | *not a picture* |
| -- | `TaskShopBoard7.png` | 3,908 | *not a picture* |
| -- | `TaskShopButton7.png` | 2,905 | *not a picture* |
| -- | `Tasksy1.png` | 1,212 | *not a picture* |
| -- | `Tasksy2.png` | 1,440 | *not a picture* |
| -- | `Tasksy3.png` | 882 | *not a picture* |
| -- | `Tasksy4.png` | 1,106 | *not a picture* |
| -- | `Tasksy5.png` | 1,272 | *not a picture* |
| NPCs | `sprite-84-128.png` | 2,924 | *not a picture* |

## Sprite sheets

None. A sheet is one the image export placed under `Enemies/Sprites/`; any other new `sprite-*` picture is scenery or furniture and is in the table above.

## Logic

**2 rules** added to a function that already existed.

- `SushiStuff.ComboMulti`
- `SushiStuff.ComboSysUnlocked`

## Companion

- Glowfish  (w7b8)
- Ancientfish  (w7b9)

## Death Note

- Pirate Deckhand  (w7b11)
- Dreadnaught Captain  (w7b12)
- Glowfish  (w7b8)
- Ancientfish  (w7b9)
- Magni Pufferfin  (w7b10)

## Gem Shop

- COSMIC CANDY
- DEATHBLOSSOM PENDANT

## Task Description

- Marathon Delver
- Record Depths
- Minehead 1HKO
- Smarti Sushi
- Undisclosed Task
- Sinking the Nautilus!
- Achievement Diver

## Task Shop Desc

- 6:0
- 6:1
- 6:2
- 6:3
- 6:4
- 6:5

## Account Wide Quest

- Wavey_Wayne2

## Main Quest

- Wavey Wayne

## Npc Head

- Wavey Wayne

## Npc

- Wavey Wayne

## Quest Name

- Wavey Wayne2

## Sushi Station Upgrade

- Combo Meter

## Sections the bundle gained

None. A section is a table the game's own bundle carries; `sections-diff` is what finds them, and this patch added none.
