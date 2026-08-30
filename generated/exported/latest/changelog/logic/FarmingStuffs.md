# FarmingStuffs

1.20b → 1.20c. *9 changed.*

### `BeanTradeQTY`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.FarmiBeanDN = 0
+ e = save.FarmCrop
  u = 0
- for (u < len(t = keys(save.FarmCrop))):
-     h = keys(save.FarmCrop)[u++]
-     cache.DNSM.FarmiBeanDN2 = h
-     for i in range(len(CustomLists.SeedInfo)):
-         if cache.DNSM.FarmiBeanDN2 <= CustomLists.SeedInfo[i][3]:
-             cache.DNSM.FarmiBeanDN += save.FarmCrop[str(h)] * pow(2.5, i)
+ while u < len(t = keys(e)):
+     h = keys(e)[u++]
+     e = cache.DNSM
+     e.FarmiBeanDN2 = h
+     for index in range(len(CustomLists.SeedInfo)):
+         if cache.DNSM.FarmiBeanDN2 <= CustomLists.SeedInfo[index][3]:
+             e = cache.DNSM
+             e.FarmiBeanDN = cache.DNSM.FarmiBeanDN + save.FarmCrop[str(h)] * pow(2.5, index)
                  * pow(
                      1.08,
                      cache.DNSM.FarmiBeanDN2
-                     - CustomLists.SeedInfo[i][2]
+                     - CustomLists.SeedInfo[index][2]
                  )
              break
  return pow(cache.DNSM.FarmiBeanDN, 0.5)
      * (1 + FarmingStuffs("BasketUpgQTY", 0, 6) / 100)
      * (
          1
          + (
              25 * Ninja("EmporiumBonus", 15, 0)
              + 5 * AchieveStatus(363 = Crop Flooding)
              + FarmingStuffs("ExoticBonusQTY", 16, 0)
              + FarmingStuffs("ExoticBonusQTY", 17, 0)
              + FarmingStuffs("ExoticBonusQTY", 18, 0)
              + Summoning("VaultUpgBonus", 85, 0)
          ) / 100
      )
      * (1 + FarmingStuffs("ExoticBonusQTY", 19, 0) / 100)
      * (1 + FarmingStuffs("ExoticBonusQTY", 20, 0) / 100)
