# DungAction

9 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ChopTree](#choptree)
- [Dungeon3](#dungeon3)
- [Fishing](#fishing)
- [MineCopper](#minecopper)
- [MineGold](#minegold)
- [MineIron](#mineiron)
- [MinePlat](#mineplat)
- [MineVoid](#minevoid)
- [SwitchActivated](#switchactivated)

---

### ChopTree

**Inputs:** `i` (read, then reused as a counter), `s` (read, then reused as a counter)

```python
OtherPlayers_entry = save.OtherPlayers[str(save.UserInfo[0])]
if i == 0:
    if s >= 14:
        if randomInt(1, 1) == 1:
            s = OtherPlayers_entry.ActorEvents_20._PlayerNode
            r = OtherPlayers_entry.getXCenter() - 16
            r += 45 * (2 * OtherPlayers_entry.ActorEvents_20._PlayerDirection - 1)
            DropSomething("PalmTreeD", 1, 0, 0, 0, s, 0, r, OtherPlayers_entry.ActorEvents_20._PlayerNode)
    else:
        save.DummyText = "etcPixelDropLol"
        save.dummyDamageDealt = 0
        save.dummyDisplayPopup = "gold_hatchet_needed"
        save.dummyDisplayEXPTYPE = "Null"
        createRecycledActor(
            getActorType(34), 8, 457, 2
        )
        save.dummyDisplayEXPTYPE = "Null"
elif i == 1:
    if save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] > -0.5:
        if save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] == 3:
            cache.DNSM.DungActDN = 26
            cache.DNSM.DungActDN2 = "void_imperium"
            cache.DNSM.DungActDN3 = "frogY"
        elif save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] == 2:
            cache.DNSM.DungActDN = 18
            cache.DNSM.DungActDN2 = "plat"
            cache.DNSM.DungActDN3 = "frogBIG"
        elif save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] == 1:
            cache.DNSM.DungActDN = 10
            cache.DNSM.DungActDN2 = "iron"
            cache.DNSM.DungActDN3 = "frogP"
        else:
            cache.DNSM.DungActDN = 7
            cache.DNSM.DungActDN2 = "copper"
            cache.DNSM.DungActDN3 = "frogG"
        if s >= cache.DNSM.DungActDN or s == 9999:
            if not (randomInt(1, ceil(1 + DungeonStat("PartySize") / 1.5)) != 1
                and s != 9999):
                if s < 1000:
                    FirebaseStorage.partyOther("Dungeon1fg", 0, 0, 0)
                CreateMonster(
                    str(cache.DNSM.DungActDN3), 6, 10
                )
                if "frogBIG" == cache.DNSM.DungActDN3:
                    getLastCreatedActor().setFilter([createHueFilter(90)])
        else:
            save.DummyText = "etcPixelDropLol"
            save.dummyDamageDealt = 0
            save.dummyDisplayPopup = cache.DNSM.DungActDN2 + "_hatchet_needed"
            save.dummyDisplayEXPTYPE = "Null"
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
            save.dummyDisplayEXPTYPE = "Null"
elif i == 2:
    if s >= 17:
        if 0.8 + (s - 17) / 50 > randomFloat():
            s = OtherPlayers_entry.ActorEvents_20._PlayerNode
            r = OtherPlayers_entry.getXCenter() - 16
            r += 45 * (2 * OtherPlayers_entry.ActorEvents_20._PlayerDirection - 1)
            DropSomething("Tree7D", 1, 0, 0, 0, s, 0, r, OtherPlayers_entry.ActorEvents_20._PlayerNode)
    else:
        save.DummyText = "etcPixelDropLol"
        save.dummyDamageDealt = 0
        save.dummyDisplayPopup = "platinum_hatchet_needed"
        save.dummyDisplayEXPTYPE = "Null"
        createRecycledActor(
            getActorType(34), 8, 457, 2
        )
        save.dummyDisplayEXPTYPE = "Null"
```

**Uses:** `CreateMonster`, `DropSomething`, `DungeonStat`, `getXCenter`, `setFilter`  
**Reads:** `DNSM`, `DummyText`, `OtherPlayers`, `PixelHelperActor`, `UserInfo`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  

**Follows on to:** [PartySize](DungeonStat.md#partysize)

**Engine residue:** `engine-behavior`

### Dungeon3

**Inputs:** `i`, `s`

```python
save.PixelHelperActor[9].ActorEvents_498._GenINFO[98][floor(s)] = if i == -999 then 0 else if i < 0
    then max(0, save.PixelHelperActor[9].ActorEvents_498._GenINFO[98][floor(s)] + i)
    else save.PixelHelperActor[9].ActorEvents_498._GenINFO[98][floor(s)] + 1
return save.PixelHelperActor[9].ActorEvents_498._GenINFO[98][floor(s)]
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### Fishing

**Inputs:** `i`, `s`

```python
if Dungon() == 3:
    save.PopupType = 6
    save.DummyNumber4 = 1
    save.DummyText2 = "Fish1"
    if randomFloat() < 0.6:
        save.DummyNumber4 = 2
        save.DummyText2 = "Fish3"
else:
    save.PopupType = 6
    save.DummyNumber4 = 2
    save.DummyText2 = "Fish2"
    if randomFloat() < 0.6:
        save.DummyNumber4 = 1
        save.DummyText2 = "Fish1"
    elif randomFloat() < 0.2 and getValueForScene(save.SceneEvents_n, "_RoomID") == 28:
        save.DummyNumber4 = 5
        save.DummyText2 = "Fish4"
    elif randomFloat() < 0.6:
        save.DummyNumber4 = -1
        save.DummyText2 = "FishM"
createRecycledActor(
    getActorType(40), i, s, 0
)
return FirebaseStorage.partyOther(
    "D2fish",
    round(save.DummyNumber4), round(i), round(s)
)
```

**Uses:** `Dungon`  
**Reads:** `DummyNumber4`, `DummyText2`, `PopupType`, `SceneEvents_n`  

### MineCopper

**Inputs:** `s` (read, then reused as a counter)

```python
if randomInt(1, 12) == 1
    then (
        save.MonsterHP[floor(s)] = 0,
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]), s = e[i].ActorEvents_20._PlayerNode,
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]),
        r = e[i].getXCenter() - 30,
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]),
        CreateMonster("rocky", s, r
          + 60 * (2 * e[i].ActorEvents_20._PlayerDirection - 1)),
        AddStatusToMonster(
            "StatusMultiCombat",
            getLastCreatedActor(), 10000
        ),
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]), s = round(e[i].ActorEvents_20._PlayerNode),
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]),
        r = e[i].getXCenter() - 30,
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]),
        FirebaseStorage.partyOther("D2rok", s, round(r
          + 60 * (2 * e[i].ActorEvents_20._PlayerDirection - 1)), 0)
    )
    else randomInt(1, 4) == 1 and (save.MonsterHP[floor(s)] = 0)
