# SceneEvents_45

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `BugNestCurrentMap`

```python
save.Platforms[0] = 0
save.Platforms[1] = 48
getActor(1).setX(0)
getActor(1).setY(0)
getActor(3).setY(-180)
getActor(4).setAnimation("Bandit_Bob")
save.DummyText = "TrueOrigin"
createRecycledActor(
    getActorType(69), 0, 0, 0
)
getLastCreatedActor().makeAlwaysSimulate()
save.DummyText = "CameraOrigin"
createRecycledActor(
    getActorType(69), 0, 0, 0
)
getLastCreatedActor().makeAlwaysSimulate()
this._LastMap = save.CurrentMap
save.CurrentMap = 67
save.SceneEvents_n = "SceneEvents_45"
if (save.NPCdialogue.Bandit_Bob == 1 or save.NPCdialogue.Bandit_Bob == 2)
    and save.NPCdialogue.Cowbo_Jones >= 24
    and save.DialogueDefGET.Bandit_Bob[3] == 1:
    save.NPCdialogue.Bandit_Bob = 3
    save.DialogueDefGET.Bandit_Bob[3] = 0
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemiesTEMP", 0
)
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemies", 0
)
t = floor(save.CurrentMap)
for i in range(t): # walks save.MonstersOnScreen[0..t - 1]
    setValueForScene(
        save.SceneEvents_n, "_NumberOfEnemies",
        getValueForScene(
            save.SceneEvents_n, "_NumberOfEnemies"
        )
        + save.MonstersOnScreen[i]
    )
setValueForScene(
    save.SceneEvents_n, "_DefaultExpType", 0
)
this._NumberOfNodes = 2
save.DummyNumber = ArbitraryCode("LevelReqPortals")
setValueForScene(
    save.SceneEvents_n, "_NumberOfNodes", this._NumberOfNodes
)
save.ItemGetPixelQueue = []
save.MenuType2TabSelected = 0
save.MenuType2 = 0
setValueForScene(
    save.SceneEvents_n, "_PortalsXY", []
)
this._OffscreenPortals = []
this._PortalOffscreenShown = []
this._dummyList = []
this._dummyList.push(565)
this._dummyList.push(337)
this._dummyList.push(5)
this._dummyList.push(0)
this._dummyList.push(1)
getValueForScene(save.SceneEvents_n, "_PortalsXY").push(this._dummyList)
this._dummyList = []
this._dummyList.push(799)
this._dummyList.push(331)
this._dummyList.push(6)
this._dummyList.push(0)
this._dummyList.push(1)
getValueForScene(save.SceneEvents_n, "_PortalsXY").push(this._dummyList)
createRecycledActor(
    getActorType(29), 0, 0, 0
)
setValueForScene(
    save.SceneEvents_n, "_MonsterHPtotal",
    save.PixelHelperActor[0].ActorEvents_29._MonsterHPtotal
)
this._HeightofMonster = save.PixelHelperActor[0].ActorEvents_29._HeightofMonster
save.MapMonstersList = []
save.MonsterHP = []
save.Player = []
save.NodeNeighbors = []
save.MonsterAlive = []
save.MonsterWillDie = []
save.DamagePixels = []
this._IdlePlatforms = []
this._IdlePlatforms.push(999)
setValueForScene(
    save.SceneEvents_n, "_IdlePlatforms", this._IdlePlatforms
)
this._dummyList = []
this._dummyList.push(1)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(5)
this._dummyList.push(6)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(4)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(2)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
save.NodeNeighbors.push(this._dummyList)
save.NodeNeighborType = []
this._dummyList = []
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(2)
this._dummyList.push(2)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
e = []
i = Engine.engine
save.NodeNeighborConnectorX = e
this._dummyList = []
this._dummyList.push(302)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(302)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
save.NodeX[0] = 47
save.NodeX[1] = 5
save.NodeX[2] = 0
save.NodeX[3] = 0
save.NodeX[4] = 753
save.NodeX[5] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] + 22
save.NodeX[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][0] + 22
save.NodeLength[0] = 356
save.NodeLength[1] = 960
save.NodeLength[2] = 0
save.NodeLength[3] = 0
save.NodeLength[4] = 868
save.NodeLength[5] = save.NodeX[5]
save.NodeLength[6] = save.NodeX[6]
save.NodeY[0] = 219
save.NodeY[1] = 412
save.NodeY[2] = 0
save.NodeY[3] = 0
save.NodeY[4] = 103
save.NodeY[5] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1] + 77
save.NodeY[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][1] + 77
this._MonsterAlive = []
save.MonsterWillDie.push(0)
save.MonsterAlive.push(1)
for i in range(2): # walks save.MonsterAlive[1..2]
    save.dummyMonsterID = i + 1
    save.MonsterWillDie.push(0)
    save.MonsterAlive.push(1)
    save.DummyNumber = 0
    if i < 1:
        save.dummyMonsterTYPE = "mimicA"
        save.dummyMonsterNODE = 4
        t = getActorType(1)
        s = randomInt(
            floor(save.NodeX[floor(save.dummyMonsterNODE)]),
            floor(save.NodeLength[floor(save.dummyMonsterNODE)])
        )
        r = save.NodeY[floor(save.dummyMonsterNODE)]
        temp = save.MonsterDefinitionsGET
        temp = r - temp[save.dummyMonsterTYPE].HeightOfMonster
        o = save.MonsterDefinitionsGET
        createRecycledActor(
            t, s, temp
            + (o[save.dummyMonsterTYPE].HeightOfMonster - 50) / 2, 0
        )
    else:
        save.dummyMonsterTYPE = "BugNest2"
        save.dummyMonsterNODE = 0
        createRecycledActor(
            getActorType(1), 112,
            save.NodeY[floor(save.dummyMonsterNODE)] - 78, 0
        )
    save.MapMonstersList.push(getLastCreatedActor())
    t = save.MonsterHP
    s = save.MonsterDefinitionsGET
    t[i + 1] = s[save.dummyMonsterTYPE].MonsterHPTotal
    save.MonsterAlive[i + 1] = 0
    if save.MonsterRespawnTime[floor(i + (1 + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies")))] <= 0:
        if i == 1:
            save.BugInfo[0][CustomLists.BugNestCurrentMap.indexOf(save.CurrentMap)] = -10
            save.BugInfo[1][CustomLists.BugNestCurrentMap.indexOf(save.CurrentMap)] = 0
            save.BugInfo[2][CustomLists.BugNestCurrentMap.indexOf(save.CurrentMap)] = 0
        save.MonsterAlive[i + 1] = 1
    elif i == 1:
        save.BugInfo[0][CustomLists.BugNestCurrentMap.indexOf(save.CurrentMap)] = 0
save.DummyNumber = ArbitraryCode("PlayerMoveMapsYOU")
save.DummyNumber = ArbitraryCode("MakeNewPlayerMap")
if this._LastMap == 52:
    save.dummyMonsterNODE = 1
    save.OptionsList[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0]
elif this._LastMap == 70:
    save.dummyMonsterNODE = 1
    save.OptionsList[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][0]
elif "Bug2" == save.AFKtarget:
    save.dummyMonsterNODE = 0
    save.OptionsList[6] = 284
else:
    save.dummyMonsterNODE = 1
    save.OptionsList[6] = 420
save.OptionsList[6] -= 24
temp = save.PlayerMoveMaps[2]
o = str(save.UserInfo[0])
temp[o] = save.dummyMonsterNODE
save.DummyText = str(save.UserInfo[0])
createRecycledActor(
    getActorType(20),
    save.OptionsList[6],
    save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1
)
setValueForScene(
    save.SceneEvents_n, "_MouseClickX",
    save.OptionsList[6] + 35
)
save.Player.push(getLastCreatedActor())
temp = save.OtherPlayers
o = str(save.UserInfo[0])
temp[o] = getLastCreatedActor()
createRecycledActor(
    getActorType(31),
    save.OptionsList[6],
    save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1
)
createRecycledActor(
    getActorType(24),
    save.OptionsList[6],
    save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1
)
NetworkMove(
    getLastCreatedActor().getX(),
    round(save.dummyMonsterNODE),
    getLastCreatedActor().getX(),
    round(save.dummyMonsterNODE)
)
FirebaseStorage.switchLevels(str(ServerName(getCurrentSceneName(), save.FamilyValuesMap.WorldSelected)))
save.dummyActor = []
save.dummyActor.push(-1)
save.dummyActor.push(1)
save.dummyActor.push(0)
createRecycledActor(
    getActorType(47),
    getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0],
    getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1], 2
)
getActor(1).sendToBack()
getActor(3).sendToBack()
this.addListener(
    getActor(4).whenMousedOver,
    v(this, this._event_OnActor)
)
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_Updating)
)
this.addListener(
    getRegion(3).whenMousedOver,
    v(this, this._event_Portal1)
)
this.addListener(
    getRegion(6).whenMousedOver,
    v(this, this._event_Portal1Copy)
)
```

**Uses:** `ArbitraryCode`, `NetworkMove`, `ServerName`, `addListener`, `getX`, `indexOf`, `makeAlwaysSimulate`, `push`, `sendToBack`, `setAnimation`, `setX`, `setY`, `v`  
**Reads:** `AFKtarget`, `BugInfo`, `CurrentMap`, `CustomLists`, `DamagePixels`, `DialogueDefGET`, `DummyNumber`, `DummyText`, `FamilyValuesMap`, `ItemGetPixelQueue`, `MapMonstersList`, `MenuType2`, `MenuType2TabSelected`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterRespawnTime`, `MonsterWillDie`, `MonstersOnScreen`, `NPCdialogue`, `NodeLength`, `NodeNeighborConnectorX`, `NodeNeighborType`, `NodeNeighbors`, `NodeX`, `NodeY`, `OptionsList`, `OtherPlayers`, `PixelHelperActor`, `Platforms`, `Player`, `PlayerMoveMaps`, `SceneEvents_n`, `UserInfo`, `dummyActor`, `dummyMonsterID`, `dummyMonsterNODE`, `dummyMonsterTYPE`  
