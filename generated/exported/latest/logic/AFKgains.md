# AFKgains

10 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CATCHING](#catching)
- [CHOPPIN](#choppin)
- [COOKING](#cooking)
- [DIVINITY](#divinity)
- [FIGHTING](#fighting)
- [FISHING](#fishing)
- [LABORATORY](#laboratory)
- [MINING](#mining)
- [Nothing](#nothing)
- [Paying_Respect](#paying_respect)

---

### CATCHING

```python
i.AFKrewMapz = s
s = []
i = s
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
save.TimeAway.Player < 10000 and save.TimeAway.Player = save.TimeAway.GlobalTime
save.TimeAway.GlobalTime - save.TimeAway.Player > 200000000 and save.TimeAway.Player = save.TimeAway.GlobalTime
save.TimeAway.GlobalTime - save.TimeAway.Player > 120
    and (
        AFKcode(
            "AnvilPA",
            save.TimeAway.GlobalTime
            - save.TimeAway.Player
        ),
        save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0
        and save.PlayerStuff[0] = min(save.PlayerStuff[0]
          + SkillStats("WorshipSpeed")
          * ((save.TimeAway.GlobalTime - save.TimeAway.Player)
          / 3600), SkillStats("WorshipChargeMax"))
    )
if save.TimeAway.GlobalTime - save.TimeAway.Player > 120:
    i = cache.DNSM.AFKrewMapz
    i.Time = round(
        save.TimeAway.GlobalTime
        - save.TimeAway.Player
    )
    if prayersReal(2, 1) > 2:
        i = cache.DNSM.AFKrewMapz
        i.Time = min(cache.DNSM.AFKrewMapz.Time, 36000)
    i = cache.DNSM
    i.FoodUseCoeffzz = AFKfoodsTimeRedux(
        "Catching",
        cache.DNSM.AFKrewMapz.Time
    )
    i = cache.DNSM.AFKrewMapz
    s = floor(
        cache.DNSM.AFKrewMapz.Time / 3600
        * floor(
            HourlyKillRate("Catching")
            * AFKgainrates("Catching")
            * (1 + SkillStats("CatchingMultiOre") / 100)
            * SkillStats("CatchingOreValue")
        )
    )
    i[save.AFKtarget] = s
    e = cache.DNSM.AFKrewMapz.Time / 3600
        * HourlyKillRate("Catching")
        * AFKgainrates("Catching")
    t = e
        * save.MonsterDefinitionsGET[save.AFKtarget].ExpGiven
    i = save.MonsterDefinitionsGET
    if t * ExpMulti(i[save.AFKtarget].ExpType) < 2000000000:
        i = cache.DNSM.AFKrewMapz
        o = (
            cache.DNSM.AFKrewMapz.Time / 3600
            * HourlyKillRate("Catching")
            * AFKgainrates("Catching")
        )
            * save.MonsterDefinitionsGET[save.AFKtarget].ExpGiven
        s = floor(
            o
            * ExpMulti(save.MonsterDefinitionsGET[save.AFKtarget].ExpType)
        )
    else:
        i = cache.DNSM.AFKrewMapz
        o = (
            cache.DNSM.AFKrewMapz.Time / 3600
            * HourlyKillRate("Catching")
            * AFKgainrates("Catching")
        )
            * save.MonsterDefinitionsGET[save.AFKtarget].ExpGiven
        s = o
            * ExpMulti(save.MonsterDefinitionsGET[save.AFKtarget].ExpType)
    i.Catching_Exp = s
    i = cache.DNSM
    i.AFKrewDL1 = GenerateMonsterDrops(
        floor(
            cache.DNSM.AFKrewMapz.Time / 3600
            * HourlyKillRate("Catching")
            * AFKgainrates("Catching")
        ),
        save.AFKtarget
    )
    e = 0
    i = cache.DNSM.AFKrewDL1
    while e < len(i):
        t = i[e]
        e += 1
        cache.DNSM.AFKrewMapz[str(t[0])] = t[1]
    cache.DNSM.AFKrewMapz["%_Chance_for_a_Card"] = 777
```

**Uses:** `AFKcode`, `AFKfoodsTimeRedux`, `AFKgainrates`, `ExpMulti`, `GenerateMonsterDrops`, `HourlyKillRate`, `SkillStats`, `prayersReal`  
**Reads:** `AFKtarget`, `DNSM`, `DummyNumbersStatManager`, `MonsterDefinitionsGET`, `PixelHelperActor`, `PlayerStuff`, `TimeAway`  

**Follows on to:** [CatchingMultiOre](SkillStats.md#catchingmultiore), [CatchingOreValue](SkillStats.md#catchingorevalue), [Catching](AFKgainrates.md#catching), [Catching](HourlyKillRate.md#catching)

**Engine residue:** `engine-behavior`, `uncounted-loop`

### CHOPPIN

```python
i.AFKrewMapz = s
s = []
i = s
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
save.TimeAway.Player < 10000 and save.TimeAway.Player = save.TimeAway.GlobalTime
save.TimeAway.GlobalTime - save.TimeAway.Player > 200000000 and save.TimeAway.Player = save.TimeAway.GlobalTime
save.TimeAway.GlobalTime - save.TimeAway.Player > 120
    and (
        AFKcode(
            "AnvilPA",
            save.TimeAway.GlobalTime
            - save.TimeAway.Player
        ),
        save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0
        and save.PlayerStuff[0] = min(save.PlayerStuff[0]
          + SkillStats("WorshipSpeed")
          * ((save.TimeAway.GlobalTime - save.TimeAway.Player)
          / 3600), SkillStats("WorshipChargeMax"))
    )
if save.TimeAway.GlobalTime - save.TimeAway.Player > 120:
    i = cache.DNSM.AFKrewMapz
    i.Time = round(
        save.TimeAway.GlobalTime
        - save.TimeAway.Player
    )
    if prayersReal(2, 1) > 2:
        i = cache.DNSM.AFKrewMapz
        i.Time = min(cache.DNSM.AFKrewMapz.Time, 36000)
    i = cache.DNSM
    i.FoodUseCoeffzz = AFKfoodsTimeRedux(
        "Choppin",
        cache.DNSM.AFKrewMapz.Time
    )
    i = cache.DNSM.AFKrewMapz
    s = floor(
        cache.DNSM.AFKrewMapz.Time / 3600
        * floor(
            HourlyKillRate("Choppin")
            * AFKgainrates("Choppin")
            * (1 + SkillStats("ChoppinMultiOre") / 100)
            * SkillStats("ChoppinOreValue")
        )
    )
    i[save.AFKtarget] = s
    e = cache.DNSM.AFKrewMapz.Time / 3600
        * HourlyKillRate("Choppin")
        * AFKgainrates("Choppin")
    t = e
        * save.MonsterDefinitionsGET[save.AFKtarget].ExpGiven
    i = save.MonsterDefinitionsGET
    if t * ExpMulti(i[save.AFKtarget].ExpType) < 2000000000:
        i = cache.DNSM.AFKrewMapz
        o = (
            cache.DNSM.AFKrewMapz.Time / 3600
            * HourlyKillRate("Choppin")
            * AFKgainrates("Choppin")
        )
            * save.MonsterDefinitionsGET[save.AFKtarget].ExpGiven
        s = floor(
            o
            * ExpMulti(save.MonsterDefinitionsGET[save.AFKtarget].ExpType)
        )
    else:
        i = cache.DNSM.AFKrewMapz
        o = (
            cache.DNSM.AFKrewMapz.Time / 3600
            * HourlyKillRate("Choppin")
            * AFKgainrates("Choppin")
        )
            * save.MonsterDefinitionsGET[save.AFKtarget].ExpGiven
        s = o
            * ExpMulti(save.MonsterDefinitionsGET[save.AFKtarget].ExpType)
    i.Choppin_Exp = s
    i = cache.DNSM
    i.AFKrewDL1 = GenerateMonsterDrops(
        floor(
            cache.DNSM.AFKrewMapz.Time / 3600
            * HourlyKillRate("Choppin")
            * AFKgainrates("Choppin")
        ),
        save.AFKtarget
    )
    e = 0
    i = cache.DNSM.AFKrewDL1
    while e < len(i):
        t = i[e]
        e += 1
        cache.DNSM.AFKrewMapz[str(t[0])] = t[1]
    cache.DNSM.AFKrewMapz["%_Chance_for_a_Card"] = 777
```

**Uses:** `AFKcode`, `AFKfoodsTimeRedux`, `AFKgainrates`, `ExpMulti`, `GenerateMonsterDrops`, `HourlyKillRate`, `SkillStats`, `prayersReal`  
**Reads:** `AFKtarget`, `DNSM`, `DummyNumbersStatManager`, `MonsterDefinitionsGET`, `PixelHelperActor`, `PlayerStuff`, `TimeAway`  

**Follows on to:** [ChoppinMultiOre](SkillStats.md#choppinmultiore), [ChoppinOreValue](SkillStats.md#choppinorevalue), [Choppin](AFKgainrates.md#choppin), [Choppin](HourlyKillRate.md#choppin)

**Engine residue:** `engine-behavior`, `uncounted-loop`

### COOKING

```python
i.AFKrewMapz = s
s = []
i = s
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
save.TimeAway.Player < 10000 and save.TimeAway.Player = save.TimeAway.GlobalTime
save.TimeAway.GlobalTime - save.TimeAway.Player > 200000000 and save.TimeAway.Player = save.TimeAway.GlobalTime
save.TimeAway.GlobalTime - save.TimeAway.Player > 120
    and (
        AFKcode(
            "AnvilPA",
            save.TimeAway.GlobalTime
            - save.TimeAway.Player
        ),
        save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0
        and save.PlayerStuff[0] = min(save.PlayerStuff[0]
          + SkillStats("WorshipSpeed")
          * ((save.TimeAway.GlobalTime - save.TimeAway.Player)
          / 3600), SkillStats("WorshipChargeMax"))
    )
if save.TimeAway.GlobalTime - save.TimeAway.Player > 120:
    i = cache.DNSM.AFKrewMapz
    s = round(
        save.TimeAway.GlobalTime
        - save.TimeAway.Player
    )
    i.Time = s
    if prayersReal(2, 1) > 2:
        i = cache.DNSM.AFKrewMapz
        i.Time = min(cache.DNSM.AFKrewMapz.Time, 36000)
    e = cache.DNSM.AFKrewMapz.Time / 3600
        * AFKgainrates("Cooking")
    t = e
        * save.MonsterDefinitionsGET[save.AFKtarget].ExpGiven
    i = save.MonsterDefinitionsGET
    if t * ExpMulti(i[save.AFKtarget].ExpType) < 2000000000:
        i = cache.DNSM.AFKrewMapz
        o = (
            cache.DNSM.AFKrewMapz.Time / 3600
            * AFKgainrates("Cooking")
        )
            * save.MonsterDefinitionsGET[save.AFKtarget].ExpGiven
        s = floor(
            o
            * ExpMulti(save.MonsterDefinitionsGET[save.AFKtarget].ExpType)
        )
    else:
        i = cache.DNSM.AFKrewMapz
        o = (
            cache.DNSM.AFKrewMapz.Time / 3600
            * AFKgainrates("Cooking")
        )
            * save.MonsterDefinitionsGET[save.AFKtarget].ExpGiven
        s = o
            * ExpMulti(save.MonsterDefinitionsGET[save.AFKtarget].ExpType)
    i.Cooking_Exp = s
    cache.DNSM.AFKrewDL1 = []
    for t in range(floor(1 + (1000 + randomInt(0, 100)) / (100 - cache.DNSM.BoxRewards["19c"] + 1000))):
        cache.DNSM.AFKrewDL1.push([])
        cache.DNSM.AFKrewDL1[t].push("Ladle")
        cache.DNSM.AFKrewDL1[t].push(SkillStats("CookingBaseLadlePerDay")
          * AFKgainrates("Cooking") * (cache.DNSM.AFKrewMapz.Time / 86400))
        if cache.DNSM.AFKrewDL1[t][1] < 1
            and randomFloat() < cache.DNSM.AFKrewDL1[t][1]:
            cache.DNSM.AFKrewDL1[t][1] = 1
        if cache.DNSM.AFKrewDL1[t][1] > 0.5
            and randomFloat() < cache.DNSM.BoxRewards["19c"] / 100:
            cache.DNSM.AFKrewDL1[t][1] = 2 * cache.DNSM.AFKrewDL1[t][1]
        cache.DNSM.AFKrewDL1[t][1] = floor(cache.DNSM.AFKrewDL1[t][1])
    e = 0
    i = cache.DNSM.AFKrewDL1
    while e < len(i):
        t = i[e]
        e += 1
        cache.DNSM.AFKrewMapz[str(t[0])] = t[1]
    cache.DNSM.AFKrewMapz["%_Chance_for_a_Card"] = 777
```

**Uses:** `AFKcode`, `AFKgainrates`, `ExpMulti`, `SkillStats`, `prayersReal`, `push`  
**Reads:** `AFKtarget`, `DNSM`, `DummyNumbersStatManager`, `MonsterDefinitionsGET`, `PixelHelperActor`, `PlayerStuff`, `TimeAway`  

**Follows on to:** [Cooking](AFKgainrates.md#cooking)

**Engine residue:** `engine-behavior`, `uncounted-loop`

### DIVINITY

```python
i.AFKrewMapz = s
s = []
i = s
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
save.TimeAway.Player < 10000 and save.TimeAway.Player = save.TimeAway.GlobalTime
save.TimeAway.GlobalTime - save.TimeAway.Player > 200000000 and save.TimeAway.Player = save.TimeAway.GlobalTime
save.TimeAway.GlobalTime - save.TimeAway.Player > 120
    and (
        AFKcode(
            "AnvilPA",
            save.TimeAway.GlobalTime
            - save.TimeAway.Player
        ),
        save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0
        and save.PlayerStuff[0] = min(save.PlayerStuff[0]
          + SkillStats("WorshipSpeed")
          * ((save.TimeAway.GlobalTime - save.TimeAway.Player)
          / 3600), SkillStats("WorshipChargeMax"))
    )
if save.TimeAway.GlobalTime - save.TimeAway.Player > 120:
    i = cache.DNSM.AFKrewMapz
    i.Time = round(
        save.TimeAway.GlobalTime
        - save.TimeAway.Player
    )
    if prayersReal(2, 1) > 2:
        i = cache.DNSM.AFKrewMapz
        i.Time = min(cache.DNSM.AFKrewMapz.Time, 36000)
    i = cache.DNSM.AFKrewMapz
    i.Divinity_PTS = cache.DNSM.AFKrewMapz.Time / 3600
        * AFKgainrates("Divinity")
        * Divinity(
            "DivPTSPerHr",
            save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0
        )
    i = cache.DNSM.AFKrewMapz
    i.Divinity_Exp = cache.DNSM.AFKrewMapz.Time / 3600
        * AFKgainrates("Divinity")
        * Divinity(
            "DivPerHr_EXP",
            save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0
        )
```

**Uses:** `AFKcode`, `AFKgainrates`, `Divinity`, `SkillStats`, `indexOf`, `prayersReal`  
**Reads:** `DummyNumbersStatManager`, `GetPlayersUsernames`, `PixelHelperActor`, `PlayerStuff`, `TimeAway`, `UserInfo`  

**Follows on to:** [Divinity](AFKgainrates.md#divinity)

**Engine residue:** `engine-behavior`, `index-search`

### FIGHTING

```python
i.AFKrewMapz = s
s = []
i = s
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
save.TimeAway.Player < 10000 and save.TimeAway.Player = save.TimeAway.GlobalTime
save.TimeAway.GlobalTime - save.TimeAway.Player > 200000000 and save.TimeAway.Player = save.TimeAway.GlobalTime
save.TimeAway.GlobalTime - save.TimeAway.Player > 120
    and (
        AFKcode(
            "AnvilPA",
            save.TimeAway.GlobalTime
            - save.TimeAway.Player
        ),
        save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0
        and save.PlayerStuff[0] = min(save.PlayerStuff[0]
          + SkillStats("WorshipSpeed")
          * ((save.TimeAway.GlobalTime - save.TimeAway.Player)
          / 3600), SkillStats("WorshipChargeMax"))
    )
if save.TimeAway.GlobalTime - save.TimeAway.Player > 120:
    i = cache.DNSM.AFKrewMapz
    i.Time = round(
        save.TimeAway.GlobalTime
        - save.TimeAway.Player
    )
    if prayersReal(2, 1) > 2:
        i = cache.DNSM.AFKrewMapz
        i.Time = min(cache.DNSM.AFKrewMapz.Time, 36000)
    i = cache.DNSM
    s = AFKfoodsTimeRedux(
        "Fighting",
        cache.DNSM.AFKrewMapz.Time
    )
    i.FoodUseCoeffzz = s
    if (save.CharacterClass == 4 or save.CharacterClass == 5)
        and GetBuffBonuses(45, 1) > 0:
        cache.DNSM.AFKrewMapz.Kills = 0
    else:
        if cache.DNSM.FoodUseCoeffzz * AFKgainrates("Fighting") * ArbitraryCode("KillPerKill") < 2000000000:
            i = cache.DNSM.AFKrewMapz
            s = floor(
                cache.DNSM.FoodUseCoeffzz
                * AFKgainrates("Fighting")
                * ArbitraryCode("KillPerKill")
            )
        else:
            i = cache.DNSM.AFKrewMapz
            s = cache.DNSM.FoodUseCoeffzz
                * AFKgainrates("Fighting")
                * ArbitraryCode("KillPerKill")
        i.Kills = s
    e = cache.DNSM.FoodUseCoeffzz
        * AFKgainrates("Fighting")
    i = save.MonsterDefinitionsGET
    t = i[save.AFKtarget].ExpGiven
    i = save.MonsterDefinitionsGET
    r = save.AFKtarget
    if e * t * ExpMulti(i[r].ExpType) < 2000000000:
        i = cache.DNSM.AFKrewMapz
        s = cache.DNSM.FoodUseCoeffzz
            * AFKgainrates("Fighting")
        o = save.MonsterDefinitionsGET[save.AFKtarget].ExpGiven
        r = save.AFKtarget
        r = floor(
            s * o
            * ExpMulti(save.MonsterDefinitionsGET[r].ExpType)
        )
    else:
        i = cache.DNSM.AFKrewMapz
        s = cache.DNSM.FoodUseCoeffzz
            * AFKgainrates("Fighting")
        o = save.MonsterDefinitionsGET[save.AFKtarget].ExpGiven
        r = save.AFKtarget
        r = s * o
            * ExpMulti(save.MonsterDefinitionsGET[r].ExpType)
    i.Main_Exp = r
    i = cache.DNSM
    i.AFKrewDL1 = GenerateMonsterDrops(
        floor(
            cache.DNSM.FoodUseCoeffzz
            * AFKgainrates("Fighting")
        ),
        save.AFKtarget
    )
    e = 0
    i = cache.DNSM.AFKrewDL1
    while e < len(i):
        t = i[e]
        e += 1
        cache.DNSM.AFKrewMapz[str(t[0])] = t[1]
    if save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0:
        GlobalTime_value = save.TimeAway.GlobalTime - save.TimeAway.Player > 3599
        if save.CharacterClass == 14
            and save.OptionsListAccount[367] == 1
            and GlobalTime_value:
            i = cache.DNSM.AFKrewMapz
            i.Quest97 = floor(
                (
                    save.TimeAway.GlobalTime
                    - save.TimeAway.Player
                ) / 3600
                + max(
                    0,
                    Summoning2("MeritocBonusz", 19, 0) / 100
                    * min(
                        48,
                        (
                            save.TimeAway.GlobalTime
                            - save.TimeAway.Player
                        ) / 3600
                    )
                )
            )
        if save.CharacterClass == 29
            and save.OptionsListAccount[401] == 1
            and GlobalTime_value:
            i = cache.DNSM.AFKrewMapz
            i.Quest96 = floor(
                (
                    save.TimeAway.GlobalTime
                    - save.TimeAway.Player
                ) / 3600
                + max(
                    0,
                    Summoning2("MeritocBonusz", 19, 0) / 100
                    * min(
                        48,
                        (
                            save.TimeAway.GlobalTime
                            - save.TimeAway.Player
                        ) / 3600
                    )
                )
            )
        if save.CharacterClass == 40
            and save.OptionsListAccount[452] == 1
            and GlobalTime_value:
            i = cache.DNSM.AFKrewMapz
            i.Quest101 = floor(
                (
                    save.TimeAway.GlobalTime
                    - save.TimeAway.Player
                ) / 3600
                + max(
                    0,
                    Summoning2("MeritocBonusz", 19, 0) / 100
                    * min(
                        48,
                        (
                            save.TimeAway.GlobalTime
                            - save.TimeAway.Player
                        ) / 3600
                    )
                )
            )
    cache.DNSM["%_Chance_for_a_Card"] = 777
```

**Uses:** `AFKcode`, `AFKfoodsTimeRedux`, `AFKgainrates`, `ArbitraryCode`, `ExpMulti`, `GenerateMonsterDrops`, `GetBuffBonuses`, `SkillStats`, `Summoning2`, `prayersReal`  
**Reads:** `AFKtarget`, `CharacterClass`, `DNSM`, `DummyNumbersStatManager`, `MonsterDefinitionsGET`, `OptionsListAccount`, `PixelHelperActor`, `PlayerStuff`, `TimeAway`  

**Follows on to:** [Fighting](AFKgainrates.md#fighting), [KillPerKill](ArbitraryCode.md#killperkill)

**Engine residue:** `engine-behavior`, `uncounted-loop`

### FISHING

```python
i.AFKrewMapz = s
s = []
i = s
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
save.TimeAway.Player < 10000 and save.TimeAway.Player = save.TimeAway.GlobalTime
save.TimeAway.GlobalTime - save.TimeAway.Player > 200000000 and save.TimeAway.Player = save.TimeAway.GlobalTime
save.TimeAway.GlobalTime - save.TimeAway.Player > 120
    and (
        AFKcode(
            "AnvilPA",
            save.TimeAway.GlobalTime
            - save.TimeAway.Player
        ),
        save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0
        and save.PlayerStuff[0] = min(save.PlayerStuff[0]
          + SkillStats("WorshipSpeed")
          * ((save.TimeAway.GlobalTime - save.TimeAway.Player)
          / 3600), SkillStats("WorshipChargeMax"))
    )
if save.TimeAway.GlobalTime - save.TimeAway.Player > 120:
    i = cache.DNSM.AFKrewMapz
    i.Time = round(
        save.TimeAway.GlobalTime
        - save.TimeAway.Player
    )
    if prayersReal(2, 1) > 2:
        i = cache.DNSM.AFKrewMapz
        i.Time = min(cache.DNSM.AFKrewMapz.Time, 36000)
    i = cache.DNSM
    s = AFKfoodsTimeRedux(
        "Fishing",
        cache.DNSM.AFKrewMapz.Time
    )
    i.FoodUseCoeffzz = s
    for t in range(4):
        i = cache.DNSM
        s = floor(
            cache.DNSM.AFKrewMapz.Time / 3600
            * HourlyKillRate("Fishing")
            * AFKgainrates("Fishing")
            * (1 + SkillStats("FishingMultiOre") / 100)
            * SkillStats("FishingOreValue")
            * (FishingToolkit("Pct" + round(t + 1)) / 100)
        )
        i.AFKrewDN1 = s
        if cache.DNSM.AFKrewDN1 > 0:
            temp = cache.DNSM.AFKrewMapz
            o = CustomMaps.FishPools
            u = str(o[save.AFKtarget][0][t])
            temp[u] = cache.DNSM.AFKrewDN1
            i = cache.DNSM
            r = cache.DNSM.AFKrewDN1
            s = CustomMaps.FishPools
            s = DropOdds(
                r,
                s[save.AFKtarget][5][t]
            )
            i.AFKrewDN2 = s
            if cache.DNSM.AFKrewDN2 >= 1:
                i = cache.DNSM.AFKrewMapz
                s = CustomMaps.FishPools
                t = str(s[save.AFKtarget][4][t])
                i[t] = max(floor(pow(cache.DNSM.AFKrewDN2, 0.7)), 1)
    cache.DNSM.AFKrewMapz.Fishing_Exp = 0
    for t in range(4):
        if FishingToolkit("Pct" + round(t + 1)) > 0:
            i = cache.DNSM.AFKrewMapz
            s = cache.DNSM.AFKrewMapz.Fishing_Exp
            o = cache.DNSM.AFKrewMapz.Time / 3600
                * HourlyKillRate("Fishing")
                * AFKgainrates("Fishing")
            temp = CustomMaps.FishPools
            r = save.AFKtarget
            r = o * temp[r][1][t] * (FishingToolkit("Pct" + round(t + 1)) / 100)
            o = save.MonsterDefinitionsGET
            s += r
                * ExpMulti(o[save.AFKtarget].ExpType)
            i.Fishing_Exp = s
    if cache.DNSM.AFKrewMapz.Fishing_Exp < 2000000000:
        i = cache.DNSM.AFKrewMapz
        i.Fishing_Exp = floor(cache.DNSM.AFKrewMapz.Fishing_Exp)
    i = cache.DNSM
    i.AFKrewDL1 = GenerateMonsterDrops(
        floor(
            cache.DNSM.AFKrewMapz.Time / 3600
            * HourlyKillRate("Fishing")
            * AFKgainrates("Fishing")
        ),
        save.AFKtarget
    )
    e = 0
    i = cache.DNSM.AFKrewDL1
    while e < len(i):
        t = i[e]
        e += 1
        cache.DNSM.AFKrewMapz[str(t[0])] = t[1]
    cache.DNSM.AFKrewMapz["%_Chance_for_a_Card"] = 777
```

**Uses:** `AFKcode`, `AFKfoodsTimeRedux`, `AFKgainrates`, `DropOdds`, `ExpMulti`, `FishingToolkit`, `GenerateMonsterDrops`, `HourlyKillRate`, `SkillStats`, `prayersReal`  
**Reads:** `AFKtarget`, `CustomMaps`, `DNSM`, `DummyNumbersStatManager`, `MonsterDefinitionsGET`, `PixelHelperActor`, `PlayerStuff`, `TimeAway`  

**Follows on to:** [FishingMultiOre](SkillStats.md#fishingmultiore), [FishingOreValue](SkillStats.md#fishingorevalue), [Fishing](AFKgainrates.md#fishing), [Fishing](HourlyKillRate.md#fishing)

**Engine residue:** `engine-behavior`, `uncounted-loop`

### LABORATORY

```python
i.AFKrewMapz = s
s = []
i = s
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
save.TimeAway.Player < 10000 and save.TimeAway.Player = save.TimeAway.GlobalTime
save.TimeAway.GlobalTime - save.TimeAway.Player > 200000000 and save.TimeAway.Player = save.TimeAway.GlobalTime
save.TimeAway.GlobalTime - save.TimeAway.Player > 120
    and (
        AFKcode(
            "AnvilPA",
            save.TimeAway.GlobalTime
            - save.TimeAway.Player
        ),
        save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0
        and save.PlayerStuff[0] = min(save.PlayerStuff[0]
          + SkillStats("WorshipSpeed")
          * ((save.TimeAway.GlobalTime - save.TimeAway.Player)
          / 3600), SkillStats("WorshipChargeMax"))
    )
if save.TimeAway.GlobalTime - save.TimeAway.Player > 120:
    i = cache.DNSM.AFKrewMapz
    i.Time = round(
        save.TimeAway.GlobalTime
        - save.TimeAway.Player
    )
    if prayersReal(2, 1) > 2:
        i = cache.DNSM.AFKrewMapz
        i.Time = min(cache.DNSM.AFKrewMapz.Time, 36000)
    i = cache.DNSM.AFKrewMapz
    s = cache.DNSM.AFKrewMapz.Time / 3600
        * AFKgainrates("Laboratory")
    i.Laboratory_Exp = (
        s
        * save.MonsterDefinitionsGET[save.AFKtarget].ExpGiven
    )
        * ExpMulti(save.MonsterDefinitionsGET[save.AFKtarget].ExpType)
    if Divinity("Bonus_MAJOR", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 5) == 1:
        i = cache.DNSM.AFKrewMapz
        i.Divinity_PTS = cache.DNSM.AFKrewMapz.Time / 3600
            * AFKgainrates("Divinity")
            * Divinity(
                "DivPTSPerHr",
                save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0
            )
        i = cache.DNSM.AFKrewMapz
        i.Divinity_Exp = cache.DNSM.AFKrewMapz.Time / 3600
            * AFKgainrates("Divinity")
            * Divinity(
                "DivPerHr_EXP",
                save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0
            )
```

**Uses:** `AFKcode`, `AFKgainrates`, `Divinity`, `ExpMulti`, `SkillStats`, `indexOf`, `prayersReal`  
**Reads:** `AFKtarget`, `DummyNumbersStatManager`, `GetPlayersUsernames`, `MonsterDefinitionsGET`, `PixelHelperActor`, `PlayerStuff`, `TimeAway`, `UserInfo`  

**Follows on to:** [Divinity](AFKgainrates.md#divinity), [Laboratory](AFKgainrates.md#laboratory)

**Engine residue:** `engine-behavior`, `index-search`

### MINING

```python
i.AFKrewMapz = s
s = []
i = s
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
save.TimeAway.Player < 10000 and save.TimeAway.Player = save.TimeAway.GlobalTime
save.TimeAway.GlobalTime - save.TimeAway.Player > 200000000 and save.TimeAway.Player = save.TimeAway.GlobalTime
save.TimeAway.GlobalTime - save.TimeAway.Player > 120
    and (
        AFKcode(
            "AnvilPA",
            save.TimeAway.GlobalTime
            - save.TimeAway.Player
        ),
        save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0
        and save.PlayerStuff[0] = min(save.PlayerStuff[0]
          + SkillStats("WorshipSpeed")
          * ((save.TimeAway.GlobalTime - save.TimeAway.Player)
          / 3600), SkillStats("WorshipChargeMax"))
    )
if save.TimeAway.GlobalTime - save.TimeAway.Player > 120:
    i = cache.DNSM.AFKrewMapz
    i.Time = round(
        save.TimeAway.GlobalTime
        - save.TimeAway.Player
    )
    if prayersReal(2, 1) > 2:
        i = cache.DNSM.AFKrewMapz
        i.Time = min(cache.DNSM.AFKrewMapz.Time, 36000)
    i = cache.DNSM
    i.FoodUseCoeffzz = AFKfoodsTimeRedux(
        "Mining",
        cache.DNSM.AFKrewMapz.Time
    )
    i = cache.DNSM.AFKrewMapz
    s = floor(
        cache.DNSM.AFKrewMapz.Time / 3600
        * floor(
            HourlyKillRate("Mining")
            * AFKgainrates("Mining")
            * (1 + SkillStats("MiningMultiOre") / 100)
            * SkillStats("MiningOreValue")
        )
    )
    i[save.AFKtarget] = s
    e = cache.DNSM.AFKrewMapz.Time / 3600
        * HourlyKillRate("Mining")
        * AFKgainrates("Mining")
    t = e
        * save.MonsterDefinitionsGET[save.AFKtarget].ExpGiven
    i = save.MonsterDefinitionsGET
    if t * ExpMulti(i[save.AFKtarget].ExpType) < 2000000000:
        i = cache.DNSM.AFKrewMapz
        o = (
            cache.DNSM.AFKrewMapz.Time / 3600
            * HourlyKillRate("Mining")
            * AFKgainrates("Mining")
        )
            * save.MonsterDefinitionsGET[save.AFKtarget].ExpGiven
        s = floor(
            o
            * ExpMulti(save.MonsterDefinitionsGET[save.AFKtarget].ExpType)
        )
    else:
        i = cache.DNSM.AFKrewMapz
        o = (
            cache.DNSM.AFKrewMapz.Time / 3600
            * HourlyKillRate("Mining")
            * AFKgainrates("Mining")
        )
            * save.MonsterDefinitionsGET[save.AFKtarget].ExpGiven
        s = o
            * ExpMulti(save.MonsterDefinitionsGET[save.AFKtarget].ExpType)
    i.Mining_Exp = s
    i = cache.DNSM
    i.AFKrewDL1 = GenerateMonsterDrops(
        floor(
            cache.DNSM.AFKrewMapz.Time / 3600
            * HourlyKillRate("Mining")
            * AFKgainrates("Mining")
        ),
        save.AFKtarget
    )
    e = 0
    i = cache.DNSM.AFKrewDL1
    while e < len(i):
        t = i[e]
        e += 1
        cache.DNSM.AFKrewMapz[str(t[0])] = t[1]
    cache.DNSM.AFKrewMapz["%_Chance_for_a_Card"] = 777
```

**Uses:** `AFKcode`, `AFKfoodsTimeRedux`, `AFKgainrates`, `ExpMulti`, `GenerateMonsterDrops`, `HourlyKillRate`, `SkillStats`, `prayersReal`  
**Reads:** `AFKtarget`, `DNSM`, `DummyNumbersStatManager`, `MonsterDefinitionsGET`, `PixelHelperActor`, `PlayerStuff`, `TimeAway`  

**Follows on to:** [MiningMultiOre](SkillStats.md#miningmultiore), [MiningOreValue](SkillStats.md#miningorevalue), [Mining](AFKgainrates.md#mining), [Mining](HourlyKillRate.md#mining)

**Engine residue:** `engine-behavior`, `uncounted-loop`

### Nothing

```python
i.AFKrewMapz = s
s = []
i = s
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
save.TimeAway.Player < 10000 and save.TimeAway.Player = save.TimeAway.GlobalTime
save.TimeAway.GlobalTime - save.TimeAway.Player > 200000000 and save.TimeAway.Player = save.TimeAway.GlobalTime
GlobalTime_value = (
    save.TimeAway.GlobalTime
    - save.TimeAway.Player
) / 3600
save.TimeAway.GlobalTime - save.TimeAway.Player > 120
    and (
        AFKcode(
            "AnvilPA",
            save.TimeAway.GlobalTime
            - save.TimeAway.Player
        ),
        save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0
        and save.PlayerStuff[0] = min(save.PlayerStuff[0]
          + SkillStats("WorshipSpeed")
          * GlobalTime_value, SkillStats("WorshipChargeMax"))
    )
if (save.CurrentMap == 72 or save.OptionsListAccount[184] > 0.5)
    and save.TimeAway.GlobalTime - save.TimeAway.Player > 3599:
    i = cache.DNSM.AFKrewMapz
    i.Time = round(
        save.TimeAway.GlobalTime
        - save.TimeAway.Player
    )
    i = cache.DNSM.AFKrewMapz
    i.Nothing_Hrs = floor(GlobalTime_value)
    if randomFloat() < floor(GlobalTime_value) / 100000:
        cache.DNSM.AFKrewMapz.Trophy18 = 1
```

**Uses:** `AFKcode`, `SkillStats`  
**Reads:** `CurrentMap`, `DummyNumbersStatManager`, `OptionsListAccount`, `PixelHelperActor`, `PlayerStuff`, `TimeAway`  

**Engine residue:** `engine-behavior`

### Paying_Respect

```python
i.AFKrewMapz = s
s = []
i = s
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
save.TimeAway.Player < 10000 and save.TimeAway.Player = save.TimeAway.GlobalTime
save.TimeAway.GlobalTime - save.TimeAway.Player > 200000000 and save.TimeAway.Player = save.TimeAway.GlobalTime
save.TimeAway.GlobalTime - save.TimeAway.Player > 120
    and (
        AFKcode(
            "AnvilPA",
            save.TimeAway.GlobalTime
            - save.TimeAway.Player
        ),
        save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0
        and save.PlayerStuff[0] = min(save.PlayerStuff[0]
          + SkillStats("WorshipSpeed")
          * ((save.TimeAway.GlobalTime - save.TimeAway.Player)
          / 3600), SkillStats("WorshipChargeMax"))
    )
if save.TimeAway.GlobalTime - save.TimeAway.Player > 3599:
    i = cache.DNSM.AFKrewMapz
    i.Time = round(
        save.TimeAway.GlobalTime
        - save.TimeAway.Player
    )
    i = cache.DNSM.AFKrewMapz
    i.Monument_Hrs = floor(
        (
            save.TimeAway.GlobalTime
            - save.TimeAway.Player
        ) / 3600
        * (1 + Holes("MonumentHRbonusPCT", 0, 0) / 100)
        * Holes("MonumentHRbonusMULTI", 0, 0)
    )
```

**Uses:** `AFKcode`, `Holes`, `SkillStats`  
**Reads:** `DummyNumbersStatManager`, `PixelHelperActor`, `PlayerStuff`, `TimeAway`  

**Engine residue:** `engine-behavior`
