# What 1.25 brought

Against **1.24**, the capture before it. Everything here is read off that comparison; if it disagrees with [the changelog](../changelog.md), the changelog is right.

| What | |
| --- | ---: |
| art | 16 |
| logic rules | 5 |
| limited specials history | 1 |
| companion | 1 |
| enemy | 1 |
| monster | 1 |
| event pet history | 1 |
| scene picture | 1 |
| item code grant | 1 |
| item detail | 1 |
| item | 1 |
| item source | 1 |
| specific item | 1 |
| stat bonus | 1 |
| server var | 1 |
| display name | 2 |
| font glyph | 5 |
| rift skill mastery facts | 7 |
| slab item order | 3 |

## Art (16)

**4 of 16** have a name a repository knows. The rest are shown by the name the game's own code calls the file, which is unique.

The pictures are copied into `images/` beside this page, in `generated/exported/1.25/new/`. **They are not committed**, so the links below resolve on the machine that ran the capture and nowhere else -- `exported/latest/` carries this page without them.

| Name | Internal name | Bytes | Picture |
| --- | --- | ---: | --- |
| -- | `B_c.png` | 393 | [open](images/B_c.png) |
| -- | `CapeHelpA.png` | 2,049 | [open](images/CapeHelpA.png) |
| -- | `CapeHelpB.png` | 1,072 | [open](images/CapeHelpB.png) |
| -- | `CapeVineBG.png` | 20,099 | [open](images/CapeVineBG.png) |
| -- | `CapeVineDeposit.png` | 3,401 | [open](images/CapeVineDeposit.png) |
| -- | `CapeVineHighlight.png` | 1,611 | [open](images/CapeVineHighlight.png) |
| -- | `CapeVineInfo.png` | 1,358 | [open](images/CapeVineInfo.png) |
| -- | `CapeVineRope0.png` | 313 | [open](images/CapeVineRope0.png) |
| -- | `CapeVineRope1.png` | 550 | [open](images/CapeVineRope1.png) |
| Lovely Balloon | `EquipmentCape23.png` | 1,264 | [open](images/EquipmentCape23.png) |
| -- | `EquipmentCape23_x1.png` | 1,066 | *1x copy (_x1)* |
| -- | `M_c.png` | 360 | [open](images/M_c.png) |
| -- | `ban_o.png` | 49,537 | [open](images/ban_o.png) |
| Catherine | `sprite-2-254.png` | 17,823 | [open](images/sprite-2-254.png) |
| WeaponCape | `sprite-574-24.png` | 4,052 | [open](images/sprite-574-24.png) |
| Scenery3 | `sprite-673-63.png` | 8,567 | [open](images/sprite-673-63.png) |

## Sprite sheets

**1**, of which **1** produced no animations -- no grid divides them yet, and an entry in `overrides/sprites/sprite_grids.toml` is what releases the cut.

| Monster | Internal name | Animations |
| --- | --- | ---: |
| Catherine | `sprite-2-254.png` | 0 |

## Logic

**5 rules** added to a function that already existed.

- `Gallery.CapevineBonusMulti`
- `Gallery.CapevineBonusesSystemON`
- `Gallery.InitializeCapeBonuses`
- `Stuff2.GoldCapeVinesOwned`
- `Thingies.Have_ban_o`

## Limited Specials History

- 1.24

## Companion

- Catherine  (cathie)

## Enemy

- Catherine  (cathie)

## Monster

- cathie

## Event Pet History

- pet 1.24

## Scene Picture

- 150:Hatrack2

## Item Code Grant

- Lovely Balloon  (EquipmentCape23)

## Item Detail

- Lovely Balloon  (EquipmentCape23)

## Item

- Lovely Balloon  (EquipmentCape23)

## Item Source

- Lovely Balloon  (EquipmentCape23)

## Specific Item

- Lovely Balloon  (EquipmentCape23)

## Stat Bonus

- Gallery.CapevineBonusMulti

## Server Var

- iOS_DisGS

## Display Name

- Lovely Balloon  (item:EquipmentCape23)
- Catherine  (monster:cathie)

## Font Glyph

- 259:35584
- 558:23481
- 726:20301
- 784:26797
- 784:26799

## Rift Skill Mastery Facts

- 19:0
- 19:1
- 19:2
- 19:3
- 19:4
- 19:5
- 19:6

## Slab Item Order

- Lovely Balloon  (EquipmentCape23)
- Funny 2hr Feather  (GemP37)
- Funny 2hr Slice  (Quest112)

## Sections the bundle gained

None. A section is a table the game's own bundle carries; `sections-diff` is what finds them, and this patch added none.
