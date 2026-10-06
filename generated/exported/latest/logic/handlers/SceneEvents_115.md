# SceneEvents_115

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `SummonUPG[10][0]`, `SummonUPG[10][1]`, `SummonUPG[11][0]`, `SummonUPG[11][1]`, `SummonUPG[14][0]`, `SummonUPG[14][1]`, `SummonUPG[26][0]`, `SummonUPG[26][1]`, `SummonUPG[27][0]`, `SummonUPG[27][1]`, `SummonUPG[28][0]`, `SummonUPG[28][1]`, `SummonUPG[29][0]`, `SummonUPG[29][1]`, `SummonUPG[30][0]`, `SummonUPG[30][1]`, `SummonUPG[31][0]`, `SummonUPG[31][1]`, `SummonUPG[32][0]`, `SummonUPG[32][1]`, `SummonUPG[33][0]`, `SummonUPG[33][1]`, `SummonUPG[34][0]`, `SummonUPG[34][1]`, `SummonUPG[35][0]`, `SummonUPG[35][1]`, `SummonUPG[45][0]`, `SummonUPG[45][1]`, `SummonUPG[46][0]`, `SummonUPG[46][1]`, `SummonUPG[47][0]`, `SummonUPG[47][1]`, `SummonUPG[48][0]`, `SummonUPG[48][1]`, `SummonUPG[49][0]`, `SummonUPG[49][1]`, `SummonUPG[50][0]`, `SummonUPG[50][1]`, `SummonUPG[51][0]`, `SummonUPG[51][1]`, `SummonUPG[52][0]`, `SummonUPG[52][1]`, `SummonUPG[53][0]`, `SummonUPG[53][1]`, `SummonUPG[9][0]`, `SummonUPG[9][1]`

