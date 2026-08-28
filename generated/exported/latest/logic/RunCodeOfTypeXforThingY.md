# RunCodeOfTypeXforThingY

17 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [atan2convert](#atan2convert)
- [BuyPrice](#buyprice)
- [CardLv](#cardlv)
- [CardsTillNextLV](#cardstillnextlv)
- [ChanceToHarvest](#chancetoharvest)
- [IsRGsuperAllowed](#isrgsuperallowed)
- [JusticeAccept](#justiceaccept)
- [JusticeReject](#justicereject)
- [KillroyRoom](#killroyroom)
- [ObolRerollCostFrag](#obolrerollcostfrag)
- [ObolRerollCostMoney](#obolrerollcostmoney)
- [OverkillStuffs](#overkillstuffs)
- [RevProwCalc](#revprowcalc)
- [SellPrice](#sellprice)
- [ShopQtyBonus](#shopqtybonus)
- [Stat2num](#stat2num)
- [TalentBannedforAllLV](#talentbannedforalllv)

---

### atan2convert

**Inputs:** `t`

```
if t >= 0 then 360 + -1 * t else -1 * t
```

### BuyPrice

**Inputs:** `t`

```
4
    * save.ItemDefinitionsGET[t].sellPrice
    * (1 - GetBribeBonus("2" = Mandatory Fire Sale) / 100)
```

**Uses:** `GetBribeBonus`  
**Reads:** `ItemDefinitionsGET`  

### CardLv

**Inputs:** `t`

```
cache.DNSM.cardLvCalco = 0
if save.Cards[0][t] > 0:
    cache.DNSM.cardLvCalco = 1
for s in range(round(4 + (RiftStuff("5starCards", 0) + Spelunk("6starCards", 0, 0)))):
    if "Boss3B" == t:
        if save.Cards[0][t] > 1.5 * pow(s + 1 + floor(s / 3), 2):
            cache.DNSM.cardLvCalco = s + 2
    elif len(n.__cast(save.PixelHelperActor[6].behaviors.getBehavior("ActorEvents_312"), jb)._GenINFO) < 46:
        cache.DNSM.cardLvCalco = 0
    elif save.Cards[0][t] > n.__cast(save.PixelHelperActor[6].behaviors.getBehavior("ActorEvents_312"), jb)._GenINFO[45][t][2]
      * pow(s + 1 + (floor(s / 3) + (16 * floor(s / 4) + 100 * floor(s / 5))), 2):
        cache.DNSM.cardLvCalco = s + 2
return if t in str(save.OptionsListAccount[603]).split(",") and cache.DNSM.cardLvCalco < 7 then 7
    else if t in str(save.OptionsListAccount[155]).split(",") and cache.DNSM.cardLvCalco < 6 then 6
    else cache.DNSM.cardLvCalco
```

**Uses:** `RiftStuff`, `Spelunk`, `__cast`, `getBehavior`, `split`  
**Reads:** `Cards`, `DNSM`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### CardsTillNextLV

**Inputs:** `t`

```
cache.DNSM.cardLvCalco2 = n.__cast(save.PixelHelperActor[6].behaviors.getBehavior("ActorEvents_312"), jb)._GenINFO[45][t][2]
    * pow(RunCodeOfTypeXforThingY("CardLv", t)
      + (floor(RunCodeOfTypeXforThingY("CardLv", t)
      / 4) + (16 * floor(RunCodeOfTypeXforThingY("CardLv", t) / 5)
      + 100 * floor(RunCodeOfTypeXforThingY("CardLv", t) / 6))), 2)
      - save.Cards[0][t]
return if cache.DNSM.cardLvCalco2 < 1000000 then ceil(cache.DNSM.cardLvCalco2)
    else cache.DNSM.cardLvCalco2
```

**Uses:** `RunCodeOfTypeXforThingY`, `__cast`, `getBehavior`  
**Reads:** `Cards`, `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### ChanceToHarvest

**Inputs:** `t`

```
if null != n.__cast(
    save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
)._TargetEnemy:
    s = n.__cast(
        n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._TargetEnemy.behaviors.getBehavior("ActorEvents_1"), C
    )._MonsterType
else:
save.OtherPlayers.Chnc2HarvTxt = s
if "Mining" == t:
    s = SkillStats("MiningEfficiency")
    s /= save.MonsterDefinitionsGET[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
    cache.DummyNumbersStatManager.Chnc2HarvDN = s
elif "Choppin" == t:
    s = SkillStats("ChoppinEfficiency")
    s /= save.MonsterDefinitionsGET[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
    cache.DummyNumbersStatManager.Chnc2HarvDN = s
elif "Catching" == t:
    s = SkillStats("CatchingEfficiency")
    s /= save.MonsterDefinitionsGET[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
    cache.DummyNumbersStatManager.Chnc2HarvDN = s
elif "Fishing" == t:
    s = SkillStats("FishingEfficiency")
    s /= save.MonsterDefinitionsGET[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
    cache.DummyNumbersStatManager.Chnc2HarvDN = s
elif "Cooking" == t:
    s = SkillStats("CookingEfficiency")
    s /= save.MonsterDefinitionsGET[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
    cache.DummyNumbersStatManager.Chnc2HarvDN = s
elif "Laboratory" == t:
    s = SkillStats("LaboratoryEfficiency")
    s /= save.MonsterDefinitionsGET[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
    cache.DummyNumbersStatManager.Chnc2HarvDN = s
elif "Spelunking" == t:
    s = Spelunk("SpelunkingEfficiency", 0, 0)
    s /= save.MonsterDefinitionsGET[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
    cache.DummyNumbersStatManager.Chnc2HarvDN = s
else:
    cache.DummyNumbersStatManager.Chnc2HarvDN = 0
return if cache.DummyNumbersStatManager.Chnc2HarvDN >= 0.25 then min(
    1.512
    * (cache.DummyNumbersStatManager.Chnc2HarvDN - 0.0763)
    / (cache.DummyNumbersStatManager.Chnc2HarvDN + 5), 1
) else 0
```

**Uses:** `SkillStats`, `Spelunk`, `__cast`, `getBehavior`  
**Reads:** `AFKtarget`, `DummyNumbersStatManager`, `MonsterDefinitionsGET`, `OtherPlayers`, `UserInfo`  

**Engine residue:** `engine-behavior`, `engine-cast`

### IsRGsuperAllowed

```
if RoyalG("ArmoryUpgBonus", 56, 0) >= 1 then 1 else 0
```

**Uses:** `RoyalG`  

### JusticeAccept

**Inputs:** `t`

```
if (t in str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[2])):
    cache.DNSM.JusticeAcceptzDN = 0
    for s in range(len(str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[2]).split("."))):
        if (t in str(str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[2]).split(".")[s])):
            cache.DNSM.JusticeAcceptzDN = StringTools.replace(
                str(str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[2]).split(".")[s]), t, ""
            )
            if t in str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[4]):
                cache.DNSM.JusticeAcceptzDN = round(
                    cache.DNSM.JusticeAcceptzDN
                    * ceil((n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[131]
                      + 1) / 5)
                )
            if "THE_HARBINGER" == str(RunCodeOfType("Justice_EnemyName")) and "c" == t:
                cache.DNSM.JusticeAcceptzDN = round(
                    cache.DNSM.JusticeAcceptzDN
                    * (1 + 0.25 * floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[131]
                      / 13))
                )
    return cache.DNSM.JusticeAcceptzDN
return 0
```

**Uses:** `RunCodeOfType`, `__cast`, `getBehavior`, `split`  
**Reads:** `CustomLists`, `DNSM`, `PixelHelperActor`  

**Follows on to:** [Justice_EnemyName](RunCodeOfType.md#justice_enemyname)

**Engine residue:** `engine-behavior`, `engine-cast`

### JusticeReject

**Inputs:** `t`

```
if (t in str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[3])):
    cache.DNSM.JusticeAcceptzDN = 0
    for s in range(len(str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[3]).split("."))):
        if t in str(str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[3]).split(".")[s]):
            cache.DNSM.JusticeAcceptzDN = StringTools.replace(
                str(str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[3]).split(".")[s]), t, ""
            )
            if t in str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[4]):
                cache.DNSM.JusticeAcceptzDN = round(
                    cache.DNSM.JusticeAcceptzDN
                    * ceil((n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[131]
                      + 1) / 5)
                )
    return cache.DNSM.JusticeAcceptzDN
return 0
```

**Uses:** `__cast`, `getBehavior`, `split`  
**Reads:** `CustomLists`, `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### KillroyRoom

```
if save.NONdummies[46] > 0 then 1 else 0
```

**Reads:** `NONdummies`  

### ObolRerollCostFrag

**Inputs:** `t`

```
ceil(0.8 * save.ItemDefinitionsGET[t].sellPrice)
```

**Reads:** `ItemDefinitionsGET`  

### ObolRerollCostMoney

**Inputs:** `t`

```
round(2 * pow(50 * pow(save.ItemDefinitionsGET[t].sellPrice, 1.5), 1.5))
```

**Reads:** `ItemDefinitionsGET`  

### OverkillStuffs

**Inputs:** `t` (read, then reused as a counter)

```
if save.CurrentMap >= 300:
    cache.DNSM.OverkillEXPONENT = 5
else:
    cache.DNSM.OverkillEXPONENT = 2
if t == 0:
    return if RunCodeOfTypeXforThingY("OverkillStuffs", "2") == 1 then r = save.MonsterDefinitionsGET
    r[save.AFKtarget].MonsterHPTotal else (r = save.MonsterDefinitionsGET
    r[save.AFKtarget].MonsterHPTotal
      * cache.DNSM.OverkillEXPONENT
      * pow(cache.DNSM.OverkillEXPONENT, RunCodeOfTypeXforThingY("OverkillStuffs", "2")
      - 1))
if (t == 1):
    return save.MonsterDefinitionsGET[save.AFKtarget].MonsterHPTotal
        * cache.DNSM.OverkillEXPONENT
        * pow(
            cache.DNSM.OverkillEXPONENT,
            RunCodeOfTypeXforThingY("OverkillStuffs", "2")
        )
if (t == 2):
    cache.DNSM.S2Nz4 = 1
    e = 0
    for (e < 50 and (s = e++
    DamageDealed("Max") >= save.MonsterDefinitionsGET[save.AFKtarget].MonsterHPTotal
      * cache.DNSM.OverkillEXPONENT
      * pow(cache.DNSM.OverkillEXPONENT, s + 1))):
        cache.DNSM.S2Nz4 = s + 2
    return cache.DNSM.S2Nz4
return if t == 3 then (t = DamageDealed("Max")
if t >= save.MonsterDefinitionsGET[save.AFKtarget].MonsterHPTotal
    * cache.DNSM.OverkillEXPONENT and save.TowerInfo[2] > 0.5:
    t = PlayerAccTot()
    t = t > 1.5
        * save.MonsterDefinitionsGET[save.AFKtarget].Defence
else:
    t = false
if t:
    1
else:
    0) else 1
```

**Uses:** `DamageDealed`, `PlayerAccTot`, `RunCodeOfTypeXforThingY`  
**Reads:** `AFKtarget`, `CurrentMap`, `DNSM`, `MonsterDefinitionsGET`, `TowerInfo`  

**Follows on to:** [Max](DamageDealed.md#max)

**Engine residue:** `post-increment`, `uncounted-loop`

### RevProwCalc

**Inputs:** `t`

```
cache.DNSM.RevProwCalcDN = 1
if "FIGHTING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
    cache.DNSM.RevProwCalcDN = 1
elif "MINING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
    cache.DNSM.RevProwCalcDN = 0.25 + ArbitraryCode("MiningProwess")
elif "CHOPPIN" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
    cache.DNSM.RevProwCalcDN = 0.25 + ArbitraryCode("ChopProwess")
elif "FISHING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
    cache.DNSM.RevProwCalcDN = 0.25 + ArbitraryCode("FishProwess")
elif "CATCHING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
    cache.DNSM.RevProwCalcDN = 0.25 + ArbitraryCode("CatchProwess")
elif "COOKING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
    cache.DNSM.RevProwCalcDN = 0.25 + ArbitraryCode("CookingProwess")
elif "LABORATORY" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
    cache.DNSM.RevProwCalcDN = 0.25 + ArbitraryCode("LaboratoryProwess")
elif "SPELUNKING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
    cache.DNSM.RevProwCalcDN = 0.25 + ArbitraryCode("SpelunkingProwess")
return if "FISHING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype then (save.MonsterDefinitionsGET = CustomMaps.FishPools
save.MonsterDefinitionsGET[save.AFKtarget][3][2]
  * pow(round(t), 1 / cache.DNSM.RevProwCalcDN)) else (save.MonsterDefinitionsGET = save.MonsterDefinitionsGET
save.MonsterDefinitionsGET[save.AFKtarget].Defence
  / 0.1 * pow(round(t), 1 / cache.DNSM.RevProwCalcDN))
```

**Uses:** `ArbitraryCode`  
**Reads:** `AFKtarget`, `CustomMaps`, `DNSM`, `MonsterDefinitionsGET`  

### SellPrice

**Inputs:** `t`

```
if cache.DNSM.ItemzzSellPricesz[t] is set then cache.DNSM.ItemzzSellPricesz[t] else cache.DNSM.ItemzzSellPricesz = save.ItemDefinitionsGET
if cache.DNSM.ItemzzSellPricesz[t] is set:
    round(
        save.ItemDefinitionsGET[t].sellPrice
        * (
            1
            + (
                GetBribeBonus("4" = Artificial Demand)
                + cache.DNSM.AlchVials.ShopSell
            ) / 100
        )
    )
else:
    1
```

**Uses:** `GetBribeBonus`  
**Reads:** `DNSM`, `ItemDefinitionsGET`  

### ShopQtyBonus

```
1 + (
    25 * AchieveStatus(306 = Sneaky Stealing)
    + GetBribeBonus("6" = Overstock Regulations)
    + StampBonus("ShopQty")
) / 100
```

**Uses:** `AchieveStatus`, `GetBribeBonus`, `StampBonus`  

### Stat2num

**Inputs:** `t`

```
s = t
cache.DNSM.S2Nz3 = s
if cache.DNSM.S2Nz3 < 1000:
    s = (pow(cache.DNSM.S2Nz3 + 1, 0.37) - 1) / 40
else:
    s = (cache.DNSM.S2Nz3 - 1000)
        / (cache.DNSM.S2Nz3 + 2500) * 0.5 + 0.297
cache.DNSM.S2Nz3 = s
return cache.DNSM.S2Nz3
```

**Reads:** `DNSM`  

### TalentBannedforAllLV

**Inputs:** `t`

```
if t >= 49 and t <= 59 or t == 149 or t == 374 or t == 539 or t == 505 or t > 614 then 1 else 0
```