```

### `CropSCbonus`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0 and Ninja("EmporiumBonus", 27, 0) == 1 then 20
+ if t == 0
+     and Ninja("EmporiumBonus", 27, 0) == 1:
+     return 20
          * round(len(save.FarmCrop))
          * FarmingStuffs("CropSCbonMulti", 0, 0)
-     else if t == 1 and Ninja("EmporiumBonus", 24, 0) == 1
-     then pow(1.02, round(len(save.FarmCrop)))
+ elif t == 1
+     and Ninja("EmporiumBonus", 24, 0) == 1:
+     return pow(1.02, round(len(save.FarmCrop)))
          * FarmingStuffs("CropSCbonMulti", 0, 0)
-     else if t == 2 and Ninja("EmporiumBonus", 25, 0) == 1 then 8
+ elif t == 2
+     and Ninja("EmporiumBonus", 25, 0) == 1:
+     return 8
          * round(len(save.FarmCrop))
          * FarmingStuffs("CropSCbonMulti", 0, 0)
-     else if t == 3 and Ninja("EmporiumBonus", 26, 0) == 1
-     then pow(1.1, round(len(save.FarmCrop)))
+ elif t == 3
+     and Ninja("EmporiumBonus", 26, 0) == 1:
+     return pow(1.1, round(len(save.FarmCrop)))
          * FarmingStuffs("CropSCbonMulti", 0, 0)
-     else if t == 4 and Ninja("EmporiumBonus", 23, 0) == 1 then 15
+ elif t == 4
+     and Ninja("EmporiumBonus", 23, 0) == 1:
+     return 15
          * round(len(save.FarmCrop))
          * FarmingStuffs("CropSCbonMulti", 0, 0)
-     else if t == 5 and Ninja("EmporiumBonus", 28, 0) == 1 then 7
+ elif t == 5
+     and Ninja("EmporiumBonus", 28, 0) == 1:
+     return 7
          * round(len(save.FarmCrop))
          * FarmingStuffs("CropSCbonMulti", 0, 0)
-     else if t == 6 and Ninja("EmporiumBonus", 29, 0) == 1 then 0.1
+ elif t == 6
+     and Ninja("EmporiumBonus", 29, 0) == 1:
+     return 0.1
          * round(len(save.FarmCrop))
          * FarmingStuffs("CropSCbonMulti", 0, 0)
-     else if t == 7 and Ninja("EmporiumBonus", 38, 0) == 1
-     then round(max(0, len(save.FarmCrop) - 100))
+ elif t == 7
+     and Ninja("EmporiumBonus", 38, 0) == 1:
+     return round(max(0, len(save.FarmCrop) - 100))
          * FarmingStuffs("CropSCbonMulti", 0, 0)
-     else if t == 8 and Ninja("EmporiumBonus", 40, 0) == 1 then 5
+ elif t == 8
+     and Ninja("EmporiumBonus", 40, 0) == 1:
+     return 5
          * round(max(0, len(save.FarmCrop) - 200))
          * FarmingStuffs("CropSCbonMulti", 0, 0)
-     else if t == 9 and Ninja("EmporiumBonus", 44, 0) == 1
-     then round(max(0, floor((len(save.FarmCrop) - 200) / 10)))
-     * FarmingStuffs("CropSCbonMulti", 0, 0) else 0
+ elif t == 9
+     and Ninja("EmporiumBonus", 44, 0) == 1:
+     return round(max(0, floor((len(save.FarmCrop) - 200) / 10)))
+         * FarmingStuffs("CropSCbonMulti", 0, 0)
+ else:
+     return 0
```

### `ExoticBonusQTY`

- **Removed** `_ = [] cache.DNSM = _`
- **Removed** `_`
- **Retuned** `i  ->  index`

### `LandRankUpgBonusTOTAL`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0 then (1 + FarmingStuffs("LankRankUpgBonus", 3, 0) / 100)
+ if t == 0:
+     return (1 + FarmingStuffs("LankRankUpgBonus", 3, 0) / 100)
          * (1 + FarmingStuffs("LankRankUpgBonus", 10, 0) / 100)
-     * (1 + FarmingStuffs("LankRankUpgBonus", 15, 0) / 100) else if t == 1
-     then FarmingStuffs("LankRankUpgBonus", 8, 0) + FarmingStuffs("LankRankUpgBonus", 17, 0) else if t == 2
-     then FarmingStuffs("LankRankUpgBonus", 6, 0) + FarmingStuffs("LankRankUpgBonus", 13, 0) else if t == 3
-     then FarmingStuffs("LankRankUpgBonus", 7, 0) + (FarmingStuffs("LankRankUpgBonus", 11, 0) + FarmingStuffs("LankRankUpgBonus", 18, 0)) else if t == 4
-     then FarmingStuffs("LankRankUpgBonus", 5, 0) + (FarmingStuffs("LankRankUpgBonus", 12, 0) + FarmingStuffs("LankRankUpgBonus", 16, 0)) else 1
+         * (1 + FarmingStuffs("LankRankUpgBonus", 15, 0) / 100)
+ elif t == 1:
+     return FarmingStuffs("LankRankUpgBonus", 8, 0) + FarmingStuffs("LankRankUpgBonus", 17, 0)
+ elif t == 2:
+     return FarmingStuffs("LankRankUpgBonus", 6, 0) + FarmingStuffs("LankRankUpgBonus", 13, 0)
+ elif t == 3:
+     return FarmingStuffs("LankRankUpgBonus", 7, 0) + (FarmingStuffs("LankRankUpgBonus", 11, 0) + FarmingStuffs("LankRankUpgBonus", 18, 0))
+ elif t == 4:
+     return FarmingStuffs("LankRankUpgBonus", 5, 0) + (FarmingStuffs("LankRankUpgBonus", 12, 0) + FarmingStuffs("LankRankUpgBonus", 16, 0))
+ else:
+     return 1
```

### `LankRankUpgBonus`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 4 or t == 9 or t == 14 or t == 19 then max(1, getbonus2(1, 207, -1))
+ return if t in (4, 9, 14, 19) then max(1, getbonus2(1, 207, -1))
      * (1 + FarmingStuffs("ExoticBonusQTY", 14, 0) / 100)
      * CustomLists.NinjaInfo[36 = LankRankUpgBonus][floor(t)]
      * save.FarmRank[2][floor(t)]
      else max(1, getbonus2(1, 207, -1))
      * (1 + FarmingStuffs("ExoticBonusQTY", 14, 0) / 100)
      * (
          1.7
          * CustomLists.NinjaInfo[36 = LankRankUpgBonus][floor(t)]
          * save.FarmRank[2][floor(t)]
          / (save.FarmRank[2][floor(t)] + 80)
      )
```

