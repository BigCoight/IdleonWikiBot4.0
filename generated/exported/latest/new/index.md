# What 1.24 brought

Against **1.23b**, the capture before it. Everything here is read off that comparison; if it disagrees with [the changelog](../changelog.md), the changelog is right.

| What | |
| --- | ---: |
| art | 44 |
| logic rules | 4 |
| limited specials history | 1 |
| companion | 1 |
| card | 1 |
| enemy | 2 |
| monster drop | 2 |
| monster | 2 |
| event shop upgrade | 12 |
| event box facts | 12 |
| event pet history | 1 |
| event shop history | 11 |
| scene picture | 1 |
| det drops | 3 |
| etc bonus | 1 |
| item code grant | 5 |
| item detail | 9 |
| item source | 8 |
| specific item | 9 |
| timely source | 7 |
| dialogue line | 2 |
| stat bonus | 2 |
| tournament raid loot | 1 |
| display name | 12 |
| font glyph | 4 |
| slab item order | 4 |

## Art (44)

**13 of 44** have a name a repository knows. The rest are shown by the name the game's own code calls the file, which is unique.

The pictures are copied into `images/` beside this page, in `generated/exported/1.24/new/`. **They are not committed**, so the links below resolve on the machine that ran the capture and nowhere else -- `exported/latest/` carries this page without them.

| Name | Internal name | Bytes | Picture |
| --- | --- | ---: | --- |
| Halloween Grave Card | `2CardsY25.png` | 1,246 | [open](images/2CardsY25.png) |
| Halloween Grave Card | `CardsY25.png` | 1,081 | *1x copy (a family in overrides/layout/scale_families.toml)* |
| Witch Hat | `EquipmentHats145.png` | 1,102 | [open](images/EquipmentHats145.png) |
| -- | `EquipmentHats145_x1.png` | 899 | *1x copy (_x1)* |
| Stiltmole Mask | `EquipmentHats146.png` | 1,183 | [open](images/EquipmentHats146.png) |
| -- | `EquipmentHats146_x1.png` | 891 | *1x copy (_x1)* |
| Warlock Hat | `EquipmentHats147.png` | 1,381 | [open](images/EquipmentHats147.png) |
| -- | `EquipmentHats147_x1.png` | 1,143 | *1x copy (_x1)* |
| Bronze Tournament Conehead | `EquipmentHats148.png` | 615 | [open](images/EquipmentHats148.png) |
| -- | `EquipmentHats148_x1.png` | 477 | *1x copy (_x1)* |
| Silver Tournament Conehead | `EquipmentHats149.png` | 653 | [open](images/EquipmentHats149.png) |
| -- | `EquipmentHats149_x1.png` | 513 | *1x copy (_x1)* |
| Gold Tournament Conehead | `EquipmentHats150.png` | 666 | [open](images/EquipmentHats150.png) |
| -- | `EquipmentHats150_x1.png` | 498 | *1x copy (_x1)* |
| Spooky Scary Nametag | `EquipmentNametag44.png` | 1,069 | [open](images/EquipmentNametag44.png) |
| -- | `EquipmentNametag44_x1.png` | 929 | *1x copy (_x1)* |
| Spooky Scary Nametag | `EquipmentNametagReplica44.png` | 1,069 | [open](images/EquipmentNametagReplica44.png) |
| -- | `EquipmentNametagReplica44_x1.png` | 929 | *1x copy (_x1)* |
| -- | `EventShopBuy58.png` | 1,328 | [open](images/EventShopBuy58.png) |
| -- | `EventShopBuy59.png` | 1,338 | [open](images/EventShopBuy59.png) |
| -- | `EventShopBuy60.png` | 1,390 | [open](images/EventShopBuy60.png) |
| -- | `EventShopBuy61.png` | 1,166 | [open](images/EventShopBuy61.png) |
| -- | `EventShopBuy62.png` | 1,412 | [open](images/EventShopBuy62.png) |
| -- | `EventShopBuy63.png` | 1,462 | [open](images/EventShopBuy63.png) |
| -- | `EventShopBuy64.png` | 1,291 | [open](images/EventShopBuy64.png) |
| -- | `EventShopBuy65.png` | 1,191 | [open](images/EventShopBuy65.png) |
| -- | `EventShopBuy66.png` | 991 | [open](images/EventShopBuy66.png) |
| -- | `EventShopBuy67.png` | 1,215 | [open](images/EventShopBuy67.png) |
| -- | `EventShopBuy68.png` | 106 | [open](images/EventShopBuy68.png) |
| -- | `EventShopBuy69.png` | 106 | [open](images/EventShopBuy69.png) |
| -- | `EventShopBuy70.png` | 106 | [open](images/EventShopBuy70.png) |
| -- | `EventShopBuy71.png` | 106 | [open](images/EventShopBuy71.png) |
| -- | `NametagLeft_44.png` | 941 | [open](images/NametagLeft_44.png) |
| -- | `NametagMiddle_44.png` | 233 | [open](images/NametagMiddle_44.png) |
| -- | `NametagRight_44.png` | 918 | [open](images/NametagRight_44.png) |
| -- | `Plat144_2.png` | 18,312 | [open](images/Plat144_2.png) |
| -- | `TournyMatchBG3_0.png` | 21,759 | [open](images/TournyMatchBG3_0.png) |
| -- | `TournyMatchBG3_1.png` | 17,764 | [open](images/TournyMatchBG3_1.png) |
| -- | `TournyMatchBG4_0.png` | 21,759 | [open](images/TournyMatchBG4_0.png) |
| -- | `TournyMatchBG4_1.png` | 17,764 | [open](images/TournyMatchBG4_1.png) |
| -- | `ban_n.png` | 57,252 | [open](images/ban_n.png) |
| Halloween Grave | `fallEvent2.png` | 5,283 | [open](images/fallEvent2.png) |
| Monster | `sprite-2-252.png` | 81,878 | [open](images/sprite-2-252.png) |
| Guppy | `sprite-2-253.png` | 78,813 | [open](images/sprite-2-253.png) |

