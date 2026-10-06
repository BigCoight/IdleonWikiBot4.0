# SceneEvents_75

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `BossDetails[2][*]`

```python
save.BossHP = save.BossInfo[2][1]
t = save.MonsterDefinitionsGET.EfauntArm
t.Defence = save.BossInfo[2][2]
t = save.MonsterDefinitionsGET.BossPart
t.Defence = save.BossInfo[2][2]
for t in range(100):
    runLater(1000 * (0.1 + 0.1 * t), null) given e:
        e = save.MonsterDefinitionsGET.EfauntArm
        e.Defence = save.BossInfo[2][2]
        e = save.MonsterDefinitionsGET.BossPart
        e.Defence = save.BossInfo[2][2]
save.KillsLeft2Advance[114][0] = 1
save.Platforms[0] = 2
save.Platforms[1] = 103
getActor(1).setX(0)
getActor(1).setY(0)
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
this._SceneEventsn = "SceneEvents_75"
this._PlayerNodeTemp = 0
this._FadeRockWall = 0
this._CastBlock = 0
save.CurrentMap = 114
save.SceneEvents_n = "SceneEvents_75"
save.DummyNumber = ArbitraryCode("LevelReqPortals")
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemiesTEMP", 0
)
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemies", 0
)
for t in range(floor(save.CurrentMap)): # walks save.MonstersOnScreen[0..floor(save.CurrentMap) - 1]
    setValueForScene(
        save.SceneEvents_n, "_NumberOfEnemies",
        getValueForScene(
            save.SceneEvents_n, "_NumberOfEnemies"
        )
        + save.MonstersOnScreen[t]
    )
setValueForScene(
    save.SceneEvents_n, "_DefaultExpType", 0
)
this._NumberOfNodes = 5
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
this._dummyList.push(1336)
this._dummyList.push(464)
this._dummyList.push(5)
this._dummyList.push(0)
this._dummyList.push(0)
getValueForScene(save.SceneEvents_n, "_PortalsXY").push(this._dummyList)
createRecycledActor(
    getActorType(29), 0, 0, 0
)
setValueForScene(
    save.SceneEvents_n, "_MonsterHPtotal",
    save.PixelHelperActor[0].ActorEvents_29._MonsterHPtotal
)
this._HeightofMonster = save.PixelHelperActor[0].ActorEvents_29._HeightofMonster
this._HProcksUsed = 0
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
this._dummyList.push(2)
this._dummyList.push(4)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(3)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(2)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(5)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(4)
save.NodeNeighbors.push(this._dummyList)
save.NodeNeighborType = []
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(2)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
save.NodeNeighborConnectorX = []
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._CustomNumbList = []
this._CustomNumbList.push(0)
save.NodeX[0] = 835
save.NodeX[1] = 768
save.NodeX[2] = 702
save.NodeX[3] = 15
save.NodeX[4] = 1289
save.NodeX[5] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] + 22
save.NodeLength[0] = 1216
save.NodeLength[1] = 1276
save.NodeLength[2] = 1344
save.NodeLength[3] = 1400
save.NodeLength[4] = 1400
save.NodeLength[5] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] + 22
save.NodeY[0] = 513
save.NodeY[1] = 571
save.NodeY[2] = 628
save.NodeY[3] = 687
save.NodeY[4] = 546
save.NodeY[5] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1] + 77
this._MonsterAlive = []
save.MonsterWillDie.push(0)
save.MonsterAlive.push(1)
CreateMonster("BossPart", 3, 143)
AddStatusToMonster(
    "StatusBlockFull",
    getLastCreatedActor(), 360000
)
CreateMonster("BossPart", 3, 278)
AddStatusToMonster(
    "StatusBlockFull",
    getLastCreatedActor(), 360000
)
CreateMonster("BossPart", 3, 409)
AddStatusToMonster(
    "StatusBlockFull",
    getLastCreatedActor(), 360000
)
CreateMonster("BossPart", 3, 500)
AddStatusToMonster(
    "StatusBlockFull",
    getLastCreatedActor(), 360000
)
save.DummyNumber = ArbitraryCode("PlayerMoveMapsYOU")
save.DummyNumber = ArbitraryCode("MakeNewPlayerMap")
this._Ycamera = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1]
this._Xcamera = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0]
Script.engine.moveCamera(this._Xcamera, this._Ycamera)
save.dummyMonsterNODE = 4
save.OptionsList[6] = this._Xcamera
save.OptionsList[6] -= 24
t = save.PlayerMoveMaps[2]
s = str(save.UserInfo[0])
t[s] = save.dummyMonsterNODE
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
t = save.OtherPlayers
s = str(save.UserInfo[0])
t[s] = getLastCreatedActor()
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
getLastCreatedActor().makeAlwaysSimulate()
this._OffscreenPortals.push(getLastCreatedActor())
this._OffscreenPortals.push(addImgInst("PortalArrow1.png"))
bringImageBack(this._OffscreenPortals[1])
setOrderForImage(
    this._OffscreenPortals[1],
    getOrderForImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[0]) - 1
)
this._OffscreenPortals.push(0)
this._OffscreenPortals.push(new BitmapWrapper(new Bitmap(getImageForActor(this._OffscreenPortals[0]))))
bringImageBack(this._OffscreenPortals[3])
setOrderForImage(
    this._OffscreenPortals[3],
    getOrderForImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[0]) - 1
)
this._PortalOffscreenShown.push(0)
getActor(1).sendToBack()
getActor(2).sendToBack()
t = cache.DNSM
t.BossDmgValuesZ = CustomLists.BossDetails[2][round(4 + save.BossInfo[2][0])]
this._PossibleAttacks = []
this._PossibleAttacks.push(0)
this._PossibleAttacks.push(1)
this._PossibleAttacks.push(2)
this._PossibleAttacks.push(3)
this._PossibleAttacks.push(4)
this._PossibleAttacks.push(5)
this._PossibleAttacks.push(8)
this._PossibleAttacks.push(9)
runLater(200, null):
    this._customEvent_NewAttackG()
this.addListener(
    getRegion(0).whenMousedOver,
    v(this, this._event_Portal1)
)
runPeriodically(
    200,
    v(this, this._event_EveryNsecs), null
)
```

**Uses:** `AddStatusToMonster`, `ArbitraryCode`, `CreateMonster`, `NetworkMove`, `ServerName`, `_customEvent_NewAttackG`, `addImgInst`, `addListener`, `getX`, `makeAlwaysSimulate`, `moveCamera`, `push`, `sendToBack`, `setX`, `setY`, `v`  
**Reads:** `BossHP`, `BossInfo`, `CurrentMap`, `CustomLists`, `DNSM`, `DamagePixels`, `DummyNumber`, `DummyText`, `FamilyValuesMap`, `ItemGetPixelQueue`, `KillsLeft2Advance`, `MapMonstersList`, `MenuType2`, `MenuType2TabSelected`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterWillDie`, `MonstersOnScreen`, `NodeLength`, `NodeNeighborConnectorX`, `NodeNeighborType`, `NodeNeighbors`, `NodeX`, `NodeY`, `OptionsList`, `OtherPlayers`, `PixelHelperActor`, `Platforms`, `Player`, `PlayerMoveMaps`, `SceneEvents_n`, `UserInfo`, `dummyActor`, `dummyMonsterNODE`  
