# SceneEvents_22

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `RandostuffLANG[*][15]`, `RandostuffLANG[*][16]`, `RandostuffLANG[*][17]`, `RandostuffLANG[*][18]`, `RandostuffLANG[*][19]`, `RandostuffLANG[*][20]`, `RandostuffLANG[*][21]`, `RandostuffLANG[*][22]`, `RandostuffLANG[*][23]`, `RandostuffLANG[*][24]`, `RandostuffLANG[*][25]`, `RandostuffLANG[*][26]`, `RandostuffLANG[*][27]`, `RandostuffLANG[*][28]`

```python
UserInfo_entry = str(save.UserInfo[0])
fadeSoundOnChannel(0, 1, 0)
runLater(300, null):
    PlaySound("aRecordSc")
this._CutsceneXoff = 0
runLater(100, null):
    save.MenuType = 0
this._ImgInstList = []
this._ImgInstList.push(addImgInst("neonsignG.png"))
this._ImgInstList.push(addImgInst("neonsignR.png"))
this._ImgInstList.push(addImgInst("neonsignB.png"))
this._ImgInstList.push(addImgInst("MassJoke1.png"))
this._ImgInstList.push(addImgInst("MassJoke2.png"))
this._ImgInstList.push(addImgInst("Boss4A.png"))
AdjustImgInst("width", this._ImgInstList[5], 200)
AdjustImgInst("height", this._ImgInstList[5], 200)
runLater(20, null):
    attachImageToActor(
        this._ImgInstList[5],
        getActor(2), 298, -317, 1
    )
    bringImageToFront(this._ImgInstList[5])
setOriginForImage(
    this._ImgInstList[0],
    round(this._ImgInstList[0].get_width() / Engine.SCALE / Engine.SCALE),
    round(this._ImgInstList[0].get_height() / Engine.SCALE / Engine.SCALE)
)
setOriginForImage(
    this._ImgInstList[1],
    round(this._ImgInstList[1].get_width() / Engine.SCALE / Engine.SCALE),
    round(this._ImgInstList[1].get_height() / Engine.SCALE / Engine.SCALE)
)
setOriginForImage(
    this._ImgInstList[2],
    round(this._ImgInstList[2].get_width() / Engine.SCALE / Engine.SCALE),
    round(this._ImgInstList[2].get_height() / Engine.SCALE / Engine.SCALE)
)
runLater(200, null):
    attachImageToActor(
        this._ImgInstList[0],
        getActor(2), 263, -6, 2
    )
    bringImageToBack(this._ImgInstList[0])
    attachImageToActor(
        this._ImgInstList[1],
        getActor(2), 274, -44, 2
    )
    bringImageToBack(this._ImgInstList[1])
    attachImageToActor(
        this._ImgInstList[2],
        getActor(2), 305, -17, 2
    )
    bringImageToBack(this._ImgInstList[2])
    GrowImgInstREAL(this._ImgInstList[0], 0, 0, 0, "RepositionImgInst_BotRight")
    GrowImgInstREAL(this._ImgInstList[1], 0, 0, 0, "RepositionImgInst_BotRight")
    GrowImgInstREAL(this._ImgInstList[2], 0, 0, 0, "RepositionImgInst_BotRight")
save.Platforms[0] = 0
save.Platforms[1] = 20
getActor(2).setX(0)
getActor(2).setY(375)
getActor(1).setY(-150)
save.DummyText = "TrueOrigin"
createRecycledActor(
    getActorType(69), 0, 0, 0
)
save.DummyText = "CameraOrigin"
createRecycledActor(
    getActorType(69), 0, 0, 0
)
getLastCreatedActor().makeAlwaysSimulate()
save.SceneEvents_n = "SceneEvents_22"
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemies", 0
)
this._LastMap = save.CurrentMap
save.CurrentMap = 22
s = ArbitraryCode("LevelReqPortals")
save.DummyNumber = s
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemiesTEMP", 0
)
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemies", 0
)
for s in range(floor(save.CurrentMap)): # walks save.MonstersOnScreen[0..floor(save.CurrentMap) - 1]
    setValueForScene(
        save.SceneEvents_n, "_NumberOfEnemies",
        getValueForScene(
            save.SceneEvents_n, "_NumberOfEnemies"
        )
        + save.MonstersOnScreen[s]
    )
setValueForScene(
    save.SceneEvents_n, "_DefaultExpType", 0
)
this._NumberOfNodes = 1
setValueForScene(
    save.SceneEvents_n, "_NumberOfNodes", this._NumberOfNodes
)
save.ItemGetPixelQueue = []
save.MenuType2TabSelected = 0
save.MenuType2 = 0
setValueForScene(
    save.SceneEvents_n, "_PortalsXY", []
)
this._dummyList = []
this._dummyList.push(10)
this._dummyList.push(318)
getValueForScene(save.SceneEvents_n, "_PortalsXY").push(this._dummyList)
createRecycledActor(
    getActorType(29), 0, 0, 0
)
this._HeightofMonster = []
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
save.NodeNeighbors.push(this._dummyList)
save.NodeNeighborType = []
this._dummyList = []
this._dummyList.push(3)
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
save.NodeNeighborConnectorX.push(this._dummyList)
save.NodeX[0] = 0
save.NodeX[1] = 162
save.NodeLength[0] = 150
save.NodeLength[1] = 162
save.NodeY[0] = 395
save.NodeY[1] = 395
this._MonsterAlive = []
save.MonsterWillDie.push(0)
save.MonsterAlive.push(1)
save.dummyMonsterID = 1
save.MonsterWillDie.push(0)
save.MonsterAlive.push(1)
save.DummyNumber = 0
save.dummyMonsterTYPE = "behemoth"
save.dummyMonsterNODE = 1
s = getActorType(1)
temp = 9 + save.NodeY[floor(save.dummyMonsterNODE)]
i = save.MonsterDefinitionsGET
temp -= i[save.dummyMonsterTYPE].HeightOfMonster
i = save.MonsterDefinitionsGET
createRecycledActor(
    s, 530, temp
    + (i[save.dummyMonsterTYPE].HeightOfMonster - 50) / 2, 0
)
save.MapMonstersList.push(getLastCreatedActor())
s = save.MonsterHP
i = save.MonsterDefinitionsGET
s[1] = i[save.dummyMonsterTYPE].MonsterHPTotal
save.MonsterAlive[1] = 0
if save.MonsterRespawnTime[floor(1 + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies"))] <= 0:
    save.MonsterAlive[1] = 1
save.DummyNumber = ArbitraryCode("PlayerMoveMapsYOU")
save.DummyNumber = ArbitraryCode("MakeNewPlayerMap")
save.dummyMonsterNODE = 0
save.OptionsList[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] + 51
save.OptionsList[6] -= 24
i = save.PlayerMoveMaps[2]
r = UserInfo_entry
i[r] = save.dummyMonsterNODE
save.DummyText = UserInfo_entry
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
i = save.OtherPlayers
r = UserInfo_entry
i[r] = getLastCreatedActor()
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
save.dummyActor = []
save.dummyActor.push(-1)
save.dummyActor.push(0)
save.dummyActor.push(0)
createRecycledActor(
    getActorType(47), 10, 318, 2
)
this._HeightofMonster.push(getLastCreatedActor())
s = []
i = Engine.engine
save.dummyActor = s
save.dummyActor.push(0)
save.dummyActor.push(1)
save.dummyActor.push(0)
createRecycledActor(
    getActorType(47), 900, 318, 2
)
this._HeightofMonster.push(getLastCreatedActor())
getActor(2).sendToBack()
getActor(1).sendToBack()
this._dummyList2 = []
this._dummyList2.push(7)
this._dummyList2.push(328)
this._dummyList2.push(124)
this._dummyList2.push(138)
this._dummyList2.push("Epic_Gamer")
this._dummyList2.push("Massive_Troll")
this._dummyList2.push(1)
this._dummyList2.push(0)
this._dummyList2.push(1)
this._dummyList2.push(0)
this._dummyList2.push(1)
this._dummyList2.push(0)
this._dummyList2.push(0)
this._dummyList2.push(0)
this._dummyList2.push(0)
this._dummyList2.push(1)
this._dummyList2.push(0)
this._dummyList2.push(0)
this._dummyList2.push(0)
this._dummyList2.push(1)
this._dummyList3 = []
runLater(25250, null):
    if this._ScreenTaps < 3:
        this._CutsceneXoff = -100
        n = this.attributeTweens._CutsceneXoff
        if null == n:
            (n = new TweenFloat()).doOnUpdate():
                this._CutsceneXoff = n.value
            this.attributeTweens._CutsceneXoff = n
        n.tween(this._CutsceneXoff, 0, Easing.quadOut, 700)
        PlaySound("aSword1")
    this._ScreenTaps = 3
if Language() >= 0:
    this._dummyList3.push(CustomLists.RandostuffLANG[floor(Language())][15])
else:
    this._dummyList3.push("Look_how_small_you_are..._and_cute_lol")
this._dummyList3.push(3.3)
if Language() >= 0:
    this._dummyList3.push(CustomLists.RandostuffLANG[floor(Language())][16])
else:
    this._dummyList3.push("I_wont_be_intimidated_by_a_demon_like_you!_Wait..._did_you_just_call_me_cute?_What??")
this._dummyList3.push(4.4 + this._dummyList3[1])
if Language() >= 0:
    this._dummyList3.push(CustomLists.RandostuffLANG[floor(Language())][17])
else:
    this._dummyList3.push("...you_know_I'm_right_lol")
this._dummyList3.push(2.6 + this._dummyList3[3])
if Language() >= 0:
    this._dummyList3.push(CustomLists.RandostuffLANG[floor(Language())][18])
else:
    this._dummyList3.push("Ok_fine,_but_you're_the_final_boss_sooooo_uh,_I_hope_you're_ready_to_be_defeated!")
this._dummyList3.push(4.8 + this._dummyList3[5])
if Language() >= 0:
    this._dummyList3.push(CustomLists.RandostuffLANG[floor(Language())][19])
else:
    this._dummyList3.push("Nope,_it's_down_the_hole_for_you_buddy._No_fighting_today.")
this._dummyList3.push(3.5 + this._dummyList3[7])
if Language() >= 0:
    this._dummyList3.push(CustomLists.RandostuffLANG[floor(Language())][20])
else:
    this._dummyList3.push("What_do_you_mean?_You're_RIGHT_there,_and_I've_got_this_mega_axe,_lets_FIGHT!!!")
this._dummyList3.push(5.8 + this._dummyList3[9])
if Language() >= 0:
    this._dummyList3.push(CustomLists.RandostuffLANG[floor(Language())][21])
else:
    this._dummyList3.push("Oh...")
this._dummyList3.push(2 + this._dummyList3[11])
if Language() >= 0:
    this._dummyList3.push(CustomLists.RandostuffLANG[floor(Language())][22])
else:
    this._dummyList3.push("This_is_just_a_cutscene,_I_see.")
this._dummyList3.push(4.5 + this._dummyList3[13])
if Language() >= 0:
    this._dummyList3.push(CustomLists.RandostuffLANG[floor(Language())][23])
else:
    this._dummyList3.push("Can_I_just_chill_here_a_bit?")
this._dummyList3.push(2.7 + this._dummyList3[15])
if Language() >= 0:
    this._dummyList3.push(CustomLists.RandostuffLANG[floor(Language())][24])
else:
    this._dummyList3.push("Uh,_no,_you_gotta_go.")
this._dummyList3.push(2.5 + this._dummyList3[17])
if Language() >= 0:
    this._dummyList3.push(CustomLists.RandostuffLANG[floor(Language())][25])
else:
    this._dummyList3.push("Oh,_you're_gonna_crush_me_huh?_Pfft_I_bet_it_doesn't_even_weigh_a_lot...")
this._dummyList3.push(4.9 + this._dummyList3[19])
if Language() >= 0:
    this._dummyList3.push(CustomLists.RandostuffLANG[floor(Language())][26])
else:
    this._dummyList3.push("Huh._Looks_like_you_were_right_all_along,_guess_it's_down_the_hole_for_me!")
this._dummyList3.push(5.2 + this._dummyList3[21])
runLater(1000 * (6.6 + this._dummyList3[21]), null):
    recycleActor(getLastCreatedActor())
if Language() >= 0:
    this._dummyList3.push(CustomLists.RandostuffLANG[floor(Language())][27])
else:
    this._dummyList3.push("Game_START?_NOOOOOOOOooooooooo.....")
this._dummyList3.push(3.6 + this._dummyList3[23])
if Language() >= 0:
    this._dummyList3.push(CustomLists.RandostuffLANG[floor(Language())][28])
else:
    this._dummyList3.push("Hehehe,_got_'em_\\")
this._dummyList3.push(4 + this._dummyList3[25])
this._MouseClickX = 0
runLater(2600, null) given t:
    this._DummyTexto = str(DialogueETC(str(this._dummyList2[floor(4 + this._dummyList2[6])]), str(this._dummyList3[0]), this._dummyList2[floor(2
      * this._dummyList2[6])], this._dummyList2[floor(2
      * this._dummyList2[6] + 1)]))
    this._MouseClickX += 1
    for index in range(ceil(len(str(this._dummyList3[0])) / 4)):
        runLater(1000 * (0.2 * randomFloatBetween(0, 1) + 0.01 + 0.1 * index), null):
            PlaySound("aNPC1")
i = 0
while i < 13:
    s = [i++]
    runLater(1000 * (2.6 + this._dummyList3[2 * s[0] + 1]), null) with i = s given n:
        if i[0] != 11:
            recycleActor(getLastCreatedActor())
            this._DummyTexto = str(DialogueETC(str(this._dummyList2[floor(4 + this._dummyList2[i[0] + 1 + 6])]), str(this._dummyList3[2
              * (i[0] + 1)]), this._dummyList2[floor(2
              * this._dummyList2[i[0] + 1
              + 6])], this._dummyList2[floor(2
              * this._dummyList2[i[0] + 1
              + 6] + 1)]))
            if "Massive_Troll" == this._dummyList2[floor(4 + this._dummyList2[i[0] + 1 + 6])]:
                this._DummyDistance = i[0]
                for index2 in range(ceil(len(str(this._dummyList3[floor(2 * (this._DummyDistance + 1))])) / 4)):
                    runLater(1000 * (0.2 * randomFloatBetween(0, 1)
                      + 0.01 + 0.1 * index2), null):
                        PlaySound("aNPC1")
            else:
                this._DummyDistance = i[0]
                for index3 in range(ceil(len(str(this._dummyList3[floor(2 * (this._DummyDistance + 1))])) / 4)):
                    runLater(1000 * (0.15 * randomFloatBetween(0, 1)
                      + 0.01 + 0.1 * index3), null):
                        PlaySound("aNPC2")
        else:
            this._DummyTexto = str(DialogueETC(str(this._dummyList2[floor(4 + this._dummyList2[i[0] + 1 + 6])]), str(this._dummyList3[2
              * (i[0] + 1)]), 100 + this._dummyList2[floor(2
              * this._dummyList2[i[0] + 1
              + 6])], -10 + this._dummyList2[floor(2
              * this._dummyList2[i[0] + 1
              + 6] + 1)]))
            getLastCreatedActor().moveBy(
                0, 55, 3.8, Easing.linear
            )
            runLater(2100, null):
                getLastCreatedActor().fadeTo(
                    0, 1.5, Easing.linear
                )
            this._DummyDistance = i[0]
            for index4 in range(ceil(len(str(this._dummyList3[floor(2 * (this._DummyDistance + 1))])) / 6)):
                runLater(1000 * (0.2 * randomFloatBetween(0, 1)
                  + 0.01 + 0.1 * index4), null):
                    PlaySound("aNPC2")
        this._MouseClickX += 1
runLater(1000 * (2.6 + (this._dummyList3[3] + -0.8)), null):
    pass
runLater(100, null):
    this._HeightofMonster[0].fadeTo(0, 1.95, Easing.linear)
    this._HeightofMonster[1].fadeTo(0, 1.95, Easing.linear)
this._ImgInstList[0].set_alpha(0)
spinImageTo(this._ImgInstList[0], -240, 0.05, Easing.linear)
this._ImgInstList[1].set_alpha(0)
spinImageTo(this._ImgInstList[1], -240, 0.05, Easing.linear)
this._ImgInstList[2].set_alpha(0)
spinImageTo(this._ImgInstList[2], -240, 0.05, Easing.linear)
runLater(1000 * (2.6 + (this._dummyList3[7] + -1.2)), null):
    this._ImgInstList[0].set_alpha(1)
    spinImageBy(this._ImgInstList[0], -120, 1, Easing.elasticOut)
    PlaySound("aSword3")
runLater(1000 * (2.6 + (this._dummyList3[15] + -2.2)), null):
    this._ImgInstList[1].set_alpha(1)
    spinImageBy(this._ImgInstList[1], -120, 1, Easing.elasticOut)
    PlaySound("aSword3")
runLater(1000 * (2.6 + (this._dummyList3[23] + -0.9)), null):
    this._ImgInstList[2].set_alpha(1)
    spinImageBy(this._ImgInstList[2], -120, 1, Easing.elasticOut)
    PlaySound("aSword3")
fadeImageTo(this._ImgInstList[3], 0, 0.1, Easing.linear)
runLater(1000 * (3.7 + (this._dummyList3[19] + -4.5)), null):
    attachImageToHUD(this._ImgInstList[3], 46, 152)
    fadeImageTo(this._ImgInstList[3], 1, 0.7, Easing.linear)
runLater(1000 * (4.6 + (this._dummyList3[21] + -3)), null):
    attachImageToHUD(this._ImgInstList[4], 46, 152)
    PlaySound("aMagicEff4")
runLater(1000 * (3.6 + (this._dummyList3[21] + -2.3)), null):
    pass
runLater(1000 * (2.6 + (this._dummyList3[11] + -1.4)), null):
    pass
runLater(1000 * (8.6 + this._dummyList3[21] - 2), null) given e:
    if save.MenuType == 0
        or save.MenuType == 6
        and save.PixelHelperActor[1].ActorEvents_116._AttackQty == 0:
        e = save.PlayerMoveMaps[0]
        if e[UserInfo_entry] != 0:
            e = save.PlayerMoveMaps[0]
            if e[UserInfo_entry] != 1:
                e = save.PlayerMoveMaps[0]
                if e[UserInfo_entry] != 2:
                    e = save.PlayerMoveMaps[0]
                    e = e[UserInfo_entry] == 5
                else:
                    e = true
            else:
                e = true
        else:
            e = true
        if e:
            e = save.PlayerMoveMaps[0]
            e[UserInfo_entry] = 5
            e = save.PlayerMoveMaps[1]
            e[UserInfo_entry] = 0
            e = save.PlayerMoveMaps[2]
            e[UserInfo_entry] = 1
            save.PixelHelperActor[10].enableActorDrawing()
            save.PixelHelperActor[10].setX(168)
            save.PixelHelperActor[10].setY(334)
            save.PortalSelectedArrow = 2
            save.BlockMovement = 0
            runLater(30, null):
                save.PortalSelectedArrow = 1
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_Click)
)
this.addListener(
    Script.engine.whenDrawing,
    v(this, this._event_Drawing)
)
```

**Uses:** `AdjustImgInst`, `ArbitraryCode`, `DialogueETC`, `GrowImgInstREAL`, `Language`, `PlaySound`, `addImgInst`, `addListener`, `doOnUpdate`, `enableActorDrawing`, `fadeTo`, `get_height`, `get_width`, `makeAlwaysSimulate`, `moveBy`, `push`, `sendToBack`, `setX`, `setY`, `set_alpha`, `tween`, `v`  
**Reads:** `BlockMovement`, `CurrentMap`, `CustomLists`, `DamagePixels`, `DummyNumber`, `DummyText`, `ItemGetPixelQueue`, `MapMonstersList`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterRespawnTime`, `MonsterWillDie`, `MonstersOnScreen`, `NodeLength`, `NodeNeighborConnectorX`, `NodeNeighborType`, `NodeNeighbors`, `NodeX`, `NodeY`, `OptionsList`, `OtherPlayers`, `PixelHelperActor`, `Platforms`, `Player`, `PlayerMoveMaps`, `PortalSelectedArrow`, `SceneEvents_n`, `UserInfo`, `dummyActor`, `dummyMonsterID`, `dummyMonsterNODE`, `dummyMonsterTYPE`  