### `MarketCostType`

- **Retuned** `_  ->  temp`
- **Added** `temp = CustomLists.MarketExoticInfo[floor(save.PixelHelperActor[24].ActorEvents_623._GenINFO[181][floor(i)])][2]`
- **Retuned** `e.FarmiDNmct  ->  cache.DNSM.FarmiDNmct`

### `NextCropChance`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if save.Lv0[16] < 2 then 0 else if t == 99
-     then (1 + FarmingStuffs("BasketUpgQTY", 0, 4) / 100)
+ if save.Lv0[16] < 2:
+     return 0
+ elif t == 99:
+     return (1 + FarmingStuffs("BasketUpgQTY", 0, 4) / 100)
          * (1 + Summoning("WinBonus", 10, 0) / 100)
          * (1 + Holes("LampBonuses", 2, 0) / 100)
          * (1 + SushiStuff("RoG_BonusQTY", 35, 0) / 100)
… 46 unchanged lines
                  + max(0, save.Lv0[16] - 250) * FarmingStuffs("ExoticBonusQTY", 8, 0)
              ) / 100
          )
-     else if FarmingStuffs("CropType", t, 0) == CustomLists.SeedInfo[floor(save.FarmPlot[floor(t)][0])][3] then 0
-     else (1 + FarmingStuffs("BasketUpgQTY", 0, 4) / 100)
+ elif FarmingStuffs("CropType", t, 0) == CustomLists.SeedInfo[floor(save.FarmPlot[floor(t)][0])][3]:
+     return 0
+ else:
+     return (1 + FarmingStuffs("BasketUpgQTY", 0, 4) / 100)
          * (1 + Summoning("WinBonus", 10, 0) / 100)
          * (1 + Holes("LampBonuses", 2, 0) / 100)
          * (1 + SushiStuff("RoG_BonusQTY", 35, 0) / 100)
… 46 unchanged lines
                  + max(0, save.Lv0[16] - 250) * FarmingStuffs("ExoticBonusQTY", 8, 0)
              ) / 100
          )
-     * n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[68][floor(save.FarmPlot[floor(t)][0])]
+         * save.PixelHelperActor[24].ActorEvents_623._GenINFO[68][floor(save.FarmPlot[floor(t)][0])]
          * pow(
              FarmingStuffs(
                  "NextCropChanceDENOM",
… 4 unchanged lines
```

### `NextCropChanceDENOM`

- **Retuned** a constant, 0.000069 becomes 0.00006942
  <br>`0.000069  ->  0.00006942`

### `StickersPerRow`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.StickerDN = 18
- for (FarmingStuffs("TotalStickers", 0, 0) > 4 * cache.DNSM.StickerDN):
+ while FarmingStuffs("TotalStickers", 0, 0) > 4 * cache.DNSM.StickerDN:
      cache.DNSM.StickerDN = floor(2.25 * cache.DNSM.StickerDN)
  return cache.DNSM.StickerDN
```
