# RandomEvent

10 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BossKilledNice](#bosskillednice)
- [BottleIslandBonus](#bottleislandbonus)
- [EventType](#eventtype)
- [FractalIslandBonus](#fractalislandbonus)
- [KillReqForPTYspawn](#killreqforptyspawn)
- [KillroyBonuses](#killroybonuses)
- [MapOfEvent](#mapofevent)
- [PlayerSwapBG](#playerswapbg)
- [PtySizeHPBonus](#ptysizehpbonus)
- [PtySizeLootBonus](#ptysizelootbonus)

---

### BossKilledNice

**Inputs:** `t`, `i`

```
if "zFishingD" != getCurrentSceneName():
    save.OptionsListAccount[137] = 1
cache.DNSM.RandomEventqDNz = 1
if randomFloat() < RandomEvent(
    "PtySizeLootBonus",
    n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[75], 0
) - 1:
    cache.DNSM.RandomEventqDNz = 2
e = 0
for (e < floor(cache.DNSM.RandomEventqDNz)):
    e++
    if n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[72] >= 0 and n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[72] <= 4:
        for l in range(len(CustomLists.RANDOlist[round(82
          + n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[72])])):
            if randomInt(
                1,
                round(CustomMaps.RandoMap[str(CustomLists.RANDOlist[round(82
                  + n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[72])][l])])
            ) == 1:
                DropSomething(
                    str(CustomLists.RANDOlist[round(82
                      + n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[72])][l]), 1, 0, 6
                      * l, 6, 0, 0, i, t
                )
        r = []
        _ = r
        cache.DNSM.RandomEventqDL = r
        cache.DNSM.RandomEventqDL2 = []
        if randomFloat() < 0.12:
            if randomInt(1, 2) == 1:
                cache.DNSM.RandomEventqDL.push("Pearl4")
            else:
                cache.DNSM.RandomEventqDL.push("Pearl5")
            cache.DNSM.RandomEventqDL2.push(1)
        if randomFloat() < 0.3:
            cache.DNSM.RandomEventqDL.push("ExpBalloon" + randomInt(1, 2))
            cache.DNSM.RandomEventqDL2.push(1)
        if randomFloat() < 0.4:
            cache.DNSM.RandomEventqDL.push("GemP16")
            cache.DNSM.RandomEventqDL2.push(randomInt(1, 3))
        if randomFloat() < 0.4:
            cache.DNSM.RandomEventqDL.push("Gfoodcoupon")
            cache.DNSM.RandomEventqDL2.push(randomInt(1, 3))
        if randomFloat() < 0.2:
            cache.DNSM.RandomEventqDL.push(
                "EquipmentStatues"
                + randomInt(1, floor(min(18, round(6 * ceil(save.CurrentMap / 50)))))
            )
            cache.DNSM.RandomEventqDL2.push(5 * randomInt(1, 4))
        if randomFloat() < 0.4:
            cache.DNSM.RandomEventqDL.push("Gfoodcoupon")
            cache.DNSM.RandomEventqDL2.push(randomInt(1, 3))
        if randomFloat() < 0.2:
            cache.DNSM.RandomEventqDL.push(
                "EquipmentStatues"
                + randomInt(1, floor(min(18, round(6 * ceil(save.CurrentMap / 50)))))
            )
            cache.DNSM.RandomEventqDL2.push(5 * randomInt(1, 4))
        if floor(save.CurrentMap / 50) == 1 and randomFloat() < 0.5:
            cache.DNSM.RandomEventqDL.push("DesertA1b")
            cache.DNSM.RandomEventqDL2.push(randomInt(1, 3))
        if floor(save.CurrentMap / 50) == 2 and randomFloat() < 0.5:
            if randomFloat() < 0.33:
                cache.DNSM.RandomEventqDL.push("SnowA2a")
            elif randomFloat() < 0.33:
                cache.DNSM.RandomEventqDL.push("SnowB2a")
            else:
                cache.DNSM.RandomEventqDL.push("SnowC4a")
            cache.DNSM.RandomEventqDL2.push(randomInt(1, 3))
        for _ in range(len(cache.DNSM.RandomEventqDL)):
            DropSomething(
                str(cache.DNSM.RandomEventqDL[_]),
                cache.DNSM.RandomEventqDL2[_], 0, _,
                len(cache.DNSM.RandomEventqDL), 0, 0, i, t
            )
        if (GetBribeBonus("27" = Random Garbage) == 1):
            s = 0
            for (s < randomInt(1, 4)):
                s++
                DropSomething("Island0", 1, 0, randomInt(1, 8), 10, 0, 0, i, t)
        if save.Dream[11] > 0:
            save.OptionsListAccount[193] += 1
```

**Uses:** `DropSomething`, `GetBribeBonus`, `RandomEvent`, `__cast`, `getBehavior`, `push`  
**Reads:** `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `Dream`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`, `post-increment`, `uncounted-loop`

### BottleIslandBonus

```
if save.BundlesReceived.bun_p == 1 then GetBribeBonus("31" = Bottle Service)
  + (10 * save.OptionsListAccount[164]
  + 10 * (max(0, min(1, save.QuestComplete.Omar_Da_Ogar1))
  + (max(0, min(1, save.QuestComplete.Omar_Da_Ogar2))
  + (max(0, min(1, save.QuestComplete.Omar_Da_Ogar3)) + (max(0, min(1, save.QuestComplete.Omar_Da_Ogar4)) + (max(0, min(1, save.QuestComplete.Omar_Da_Ogar5)) + max(0, min(1, save.QuestComplete.Omar_Da_Ogar6)))))))
  + 30)
    else GetBribeBonus("31" = Bottle Service)
      + (10 * save.OptionsListAccount[164]
      + 10 * (max(0, min(1, save.QuestComplete.Omar_Da_Ogar1))
      + (max(0, min(1, save.QuestComplete.Omar_Da_Ogar2))
      + (max(0, min(1, save.QuestComplete.Omar_Da_Ogar3)) + (max(0, min(1, save.QuestComplete.Omar_Da_Ogar4)) + (max(0, min(1, save.QuestComplete.Omar_Da_Ogar5)) + max(0, min(1, save.QuestComplete.Omar_Da_Ogar6))))))))
```

**Uses:** `GetBribeBonus`  
**Reads:** `BundlesReceived`, `OptionsListAccount`, `QuestComplete`  

### EventType

```
FirebaseStorage.makeRandom(round(floor(save.TimeAway.GlobalTime / 3600)
  + FirebaseStorage.getServerVarLoad("RandEvntHr")))
cache.DNSM.RandomEventqDN = FirebaseStorage.getRandom()
return if cache.DNSM.RandomEventqDN < 0.045 then 0
    else if cache.DNSM.RandomEventqDN < 0.087 then 1
    else if cache.DNSM.RandomEventqDN < 0.129 then 2
    else if cache.DNSM.RandomEventqDN < 0.171 then 3
    else if cache.DNSM.RandomEventqDN < 0.213 then 4 else -1
```

**Reads:** `DNSM`, `TimeAway`  

### FractalIslandBonus

**Inputs:** `t`

```
if cache.DNSM.FracIsBn is set then cache.DNSM.FracIsBn[floor(t)] else 0
```

**Reads:** `DNSM`  

### KillReqForPTYspawn

```
round(
    (10 + save.CurrentMap / 2)
    * ceil(save.CurrentMap / 50)
)
```

**Reads:** `CurrentMap`  

### KillroyBonuses

**Inputs:** `t`

```
if t == 0 then 1 + save.OptionsListAccount[228]
    / (300 + save.OptionsListAccount[228])
    else if t == 1 then 1 + save.OptionsListAccount[229]
    / (300 + save.OptionsListAccount[229])
    * 9 else if t == 2 then 1 + save.OptionsListAccount[230]
    / (300 + save.OptionsListAccount[230])
    * 2 else if t == 3 then save.OptionsListAccount[467]
    / (200 + save.OptionsListAccount[467])
    * 10 else if t == 4 then 1 + save.OptionsListAccount[468]
    / (200 + save.OptionsListAccount[468])
    * 1.3 else if t == 5 then 1 + save.OptionsListAccount[469]
    / (150 + save.OptionsListAccount[469])
    * 0.8 else if t == 6 then save.OptionsListAccount[470]
    / (250 + save.OptionsListAccount[470])
    * 25 else if t == 7 then 1 + save.OptionsListAccount[471]
    / (200 + save.OptionsListAccount[471]) * 2 else 1
```

**Reads:** `OptionsListAccount`  

### MapOfEvent

**Inputs:** `t`

```
r = []
s = r
cache.DNSM.RandomEventqDL = r
r = []
s = r
cache.DNSM.RandomEventqDT = r
if t == 0 or t == 1 or t == 3 or t == 4:
    e = 0
    o = n.__cast(CustomLists.RANDOlist[68 = MapOfEvent], Array)
    for (e < len(o)):
        i = o[e]
        ++e
        cache.DNSM.RandomEventqDL.push(i)
if (t == 0 or t == 1 or t == 3):
    e = 0
    o = n.__cast(CustomLists.RANDOlist[69 = MapOfEvent], Array)
    for (e < len(o)):
        i = o[e]
        ++e
        cache.DNSM.RandomEventqDL.push(i)
if (t == 0 or t == 2):
    e = 0
    o = n.__cast(CustomLists.RANDOlist[70 = MapOfEvent], Array)
    for (e < len(o)):
        i = o[e]
        ++e
        cache.DNSM.RandomEventqDL.push(i)
return if t == -1 or len(cache.DNSM.RandomEventqDL) == 0 then 1 else (FirebaseStorage.makeRandom(round(floor(save.TimeAway.GlobalTime / 3600)
  + 1 + FirebaseStorage.getServerVarLoad("RandEvntHr")))
cache.DNSM.RandomEventqDT = cache.DNSM.RandomEventqDL[floor(min(floor(FirebaseStorage.getRandom()
  * len(cache.DNSM.RandomEventqDL)), len(cache.DNSM.RandomEventqDL)
  - 1))]
if cache.DNSM.RandomEventqDT in cache.DNSM.RandomEventqDL:
    CustomLists.MapName.indexOf(cache.DNSM.RandomEventqDT)
else:
    1)
```

**Uses:** `__cast`, `indexOf`, `push`  
**Reads:** `CustomLists`, `DNSM`, `TimeAway`  

**Engine residue:** `engine-cast`, `index-search`, `uncounted-loop`

### PlayerSwapBG

**Inputs:** `t`

```
if (t >= len(save.GetPlayersUsernames)):
    return 0
if (save.GetPlayersUsernames[floor(t)] == save.UserInfo[0]):
    cache.DNSM.RandomEventqDN = save.CurrentMap
else:
    cache.DNSM.RandomEventqDN = save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].CurrentMap
return if cache.DNSM.RandomEventqDN >= 300 then 14
    else if cache.DNSM.RandomEventqDN >= 250 then 12
    else if cache.DNSM.RandomEventqDN == 216 then 13
    else if cache.DNSM.RandomEventqDN >= 200 then 8
    else if cache.DNSM.RandomEventqDN == 166 then 10
    else if cache.DNSM.RandomEventqDN >= 150 then 7
    else if cache.DNSM.RandomEventqDN >= 100 then 6
    else if cache.DNSM.RandomEventqDN == 54 or cache.DNSM.RandomEventqDN == 55 or cache.DNSM.RandomEventqDN == 61 or cache.DNSM.RandomEventqDN == 72 then 5
    else if cache.DNSM.RandomEventqDN >= 50 then 4
    else if cache.DNSM.RandomEventqDN == 6 or cache.DNSM.RandomEventqDN == 7 or cache.DNSM.RandomEventqDN == 10 then 1
    else if cache.DNSM.RandomEventqDN == 11 or cache.DNSM.RandomEventqDN == 12 or cache.DNSM.RandomEventqDN == 32 then 11
    else if cache.DNSM.RandomEventqDN == 16 or cache.DNSM.RandomEventqDN == 19 or cache.DNSM.RandomEventqDN == 13 or cache.DNSM.RandomEventqDN == 18 or cache.DNSM.RandomEventqDN == 24 or cache.DNSM.RandomEventqDN == 37 then 2
    else if cache.DNSM.RandomEventqDN == 26 or cache.DNSM.RandomEventqDN == 27 or cache.DNSM.RandomEventqDN == 28 or cache.DNSM.RandomEventqDN == 29 then 3
    else if cache.DNSM.RandomEventqDN == 8 or cache.DNSM.RandomEventqDN == 9 or cache.DNSM.RandomEventqDN == 15 or cache.DNSM.RandomEventqDN == 38 then 9 else 0
```

**Reads:** `CurrentMap`, `DNSM`, `GetPlayersUsernames`, `PlayerDATABASE`, `UserInfo`  

### PtySizeHPBonus

**Inputs:** `t`

```
if "zFishingD" == getCurrentSceneName() then floor(100 * pow(1, 1.5))
  / 100 else floor(100 * pow(max(1, t), 1.5))
  / 100
```

### PtySizeLootBonus

**Inputs:** `t`

```
floor(
    100 * pow(max(1, t), 0.177)
    + 5 * save.OptionsListAccount[166]
    + GetBribeBonus("39" = Loot Table Tampering)
) / 100
```

**Uses:** `GetBribeBonus`  
**Reads:** `OptionsListAccount`  
