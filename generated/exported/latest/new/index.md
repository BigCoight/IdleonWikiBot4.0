# What 1.27 brought

Against **1.26**, the capture before it. Everything here is read off that comparison; if it disagrees with [the changelog](../changelog.md), the changelog is right.

| What | |
| --- | ---: |
| art | 30 |
| logic rules | 2 |
| daily gift code | 1 |
| card chance | 1 |
| card | 1 |
| class drop | 4 |
| enemy entry | 1 |
| enemy | 1 |
| monster drop | 1 |
| monster | 1 |
| event shop upgrade | 5 |
| event box facts | 6 |
| event shop history | 5 |
| card entry | 1 |
| det drops | 2 |
| item code grant | 3 |
| item detail | 8 |
| item entry | 1 |
| item | 1 |
| item source entry | 21 |
| item source | 4 |
| specific item | 8 |
| timely source | 10 |
| worn item | 4 |
| bonus entry | 22 |
| stat bonus | 2 |
| server var | 1 |
| display name | 10 |
| font glyph | 13 |
| hat rack hat | 1 |
| slab item order | 1 |
| research grid bonus | 1 |

## Art (30)

**9 of 30** have a name a repository knows. The rest are shown by the name the game's own code calls the file, which is unique.

The pictures are copied into `images/` beside this page, in `generated/exported/1.27/new/`. **They are not committed**, so the links below resolve on the machine that ran the capture and nowhere else -- `exported/latest/` carries this page without them.

| Name | Internal name | Bytes | Picture |
| --- | --- | ---: | --- |
| Giftmas Snowman Friend Card | `2CardsY26.png` | 1,235 | [open](images/2CardsY26.png) |
| Giftmas Snowman Friend Card | `CardsY26.png` | 1,018 | *1x copy (a family in overrides/layout/scale_families.toml)* |
| Comfy Fur Hat | `EquipmentHats153.png` | 1,162 | [open](images/EquipmentHats153.png) |
| -- | `EquipmentHats153_x1.png` | 990 | *1x copy (_x1)* |
| Bronze Tournament Honker | `EquipmentHats154.png` | 862 | [open](images/EquipmentHats154.png) |
| -- | `EquipmentHats154_x1.png` | 688 | *1x copy (_x1)* |
| Silver Tournament Honker | `EquipmentHats155.png` | 962 | [open](images/EquipmentHats155.png) |
| -- | `EquipmentHats155_x1.png` | 809 | *1x copy (_x1)* |
| Gold Tournament Honker | `EquipmentHats156.png` | 1,001 | [open](images/EquipmentHats156.png) |
| -- | `EquipmentHats156_x1.png` | 835 | *1x copy (_x1)* |
| Wreath Nametag | `EquipmentNametag46.png` | 1,346 | [open](images/EquipmentNametag46.png) |
| -- | `EquipmentNametag46_x1.png` | 1,141 | *1x copy (_x1)* |
| Wreath Nametag | `EquipmentNametagReplica46.png` | 1,197 | [open](images/EquipmentNametagReplica46.png) |
| -- | `EquipmentNametagReplica46_x1.png` | 1,141 | *1x copy (_x1)* |
| -- | `EventShopBuy72.png` | 1,269 | [open](images/EventShopBuy72.png) |
| -- | `EventShopBuy73.png` | 106 | [open](images/EventShopBuy73.png) |
| -- | `EventShopBuy74.png` | 106 | [open](images/EventShopBuy74.png) |
| -- | `EventShopBuy75.png` | 106 | [open](images/EventShopBuy75.png) |
| -- | `EventShopBuy76.png` | 106 | [open](images/EventShopBuy76.png) |
| -- | `NametagLeft_46.png` | 1,022 | [open](images/NametagLeft_46.png) |
| -- | `NametagMiddle_46.png` | 226 | [open](images/NametagMiddle_46.png) |
| -- | `NametagRight_46.png` | 1,043 | [open](images/NametagRight_46.png) |
| -- | `ban_r.png` | 60,949 | [open](images/ban_r.png) |
| -- | `playerselect15.png` | 11,550 | [open](images/playerselect15.png) |
| -- | `playerselect16.png` | 22,701 | [open](images/playerselect16.png) |
| -- | `playerselect17.png` | 23,423 | [open](images/playerselect17.png) |
| -- | `playerselect18.png` | 19,055 | [open](images/playerselect18.png) |
| -- | `playerselect19.png` | 23,538 | [open](images/playerselect19.png) |
| -- | `playerselect20.png` | 21,050 | [open](images/playerselect20.png) |
| Giftmas Snowman Friend | `xmasEvent5.png` | 8,496 | [open](images/xmasEvent5.png) |