```python
s = len(save.FarmPlot)
for r in range(s): # walks save.FarmPlot[0..s - 1]
    if save.FarmPlot[r][2] < 0:
        save.FarmPlot[r][2] = 0
for r in range(3): # walks save.Lv0[16..18]
    if save.Lv0[16 + r] < 1:
        save.Lv0[16 + r] = 1
        s = save.PlayerDATABASE
        o = 0
        while o < len((s = keys(s))):
            g = s[o++]
            if save.PlayerDATABASE[str(g)].Lv0[16 + r] == 0:
                save.PlayerDATABASE[str(g)].Lv0[16 + r] = 1
runLater(10, null):
    save.DummyText3 = "Toucan3"
    createRecycledActor(
        getActorType(358), 2076, 734, 0
    )
runPeriodically(5000, null) given e:
    for index in range(len(save.FarmPlot)):
        if save.FarmPlot[index][5] > save.OptionsListAccount[219]:
            save.OptionsListAccount[219] = save.FarmPlot[index][5]
    if pow(2, save.OptionsListAccount[219]) >= 32
        and save.AchieveReg[355 = Lil' Overgrowth] != -1:
        Reg_ach_add_status(355, 10)
    elif pow(2, save.OptionsListAccount[219]) >= 1024
        and save.AchieveReg[356 = Major Overgrowth] != -1:
        Reg_ach_add_status(356, 10)
    elif pow(2, save.OptionsListAccount[219]) >= 8192
        and save.AchieveReg[357 = Unreal Overgrowth] != -1:
        Reg_ach_add_status(357, 10)
    elif save.FarmCrop[0] >= 10000 and save.AchieveReg[358 = Doctor Repellant] != -1:
        Reg_ach_add_status(358, 10)
    elif save.FarmCrop[44] >= 1000000 and save.AchieveReg[359 = Cob Enjoyer] != -1:
        Reg_ach_add_status(359, 10)
    elif len(save.FarmCrop) >= 30 and save.AchieveReg[360 = Science Undergrad] != -1:
        Reg_ach_add_status(360, 10)
    elif len(save.FarmCrop) >= 70 and save.AchieveReg[361 = Science Graduate] != -1:
        Reg_ach_add_status(361, 10)
    elif len(save.FarmCrop) >= 110 and save.AchieveReg[362 = Science Post Doc] != -1:
        Reg_ach_add_status(362, 10)
    elif FarmingStuffs("PlotOwned", 0, 0) >= 27
        and save.AchieveReg[365 = Big Time Land Owner] != -1:
        Reg_ach_add_status(365, 10)
    elif Ninja("FloorsUnlocked", 0, 0) >= 5
        and save.AchieveReg[366 = Ceramic Sneaking] != -1:
        Reg_ach_add_status(366, 10)
    elif Ninja("FloorsUnlocked", 0, 0) >= 12
        and save.AchieveReg[367 = Top Floor Sneaking] != -1:
        Reg_ach_add_status(367, 10)
    elif Ninja("ActionDisp", 6, 0) != 2
        and save.AchieveReg[368 = Untying Extraordinaire] != -1:
        Reg_ach_add_status(368, 10)
    elif save.Summon[4][2] >= 1 and save.AchieveReg[372 = Best Bloomie] != -1:
        Reg_ach_add_status(372, 10)
    elif save.Summon[4][4] >= 1 and save.AchieveReg[373 = Regalis My Beloved] != -1:
        Reg_ach_add_status(373, 10)
    elif save.PixelHelperActor[24].ActorEvents_623._GenINFO[143][9] >= 10
        and save.AchieveReg[375 = Summoning CM] != -1:
        Reg_ach_add_status(375, 10)
    elif save.PixelHelperActor[24].ActorEvents_623._GenINFO[143][9] >= 25
        and save.AchieveReg[376 = Summoning IM] != -1:
        Reg_ach_add_status(376, 10)
    elif save.PixelHelperActor[24].ActorEvents_623._GenINFO[143][9] >= 58
        and save.AchieveReg[377 = Summoning GM] != -1:
        Reg_ach_add_status(377, 10)
save.Summon[3][2] = max(1, save.Summon[3][2])
runLater(200, null) given e:
    Reg_ach_add_status(350, 10)
    runLater(3000, null) given e:
        for index2 in range(9):
            if save.StarSignProg[index2 + 54][1] != 1:
                break
            if index2 == 8:
                Reg_ach_add_status(379, 10)
runPeriodically(2000, null) given t:
    this._DN1 = 0
    for index3 in range(len(save.Ninja[104])):
        if save.Ninja[104][index3] >= 1:
            this._DN1 += 1
    if this._DN1 >= 5:
        Reg_ach_add_status(380, 10)
    if this._DN1 >= 14:
        Reg_ach_add_status(383, 10)
    if save.Ninja[104][11] == 2:
        Reg_ach_add_status(381, 10)
runPeriodically(3000, null):
    pass
runLater(1000, null) given e:
    for t in range(5):
        save.DummyNumber3 = 1
        save.DummyNumber4 = 0
        save.DummyNumber5 = if t == 0 then 13 else if t == 1 then 15 else if t == 2 then 16 else if t == 3 then 18 else 20
        t = save.PlayerDATABASE
        t = keys(t)
        i = len(t)
        n = 0
        while n < i:
            s = t[n++]
            if save.UserInfo[0] != s:
                if save.PlayerDATABASE[str(s)].Lv0[floor(save.DummyNumber5)] > save.DummyNumber3:
                    save.DummyNumber3 = save.PlayerDATABASE[str(s)].Lv0[floor(save.DummyNumber5)]
            elif save.Lv0[floor(save.DummyNumber5)] > save.DummyNumber3:
                r = Engine.engine
                save.DummyNumber3 = save.Lv0[floor(save.DummyNumber5)]
        t = save.PlayerDATABASE
        t = keys(t)
        i = len(t)
        n = 0
        while n < i:
            s = t[n++]
            if save.UserInfo[0] != s:
                if save.PlayerDATABASE[str(s)].Lv0[floor(save.DummyNumber5)] == save.DummyNumber3
                    and save.PlayerDATABASE[str(s)].Exp0[floor(save.DummyNumber5)] > save.DummyNumber4:
                    save.DummyNumber4 = save.PlayerDATABASE[str(s)].Exp0[floor(save.DummyNumber5)]
            elif save.Lv0[floor(save.DummyNumber5)] == save.DummyNumber3
                and save.Exp0[floor(save.DummyNumber5)] > save.DummyNumber4:
                r = Engine.engine
                save.DummyNumber4 = save.Exp0[floor(save.DummyNumber5)]
        if save.DummyNumber3 > save.Lv0[floor(save.DummyNumber5)]:
            save.Lv0[floor(save.DummyNumber5)] = save.DummyNumber3
            IncreaseExpREQ(save.DummyNumber5)
        save.Exp0[floor(save.DummyNumber5)] = save.DummyNumber4
runPeriodically(3000, null):
    if Ninja("EmporiumBonus", 30, 0) == 1:
        save.OptionsListAccount[47] = 11
runLater(120, null):
    pass
getActor(5).makeAlwaysSimulate()
getActor(9).makeAlwaysSimulate()
getActor(10).makeAlwaysSimulate()
getActor(5).setAnimation("Chest")
getActor(9).setAnimation("Compost")
getActor(10).setAnimation("Stall")
getActor(11).setAnimation("W6shop")
getActor(12).setAnimation("Moneybags")
getActor(13).setAnimation("bs")
getActor(14).setAnimation("BN")
getActor(25).setAnimation("bs2")
if save.OptionsListAccount[475] == 0:
    getActor(25).disableActorDrawing()
    runPeriodically(500, null):
        if save.OptionsListAccount[475] != 0:
            getActor(25).enableActorDrawing()
getActor(15).setAnimation("SummStonePed")
getActor(16).setAnimation("SummStonePed")
getActor(17).setAnimation("SummStonePed")
getActor(18).setAnimation("SummStonePed")
getActor(19).setAnimation("SummStonePed")
getActor(20).setAnimation("SummStonePed")
getActor(21).setAnimation("SummStonePed")
getActor(24).setAnimation("SummStonePed")
getActor(22).setAnimation("Lafu_Shi")
getActor(23).setAnimation("Spirit_Sungmin")
if Ninja("EmporiumBonus", 1, 0) == 0:
    getActor(13).disableActorDrawing()
    runPeriodically(2000, null):
        if Ninja("EmporiumBonus", 1, 0) == 1:
            getActor(13).enableActorDrawing()
if Ninja("EmporiumBonus", 22, 0) == 0:
    getActor(14).disableActorDrawing()
    runPeriodically(2000, null):
        if Ninja("EmporiumBonus", 22, 0) == 1:
            getActor(14).enableActorDrawing()
if Spelunk("DoWeHaveLoreN1", 4, 0) == 0:
    getActor(24).disableActorDrawing()
else:
    runLater(20, null):
        getActor(15).setX(161)
        getActor(16).setX(208)
        getActor(17).setX(243)
        getActor(18).setX(279)
        getActor(19).setX(316)
        getActor(20).setX(350)
        getActor(21).setX(390)
        getActor(24).setX(428)
getActor(5).growTo(2, 2, 0.01, Easing.linear)
save.Platforms[0] = 3
save.Platforms[1] = 153
getActor(1).setX(0)
getActor(1).setY(0)
getActor(2).setY(47)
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
this._SceneEventsn = "SceneEvents_115"
this._PlayerNodeTemp = 0
save.CurrentMap = 250
save.SceneEvents_n = "SceneEvents_115"
r = Engine.engine
save.DummyNumber = ArbitraryCode("LevelReqPortals")
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemiesTEMP", 0
)
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemies", 0
)
for r in range(floor(save.CurrentMap)): # walks save.MonstersOnScreen[0..floor(save.CurrentMap) - 1]
    setValueForScene(
        save.SceneEvents_n, "_NumberOfEnemies",
        getValueForScene(
            save.SceneEvents_n, "_NumberOfEnemies"
        )
        + save.MonstersOnScreen[r]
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
this._dummyList.push(1095)
this._dummyList.push(788)
this._dummyList.push(12)
this._dummyList.push(0)
this._dummyList.push(0)
getValueForScene(save.SceneEvents_n, "_PortalsXY").push(this._dummyList)
this._dummyList = []
this._dummyList.push(2164)
this._dummyList.push(818)
this._dummyList.push(13)
this._dummyList.push(0)
this._dummyList.push(0)
getValueForScene(save.SceneEvents_n, "_PortalsXY").push(this._dummyList)
this._dummyList = []
this._dummyList.push(31)
this._dummyList.push(813)
this._dummyList.push(14)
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
save.MapMonstersList = []
save.MonsterHP = []
save.Player = []
save.NodeNeighbors = []
save.MonsterAlive = []
save.MonsterWillDie = []
save.DamagePixels = []
this._IdlePlatforms = []
this._IdlePlatforms.push(21)
this._IdlePlatforms.push(16)
setValueForScene(
    save.SceneEvents_n, "_IdlePlatforms", this._IdlePlatforms
)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(16)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(2)
this._dummyList.push(4)
this._dummyList.push(15)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(3)
this._dummyList.push(7)
this._dummyList.push(12)
this._dummyList.push(17)
this._dummyList.push(18)
this._dummyList.push(19)
this._dummyList.push(20)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(2)
this._dummyList.push(14)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(5)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(4)
this._dummyList.push(6)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(5)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(2)
this._dummyList.push(8)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(7)
this._dummyList.push(13)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(9)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(9)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(9)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(2)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(9)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(2)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(2)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(2)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(2)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(9)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(9)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(9)
save.NodeNeighbors.push(this._dummyList)
save.NodeNeighborType = []
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(3)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(1)
this._dummyList.push(0)
this._dummyList.push(3)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(2)
this._dummyList.push(3)
this._dummyList.push(3)
this._dummyList.push(3)
this._dummyList.push(3)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(2)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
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
save.NodeNeighborConnectorX = []
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(609)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(609)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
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
this._dummyList.push(1720)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1720)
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
save.NodeX[0] = 278
save.NodeX[1] = 473
save.NodeX[2] = 112
save.NodeX[3] = 5
save.NodeX[4] = 1404
save.NodeX[5] = 1414
save.NodeX[6] = 627
save.NodeX[7] = 1939
save.NodeX[8] = 2044
save.NodeX[9] = 0
save.NodeX[10] = 0
save.NodeX[11] = 0
save.NodeX[12] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] + 22
save.NodeX[13] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][0] + 22
save.NodeX[14] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[2][0] + 22
save.NodeX[15] = 541
save.NodeX[16] = 373
save.NodeX[17] = 824
save.NodeX[18] = 675
save.NodeX[19] = 1515
save.NodeX[20] = 1285
save.NodeX[21] = 0
save.NodeX[22] = 0
save.NodeX[23] = 0
save.NodeLength[0] = 464
save.NodeLength[1] = 1412
save.NodeLength[2] = 1929
save.NodeLength[3] = 117
save.NodeLength[4] = 1748
save.NodeLength[5] = 1722
save.NodeLength[6] = 1414
save.NodeLength[7] = 2034
save.NodeLength[8] = 2435
save.NodeLength[9] = 0
save.NodeLength[10] = 0
save.NodeLength[11] = 0
save.NodeLength[12] = save.NodeX[12]
save.NodeLength[13] = save.NodeX[13]
save.NodeLength[14] = save.NodeX[14]
save.NodeLength[15] = save.NodeX[15]
save.NodeLength[16] = save.NodeX[16]
save.NodeLength[17] = save.NodeX[17]
save.NodeLength[18] = save.NodeX[18]
save.NodeLength[19] = save.NodeX[19]
save.NodeLength[20] = save.NodeX[20]
save.NodeLength[21] = 0
save.NodeLength[22] = save.NodeX[22]
save.NodeLength[23] = save.NodeX[23]
save.NodeY[0] = 573
save.NodeY[1] = 620
save.NodeY[2] = 862
save.NodeY[3] = 886
save.NodeY[4] = 651
save.NodeY[5] = 545
save.NodeY[6] = 509
save.NodeY[7] = 889
save.NodeY[8] = 905
save.NodeY[9] = 0
save.NodeY[10] = 0
save.NodeY[11] = 0
save.NodeY[12] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1] + 77
save.NodeY[13] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][1] + 77
save.NodeY[14] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[2][1] + 77
save.NodeY[15] = 620
save.NodeY[16] = 573
save.NodeY[17] = 862
save.NodeY[18] = 862
save.NodeY[19] = 862
save.NodeY[20] = 862
save.NodeY[21] = 0
save.NodeY[22] = 0
save.NodeY[23] = 0
if Spelunk("DoWeHaveLoreN1", 4, 0) == 1 and CustomLists.SummonUPG[11][0] == 306:
    CustomLists.SummonUPG[11][0] = -6 + CustomLists.SummonUPG[11][0]
    CustomLists.SummonUPG[11][1] = -7 + CustomLists.SummonUPG[11][1]
    CustomLists.SummonUPG[14][0] = -3 + CustomLists.SummonUPG[14][0]
    CustomLists.SummonUPG[14][1] = -6 + CustomLists.SummonUPG[14][1]
    CustomLists.SummonUPG[10][0] = -26 + CustomLists.SummonUPG[10][0]
    CustomLists.SummonUPG[10][1] = -12 + CustomLists.SummonUPG[10][1]
    CustomLists.SummonUPG[9][0] = -25 + CustomLists.SummonUPG[9][0]
    CustomLists.SummonUPG[9][1] = -18 + CustomLists.SummonUPG[9][1]
    CustomLists.SummonUPG[35][0] = 24 + CustomLists.SummonUPG[35][0]
    CustomLists.SummonUPG[35][1] = -14 + CustomLists.SummonUPG[35][1]
    CustomLists.SummonUPG[34][0] = -43 + CustomLists.SummonUPG[34][0]
    CustomLists.SummonUPG[34][1] = -36 + CustomLists.SummonUPG[34][1]
    CustomLists.SummonUPG[33][0] = -28 + CustomLists.SummonUPG[33][0]
    CustomLists.SummonUPG[33][1] = -54 + CustomLists.SummonUPG[33][1]
    CustomLists.SummonUPG[32][0] = -33 + CustomLists.SummonUPG[32][0]
    CustomLists.SummonUPG[32][1] = -66 + CustomLists.SummonUPG[32][1]
    CustomLists.SummonUPG[31][0] = -51 + CustomLists.SummonUPG[31][0]
    CustomLists.SummonUPG[31][1] = -46 + CustomLists.SummonUPG[31][1]
    CustomLists.SummonUPG[30][0] = -54 + CustomLists.SummonUPG[30][0]
    CustomLists.SummonUPG[30][1] = -33 + CustomLists.SummonUPG[30][1]
    CustomLists.SummonUPG[29][0] = 10 + CustomLists.SummonUPG[29][0]
    CustomLists.SummonUPG[29][1] = -69 + CustomLists.SummonUPG[29][1]
    CustomLists.SummonUPG[28][0] = -33 + CustomLists.SummonUPG[28][0]
    CustomLists.SummonUPG[28][1] = -46 + CustomLists.SummonUPG[28][1]
    CustomLists.SummonUPG[27][0] = -37 + CustomLists.SummonUPG[27][0]
    CustomLists.SummonUPG[27][1] = -22 + CustomLists.SummonUPG[27][1]
    CustomLists.SummonUPG[26][0] = -37 + CustomLists.SummonUPG[26][0]
    CustomLists.SummonUPG[26][1] = -37 + CustomLists.SummonUPG[26][1]
    CustomLists.SummonUPG[52][0] = 2 + CustomLists.SummonUPG[52][0]
    CustomLists.SummonUPG[52][1] = -90 + CustomLists.SummonUPG[52][1]
    CustomLists.SummonUPG[51][0] = 6 + CustomLists.SummonUPG[51][0]
    CustomLists.SummonUPG[51][1] = -53 + CustomLists.SummonUPG[51][1]
    CustomLists.SummonUPG[50][0] = -51 + CustomLists.SummonUPG[50][0]
    CustomLists.SummonUPG[50][1] = -36 + CustomLists.SummonUPG[50][1]
    CustomLists.SummonUPG[49][0] = -16 + CustomLists.SummonUPG[49][0]
    CustomLists.SummonUPG[49][1] = -108 + CustomLists.SummonUPG[49][1]
    CustomLists.SummonUPG[48][0] = -34 + CustomLists.SummonUPG[48][0]
    CustomLists.SummonUPG[48][1] = -70 + CustomLists.SummonUPG[48][1]
    CustomLists.SummonUPG[47][0] = -47 + CustomLists.SummonUPG[47][0]
    CustomLists.SummonUPG[47][1] = -47 + CustomLists.SummonUPG[47][1]
    CustomLists.SummonUPG[46][0] = -51 + CustomLists.SummonUPG[46][0]
    CustomLists.SummonUPG[46][1] = -76 + CustomLists.SummonUPG[46][1]
    CustomLists.SummonUPG[45][0] = -51 + CustomLists.SummonUPG[45][0]
    CustomLists.SummonUPG[45][1] = -47 + CustomLists.SummonUPG[45][1]
    CustomLists.SummonUPG[53][0] = -64 + CustomLists.SummonUPG[53][0]
    CustomLists.SummonUPG[53][1] = -114 + CustomLists.SummonUPG[53][1]
save.DummyNumber = ArbitraryCode("PlayerMoveMapsYOU")
i = ArbitraryCode("MakeNewPlayerMap")
save.DummyNumber = i
if "Noooooooo" == save.AFKtarget:
    this._Ycamera = 535
    this._Xcamera = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] - 224
    Script.engine.moveCamera(
        getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] - 224, 535
    )
    save.dummyMonsterNODE = 4
    save.OptionsList[6] = 924
elif "Noooooooo" == save.AFKtarget:
    this._Ycamera = 480
    this._Xcamera = 470
    Script.engine.moveCamera(480, 470)
    save.dummyMonsterNODE = 20
    save.OptionsList[6] = 473
    i = 0
    while i < 6:
        r = i++
        runLater(30 * (r + 1), null) given e:
            e = save.OtherPlayers
            e[str(save.UserInfo[0])].setAnimation("9")
            e = save.OtherPlayers
            e[str(save.UserInfo[0])].ActorEvents_20._PlayerDirection = 1
            e = save.OtherPlayers
            e[str(save.UserInfo[0])].growTo(2, 2, 0.01, Easing.linear)
            e = save.OtherPlayers
            e[str(save.UserInfo[0])].setX(425)
elif this._LastMap == 3009:
    this._Ycamera = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1]
    this._Xcamera = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] - 24
    Script.engine.moveCamera(
        getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] - 24,
        getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1]
    )
    save.dummyMonsterNODE = 2
    save.OptionsList[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0]
elif this._LastMap == 200:
    this._Ycamera = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1] + 30
    this._Xcamera = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] - 24
    Script.engine.moveCamera(
        getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] - 72,
        getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1] + 30
    )
    save.dummyMonsterNODE = 2
    save.OptionsList[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] - 24
elif this._LastMap == 251:
    this._Ycamera = getValueForScene(save.SceneEvents_n, "_PortalsXY")[2][1]
    this._Xcamera = getValueForScene(save.SceneEvents_n, "_PortalsXY")[2][0] - 24
    Script.engine.moveCamera(
        getValueForScene(save.SceneEvents_n, "_PortalsXY")[2][0] - 24,
        getValueForScene(save.SceneEvents_n, "_PortalsXY")[2][1]
    )
    save.dummyMonsterNODE = 3
    save.OptionsList[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[2][0]
else:
    this._Ycamera = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1]
    this._Xcamera = 984
    Script.engine.moveCamera(
        984,
        getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1]
    )
    save.dummyMonsterNODE = 2
    save.OptionsList[6] = 988
save.OptionsList[6] -= 24
r = save.PlayerMoveMaps[2]
s = str(save.UserInfo[0])
r[s] = save.dummyMonsterNODE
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
r = save.OtherPlayers
s = str(save.UserInfo[0])
r[s] = getLastCreatedActor()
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
this._OffscreenPortals.push(new BitmapWrapper(new Bitmap(getExternalImage("PortalArrow3.png"))))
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
save.dummyActor = []
save.dummyActor.push(0)
save.dummyActor.push(1)
save.dummyActor.push(save.KillsLeft2Advance[floor(save.CurrentMap)][floor(save.dummyActor[0])])
createRecycledActor(
    getActorType(47),
    getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][0],
    getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][1], 2
)
getLastCreatedActor().makeAlwaysSimulate()
this._OffscreenPortals.push(getLastCreatedActor())
this._OffscreenPortals.push(new BitmapWrapper(new Bitmap(getExternalImage("PortalArrow3.png"))))
bringImageToBack(this._OffscreenPortals[5])
setOrderForImage(
    this._OffscreenPortals[5],
    getOrderForImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[0]) - 1
)
this._OffscreenPortals.push(0)
this._OffscreenPortals.push(new BitmapWrapper(new Bitmap(getImageForActor(this._OffscreenPortals[4]))))
bringImageToBack(this._OffscreenPortals[7])
setOrderForImage(
    this._OffscreenPortals[7],
    getOrderForImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[0]) - 1
)
this._PortalOffscreenShown.push(0)
save.dummyActor = []
save.dummyActor.push(1)
save.dummyActor.push(0)
save.dummyActor.push(0)
createRecycledActor(
    getActorType(47),
    getValueForScene(save.SceneEvents_n, "_PortalsXY")[2][0],
    getValueForScene(save.SceneEvents_n, "_PortalsXY")[2][1], 2
)
getLastCreatedActor().makeAlwaysSimulate()
this._OffscreenPortals.push(getLastCreatedActor())
this._OffscreenPortals.push(new BitmapWrapper(new Bitmap(getExternalImage("PortalArrow3.png"))))
bringImageToBack(this._OffscreenPortals[9])
setOrderForImage(
    this._OffscreenPortals[9],
    getOrderForImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[0]) - 1
)
this._OffscreenPortals.push(0)
this._OffscreenPortals.push(new BitmapWrapper(new Bitmap(getImageForActor(this._OffscreenPortals[8]))))
bringImageToBack(this._OffscreenPortals[11])
setOrderForImage(
    this._OffscreenPortals[11],
    getOrderForImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[0]) - 1
)
this._PortalOffscreenShown.push(0)
getActor(1).sendToBack()
getActor(2).sendToBack()
runPeriodically(
    1000,
    v(this, this._event_EveryNsecs), null
)
this.addListener(
    getRegion(4).whenMousedOver,
    v(this, this._event_Portal1world5)
)
this.addListener(
    getRegion(7).whenMousedOver,
    v(this, this._event_Portal0world7)
)
this.addListener(
    getRegion(8).whenMousedOver,
    v(this, this._event_rightportal)
)
this.addListener(
    getRegion(19).whenMousedOver,
    v(this, this._event_Shop)
)
this.addListener(
    getRegion(10).whenMousedOver,
    v(this, this._event_Chest)
)
this.addListener(
    getRegion(11).whenMousedOver,
    v(this, this._event_GardenTrowel)
)
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_Updating)
)
this.addListener(
    getRegion(14).whenMousedOver,
    v(this, this._event_GardenMarket)
)
this.addListener(
    getRegion(15).whenMousedOver,
    v(this, this._event_Ninjacastle)
)
this.addListener(
    getRegion(18).whenMousedOver,
    v(this, this._event_Emporium)
)
this.addListener(
    getRegion(23).whenMousedOver,
    v(this, this._event_summontable)
)
this.addListener(
    getRegion(22).whenMousedOver,
    v(this, this._event_essencetree)
)
this.addListener(
    getRegion(21).whenMousedOver,
    v(this, this._event_BlobGConvertT)
)
```

