# AFKgainrates

10 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Catching](#catching)
- [Choppin](#choppin)
- [Cooking](#cooking)
- [Divinity](#divinity)
- [Fighting](#fighting)
- [Fishing](#fishing)
- [Laboratory](#laboratory)
- [Mining](#mining)
- [Research](#research)
- [Spelunking](#spelunking)

---

### Catching

```python
(
    i = (
        0.5
        + (
            Talent(1, 298 = SUNSET ON THE HIVES)
            + TrappingStuffs("TrapMGbonus", 8)
            + cache.DNSM.BoxRewards.CatchAFK
            + Talent(1, 621 = TICK TOCK)
            + cache.DNSM.AFKgainzzALL
            + CardBonus(41 = +{% Catching Away Gains)
            + cache.DNSM.StarSigns.SkillAFK
            + GetBribeBonus("24" = AFKeylogging)
            + cache.DNSM.AlchBubbles.CatchinAFK
            + EtcBonus("97" = % CATCH AFK GAIN)
        ) / 100
    )
    * cache.DNSM.AFKgainzzALLmulti,
    cache.DNSM.AFKgainzzDNz = i,
    max(0.01, cache.DNSM.AFKgainzzDNz)
)
```

**Uses:** `CardBonus`, `EtcBonus`, `GetBribeBonus`, `Talent`, `TrappingStuffs`  
**Reads:** `DNSM`  

### Choppin

```python
(
    i = (
        0.5
        + (
            Talent(1, 449 = ACTIVE AFK'ER)
            + cache.DNSM.BoxRewards.ChopAFK
            + TrappingStuffs("TrapMGbonus", 8)
            + Talent(1, 621 = TICK TOCK)
            + cache.DNSM.AFKgainzzALL
            + CardBonus(36 = +{% Choppin Away Gains)
            + cache.DNSM.StarSigns.SkillAFK
            + GetBribeBonus("24" = AFKeylogging)
            + cache.DNSM.AlchBubbles.ChoppinAFK
        ) / 100
    )
    * cache.DNSM.AFKgainzzALLmulti,
    cache.DNSM.AFKgainzzDNz = i,
    max(0.01, cache.DNSM.AFKgainzzDNz)
)
```

**Uses:** `CardBonus`, `GetBribeBonus`, `Talent`, `TrappingStuffs`  
**Reads:** `DNSM`  

### Cooking

```python
(
    i = (
        0.5
        + (
            Talent(1, 89 = IDLE SKILLING)
            + Talent(1, 621 = TICK TOCK)
            + cache.DNSM.AFKgainzzALL
            + TrappingStuffs("TrapMGbonus", 8)
            + cache.DNSM.StarSigns.SkillAFK
            + GetBribeBonus("24" = AFKeylogging)
            + Talent(1, 147 = WAITING TO COOL)
        ) / 100
    )
    * cache.DNSM.AFKgainzzALLmulti,
    cache.DNSM.AFKgainzzDNz = i,
    max(0.01, cache.DNSM.AFKgainzzDNz)
)
```

**Uses:** `GetBribeBonus`, `Talent`, `TrappingStuffs`  
**Reads:** `DNSM`  

### Divinity

```python
1
```

### Fighting

```python
(
    t = cache.DNSM,
    i = (
        0.4
        + (
            cache.DNSM.FamBonusQTYs[8]
            + cache.DNSM.BoxRewards.fightAFK
            + Talent(1, 88 = IDLE BRAWLING)
            + GetBribeBonus("3" = Sleeping on the Job)
            + Talent(1, 268 = IDLE SHOOTING)
            + CardSetBonuses(0 = {% EXP if below Lv 50, "10")
            + Talent(1, 448 = IDLE CASTING)
            + Talent(1, 621 = TICK TOCK)
            + cache.DNSM.AFKgainzzALL
            + CardBonus(43 = +{% Fighting AFK gain rate)
            + Talent(1, 79 = SLEEPIN' ON THE JOB)
            + EtcBonus("20" = % FIGHT AFK GAIN)
            + EtcBonus("59" = % ALL AFK GAIN)
            + cache.DNSM.StarSigns.FightAFK
            + GuildBonuses(4 = REM Fighting)
            + prayersReal(4, 0) - prayersReal(12, 1)
            + chipBonuses("fafk")
            + RunCodeOfTypeXforThingY("CardLv", "w6d1")
        ) / 100
    )
    * cache.DNSM.AFKgainzzALLmulti, t.AFKgainzzDNz = i,
    save.CurrentMap == 306
    and (
        t = cache.DNSM, i = 0.2
        * (
            0.4
            + (
                cache.DNSM.FamBonusQTYs[8]
                + cache.DNSM.BoxRewards.fightAFK
                + Talent(1, 88 = IDLE BRAWLING)
                + GetBribeBonus("3" = Sleeping on the Job)
                + Talent(1, 268 = IDLE SHOOTING)
                + CardSetBonuses(0 = {% EXP if below Lv 50, "10")
                + Talent(1, 448 = IDLE CASTING)
                + Talent(1, 621 = TICK TOCK)
                + cache.DNSM.AFKgainzzALL
                + CardBonus(43 = +{% Fighting AFK gain rate)
                + Talent(1, 79 = SLEEPIN' ON THE JOB)
                + EtcBonus("20" = % FIGHT AFK GAIN)
                + EtcBonus("59" = % ALL AFK GAIN)
                + cache.DNSM.StarSigns.FightAFK
                + GuildBonuses(4 = REM Fighting)
                + prayersReal(4, 0) - prayersReal(12, 1)
                + chipBonuses("fafk")
                + RunCodeOfTypeXforThingY("CardLv", "w6d1")
            ) / 100
        )
        * cache.DNSM.AFKgainzzALLmulti, t.AFKgainzzDNz = i
    ),
    save.CurrentMap == 216
    and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 17
    and (
        t = cache.DNSM,
        i = Holes2("Cglunko_AFKgains", 0, 0)
        * (1 + 30 * min(1, save.BundlesReceived.bun_u) / 100), t.AFKgainzzDNz = i
    ),
    max(0.01, cache.DNSM.AFKgainzzDNz)
)
```

**Uses:** `CardBonus`, `CardSetBonuses`, `EtcBonus`, `GetBribeBonus`, `GuildBonuses`, `Holes2`, `RunCodeOfTypeXforThingY`, `Talent`, `chipBonuses`, `indexOf`, `prayersReal`  
**Reads:** `BundlesReceived`, `CurrentMap`, `DNSM`, `GetPlayersUsernames`, `Holes`, `UserInfo`  

**Engine residue:** `index-search`

### Fishing

```python
(
    i = (
        0.5
        + (
            Talent(1, 89 = IDLE SKILLING)
            + Talent(1, 118 = CATCHING SOME ZZZ'S)
            + TrappingStuffs("TrapMGbonus", 8)
            + cache.DNSM.BoxRewards.FishAFK
            + Talent(1, 621 = TICK TOCK)
            + cache.DNSM.AFKgainzzALL
            + CardBonus(39 = +{% Fishing Away Gains)
            + cache.DNSM.StarSigns.SkillAFK
            + GetBribeBonus("24" = AFKeylogging)
            + cache.DNSM.AlchBubbles.MinFshAFK
            + EtcBonus("64" = % FISH AFK GAIN)
        ) / 100
    )
    * cache.DNSM.AFKgainzzALLmulti,
    cache.DNSM.AFKgainzzDNz = i,
    max(0.01, cache.DNSM.AFKgainzzDNz)
)
```

**Uses:** `CardBonus`, `EtcBonus`, `GetBribeBonus`, `Talent`, `TrappingStuffs`  
**Reads:** `DNSM`  

### Laboratory

```python
(
    i = (
        0.5
        + (
            Talent(1, 621 = TICK TOCK)
            + cache.DNSM.AFKgainzzALL
            + TrappingStuffs("TrapMGbonus", 8)
            + cache.DNSM.StarSigns.SkillAFK
            + GetBribeBonus("24" = AFKeylogging)
        ) / 100
    )
    * cache.DNSM.AFKgainzzALLmulti,
    cache.DNSM.AFKgainzzDNz = i,
    max(0.01, cache.DNSM.AFKgainzzDNz)
)
```

**Uses:** `GetBribeBonus`, `Talent`, `TrappingStuffs`  
**Reads:** `DNSM`  

### Mining

```python
(
    i = (
        0.5
        + (
            Talent(1, 89 = IDLE SKILLING)
            + cache.DNSM.BoxRewards.MinAFK
            + TrappingStuffs("TrapMGbonus", 8)
            + Talent(1, 621 = TICK TOCK)
            + cache.DNSM.AFKgainzzALL
            + CardBonus(33 = +{% Mining Away Gains)
            + cache.DNSM.StarSigns.SkillAFK
            + GetBribeBonus("24" = AFKeylogging)
            + cache.DNSM.AlchBubbles.MinFshAFK
        ) / 100
    )
    * cache.DNSM.AFKgainzzALLmulti,
    cache.DNSM.AFKgainzzDNz = i,
    max(0.01, cache.DNSM.AFKgainzzDNz)
)
```

**Uses:** `CardBonus`, `GetBribeBonus`, `Talent`, `TrappingStuffs`  
**Reads:** `DNSM`  

### Research

```python
i = i, max(0.01, cache.DNSM.AFKgainzzDNz)
min(1, 0.01 + (Companions(28 = RIP Tide)
  + (Holes("GambitBonuses", 15, 0)
  + (Minehead("BonusQTY", 1, 0) + (Minehead("BonusQTY", 10, 0) + (ResearchStuff("Grid_Bonus", 71, 0) + (ResearchStuff("Grid_Bonus", 111, 0) + (min(6, round(save.Sailing[3][36])) + (min(RunCodeOfTypeXforThingY("CardLv", "w7b11"), 10) + (20 * Companions(153 = Rift Stalker) + 10 * CompLV2(153) + (2 * save.GemItemsPurchased[45] + (SushiStuff("RoG_BonusQTY", 4, 0) + SushiStuff("RoG_BonusQTY", 24, 0))))))))))))
  / 100), cache.DNSM.AFKgainzzDNz = i, max(0.01, cache.DNSM.AFKgainzzDNz)
```

**Uses:** `CompLV2`, `Companions`, `Holes`, `Minehead`, `ResearchStuff`, `RunCodeOfTypeXforThingY`, `SushiStuff`  
**Reads:** `DNSM`, `GemItemsPurchased`, `Sailing`  

### Spelunking

```python
(
    i = (
        0.5
        + (
            Spelunk("BigFishBonuses", 2, 0)
            + Companions(28 = RIP Tide)
            + CardBonus(99 = +{% Spelunking AFK Gain)
            + cache.DNSM.AlchVials["7skillw7afk"]
        ) / 100
        + Spelunk("SpelunkingAFKgains_PCTofALL", 0, 0)
          / 100 * ((Talent(1, 621 = TICK TOCK)
          + (cache.DNSM.AFKgainzzALL + (TrappingStuffs("TrapMGbonus", 8) + (cache.DNSM.StarSigns.SkillAFK + GetBribeBonus("24" = AFKeylogging)))))
          / 100)
    )
    * cache.DNSM.AFKgainzzALLmulti,
    cache.DNSM.AFKgainzzDNz = i,
    max(0.01, cache.DNSM.AFKgainzzDNz)
)
```

**Uses:** `CardBonus`, `Companions`, `GetBribeBonus`, `Spelunk`, `Talent`, `TrappingStuffs`  
**Reads:** `DNSM`  
