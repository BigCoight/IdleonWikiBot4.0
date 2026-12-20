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

**Inputs:** `i`, `s`

```python
if "zFishingD" != getCurrentSceneName():
    save.OptionsListAccount[137] = 1
cache.DNSM.RandomEventqDNz = 1
if randomFloat() < RandomEvent("PtySizeLootBonus", save.PixelHelperActor[8].ActorEvents_481._GenINFO[75], 0) - 1:
    cache.DNSM.RandomEventqDNz = 2
e = 0
while e < floor(cache.DNSM.RandomEventqDNz):
    e += 1
    if save.PixelHelperActor[8].ActorEvents_481._GenINFO[72] >= 0
        and save.PixelHelperActor[8].ActorEvents_481._GenINFO[72] <= 4:
        for index in range(len(CustomLists.RANDOlist[round(82 + save.PixelHelperActor[8].ActorEvents_481._GenINFO[72])])):
            r = CustomMaps.RandoMap
            if randomInt(1, round(r[str(CustomLists.RANDOlist[round(82 + save.PixelHelperActor[8].ActorEvents_481._GenINFO[72])][index])])) == 1:
                DropSomething(
                    str(CustomLists.RANDOlist[round(82
                      + save.PixelHelperActor[8].ActorEvents_481._GenINFO[72])][index]), 1, 0, 6
                      * index, 6, 0, 0, s, i
                )
        temp = []
        o = cache.DNSM
        cache.DNSM.RandomEventqDL = temp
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
        for o in range(len(cache.DNSM.RandomEventqDL)):
            DropSomething(
                str(cache.DNSM.RandomEventqDL[o]),
                cache.DNSM.RandomEventqDL2[o], 0, o,
                len(cache.DNSM.RandomEventqDL), 0, 0, s, i
            )
        if GetBribeBonus("27" = Random Garbage) == 1:
            r = 0
            while r < randomInt(1, 4):
                r += 1
                DropSomething("Island0", 1, 0, randomInt(1, 8), 10, 0, 0, s, i)
        if save.Dream[11] > 0:
            save.OptionsListAccount[193 = Bosses killed for Food Lust] += 1
```

**Uses:** `DropSomething`, `GetBribeBonus`, `RandomEvent`, `push`  
**Reads:** `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `Dream`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `uncounted-loop`

### BottleIslandBonus

```python
if save.BundlesReceived.bun_p == 1
    then GetBribeBonus("31" = Bottle Service)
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

```python
FirebaseStorage.makeRandom(round(floor(save.TimeAway.GlobalTime / 3600)
  + FirebaseStorage.getServerVarLoad("RandEvntHr")))
cache.DNSM.RandomEventqDN = FirebaseStorage.getRandom()
if cache.DNSM.RandomEventqDN < 0.045:
    return 0
elif cache.DNSM.RandomEventqDN < 0.087:
    return 1
elif cache.DNSM.RandomEventqDN < 0.129:
    return 2
elif cache.DNSM.RandomEventqDN < 0.171:
    return 3
elif cache.DNSM.RandomEventqDN < 0.213:
    return 4
else:
    return -1
```

**Reads:** `DNSM`, `TimeAway`  

### FractalIslandBonus

**Inputs:** `i`

```python
if cache.DNSM.FracIsBn is set
    then cache.DNSM.FracIsBn[floor(i)] else 0
```

**Reads:** `DNSM`  

### KillReqForPTYspawn

```python
round(
    (10 + save.CurrentMap / 2)
    * ceil(save.CurrentMap / 50)
)
```

**Reads:** `CurrentMap`  

### KillroyBonuses

**Inputs:** `i`

```python
if i == 0:
    return 1 + save.OptionsListAccount[228 = Killroy Skull Shop purchases, Artifact Find]
        / (300 + save.OptionsListAccount[228 = Killroy Skull Shop purchases, Artifact Find])
elif i == 1:
    return 1 + save.OptionsListAccount[229 = Killroy Skull Shop purchases, Crop Evolution]
        / (300 + save.OptionsListAccount[229 = Killroy Skull Shop purchases, Crop Evolution])
          * 9
elif i == 2:
    return 1 + save.OptionsListAccount[230 = Killroy Skull Shop purchases, Jade Gain]
        / (300 + save.OptionsListAccount[230 = Killroy Skull Shop purchases, Jade Gain])
          * 2
elif i == 3:
    return save.OptionsListAccount[467 = Killroy Skull Shop purchases, Gallery]
        / (200 + save.OptionsListAccount[467 = Killroy Skull Shop purchases, Gallery])
          * 10
elif i == 4:
    return 1 + save.OptionsListAccount[468 = Killroy Skull Shop purchases, Masterclass drops]
        / (200 + save.OptionsListAccount[468 = Killroy Skull Shop purchases, Masterclass drops])
          * 1.3
elif i == 5:
    return 1 + save.OptionsListAccount[469 = Killroy Skull Shop purchases, World 7 skill EXP]
        / (150 + save.OptionsListAccount[469 = Killroy Skull Shop purchases, World 7 skill EXP])
          * 0.8
elif i == 6:
    return save.OptionsListAccount[470 = Killroy Skull Shop purchases, daily coral]
        / (250 + save.OptionsListAccount[470 = Killroy Skull Shop purchases, daily coral])
          * 25
elif i == 7:
    return 1 + save.OptionsListAccount[471 = Killroy Skull Shop purchases, last offer]
        / (200 + save.OptionsListAccount[471 = Killroy Skull Shop purchases, last offer])
          * 2
else:
    return 1
```

