# Sailing

37 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AncientChances](#ancientchances)
- [ArtifactBonus](#artifactbonus)
- [ArtifactChance](#artifactchance)
- [BoatArtiMulti](#boatartimulti)
- [BoatFrame](#boatframe)
- [BoatSlotsUnlocked](#boatslotsunlocked)
- [BoatSpeed](#boatspeed)
- [BoatUpgCostQty](#boatupgcostqty)
- [BoatUpgCostType](#boatupgcosttype)
- [BoatValue](#boatvalue)
- [BuyCaptainCost](#buycaptaincost)
- [BuyCaptainCostType](#buycaptaincosttype)
- [CaptainEXPgain](#captainexpgain)
- [CaptainEXPmulti](#captainexpmulti)
- [CaptainExpReq](#captainexpreq)
- [CaptainPedastalBonusGen](#captainpedastalbonusgen)
- [CaptainPedastalBonusQTYGen](#captainpedastalbonusqtygen)
- [CaptainPedastalTypeGen](#captainpedastaltypegen)
- [CaptainSlotsUnlocked](#captainslotsunlocked)
- [CloudDiscoverBonus](#clouddiscoverbonus)
- [DaveyJonesBonus](#daveyjonesbonus)
- [EldritchChances](#eldritchchances)
- [IslandDistance](#islanddistance)
- [LootMulti](#lootmulti)
- [MaxChests](#maxchests)
- [Minimumtraveltime](#minimumtraveltime)
- [NewCaptBoatSlot](#newcaptboatslot)
- [OmnipotentChances](#omnipotentchances)
- [RareTreasureChance](#raretreasurechance)
- [SailingExpMulti](#sailingexpmulti)
- [SlabboBonus](#slabbobonus)
- [SlabboBonus_AllMulti](#slabbobonus_allmulti)
- [SovereignChances](#sovereignchances)
- [TranscendentChances](#transcendentchances)
- [TreasureGoldBarConvert](#treasuregoldbarconvert)
- [VerisimilitudeChances](#verisimilitudechances)
- [VerisimilitudeUnlocked](#verisimilitudeunlocked)

---

### AncientChances

**Inputs:** `i`

```python
if i < 3 then 850 else (1000 + (i - 3)
  * FirebaseStorage.getServerVarLoad("AncientOddPerIsland"))
    / (1 + FirebaseStorage.getServerVarLoad("AncientArtiPCT") / 100)
```

### ArtifactBonus

**Inputs:** `i`, `s` (read, then reused as a counter)

```python
Sailing_entry = save.Sailing[3][floor(i)]
if s == 1:
    if Sailing_entry == 2:
        return CustomLists.ArtifactInfo[floor(i)][6]
    elif Sailing_entry == 3:
        return CustomLists.ArtifactInfo[floor(i)][8]
    elif Sailing_entry == 4:
        return CustomLists.ArtifactInfo[floor(i)][10]
    elif Sailing_entry == 5:
        return CustomLists.ArtifactInfo[floor(i)][12]
    elif Sailing_entry == 6:
        return CustomLists.ArtifactInfo[floor(i)][14]
    elif Sailing_entry == 7:
        return CustomLists.ArtifactInfo[floor(i)][16]
    else:
        return 0
if i == -1:
    temp = []
    r = cache.DNSM
    cache.DNSM.SailzArtiBonusL = temp
    s = 0
    cache.DNSM.SailzArtiBonusDN = 0
    while s < len(CustomLists.ArtifactInfo):
        s += 1
        cache.DNSM.SailzArtiBonusL.push(0)
    for index in range(len(CustomLists.ArtifactInfo)):
        Sailing_entry = save.Sailing[3][index]
        if Sailing_entry == 0:
            cache.DNSM.SailzArtiBonusL[index] = 0
        else:
            cache.DNSM.SailzArtiBonusL[index] = CustomLists.ArtifactInfo[index][3]
        if index in (2, 10, 18, 20, 999):
            cache.DNSM.SailzArtiBonusL[index] *= (1 + MainframeBonus(15) / 100)
                * Sailing("SlabboBonus_AllMulti", 0, 0)
                * floor(max(0, len(save.Cards[1]) - 500) / 10)
        elif index == 1:
            cache.DNSM.SailzArtiBonusL[index] *= cache.DNSM.CalcTalentMAP[620]
        elif index == 11:
            cache.DNSM.SailzArtiBonusL[index] *= min(cache.DNSM.CalcTalentMAP[620], 200
              + 200 * (save.Sailing[3][11] - 1))
        elif index == 3:
            cache.DNSM.SailzArtiBonusL[index] *= save.Lv0[13]
        elif index == 23:
            cache.DNSM.SailzArtiBonusL[index] *= save.Lv0[15]
        elif index == 5:
            cache.DNSM.SailzArtiBonusL[index] *= save.Lv0[13]
        elif index == 25:
            temp = cache.DNSM.SailzArtiBonusL
            u = cache.DNSM.SailzArtiBonusL[index]
            r = CustomMaps.ClassStatTypes
            temp[index] = u
                * floor(
                    TotalStats(str(r[str(ReturnClasses(save.CharacterClass)[0])][0]))
                      / 100
                )
        elif index == 8:
            cache.DNSM.SailzArtiBonusDN = 0
            for index2 in range(len(save.GetPlayersUsernames)):
                r = cache.DNSM
                r.SailzArtiBonusDN = cache.DNSM.SailzArtiBonusDN + WorkbenchStuff(
                    "PlayerBuildSpd", index2, 0
                )
            cache.DNSM.SailzArtiBonusL[index] *= getLOG(cache.DNSM.SailzArtiBonusDN)
        elif index == 13:
            cache.DNSM.SailzArtiBonusL[index] *= getLOG(save.Meals[2][0])
        elif index == 27:
            cache.DNSM.SailzArtiBonusL[index] *= getLOG(save.Sailing[1][0])
        elif index == 29:
            cache.DNSM.SailzArtiBonusL[index] *= getLOG(save.Divinity[39])
        if "The_artifact's_main_bonus_is_doubled!" == CustomLists.ArtifactInfo[index][5]
            and Sailing_entry == 2:
            cache.DNSM.SailzArtiBonusL[index] = 2 * cache.DNSM.SailzArtiBonusL[index]
        elif "The_artifact's_main_bonus_is_tripled!" == CustomLists.ArtifactInfo[index][7]
            and Sailing_entry == 3:
            cache.DNSM.SailzArtiBonusL[index] = 3 * cache.DNSM.SailzArtiBonusL[index]
        elif "The_artifact's_main_bonus_is_quadrupled!" == CustomLists.ArtifactInfo[index][9]
            and Sailing_entry == 4:
            cache.DNSM.SailzArtiBonusL[index] = 4 * cache.DNSM.SailzArtiBonusL[index]
        elif "The_artifact's_main_bonus_is_quintupled!" == CustomLists.ArtifactInfo[index][11]
            and Sailing_entry == 5:
            cache.DNSM.SailzArtiBonusL[index] = 5 * cache.DNSM.SailzArtiBonusL[index]
        elif "The_artifact's_main_bonus_is_sixtupled!" == CustomLists.ArtifactInfo[index][13]
            and Sailing_entry == 6:
            cache.DNSM.SailzArtiBonusL[index] = 6 * cache.DNSM.SailzArtiBonusL[index]
        elif "The_artifact's_main_bonus_is_seventupled!" == CustomLists.ArtifactInfo[index][15]
            and Sailing_entry == 7:
            cache.DNSM.SailzArtiBonusL[index] = 7 * cache.DNSM.SailzArtiBonusL[index]
if i == 25 and save.Sailing[3][25] != 0:
    cache.DNSM.SailzArtiBonusL[25] = CustomLists.ArtifactInfo[25 = ArtifactBonus][3]
    temp = cache.DNSM.SailzArtiBonusL
    u = cache.DNSM.SailzArtiBonusL[25]
    r = CustomMaps.ClassStatTypes
    temp[25] = u
        * floor(
            TotalStats(str(r[str(ReturnClasses(save.CharacterClass)[0])][0])) / 100
        )
    if "The_artifact's_main_bonus_is_doubled!" == CustomLists.ArtifactInfo[25 = ArtifactBonus][5]
        and save.Sailing[3][25] == 2:
        cache.DNSM.SailzArtiBonusL[25] = 2 * cache.DNSM.SailzArtiBonusL[25]
    if "The_artifact's_main_bonus_is_tripled!" == CustomLists.ArtifactInfo[25 = ArtifactBonus][7]
        and save.Sailing[3][25] == 3:
        cache.DNSM.SailzArtiBonusL[25] = 3 * cache.DNSM.SailzArtiBonusL[25]
    if "The_artifact's_main_bonus_is_quadrupled!" == CustomLists.ArtifactInfo[25 = ArtifactBonus][9]
        and save.Sailing[3][25] == 4:
        cache.DNSM.SailzArtiBonusL[25] = 4 * cache.DNSM.SailzArtiBonusL[25]
    if "The_artifact's_main_bonus_is_quintupled!" == CustomLists.ArtifactInfo[25 = ArtifactBonus][11]
        and save.Sailing[3][25] == 5:
        cache.DNSM.SailzArtiBonusL[25] = 5 * cache.DNSM.SailzArtiBonusL[25]
    if "The_artifact's_main_bonus_is_sixtupled!" == CustomLists.ArtifactInfo[25 = ArtifactBonus][13]
        and save.Sailing[3][25] == 6:
        cache.DNSM.SailzArtiBonusL[25] = 6 * cache.DNSM.SailzArtiBonusL[25]
    if "The_artifact's_main_bonus_is_seventupled!" == CustomLists.ArtifactInfo[25 = ArtifactBonus][15]
        and save.Sailing[3][25] == 7:
        cache.DNSM.SailzArtiBonusL[25] = 7 * cache.DNSM.SailzArtiBonusL[25]
r = cache.DNSM
return if cache.DNSM.SailzArtiBonusL is set
    then cache.DNSM.SailzArtiBonusL[floor(max(0, i))] else 0
```

**Uses:** `MainframeBonus`, `ReturnClasses`, `Sailing`, `TotalStats`, `WorkbenchStuff`, `getLOG`, `push`  
**Reads:** `Cards`, `CharacterClass`, `CustomLists`, `CustomMaps`, `DNSM`, `Divinity`, `GetPlayersUsernames`, `Lv0`, `Meals`, `Sailing`  

**Engine residue:** `uncounted-loop`

### ArtifactChance

**Inputs:** `i` (read, then reused as a counter)

```python
SailChests_entry2 = save.SailChests[0][1]
SailChests_entry = save.SailChests[0][2]
if len(save.SailChests) > 0:
    cache.DNSM.SailzDN = 0
    for o in range(floor(SailChests_entry2)):
        cache.DNSM.SailzDN += CustomLists.IslandInfobox[o][2]
    if i == 1:
        cache.DNSM.SailzDN2 = 1
        for index in range(floor(CustomLists.IslandInfobox[floor(SailChests_entry2)][2])):
            if save.Sailing[3][floor(cache.DNSM.SailzDN + index)] == 0:
                cache.DNSM.SailzDN2 *= (
                    1 - SailChests_entry
                    / CustomLists.ArtifactInfo[floor(cache.DNSM.SailzDN + index)][2]
                )
            elif save.Sailing[3][floor(cache.DNSM.SailzDN + index)] == 1:
                cache.DNSM.SailzDN2 *= (1
                  - SailChests_entry / Sailing("AncientChances", SailChests_entry2, 0))
            elif save.Sailing[3][floor(cache.DNSM.SailzDN + index)] == 2
                and save.Rift[0] > 29:
                cache.DNSM.SailzDN2 *= (1
                  - SailChests_entry / Sailing("EldritchChances", SailChests_entry2, 0))
            elif save.Sailing[3][floor(cache.DNSM.SailzDN + index)] == 3
                and Ninja("EmporiumBonus", 35, 0) == 1:
                cache.DNSM.SailzDN2 *= (1
                  - SailChests_entry / Sailing("SovereignChances", SailChests_entry2, 0))
            elif save.Sailing[3][floor(cache.DNSM.SailzDN + index)] == 4
                and Spelunk("OmnipotentArtifactsUnlocked", 0, 0) == 1:
                cache.DNSM.SailzDN2 *= (1
                  - SailChests_entry / Sailing("OmnipotentChances", SailChests_entry2, 0))
            elif save.Sailing[3][floor(cache.DNSM.SailzDN + index)] == 5
                and ResearchStuff("TranscendentArtifactsUnlocked", 0, 0) == 1:
                cache.DNSM.SailzDN2 *= (1
                  - SailChests_entry / Sailing("TranscendentChances", SailChests_entry2, 0))
            elif save.Sailing[3][floor(cache.DNSM.SailzDN + index)] == 6
                and Sailing("VerisimilitudeUnlocked", 0, 0) == 1:
                cache.DNSM.SailzDN2 *= (1
                  - SailChests_entry / Sailing("VerisimilitudeChances", SailChests_entry2, 0))
        return if cache.DNSM.SailzDN2 > 1 then 100 else 100
            * min(1, 1 - cache.DNSM.SailzDN2)
    cache.DNSM.SailzDN2 = -1
    for o in range(floor(CustomLists.IslandInfobox[floor(SailChests_entry2)][2])):
        if save.Sailing[3][floor(cache.DNSM.SailzDN + o)] == 0:
            if randomFloat() < SailChests_entry / CustomLists.ArtifactInfo[floor(cache.DNSM.SailzDN + o)][2]:
                save.Sailing[3][floor(cache.DNSM.SailzDN + o)] = 1
                cache.DNSM.SailzDN2 = cache.DNSM.SailzDN + o
                break
        elif save.Sailing[3][floor(cache.DNSM.SailzDN + o)] == 1:
            if randomFloat() < SailChests_entry / Sailing("AncientChances", SailChests_entry2, 0):
                save.Sailing[3][floor(cache.DNSM.SailzDN + o)] = 2
                cache.DNSM.SailzDN2 = 100 * (cache.DNSM.SailzDN + o)
                break
        elif save.Sailing[3][floor(cache.DNSM.SailzDN + o)] == 2 and save.Rift[0] > 29:
            if randomFloat() < SailChests_entry / Sailing("EldritchChances", SailChests_entry2, 0):
                save.Sailing[3][floor(cache.DNSM.SailzDN + o)] = 3
                cache.DNSM.SailzDN2 = 10000 * (cache.DNSM.SailzDN + o)
                break
        elif save.Sailing[3][floor(cache.DNSM.SailzDN + o)] == 3
            and Ninja("EmporiumBonus", 35, 0) == 1:
            if randomFloat() < SailChests_entry / Sailing("SovereignChances", SailChests_entry2, 0):
                save.Sailing[3][floor(cache.DNSM.SailzDN + o)] = 4
                cache.DNSM.SailzDN2 = 1000000 * (cache.DNSM.SailzDN + o)
                break
        elif save.Sailing[3][floor(cache.DNSM.SailzDN + o)] == 4
            and Spelunk("OmnipotentArtifactsUnlocked", 0, 0) == 1:
            if randomFloat() < SailChests_entry / Sailing("OmnipotentChances", SailChests_entry2, 0):
                save.Sailing[3][floor(cache.DNSM.SailzDN + o)] = 5
                cache.DNSM.SailzDN2 = 100000000 * (cache.DNSM.SailzDN + o)
                break
        elif save.Sailing[3][floor(cache.DNSM.SailzDN + o)] == 5
            and ResearchStuff("TranscendentArtifactsUnlocked", 0, 0) == 1:
            if randomFloat() < SailChests_entry / Sailing("TranscendentChances", SailChests_entry2, 0):
                save.Sailing[3][floor(cache.DNSM.SailzDN + o)] = 6
                cache.DNSM.SailzDN2 = 10000000000 * (cache.DNSM.SailzDN + o)
                break
        elif save.Sailing[3][floor(cache.DNSM.SailzDN + o)] == 6
            and Sailing("VerisimilitudeUnlocked", 0, 0) == 1
            and randomFloat() < SailChests_entry / Sailing("VerisimilitudeChances", SailChests_entry2, 0):
            save.Sailing[3][floor(cache.DNSM.SailzDN + o)] = 7
            cache.DNSM.SailzDN2 = 1000000000000 * (cache.DNSM.SailzDN + o)
            break
    return cache.DNSM.SailzDN2
return 0
```

**Uses:** `Ninja`, `ResearchStuff`, `Sailing`, `Spelunk`  
**Reads:** `CustomLists`, `DNSM`, `Rift`, `SailChests`, `Sailing`  

### BoatArtiMulti

**Inputs:** `i`

```python
max(
    1,
    (
        1
        + (
            Sailing("ArtifactBonus", 3, 0)
            + CaptBonusCalc(
                3,
                save.Boats[floor(i)][0]
            )
            + Breeding("ShinyBonusS", "Nah", 21, -1)
            + 20 * RandomEvent("FractalIslandBonus", 3, 999)
            + GetBribeBonus("34" = Artifact Pilfering)
            + 25 * min(30, save.NONdummies[60])
            + ArcadeBonus(32 = +{% Artifact Find)
            + ArcadeBonus(66 = +{% Artifact Find)
            + Holes("B_UPG", 55, 0)
            + FarmingStuffs("StickerBonus", 2, 99)
            + ResearchStuff("Grid_Bonus", 109, 0)
            + Summoning("VaultUpgBonus", 63, 0)
        ) / 100
    )
    * (1 + cache.DNSM.StarSigns[61] / 100)
    * (1 + FarmingStuffs("StickerBonus", 2, 100) / 100)
    * MenagerieStuff("NightmarinerBon", 0, 0)
    * max(
        1,
        min(2, 1 + 2 * Companions(154 = Glimbo))
        + CompLV2(154)
    )
    * max(1, RandomEvent("KillroyBonuses", 0, 0))
    * (1 + Minehead("Button_Bonuses", 3, 0) / 100)
    * (1 + ResearchStuff("Grid_Bonus", 106, 0) / 100)
    * (1 + cache.DNSM.AlchVials["6turtle"] / 100)
    * max(1, pow(1.5, Stuff2("PurpleChestSlugsOwned", 0, 0)))
    * (1 + SushiStuff("RoG_BonusQTY", 7, 0) / 100)
    * (1 + Summoning("WinBonus", 3, 0) / 100)
    * (1 + JellyOperation("RoG_BonusQTY", 19, 0) / 100)
    * Sailing("DaveyJonesBonus", i, 0)
    * (1 + MainframeBonus(14) / 100)
    * (1 + Thingies("LoreEpiBon", 3, 0) / 100)
    * (1 + Ninja("PristineBon", 2, 0) / 100)
    * (1 + Summoning("VotingBonusz", 20, 0) / 100)
    * (1 + Companions(43 = Litterfish))
    * max(1, Companions(56 = Magni Pufferfin) / 5)
    * (1 + Holes("MonumentROGbonuses", 1, 2) / 100)
    * (1 + FarmingStuffs("ExoticBonusQTY", 45, 0) / 100)
    * (1 + OreMunch("UpgBonus", 0, 2) / 100)
    * (1 + GamingStatType("PaletteBonus", 5, 0) / 100)
    * max(
        1,
        pow(1.02, len(save.Spelunk[6]))
        * GamingStatType("SuperBitType", 26, 0)
    )
)
```

**Uses:** `ArcadeBonus`, `Breeding`, `CaptBonusCalc`, `CompLV2`, `Companions`, `FarmingStuffs`, `GamingStatType`, `GetBribeBonus`, `Holes`, `JellyOperation`, `MainframeBonus`, `MenagerieStuff`, `Minehead`, `Ninja`, `OreMunch`, `RandomEvent`, `ResearchStuff`, `Sailing`, `Stuff2`, `Summoning`, `SushiStuff`, `Thingies`  
**Reads:** `Boats`, `DNSM`, `NONdummies`, `Spelunk`  

### BoatFrame

**Inputs:** `i`

```python
cache.DNSM.SailzDN = save.Boats[floor(i)][3] + save.Boats[floor(i)][5]
if cache.DNSM.SailzDN < 25:
    return 0
elif cache.DNSM.SailzDN < 50:
    return 1
elif cache.DNSM.SailzDN < 100:
    return 2
elif cache.DNSM.SailzDN < 200:
    return 3
elif cache.DNSM.SailzDN < 300:
    return 4
elif cache.DNSM.SailzDN < 400 or ResearchStuff("Grid_Bonus", 105, 1) == 0:
    return 5
elif cache.DNSM.SailzDN < 600 or MenagerieStuff("UnlockOwned", 13, 0) == 0:
    return 6
else:
    return 7
```

**Uses:** `MenagerieStuff`, `ResearchStuff`  
**Reads:** `Boats`, `DNSM`  

### BoatSlotsUnlocked

```python
round(1 + save.Sailing[2][1 = Highest boat slot unlocked])
```

**Reads:** `Sailing`  

### BoatSpeed

**Inputs:** `i`, `s`

```python
Boats_entry2 = save.Boats[floor(i)][0]
Boats_entry = save.Boats[floor(i)][5]
cache.DNSM.SailzDN3 = (
    1
    + (
        Divinity("Bonus_Minor", -1, 6)
        + 4 * RunCodeOfTypeXforThingY("CardLv", "w5c1")
        + 6 * RunCodeOfTypeXforThingY("CardLv", "Boss5A")
        + cache.DNSM.AlchBubbles.Y1
    ) / 125
)
    * Sailing("DaveyJonesBonus", i, 0)
    * (1 + Divinity("BlesssBonus", 4, 0) / 100)
    * (1 + Divinity("BlesssBonus", 6, 0) / 100)
    * (1 + Summoning("VotingBonusz", 24, 0) / 100)
    * (
        1
        + (
            Divinity("BlesssBonus", 9, 0)
            + Sailing("ArtifactBonus", 10, 0)
            + StampBonus("SailSpd")
            + ArbitraryCode("StatueBonusGiven24")
            + MealBonus("Sailing")
            + cache.DNSM.AlchVials.SailSpd
            + 17 * RiftStuff("RiftSkillBonus,12", 1)
            + GamingStatType("MSA_Bonus", 2, 0)
            + cache.DNSM.StarSigns[63]
            + Summoning("VaultUpgBonus", 62, 0)
        ) / 125
    )
if s == 6:
    return (10 + (5 + pow(floor((Boats_entry + 1) / 7), 2)) * (Boats_entry + 1))
        * (1 + CaptBonusCalc(0, Boats_entry2) / 100)
        * cache.DNSM.SailzDN3
elif s == 4:
    return (10 + (5 + pow(floor(Boats_entry / 7), 2)) * Boats_entry)
        * (1 + CaptBonusCalc(0, Boats_entry2) / 100)
        * cache.DNSM.SailzDN3
elif save.Boats[floor(i)][1] >= 0 and save.Boats[floor(i)][2] == 0:
    return min(
        (10 + (5 + pow(floor(Boats_entry / 7), 2)) * Boats_entry)
        * (1 + CaptBonusCalc(0, Boats_entry2) / 100)
        * cache.DNSM.SailzDN3, 60
        * CustomLists.IslandInfo[floor(save.Boats[floor(i)][1])][1]
        / Sailing("Minimumtraveltime", 0, 0)
    )
else:
    return (10 + (5 + pow(floor(Boats_entry / 7), 2)) * Boats_entry)
        * (1 + CaptBonusCalc(0, Boats_entry2) / 100)
        * cache.DNSM.SailzDN3
```

**Uses:** `ArbitraryCode`, `CaptBonusCalc`, `Divinity`, `GamingStatType`, `MealBonus`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `Sailing`, `StampBonus`, `Summoning`  
**Reads:** `Boats`, `CustomLists`, `DNSM`  

### BoatUpgCostQty

**Inputs:** `i`, `s`

```python
cache.DNSM.SailzDN2 = save.Boats[floor(i)][round(3 + 2 * s)]
cache.DNSM.SailzCR = 1 / (1 + max(0, 0.43 * Summoning("EventShopOwned", 55, 0)))
SailzDN2_value3 = (2 + cache.DNSM.SailzDN2)
    * pow(
        1.12 - 0.07
        * cache.DNSM.SailzDN2
        / (cache.DNSM.SailzDN2 + 200),
        cache.DNSM.SailzDN2
    )
    * cache.DNSM.SailzCR
if Sailing("BoatUpgCostType", i, s) == 0:
    SailzDN2_value = (5 + 4 * cache.DNSM.SailzDN2)
        * pow(
            1.17 - 0.12
            * cache.DNSM.SailzDN2
            / (cache.DNSM.SailzDN2 + 200),
            cache.DNSM.SailzDN2
        )
        * cache.DNSM.SailzCR
    return if SailzDN2_value < 1000000 then floor(SailzDN2_value) else SailzDN2_value
elif Sailing("BoatUpgCostType", i, s) % 2 == 1:
    SailzDN2_value2 = (5 + 2 * cache.DNSM.SailzDN2)
        * pow(
            1.15 - 0.1
            * cache.DNSM.SailzDN2
            / (cache.DNSM.SailzDN2 + 200),
            cache.DNSM.SailzDN2
        )
        * cache.DNSM.SailzCR
    return if SailzDN2_value2 < 1000000 then floor(SailzDN2_value2) else SailzDN2_value2
elif SailzDN2_value3 < 1000000:
    return floor(SailzDN2_value3)
else:
    return SailzDN2_value3
```

**Uses:** `Sailing`, `Summoning`  
**Reads:** `Boats`, `DNSM`  

### BoatUpgCostType

**Inputs:** `i`, `s`

```python
if s == 0:
    return if i < 4 then 0 else min(30, 1 + 2 * (i - 4))
elif i < 2:
    return i
elif i < 5:
    return 1 + 2 * (i - 2)
else:
    return min(30, 2 * (i - 4))
```

### BoatValue

**Inputs:** `i`, `s`

```python
Boats_entry = save.Boats[floor(i)][3]
return if s == 6 then (5 + (2 + pow(floor((Boats_entry + 1) / 8), 2))
  * (Boats_entry + 1))
    * (
        1
        + CaptBonusCalc(
            1,
            save.Boats[floor(i)][0]
        ) / 100
    )
    * Sailing("DaveyJonesBonus", i, 0)
    * Sailing("LootMulti", 0, 0) else (5
      + (2 + pow(floor(Boats_entry / 8), 2))
      * Boats_entry)
    * (
        1
        + CaptBonusCalc(
            1,
            save.Boats[floor(i)][0]
        ) / 100
    )
    * Sailing("DaveyJonesBonus", i, 0)
    * Sailing("LootMulti", 0, 0)
```

**Uses:** `CaptBonusCalc`, `Sailing`  
**Reads:** `Boats`  

### BuyCaptainCost

```python
cache.DNSM.SailzDL = save.Captains[floor(30
  + save.PixelHelperActor[23].ActorEvents_577._GenINFO[30])]
cache.DNSM.SailzDN = 2
    * cache.DNSM.SailzDL[1] + (2 * cache.DNSM.SailzDL[2]
      + (cache.DNSM.SailzDL[5] + cache.DNSM.SailzDL[6]))
return pow(8, 1 + cache.DNSM.SailzDL[0])
    * (1 + pow(cache.DNSM.SailzDN, 2) / 100)
```

**Reads:** `Captains`, `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### BuyCaptainCostType

```python
0
```

### CaptainEXPgain

**Inputs:** `i`

```python
CustomLists.IslandInfo[floor(i)][8]
    * Sailing("CaptainEXPmulti", 0, 0)
```

**Uses:** `Sailing`  
**Reads:** `CustomLists`  

### CaptainEXPmulti

```python
Sailing("DaveyJonesBonus", 0, 0)
    * (1 + Summoning("VotingBonusz", 24, 0) / 100)
    * max(1, 4 * Companions(56 = Magni Pufferfin))
    * (1 + SushiStuff("RoG_BonusQTY", 45, 0) / 100)
    * MenagerieStuff("NightmarinerBon", 1, 0)
    * (
        1
        + (
            getbonus2(1, 327, -1)
            + 20 * AchieveStatus(301 = True Naval Captain)
            + 3 * AchieveStatus(310 = Grand Captain)
            + Breeding("ShinyBonusS", "Nah", 17, -1)
            + Summoning("VaultUpgBonus", 75, 0)
        ) / 100
    )
```

**Uses:** `AchieveStatus`, `Breeding`, `Companions`, `MenagerieStuff`, `Sailing`, `Summoning`, `SushiStuff`, `getbonus2`  

### CaptainExpReq

**Inputs:** `i`

```python
(9 + pow(save.Captains[floor(i)][3], 3))
    * pow(1.5, save.Captains[floor(i)][3])
    * pow(1.5, max(save.Captains[floor(i)][3] - 10, 0))
```

**Reads:** `Captains`  

### CaptainPedastalBonusGen

**Inputs:** `i`, `s`

```python
if s == 0 or randomFloat() > 0.05
  * pow(2, i - 1) and i > 0 or i == 5 or i == 6 then randomInt(0, floor(min(4, 1
  + i))) else -1
```

### CaptainPedastalBonusQTYGen

**Inputs:** `i`, `s`

```python
if i >= 0 then if s == 6
    then floor(
        0.15
        * randomInt(
            floor(floor((0.5 + 0.8 * s)
              * CustomLists.CaptainBonuses[floor(i)][1]
              * 0.65)),
            floor((0.5 + 0.8 * s) * CustomLists.CaptainBonuses[floor(i)][1])
        )
    )
    else floor(
        0.15
        * randomInt(
            floor(CustomLists.CaptainBonuses[floor(i)][0]),
            floor((0.5 + 0.8 * s) * CustomLists.CaptainBonuses[floor(i)][1])
        )
    ) else 0
```

**Reads:** `CustomLists`  

### CaptainPedastalTypeGen

```python
cache.DNSM.SailzDN4 = 0
for index in range(5):
    if save.Lv0[13] >= 10 * (index + 1)
        and randomFloat() > 0.25 * save.Lv0[13] / (save.Lv0[13] + 50) + 0.5 / pow(1.6, index):
        cache.DNSM.SailzDN4 = index + 1
        break
if save.Lv0[13] >= 50 and Ninja("EmporiumBonus", 32, 0) == 1 and randomFloat() < 0.025:
    cache.DNSM.SailzDN4 = 6
return cache.DNSM.SailzDN4
```

**Uses:** `Ninja`  
**Reads:** `DNSM`, `Lv0`  

### CaptainSlotsUnlocked

```python
round(1 + save.Sailing[2][0 = Highest captain slot unlocked])
```

**Reads:** `Sailing`  

### CloudDiscoverBonus

**Inputs:** `i`

```python
1 + CaptBonusCalc(
    2,
    save.Boats[floor(i)][0]
) / 100
```

**Uses:** `CaptBonusCalc`  
**Reads:** `Boats`  

### DaveyJonesBonus

**Inputs:** `i`

```python
(
    1
    + (
        50
        * save.GemItemsPurchased[8]
        + Thingies("LegendPTS_bonus", 11, 0)
    ) / 100
)
    * (
        1 + 2
        * max(
            0,
            min(
                1,
                floor(
                    (
                        save.Boats[floor(i)][3]
                        + save.Boats[floor(i)][5] + 99600
                    ) / 100000
                )
                * ResearchStuff("Grid_Bonus", 105, 1)
            )
        )
    )
```

**Uses:** `ResearchStuff`, `Thingies`  
**Reads:** `Boats`, `GemItemsPurchased`  

### EldritchChances

**Inputs:** `i`

```python
if i < 3 then 900 + 250
    * i else (1000 + (i - 3) * FirebaseStorage.getServerVarLoad("AncientOddPerIsland"))
    / (1 + FirebaseStorage.getServerVarLoad("AncientArtiPCT") / 100) * 4
```

### IslandDistance

**Inputs:** `i`

```python
CustomLists.IslandInfo[floor(i)][1]
```

**Reads:** `CustomLists`  

### LootMulti

```python
(
    1
    + (
        Labb("SigilBonus", "Blank", 21, 0)
        + Sailing("ArtifactBonus", 5, 0)
        + 25 * min(30, save.NONdummies[60])
        + ArcadeBonus(33 = +{% Sailing Loot)
        + Summoning("VaultUpgBonus", 67, 0)
    ) / 100
)
    * (1 + getbonus2(1, 325, -1) / 100)
    * (1 + Holes("LampBonuses", 1, 0) / 100)
    * max(1, Companions(56 = Magni Pufferfin))
    * (1 + SushiStuff("RoG_BonusQTY", 57, 0) / 100)
    * (1 + Holes2("Fountain_BonTOT", 0, 17) / 100)
    * (1 + MenagerieStuff("BoostQTY", 9, 0) / 100)
```

**Uses:** `ArcadeBonus`, `Companions`, `Holes`, `Holes2`, `Labb`, `MenagerieStuff`, `Sailing`, `Summoning`, `SushiStuff`, `getbonus2`  
**Reads:** `NONdummies`  

### MaxChests

```python
min(
    99,
    round(
        5
        + save.GemItemsPurchased[129]
        + min(12, Sailing("ArtifactBonus", 19, 0))
        + save.Tasks[2][4][2]
        + AchieveStatus(287 = Artifact Finder)
        + AchieveStatus(290 = Gilded Vessel)
    )
)
```

**Uses:** `AchieveStatus`, `Sailing`  
**Reads:** `GemItemsPurchased`, `Tasks`  

### Minimumtraveltime

```python
round(max(15, 120 / (1 + (cache.DNSM.FamBonusQTYs[44] + (Breeding("ShinyBonusS", "Nah", 18, -1) + Thingies("LegendPTS_bonus", 11, 0)))
  / 100) - 4 * save.GemItemsPurchased[8]))
```

**Uses:** `Breeding`, `Thingies`  
**Reads:** `DNSM`, `GemItemsPurchased`  

### NewCaptBoatSlot

**Inputs:** `i`, `s`

```python
if i == 0 then (60 * s + 15 * pow(s, 2.2))
  * pow(1.52, s) * 0.6 else (60 * s + 15 * pow(s, 2.25))
  * pow(1.55, s)
```

### OmnipotentChances

**Inputs:** `i`

```python
if i < 6 then 120000 + 40000 * i else 10000 * (1 + 50 * (i - 5) / 100)
    * (
        (3000 + 3 * (i - 5) * FirebaseStorage.getServerVarLoad("AncientOddPerIsland"))
        / (1 + FirebaseStorage.getServerVarLoad("AncientArtiPCT") / 100)
    )
```

### RareTreasureChance

```python
0.05
```

### SailingExpMulti

```python
SkillStats("AllSkillxpMULTI")
    * (
        1
        + (
            getbonus2(1, 326, -1)
            + cache.DNSM.AlchVials.SailXP
            + 10 * save.Tasks[2][4][4]
            + 25 * RiftStuff("RiftSkillBonus,12", 0)
            + GuildBonuses(14 = Skilley Skillet)
            + Summoning("VaultUpgBonus", 66, 0)
        ) / 100
    )
```

**Uses:** `GuildBonuses`, `RiftStuff`, `SkillStats`, `Summoning`, `getbonus2`  
**Reads:** `DNSM`, `Tasks`  

**Follows on to:** [AllSkillxpMULTI](SkillStats.md#allskillxpmulti)

### SlabboBonus

**Inputs:** `i`

```python
if i == 4 then if Ninja("EmporiumBonus", 17, 0) == 1 then 5
    * (1 + MainframeBonus(15) / 100)
    * Sailing("SlabboBonus_AllMulti", 0, 0)
    * floor(max(0, len(save.Cards[1]) - 1000) / 10) else 0 else if i == 5
    then if Ninja("EmporiumBonus", 18, 0) == 1 then 3
    * (1 + MainframeBonus(15) / 100)
    * Sailing("SlabboBonus_AllMulti", 0, 0)
    * floor(max(0, len(save.Cards[1]) - 1000) / 10) else 0 else if i == 6
    then if GamingStatType("SuperBitType", 25, 0) == 1 then 3
    * (1 + MainframeBonus(15) / 100)
    * Sailing("SlabboBonus_AllMulti", 0, 0)
    * floor(max(0, len(save.Cards[1]) - 1300) / 5) else 0
    else if i == 7 and GamingStatType("SuperBitType", 34, 0) == 1 then 0.1
    * (1 + MainframeBonus(15) / 100)
    * Sailing("SlabboBonus_AllMulti", 0, 0)
    * floor(max(0, len(save.Cards[1]) - 1300) / 5) else 0
```

**Uses:** `GamingStatType`, `MainframeBonus`, `Ninja`, `Sailing`  
**Reads:** `Cards`  

### SlabboBonus_AllMulti

```python
(1 + Summoning2("MeritocBonusz", 23, 0) / 100)
    * (1 + Thingies("LegendPTS_bonus", 28, 0) / 100)
    * (1 + Summoning("VaultUpgBonus", 74, 0) / 100)
```

**Uses:** `Summoning`, `Summoning2`, `Thingies`  

### SovereignChances

**Inputs:** `i`

```python
if i < 5 then 9000 + 2000
    * i else (1000 + 1.25 * (i - 3)
      * FirebaseStorage.getServerVarLoad("AncientOddPerIsland"))
    / (1 + FirebaseStorage.getServerVarLoad("AncientArtiPCT") / 100) * 180
```

### TranscendentChances

**Inputs:** `i`

```python
if i < 6 then 40000000 + 60000000
  * i else 1000000 * (1 + 100 * (i - 5) / 100)
  * max(1, pow(1.7, max(0, i - 7)))
  * (1 + 50 * max(0, i - 9) / 100)
    * (
        (10000 + 5000 * (i - 5) * (FirebaseStorage.getServerVarLoad("AncientOddPerIsland")
          / 960))
        / (1 + FirebaseStorage.getServerVarLoad("AncientArtiPCT") / 100)
    )
```

### TreasureGoldBarConvert

**Inputs:** `i`

```python
1.5 * pow(1.6, floor(i / 2))
    * (
        1
        + (
            (i + 1) % 2 * 150
            + 30 * floor(save.Sailing[3][7] / 2)
            + 30 * floor(save.Sailing[3][7] / 3)
        ) / 100
    )
```

**Reads:** `Sailing`  

### VerisimilitudeChances

**Inputs:** `i`

```python
if i < 6 then 5 * pow(10, 14) * pow(3, i) else pow(10, 16)
  * (1 + 10 * (i - 5) / 100) * max(1, pow(1.4, max(0, i - 7)))
  * (1 + 10 * max(0, i - 9) / 100)
    * (
        (10000 + 1000 * (i - 5) * (FirebaseStorage.getServerVarLoad("AncientOddPerIsland")
          / 960))
        / (1 + FirebaseStorage.getServerVarLoad("AncientArtiPCT") / 100)
    )
```

### VerisimilitudeUnlocked

```python
if MenagerieStuff("UnlockOwned", 0, 0) == 1 then 1 else 0
```

**Uses:** `MenagerieStuff`  
