# Minehead

1.20b → 1.20c. *6 changed.*

### `BaseDMG`

- **Added** Thingies("DancingCoralBonus", 5, 0), additive
  <br>`+ Thingies("DancingCoralBonus", 5, 0)`

### `Button_Bonuses`

- **Removed** `cache.DNSM = s`

### `Button_REQ`

- **Added** `ButtonTasks_entry = CustomLists.ButtonTasks[floor(Minehead("Button_Task", 0, 0))][1] ButtonTasks_entry2 = CustomLists.ButtonTasks[floor(Minehead("Button_Task", 0, 0))][3]`
- **Retuned** `CustomLists.ButtonTasks[floor(Minehead("Button_Task", 0, 0))][1]  ->  ButtonTasks_entry`
- **Retuned** `CustomLists.ButtonTasks[floor(Minehead("Button_Task", 0, 0))][3]  ->  ButtonTasks_entry2`

### `Button_uHave`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0
-     then TotalStats("STR") else if t == 1
-     then TotalStats("AGI") else if t == 2
-     then TotalStats("WIS") else if t == 3
-     then TotalStats("LUK") else if t == 4
-     then save.OptionsListAccount[330] else if t == 5
-     then save.OptionsListAccount[358] else if t == 6
-     then save.OptionsListAccount[390] else if t == 7
-     then save.OptionsListAccount[391] else if t == 8
-     then save.StatueLevels[29][0] else if t == 9
-     then save.StatueLevels[2][0] else if t == 10
-     then save.StatueLevels[6][0] else if t == 11
-     then save.StatueLevels[8][0] else if t == 12
-     then save.StatueLevels[9][0] else if t == 13
-     then save.StatueLevels[15][0] else if t == 14
-     then save.StatueLevels[16][0] else if t == 15
-     then ExpMulti(0) else if t == 16
-     then TotalStats("Drop_Rarity") else if t == 17
-     then save.StampLevel[2][2] else if t == 18
-     then save.CauldronInfo[0][0] else if t == 19
-     then save.CauldronInfo[1][0] else if t == 20
-     then save.CauldronInfo[2][0] else if t == 21
-     then n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[12][0] else if t == 22
-     then if "Copper" in save.Printer
-     then save.Printer[round(save.Printer.indexOf("Copper") + 1)] else 0 else if t == 23
-     then save.OptionsListAccount[253] else if t == 24
-     then save.TotemInfo[0][0] + (save.TotemInfo[0][1] + (save.TotemInfo[0][2] + (save.TotemInfo[0][3] + (save.TotemInfo[0][4] + (save.TotemInfo[0][5] + (save.TotemInfo[0][6] + save.TotemInfo[0][7])))))) else if t == 25
-     then save.PetsStored[0][2] else if t == 26
-     then PetStuff("TotalTrekkingHR", "0", 5, 0) else if t == 27
-     then save.Ribbon[92] else if t == 28
-     then save.Meals[0][56] else if t == 29
-     then n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[84] else if t == 30
-     then save.Lv0[12] else if t == 31
-     then save.Lv0[17] else if t == 32
-     then save.Lv0[19] else if t == 33
-     then save.Lv0[1] else if t == 34
-     then save.Lv0[3] else if t == 35
-     then save.Lv0[14] else if t == 36
-     then save.Divinity[24] else if t == 37
-     then save.Sailing[1][0] else if t == 38
-     then Sailing("BoatArtiMulti", 0, 0) else if t == 39
-     then save.Gaming[0] else if t == 40
-     then save.GamingSprout[28][1] else if t == 41
-     then GamingStatType("PaletteLuck", 0, 0) else if t == 42
-     then len(save.Cards[1]) else if t == 43
-     then save.Summon[2][0] else if t == 44
-     then n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[143][9] else if t == 45
-     then FarmingStuffs("BeanTradeQTY", 0, 0) else if t == 46
-     then save.Ninja[102][1] else if t == 47
-     then max(0, 100 * (cache.DNSM.GfoodBonusMULTI - 1)) else if t == 48
-     then round(len(save.FarmCrop)) else if t == 49
-     then DamageDealed("Max") else if t == 50
-     then Spelunk("POW_base", 0, 0)
-     * Spelunk("POW_multi", 0, 0) else if t == 51
-     then save.Spelunk[1][4] else if t == 52
-     then save.Money else if t == 53
-     then save.OptionsListAccount[369] + 1 else if t == 54
-     then save.Sushi[4][3] else if t == 55
-     then save.OptionsListAccount[267] else if t == 56
-     then save.Bubba[0][0] else if t == 57 or t == 58 or t == 59 then 1 else 0
+ if t == 0:
+     return TotalStats("STR")
+ elif t == 1:
+     return TotalStats("AGI")
+ elif t == 2:
+     return TotalStats("WIS")
+ elif t == 3:
+     return TotalStats("LUK")
+ elif t == 4:
+     return save.OptionsListAccount[330]
+ elif t == 5:
+     return save.OptionsListAccount[358]
+ elif t == 6:
+     return save.OptionsListAccount[390]
+ elif t == 7:
+     return save.OptionsListAccount[391]
+ elif t == 8:
+     return save.StatueLevels[29][0]
+ elif t == 9:
+     return save.StatueLevels[2][0]
+ elif t == 10:
+     return save.StatueLevels[6][0]
+ elif t == 11:
+     return save.StatueLevels[8][0]
+ elif t == 12:
+     return save.StatueLevels[9][0]
+ elif t == 13:
+     return save.StatueLevels[15][0]
+ elif t == 14:
+     return save.StatueLevels[16][0]
+ elif t == 15:
+     return ExpMulti(0)
+ elif t == 16:
+     return TotalStats("Drop_Rarity")
+ elif t == 17:
+     return save.StampLevel[2][2]
+ elif t == 18:
+     return save.CauldronInfo[0][0]
+ elif t == 19:
+     return save.CauldronInfo[1][0]
+ elif t == 20:
+     return save.CauldronInfo[2][0]
+ elif t == 21:
+     return save.PixelHelperActor[8].ActorEvents_481._GenINFO[12][0]
+ elif t == 22:
+     return if "Copper" in save.Printer
+         then save.Printer[round(save.Printer.indexOf("Copper") + 1)] else 0
+ elif t == 23:
+     return save.OptionsListAccount[253]
+ elif t == 24:
+     return save.TotemInfo[0][0] + (save.TotemInfo[0][1] + (save.TotemInfo[0][2] + (save.TotemInfo[0][3] + (save.TotemInfo[0][4] + (save.TotemInfo[0][5] + (save.TotemInfo[0][6] + save.TotemInfo[0][7]))))))
+ elif t == 25:
+     return save.PetsStored[0][2]
+ elif t == 26:
+     return PetStuff("TotalTrekkingHR", "0", 5, 0)
+ elif t == 27:
+     return save.Ribbon[92]
+ elif t == 28:
+     return save.Meals[0][56]
+ elif t == 29:
+     return save.PixelHelperActor[4].ActorEvents_229._GenInfo[84]
+ elif t == 30:
+     return save.Lv0[12]
+ elif t == 31:
+     return save.Lv0[17]
+ elif t == 32:
+     return save.Lv0[19]
+ elif t == 33:
+     return save.Lv0[1]
+ elif t == 34:
+     return save.Lv0[3]
+ elif t == 35:
+     return save.Lv0[14]
+ elif t == 36:
+     return save.Divinity[24]
+ elif t == 37:
+     return save.Sailing[1][0]
+ elif t == 38:
+     return Sailing("BoatArtiMulti", 0, 0)
+ elif t == 39:
+     return save.Gaming[0]
+ elif t == 40:
+     return save.GamingSprout[28][1]
+ elif t == 41:
+     return GamingStatType("PaletteLuck", 0, 0)
+ elif t == 42:
+     return len(save.Cards[1])
+ elif t == 43:
+     return save.Summon[2][0]
+ elif t == 44:
+     return save.PixelHelperActor[24].ActorEvents_623._GenINFO[143][9]
+ elif t == 45:
+     return FarmingStuffs("BeanTradeQTY", 0, 0)
+ elif t == 46:
+     return save.Ninja[102][1]
+ elif t == 47:
+     return max(0, 100 * (cache.DNSM.GfoodBonusMULTI - 1))
+ elif t == 48:
+     return round(len(save.FarmCrop))
+ elif t == 49:
+     return DamageDealed("Max")
+ elif t == 50:
+     return Spelunk("POW_base", 0, 0)
+         * Spelunk("POW_multi", 0, 0)
+ elif t == 51:
+     return save.Spelunk[1][4]
+ elif t == 52:
+     return save.Money
+ elif t == 53:
+     return save.OptionsListAccount[369] + 1
+ elif t == 54:
+     return save.Sushi[4][3]
+ elif t == 55:
+     return save.OptionsListAccount[267]
+ elif t == 56:
+     return save.Bubba[0][0]
+ elif t == 57
+     or t == 58
+     or t == 59:
+     return 1
+ else:
+     return 0
```

### `CurrencyGain`

- **Added** Thingies("DancingCoralBonus", 5, 0), additive
  <br>`+ Thingies("DancingCoralBonus", 5, 0)`

### `CurrentOutgoingDMG`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.Mine_DMG_DN1 = 0
  cache.DNSM.Mine_DMG_DN2 = 1
  cache.DNSM.Mine_DMG_DN3 = 0
- for s in range(72):
-     if n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[33][s] == 1:
-         if n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s] >= 1
-             and n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s] < 10:
-             cache.DNSM.Mine_DMG_DN1 += n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s]
-         elif n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s] >= 10
-             and n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s] < 19:
-             cache.DNSM.Mine_DMG_DN1 += (n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s] + 1)
-         elif n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s] == 19:
+ for index in range(72):
+     if save.PixelHelperActor[27].ActorEvents_741._GenINFO[33][index] == 1:
+         if save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index] >= 1
+             and save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index] < 10:
+             e = cache.DNSM
+             e.Mine_DMG_DN1 = cache.DNSM.Mine_DMG_DN1 + save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index]
+         elif save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index] >= 10
+             and save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index] < 19:
+             cache.DNSM.Mine_DMG_DN1 += (save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index] + 1)
+         elif save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index] == 19:
              cache.DNSM.Mine_DMG_DN1 += -1
-         elif n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s] >= 20
-             and n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s] < 29:
-             cache.DNSM.Mine_DMG_DN2 *= "1.2 1.4 1.6 2.0 3 4 5 6 7 8 1 1 1 1".split(" ")[round(n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s] - 20)]
+         elif save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index] >= 20
+             and save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index] < 29:
+             cache.DNSM.Mine_DMG_DN2 *= "1.2 1.4 1.6 2.0 3 4 5 6 7 8 1 1 1 1".split(" ")[round(save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index] - 20)]
          cache.DNSM.Mine_DMG_DN3 += 1
- cache.DNSM.Mine_DMG_DN1 *= Minehead("BaseDMG", 0, 0)
- cache.DNSM.Mine_DMG_DN1 *= cache.DNSM.Mine_DMG_DN2
- cache.DNSM.Mine_DMG_DN1 *= (1 + n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[39] / 100)
- cache.DNSM.Mine_DMG_DN1 *= (
+ e = cache.DNSM
+ e.Mine_DMG_DN1 = cache.DNSM.Mine_DMG_DN1
+     * Minehead("BaseDMG", 0, 0)
+ e = cache.DNSM
+ e.Mine_DMG_DN1 = cache.DNSM.Mine_DMG_DN1
+     * cache.DNSM.Mine_DMG_DN2
+ e = cache.DNSM
+ e.Mine_DMG_DN1 = cache.DNSM.Mine_DMG_DN1
+     * (1 + save.PixelHelperActor[27].ActorEvents_741._GenINFO[39] / 100)
+ e = cache.DNSM
+ e.Mine_DMG_DN1 = cache.DNSM.Mine_DMG_DN1
+     * (
          1
          + cache.DNSM.Mine_DMG_DN3
          * Minehead("BonusDMGperTilePCT", 0, 0) / 100
      )
- cache.DNSM.Mine_DMG_DN1 *= pow(
+ e = cache.DNSM
+ e.Mine_DMG_DN1 = cache.DNSM.Mine_DMG_DN1
+     * pow(
          Minehead("BluecrownMulti", 0, 0),
-     n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[50]
+         save.PixelHelperActor[27].ActorEvents_741._GenINFO[50]
      )
- if n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[30] <= 1:
-     cache.DNSM.Mine_DMG_DN1 *= (1 + Minehead("UpgradeQTY", 11, 0) / 100)
+ if save.PixelHelperActor[27].ActorEvents_741._GenINFO[30] <= 1:
+     e = cache.DNSM
+     e.Mine_DMG_DN1 = cache.DNSM.Mine_DMG_DN1
+         * (1 + Minehead("UpgradeQTY", 11, 0) / 100)
  return cache.DNSM.Mine_DMG_DN1
```