```

**Uses:** `AddStatusToMonster`, `CreateMonster`, `getXCenter`  
**Reads:** `MonsterHP`, `OtherPlayers`, `UserInfo`  

### MineGold

**Inputs:** `i` (read, then reused as a counter), `s` (read, then reused as a counter)

```python
if i >= 13 then if randomInt(1, 4) == 1
    then (
        save.MonsterHP[floor(s)] = 0,
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]), s = e[i].ActorEvents_20._PlayerNode,
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]),
        r = e[i].getXCenter() - 30,
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]),
        CreateMonster("rocky", s, r
          + 60 * (2 * e[i].ActorEvents_20._PlayerDirection - 1)),
        AddStatusToMonster(
            "StatusMultiCombat",
            getLastCreatedActor(), 10000
        ),
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]), s = round(e[i].ActorEvents_20._PlayerNode),
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]),
        r = e[i].getXCenter() - 30,
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]),
        FirebaseStorage.partyOther("D2rok", s, round(r
          + 60 * (2 * e[i].ActorEvents_20._PlayerDirection - 1)), 0)
    )
    else randomInt(1, 6) == 1 and (save.MonsterHP[floor(s)] = 0)
    else (
        save.DummyText = "etcPixelDropLol",
        save.dummyDamageDealt = 0,
        save.dummyDisplayPopup = "gold_pickaxe_needed",
        save.dummyDisplayEXPTYPE = "Null",
        createRecycledActor(
            getActorType(34), 8, 457, 2
        ),
        save.dummyDisplayEXPTYPE = "Null"
    )
