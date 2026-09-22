# What 1.22 brought

Against **1.21**, the capture before it. Everything here is read off that comparison; if it disagrees with [the changelog](../changelog.md), the changelog is right.

| What | |
| --- | ---: |
| art | 210 |
| whole logic functions | 1 |
| logic rules | 4 |
| arcade bonus | 1 |
| enemy | 3 |
| monster | 3 |
| code grant | 5 |
| item detail | 3 |
| item | 3 |
| source | 11 |
| specific item | 3 |
| companion | 3 |
| display name | 7 |
| gem shop | 6 |
| tome | 1 |
| main quest | 1 |
| npc | 1 |
| atom collider | 1 |
| sushi | 1 |
| sections | 1 |

## Art (210)

**8 of 210** have a name a repository knows. The rest are shown by the name the game's own code calls the file, which is unique.

The pictures are copied into `images/` beside this page, in `generated/exported/1.22/new/`. **They are not committed**, so the links below resolve on the machine that ran the capture and nowhere else -- `exported/latest/` carries this page without them.

| Name | Internal name | Bytes | Picture |
| --- | --- | ---: | --- |
| -- | `Atom15.png` | 8,389 | *not a picture* |
| Bronze Tournament Wrapped Hat | `EquipmentHats142.png` | 1,110 | *not a picture* |
| -- | `EquipmentHats142_x1.png` | 790 | *not a picture* |
| Silver Tournament Wrapped Hat | `EquipmentHats143.png` | 1,146 | *not a picture* |
| -- | `EquipmentHats143_x1.png` | 845 | *not a picture* |
| Gold Tournament Wrapped Hat | `EquipmentHats144.png` | 1,411 | *not a picture* |
| -- | `EquipmentHats144_x1.png` | 1,059 | *not a picture* |
| -- | `GemQ20.png` | 1,228 | *not a picture* |
| -- | `GemQ20_x1.png` | 1,082 | *not a picture* |
| -- | `JellyBG_1.png` | 14,615 | *not a picture* |
| -- | `JellyBG_2.png` | 14,609 | *not a picture* |
| -- | `JellyBG_3.png` | 14,620 | *not a picture* |
| -- | `JellyBG_4.png` | 14,710 | *not a picture* |
| -- | `JellyBG_5.png` | 14,631 | *not a picture* |
| -- | `JellyBullet0.png` | 303 | *not a picture* |
| -- | `JellyBullet1.png` | 293 | *not a picture* |
| -- | `JellyBullet2.png` | 495 | *not a picture* |
| -- | `JellyBullet3.png` | 397 | *not a picture* |
| -- | `JellyBullet4.png` | 656 | *not a picture* |
| -- | `JellyBullet5.png` | 389 | *not a picture* |
| -- | `JellyBullet6.png` | 405 | *not a picture* |
| -- | `JellyBullet7.png` | 390 | *not a picture* |
| -- | `JellyBut0_0.png` | 1,427 | *not a picture* |
| -- | `JellyBut0_1.png` | 1,409 | *not a picture* |
| -- | `JellyBut0_2.png` | 1,444 | *not a picture* |
| -- | `JellyBut0_3.png` | 1,463 | *not a picture* |
| -- | `JellyBut0_4.png` | 1,445 | *not a picture* |
| -- | `JellyBut0_5.png` | 1,450 | *not a picture* |
| -- | `JellyBut1.png` | 1,516 | *not a picture* |
| -- | `JellyBut2.png` | 1,728 | *not a picture* |
| -- | `JellyBut3.png` | 1,441 | *not a picture* |
| -- | `JellyInfo_0.png` | 1,295 | *not a picture* |
| -- | `JellyInfo_1.png` | 1,299 | *not a picture* |
| -- | `JellyInfo_2.png` | 1,295 | *not a picture* |
| -- | `JellyInfo_3.png` | 1,295 | *not a picture* |
| -- | `JellyInfo_4.png` | 1,296 | *not a picture* |
| -- | `JellyInfo_5.png` | 1,294 | *not a picture* |
| -- | `JellyLV_0.png` | 1,398 | *not a picture* |
| -- | `JellyLV_1.png` | 1,605 | *not a picture* |
| -- | `JellyLV_2.png` | 1,532 | *not a picture* |
| -- | `JellyLV_3.png` | 1,391 | *not a picture* |
| -- | `JellyLV_4.png` | 1,546 | *not a picture* |
| -- | `JellyLV_5.png` | 2,329 | *not a picture* |
| -- | `JellyLV_6.png` | 1,587 | *not a picture* |
| -- | `JellyLV_7.png` | 1,276 | *not a picture* |
| -- | `JellyLV_8.png` | 1,587 | *not a picture* |
| -- | `JellyOp0.png` | 781 | *not a picture* |
| -- | `JellyOp1.png` | 917 | *not a picture* |
| -- | `JellyOp10.png` | 1,040 | *not a picture* |
| -- | `JellyOp11.png` | 1,359 | *not a picture* |
| -- | `JellyOp12.png` | 1,301 | *not a picture* |
| -- | `JellyOp13.png` | 1,274 | *not a picture* |
| -- | `JellyOp14.png` | 916 | *not a picture* |
| -- | `JellyOp15.png` | 1,377 | *not a picture* |
| -- | `JellyOp16.png` | 1,164 | *not a picture* |
| -- | `JellyOp17.png` | 1,484 | *not a picture* |
| -- | `JellyOp18.png` | 939 | *not a picture* |
| -- | `JellyOp19.png` | 1,383 | *not a picture* |
| -- | `JellyOp2.png` | 946 | *not a picture* |
| -- | `JellyOp20.png` | 1,099 | *not a picture* |
| -- | `JellyOp21.png` | 913 | *not a picture* |
| -- | `JellyOp22.png` | 1,165 | *not a picture* |
| -- | `JellyOp23.png` | 1,437 | *not a picture* |
| -- | `JellyOp24.png` | 1,229 | *not a picture* |
| -- | `JellyOp25.png` | 1,006 | *not a picture* |
| -- | `JellyOp26.png` | 993 | *not a picture* |
| -- | `JellyOp27.png` | 1,213 | *not a picture* |
| -- | `JellyOp28.png` | 1,636 | *not a picture* |
| -- | `JellyOp29.png` | 1,431 | *not a picture* |
| -- | `JellyOp3.png` | 906 | *not a picture* |
| -- | `JellyOp30.png` | 1,705 | *not a picture* |
| -- | `JellyOp31.png` | 1,155 | *not a picture* |
| -- | `JellyOp32.png` | 1,432 | *not a picture* |
| -- | `JellyOp33.png` | 1,397 | *not a picture* |
| -- | `JellyOp34.png` | 1,579 | *not a picture* |
| -- | `JellyOp35.png` | 1,217 | *not a picture* |
| -- | `JellyOp36.png` | 951 | *not a picture* |
| -- | `JellyOp37.png` | 1,235 | *not a picture* |
| -- | `JellyOp38.png` | 1,018 | *not a picture* |
| -- | `JellyOp39.png` | 1,156 | *not a picture* |
| -- | `JellyOp4.png` | 949 | *not a picture* |
| -- | `JellyOp40.png` | 923 | *not a picture* |
| -- | `JellyOp41.png` | 1,036 | *not a picture* |
| -- | `JellyOp42.png` | 1,367 | *not a picture* |
| -- | `JellyOp43.png` | 997 | *not a picture* |
| -- | `JellyOp44.png` | 1,193 | *not a picture* |
| -- | `JellyOp45.png` | 1,918 | *not a picture* |
| -- | `JellyOp46.png` | 1,016 | *not a picture* |
| -- | `JellyOp47.png` | 1,399 | *not a picture* |
| -- | `JellyOp48.png` | 1,169 | *not a picture* |
| -- | `JellyOp49.png` | 1,341 | *not a picture* |
| -- | `JellyOp5.png` | 1,212 | *not a picture* |
| -- | `JellyOp50.png` | 823 | *not a picture* |
| -- | `JellyOp51.png` | 997 | *not a picture* |
| -- | `JellyOp52.png` | 1,289 | *not a picture* |
| -- | `JellyOp53.png` | 1,022 | *not a picture* |
| -- | `JellyOp54.png` | 1,574 | *not a picture* |
| -- | `JellyOp55.png` | 904 | *not a picture* |
| -- | `JellyOp56.png` | 942 | *not a picture* |
| -- | `JellyOp57.png` | 1,551 | *not a picture* |
| -- | `JellyOp58.png` | 1,311 | *not a picture* |
| -- | `JellyOp59.png` | 1,472 | *not a picture* |
| -- | `JellyOp6.png` | 1,063 | *not a picture* |
| -- | `JellyOp60.png` | 874 | *not a picture* |
| -- | `JellyOp61.png` | 801 | *not a picture* |
| -- | `JellyOp62.png` | 1,029 | *not a picture* |
| -- | `JellyOp63.png` | 1,099 | *not a picture* |
| -- | `JellyOp64.png` | 1,103 | *not a picture* |
| -- | `JellyOp65.png` | 1,259 | *not a picture* |
| -- | `JellyOp66.png` | 966 | *not a picture* |
| -- | `JellyOp67.png` | 1,269 | *not a picture* |
| -- | `JellyOp68.png` | 1,189 | *not a picture* |
| -- | `JellyOp69.png` | 1,072 | *not a picture* |
| -- | `JellyOp7.png` | 1,147 | *not a picture* |
| -- | `JellyOp70.png` | 1,264 | *not a picture* |
| -- | `JellyOp71.png` | 1,535 | *not a picture* |
| -- | `JellyOp8.png` | 843 | *not a picture* |
| -- | `JellyOp9.png` | 1,044 | *not a picture* |
| -- | `JellySq0_0.png` | 327 | *not a picture* |
| -- | `JellySq0_1.png` | 327 | *not a picture* |
| -- | `JellySq0_2.png` | 326 | *not a picture* |
| -- | `JellySq0_3.png` | 329 | *not a picture* |
| -- | `JellySq0_4.png` | 328 | *not a picture* |
| -- | `JellySq0_5.png` | 328 | *not a picture* |
| -- | `JellySq1_0.png` | 441 | *not a picture* |
| -- | `JellySq1_1.png` | 439 | *not a picture* |
| -- | `JellySq1_2.png` | 451 | *not a picture* |
| -- | `JellySq1_3.png` | 435 | *not a picture* |
| -- | `JellySq1_4.png` | 450 | *not a picture* |
| -- | `JellySq1_5.png` | 440 | *not a picture* |
| -- | `JellyUnit0.png` | 785 | *not a picture* |
| -- | `JellyUnit1.png` | 1,056 | *not a picture* |
| -- | `JellyUnit2.png` | 1,953 | *not a picture* |
| -- | `JellyUnit3.png` | 3,026 | *not a picture* |
| -- | `JellyUnit4.png` | 2,206 | *not a picture* |
| -- | `JellyUnit5.png` | 1,288 | *not a picture* |
| -- | `JellyUnit6.png` | 5,944 | *not a picture* |
| -- | `JellyUnit7.png` | 6,028 | *not a picture* |
| -- | `JellyUnit8.png` | 231 | *not a picture* |
| -- | `JellyUpg0.png` | 1,265 | *not a picture* |
| -- | `JellyUpg1.png` | 1,326 | *not a picture* |
| -- | `JellyUpg10.png` | 1,231 | *not a picture* |
| -- | `JellyUpg11.png` | 1,724 | *not a picture* |
| -- | `JellyUpg12.png` | 1,233 | *not a picture* |
| -- | `JellyUpg13.png` | 1,393 | *not a picture* |
| -- | `JellyUpg14.png` | 1,445 | *not a picture* |
| -- | `JellyUpg15.png` | 2,228 | *not a picture* |
| -- | `JellyUpg16.png` | 1,507 | *not a picture* |
| -- | `JellyUpg17.png` | 1,167 | *not a picture* |
| -- | `JellyUpg18.png` | 1,774 | *not a picture* |
| -- | `JellyUpg19.png` | 1,847 | *not a picture* |
| -- | `JellyUpg2.png` | 1,632 | *not a picture* |
| -- | `JellyUpg20.png` | 2,272 | *not a picture* |
| -- | `JellyUpg21.png` | 1,321 | *not a picture* |
| -- | `JellyUpg22.png` | 1,419 | *not a picture* |
| -- | `JellyUpg23.png` | 1,768 | *not a picture* |
| -- | `JellyUpg24.png` | 1,957 | *not a picture* |
| -- | `JellyUpg25.png` | 2,377 | *not a picture* |
| -- | `JellyUpg26.png` | 2,325 | *not a picture* |
| -- | `JellyUpg27.png` | 2,555 | *not a picture* |
| -- | `JellyUpg28.png` | 1,942 | *not a picture* |
| -- | `JellyUpg29.png` | 1,320 | *not a picture* |
| -- | `JellyUpg3.png` | 1,597 | *not a picture* |
| -- | `JellyUpg30.png` | 971 | *not a picture* |
| -- | `JellyUpg31.png` | 1,459 | *not a picture* |
| -- | `JellyUpg32.png` | 1,635 | *not a picture* |
| -- | `JellyUpg33.png` | 1,584 | *not a picture* |
| -- | `JellyUpg34.png` | 1,349 | *not a picture* |
| -- | `JellyUpg35.png` | 1,738 | *not a picture* |
| -- | `JellyUpg36.png` | 1,106 | *not a picture* |
| -- | `JellyUpg37.png` | 763 | *not a picture* |
| -- | `JellyUpg38.png` | 1,701 | *not a picture* |
| -- | `JellyUpg39.png` | 1,817 | *not a picture* |
| -- | `JellyUpg4.png` | 1,614 | *not a picture* |
| -- | `JellyUpg40.png` | 105 | *not a picture* |
| -- | `JellyUpg41.png` | 105 | *not a picture* |
| -- | `JellyUpg42.png` | 105 | *not a picture* |
| -- | `JellyUpg43.png` | 105 | *not a picture* |
| -- | `JellyUpg44.png` | 105 | *not a picture* |
| -- | `JellyUpg45.png` | 105 | *not a picture* |
| -- | `JellyUpg46.png` | 105 | *not a picture* |
| -- | `JellyUpg47.png` | 105 | *not a picture* |
| -- | `JellyUpg48.png` | 105 | *not a picture* |
| -- | `JellyUpg49.png` | 105 | *not a picture* |
| -- | `JellyUpg5.png` | 2,081 | *not a picture* |
| -- | `JellyUpg6.png` | 1,953 | *not a picture* |
| -- | `JellyUpg7.png` | 1,685 | *not a picture* |
| -- | `JellyUpg8.png` | 1,260 | *not a picture* |
| -- | `JellyUpg9.png` | 1,068 | *not a picture* |
| -- | `JellyUpgBG_0.png` | 1,730 | *not a picture* |
| -- | `JellyUpgBG_1.png` | 5,687 | *not a picture* |
| -- | `JellyUpgBG_2.png` | 1,731 | *not a picture* |
| -- | `JellyUpgBG_3.png` | 5,692 | *not a picture* |
| -- | `JellyUpgBG_4.png` | 5,633 | *not a picture* |
| -- | `JellyUpgBG_5.png` | 1,731 | *not a picture* |
| -- | `SummSt0.png` | 1,208 | *not a picture* |
| -- | `SummSt1.png` | 1,418 | *not a picture* |
| -- | `SummSt2.png` | 1,311 | *not a picture* |
| -- | `SummSt3.png` | 1,492 | *not a picture* |
| -- | `SummSt4.png` | 1,349 | *not a picture* |
| -- | `SummSt5.png` | 1,291 | *not a picture* |
| -- | `SummSt6.png` | 1,440 | *not a picture* |
| -- | `SummSt7.png` | 1,442 | *not a picture* |
| -- | `Sushi63.png` | 1,830 | *not a picture* |
| -- | `ban_j.png` | 43,594 | *not a picture* |
| Bronze Champion Earl | `sprite-2-249.png` | 19,941 | *not a picture* |
| Silver Champion Earl | `sprite-2-250.png` | 20,013 | *not a picture* |
| Gold Champion Earl | `sprite-2-251.png` | 21,685 | *not a picture* |
| Scenery3 | `sprite-673-60.png` | 23,887 | *not a picture* |
| NPCs | `sprite-84-129.png` | 1,343 | *not a picture* |

