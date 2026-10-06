# SceneEvents_19

2 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_event_ChangeWorlds](#_event_changeworlds)
- [init](#init)

---

### _event_ChangeWorlds

**Inputs:** `e`

**Tables:** `MapName[*]`

```python
if this.wrapper.enabled:
    if this._LoginVal == -2:
        if this._SwapSceneOnce == 0 or this._SwapSceneOnce == 2:
            this._SwapSceneOnce = 1
            if "Epic_Gamer" != str(save.UserInfo[0]) and not isTransitioning():
                e = GameModel.get().scenes
                e = e[getIDForScene(str(CustomLists.MapName[floor(save.CurrentMap)]))].getID()
                n = 0
                i = 0
                s = 0
                if null == s:
                    s = 0
                if null == n:
                    n = 0
                if null == i:
                    i = 0
                r = createFadeOut(0.2, i << 16 | n << 8 | s)
                s = 0
                n = 0
                i = 0
                if null == n:
                    n = 0
                if null == i:
                    i = 0
                switchScene(
                    e, r,
                    createFadeIn(0.2, i << 16 | n << 8 | s)
                )
            runLater(200, null):
                this._SwapSceneOnce = 2
    elif not (this._LoginVal != -2234
        or this._SwapSceneOnce != 0
        and this._SwapSceneOnce != 2):
        this._SwapSceneOnce = 1
        if not ("Epic_Gamer" == str(save.UserInfo[0]) or isTransitioning()):
            e = GameModel.get().scenes[10].getID()
            s = 0
            n = 0
            i = 0
            if null == n:
                n = 0
            if null == i:
                i = 0
            r = createFadeOut(0.3, i << 16 | n << 8 | s)
            s = 0
            n = 0
            i = 0
            if null == n:
                n = 0
            if null == i:
                i = 0
            switchScene(
                e, r,
                createFadeIn(0.3, i << 16 | n << 8 | s)
            )
        runLater(200, null):
            this._SwapSceneOnce = 2
```

**Uses:** `getID`  
**Reads:** `CurrentMap`, `CustomLists`, `UserInfo`  

### init

**Tables:** `ItemToCraftNAME`, `ItemToCraftNAME[*]`, `StartupImgInst[*][0]`, `StartupImgInst[*][1]`, `StartupImgInst[*][2]`, `StartupImgInst[*][3]`, `StartupImgInst[*][4]`, `StartupImgInst[*][5]`, `StartupImgInst[*][6]`, `StartupImgInst[*][7]`

```python
if "Epic_Gamer" != str(save.UserInfo[0])
    and "Login" == save.FamilyValuesMap.SwapPlayerStatus:
    loadGame("mySave"):
        pass
    MouseScroll.startListener()
if "LoggedOut" == save.FamilyValuesMap.SwapPlayerStatus:
    save.GetPlayersUsernames = []
    save.UserInfo[0] = "Epic_Gamer"
    ClearLocalData()
    saveGame("mySave"):
        pass
    save.ItemDefinitionsGET = ItemDefinitions.get()
    save.DummyMap = ItemDefinitions2.get()
    s = save.DummyMap
    r = keys(s)
    temp = len(r)
    o = 0
    while o < temp:
        s = r[o++]
        m = save.ItemDefinitionsGET
        m[str(s)] = save.DummyMap[str(s)]
    save.DummyMap = new StringMap()
    i = Engine.engine
    save.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions3.get())
    s = save.DummyMap
    r = keys(s)
    temp = len(r)
    o = 0
    while o < temp:
        s = r[o++]
        m = save.ItemDefinitionsGET
        m[str(s)] = save.DummyMap[str(s)]
    save.DummyMap = new StringMap()
    ActionBlock("InitItemDefinitions", "no", 0, 0)
    save.MonsterDefinitionsGET = MonsterDefinitions.get()
    save.DialogueDefGET = DialogueDefinitions.get()
this._SwapSceneOnce = 0
this._DialogueIndex = 0
this._extratxt = 0
this._ChangeTime = 0
this._PlayerCreationInfo = []
this._PlayerCreationInfo.push(1)
this._PlayerCreationInfo.push("")
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push("w32934wadfaaewf33")
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(addImgInst("CharTxt.png"))
this._LoginVal = -3
this._ImgInstList = []
this._ImgInstListOn = []
this._ImgInstList.push(addImgInst("UIPlayerCreate.png"))
this._ImgInstListOn.push(0)
this._ImgInstList.push(addImgInst("CharTxt.png"))
this._ImgInstListOn.push(0)
runLater(60, null):
    createRecycledActor(
        getActorType(179), 0, 0, 0
    )
if len(save.UserInfo) == 0:
    r = GameModel.get().scenes[20].getID()
    m = 0
    o = 0
    s = 0
    if null == o:
        o = 0
    if null == s:
        s = 0
    temp = createFadeOut(0.2, s << 16 | o << 8 | m)
    m = 0
    o = 0
    s = 0
    if null == o:
        o = 0
    if null == s:
        s = 0
    switchScene(
        r, temp,
        createFadeIn(0.5, s << 16 | o << 8 | m)
    )
elif "Epic_Gamer" != str(save.UserInfo[0]):
    if null == FirebaseStorage.getUserNameList():
        save.FamilyValuesMap.SwapPlayerStatus = "Login"
    if "Login" == save.FamilyValuesMap.SwapPlayerStatus:
        this._LoginVal = -2234
        for index in range(100):
            runLater(1000 * (0.01 + 0.01 * index), null):
                pass
    else:
        save.NONdummies[13] = 0
        save.OptionsList[13][3] = 0
        this._LoginVal = -2
        save.UserInfo[0] = save.GetPlayersUsernames[floor(save.OptionsList[15])]
        this._DummyTexto = str(LoadPlayerInfo(str(save.UserInfo[0])))
        FirebaseStorage.selectUsername(FirebaseStorage.getUserNameList().indexOf(str(save.UserInfo[0])))
        m = save.displayData
        m.PlayerEquipmentOrder = save.EquipmentOrder
        m = save.displayData
        m.PlayerClass = save.CharacterClass
        m = save.displayData
        m.SAWLFstats = save.PersonalValuesMap.StatList
        FirebaseStorage.setPlayerStatic(save.displayData)
        m = CustomMaps.NonAFKscreens
        n = str(save.CurrentMap)
        if n in CustomMaps.NonAFKscreens:
            m = CustomMaps.NonAFKscreens
            n = str(save.CurrentMap)
            save.CurrentMap = m[n]
        m = cache.DNSM
        m.StampBonuses_Map_Of_Val = new StringMap()
else:
    save.CharacterClass = 1
    save.PlayerHP = 15
    save.Money = 0
    save.Lv0 = []
    save.Exp0 = []
    n = []
    i = Engine.engine
    save.ExpReq0 = n
    s = 0
    while s < 25:
        g = s
        s += 1
        if g < 4:
            save.Lv0.push(1)
        elif g < 13:
            save.Lv0.push(0)
        else:
            save.Lv0.push(-1)
        save.Exp0.push(0)
        save.ExpReq0.push(15)
    for g in range(80): # walks save.InventoryOrder[0..79], save.ItemQuantity[0..79], save.ItemMap[0..79]
        save.InventoryOrder[g] = "Blank"
        save.ItemQuantity[g] = 0
        this._DummyMap = new StringMap()
        save.ItemMap[g] = this._DummyMap
    n = []
    save.AnvilCraftStatus = n
    s = 0
    m = len(CustomLists.ItemToCraftNAME)
    while s < m:
        g = s
        s += 1
        if g >= len(save.AnvilCraftStatus):
            save.AnvilCraftStatus.push([])
        save.DummyList2 = []
        save.DummyNumber3 = g
        n = 0
        while n < len(CustomLists.ItemToCraftNAME[floor(save.DummyNumber3)]):
            g = n
            n += 1
            if g >= len(save.AnvilCraftStatus[floor(save.DummyNumber3)]):
                save.AnvilCraftStatus[floor(save.DummyNumber3)].push(-1)
            if save.DummyNumber3 == 0
                and g != 19
                and g != 18
                and g != 17
                and g != 15
                and g != 13
                and g != 11
                and g != 9
                and g != 7
                and g != 6
                and g != 3
                and g != 2
                and g != 1
                and (g < 20 or g >= 28 and g < 36):
                save.DummyList2.push(max(0, save.AnvilCraftStatus[floor(save.DummyNumber3)][g]))
            else:
                save.DummyList2.push(max(-1, save.AnvilCraftStatus[floor(save.DummyNumber3)][g]))
        save.AnvilCraftStatus[floor(save.DummyNumber3)] = save.DummyList2
    save.EquipmentOrder = []
    save.EquipmentQuantity = []
    n = []
    i = Engine.engine
    save.EquipmentMap = n
    s = save.DialogueDefGET
    r = keys(s)
    temp = len(r)
    o = 0
    while o < temp:
        s = r[o++]
        save.DummyText = str(s)
        m = save.DialogueDefGET
        n = save.DummyText
        for g in range(len(m[n][1])):
            this._DummyRepeatIndex = g
            n = save.DialogueDefGET
            g = save.DummyText
            save.DummyList3 = n[g][1][floor(this._DummyRepeatIndex)]
            if save.DummyList3[0] == 4 or save.DummyList3[0] == 1:
                save.DummyList2 = []
                for index2 in range(len(save.DummyList3[3])):
                    if save.DummyList3[0] == 4:
                        save.DummyList2.push(save.DummyList3[3][index2][3])
                    elif save.DummyList3[0] == 1:
                        save.DummyList2.push(0)
                i = save.QuestStatus
                n = str(save.DummyList3[8])
                i[n] = save.DummyList2
                i = save.QuestComplete
                i[str(save.DummyList3[8])] = -1
    for g in range(3):
        save.DummyNumber = if g < 2 then 16 else 8
        this._dummyList = []
        for g in range(round(save.DummyNumber)):
            this._dummyList.push("Blank")
        save.EquipmentOrder.push(this._dummyList)
        this._dummyList = []
        i = 0
        while i < round(save.DummyNumber):
            i += 1
            this._dummyList.push(0)
        save.EquipmentQuantity.push(this._dummyList)
        this._dummyList = []
        r = 0
        while r < round(save.DummyNumber):
            r += 1
            this._DummyMap = new StringMap()
            this._dummyList.push(this._DummyMap)
        save.EquipmentMap.push(this._dummyList)
    this._LoginVal = 0
    addBackground("test2", "A", 0)
    addBackground("test2 Copy", "B", 0)
    attachImageToHUD(
        addImgInst("6bg.png"), 0, -117
    )
    m = CustomLists
    m.StartupImgInst = CustomLists.StartupImgInst()
    save.PopupType = 0
    save.DummyText2 = "WaveME"
    createRecycledActor(
        getActorType(262), 41, 62, 0
    )
    this._TimingList = []
    this._StartupImgInst = []
    s = 0
    while s < 13:
        g = [s++]
        this._StartupImgInst.push(addImgInst("Start" + g[0] + ".png"))
        r = g[0] == 0
        if CustomLists.StartupImgInst[g[0]][5] == 1:
            setOriginForImage(
                this._StartupImgInst[g[0]],
                this._StartupImgInst[g[0]].get_width()
                  / Engine.SCALE / (2 * Engine.SCALE),
                this._StartupImgInst[g[0]].get_height()
                  / Engine.SCALE / (2 * Engine.SCALE)
            )
        temp = g[0] == 0
        if CustomLists.StartupImgInst[g[0]][5] == 1:
            attachImageToHUD(
                this._StartupImgInst[g[0]],
                round(
                    CustomLists.StartupImgInst[g[0]][0]
                    - CustomLists.StartupImgInst[g[0]][3]
                    - this._StartupImgInst[g[0]].get_width()
                      / Engine.SCALE * (2 - Engine.SCALE)
                      / 4
                ),
                round(
                    CustomLists.StartupImgInst[g[0]][1]
                    - CustomLists.StartupImgInst[g[0]][2]
                    - this._StartupImgInst[g[0]].get_height()
                      / Engine.SCALE * (2 - Engine.SCALE)
                      / 4
                )
            )
        else:
            attachImageToHUD(
                this._StartupImgInst[g[0]],
                round(
                    CustomLists.StartupImgInst[g[0]][0]
                    - CustomLists.StartupImgInst[g[0]][3]
                ),
                round(
                    CustomLists.StartupImgInst[g[0]][1]
                    - CustomLists.StartupImgInst[g[0]][2]
                )
            )
        if g[0] < -1 and Engine.SCALE != 2:
            setXForImage(
                this._StartupImgInst[g[0]],
                this._StartupImgInst[g[0]].get_x() / Engine.SCALE
                - this._StartupImgInst[g[0]].get_width()
                  / Engine.SCALE / (2 * Engine.SCALE)
            )
            setYForImage(
                this._StartupImgInst[g[0]],
                this._StartupImgInst[g[0]].get_y() / Engine.SCALE
                - this._StartupImgInst[g[0]].get_height()
                  / Engine.SCALE / (2 * Engine.SCALE)
            )
        this._StartupImgInst[g[0]].set_alpha(0)
        if CustomLists.StartupImgInst[g[0]][5] == 1:
            this._StartupImgInst[g[0]].set_scaleX(0)
            this._StartupImgInst[g[0]].set_scaleY(0)
        if CustomLists.StartupImgInst[g[0]][6] == 0:
            this._StartupImgInst[g[0]].set_alpha(1)
            if CustomLists.StartupImgInst[g[0]][5] == 1:
                GrowImgInstREAL(this._StartupImgInst[g[0]], 100, 100, 1.5, "Bounce Out")
            if CustomLists.StartupImgInst[g[0]][4] == 1:
                moveImageBy(
                    this._StartupImgInst[g[0]],
                    CustomLists.StartupImgInst[g[0]][3],
                    CustomLists.StartupImgInst[g[0]][2],
                    CustomLists.StartupImgInst[g[0]][7] / 10, Easing.quadOut
                )
        else:
            runLater(CustomLists.StartupImgInst[g[0]][6] / 10 * 1000, null) with i = g:
                this._StartupImgInst[i[0]].set_alpha(1)
                if CustomLists.StartupImgInst[i[0]][5] == 1:
                    GrowImgInstREAL(this._StartupImgInst[i[0]], 100, 100, 1.5, "Bounce Out")
                if CustomLists.StartupImgInst[i[0]][4] == 1:
                    moveImageBy(
                        this._StartupImgInst[i[0]],
                        CustomLists.StartupImgInst[i[0]][3],
                        CustomLists.StartupImgInst[i[0]][2],
                        CustomLists.StartupImgInst[i[0]][7] / 10, Easing.quadOut
                    )
    runLater(1500, null):
        this._LoginVal = 1.5
Script.imageApiAutoscale = true
runPeriodically(
    200,
    v(this, this._event_ChangeWorlds), null
)
this.addListener(
    getRegion(0).whenMousedOver,
    v(this, this._event_Emaillogin)
)
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_Updating)
)
this.addListener(
    Script.engine.whenFocusChanged,
    v(this, this._event_Focus)
)
this.addListener(
    Script.engine.whenAnyKeyReleased,
    v(this, this._event_PC)
)
runPeriodically(
    530,
    v(this, this._event_TextBlinking), null
)
```

**Uses:** `ActionBlock`, `ClearLocalData`, `GrowImgInstREAL`, `LoadPlayerInfo`, `addImgInst`, `addListener`, `getID`, `get_height`, `get_width`, `get_x`, `get_y`, `indexOf`, `push`, `set_alpha`, `set_scaleX`, `set_scaleY`, `v`  
**Reads:** `AnvilCraftStatus`, `CharacterClass`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `DialogueDefGET`, `DummyList2`, `DummyList3`, `DummyMap`, `DummyNumber`, `DummyNumber3`, `DummyText`, `DummyText2`, `EquipmentMap`, `EquipmentOrder`, `EquipmentQuantity`, `Exp0`, `ExpReq0`, `FamilyValuesMap`, `GetPlayersUsernames`, `InventoryOrder`, `ItemDefinitionsGET`, `ItemMap`, `ItemQuantity`, `Lv0`, `Money`, `MonsterDefinitionsGET`, `NONdummies`, `OptionsList`, `PersonalValuesMap`, `PlayerHP`, `PopupType`, `QuestComplete`, `QuestStatus`, `UserInfo`, `displayData`  
