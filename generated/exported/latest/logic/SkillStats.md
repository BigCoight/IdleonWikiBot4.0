# SkillStats

5 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AllBaseSkillEff](#allbaseskilleff)
- [AllEfficiencies](#allefficiencies)
- [AllSkillxpMULTI](#allskillxpmulti)
- [AllSkillxpz](#allskillxpz)
- [TownProdSpeedPCT](#townprodspeedpct)

---

### AllBaseSkillEff

```python
Breeding("ShinyBonusS", "Nah", 22, -1)
  + StampBonus("BaseAllEff") + Divinity("BlesssBonus", 2, 0)
  + cache.DNSM.BoxRewards["20b"]
  + chipBonuses("eff") + (Talent(1, 636 = SUPERSOURCE) + MainframeBonus(112))
```

**Uses:** `Breeding`, `Divinity`, `MainframeBonus`, `StampBonus`, `Talent`, `chipBonuses`  
**Reads:** `DNSM`  

### AllEfficiencies

```python
(
    1
    + (
        cache.DNSM.FamBonusQTYs[42]
        + EtcBonus("48" = % SKILL EFFICIENCY)
        + cache.DNSM.AlchVials["6SkillEff"]
        + Sailing("ArtifactBonus", 15, 0)
        + min(
            0.1
            * ArbitraryCode("TotalQuestsComplete"),
            Talent(1, 617 = STUDIOUS QUESTER)
        )
    ) / 100
)
    * (
        1
        + (
            MealBonus("Seff")
            + Talent(1, 646 = ANCIENT MULTITOOL)
            + (
                Summoning("TomeBonus", 1, 0)
                + GamingStatType("PaletteBonus", 10, 0)
            )
            + (
                chipBonuses("toteff")
                + 3 * RunCodeOfTypeXforThingY("CardLv", "Crystal4")
                + Thingies("FriendBonusStatz", 2, 0)
            )
            + RiftStuff("RiftSkillETC", 2)
            + (
                Holes("B_UPG", 49, 15)
                + save.OptionsListAccount[422]
            )
            + save.OptionsListAccount[180] * Dreamstuff("AllShimmerBonuses", 0)
        ) / 100
    )
    * (
        1
        + (
            CardBonus(84 = +{% All Skill Efficiency)
            + Companions(5 = Molti)
        ) / 100
    )
    * (1 + Summoning("WinBonus", 14, 0) / 100)
    * (
        1
        + (
            GuildBonuses(6 = Multi Tool)
            + CardSetBonuses(0 = {% EXP if below Lv 50, "2")
            + prayersReal(1, 0)
        ) / 100
    )
    * max(
        1
        - (
            GetBuffBonuses(40, 2)
            + prayersReal(17, 1)
        ) / 100, 0.01
    )
```

**Uses:** `ArbitraryCode`, `CardBonus`, `CardSetBonuses`, `Companions`, `Dreamstuff`, `EtcBonus`, `GamingStatType`, `GetBuffBonuses`, `GuildBonuses`, `Holes`, `MealBonus`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `Sailing`, `Summoning`, `Talent`, `Thingies`, `chipBonuses`, `prayersReal`  
**Reads:** `DNSM`, `OptionsListAccount`  

### AllSkillxpMULTI

```python
(1 + Summoning2("MeritocBonusz", 10, 0) / 100)
    * (1 + Thingies("LegendPTS_bonus", 20, 0) / 100)
    * (1 + Companions(32 = Whale))
```

**Uses:** `Companions`, `Summoning2`, `Thingies`  

### AllSkillxpz

```python
cache.DNSM.StarSigns.SkillEXP + (
    2 * RunCodeOfTypeXforThingY("CardLv", "springEvent2")
    + (
        CardBonus(50 = +{% Skill EXP)
        + ArcadeBonus(18 = +{% Skill EXP gain)
        + GoldFoodBonuses("SkillExp")
    )
    + Labb("BubonicGreen", "0", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0)
      * min(1, TalentEnh(536 = GREEN TUBE))
    + CardSetBonuses(0 = {% EXP if below Lv 50, "3")
    + 5 * RunCodeOfTypeXforThingY("CardLv", "w5a4")
    + (
        min(150, 100 * TalentEnh(35 = LUCKY CHARMS))
        + Shrine(5 = Summereading Shrine)
    )
    + ArbitraryCode("StatueBonusGiven17")
    + prayersReal(2, 0)
    + prayersReal(17, 0) - prayersReal(1, 1) - prayersReal(9, 1)
    + EtcBonus("27" = % SKILL EXP)
    + GetBuffBonuses(40, 1)
    + SaltLick(3 = +{% Class EXP and Skill EXP. Not really s…)
    + FlurboShop(2 = Deluxe Keychain)
    + cache.DNSM.BoxRewards["20c"]
    + Divinity(
        "Bonus_Minor",
        save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 1
    )
    + 10 * AchieveStatus(283 = Supernatural Gamer)
    + 25 * AchieveStatus(284 = Smokin' Stars)
    + 10 * AchieveStatus(294 = Long Live Bagur)
    + 15 * AchieveStatus(359 = Cob Enjoyer)
    + RiftStuff("RiftSkillETC", 1)
    + RiftStuff("RiftSkillETC", 4)
    + Breeding("ShinyBonusS", "Nah", 2, -1)
    + GamingStatType("MSA_Bonus", 5, 0)
    + Companions(9 = Bloque)
    + Summoning("WinBonus", 12, 0)
    + GuildBonuses(14 = Skilley Skillet)
    + Summoning("OwlBonuses", 3, 0)
    + Holes("B_UPG", 49, 10)
    + GetSetBonus("CHIZOAR_SET", "Bonus", 0, 0)
    + Thingies("FriendBonusStatz", 4, 0)
)
```

**Uses:** `AchieveStatus`, `ArbitraryCode`, `ArcadeBonus`, `Breeding`, `CardBonus`, `CardSetBonuses`, `Companions`, `Divinity`, `EtcBonus`, `FlurboShop`, `GamingStatType`, `GetBuffBonuses`, `GetSetBonus`, `GoldFoodBonuses`, `GuildBonuses`, `Holes`, `Labb`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `SaltLick`, `Shrine`, `Summoning`, `TalentEnh`, `Thingies`, `indexOf`, `prayersReal`  
**Reads:** `DNSM`, `GetPlayersUsernames`, `UserInfo`  

**Engine residue:** `index-search`

### TownProdSpeedPCT

```python
Talent(
    1, 269 = BROKEN TIME
) + cache.DNSM.StarSigns.TownSkillSpd
```

**Uses:** `Talent`  
**Reads:** `DNSM`  
