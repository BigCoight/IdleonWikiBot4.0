# RiftStuff

16 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [5starCards](#5starcards)
- [eclipseSkulls](#eclipseskulls)
- [enabledStarSigns](#enabledstarsigns)
- [gildedStampChance](#gildedstampchance)
- [HoopsRewardType](#hoopsrewardtype)
- [KillroyDMG](#killroydmg)
- [KillroyXtra](#killroyxtra)
- [KillroyXtra2](#killroyxtra2)
- [Mob](#mob)
- [mobHP](#mobhp)
- [mobRespBase](#mobrespbase)
- [riftBonus](#riftbonus)
- [RiftCompleted](#riftcompleted)
- [RiftSkillETC](#riftskilletc)
- [skillLvRanks](#skilllvranks)
- [Task](#task)

---

### 5starCards

```
if save.Rift[0] < 45 then 0 else 1
```

**Reads:** `Rift`  

### eclipseSkulls

```
if cache.DNSM.EclipseSk is not set:
    cache.DNSM.EclipseSk = 0
    for s in range(6):
        cache.DNSM["5secDN"] = s
        for _ in range(len(CustomLists.DeathNoteMobs[floor(cache.DNSM["5secDN"])])):
            i = Engine.engine
            i.gameAttributes.DummyNumber3 = CustomLists.MapAFKtarget.indexOf(CustomLists.DeathNoteMobs[floor(cache.DNSM["5secDN"])][_])
            Engine.engine.gameAttributes.DummyNumber4 = 0
            if save.DummyNumber3 >= 0:
                i = Engine.engine
                o = CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                  - save.KillsLeft2Advance[floor(save.DummyNumber3)][0]
                i.gameAttributes.DummyNumber4 = o
                r = 0
                for (r < len(o = keys(save.PlayerDATABASE))):
                    i = o[r++]
                    if save.UserInfo[0] != i:
                        _ = Engine.engine
                        _.gameAttributes.DummyNumber4 = save.DummyNumber4 + (
                            CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                            - save.PlayerDATABASE[str(i)].KillsLeft2Advance[floor(save.DummyNumber3)][0]
                        )
            if WorkbenchStuff(
                "DeathNoteRank",
                save.DummyNumber4, 0
            ) >= 15:
                cache.DNSM.EclipseSk = round(cache.DNSM.EclipseSk + 1)
return 5 * cache.DNSM.EclipseSk
```

**Uses:** `WorkbenchStuff`, `indexOf`  
**Reads:** `CustomLists`, `DNSM`, `DummyNumber3`, `DummyNumber4`, `KillsLeft2Advance`, `PlayerDATABASE`, `UserInfo`  

**Engine residue:** `index-search`, `post-increment`, `uncounted-loop`

### enabledStarSigns

```
if save.Rift[0] < 10 then 0
    else 5 + Breeding("ShinyBonusS", "Nah", 3, -1)
```

**Uses:** `Breeding`  
**Reads:** `Rift`  

### gildedStampChance

```
if save.Rift[0] < 25 then 0
    else n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[106]
      / 10000
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`, `Rift`  

**Engine residue:** `engine-behavior`, `engine-cast`

### HoopsRewardType

```
if n.__cast(save.PixelHelperActor[21].behaviors.getBehavior("ActorEvents_510"), cc)._GenINFO[99] < 40 then 0 else 6
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### KillroyDMG

```
if cache.DNSM.KilRoDmg is not set:
    cache.DNSM.KilRoDmg = 0
    for s in range(len(CustomLists.DeathNoteMobs)):
        Engine.engine.gameAttributes.DummyNumber3 = s
        for _ in range(len(CustomLists.DeathNoteMobs[floor(save.DummyNumber3)])):
            cache.DNSM.KilRoDmg += save.KRbest[str(CustomLists.DeathNoteMobs[floor(save.DummyNumber3)][_])]
    cache.DNSM.KilRoDmg = floor(pow(cache.DNSM.KilRoDmg, 0.4))
return cache.DNSM.KilRoDmg
```

**Reads:** `CustomLists`, `DNSM`, `DummyNumber3`, `KRbest`  

### KillroyXtra

```
if save.Rift[0] < 50 then 0 else 1
```

**Reads:** `Rift`  

### KillroyXtra2

```
if RiftStuff("KillroyXtra", 0) == 1 and save.OptionsListAccount[466] >= 3 then 1 else 0
```

**Uses:** `RiftStuff`  
**Reads:** `OptionsListAccount`  

### Mob

```
save.Rift[0] - 70
    * floor(save.Rift[0] / 70)
```

**Reads:** `Rift`  

### mobHP

```
5000000
    * pow(
        1.11
        + 0.02 * min(1, save.Rift[0] / 10)
        + (0.08 * min(1, max(0, save.Rift[0] - 10) / 20)
          + 0.18 * min(1, max(0, save.Rift[0] - 20) / 23)), save.Rift[0]
    )
```

**Reads:** `Rift`  

### mobRespBase

```
45
```

### riftBonus

**Inputs:** `t`

```
if save.Rift[0] >= 5 * (t + 1) then 1 else 0
```

**Reads:** `Rift`  

### RiftCompleted

```
if save.Rift[1] >= CustomLists.RiftStuff[5 = RiftCompleted][floor(RiftStuff("Task", 0))] then 1 else 0
```

**Uses:** `RiftStuff`  
**Reads:** `CustomLists`, `Rift`  

### RiftSkillETC

**Inputs:** `t`

```
cache.DNSM.skillLvRanksDN2 = 7
for s in range(18):
    if t == 1:
        cache.DNSM.skillLvRanksDN2 += 10
          * RiftStuff("RiftSkillBonus," + s, round(t + 2))
    elif t == 3:
        cache.DNSM.skillLvRanksDN2 += RiftStuff("RiftSkillBonus," + s, round(t + 2))
    elif t == 4:
        cache.DNSM.skillLvRanksDN2 += 25
          * RiftStuff("RiftSkillBonus," + s, round(t + 2))
    elif s != 0 and s != 2 and s != 3 and s != 5 and s != 6 and s != 8 and s != 8:
        cache.DNSM.skillLvRanksDN2 += 5 * RiftStuff("RiftSkillBonus," + s, round(t + 2))
return cache.DNSM.skillLvRanksDN2
```

**Uses:** `RiftStuff`  
**Reads:** `DNSM`  

### skillLvRanks

```
o = []
i = o
cache.DNSM.skillLvTotals = o
o = []
i = o
cache.DNSM.skillLvRanks = o
for s in range(24):
    cache.DNSM.skillLvRanksDN = 0
    cache.DNSM.skillLvRanksDN2 = s
    for _ in range(len(save.GetPlayersUsernames)):
        cache.DNSM.skillLvRanksDN += save.PlayerDATABASE[str(save.GetPlayersUsernames[_])].Lv0[floor(cache.DNSM.skillLvRanksDN2
          + 1)]
    cache.DNSM.skillLvTotals.push(cache.DNSM.skillLvRanksDN)
    if cache.DNSM.skillLvRanksDN < 150:
        cache.DNSM.skillLvRanksDN2 = 0
    elif cache.DNSM.skillLvRanksDN < 200:
        cache.DNSM.skillLvRanksDN2 = 1
    elif cache.DNSM.skillLvRanksDN < 300:
        cache.DNSM.skillLvRanksDN2 = 2
    elif cache.DNSM.skillLvRanksDN < 400:
        cache.DNSM.skillLvRanksDN2 = 3
    elif cache.DNSM.skillLvRanksDN < 500:
        cache.DNSM.skillLvRanksDN2 = 4
    elif cache.DNSM.skillLvRanksDN < 750:
        cache.DNSM.skillLvRanksDN2 = 5
    elif cache.DNSM.skillLvRanksDN < 1000:
        cache.DNSM.skillLvRanksDN2 = 6
    else:
        cache.DNSM.skillLvRanksDN2 = 7
    cache.DNSM.skillLvRanks.push(cache.DNSM.skillLvRanksDN2)
return 0
```

**Uses:** `push`  
**Reads:** `DNSM`, `GetPlayersUsernames`, `PlayerDATABASE`  

### Task

```
CustomLists.RiftStuff[4 = Task][floor(save.Rift[0] - 100 * floor(save.Rift[0] / 100))]
```

**Reads:** `CustomLists`, `Rift`  
