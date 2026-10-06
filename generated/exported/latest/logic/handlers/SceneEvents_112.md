# SceneEvents_112

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `BossDetails[2][*]`

```python
if save.BossInfo[4][0] == 0:
    i = 100 * save.BossInfo[4][1]
elif save.BossInfo[4][0] == 1:
    i = 2500 * save.BossInfo[4][1]
else:
    i = 1000000 * save.BossInfo[4][1]
save.BossHP = i
t = save.MonsterDefinitionsGET.EfauntArm
t.Defence = save.BossInfo[4][2]
t = save.MonsterDefinitionsGET.BossPart
t.Defence = save.BossInfo[4][2]
for t in range(100):
    runLater(1000 * (0.1 + 0.1 * t), null) given e:
        e = save.MonsterDefinitionsGET.EfauntArm
        e.Defence = save.BossInfo[4][2]
        e = save.MonsterDefinitionsGET.BossPart
        e.Defence = save.BossInfo[4][2]
this._STUFF = []
this._STUFF.push(0)
this._STUFF.push(0)
save.Tasks[1][3][6]
this._STUFF.push(0)
this._STUFF.push(0)
this._STUFF.push(0)
if save.Tasks[1][3][6] > 2.5:
    this._STUFF.push(5)
else:
    this._STUFF.push(0)
this._STUFF.push(0)
this._STUFF.push(0)
this._STUFF.push(null)
this._STUFF.push(0)
this._STUFF.push(0)
this._STUFF.push(0)
runLater(20, null) given t:
    if save.BossInfo[4][0] == 0:
        this._STUFF[1] = addImgInst("Boss5A.png")
    elif save.BossInfo[4][0] == 1:
        this._STUFF[1] = addImgInst("Boss5B.png")
    else:
        this._STUFF[1] = addImgInst("Boss5C.png")
    if Engine.SCALE == 1:
        attachImageToActor(
            this._STUFF[1],
            save.OriginPixelActor[6], 600, 375, 2
        )
    else:
        attachImageToActor(
            this._STUFF[1],
            save.OriginPixelActor[6], 675, 452, 2
        )
    GrowImgInstREAL(this._STUFF[1], 1, 1, 1, "OriginBotCenter")
    AdjustImgInst("width", this._STUFF[1], 150)
    AdjustImgInst("height", this._STUFF[1], 150)
    GrowImgInstREAL(this._STUFF[1], 153, 147, 2.5, "Normal Out")
    runLater(2300, null):
        GrowImgInstREAL(this._STUFF[1], 148.5, 151.5, 1, "none")
    runPeriodically(3700, null) given t:
        GrowImgInstREAL(this._STUFF[1], 153, 147, 2.5, "Normal Out")
        runLater(2500, null):
            GrowImgInstREAL(this._STUFF[1], 148.5, 151.5, 1.15, "none")
runLater(3000, null) given t:
    if save.BossInfo[4][0] == 0:
        runPeriodically(4000, null):
            this._dummytexto = "NormalMob"
            this._customEvent_AttackBoss()
    elif save.BossInfo[4][0] == 1:
        runPeriodically(1500, null):
            this._dummytexto = "NormalMob"
            this._customEvent_AttackBoss()
    else:
        runPeriodically(750, null):
            this._dummytexto = "NormalMob"
            this._customEvent_AttackBoss()
save.KillsLeft2Advance[114][0] = 1
save.Platforms[0] = 2
save.Platforms[1] = 145
getActor(1).setX(0)
getActor(1).setY(0)
getActor(2).setY(-200)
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
this._SceneEventsn = "SceneEvents_112"
this._PlayerNodeTemp = 0
this._FadeRockWall = 0
this._CastBlock = 0
save.CurrentMap = 214
save.SceneEvents_n = "SceneEvents_112"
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
this._NumberOfNodes = 2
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
this._dummyList.push(140)
this._dummyList.push(586)
this._dummyList.push(1)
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
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
save.NodeNeighborConnectorX = []
this._dummyList = []
this._dummyList.push(248)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(248)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._CustomNumbList = []
this._CustomNumbList.push(0)
save.NodeX[0] = 5
save.NodeX[1] = 131
save.NodeX[2] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] + 22
save.NodeLength[0] = 1300
save.NodeLength[1] = 265
save.NodeLength[2] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] + 22
save.NodeY[0] = 560
save.NodeY[1] = 668
save.NodeY[2] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1] + 77
this._MonsterAlive = []
save.MonsterWillDie.push(0)
save.MonsterAlive.push(1)
runLater(40, null):
    CreateMonster("BossPart", 0, 641)
save.DummyNumber = ArbitraryCode("PlayerMoveMapsYOU")
save.DummyNumber = ArbitraryCode("MakeNewPlayerMap")
this._Ycamera = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1]
this._Xcamera = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0]
Script.engine.moveCamera(this._Xcamera, this._Ycamera)
save.dummyMonsterNODE = 1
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
save.dummyActor.push(0)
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
this._DeadDialogue = []
this._DeadDialogue.push("Aaaaarrggggghhgghgghhg....")
this._DeadDialogue.push("You_snuck_up_on_me..._in_my_own_dojo...")
this._DeadDialogue.push("Good_fight,_you_have_bested_me.")
this._DeadDialogue.push("You_cannot_kill_that_which_has_no_life...")
this._DeadDialogue.push("I_will_return,_just_as_strong_as_before.")
this._DeadDialogue.push("Defeated_by_a_mere_mortal...")
this._DeadDialogue.push("The_other_Divinities_don't_need_to_know_about_this...")
this._DeadDialogue.push("This_isn't_the_last_time_we_will_meet...")
this._DeadDialogue.push("The_Sixth_World_awaits,_whether_now_or_later_it_is_inevitable...")
this._DeadDialogue.push("You_stood_up_to_the_Divine_and..._lived...")
this._DeadDialogue.push("This_wretched_place_is_perfect_for_an_unfeeling_soul_like_yours...")
this._DeadDialogue.push("..._and_yet,_time_marches_on._You_too_will_succumb_to_a_greater_power_than_yourself.")
this._DeadDialogue.push("An_outcome_most_unpredictable,_and_yet_I_feel_as_though_you_have_greater_things_ahead...")
this._DeadDialogue.push("You_too_shall_meet_an_end_one_day...")
this._DeadDialogue.push("I've_been_dead_before,_what's_a_2nd_time_to_a_divinity_like_myself?")
this._DeadDialogue.push("It's_only_a_matter_of_time_before_I_add_your_skull_to_my_pile...")
this.addListener(
    getRegion(0).whenMousedOver,
    v(this, this._event_Portal1)
)
runPeriodically(
    250,
    v(this, this._event_EveryNsecs), null
)
```

**Uses:** `AdjustImgInst`, `ArbitraryCode`, `CreateMonster`, `GrowImgInstREAL`, `NetworkMove`, `ServerName`, `_customEvent_AttackBoss`, `addImgInst`, `addListener`, `getX`, `makeAlwaysSimulate`, `moveCamera`, `push`, `sendToBack`, `setX`, `setY`, `v`  
**Reads:** `BossHP`, `BossInfo`, `CurrentMap`, `CustomLists`, `DNSM`, `DamagePixels`, `DummyNumber`, `DummyText`, `FamilyValuesMap`, `ItemGetPixelQueue`, `KillsLeft2Advance`, `MapMonstersList`, `MenuType2`, `MenuType2TabSelected`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterWillDie`, `MonstersOnScreen`, `NodeLength`, `NodeNeighborConnectorX`, `NodeNeighborType`, `NodeNeighbors`, `NodeX`, `NodeY`, `OptionsList`, `OriginPixelActor`, `OtherPlayers`, `PixelHelperActor`, `Platforms`, `Player`, `PlayerMoveMaps`, `SceneEvents_n`, `Tasks`, `UserInfo`, `dummyActor`, `dummyMonsterNODE`  
