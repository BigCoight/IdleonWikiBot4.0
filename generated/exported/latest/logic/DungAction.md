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

**Inputs:** `t` (read, then reused as a counter), `i` (read, then reused as a counter)

```python
UserInfo_entry = str(save.UserInfo[0])
if t == 0:
    if i >= 14:
        if randomInt(1, 1) == 1:
            e = save.OtherPlayers
            i = e[UserInfo_entry].ActorEvents_20._PlayerNode
            e = save.OtherPlayers
            s = e[UserInfo_entry].getXCenter() - 16
            e = save.OtherPlayers
            s += 45 * (2 * e[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
            e = save.OtherPlayers
            DropSomething("PalmTreeD", 1, 0, 0, 0, i, 0, s, e[UserInfo_entry].ActorEvents_20._PlayerNode)
    else:
        Engine.engine.gameAttributes.DummyText = "etcPixelDropLol"
        Engine.engine.gameAttributes.dummyDamageDealt = 0
        Engine.engine.gameAttributes.dummyDisplayPopup = "gold_hatchet_needed"
        Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
        createRecycledActor(
            getActorType(34), 8, 457, 2
        )
        Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
elif t == 1:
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
        if i >= cache.DNSM.DungActDN or i == 9999:
            if not (randomInt(1, ceil(1 + DungeonStat("PartySize") / 1.5)) != 1
                and i != 9999):
                if i < 1000:
                    FirebaseStorage.partyOther("Dungeon1fg", 0, 0, 0)
                CreateMonster(
                    str(cache.DNSM.DungActDN3), 6, 10
                )
                if "frogBIG" == cache.DNSM.DungActDN3:
                    getLastCreatedActor().setFilter([createHueFilter(90)])
        else:
            Engine.engine.gameAttributes.DummyText = "etcPixelDropLol"
            Engine.engine.gameAttributes.dummyDamageDealt = 0
            e = Engine.engine
            e.gameAttributes.dummyDisplayPopup = cache.DNSM.DungActDN2
              + "_hatchet_needed"
            Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
            Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
elif t == 2:
    if i >= 17:
        if 0.8 + (i - 17) / 50 > randomFloat():
            e = save.OtherPlayers
            i = e[UserInfo_entry].ActorEvents_20._PlayerNode
            e = save.OtherPlayers
            s = e[UserInfo_entry].getXCenter() - 16
            e = save.OtherPlayers
            s += 45 * (2 * e[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
            e = save.OtherPlayers
            DropSomething("Tree7D", 1, 0, 0, 0, i, 0, s, e[UserInfo_entry].ActorEvents_20._PlayerNode)
    else:
        Engine.engine.gameAttributes.DummyText = "etcPixelDropLol"
        Engine.engine.gameAttributes.dummyDamageDealt = 0
        Engine.engine.gameAttributes.dummyDisplayPopup = "platinum_hatchet_needed"
        Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
        createRecycledActor(
            getActorType(34), 8, 457, 2
        )
        Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
```

**Uses:** `CreateMonster`, `DropSomething`, `DungeonStat`, `getXCenter`, `setFilter`  
**Reads:** `DNSM`, `OtherPlayers`, `PixelHelperActor`, `UserInfo`  