## Sprite sheets

None. A sheet is one the image export placed under `Enemies/Sprites/`; any other new `sprite-*` picture is scenery or furniture and is in the table above.

## Logic

**2 rules** added to a function that already existed.

- `RunCodeOfType.EventShop_Rotation`
- `RunCodeOfType.Event_GameAnimation`

## Daily Gift Code

- 5

## Card Chance

- CardsY26

## Card

- Giftmas Snowman Friend Card  (Y26)

## Class Drop

- xmasEvent5/1
- xmasEvent5/2
- xmasEvent5/3
- xmasEvent5/4

## Enemy Entry

- xmasEvent5

## Enemy

- Giftmas Snowman Friend  (xmasEvent5)

## Monster Drop

- Giftmas Snowman Friend  (xmasEvent5)

## Monster

- xmasEvent5

## Event Shop Upgrade

- Sharp Pickaxe
- Golden Vine
- Lil Sack
- Omega Balls
- Nametag Opus

## Event Box Facts

- Quest113:67
- Quest113:68
- Quest113:69
- Quest113:70
- Quest113:71
- Quest113:72

## Event Shop History

- 68
- 69
- 70
- 71
- 72

## Card Entry

- CardsY26

## Det Drops

- Comfy Fur Hat  (EquipmentHats153)
- Alpine Beanie  (EquipmentHats124)

## Item Code Grant

- Wreath Nametag  (EquipmentNametag46)
- Gold Food Coupon  (Gfoodcoupon)
- Giftmas Gift  (Quest113)

## Item Detail

- Brimstone Fullhelm  (EquipmentHats151)
- Wreath Nametag  (EquipmentNametag46)
- Wreath Nametag  (EquipmentNametagReplica46)
- Comfy Fur Hat  (EquipmentHats153)
- Bronze Tournament Honker  (EquipmentHats154)
- Silver Tournament Honker  (EquipmentHats155)
- Gold Tournament Honker  (EquipmentHats156)
- CardsY26

## Item Entry

- EquipmentHats151

## Item

- Brimstone Fullhelm  (EquipmentHats151)

## Item Source Entry

- CardsY21:3
- CardsY26:1
- EquipmentHats111:4
- EquipmentHats124:2
- EquipmentHats124:3
- EquipmentHats125:3
- EquipmentHats126:3
- EquipmentHats129:3
- EquipmentHats153:1
- EquipmentHats153:2
- EquipmentNametag11:5
- EquipmentNametag14:4
- EquipmentNametag31:3
- EquipmentNametag46:1
- EquipmentNametag46:2
- FoodEvent1:7
- FoodEvent2:9
- FoodEvent3:7
- FoodEvent4:9
- Quest113:1
- Quest113:2

## Item Source

- Giftmas Snowman Friend Card  (CardsY26)
- Comfy Fur Hat  (EquipmentHats153)
- Wreath Nametag  (EquipmentNametag46)
- Giftmas Gift  (Quest113)

## Specific Item

- Brimstone Fullhelm  (EquipmentHats151)
- Wreath Nametag  (EquipmentNametag46)
- Wreath Nametag  (EquipmentNametagReplica46)
- Comfy Fur Hat  (EquipmentHats153)
- Bronze Tournament Honker  (EquipmentHats154)
- Silver Tournament Honker  (EquipmentHats155)
- Gold Tournament Honker  (EquipmentHats156)
- Giftmas Snowman Friend Card  (CardsY26)

## Timely Source