```

**Uses:** `AddStatusToMonster`, `CreateMonster`, `getXCenter`  
**Reads:** `DummyText`, `MonsterHP`, `OtherPlayers`, `UserInfo`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  

### MineIron

**Inputs:** `i` (read, then reused as a counter), `s` (read, then reused as a counter)

```python
if i >= 10 then if randomInt(1, 7) == 1
    then (
        save.MonsterHP[floor(s)] = 0,
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]), s = e[i].ActorEvents_20._PlayerNode,
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]),
        r = e[i].getXCenter() - 30,
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]),
        CreateMonster("rocky", s, r
          + 60 * (2 * e[i].ActorEvents_20._PlayerDirection - 1)),
        AddStatusToMonster(
            "StatusMultiCombat",
            getLastCreatedActor(), 10000
        ),
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]), s = round(e[i].ActorEvents_20._PlayerNode),
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]),
        r = e[i].getXCenter() - 30,
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]),
        FirebaseStorage.partyOther("D2rok", s, round(r
          + 60 * (2 * e[i].ActorEvents_20._PlayerDirection - 1)), 0)
    )
    else randomInt(1, 5) == 1 and (save.MonsterHP[floor(s)] = 0)
    else (
        save.DummyText = "etcPixelDropLol",
        save.dummyDamageDealt = 0,
        save.dummyDisplayPopup = "iron_pickaxe_needed",
        save.dummyDisplayEXPTYPE = "Null",
        createRecycledActor(
            getActorType(34), 8, 457, 2
        ),
        save.dummyDisplayEXPTYPE = "Null"
    )
```

**Uses:** `AddStatusToMonster`, `CreateMonster`, `getXCenter`  
**Reads:** `DummyText`, `MonsterHP`, `OtherPlayers`, `UserInfo`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  

### MinePlat

**Inputs:** `i` (read, then reused as a counter)

```python
UserInfo_entry = str(save.UserInfo[0])
return if i >= 16 then if Dungon() == 3 then 0.8 + (i - 16)
    / 60 > randomFloat()
    and (e = save.OtherPlayers, i = UserInfo_entry, s = e[i].ActorEvents_20._PlayerNode, e = save.OtherPlayers, i = UserInfo_entry, r = e[i].getXCenter()
      - 16, e = save.OtherPlayers, i = UserInfo_entry, r += 45
      * (2 * e[i].ActorEvents_20._PlayerDirection
      - 1), e = save.OtherPlayers, i = UserInfo_entry, DropSomething("PlatD", 1, 0, 0, 0, s, 0, r, e[i].ActorEvents_20._PlayerNode)) else if randomInt(1, 3) == 1
    then (
        save.MonsterHP[floor(s)] = 0,
        e = save.OtherPlayers, i = UserInfo_entry, s = e[i].ActorEvents_20._PlayerNode,
        e = save.OtherPlayers, i = UserInfo_entry,
        r = e[i].getXCenter() - 30,
        e = save.OtherPlayers, i = UserInfo_entry,
        CreateMonster("rocky", s, r
          + 60 * (2 * e[i].ActorEvents_20._PlayerDirection - 1)),
        AddStatusToMonster(
            "StatusMultiCombat",
            getLastCreatedActor(), 10000
        ),
        e = save.OtherPlayers, i = UserInfo_entry, s = round(e[i].ActorEvents_20._PlayerNode),
        e = save.OtherPlayers, i = UserInfo_entry,
        r = e[i].getXCenter() - 30,
        e = save.OtherPlayers, i = UserInfo_entry,
        FirebaseStorage.partyOther("D2rok", s, round(r
          + 60 * (2 * e[i].ActorEvents_20._PlayerDirection - 1)), 0)
    )
    else randomInt(1, 8) == 1 and (save.MonsterHP[floor(s)] = 0)
    else (
        save.DummyText = "etcPixelDropLol",
        save.dummyDamageDealt = 0,
        save.dummyDisplayPopup = "platinum_pickaxe_needed",
        save.dummyDisplayEXPTYPE = "Null",
        createRecycledActor(
            getActorType(34), 8, 457, 2
        ),
        save.dummyDisplayEXPTYPE = "Null"
    )
