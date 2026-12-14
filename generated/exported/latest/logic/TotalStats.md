# TotalStats

15 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Accuracy](#accuracy)
- [AGI](#agi)
- [Catching_Power](#catching_power)
- [Choppin_Power](#choppin_power)
- [Defence](#defence)
- [Drop_Rarity](#drop_rarity)
- [Dung_Power](#dung_power)
- [Fishing_Power](#fishing_power)
- [LUK](#luk)
- [Mining_Power](#mining_power)
- [STR](#str)
- [Trapping_Power](#trapping_power)
- [Weapon_Power](#weapon_power)
- [WIS](#wis)
- [Worship_Power](#worship_power)

---

### Accuracy

```python
cache.DNSM.TotStatMAP[e] = 2 + cache.DNSM.AlchVials.baseACC
  + (cache.DNSM.BoxRewards.acc + (CardBonus(23 = +{ Base accuracy)
  + EtcBonus("28" = ACCURACY) + GoldFoodBonuses("BaseAcc"))
  + (StampBonus("BaseAcc") + Summoning("VaultUpgBonus", 4, 0)))
  + cache.DNSM.TotalStatsDN
return cache.DNSM.TotStatMAP[e]
```

**Uses:** `CardBonus`, `EtcBonus`, `GoldFoodBonuses`, `StampBonus`, `Summoning`  
**Reads:** `DNSM`, `DummyNumbersStatManager`  

### AGI

```python
if Dungon() != -1:
    i = floor(cache.DNSM.TotalStatsDN)
else:
    i = floor(
        cache.DNSM.AlchBubbles.TotalAGI
        + (
            Talent(1, 652 = STAT OVERLOAD)
            + Companions(8 = Sandy Pot)
        )
        + (1 + (Talent(1, 368 = ADAPTATION REVELATION)
          + EtcBonus("25" = % AGI) + (EtcBonus("46" = % ALL STATS)
          + (ArbitraryCode("AllStatPCT") + Ninja("PristineBon", 1, 0))
          + (cache.DNSM.StarSigns.pctAGI + cache.DNSM.AlchBubbles.A9)))
          / 100) * (cache.DNSM.TotalStatsDN
          + (Talent(1, 11 = QUICKNESS BOOTS)
          + getbonus2(1, 52, -1) + (StampBonus("BaseAGI")
          + EtcBonus("52" = AGI))) + (Talent(1, 278 = SANIC SPEED)
          + Talent(1, 428 = UNREAL AGILITY)
          + save.OptionsListAccount[175]
          * Dreamstuff("AllShimmerBonuses", 0))
          + (cache.DNSM.FamBonusQTYs[38]
          + (cache.DNSM.StarSigns.AGI
          + cache.DNSM.BoxRewards["21b"]
          + (TalentCalc(620 = WILL OF THE ELDEST) + (CardBonus(7 = +{ Base AGI) + (StampBonus("BaseAllStat") + (ArbitraryCode("AllStat") + (Labb("SigilBonus", "Blank", 1, 0) + (Talent(2, 367 = SKILL AMBIDEXTERITY) + (cache.DNSM.AlchBubbles.A4 + (Breeding("ShinyBonusS", "Nah", 7, -1) + (ArcadeBonus(20 = +{ Base AGI) + Summoning("OwlBonuses", 5, 0)))))))))))))
    )
cache.DNSM.TotStatMAP[e] = i
return cache.DNSM.TotStatMAP[e]
```

**Uses:** `ArbitraryCode`, `ArcadeBonus`, `Breeding`, `CardBonus`, `Companions`, `Dreamstuff`, `Dungon`, `EtcBonus`, `Labb`, `Ninja`, `StampBonus`, `Summoning`, `Talent`, `TalentCalc`, `getbonus2`  
**Reads:** `DNSM`, `DummyNumbersStatManager`, `OptionsListAccount`  

**Follows on to:** [AllStatPCT](ArbitraryCode.md#allstatpct), [AllStat](ArbitraryCode.md#allstat)

### Catching_Power

```python
cache.DNSM.TotStatMAP[e] = cache.DNSM.TotalStatsDN
  + (ArbitraryCode("StatueBonusGiven9")
  + (cache.DNSM.AlchBubbles.A2 + cache.DNSM.AlchBubbles.A8))
return cache.DNSM.TotStatMAP[e]
```

**Uses:** `ArbitraryCode`  
**Reads:** `DNSM`, `DummyNumbersStatManager`  

### Choppin_Power

```python
cache.DNSM.TotStatMAP[e] = cache.DNSM.TotalStatsDN
  + (ArbitraryCode("StatueBonusGiven6")
  + (cache.DNSM.AlchBubbles.M2 + cache.DNSM.AlchBubbles.M7))
return cache.DNSM.TotStatMAP[e]
```

**Uses:** `ArbitraryCode`  
**Reads:** `DNSM`, `DummyNumbersStatManager`  

### Defence

```python
if Dungon() != -1:
    i = cache.DNSM.TotalStatsDN + DungeonStat("DEF")
elif Summoning("GrimoireWraith", 0, 0) == 1:
    i = Summoning("Grimoire_DEF", 0, 0)
elif Windwalker("CompassTempest", 0, 0) == 1:
    i = Windwalker("Compass_DEF", 0, 0)
elif ArcaneType("TesseractArcanist", 0, 0) == 1:
    i = ArcaneType("Arcane_DEF", 0, 0)
else:
    i = floor(
        cache.DNSM.BoxRewards.def
        + CardBonus(26 = +{ Base Defence)
        + min(
            save.Lv0[0],
            cache.DNSM.AlchBubbles.DefPct
        )
        + (
            StampBonus("BaseDef")
            + EtcBonus("50" = BASE DEFENCE)
            + ArcadeBonus(1 = +{ Base Defence)
            + ArbitraryCode("StatueBonusGiven7")
        )
        + cache.DNSM.TotalStatsDN * (
            1
            + (
                cache.DNSM.AlchBubbles.DefPct
                + Summoning("VaultUpgBonus", 46, 0)
                + CardBonus(15 = +{% Defence from Equipment)
                + Companions(21 = Poisonic Frog)
                + 3 * RunCodeOfTypeXforThingY("CardLv", "w6a2")
            ) / 100
        )
        + MealBonus("Def")
        + Talent(2, 122 = BRICKY SKIN)
    )
        * (
            1
            + (
                Shrine(1 = Isaccian Shrine)
                + GetBribeBonus("22" = Firewalled Defence)
            ) / 100
        )
        * max(
            0.05, 1
            - (
                prayersReal(15, 1)
                + prayersReal(16, 1)
            ) / 100
        )
        * (
            1
            + (
                GoldFoodBonuses("Defence")
                + Talent(1, 9 = BUCKLERED UP)
                + EtcBonus("7" = % DEFENCE)
                + cache.DNSM.StarSigns.DefPct
                + GetBuffBonuses(124, 1)
                + CardSetBonuses(0 = {% EXP if below Lv 50, "4")
                + FlurboShop(6 = Milkyway Candies Talent)
                + chipBonuses("def")
                + GetSetBonus("AMAROK_SET", "Bonus", 0, 0)
            ) / 100
        )
        * (1 + (Divinity("Bonus_Minor", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0)
          + Summoning("VotingBonusz", 3, 0))
          / 100) + (Summoning("RooBonuses", 1, 0)
          + Summoning("VaultUpgBonus", 5, 0))
cache.DNSM.TotStatMAP[e] = i
return cache.DNSM.TotStatMAP[e]
```

**Uses:** `ArbitraryCode`, `ArcadeBonus`, `ArcaneType`, `CardBonus`, `CardSetBonuses`, `Companions`, `Divinity`, `DungeonStat`, `Dungon`, `EtcBonus`, `FlurboShop`, `GetBribeBonus`, `GetBuffBonuses`, `GetSetBonus`, `GoldFoodBonuses`, `MealBonus`, `RunCodeOfTypeXforThingY`, `Shrine`, `StampBonus`, `Summoning`, `Talent`, `Windwalker`, `chipBonuses`, `indexOf`, `prayersReal`  
**Reads:** `DNSM`, `DummyNumbersStatManager`, `GetPlayersUsernames`, `Lv0`, `UserInfo`  

**Follows on to:** [DEF](DungeonStat.md#def)

**Engine residue:** `index-search`

### Drop_Rarity

```python
TotStatMAP_entry = cache.DNSM.TotStatMAP[e]
t = cache.DNSM
i = TotalStats("LUK")
t.DropRateLUK = i
if cache.DNSM.DropRateLUK < 1000:
    t = cache.DNSM
    i = (pow(cache.DNSM.DropRateLUK + 1, 0.37) - 1) / 40
else:
    t = cache.DNSM
    i = (cache.DNSM.DropRateLUK - 1000)
        / (cache.DNSM.DropRateLUK + 2500) * 0.5 + 0.297
t.DropRateLUK = i
t = cache.DNSM
t.DropRateLUK2 = min(1.5 * RunCodeOfTypeXforThingY("CardLv", "mini5a"), 10)
  + (min(4 * RunCodeOfTypeXforThingY("CardLv", "caveC")
  + 6 * RunCodeOfTypeXforThingY("CardLv", "caveD"), 100)
  + (min(2 * RunCodeOfTypeXforThingY("CardLv", "anni4Event1"), 20)
  + min(3 * RunCodeOfTypeXforThingY("CardLv", "luckEvent1"), 25)))
  + (GoldFoodBonuses("DropRatez")
  + (6 * AchieveStatus(377 = Summoning GM)
  + 4 * AchieveStatus(381 = Big Big Hampter)
  + (Summoning("OwlBonuses", 4, 0)
  + (FarmingStuffs("LankRankUpgBonus", 9, 0) + (Summoning("VotingBonusz", 27, 0) + (Holes("B_UPG", 46, 0) + (FarmingStuffs("CropSCbonus", 7, 0) + (Summoning("GrimoireUpgBonus", 44, 0) + (Summoning("VaultUpgBonus", 18, 0) + (Holes("MeasurementBonusTOTAL", 15, 0) + (Companions(22 = Quenchie) + Companions(158 = Lucky Slug) + (Holes("B_UPG", 82, 20) + (Holes("MonumentROGbonuses", 2, 6) + (Thingies("EmperorBon", 11, 0) + (GetSetBonus("EFAUNT_SET", "Bonus", 0, 0) + (FarmingStuffs("ExoticBonusQTY", 59, 0) + (Thingies("FriendBonusStatz", 3, 0) + (Thingies("LegendPTS_bonus", 1, 0) + (Spelunk("ShopUpgBonus", 50, 0) + (Companions(111 = Clammie) + Talent(1, 239 = GRADED RATE) * RoyalG("TotalStatz", 0, 0)))))))))))))))))))))
t = cache.DNSM.TotStatMAP
t[e] = 1.4
    * cache.DNSM.DropRateLUK + (
        Talent(1, 279 = ROBBINGHOOD)
        + cache.DNSM.BoxRewards.DropRate
        + EtcBonus("2" = % DROP RATE)
        + EtcBonus("102" = % DROP CHANCE)
        + cache.DNSM.AlchBubbles.DropRate
        + CardBonus(10 = +{% Total Drop Rate)
        + Talent(1, 24 = CURSE OF MR LOOTY BOOTY)
        + cache.DNSM.StarSigns.Drop
        + GuildBonuses(10 = Gold Charm)
        + CardSetBonuses(0 = {% EXP if below Lv 50, "5")
        + CardSetBonuses(0 = {% EXP if below Lv 50, "6")
        + Shrine(4 = Clover Shrine)
        + prayersReal(7, 0)
        + Labb("SigilBonus", "Blank", 11, 0)
        + Breeding("ShinyBonusS", "Nah", 0, -1)
        + ArcadeBonus(27 = +{% Drop Rate)
        + Companions(3 = Crystal Custard)
        + Companions(50 = Santa Snake)
        + StampBonus("DropRate")
        + Talent(1, 655 = BOSS BATTLE SPILLOVER) * save.OptionsListAccount[189]
        + 5 * save.Dream[10]
        + Summoning("WinBonus", 9, 0)
        + Summoning("TomeBonus", 2, 0)
        + cache.DNSM.DropRateLUK2
        + ResearchStuff("Grid_Bonus", 173, 0)
        + Companions(132 = Mama Troll)
    ) / 100 + 1
TotStatMAP_entry
if TotStatMAP_entry < 5:
    t = cache.DNSM.TotStatMAP
    t[e] = min(5, TotStatMAP_entry + chipBonuses("dr") / 100)
if Dungon() != -1:
    t = cache.DNSM.TotStatMAP
    t[e] = 1 + (TotalStats("LUK") + DungeonStat("DropRarity")) / 100
if Dungon() == -1:
    if save.BundlesReceived.bun_v == 1:
        t = cache.DNSM.TotStatMAP
        t[e] = TotStatMAP_entry + 2
    t = cache.DNSM.TotStatMAP
    t[e] = TotStatMAP_entry * WorkbenchStuff("AdditionExtraEXPnDR", 0, 0)
    if save.OptionsListAccount[232] >= 1:
        t = cache.DNSM.TotStatMAP
        t[e] = TotStatMAP_entry + 0.3
    if save.BundlesReceived.bun_p == 1:
        t = cache.DNSM.TotStatMAP
        t[e] = 1.2 * TotStatMAP_entry
    t = cache.DNSM.TotStatMAP
    t[e] = TotStatMAP_entry
        * (1 + ArcaneType("ArcaneMapMulti_bon", 0, 0) / 100)
        * (1 + RoyalG("StatueBon", 1, 0) / 100)
        * (1 + MenagerieStuff("BoostQTY", 24, 0) / 100)
        * Stuff2("CelestialSkullBonus", 1, 0)
        * (1 + CardBonus(101 = +{% Drop Rate Multi) / 100)
        * (1 + cache.DNSM.FamBonusQTYs[32] / 100)
        * (1 + 0.3 * Companions(168 = Crystal Glunko))
        * (
            1
            + min(0.5, Companions(132 = Mama Troll))
            + 0.2 * CompLV2(132)
        )
        * (
            1
            + (
                SushiStuff("RoG_BonusQTY", 48, 0)
                + JellyOperation("RoG_BonusQTY", 14, 0)
            ) / 100
        )
        * max(1, Minehead("GlimboDRmulti", 0, 0))
        * (1 + Summoning("TomeBonus", 7, 0) / 100)
        * (1 + EtcBonus("99" = % BONUS DROP RATE) / 100)
        * (1 + Minehead("BonusQTY", 0, 0) / 100)
        * (1 + 5 * Dreamstuff("CloudBonus", 69) / 100)
    t = cache.DNSM.TotStatMAP
    t[e] = TotStatMAP_entry
        * (1 + Ninja("PristineBon", 3, 0) / 100)
        * (1 + EtcBonus("91" = % DROP RATE MULTI) / 100)
        * (1 + cache.DNSM.AlchVials["7drMulto"] / 100)
    t = cache.DNSM.TotStatMAP
    t[e] = TotStatMAP_entry
        * max(
            1,
            min(1.3, 1 + Companions(26 = Mallay))
            * (1 + 0.5 * Companions(160 = Glunko The Massive))
        )
        * max(1, min(1.01, 1 + Companions(50 = Santa Snake) / 2500))
t = cache.DNSM.TotStatMAP
t.NormzDR_GlunkC = TotStatMAP_entry
if save.CurrentMap == 216
    and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 17:
    t = cache.DNSM.TotStatMAP
    t[e] = Holes2("Cglunko_DR", 0, 0)
return TotStatMAP_entry
```

**Uses:** `AchieveStatus`, `ArcadeBonus`, `ArcaneType`, `Breeding`, `CardBonus`, `CardSetBonuses`, `CompLV2`, `Companions`, `Dreamstuff`, `DungeonStat`, `Dungon`, `EtcBonus`, `FarmingStuffs`, `GetSetBonus`, `GoldFoodBonuses`, `GuildBonuses`, `Holes`, `Holes2`, `JellyOperation`, `Labb`, `MenagerieStuff`, `Minehead`, `Ninja`, `ResearchStuff`, `RoyalG`, `RunCodeOfTypeXforThingY`, `Shrine`, `Spelunk`, `StampBonus`, `Stuff2`, `Summoning`, `SushiStuff`, `Talent`, `Thingies`, `TotalStats`, `WorkbenchStuff`, `chipBonuses`, `indexOf`, `prayersReal`  
**Reads:** `BundlesReceived`, `CurrentMap`, `DNSM`, `Dream`, `GetPlayersUsernames`, `Holes`, `OptionsListAccount`, `UserInfo`  

**Follows on to:** [DropRarity](DungeonStat.md#droprarity), [LUK](#luk)

**Engine residue:** `index-search`

### Dung_Power

```python
cache.DNSM.TotStatMAP[e] = cache.DNSM.TotalStatsDN
return cache.DNSM.TotStatMAP[e]
```

**Reads:** `DNSM`, `DummyNumbersStatManager`  

### Fishing_Power

```python
cache.DNSM.TotStatMAP[e] = cache.DNSM.TotalStatsDN
  + (ArbitraryCode("StatueBonusGiven8")
  + (cache.DNSM.AlchBubbles.W2 + cache.DNSM.AlchBubbles.W7))
return cache.DNSM.TotStatMAP[e]
```

**Uses:** `ArbitraryCode`  
**Reads:** `DNSM`, `DummyNumbersStatManager`  

### LUK

```python
if Dungon() != -1:
    i = floor(cache.DNSM.TotalStatsDN)
else:
    i = floor(
        cache.DNSM.AlchBubbles.TotalLUK
        + (
            Talent(1, 652 = STAT OVERLOAD)
            + Companions(8 = Sandy Pot)
        )
        + (1 + (EtcBonus("17" = % LUK)
          + (EtcBonus("46" = % ALL STATS)
          + (ArbitraryCode("AllStatPCT") + Ninja("PristineBon", 5, 0))
          + cache.DNSM.StarSigns.pctLUK))
          / 100) * (cache.DNSM.TotalStatsDN
          + (Talent(1, 13 = LUCKY CLOVER)
          + getbonus2(1, 54, -1) + (StampBonus("BaseLUK")
          + cache.DNSM.BoxRewards["15c"]
          + (EtcBonus("54" = LUK) + save.OptionsListAccount[177] * Dreamstuff("AllShimmerBonuses", 0))))
          + (cache.DNSM.BoxRewards.LUK
          + (cache.DNSM.FamBonusQTYs[4]
          + cache.DNSM.StarSigns.LUK + (min(ArbitraryCode("TotalQuestsComplete"), Talent(1, 618 = QUEST CHUNGUS)) + (TalentCalc(620 = WILL OF THE ELDEST) + (CardBonus(2 = +{ Base LUK) + (Talent(1, 23 = LUCKY HORSESHOE) + (StampBonus("BaseAllStat") + (ArbitraryCode("AllStat") + (Labb("SigilBonus", "Blank", 3, 0) + (cache.DNSM.AlchBubbles.A4 + (Breeding("ShinyBonusS", "Nah", 9, -1) + (ArcadeBonus(22 = +{ Base LUK) + Summoning("OwlBonuses", 5, 0))))))))))))))
    )
cache.DNSM.TotStatMAP[e] = i
return cache.DNSM.TotStatMAP[e]
```

**Uses:** `ArbitraryCode`, `ArcadeBonus`, `Breeding`, `CardBonus`, `Companions`, `Dreamstuff`, `Dungon`, `EtcBonus`, `Labb`, `Ninja`, `StampBonus`, `Summoning`, `Talent`, `TalentCalc`, `getbonus2`  
**Reads:** `DNSM`, `DummyNumbersStatManager`, `OptionsListAccount`  

**Follows on to:** [AllStatPCT](ArbitraryCode.md#allstatpct), [AllStat](ArbitraryCode.md#allstat), [TotalQuestsComplete](ArbitraryCode.md#totalquestscomplete)

### Mining_Power

```python
cache.DNSM.TotStatMAP[e] = cache.DNSM.TotalStatsDN
  + (ArbitraryCode("StatueBonusGiven2")
  + (cache.DNSM.AlchBubbles.W2 + cache.DNSM.AlchBubbles.W7))
return cache.DNSM.TotStatMAP[e]
```

**Uses:** `ArbitraryCode`  
**Reads:** `DNSM`, `DummyNumbersStatManager`  

### STR

```python
if Dungon() != -1:
    i = floor(cache.DNSM.TotalStatsDN)
else:
    i = floor(
        cache.DNSM.AlchBubbles.TotalSTR
        + (
            Talent(1, 652 = STAT OVERLOAD)
            + Companions(8 = Sandy Pot)
        )
        + (1 + (Talent(1, 143 = OVERBLOWN TESTOSTERONE)
          + EtcBonus("57" = % STR) + (EtcBonus("46" = % ALL STATS)
          + (ArbitraryCode("AllStatPCT") + Ninja("PristineBon", 4, 0))
          + (cache.DNSM.StarSigns.pctSTR + cache.DNSM.AlchBubbles.W8)))
          / 100) * (cache.DNSM.TotalStatsDN
          + (Talent(1, 10 = FIST OF RAGE)
          + getbonus2(1, 51, -1) + (StampBonus("BaseSTR")
          + EtcBonus("51" = STR))) + (Talent(1, 98 = ABSOLUTE UNIT)
          + Talent(1, 203 = BUILT DIFFERENT)
          + (GetBuffBonuses(94, 1) + (Talent(2, 142 = SKILL STRENGTHEN) + save.OptionsListAccount[174] * Dreamstuff("AllShimmerBonuses", 0))))
          + (cache.DNSM.FamBonusQTYs[14]
          + (cache.DNSM.StarSigns.STR
          + cache.DNSM.BoxRewards["23b"]
          + (TalentCalc(620 = WILL OF THE ELDEST) + (CardBonus(9 = +{ Base STR) + (StampBonus("BaseAllStat") + (ArbitraryCode("AllStat") + (Labb("SigilBonus", "Blank", 0, 0) + (cache.DNSM.AlchBubbles.W4 + (Breeding("ShinyBonusS", "Nah", 6, -1) + (ArcadeBonus(19 = +{ Base STR) + Summoning("OwlBonuses", 5, 0))))))))))))
    )
cache.DNSM.TotStatMAP[e] = i
return cache.DNSM.TotStatMAP[e]
```

**Uses:** `ArbitraryCode`, `ArcadeBonus`, `Breeding`, `CardBonus`, `Companions`, `Dreamstuff`, `Dungon`, `EtcBonus`, `GetBuffBonuses`, `Labb`, `Ninja`, `StampBonus`, `Summoning`, `Talent`, `TalentCalc`, `getbonus2`  
**Reads:** `DNSM`, `DummyNumbersStatManager`, `OptionsListAccount`  

**Follows on to:** [AllStatPCT](ArbitraryCode.md#allstatpct), [AllStat](ArbitraryCode.md#allstat)

### Trapping_Power

```python
cache.DNSM.TotStatMAP[e] = cache.DNSM.TotalStatsDN
  + (cache.DNSM.AlchBubbles.A2 + cache.DNSM.AlchBubbles.A8)
return cache.DNSM.TotStatMAP[e]
```

**Reads:** `DNSM`, `DummyNumbersStatManager`  

### Weapon_Power

```python
cache.DNSM.TotStatMAP[e] = 5 + cache.DNSM.BoxRewards["12a"]
  + FlurboShop(0 = Mini Keychain)
  + TotalFoodBonuses("WeaponPowerBoosts")
  + (CardBonus(18 = +{ Weapon Power)
  + RunCodeOfTypeXforThingY("CardLv", "w5b2")
  + (GuildBonuses(3 = Power of Pow)
  + Labb("SigilBonus", "Blank", 17, 0)))
  + (cache.DNSM.TotalStatsDN * (1
  + (chipBonuses("weppow") + (cache.DNSM.AlchBubbles.W1 + (cache.DNSM.AlchBubbles.A1 + cache.DNSM.AlchBubbles.M1)))
  / 100) + TalentCalc(616 = BEGINNER BEST CLASS)
  + (cache.DNSM.AlchVials.WeaponPOW
  + (cache.DNSM.FamBonusQTYs[16]
  + (cache.DNSM.StarSigns.WepPow + (ArcadeBonus(17 = +{ Weapon Power) + (Talent(1, 140 = TOUGH STEAKS) * floor(save.Lv0[10] / 10) + (Talent(1, 170 = GAMER STRENGTH) * floor(save.Lv0[15] / 10) + (Talent(1, 320 = CREW ROWING STRENGTH) * floor(save.Lv0[13] / 10) + Talent(1, 500 = BELIEVER STRENGTH) * floor(save.Lv0[14] / 10))) + (Talent(1, 365 = ANIMALISTIC FEROCITY) * getLOG(save.PetsStored[0][2]) + Talent(1, 530 = WIRED IN POWER) * floor(save.Lv0[12] / 10))))))))
return cache.DNSM.TotStatMAP[e]
```

**Uses:** `ArcadeBonus`, `CardBonus`, `FlurboShop`, `GuildBonuses`, `Labb`, `RunCodeOfTypeXforThingY`, `Talent`, `TalentCalc`, `TotalFoodBonuses`, `chipBonuses`, `getLOG`  
**Reads:** `DNSM`, `DummyNumbersStatManager`, `Lv0`, `PetsStored`  

### WIS

```python
if Dungon() != -1:
    i = floor(cache.DNSM.TotalStatsDN)
else:
    i = floor(
        cache.DNSM.AlchBubbles.TotalWIS
        + (
            Talent(1, 652 = STAT OVERLOAD)
            + Companions(8 = Sandy Pot)
        )
        + (1 + (Talent(1, 533 = UTMOST INTELLECT)
          + EtcBonus("58" = % WIS) + (EtcBonus("46" = % ALL STATS)
          + (ArbitraryCode("AllStatPCT") + Ninja("PristineBon", 10, 0))
          + (cache.DNSM.StarSigns.pctWIS + cache.DNSM.AlchBubbles.M9)))
          / 100) * (cache.DNSM.TotalStatsDN
          + (Talent(1, 12 = BOOK OF THE WISE)
          + getbonus2(1, 53, -1) + (StampBonus("BaseWIS")
          + EtcBonus("53" = WIS))) + (Talent(1, 459 = INDIVIDUAL INSIGHT)
          + save.OptionsListAccount[176]
          * Dreamstuff("AllShimmerBonuses", 0))
          + cache.DNSM.FamBonusQTYs[62]
          + (cache.DNSM.StarSigns.WIS
          + cache.DNSM.BoxRewards["22b"]
          + (Talent(1, 593 = INDIVIDUALITY)
          + TalentCalc(620 = WILL OF THE ELDEST)
          + (CardBonus(5 = +{ Base WIS) + (StampBonus("BaseAllStat") + (ArbitraryCode("AllStat") + (Labb("SigilBonus", "Blank", 2, 0) + (Talent(2, 532 = SKILL WIZ) + (cache.DNSM.AlchBubbles.M4 + (Breeding("ShinyBonusS", "Nah", 8, -1) + (ArcadeBonus(21 = +{ Base WIS) + Summoning("OwlBonuses", 5, 0))))))))))))
    )
cache.DNSM.TotStatMAP[e] = i
return cache.DNSM.TotStatMAP[e]
```

**Uses:** `ArbitraryCode`, `ArcadeBonus`, `Breeding`, `CardBonus`, `Companions`, `Dreamstuff`, `Dungon`, `EtcBonus`, `Labb`, `Ninja`, `StampBonus`, `Summoning`, `Talent`, `TalentCalc`, `getbonus2`  
**Reads:** `DNSM`, `DummyNumbersStatManager`, `OptionsListAccount`  

**Follows on to:** [AllStatPCT](ArbitraryCode.md#allstatpct), [AllStat](ArbitraryCode.md#allstat)

### Worship_Power

```python
cache.DNSM.TotStatMAP[e] = cache.DNSM.TotalStatsDN
  + (cache.DNSM.AlchBubbles.M2 + cache.DNSM.AlchBubbles.M7)
return cache.DNSM.TotStatMAP[e]
```

**Reads:** `DNSM`, `DummyNumbersStatManager`  