**Uses:** `ArbitraryCode`, `FarmingStuffs`, `IncreaseExpREQ`, `NetworkMove`, `Ninja`, `Reg_ach_add_status`, `ServerName`, `Spelunk`, `addListener`, `disableActorDrawing`, `enableActorDrawing`, `getX`, `growTo`, `makeAlwaysSimulate`, `moveCamera`, `push`, `sendToBack`, `setAnimation`, `setX`, `setY`, `v`  
**Reads:** `AFKtarget`, `AchieveReg`, `CurrentMap`, `CustomLists`, `DamagePixels`, `DummyNumber`, `DummyNumber3`, `DummyNumber4`, `DummyNumber5`, `DummyText`, `DummyText3`, `Exp0`, `FamilyValuesMap`, `FarmCrop`, `FarmPlot`, `ItemGetPixelQueue`, `KillsLeft2Advance`, `Lv0`, `MapMonstersList`, `MenuType2`, `MenuType2TabSelected`, `MonsterAlive`, `MonsterHP`, `MonsterWillDie`, `MonstersOnScreen`, `Ninja`, `NodeLength`, `NodeNeighborConnectorX`, `NodeNeighborType`, `NodeNeighbors`, `NodeX`, `NodeY`, `OptionsList`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `Platforms`, `Player`, `PlayerDATABASE`, `PlayerMoveMaps`, `SceneEvents_n`, `StarSignProg`, `Summon`, `UserInfo`, `dummyActor`, `dummyMonsterNODE`  