```

**Uses:** `AddStatusToMonster`, `CreateMonster`, `DropSomething`, `Dungon`, `getXCenter`  
**Reads:** `DummyText`, `MonsterHP`, `OtherPlayers`, `UserInfo`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  

### MineVoid

**Inputs:** `i` (read, then reused as a counter), `s` (read, then reused as a counter)

```python
if i >= 19 then if randomInt(1, 2) == 1
    then (
        save.MonsterHP[floor(s)] = 0,
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]), s = e[i].ActorEvents_20._PlayerNode,
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]),
        r = e[i].getXCenter() - 30,
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]),
        CreateMonster("rocky", s, r
          + 60 * (2 * e[i].ActorEvents_20._PlayerDirection - 1)),
        AddStatusToMonster(
            "StatusMultiCombat",
            getLastCreatedActor(), 10000
        ),
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]), s = round(e[i].ActorEvents_20._PlayerNode),
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]),
        r = e[i].getXCenter() - 30,
        e = save.OtherPlayers,
        i = str(save.UserInfo[0]),
        FirebaseStorage.partyOther("D2rok", s, round(r
          + 60 * (2 * e[i].ActorEvents_20._PlayerDirection - 1)), 0)
    )
    else randomInt(1, 10) == 1 and (save.MonsterHP[floor(s)] = 0)
    else (
        save.DummyText = "etcPixelDropLol",
        save.dummyDamageDealt = 0,
        save.dummyDisplayPopup = "dementia_pickaxe_needed",
        save.dummyDisplayEXPTYPE = "Null",
        createRecycledActor(
            getActorType(34), 8, 457, 2
        ),
        save.dummyDisplayEXPTYPE = "Null"
    )
```

**Uses:** `AddStatusToMonster`, `CreateMonster`, `getXCenter`  
**Reads:** `DummyText`, `MonsterHP`, `OtherPlayers`, `UserInfo`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  

### SwitchActivated

```python
if Dungon() == 2
    and (getValueForScene(save.SceneEvents_n, "_RoomID") == 25 or getValueForScene(save.SceneEvents_n, "_RoomID") == 14):
    s = 0
    cache.DNSM.DungActDN = 0
    r = getActorsOfType(getActorType(44))
    while s < len(r):
        e = r[s]
        s += 1
        if not (null == e
            or e.dead
            or e.recycled
            or not (getValueForScene(save.SceneEvents_n, "_RoomID") == 25 and "Quest54" == e.ActorEvents_44._DropType or getValueForScene(save.SceneEvents_n, "_RoomID") == 14 and "Quest53" == e.ActorEvents_44._DropType)):
            e = cache.DNSM
            e.DungActDN = cache.DNSM.DungActDN + 1
    if getValueForScene(save.SceneEvents_n, "_RoomID") == 25
        and cache.DNSM.DungActDN == 25
        or getValueForScene(save.SceneEvents_n, "_RoomID") == 14
        and cache.DNSM.DungActDN == 20 * ceil(save.NONdummies[24] / 5):
        if save.PixelHelperActor[9].ActorEvents_498._GenINFO[54] < 2:
            i = DungeonCalc("DungeonScoreAdd", 30000)
        else:
            i = DungeonCalc("DungeonScoreAdd", 15000)
        save.DummyNumberSafe = i
        save.PixelHelperActor[9].ActorEvents_498._GenINFO[1] = 0
    else:
        s = 0
        r = getActorsOfType(getActorType(358))
        while s < len(r):
            e = r[s]
            s += 1
            if not (null == e or e.dead or e.recycled):
                e.ActorEvents_358._PersonalLIST[1] = 4
    s = 0
    r = getActorsOfType(getActorType(44))
    while s < len(r):
        e = r[s]
        s += 1
        if not (null == e or e.dead or e.recycled):
            if getValueForScene(save.SceneEvents_n, "_RoomID") == 25:
                if "Quest54" == e.ActorEvents_44._DropType:
                    recycleActor(e)
            elif getValueForScene(save.SceneEvents_n, "_RoomID") == 14
                and "Quest53" == e.ActorEvents_44._DropType:
                recycleActor(e)
    if save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] == 0:
        save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] = 1
    else:
        save.PixelHelperActor[9].ActorEvents_498._GenINFO[1] = 0
```

**Uses:** `DungeonCalc`, `Dungon`  
**Reads:** `DNSM`, `DummyNumberSafe`, `NONdummies`, `PixelHelperActor`, `SceneEvents_n`  

**Engine residue:** `engine-behavior`, `uncounted-loop`