## Sprite sheets

None. A sheet is one the image export placed under `Enemies/Sprites/`; any other new `sprite-*` picture is scenery or furniture and is in the table above.

## Logic

**1 whole function** arrived, bringing 40 rules with it.

| Function | Rules |
| --- | ---: |
| `JellyOperation` | 40 |

**4 rules** added to a function that already existed.

- `GrowImgInstREAL.Back InOut`
- `Thingies.Have_ban_j`
- `fontorealz.JellyName`
- `fontorealz.SumCozt`

## Arcade Bonus

- Bonus 72

## Enemy

- Bronze Champion Earl  (T3a)
- Silver Champion Earl  (T3b)
- Gold Champion Earl  (T3c)

## Monster

- T3a
- T3b
- T3c

## Code Grant

- Frostyman Nametag  (EquipmentNametag15)
- Lovely Day Nametag  (EquipmentNametag16)
- Spectacular 4th Year Nametag  (EquipmentNametag17)
- Deadbones Nametag  (EquipmentNametag20)
- Gingerbread Nametag  (EquipmentNametag31)

## Item Detail

- Bronze Tournament Wrapped Hat  (EquipmentHats142)
- Silver Tournament Wrapped Hat  (EquipmentHats143)
- Gold Tournament Wrapped Hat  (EquipmentHats144)