## Sprite sheets

**1**, of which **0** produced no animations -- no grid divides them yet, and an entry in `overrides/sprites/sprite_grids.toml` is what releases the cut.

| Monster | Internal name | Animations |
| --- | --- | ---: |
| Guppy | `sprite-2-253.png` | 3 |

## Logic

**4 rules** added to a function that already existed.

- `MenagerieStuff.OmniJadeDailyLVs`
- `RunCodeOfType.Event_CritterTown`
- `RunCodeOfType.Event_NPCtype`
- `Summoning.VaultUpgMaxLV_most`

## Limited Specials History

- 6a2fb3bbae93

## Companion

- Guppy  (w7c3)

## Card

- Halloween Grave Card  (Y25)

## Enemy

- Guppy  (w7c3)
- Halloween Grave  (fallEvent2)

## Monster Drop

- Guppy  (w7c3)
- Halloween Grave  (fallEvent2)

## Monster

- w7c3
- fallEvent2

## Event Shop Upgrade

- Big Clot
- Ivory Locket
- Meatmaxxing
- Smol Pouch
- A North Star
- Organic Label
- Extra Lumi
- Menagerie Shell
- Graduate Thesis
- Gilded Awnings
- Full Kitchen Simmer
- Slot of Friendship

## Event Box Facts

- Quest79:70
- Quest79:71
- Quest79:72
- Quest79:73
- Quest79:74
- Quest79:75
- Quest79:76
- Quest79:77
- Quest79:78
- Quest79:79
- Quest79:80
- Quest79:81

## Event Pet History

- pet 6a2fb3bbae93

## Event Shop History

- 56
- 57
- 59
- 60
- 61
- 62
- 63
- 64
- 65
- 66
- 67

