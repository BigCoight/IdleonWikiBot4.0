# TotalTalentPoints

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [TotalTalentPoints](#totaltalentpoints)

---

### TotalTalentPoints

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
save.SkillLevelsMAX[10] = 100 + (Talent(1, 81 = STR SUMMORE)
  + (Talent(2, 143 = OVERBLOWN TESTOSTERONE) + getbonus2(1, 51, -1)))
if save.SkillLevelsMAX[11] > 5:
    save.SkillLevelsMAX[11] = 100
      + (Talent(1, 293 = AGI AGAIN)
      + (Talent(2, 368 = ADAPTATION REVELATION) + getbonus2(1, 52, -1)))
if save.SkillLevelsMAX[12] > 5:
    save.SkillLevelsMAX[12] = 100
      + (Talent(1, 488 = WIS WUMBO)
      + (Talent(2, 533 = UTMOST INTELLECT) + getbonus2(1, 53, -1)))
if save.Lv0[0] > 10:
    save.SkillLevelsMAX[75] = 100 + Talent(1, 38 = BLISS N CHIPS)
if save.SkillLevelsMAX[23] > 5:
    save.SkillLevelsMAX[23] = 100
      + (Talent(2, 38 = BLISS N CHIPS) + getbonus2(1, 54, -1))
if save.SkillLevelsMAX[87] > 1:
    save.SkillLevelsMAX[87] = max(100
      + min(Talent(1, 114 = BEEFY BOTTLES), save.CauldronInfo[0][1]), save.SkillLevelsMAX[87])
    save.SkillLevelsMAX[86] = max(100
      + min(Talent(1, 129 = BLOCKY BOTTLES), save.CauldronInfo[0][1]), save.SkillLevelsMAX[86])
if save.SkillLevelsMAX[266] > 1:
    save.SkillLevelsMAX[266] = max(100
      + min(Talent(1, 294 = VELOCITY VESSELS), save.CauldronInfo[1][1]), save.SkillLevelsMAX[266])
    save.SkillLevelsMAX[267] = max(100
      + min(Talent(1, 309 = VISIBILITY VESSELS), save.CauldronInfo[1][1]), save.SkillLevelsMAX[267])
if save.SkillLevelsMAX[446] > 1:
    save.SkillLevelsMAX[446] = max(100
      + min(Talent(1, 474 = FUSCIA FLASKS), save.CauldronInfo[2][1]), save.SkillLevelsMAX[446])
    save.SkillLevelsMAX[447] = max(100
      + min(Talent(1, 489 = FANTASIA FLASKS), save.CauldronInfo[2][1]), save.SkillLevelsMAX[447])
if save.SkillLevelsMAX[79] > 1:
    save.SkillLevelsMAX[79] = max(100
      + min(Talent(1, 39 = COLLOQUIAL CONTAINERS), save.CauldronInfo[3][0]), 100)
if save.SkillLevelsMAX[625] > -0.5:
    save.SkillLevelsMAX[625] = floor(max(1, save.CauldronInfo[3][5]
      + MealBonus("TPpete")))
if Summoning("VaultUpgBonus", 49, 0) > 0:
    save.SkillLevelsMAX[658] = Summoning("VaultUpgBonus", 49, 0)
cache.DNSM.TalentDL = []
i = []
cache.DNSM.TalentDLbonus = i
cache.DNSM.TalentDN4 = -3
for i in range(9): # walks save.Lv0[1..9]
    cache.DNSM.TalentDN4 += save.Lv0[i + 1]
i = cache.DNSM.TalentDN4 + round(Talent(1, 275 = TALENTED REINVESTOR))
cache.DNSM.TalentDN4 = i
cache.DNSM.TalentDL.push(cache.DNSM.TalentDN4)
cache.DNSM.TalentDN4 = 0
for i in range(9): # walks save.Lv0[1..9]
    cache.DNSM.TalentDN4 += floor(save.Lv0[i + 1] / 2)
cache.DNSM.TalentDL.push(cache.DNSM.TalentDN4)
cache.DNSM.TalentDN4 = 0
for i in range(9): # walks save.Lv0[1..9]
    cache.DNSM.TalentDN4 += floor(save.Lv0[i + 1] / 5)
cache.DNSM.TalentDL.push(cache.DNSM.TalentDN4)
cache.DNSM.TalentDLbonus.push(save.CurrenciesOwned.TalentPoints[0])
cache.DNSM.TalentDLbonus.push(save.CurrenciesOwned.TalentPoints[1])
cache.DNSM.TalentDLbonus.push(save.CurrenciesOwned.TalentPoints[2])
cache.DNSM.TalentDLbonus.push(save.CurrenciesOwned.TalentPoints[3])
cache.DNSM.TalentDLbonus.push(save.CurrenciesOwned.TalentPoints[4])
cache.DNSM.TalentDLbonus.push(save.CurrenciesOwned.TalentPoints[5])
for i in range(4):
    if save.CharacterClass < 7:
        cache.DNSM.TalentDLbonus[i] += cache.DNSM.AlchBubbles.TalArchers
    elif save.CharacterClass < 19:
        cache.DNSM.TalentDLbonus[i] += cache.DNSM.AlchBubbles.TalWarrior
    elif save.CharacterClass < 31:
        cache.DNSM.TalentDLbonus[i] += cache.DNSM.AlchBubbles.TalArchers
    else:
        cache.DNSM.TalentDLbonus[i] += cache.DNSM.AlchBubbles.TalWiz
if save.CharacterClass == 14:
    cache.DNSM.TalentDLbonus[4] += Summoning("GrimoireUpgBonus", 32, 0)
if save.CharacterClass == 29:
    cache.DNSM.TalentDLbonus[4] += (Windwalker("CompassBonus", 56, 0)
      + Windwalker("CompassBonus", 67, 0))
if save.CharacterClass == 40:
    cache.DNSM.TalentDLbonus[4] += ArcaneType("ArcaneUpgBonus", 33, 0)
cache.DNSM.TalentDL2 = []
cache.DNSM.TalentDL2.push(floor(3
  * (save.Lv0[0] - 1) + (cache.DNSM.TalentDL[0]
  + (cache.DNSM.TalentDLbonus[0] + (cache.DNSM.AlchVials.Tab1Pts + (cache.DNSM.StarSigns.TalPts1 + (StampBonus("Talent1") + (5 * AchieveStatus(54 = Heyo!) + (FlurboShop(1 = Average Keychain) + (ArcadeBonus(16 = +{ Tab 1 Talent Pt) + (6 * AchieveStatus(216 = Bland Dish) + (Breeding("ShinyBonusS", "Nah", 10, -1) + (Summoning("VaultUpgBonus", 1, 0) + (Companions(20 = Flying Worm) + save.OptionsListAccount[436]))))))))))))
  - e[0]))
cache.DNSM.TalentDL2.push(floor(3
  * (save.Lv0[0] - 6) + (cache.DNSM.TalentDL[1]
  + (cache.DNSM.TalentDLbonus[1] + cache.DNSM.AlchVials.Tab2Pts + (Talent(1, 119 = BACK TO BASICS) + (Talent(1, 299 = PREVIOUS POINTS) + (Talent(1, 494 = EARLIER EDUCATION) + (StampBonus("Talent2") + (Talent(1, 44 = JMAN WAS BETTER) + (2 * AchieveStatus(76 = Wassup Yo!) + 3 * AchieveStatus(78 = Buzz Buzz) + (FlurboShop(1 = Average Keychain) + (8 * AchieveStatus(230 = Hunned Times a Day) + (Breeding("ShinyBonusS", "Nah", 11, -1) + (Summoning("VaultUpgBonus", 6, 0) + Companions(20 = Flying Worm)))))))))))))
  - e[1]))
cache.DNSM.TalentDL2.push(floor(3
  * (save.Lv0[0] - 29) + (cache.DNSM.TalentDL[1]
  + (cache.DNSM.TalentDLbonus[2] + cache.DNSM.AlchVials.Tab3Pts + (StampBonus("Talent3") + (5 * AchieveStatus(166 = Entangled Compounds) + 10 * AchieveStatus(170 = I Constructed!) + (FlurboShop(1 = Average Keychain) + (8 * AchieveStatus(219 = I LOVE These Mobs) + (Breeding("ShinyBonusS", "Nah", 12, -1) + (Summoning("VaultUpgBonus", 40, 0) + Companions(20 = Flying Worm)))))))))
  - e[2]))
if save.CharacterClass == 4:
    cache.DNSM.TalentDL2.push(floor(max(0, 1
      + Companions(20 = Flying Worm)
      + Talent(1, 34 = ONE STEP AHEAD)
      + Talent(2, 45 = VOID TRIAL RERUN)
      * save.OptionsListAccount[158]
      - e[3])))
else:
    cache.DNSM.TalentDL2.push(floor(max(0, 3
      * min(save.Lv0[0] - 89, 100) + max(0, 2 * (save.Lv0[0] - 189))
      + (cache.DNSM.TalentDL[2] + (cache.DNSM.TalentDLbonus[3] + (StampBonus("Talent4") + (FlurboShop(1 = Average Keychain) + (floor(save.Lv0[14] / 2) + (cache.DNSM.AlchVials.Tab4Pts + (3 * save.Tasks[2][4][0] + (10 * AchieveStatus(292 = Glory To Nobisect) + (10 * AchieveStatus(295 = POiNG Champion) + (10 * AchieveStatus(239 = The True King) + (15 * AchieveStatus(240 = The True Pirate) + (12 * AchieveStatus(241 = The True Emperor) + (Breeding("ShinyBonusS", "Nah", 13, -1) + Companions(20 = Flying Worm))))))))))))))
      - e[3])))
if save.CharacterClass == 12 or save.CharacterClass == 16:
    cache.DNSM.TalentDL2.push(floor(max(0, 1
      + (Thingies("OrbletMarketBonus", 2, 0) + (Spelunk("ShopUpgBonus", 62, 0) + (50 * Spelunk("DoWeHaveLoreN1", 9, 0) + (5 * save.Tasks[2][5][0] + (Summoning("GrimoireUpgBonus", 45, 0) + (Windwalker("CompassBonus", 46, 0) + (Companions(20 = Flying Worm) + (RoyalG("ArmoryUpgBonus", 46, 0) + (RoyalG("ArmoryUpgBonus", 47, 0) + (RoyalG("ArmoryUpgBonus", 48, 0) + (RoyalG("ArmoryUpgBonus", 49, 0) + (JellyOperation("RoG_BonusQTY", 6, 0) + JellyOperation("RoG_BonusQTY", 59, 0)))))))))))))
      - e[4])))
else:
    cache.DNSM.TalentDL2.push(floor(max(0, 3
      * (save.Lv0[0] - 249) + (cache.DNSM.TalentDL[2] + (cache.DNSM.TalentDLbonus[4] + (StampBonus("Talent5") + (FlurboShop(1 = Average Keychain) + (5 * save.Tasks[2][5][0] + (Summoning("GrimoireUpgBonus", 45, 0) + (Windwalker("CompassBonus", 46, 0) + Companions(20 = Flying Worm))))))))
      - e[4])))
cache.DNSM.TalentDL2.push(floor(save.Lv0[0]
  - 1 + (cache.DNSM.TalentDL[0] + Talent(1, 8 = STAR PLAYER)
  + (cache.DNSM.TalentDLbonus[5] + cache.DNSM.FamBonusQTYs[64] + (Talent(1, 622 = STONKS!) + (StampBonus("TalentS") + (Talent(1, 17 = SUPERNOVA PLAYER) + (floor(GuildBonuses(11 = Star Dazzle)) + (FlurboShop(1 = Average Keychain) + (min(5 * RunCodeOfTypeXforThingY("CardLv", "w4b2"), 50) + (min(15 * RunCodeOfTypeXforThingY("CardLv", "Boss2C"), 100) + min(4 * RunCodeOfTypeXforThingY("CardLv", "fallEvent1"), 100)) + (Labb("SigilBonus", "Blank", 9, 0) + (10 * AchieveStatus(212 = Bottle Capital) + (20 * AchieveStatus(289 = Artifact Jones) + (20 * AchieveStatus(305 = Utter DISRESPECT) + (Breeding("ShinyBonusS", "Nah", 14, -1) + (GetBribeBonus("32" = Star Scraper) + (100 * RandomEvent("FractalIslandBonus", 5, 999) + (Summoning("VaultUpgBonus", 53, 0) + Companions(20 = Flying Worm)))))))))))))))))
  - e[5]))
return cache.DNSM.TalentDL2
```

**Uses:** `AchieveStatus`, `ArcadeBonus`, `ArcaneType`, `Breeding`, `Companions`, `FlurboShop`, `GetBribeBonus`, `GuildBonuses`, `JellyOperation`, `Labb`, `MealBonus`, `RandomEvent`, `RoyalG`, `RunCodeOfTypeXforThingY`, `Spelunk`, `StampBonus`, `Summoning`, `Talent`, `Thingies`, `Windwalker`, `getbonus2`, `push`  
**Reads:** `CauldronInfo`, `CharacterClass`, `CurrenciesOwned`, `DNSM`, `Lv0`, `OptionsListAccount`, `SkillLevelsMAX`, `Tasks`  