- EventBox:Quest113:FoodEvent1
- EventBox:Quest113:FoodEvent2
- EventBox:Quest113:FoodEvent3
- EventBox:Quest113:FoodEvent4
- EventBox:Quest113:EquipmentHats124
- EventBox:Quest113:EquipmentHats129
- EventBox:Quest113:EquipmentHats153
- EventBox:Quest113:CardsY26
- EventBox:Quest113:EquipmentNametag31
- EventMinigame::EquipmentNametag46

## Worn Item

- ItemRepo|EquipmentHats151
- ItemRepo|EquipmentHats154
- ItemRepo|EquipmentHats155
- ItemRepo|EquipmentHats156

## Bonus Entry

- ItemRepo | EquipmentHats123 |  | 25% All Afk Gain
- ItemRepo | EquipmentNametag46 |  | 100% Total Damage
- ItemRepo | EquipmentNametagReplica46 |  | 100% Total Damage
- CardRepo | Y26 |  | +{% Class EXP (Passive)
- ItemRepo | EquipmentHats123 |  | 30% Class Exp Multi
- ItemRepo | EquipmentHats151 |  | 50% Class Exp Multi
- ItemRepo | EquipmentHats153 |  | 1% Class Exp Multi
- HatRackHatRepo | EquipmentHats153 | 0 | %_CLASS_EXP_MULTI
- EventShopUpgradeRepo | Nametag Opus |  | Having 5 of the same nametag now gives 3.00x bonus
- EventShopUpgradeRepo | Golden Vine |  | +1 Golden Vine slot for the Cape Vine in W4
- GamingPalette | Magenta |  | }x extra King Tokens per hour
- ArmoryUpgradeRepo | State-Wide Propoganda |  | Boost EXP/hr of your chosen Rank Type by }x, which can be freely changed with the arrows above.
- EventShopUpgradeRepo | Sharp Pickaxe |  | Boosts Mining Efficiency by 2x
- ClamworksPromotionRepo | 2 |  | +10 LV/day for Kattlekruk bubbles
- ItemRepo | EquipmentHats151 |  | 
- ItemRepo | EquipmentHats154 |  | 
- ItemRepo | EquipmentHats155 |  | 
- ItemRepo | EquipmentHats156 |  | 
- ItemRepo | EquipmentHats151 |  | 70% Drop Rate
- CompanionRepo | w7c3 |  | Omega Balls now give 7x Arcade Bonus, and gives you {10 Omega Balls
- ResearchGridBonusRepo | 210 |  | All of Mining's Ore Munchers now earn }x more EXP for Rank up! More ranks, lower costs, bigger bonuses, better pizza papa jon
- EventShopUpgradeRepo | Lil Sack |  | All Ore Muncher costs are reduced by 3x

## Stat Bonus

- Gallery.InitializeNametagBonuses
- Stuff2.GoldCapeVinesOwned

## Server Var

- tgt_p

## Display Name

- Brimstone Fullhelm  (item:EquipmentHats151)
- Wreath Nametag  (item:EquipmentNametag46)
- Wreath Nametag  (item:EquipmentNametagReplica46)
- Comfy Fur Hat  (item:EquipmentHats153)
- Bronze Tournament Honker  (item:EquipmentHats154)
- Silver Tournament Honker  (item:EquipmentHats155)
- Gold Tournament Honker  (item:EquipmentHats156)
- Giftmas Snowman Friend  (monster:xmasEvent5)
- Giftmas Snowman Friend Card  (card:Y26)
- Giftmas Snowman Friend Card  (item:CardsY26)

## Font Glyph

- 109:25197
- 109:33639
- 109:33655
- 472:31070
- 496:38626
- 734:33750
- 734:33756
- 734:35780
- 734:36716
- 734:38556
- 777:69
- 777:81
- 777:113

## Hat Rack Hat

- Comfy Fur Hat  (EquipmentHats153)

## Slab Item Order

- Comfy Fur Hat  (EquipmentHats153)

## Research Grid Bonus

- Oresome Munchers  (210)

## Sections the bundle gained

None. A section is a table the game's own bundle carries; `sections-diff` is what finds them, and this patch added none.