**Reads:** `OptionsListAccount`  

### MapOfEvent

**Inputs:** `i`

```python
cache.DNSM.RandomEventqDL = []
cache.DNSM.RandomEventqDT = []
if i in (0, 1, 3, 4):
    e = 0
    u = CustomLists.RANDOlist[68]
    while e < len(u):
        s = u[e]
        e += 1
        cache.DNSM.RandomEventqDL.push(s)
if i == 0 or i == 1 or i == 3:
    e = 0
    u = CustomLists.RANDOlist[69]
    while e < len(u):
        s = u[e]
        e += 1
        cache.DNSM.RandomEventqDL.push(s)
if i == 0 or i == 2:
    e = 0
    u = CustomLists.RANDOlist[70]
    while e < len(u):
        s = u[e]
        e += 1
        cache.DNSM.RandomEventqDL.push(s)
if i == -1 or len(cache.DNSM.RandomEventqDL) == 0:
    return 1
else:
    FirebaseStorage.makeRandom(round(floor(save.TimeAway.GlobalTime / 3600)
      + 1 + FirebaseStorage.getServerVarLoad("RandEvntHr")))
    cache.DNSM.RandomEventqDT = cache.DNSM.RandomEventqDL[floor(min(floor(FirebaseStorage.getRandom()
      * len(cache.DNSM.RandomEventqDL)), len(cache.DNSM.RandomEventqDL)
      - 1))]
    return if cache.DNSM.RandomEventqDT in cache.DNSM.RandomEventqDL
        then CustomLists.MapName.indexOf(cache.DNSM.RandomEventqDT) else 1
```

**Uses:** `indexOf`, `push`  
**Reads:** `CustomLists`, `DNSM`, `TimeAway`  

**Engine residue:** `index-search`, `uncounted-loop`

### PlayerSwapBG

**Inputs:** `i`

```python
if i >= len(save.GetPlayersUsernames):
    return 0
if save.GetPlayersUsernames[floor(i)] == save.UserInfo[0]:
    cache.DNSM.RandomEventqDN = save.CurrentMap
else:
    cache.DNSM.RandomEventqDN = save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(i)])].CurrentMap
if cache.DNSM.RandomEventqDN >= 300:
    return 14
elif cache.DNSM.RandomEventqDN >= 250:
    return 12
elif cache.DNSM.RandomEventqDN == 216:
    return 13
elif cache.DNSM.RandomEventqDN >= 200:
    return 8
elif cache.DNSM.RandomEventqDN == 166:
    return 10
elif cache.DNSM.RandomEventqDN >= 150:
    return 7
elif cache.DNSM.RandomEventqDN >= 100:
    return 6
elif cache.DNSM.RandomEventqDN in (54, 55, 61, 72):
    return 5
elif cache.DNSM.RandomEventqDN >= 50:
    return 4
elif cache.DNSM.RandomEventqDN == 6
    or cache.DNSM.RandomEventqDN == 7
    or cache.DNSM.RandomEventqDN == 10:
    return 1
elif cache.DNSM.RandomEventqDN == 11
    or cache.DNSM.RandomEventqDN == 12
    or cache.DNSM.RandomEventqDN == 32:
    return 11
elif cache.DNSM.RandomEventqDN in (16, 19, 13, 18, 24, 37):
    return 2
elif cache.DNSM.RandomEventqDN in (26, 27, 28, 29):
    return 3
elif cache.DNSM.RandomEventqDN in (8, 9, 15, 38):
    return 9
elif cache.DNSM.RandomEventqDN == 3:
    return 15
elif cache.DNSM.RandomEventqDN == 25:
    return 16
elif cache.DNSM.RandomEventqDN == 33 or cache.DNSM.RandomEventqDN == 34:
    return 17
elif cache.DNSM.RandomEventqDN == 35:
    return 18
elif cache.DNSM.RandomEventqDN == 44:
    return 19
elif cache.DNSM.RandomEventqDN == 45:
    return 20
else:
    return 0
```

**Reads:** `CurrentMap`, `DNSM`, `GetPlayersUsernames`, `PlayerDATABASE`, `UserInfo`  

### PtySizeHPBonus

**Inputs:** `i`

```python
if "zFishingD" == getCurrentSceneName() then floor(100 * pow(1, 1.5))
  / 100 else floor(100 * pow(max(1, i), 1.5))
  / 100
```

### PtySizeLootBonus

**Inputs:** `i`

```python
floor(
    100 * pow(max(1, i), 0.177)
    + 5 * save.OptionsListAccount[166]
    + GetBribeBonus("39" = Loot Table Tampering)
) / 100
```

**Uses:** `GetBribeBonus`  
**Reads:** `OptionsListAccount`  
