# Thingies

75 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AccountLV](#accountlv)
- [Boss6HP](#boss6hp)
- [CAN_create_EventMob](#can_create_eventmob)
- [CanExitEventMinigame](#canexiteventminigame)
- [Clam_BlackPearlValue](#clam_blackpearlvalue)
- [Clam_Cost](#clam_cost)
- [Clam_Mobs](#clam_mobs)
- [Clam_PearlUpgReq](#clam_pearlupgreq)
- [Clam_Respawn](#clam_respawn)
- [ClamBonuses](#clambonuses)
- [ClamPearl10x](#clampearl10x)
- [ClamPearlValue](#clampearlvalue)
- [ClamPromochance](#clampromochance)
- [ClamWorkBonus](#clamworkbonus)
- [Clamz_HP](#clamz_hp)
- [CoralKidUpgBonus](#coralkidupgbonus)
- [CoralKidUpgCost](#coralkidupgcost)
- [DailyEmperorTries](#dailyemperortries)
- [DailyPOboxes](#dailypoboxes)
- [DancingCoralBonus](#dancingcoralbonus)
- [DancingCoralCOST](#dancingcoralcost)
- [DartsUpgCost](#dartsupgcost)
- [EmperorBon](#emperorbon)
- [EventTimeToNextFreeClaimio](#eventtimetonextfreeclaimio)
- [ExtraInventory](#extrainventory)
- [ExtraStorage](#extrastorage)
- [Filterslots](#filterslots)
- [FriendBonusQTY](#friendbonusqty)
- [FriendBonusSlots](#friendbonusslots)
- [FriendBonusStatz](#friendbonusstatz)
- [FriendBonusXtraMulti](#friendbonusxtramulti)
- [FuneralStealthz](#funeralstealthz)
- [GrindTimeDaily](#grindtimedaily)
- [GuaranteedCrystalMobs](#guaranteedcrystalmobs)
- [hasClassTypeN](#hasclasstypen)
- [Have_ban_i](#have_ban_i)
- [Have_ban_j](#have_ban_j)
- [Have_ban_k](#have_ban_k)
- [Have_ban_l](#have_ban_l)
- [Have_ban_m](#have_ban_m)
- [Have_ban_o](#have_ban_o)
- [Have_bon_f](#have_bon_f)
- [Have_bon_x](#have_bon_x)
- [Have_bon_y](#have_bon_y)
- [HaveW6Trophy](#havew6trophy)
- [HoopsUpgCost](#hoopsupgcost)
- [ItemIDtoSymbolLVID](#itemidtosymbollvid)
- [KrukBubblesDaily](#krukbubblesdaily)
- [KrukLottoBubble](#kruklottobubble)
- [LegendPTS_bonus](#legendpts_bonus)
- [LegendPTS_owned](#legendpts_owned)
- [LegendPTS_spent](#legendpts_spent)
- [LegendTalent_MaxLV](#legendtalent_maxlv)
- [LoreEpiBon](#loreepibon)
- [MaxEmperorAttemptStack](#maxemperorattemptstack)
- [OrbletMarketBonus](#orbletmarketbonus)
- [OrbletMarketCost](#orbletmarketcost)
- [ReefCost](#reefcost)
- [ReefDayGains](#reefdaygains)
- [ReliquariumInPosession](#reliquariuminposession)
- [SneakSymbolBon](#sneaksymbolbon)
- [SneakSymbolChanceBase](#sneaksymbolchancebase)
- [SumStoneTrialz](#sumstonetrialz)
- [SumStoneType](#sumstonetype)
- [SuperTalentPTS_lefttospend](#supertalentpts_lefttospend)
- [SuperTalentPTS_LVgiven](#supertalentpts_lvgiven)
- [SuperTalentPTS_totaltospend](#supertalentpts_totaltospend)
- [SuperTalentPTS_unlockedstatus](#supertalentpts_unlockedstatus)
- [TomeWish_chance](#tomewish_chance)
- [TotalMSAwaves](#totalmsawaves)
- [W7sumfightsunlocked](#w7sumfightsunlocked)
- [XdivideforInventoryTabs](#xdivideforinventorytabs)
- [ZenithAutoEXPchance](#zenithautoexpchance)
- [ZenithMarketBonus](#zenithmarketbonus)
- [ZenithMarketCost](#zenithmarketcost)

---

### AccountLV

```python
cache.DNSM.StuffioDN = 0
e = save.PlayerDATABASE
i = keys(e)
s = len(i)
t = 0
while t < s:
    r = i[t++]
    e = cache.DNSM
    e.StuffioDN = cache.DNSM.StuffioDN + save.PlayerDATABASE[str(r)].Lv0[0]
return cache.DNSM.StuffioDN
```

**Reads:** `DNSM`, `PlayerDATABASE`  

**Engine residue:** `post-increment`, `uncounted-loop`

### Boss6HP

```python
135000000000000 * pow(1.52, save.OptionsListAccount[369 = Emperor kills])
```

**Reads:** `OptionsListAccount`  

### CAN_create_EventMob

```python
if ArcaneType("TesseractArcanist", 0, 0) == 1 then 0 else 1
```

**Uses:** `ArcaneType`  

### CanExitEventMinigame

**Inputs:** `t`

```python
if t == 0
    then if save.PixelHelperActor[25].ActorEvents_670._GenINFO[147] != 1 then 1 else 0 else if t == 1
    then if save.PixelHelperActor[25].ActorEvents_670._GenINFO[212][50] == 0 then 1 else 0 else if t == 2
    then if save.PixelHelperActor[25].ActorEvents_670._GenINFO[225] == 0 then 1 else 0
    else if (t == 3 or t == 4) and save.PixelHelperActor[25].ActorEvents_670._GenINFO[255] == 0 then 1 else 0
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### Clam_BlackPearlValue

```python
50 + Thingies("ClamBonuses", 5, 0)
```

**Uses:** `Thingies`  

### Clam_Cost

**Inputs:** `t`, `i`

```python
OptionsListAccount_entry = save.OptionsListAccount[round(t + 455)]
if i == 1:
    return "111111111".split("")[floor(t)]
elif t == 9:
    return 100000 * pow(10, save.OptionsListAccount[464])
elif t == 0:
    return 1
        / (1 + Thingies("ClamBonuses", 4, 0) / 100)
        * (1 / (1 + Thingies("ClamBonuses", 3, 1) / 100))
        * (
            1
            / (
                1
                + save.Menagerie[5][floor(t)]
                * Thingies("ClamBonuses", 5, 1) / 100
            )
        )
        * (1 / (1 + Thingies("ClamBonuses", 8, 0) / 100))
        * (pow(CustomLists.Spelunky[29 = Clam_Cost][floor(t)], OptionsListAccount_entry)
          + (3 * OptionsListAccount_entry + pow(OptionsListAccount_entry, 2.5)))
else:
    return 1
        / (1 + Thingies("ClamBonuses", 4, 0) / 100)
        * (1 / (1 + Thingies("ClamBonuses", 3, 1) / 100))
        * (
            1
            / (
                1
                + save.Menagerie[5][floor(t)]
                * Thingies("ClamBonuses", 5, 1) / 100
            )
        )
        * (1 / (1 + Thingies("ClamBonuses", 8, 0) / 100))
        * (
            Thingies("Clam_PearlUpgReq", t, 0)
              / 5 * pow(CustomLists.Spelunky[29 = Clam_Cost][floor(t)], OptionsListAccount_entry)
              + 2 * OptionsListAccount_entry
              + pow(OptionsListAccount_entry, 1.5)
        )
```

**Uses:** `Thingies`, `split`  
**Reads:** `CustomLists`, `Menagerie`, `OptionsListAccount`  

### Clam_Mobs

```python
min(25, 2 + save.OptionsListAccount[456])
```

**Reads:** `OptionsListAccount`  

### Clam_PearlUpgReq

**Inputs:** `t`

```python
20 * pow(10 + 3 * save.OptionsListAccount[464], t - 1)
```

**Reads:** `OptionsListAccount`  

### Clam_Respawn

```python
60
```

### ClamBonuses

**Inputs:** `t`, `i`

```python
if i == 1:
    return CustomLists.Spelunky[28 = ClamBonuses][round(t + 9)]
        * save.Menagerie[5][floor(t)]
elif t == 999:
    return 1
elif t == 3:
    return WorkbenchStuff("MultiKillTOTAL", 0, 0) / 1000
        * CustomLists.Spelunky[28 = ClamBonuses][floor(t)]
        * save.OptionsListAccount[round(t + 455)]
else:
    return CustomLists.Spelunky[28 = ClamBonuses][floor(t)]
        * save.OptionsListAccount[round(t + 455)]
```

**Uses:** `WorkbenchStuff`  
**Reads:** `CustomLists`, `Menagerie`, `OptionsListAccount`  

### ClamPearl10x

```python
if randomFloat() < 1 - 1 / (1 + Thingies("ClamBonuses", 2, 0) / 100) then 10 else 1
```

**Uses:** `Thingies`  

### ClamPearlValue

```python
(1 + Thingies("ClamBonuses", 0, 0))
    * (1 + Thingies("ClamBonuses", 3, 0) / 100)
    * (1 + Thingies("ClamBonuses", 7, 0) / 100)
    * (1 + Thingies("ClamBonuses", 1, 1) / 100)
    * (
        1
        + Thingies("ClamBonuses", 8, 1)
        * save.Menagerie[0][8] / 100
    )
```

**Uses:** `Thingies`  
**Reads:** `Menagerie`  

### ClamPromochance

```python
0.5 / (2 + save.OptionsListAccount[464])
```

**Reads:** `OptionsListAccount`  

### ClamWorkBonus

**Inputs:** `t`

```python
if save.OptionsListAccount[464] > t then 1 else 0
```

**Reads:** `OptionsListAccount`  

### Clamz_HP

```python
10000000000000000 * pow(30, save.OptionsListAccount[464])
```

**Reads:** `OptionsListAccount`  

### CoralKidUpgBonus

**Inputs:** `t`

```python
OptionsListAccount_entry = save.OptionsListAccount[round(427 + t)]
if t == 0:
    return 10 * OptionsListAccount_entry
elif t == 1:
    return round(2 * OptionsListAccount_entry)
elif t == 2:
    return OptionsListAccount_entry / (25 + OptionsListAccount_entry) * 20
elif t == 3:
    return round(OptionsListAccount_entry)
elif t == 4:
    return round(2 * OptionsListAccount_entry)
elif t == 5:
    return OptionsListAccount_entry / (40 + OptionsListAccount_entry) * 100
elif t == 6:
    return round(100 * save.OptionsListAccount[616])
elif t == 7:
    return round(10 * save.OptionsListAccount[617])
elif t == 8:
    return round(50 * save.OptionsListAccount[618])
elif t == 9:
    return round(
        125
        * save.OptionsListAccount[619]
        / (save.OptionsListAccount[619] + 100)
    )
elif t == 10:
    return round(5 * save.OptionsListAccount[620])
elif t == 11:
    return round(save.OptionsListAccount[621])
else:
    return 0
```

**Reads:** `OptionsListAccount`  

### CoralKidUpgCost

**Inputs:** `t`

```python
if t == 1:
    return 10000000 * pow(6, t) * pow(1.25, save.OptionsListAccount[round(427 + t)])
elif t < 6:
    return 10000000 * pow(6, t) * pow(1.1, save.OptionsListAccount[round(427 + t)])
elif t == 10 or t == 11:
    return pow(5 + 2 * (t - 6), t - 6)
      * pow(1.85, save.OptionsListAccount[round(t - 6 + 616)])
else:
    return pow(7 + 2 * (t - 6), t - 6)
      * pow(1.13, save.OptionsListAccount[round(t - 6 + 616)])
```

**Reads:** `OptionsListAccount`  

### DailyEmperorTries

```python
round(1 + save.OptionsListAccount[382])
```

**Reads:** `OptionsListAccount`  

### DailyPOboxes

```python
5 * Summoning("EventShopOwned", 21, 0)
```

**Uses:** `Summoning`  

### DancingCoralBonus

**Inputs:** `t`, `i`

```python
if i == 999
    then CustomLists.Spelunky[24 = DancingCoralBonus][floor(t)]
    else Thingies("DancingCoralBonus", t, 999)
    * max(0, save.TowerInfo[round(18 + t)] - 200)
```

**Uses:** `Thingies`  
**Reads:** `CustomLists`, `TowerInfo`  

### DancingCoralCOST

**Inputs:** `t`

```python
CustomLists.Spelunky[22 = DancingCoralCOST][floor(t)]
    / (
        1
        + (
            10
            * save.Spelunk[4][7]
            + pow(1.05, save.Spelunk[4][7])
        ) / 100
    )
```

**Reads:** `CustomLists`, `Spelunk`  

### DartsUpgCost

**Inputs:** `t`

```python
if t == 1
    then floor(3 + save.OptionsListAccount[round(435 + t)] / 0.25) else if t == 3
    then floor(5 + save.OptionsListAccount[round(435 + t)] / 0.05)
    else floor(2 + save.OptionsListAccount[round(435 + t)] / 12)
```

**Reads:** `OptionsListAccount`  

### EmperorBon

**Inputs:** `t`

```python
if cache.DNSM.EmperorBon is not set or t == -1:
    r = []
    cache.DNSM.EmperorBon = r
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    for r in range(floor(save.OptionsListAccount[369 = Emperor kills])):
        cache.DNSM.Stuff6q = r - 48 * floor(r / 48)
        cache.DNSM.EmperorBon[floor(CustomLists.EmperorBon[2 = EmperorBonusOrder][floor(cache.DNSM.Stuff6q)])] += CustomLists.EmperorBon[1 = EmperorBonusValues][floor(CustomLists.EmperorBon[2 = EmperorBonusOrder][floor(cache.DNSM.Stuff6q)])]
return floor(
    cache.DNSM.EmperorBon[floor(t)]
    * (
        1
        + (
            ArcaneType("ArcaneUpgBonus", 48, 0)
            + ArcadeBonus(51 = +{% Emperor Bonuses)
            + JellyOperation("RoG_BonusQTY", 28, 0)
        ) / 100
    )
)
```

**Uses:** `ArcadeBonus`, `ArcaneType`, `JellyOperation`, `push`  
**Reads:** `CustomLists`, `DNSM`, `OptionsListAccount`  

### EventTimeToNextFreeClaimio

```python
if save.OptionsListAccount[484] < 5
    then (1200 + 600 * pow(save.OptionsListAccount[484], 2))
    * pow(1.5, save.OptionsListAccount[484]) else 86400
    * (save.OptionsListAccount[484] - 4) + 86400
    * max(0, save.OptionsListAccount[484] - 9) + (1200 + 600 * pow(4, 2)) * pow(1.5, 4)
```

**Reads:** `OptionsListAccount`  

### ExtraInventory

```python
round(
    3 * Summoning("EventShopOwned", 12, 0)
    + 8 * Thingies("Have_bon_f", 0, 0)
    + 15 * Thingies("Have_bon_x", 0, 0)
    + 19 * Thingies("Have_bon_y", 0, 0)
    + 2 * Summoning("EventShopOwned", 59, 0)
)
```

**Uses:** `Summoning`, `Thingies`  

### ExtraStorage

```python
round(
    12 * Summoning("EventShopOwned", 10, 0)
    + 16 * Summoning("EventShopOwned", 11, 0)
    + Summoning("VaultUpgBonus", 33, 0)
    + 22 * Thingies("Have_bon_x", 0, 0)
    + 27 * Thingies("Have_bon_y", 0, 0)
)
```

**Uses:** `Summoning`, `Thingies`  

### Filterslots

```python
min(
    144,
    round(
        16 * Summoning("EventShopOwned", 8, 0)
        + 16 * Summoning("EventShopOwned", 17, 0)
        + 32 * Thingies("Have_bon_f", 0, 0) + 64
    )
)
```

**Uses:** `Summoning`, `Thingies`  

### FriendBonusQTY

**Inputs:** `t`, `i`

```python
value = min(1.5, 0.25 + min(30000, max(0, i)) / (min(30000, max(0, i)) + 12000) * 1.5)
if t == 0:
    return 100 * value
elif t == 1:
    return 30 * value
elif t == 2:
    return 50 * value
elif t == 3:
    return 25 * value
elif t == 4:
    return 30 * value
elif t == 5:
    return 40 * value
elif t == 6:
    return 10 * value
else:
    return 0
```

### FriendBonusSlots

```python
round(min(20, 2 + (Companions(44 = Spearfish)
  + (2 * Companions(30 = Mr Pig) + Summoning("EventShopOwned", 22, 0) + Summoning("EventShopOwned", 67, 0)))))
```

**Uses:** `Companions`, `Summoning`  

### FriendBonusStatz

**Inputs:** `t`

```python
if t != -1:
    e = cache.DNSM.FrendBonzStatz is not set
else:
    e = true
if e:
    r = []
    e = cache.DNSM
    cache.DNSM.FrendBonzStatz = r
    i = 0
    while i < 20:
        i += 1
        cache.DNSM.FrendBonzStatz.push(0)
    if "0" != str(save.OptionsListAccount[476])
        and "" != str(save.OptionsListAccount[476]):
        for index in range(floor(min(Thingies("FriendBonusSlots", 0, 0), len(str(save.OptionsListAccount[476]).split(";"))))):
            if str(str(save.OptionsListAccount[476]).split(";")[index]).split(",")[0] < 18:
                cache.DNSM.FrendBonzStatz[floor(str(str(save.OptionsListAccount[476]).split(";")[index]).split(",")[0])] = Thingies("FriendBonusQTY", str(str(save.OptionsListAccount[476]).split(";")[index]).split(",")[0], str(str(save.OptionsListAccount[476]).split(";")[index]).split(",")[1])
return cache.DNSM.FrendBonzStatz[floor(max(0, t))]
    * Thingies("FriendBonusXtraMulti", 0, 0)
```

**Uses:** `Thingies`, `push`, `split`  
**Reads:** `DNSM`, `OptionsListAccount`  

**Engine residue:** `uncounted-loop`

### FriendBonusXtraMulti

```python
1 + (
    100
    * Companions(30 = Mr Pig) + 25
    * CompLV2(44)
) / 100
```

**Uses:** `CompLV2`, `Companions`  

### FuneralStealthz

**Inputs:** `t`

```python
save.Spelunk[15][floor(t)]
    * Ninja("NLbonuses", 21, 0)
```

**Uses:** `Ninja`  
**Reads:** `Spelunk`  

### GrindTimeDaily

```python
floor(
    (
        10 * save.Spelunk[13][0]
        + 15 * Thingies("ClamWorkBonus", 6, 0)
        + Minehead("BonusQTY", 13, 0)
    )
    * (1 + Summoning2("MeritocBonusz", 24, 0) / 100)
)
```

**Uses:** `Minehead`, `Summoning2`, `Thingies`  
**Reads:** `Spelunk`  

### GuaranteedCrystalMobs

```python
ceil(
    (1 + Summoning2("MeritocBonusz", 15, 0) / 100)
    * (1 + Thingies("LegendPTS_bonus", 37, 0) / 100)
    * (
        Labb("SigilBonus", "Blank", 7, 0)
        + save.Tasks[2][3][0]
        + 4 * AchieveStatus(285 = The Plateauourist)
    )
)
```

**Uses:** `AchieveStatus`, `Labb`, `Summoning2`, `Thingies`  
**Reads:** `Tasks`  

### hasClassTypeN

**Inputs:** `t`

```python
cache.DNSM.Stuff6q = 0
for index in range(len(save.GetPlayersUsernames)):
    if save.PlayerDATABASE[str(save.GetPlayersUsernames[index])].CharacterClass == t:
        cache.DNSM.Stuff6q = 1
return if cache.DNSM.Stuff6q == 1 then 1 else 0
```

**Reads:** `DNSM`, `GetPlayersUsernames`, `PlayerDATABASE`  

### Have_ban_i

```python
if save.BundlesReceived.ban_i == 1 then 1 else 0
```

**Reads:** `BundlesReceived`  

### Have_ban_j

```python
if save.BundlesReceived.ban_j == 1 then 1 else 0
```

**Reads:** `BundlesReceived`  

### Have_ban_k

```python
if save.BundlesReceived.ban_k == 1 then 1 else 0
```

**Reads:** `BundlesReceived`  

### Have_ban_l

```python
if save.BundlesReceived.ban_l == 1 then 1 else 0
```

**Reads:** `BundlesReceived`  

### Have_ban_m

```python
if save.BundlesReceived.ban_m == 1 then 1 else 0
```

**Reads:** `BundlesReceived`  

### Have_ban_o

```python
if save.BundlesReceived.ban_o == 1 then 1 else 0
```

**Reads:** `BundlesReceived`  

### Have_bon_f

```python
if save.BundlesReceived.bon_f == 1 then 1 else 0
```

**Reads:** `BundlesReceived`  

### Have_bon_x

```python
if save.BundlesReceived.bon_x == 1 then 1 else 0
```

**Reads:** `BundlesReceived`  

### Have_bon_y

```python
if save.BundlesReceived.bon_y == 1 then 1 else 0
```

**Reads:** `BundlesReceived`  

### HaveW6Trophy

```python
if not Utils.mapContainsValue(cache.DNSM, "STw6tr"):
    if "Trophy23" in save.Cards[1]:
        cache.DNSM.STw6tr = 1
    else:
        cache.DNSM.STw6tr = 0
return if cache.DNSM.STw6tr == 1 then 10 else 0
```

**Reads:** `Cards`, `DNSM`  

### HoopsUpgCost

**Inputs:** `t`

```python
if t == 2
    then floor(3 + save.OptionsListAccount[round(419 + t)] / 8)
    else floor(1 + save.OptionsListAccount[round(419 + t)] / 20)
```

**Reads:** `OptionsListAccount`  

### ItemIDtoSymbolLVID

**Inputs:** `t`

```python
if t < 60 then round(t - 14) - 2 * floor((t - 14) / 4) else round(t - 36)
```

### KrukBubblesDaily

```python
floor(
    Minehead("BonusQTY", 15, 0)
    + (
        20
        + StampBonus("krukd")
        + Thingies("LegendPTS_bonus", 5, 0)
        + Thingies("ZenithMarketBonus", 4, 0)
    )
    * (1 + Summoning2("MeritocBonusz", 3, 0) / 100)
    * (1 + 0.5 * Summoning("EventShopOwned", 31, 0))
    * (
        1
        + (
            cache.DNSM.AlchBubbles.Y12
            + ArcadeBonus(61 = +{% Kruk Bubble LVs)
            + Spelunk("ShopUpgBonus", 47, 0)
        ) / 100
    )
)
```

**Uses:** `ArcadeBonus`, `Minehead`, `Spelunk`, `StampBonus`, `Summoning`, `Summoning2`, `Thingies`  
**Reads:** `DNSM`  

### KrukLottoBubble

```python
0
```

### LegendPTS_bonus

**Inputs:** `t`

```python
round(
    save.Spelunk[18][floor(t)]
    * CustomLists.LegendTalents[floor(t)][2]
)
```

**Reads:** `CustomLists`, `Spelunk`  

### LegendPTS_owned

```python
cache.DNSM.StuffingDN = 0
for index in range(len(save.GetPlayersUsernames)):
    if save.GetPlayersUsernames[index] == save.UserInfo[0]:
        cache.DNSM.StuffingDN += max(0, floor((save.Lv0[0] - 400) / 100))
    else:
        cache.DNSM.StuffingDN += max(
            0,
            floor(
                (
                    save.PlayerDATABASE[str(save.GetPlayersUsernames[index])].Lv0[0]
                      - 400
                ) / 100
            )
        )
return round(
    cache.DNSM.StuffingDN
    + Thingies("ClamWorkBonus", 1, 0)
    + Thingies("ClamWorkBonus", 4, 0)
    + SushiStuff("RoG_BonusQTY", 19, 0)
    + 10 * Companions(37 = Whallamus)
    + save.GemItemsPurchased[42]
    + min(6, round(save.Sailing[3][34]))
    + 2 * Summoning("EventShopOwned", 32, 0)
)
```

**Uses:** `Companions`, `Summoning`, `SushiStuff`, `Thingies`  
**Reads:** `DNSM`, `GemItemsPurchased`, `GetPlayersUsernames`, `Lv0`, `PlayerDATABASE`, `Sailing`, `UserInfo`  

### LegendPTS_spent

```python
cache.DNSM.StuffingDN = 0
for index in range(50):
    cache.DNSM.StuffingDN = round(
        cache.DNSM.StuffingDN
        + save.Spelunk[18][index]
    )
return cache.DNSM.StuffingDN
```

**Reads:** `DNSM`, `Spelunk`  

### LegendTalent_MaxLV

**Inputs:** `t`

```python
cache.DNSM.LgdTalDN = CustomLists.LegendTalents[floor(t)][1]
if str(t) in ["2", "13", "3", "18", "5"]:
    cache.DNSM.LgdTalDN = floor(
        ResearchStuff("Grid_Bonus", 130, 1)
        + cache.DNSM.LgdTalDN
    )
elif str(t) in ["9", "23", "33", "1", "16"]:
    cache.DNSM.LgdTalDN = floor(
        ResearchStuff("Grid_Bonus", 131, 1)
        + cache.DNSM.LgdTalDN
    )
elif str(t) in ["20", "31", "19", "27", "8"]:
    cache.DNSM.LgdTalDN = floor(
        ResearchStuff("Grid_Bonus", 132, 1)
        + cache.DNSM.LgdTalDN
    )
elif str(t) in ["34", "30", "29", "6", "26"]:
    cache.DNSM.LgdTalDN = floor(
        ResearchStuff("Grid_Bonus", 152, 1)
        + cache.DNSM.LgdTalDN
    )
if str(t) in "35 33 36 0 20 31 15 32 6".split(" ")
    and MenagerieStuff("UnlockOwned", 19, 0) == 1:
    cache.DNSM.LgdTalDN = floor(3 + cache.DNSM.LgdTalDN)
return cache.DNSM.LgdTalDN
```

**Uses:** `MenagerieStuff`, `ResearchStuff`, `split`  
**Reads:** `CustomLists`, `DNSM`  

### LoreEpiBon

**Inputs:** `t`

```python
if t != -1:
    e = cache.DNSM.LoreEpiBon is not set
else:
    e = true
if e:
    r = []
    e = cache.DNSM
    cache.DNSM.LoreEpiBon = r
    for r in range(len(CustomLists.Spelunky[20 = TomeEpilogueBonusTexts])):
        if save.Spelunk[13][2] > r:
            cache.DNSM.LoreEpiBon.push(
                (
                    1
                    + (
                        Summoning("GrimoireUpgBonus", 17, 0)
                        + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
                    ) / 100
                )
                * str(CustomLists.Spelunky[21 = TomeEpilogueBonusNumbers][r]).split("|")[0]
                * max(
                    0,
                    pow(
                        floor(
                            max(
                                0,
                                save.PixelHelperActor[4].ActorEvents_229._GenInfo[84]
                                - str(CustomLists.Spelunky[21 = TomeEpilogueBonusNumbers][r]).split("|")[1]
                            ) / 100
                        ), 0.7
                    )
                    / (
                        25
                        + pow(
                            floor(
                                max(
                                    0,
                                    save.PixelHelperActor[4].ActorEvents_229._GenInfo[84]
                                    - str(CustomLists.Spelunky[21 = TomeEpilogueBonusNumbers][r]).split("|")[1]
                                ) / 100
                            ), 0.7
                        )
                    )
                )
            )
        else:
            cache.DNSM.LoreEpiBon.push(0)
e = cache.DNSM
return if cache.DNSM.LoreEpiBon is set
    then cache.DNSM.LoreEpiBon[floor(max(0, t))] else 0
```

**Uses:** `GetSetBonus`, `Summoning`, `push`, `split`  
**Reads:** `CustomLists`, `DNSM`, `PixelHelperActor`, `Spelunk`  

**Engine residue:** `engine-behavior`

### MaxEmperorAttemptStack

```python
round(
    5 * Ninja("EmporiumBonus", 39, 0)
    + 6 * save.OptionsListAccount[382] + 5
)
```

**Uses:** `Ninja`  
**Reads:** `OptionsListAccount`  

### OrbletMarketBonus

**Inputs:** `t`

```python
floor(
    CustomLists.OrbletMarket[floor(t)][4]
    * save.RoyalG[23][floor(t)]
)
```

**Reads:** `CustomLists`, `RoyalG`  

### OrbletMarketCost

**Inputs:** `t`

```python
cache.DNSM.Orbletcost = save.RoyalG[23][floor(t)]
  + CustomLists.OrbletMarket[floor(t)][1]
    * pow(
        CustomLists.OrbletMarket[floor(t)][2],
        save.RoyalG[23][floor(t)]
    )
return if cache.DNSM.Orbletcost < 1000000
    then floor(cache.DNSM.Orbletcost)
    else cache.DNSM.Orbletcost
```

**Reads:** `CustomLists`, `DNSM`, `RoyalG`  

### ReefCost

**Inputs:** `t`

```python
CustomLists.CoralReef[floor(t)][2]
    * pow(
        CustomLists.CoralReef[floor(t)][3],
        save.Spelunk[13][floor(t)]
    )
```

**Reads:** `CustomLists`, `Spelunk`  

### ReefDayGains

```python
10
    * (1 + Companions(40 = Shellslug))
    * (1 + 0.3 * Summoning("EventShopOwned", 25, 0))
    * (1 + 20 * save.GemItemsPurchased[41] / 100)
    * (
        1
        + (
            Thingies("CoralKidUpgBonus", 5, 0)
            + Thingies("DancingCoralBonus", 0, 0)
            + 20 * Thingies("ClamWorkBonus", 5, 0)
            + RandomEvent("KillroyBonuses", 6, 0)
            + StampBonus("corale")
            + cache.DNSM.AlchVials["7corale"]
            + Thingies("LegendPTS_bonus", 0, 0)
            + ArcadeBonus(57 = +{% Daily Coral)
            + 20 * Ninja("EmporiumBonus", 43, 0)
            + min(2 * RunCodeOfTypeXforThingY("CardLv", "w7a9"), 15)
            + ArbitraryCode("StatueBonusGiven31")
        ) / 100
    )
```

**Uses:** `ArbitraryCode`, `ArcadeBonus`, `Companions`, `Ninja`, `RandomEvent`, `RunCodeOfTypeXforThingY`, `StampBonus`, `Summoning`, `Thingies`  
**Reads:** `DNSM`, `GemItemsPurchased`  

### ReliquariumInPosession

**Inputs:** `t`

```python
if not (cache.DNSM.RelqPoz is set and t != -1):
    cache.DNSM.RelqPoz = 0
    if "Quest105" in save.InventoryOrder:
        cache.DNSM.RelqPoz = 1
return cache.DNSM.RelqPoz
```

**Reads:** `DNSM`, `InventoryOrder`  

### SneakSymbolBon

**Inputs:** `t`, `i`

```python
if i == 999 then 50
    * (save.Spelunk[14][floor(t)] + 1) else 50
    * save.Spelunk[14][floor(t)]
```

**Reads:** `Spelunk`  

### SneakSymbolChanceBase

**Inputs:** `t`

```python
if t < 24 then 0.03 * max(1, 2 - t % 2)
    * pow(0.15, save.Spelunk[14][floor(t)])
    * (1 + Ninja("NLbonuses", 17, 0) / 100)
    * (1 + Ninja("NLbonuses", 29, 0) / 100)
    * (1 + Thingies("LegendPTS_bonus", 34, 0) / 100)
    * (1 + Thingies("ZenithMarketBonus", 7, 0) / 100)
    * (1 + JellyOperation("RoG_BonusQTY", 53, 0) / 100) else 0.25
    * pow(0.3, save.Spelunk[14][floor(t)]) * pow(0.93, max(0, t - 24))
    * (1 + Ninja("NLbonuses", 17, 0) / 100)
    * (1 + Ninja("NLbonuses", 29, 0) / 100)
    * (1 + Thingies("LegendPTS_bonus", 34, 0) / 100)
    * (1 + Thingies("ZenithMarketBonus", 7, 0) / 100)
    * (1 + JellyOperation("RoG_BonusQTY", 53, 0) / 100)
```

**Uses:** `JellyOperation`, `Ninja`, `Thingies`  
**Reads:** `Spelunk`  

### SumStoneTrialz

**Inputs:** `t`

```python
if "SummzTrz" + t in save.KRbest
    then save.KRbest["SummzTrz" + t] else 0
```

**Reads:** `KRbest`  

### SumStoneType

```python
cache.DNSM.Stuff6r = -1
i = 0
while i < len(getActorsOfType(getActorType(672))):
    t = getActorsOfType(getActorType(672))[i]
    i += 1
    if not (null == t or t.dead or t.recycled or "Summz" != t.getAnimation()):
        cache.DNSM.Stuff6r = t.getCurrentFrame()
return cache.DNSM.Stuff6r
```

**Uses:** `getAnimation`, `getCurrentFrame`  
**Reads:** `DNSM`  

**Engine residue:** `engine-namespace`, `uncounted-loop`

### SuperTalentPTS_lefttospend

```python
r = Thingies("SuperTalentPTS_totaltospend", 0, 0)
cache.DNSM.StuffingDNsup = r
for r in range(20):
    if save.Spelunk[round(20 + (save.GetPlayersUsernames.indexOf(save.UserInfo[0]) + 12 * save.PlayerStuff[1]))][r] != -1:
        cache.DNSM.StuffingDNsup = round(cache.DNSM.StuffingDNsup - 1)
return round(cache.DNSM.StuffingDNsup)
```

**Uses:** `Thingies`, `indexOf`  
**Reads:** `DNSM`, `GetPlayersUsernames`, `PlayerStuff`, `Spelunk`, `UserInfo`  

**Engine residue:** `index-search`

### SuperTalentPTS_LVgiven

```python
round(
    50
    + Thingies("LegendPTS_bonus", 7, 0)
    + Thingies("ZenithMarketBonus", 5, 0)
)
```

**Uses:** `Thingies`  

### SuperTalentPTS_totaltospend

```python
min(
    20,
    floor(max(0, save.Lv0[0] - 400) / 100)
    + Spelunk("DoWeHaveLoreN1", 5, 0)
)
```

**Uses:** `Spelunk`  
**Reads:** `Lv0`  

### SuperTalentPTS_unlockedstatus

```python
if Thingies("LegendPTS_bonus", 39, 0) >= 1 then 1 else 0
```

**Uses:** `Thingies`  

### TomeWish_chance

```python
if save.PixelHelperActor[4].ActorEvents_229._GenInfo[86] < 0:
    return 0.008333333333333333
elif save.PixelHelperActor[4].ActorEvents_229._GenInfo[86] == 6:
    return 0.03333333333333333
elif save.PixelHelperActor[4].ActorEvents_229._GenInfo[86] == 5:
    return 0.025
elif save.PixelHelperActor[4].ActorEvents_229._GenInfo[86] == 4:
    return 0.02
elif save.PixelHelperActor[4].ActorEvents_229._GenInfo[86] == 3:
    return 0.016666666666666666
elif save.PixelHelperActor[4].ActorEvents_229._GenInfo[86] == 2:
    return 0.014285714285714285
elif save.PixelHelperActor[4].ActorEvents_229._GenInfo[86] == 1:
    return 0.0125
else:
    return 0.011111111111111112
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### TotalMSAwaves

```python
cache.DNSM.StuffioDN = 0
for index in range(len(save.TotemInfo[0])):
    cache.DNSM.StuffioDN += save.TotemInfo[0][index]
return cache.DNSM.StuffioDN
```

**Reads:** `DNSM`, `TotemInfo`  

### W7sumfightsunlocked

```python
18
```

### XdivideforInventoryTabs

```python
if save.InventorySlotsOwned < 81 then 63
    else if save.InventorySlotsOwned < 97 then 52 else 45
```

**Reads:** `InventorySlotsOwned`  

### ZenithAutoEXPchance

```python
Thingies("OrbletMarketBonus", 0, 0)
```

**Uses:** `Thingies`  

### ZenithMarketBonus

**Inputs:** `t`

```python
floor(
    CustomLists.ZenithMarket[floor(t)][4]
    * save.Spelunk[45][floor(t)]
)
```

**Reads:** `CustomLists`, `Spelunk`  

### ZenithMarketCost

**Inputs:** `t`

```python
cache.DNSM.Zenithcost = save.Spelunk[45][floor(t)]
  + CustomLists.ZenithMarket[floor(t)][1]
    * pow(
        CustomLists.ZenithMarket[floor(t)][2],
        save.Spelunk[45][floor(t)]
    )
return if cache.DNSM.Zenithcost < 1000000
    then floor(cache.DNSM.Zenithcost)
    else cache.DNSM.Zenithcost
```

**Reads:** `CustomLists`, `DNSM`, `Spelunk`  