## Item

- Bronze Tournament Wrapped Hat  (EquipmentHats142)
- Silver Tournament Wrapped Hat  (EquipmentHats143)
- Gold Tournament Wrapped Hat  (EquipmentHats144)

## Source

- Arcanist Crown  (EquipmentHats122)
- Relic Chain  (EquipmentKeychain11)
- Frostyman Nametag  (EquipmentNametag15)
- Lovely Day Nametag  (EquipmentNametag16)
- Spectacular 4th Year Nametag  (EquipmentNametag17)
- Deadbones Nametag  (EquipmentNametag20)
- Gingerbread Nametag  (EquipmentNametag31)
- Emerald Bling Pendant  (EquipmentPendant33)
- Hyper Obol Stack Square Edition  (GemP35)
- GemP44
- GemQ20

## Specific Item

- Bronze Tournament Wrapped Hat  (EquipmentHats142)
- Silver Tournament Wrapped Hat  (EquipmentHats143)
- Gold Tournament Wrapped Hat  (EquipmentHats144)

## Companion

- Bronze Champion Earl  (T3a)
- Silver Champion Earl  (T3b)
- Gold Champion Earl  (T3c)

## Display Name

- Bronze Tournament Wrapped Hat  (item:EquipmentHats142)
- Silver Tournament Wrapped Hat  (item:EquipmentHats143)
- Gold Tournament Wrapped Hat  (item:EquipmentHats144)
- Bronze Champion Earl  (monster:T3a)
- Silver Champion Earl  (monster:T3b)
- Gold Champion Earl  (monster:T3c)
- Jelly  (npc:Jelly)

## Gem Shop

- INSTA OPERATION
- EMERALD BLING PENDANT
- ARCANIST CROWN
- DROP RATE KEYCHAIN
- EQUINOX PENGUINS
- SQUARE HYPER OBOL

## Tome

- Successful Jelly Operations

## Main Quest

- Jelly

## Npc

- Jelly

## Atom Collider

- Sulfur - Jelly Bloodcell Juicer

## Sushi

- Chromatic Nigiri

## Sections the bundle gained

- `JellyUPG`