**Follows on to:** [PartySize](DungeonStat.md#partysize)

**Engine residue:** `engine-behavior`

### Dungeon3

**Inputs:** `t`, `i`

```python
save.PixelHelperActor[9].ActorEvents_498._GenINFO[98][floor(i)] = if t == -999 then 0 else if t < 0
    then max(0, save.PixelHelperActor[9].ActorEvents_498._GenINFO[98][floor(i)] + t)
    else save.PixelHelperActor[9].ActorEvents_498._GenINFO[98][floor(i)] + 1
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### Fishing

**Inputs:** `t`, `i`

```python
(
    if Dungon() == 3 then (Engine.engine.gameAttributes.PopupType = 6, Engine.engine.gameAttributes.DummyNumber4 = 1, Engine.engine.gameAttributes.DummyText2 = "Fish1", randomFloat() < 0.6 and Engine.engine.gameAttributes.DummyNumber4 = 2, Engine.engine.gameAttributes.DummyText2 = "Fish3")
    else (
        Engine.engine.gameAttributes.PopupType = 6, Engine.engine.gameAttributes.DummyNumber4 = 2, Engine.engine.gameAttributes.DummyText2 = "Fish2", if randomFloat() < 0.6 then Engine.engine.gameAttributes.DummyNumber4 = 1, Engine.engine.gameAttributes.DummyText2 = "Fish1" else if randomFloat() < 0.2
        and getValueForScene(save.SceneEvents_n, "_RoomID") == 28 then Engine.engine.gameAttributes.DummyNumber4 = 5, Engine.engine.gameAttributes.DummyText2 = "Fish4" else randomFloat() < 0.6 and Engine.engine.gameAttributes.DummyNumber4 = -1, Engine.engine.gameAttributes.DummyText2 = "FishM"
    ),
    createRecycledActor(
        getActorType(40), t, i, 0
    ),
    FirebaseStorage.partyOther(
        "D2fish",
        round(save.DummyNumber4), round(t), round(i)
    )
)
```

**Uses:** `Dungon`  
**Reads:** `DummyNumber4`, `SceneEvents_n`  

### MineCopper

**Inputs:** `i` (read, then reused as a counter)

```python
if randomInt(1, 12) == 1 then (save.MonsterHP[floor(i)] = 0, e = save.OtherPlayers, t = str(save.UserInfo[0]), i = e[t].ActorEvents_20._PlayerNode, e = save.OtherPlayers, t = str(save.UserInfo[0]), s = e[t].getXCenter()
  - 30, e = save.OtherPlayers, t = str(save.UserInfo[0]), CreateMonster("rocky", i, s
  + 60 * (2 * e[t].ActorEvents_20._PlayerDirection
  - 1)), AddStatusToMonster("StatusMultiCombat", getLastCreatedActor(), 10000), e = save.OtherPlayers, t = str(save.UserInfo[0]), i = round(e[t].ActorEvents_20._PlayerNode), e = save.OtherPlayers, t = str(save.UserInfo[0]), s = e[t].getXCenter()
  - 30, e = save.OtherPlayers, t = str(save.UserInfo[0]), FirebaseStorage.partyOther("D2rok", i, round(s
  + 60 * (2 * e[t].ActorEvents_20._PlayerDirection - 1)), 0)) else randomInt(1, 4) == 1 and save.MonsterHP[floor(i)] = 0
```

**Uses:** `AddStatusToMonster`, `CreateMonster`, `getXCenter`  
**Reads:** `MonsterHP`, `OtherPlayers`, `UserInfo`  

### MineGold

**Inputs:** `t` (read, then reused as a counter), `i` (read, then reused as a counter)

```python
if t >= 13 then if randomInt(1, 4) == 1 then (save.MonsterHP[floor(i)] = 0, e = save.OtherPlayers, t = str(save.UserInfo[0]), i = e[t].ActorEvents_20._PlayerNode, e = save.OtherPlayers, t = str(save.UserInfo[0]), s = e[t].getXCenter()
  - 30, e = save.OtherPlayers, t = str(save.UserInfo[0]), CreateMonster("rocky", i, s
  + 60 * (2 * e[t].ActorEvents_20._PlayerDirection
  - 1)), AddStatusToMonster("StatusMultiCombat", getLastCreatedActor(), 10000), e = save.OtherPlayers, t = str(save.UserInfo[0]), i = round(e[t].ActorEvents_20._PlayerNode), e = save.OtherPlayers, t = str(save.UserInfo[0]), s = e[t].getXCenter()
  - 30, e = save.OtherPlayers, t = str(save.UserInfo[0]), FirebaseStorage.partyOther("D2rok", i, round(s
  + 60 * (2 * e[t].ActorEvents_20._PlayerDirection - 1)), 0)) else randomInt(1, 6) == 1 and save.MonsterHP[floor(i)] = "Null"
0 else Engine.engine.gameAttributes.DummyText = "Null"
"etcPixelDropLol", Engine.engine.gameAttributes.dummyDamageDealt = "Null"
0, Engine.engine.gameAttributes.dummyDisplayPopup = "Null"
"gold_pickaxe_needed", Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
"Null", createRecycledActor(getActorType(34), 8, 457, 2), Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
```

**Uses:** `AddStatusToMonster`, `CreateMonster`, `getXCenter`  
**Reads:** `MonsterHP`, `OtherPlayers`, `UserInfo`  

### MineIron

**Inputs:** `t` (read, then reused as a counter), `i` (read, then reused as a counter)

```python
if t >= 10 then if randomInt(1, 7) == 1 then (save.MonsterHP[floor(i)] = 0, e = save.OtherPlayers, t = str(save.UserInfo[0]), i = e[t].ActorEvents_20._PlayerNode, e = save.OtherPlayers, t = str(save.UserInfo[0]), s = e[t].getXCenter()
  - 30, e = save.OtherPlayers, t = str(save.UserInfo[0]), CreateMonster("rocky", i, s
  + 60 * (2 * e[t].ActorEvents_20._PlayerDirection
  - 1)), AddStatusToMonster("StatusMultiCombat", getLastCreatedActor(), 10000), e = save.OtherPlayers, t = str(save.UserInfo[0]), i = round(e[t].ActorEvents_20._PlayerNode), e = save.OtherPlayers, t = str(save.UserInfo[0]), s = e[t].getXCenter()
  - 30, e = save.OtherPlayers, t = str(save.UserInfo[0]), FirebaseStorage.partyOther("D2rok", i, round(s
  + 60 * (2 * e[t].ActorEvents_20._PlayerDirection - 1)), 0)) else randomInt(1, 5) == 1 and save.MonsterHP[floor(i)] = "Null"
0 else Engine.engine.gameAttributes.DummyText = "Null"
"etcPixelDropLol", Engine.engine.gameAttributes.dummyDamageDealt = "Null"
0, Engine.engine.gameAttributes.dummyDisplayPopup = "Null"
"iron_pickaxe_needed", Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
"Null", createRecycledActor(getActorType(34), 8, 457, 2), Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
```

**Uses:** `AddStatusToMonster`, `CreateMonster`, `getXCenter`  
**Reads:** `MonsterHP`, `OtherPlayers`, `UserInfo`  

### MinePlat

**Inputs:** `t` (read, then reused as a counter)

```python
UserInfo_entry = str(save.UserInfo[0])
return if t >= 16 then if Dungon() == 3 then 0.8
  + (t - 16) / 60 > randomFloat() and (e = save.OtherPlayers, t = UserInfo_entry, i = e[t].ActorEvents_20._PlayerNode, e = save.OtherPlayers, t = UserInfo_entry, s = e[t].getXCenter()
  - 16, e = save.OtherPlayers, t = UserInfo_entry, s += 45
  * (2 * e[t].ActorEvents_20._PlayerDirection
  - 1), e = save.OtherPlayers, t = UserInfo_entry, DropSomething("PlatD", 1, 0, 0, 0, i, 0, s, e[t].ActorEvents_20._PlayerNode)) else if randomInt(1, 3) == 1 then (save.MonsterHP[floor(i)] = 0, e = save.OtherPlayers, t = UserInfo_entry, i = e[t].ActorEvents_20._PlayerNode, e = save.OtherPlayers, t = UserInfo_entry, s = e[t].getXCenter()
  - 30, e = save.OtherPlayers, t = UserInfo_entry, CreateMonster("rocky", i, s
  + 60 * (2 * e[t].ActorEvents_20._PlayerDirection - 1)), AddStatusToMonster("StatusMultiCombat", getLastCreatedActor(), 10000), e = save.OtherPlayers, t = UserInfo_entry, i = round(e[t].ActorEvents_20._PlayerNode), e = save.OtherPlayers, t = UserInfo_entry, s = e[t].getXCenter()
  - 30, e = save.OtherPlayers, t = UserInfo_entry, FirebaseStorage.partyOther("D2rok", i, round(s + 60 * (2 * e[t].ActorEvents_20._PlayerDirection - 1)), 0)) else randomInt(1, 8) == 1 and save.MonsterHP[floor(i)] = "Null"
0 else Engine.engine.gameAttributes.DummyText = "Null"
"etcPixelDropLol", Engine.engine.gameAttributes.dummyDamageDealt = "Null"
0, Engine.engine.gameAttributes.dummyDisplayPopup = "Null"
"platinum_pickaxe_needed", Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
"Null", createRecycledActor(getActorType(34), 8, 457, 2), Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
```

**Uses:** `AddStatusToMonster`, `CreateMonster`, `DropSomething`, `Dungon`, `getXCenter`  
**Reads:** `MonsterHP`, `OtherPlayers`, `UserInfo`  

### MineVoid

**Inputs:** `t` (read, then reused as a counter), `i` (read, then reused as a counter)

```python
if t >= 19 then if randomInt(1, 2) == 1 then (save.MonsterHP[floor(i)] = 0, e = save.OtherPlayers, t = str(save.UserInfo[0]), i = e[t].ActorEvents_20._PlayerNode, e = save.OtherPlayers, t = str(save.UserInfo[0]), s = e[t].getXCenter()
  - 30, e = save.OtherPlayers, t = str(save.UserInfo[0]), CreateMonster("rocky", i, s
  + 60 * (2 * e[t].ActorEvents_20._PlayerDirection
  - 1)), AddStatusToMonster("StatusMultiCombat", getLastCreatedActor(), 10000), e = save.OtherPlayers, t = str(save.UserInfo[0]), i = round(e[t].ActorEvents_20._PlayerNode), e = save.OtherPlayers, t = str(save.UserInfo[0]), s = e[t].getXCenter()
  - 30, e = save.OtherPlayers, t = str(save.UserInfo[0]), FirebaseStorage.partyOther("D2rok", i, round(s
  + 60 * (2 * e[t].ActorEvents_20._PlayerDirection - 1)), 0)) else randomInt(1, 10) == 1 and save.MonsterHP[floor(i)] = "Null"
0 else Engine.engine.gameAttributes.DummyText = "Null"
"etcPixelDropLol", Engine.engine.gameAttributes.dummyDamageDealt = "Null"
0, Engine.engine.gameAttributes.dummyDisplayPopup = "Null"
"dementia_pickaxe_needed", Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
"Null", createRecycledActor(getActorType(34), 8, 457, 2), Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
```

**Uses:** `AddStatusToMonster`, `CreateMonster`, `getXCenter`  
**Reads:** `MonsterHP`, `OtherPlayers`, `UserInfo`  

### SwitchActivated

```python
SceneEvents_n_value = getValueForScene(
    save.SceneEvents_n, "_RoomID"
) == 25
SceneEvents_n_value2 = getValueForScene(
    save.SceneEvents_n, "_RoomID"
) == 14
if Dungon() == 2 and (SceneEvents_n_value or SceneEvents_n_value2):
    i = 0
    cache.DNSM.DungActDN = 0
    s = getActorsOfType(getActorType(44))
    while i < len(s):
        e = s[i]
        i += 1
        if not (null == e
            or e.dead
            or e.recycled
            or not (SceneEvents_n_value and "Quest54" == e.ActorEvents_44._DropType or SceneEvents_n_value2 and "Quest53" == e.ActorEvents_44._DropType)):
            e = cache.DNSM
            e.DungActDN = cache.DNSM.DungActDN + 1
    if SceneEvents_n_value
        and cache.DNSM.DungActDN == 25
        or SceneEvents_n_value2
        and cache.DNSM.DungActDN == 20 * ceil(save.NONdummies[24] / 5):
        if save.PixelHelperActor[9].ActorEvents_498._GenINFO[54] < 2:
            e = Engine.engine
            t = DungeonCalc("DungeonScoreAdd", 30000)
        else:
            e = Engine.engine
            t = DungeonCalc("DungeonScoreAdd", 15000)
        e.gameAttributes.DummyNumberSafe = t
        save.PixelHelperActor[9].ActorEvents_498._GenINFO[1] = 0
    else:
        i = 0
        s = getActorsOfType(getActorType(358))
        while i < len(s):
            e = s[i]
            i += 1
            if not (null == e or e.dead or e.recycled):
                e.ActorEvents_358._PersonalLIST[1] = 4
    i = 0
    s = getActorsOfType(getActorType(44))
    while i < len(s):
        e = s[i]
        i += 1
        if not (null == e or e.dead or e.recycled):
            if SceneEvents_n_value:
                if "Quest54" == e.ActorEvents_44._DropType:
                    recycleActor(e)
            elif SceneEvents_n_value2 and "Quest53" == e.ActorEvents_44._DropType:
                recycleActor(e)
    if save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] == 0:
        save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] = 1
    else:
        save.PixelHelperActor[9].ActorEvents_498._GenINFO[1] = 0
```

**Uses:** `DungeonCalc`, `Dungon`  
**Reads:** `DNSM`, `NONdummies`, `PixelHelperActor`, `SceneEvents_n`  

**Engine residue:** `engine-behavior`, `uncounted-loop`
