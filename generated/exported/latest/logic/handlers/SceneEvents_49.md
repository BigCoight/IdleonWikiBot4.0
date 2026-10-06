# SceneEvents_49

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `BossDetails[1][*]`, `BossDetails[1][2][*]`

```python
save.BossHP = save.BossInfo[1][1]
t = save.MonsterDefinitionsGET.EfauntArm
t.ExpGiven = round(
    0.113
    * CustomLists.BossDetails[1][2][floor(save.BossInfo[0][0])]
)
t = save.MonsterDefinitionsGET.EfauntArm
t.Defence = save.BossInfo[1][2]
t = save.MonsterDefinitionsGET.BossPart
t.Defence = save.BossInfo[1][2]
for t in range(100):
    runLater(1000 * (0.1 + 0.1 * t), null) given e:
        e = save.MonsterDefinitionsGET.EfauntArm
        e.Defence = save.BossInfo[1][2]
        e = save.MonsterDefinitionsGET.BossPart
        e.Defence = save.BossInfo[1][2]
save.KillsLeft2Advance[66][0] = 1
save.Platforms[0] = 2
save.Platforms[1] = 51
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
this._SceneEventsn = "SceneEvents_49"
this._PlayerNodeTemp = 0
this._FadeRockWall = 0
this._CastBlock = 0
this._ArmAlive = []
this._ArmAlive.push(1)
this._ArmAlive.push(1)
this._ArmAlive.push(1)
this._ArmAlive.push(1)
this._ArmAlive.push(1)
this._ArmAlive.push(1)
save.CurrentMap = 66
save.SceneEvents_n = "SceneEvents_49"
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
this._NumberOfNodes = 12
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
this._dummyList.push(1329)
this._dummyList.push(352)
this._dummyList.push(16)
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
this._dummyList.push(3)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(2)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(4)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(5)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(2)
this._dummyList.push(7)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
this._dummyList.push(6)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(5)
this._dummyList.push(8)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(4)
this._dummyList.push(9)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(6)
this._dummyList.push(11)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(7)
this._dummyList.push(10)
this._dummyList.push(16)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(9)
this._dummyList.push(11)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(8)
this._dummyList.push(10)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(15)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
this._dummyList.push(12)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(4)
this._dummyList.push(12)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(12)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(9)
save.NodeNeighbors.push(this._dummyList)
save.NodeNeighborType = []
this._dummyList = []
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(1)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(1)
this._dummyList.push(2)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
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
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
save.NodeNeighborConnectorX = []
this._dummyList = []
this._dummyList.push(317)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(317)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(1232)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(382)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1232)
this._dummyList.push(1195)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(382)
this._dummyList.push(590)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1195)
this._dummyList.push(990)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(990)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(590)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(802)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(802)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
save.NodeX[0] = 240
save.NodeX[1] = 1025
save.NodeX[2] = 1260
save.NodeX[3] = 260
save.NodeX[4] = 1061
save.NodeX[5] = 261
save.NodeX[6] = 306
save.NodeX[7] = 1033
save.NodeX[8] = 192
save.NodeX[9] = 936
save.NodeX[10] = 798
save.NodeX[11] = 556
save.NodeX[12] = 715
save.NodeX[13] = 555
save.NodeX[14] = 890
save.NodeX[15] = 752
save.NodeX[16] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] + 22
save.NodeLength[0] = 519
save.NodeLength[1] = 1267
save.NodeLength[2] = 1332
save.NodeLength[3] = 559
save.NodeLength[4] = 1284
save.NodeLength[5] = 332
save.NodeLength[6] = 632
save.NodeLength[7] = 1252
save.NodeLength[8] = 644
save.NodeLength[9] = 1398
save.NodeLength[10] = 1039
save.NodeLength[11] = 805
save.NodeLength[12] = 892
save.NodeLength[13] = 707
save.NodeLength[14] = 1053
save.NodeLength[15] = 850
save.NodeLength[16] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] + 22
save.NodeY[0] = 138
save.NodeY[1] = 130
save.NodeY[2] = 182
save.NodeY[3] = 244
save.NodeY[4] = 236
save.NodeY[5] = 299
save.NodeY[6] = 333
save.NodeY[7] = 334
save.NodeY[8] = 428
save.NodeY[9] = 428
save.NodeY[10] = 638
save.NodeY[11] = 630
save.NodeY[12] = 179
save.NodeY[13] = 201
save.NodeY[14] = 205
save.NodeY[15] = 154
save.NodeY[16] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1] + 77
this._MonsterAlive = []
save.MonsterWillDie.push(0)
save.MonsterAlive.push(1)
CreateMonster(
    "EfauntArm", 0,
    save.NodeLength[0] + -25
)
getLastCreatedActor().ActorEvents_1._MonsterHPtot = 0.2 * save.BossHP
save.MonsterHP[floor(getLastCreatedActor().ActorEvents_1._MonsterID)] = 0.2
  * save.BossHP
CreateMonster(
    "EfauntArm", 3,
    save.NodeLength[3] + -25
)
getLastCreatedActor().ActorEvents_1._MonsterHPtot = 0.13 * save.BossHP
save.MonsterHP[floor(getLastCreatedActor().ActorEvents_1._MonsterID)] = 0.13
  * save.BossHP
CreateMonster(
    "EfauntArm", 6,
    save.NodeLength[6] + -25
)
getLastCreatedActor().ActorEvents_1._MonsterHPtot = 0.15 * save.BossHP
save.MonsterHP[floor(getLastCreatedActor().ActorEvents_1._MonsterID)] = 0.15
  * save.BossHP
CreateMonster(
    "EfauntArm", 1,
    save.NodeX[1] + -68
)
getLastCreatedActor().ActorEvents_1._MonsterHPtot = 0.17 * save.BossHP
save.MonsterHP[floor(getLastCreatedActor().ActorEvents_1._MonsterID)] = 0.17
  * save.BossHP
CreateMonster(
    "EfauntArm", 4,
    save.NodeX[4] + -68
)
getLastCreatedActor().ActorEvents_1._MonsterHPtot = 0.15 * save.BossHP
save.MonsterHP[floor(getLastCreatedActor().ActorEvents_1._MonsterID)] = 0.15
  * save.BossHP
CreateMonster(
    "EfauntArm", 7,
    save.NodeX[7] + -68
)
getLastCreatedActor().ActorEvents_1._MonsterHPtot = 0.13 * save.BossHP
save.MonsterHP[floor(getLastCreatedActor().ActorEvents_1._MonsterID)] = 0.13
  * save.BossHP
CreateMonster("BossPart", 12, 775)
AddStatusToMonster(
    "StatusBlockFull",
    getLastCreatedActor(), 360000
)
save.DummyNumber = ArbitraryCode("PlayerMoveMapsYOU")
save.DummyNumber = ArbitraryCode("MakeNewPlayerMap")
this._Ycamera = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1]
this._Xcamera = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0]
Script.engine.moveCamera(this._Xcamera, this._Ycamera)
save.dummyMonsterNODE = 9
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
t.BossDmgValuesZ = CustomLists.BossDetails[1][round(4 + save.BossInfo[1][0])]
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
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_Click)
)
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_Updating)
)
```

**Uses:** `AddStatusToMonster`, `ArbitraryCode`, `CreateMonster`, `NetworkMove`, `ServerName`, `_customEvent_NewAttackG`, `addImgInst`, `addListener`, `getX`, `makeAlwaysSimulate`, `moveCamera`, `push`, `sendToBack`, `setX`, `setY`, `v`  
**Reads:** `BossHP`, `BossInfo`, `CurrentMap`, `CustomLists`, `DNSM`, `DamagePixels`, `DummyNumber`, `DummyText`, `FamilyValuesMap`, `ItemGetPixelQueue`, `KillsLeft2Advance`, `MapMonstersList`, `MenuType2`, `MenuType2TabSelected`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterWillDie`, `MonstersOnScreen`, `NodeLength`, `NodeNeighborConnectorX`, `NodeNeighborType`, `NodeNeighbors`, `NodeX`, `NodeY`, `OptionsList`, `OtherPlayers`, `PixelHelperActor`, `Platforms`, `Player`, `PlayerMoveMaps`, `SceneEvents_n`, `UserInfo`, `dummyActor`, `dummyMonsterNODE`  