## Scene Picture

- 0:Wheelz

## Det Drops

- Witch Hat  (EquipmentHats145)
- Stiltmole Mask  (EquipmentHats146)
- Halloween Pumpkin  (EquipmentHats36)

## Etc Bonus

- 108

## Item Code Grant

- Warlock Hat  (EquipmentHats147)
- Spooky Scary Nametag  (EquipmentNametag44)
- Falloween Nametag  (EquipmentNametag9)
- Half Finished Research Papers  (Quest115)
- Halloween Treat  (Quest79)

## Item Detail

- Spooky Scary Nametag  (EquipmentNametag44)
- Spooky Scary Nametag  (EquipmentNametagReplica44)
- Witch Hat  (EquipmentHats145)
- Stiltmole Mask  (EquipmentHats146)
- Warlock Hat  (EquipmentHats147)
- Bronze Tournament Conehead  (EquipmentHats148)
- Silver Tournament Conehead  (EquipmentHats149)
- Gold Tournament Conehead  (EquipmentHats150)
- CardsY25

## Item Source

- Halloween Grave Card  (CardsY25)
- Witch Hat  (EquipmentHats145)
- Stiltmole Mask  (EquipmentHats146)
- Warlock Hat  (EquipmentHats147)
- Halloween Pumpkin  (EquipmentHats36)
- Spooky Scary Nametag  (EquipmentNametag44)
- GemQ19
- RibbonBig16

## Specific Item

- Spooky Scary Nametag  (EquipmentNametag44)
- Spooky Scary Nametag  (EquipmentNametagReplica44)
- Witch Hat  (EquipmentHats145)
- Stiltmole Mask  (EquipmentHats146)
- Warlock Hat  (EquipmentHats147)
- Bronze Tournament Conehead  (EquipmentHats148)
- Silver Tournament Conehead  (EquipmentHats149)
- Gold Tournament Conehead  (EquipmentHats150)
- Halloween Grave Card  (CardsY25)

## Timely Source

- EventBox:Quest79:EquipmentHats146
- EventBox:Quest79:EquipmentHats36
- EventBox:Quest79:CardsY25
- EventBox:Quest79:EquipmentHats145
- EventMinigame::EquipmentNametag44
- EventMinigame::Quest115
- EventMinigame::EquipmentNametag9

## Dialogue Line

- Lava_Flame2:ActorEvents_38._customEvent_OpenEventBox:2
- Lava_Flame2:ActorEvents_38._customEvent_OpenEventBox:3

## Stat Bonus

- MenagerieStuff.OmniJadeDailyLVs
- Summoning.VaultUpgMaxLV_most

## Tournament Raid Loot

- 2:w7c3

## Display Name

- Spooky Scary Nametag  (item:EquipmentNametag44)
- Spooky Scary Nametag  (item:EquipmentNametagReplica44)
- Witch Hat  (item:EquipmentHats145)
- Stiltmole Mask  (item:EquipmentHats146)
- Warlock Hat  (item:EquipmentHats147)
- Bronze Tournament Conehead  (item:EquipmentHats148)
- Silver Tournament Conehead  (item:EquipmentHats149)
- Gold Tournament Conehead  (item:EquipmentHats150)
- Guppy  (monster:w7c3)
- Halloween Grave  (monster:fallEvent2)
- Halloween Grave Card  (card:Y25)
- Halloween Grave Card  (item:CardsY25)

## Font Glyph

- 628:32423
- 628:32434
- 628:32435
- 750:47215

## Slab Item Order

- Witch Hat  (EquipmentHats145)
- Stiltmole Mask  (EquipmentHats146)
- Warlock Hat  (EquipmentHats147)
- Spooky Scary Nametag  (EquipmentNametag44)

## Sections the bundle gained

None. A section is a table the game's own bundle carries; `sections-diff` is what finds them, and this patch added none.
