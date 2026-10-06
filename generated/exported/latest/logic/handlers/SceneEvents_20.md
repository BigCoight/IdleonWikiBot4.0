# SceneEvents_20

2 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_event_Updating2](#_event_updating2)
- [init](#init)

---

### _event_Updating2

**Inputs:** `e`

**Tables:** `RandostuffLANG[*][7]`, `RandostuffLANG[*][8]`

```python
UserInfo_entry = str(save.UserInfo[0])
if this.wrapper.enabled:
    if save.NPCdialogue.Secretkeeper > 3:
        save.OptionsList[17] = 1
    if len(this._DialogueBoxActors) != 0:
        e = this._DialogueBoxActors[0]
        n = this._DialogueBoxCoord[0]
        s = save.OtherPlayers
        e.setX(
            n
            + (s[UserInfo_entry].getX() - this._DialogueBoxCoord[2])
        )
        e = this._DialogueBoxActors[0]
        n = this._DialogueBoxCoord[1]
        s = save.OtherPlayers
        e.setY(
            n
            + (s[UserInfo_entry].getY() - this._DialogueBoxCoord[3])
        )
    if this._LastMap == 0:
        if this._DummyDistance == 0
            and save.KillsLeft2Advance[floor(save.CurrentMap)][0] < 5:
            this._DummyDistance = 1
            if len(this._DialogueBoxActors) != 0:
                recycleActor(this._DialogueBoxActors[0])
                this._DialogueBoxActors = []
            this._DialogueBoxActors = []
            if Language() >= 0:
                e = str(CustomLists.RandostuffLANG[floor(Language())][7])
                s = save.OtherPlayers
                n = s[UserInfo_entry].getX() - 67
                s = save.OtherPlayers
                this._DummyTexto = str(DialogueETC("Epic_Gamer", e, n, s[UserInfo_entry].getY()
                  - 20))
            else:
                s = save.OtherPlayers
                e = s[UserInfo_entry].getX() - 67
                s = save.OtherPlayers
                this._DummyTexto = str(DialogueETC("Epic_Gamer", "Eat_that,_monsters!", e, s[UserInfo_entry].getY()
                  - 20))
            this._DialogueBoxActors.push(getLastCreatedActor())
            this._DialogueBoxCoord = []
            this._DialogueBoxCoord.push(getLastCreatedActor().getX())
            this._DialogueBoxCoord.push(getLastCreatedActor().getY())
            e = this._DialogueBoxCoord
            s = save.OtherPlayers
            e.push(s[UserInfo_entry].getX())
            e = this._DialogueBoxCoord
            s = save.OtherPlayers
            e.push(s[UserInfo_entry].getY())
            runLater(9000, null):
                if this._DummyDistance == 1 and len(this._DialogueBoxActors) != 0:
                    recycleActor(this._DialogueBoxActors[0])
                    this._DialogueBoxActors = []
        elif this._DummyDistance == 1
            and save.KillsLeft2Advance[floor(save.CurrentMap)][0] < 1:
            this._DummyDistance = 2
            recycleActor(this._DialogueBoxActors[0])
            this._DialogueBoxActors = []
            if Language() >= 0:
                e = str(CustomLists.RandostuffLANG[floor(Language())][8])
                s = save.OtherPlayers
                n = s[UserInfo_entry].getX() - 67
                s = save.OtherPlayers
                this._DummyTexto = str(DialogueETC("Epic_Gamer", e, n, s[UserInfo_entry].getY()
                  - 20))
            else:
                s = save.OtherPlayers
                e = s[UserInfo_entry].getX() - 67
                s = save.OtherPlayers
                this._DummyTexto = str(DialogueETC("Epic_Gamer", "Defeating_enough_monsters_opened_the_portal!_Neat!", e, s[UserInfo_entry].getY()
                  - 20))
            this._DialogueBoxActors.push(getLastCreatedActor())
            this._DialogueBoxCoord = []
            this._DialogueBoxCoord.push(getLastCreatedActor().getX())
            this._DialogueBoxCoord.push(getLastCreatedActor().getY())
            e = this._DialogueBoxCoord
            s = save.OtherPlayers
            e.push(s[UserInfo_entry].getX())
            e = this._DialogueBoxCoord
            s = save.OtherPlayers
            e.push(s[UserInfo_entry].getY())
            runLater(9000, null):
                if len(this._DialogueBoxActors) != 0:
                    recycleActor(this._DialogueBoxActors[0])
                    this._DialogueBoxActors = []
    s = save.PlayerMoveMaps[2]
    if s[UserInfo_entry] != 2 and this._LastMap != 21:
        if Player("actor")[0].getX() > 820:
            if this._KeyHintPopup == 0:
                this._KeyHintPopup = 0.5
                attachImageToActor(
                    this._KeyHintImgInst,
                    save.PixelHelperActor[0], 857, 257, 1
                )
                this._KeyHintImgInst.set_alpha(0)
                fadeImageTo(this._KeyHintImgInst, 1, 0.5, Easing.linear)
                moveImageBy(this._KeyHintImgInst, 0, -50, 0.5, Easing.expoOut)
                runLater(1000, null):
                    this._KeyHintPopup = 1
        elif this._KeyHintPopup == 1:
            this._KeyHintPopup = 0.5
            moveImageBy(this._KeyHintImgInst, 0, 50, 0.6, Easing.quadOut)
            fadeImageTo(this._KeyHintImgInst, 0, 0.5, Easing.linear)
            runLater(1000, null):
                removeImage(this._KeyHintImgInst)
                this._KeyHintPopup = 0
```

**Uses:** `DialogueETC`, `Language`, `Player`, `getX`, `getY`, `push`, `setX`, `setY`, `set_alpha`  
**Reads:** `CurrentMap`, `CustomLists`, `KillsLeft2Advance`, `NPCdialogue`, `OptionsList`, `OtherPlayers`, `PixelHelperActor`, `PlayerMoveMaps`, `UserInfo`  

### init

**Tables:** `AlchemyCoords[*]`, `AnvilProductionInfo`, `BossDetails`, `BossDetails[*][0][0]`, `BossDetails[*][1][0]`, `BribeDescriptions`, `Hints`, `Hints[*]`, `ItemToCraftNAME[*]`, `PostOfficePossibleOrders`, `RandostuffLANG[*][3]`, `RandostuffLANG[*][4]`, `RandostuffLANG[*][5]`, `RandostuffLANG[*][6]`, `StampDescriptions`, `StampDescriptions[*]`, `TalentIconNames`, `TalentOrder[*]`

```python
StarSigns(0)
i = TalentCalc(-7044.5)
save.DummyNumber = i
this._MouseClickX = 0
this._loginval = 0
this._clickz = 0
this._SinY = 0
this._LastMap = save.CurrentMap
this._KeyHintPopup = 0
if FirebaseStorage.isSteamDeck():
    this._KeyHintImgInst = addImgInst("Blank.png")
else:
    this._KeyHintImgInst = addImgInst("UpArrowz.png")
save.AFKtarget = "Nothing"
if this._LastMap == 0:
    recycleActor(getActor(3))
else:
    getActor(3).setAnimation("Secretkeeper")
this._DialogueBoxActors = []
if this._LastMap == 0:
    save.MenuType = 0
    save.MenuType2 = 0
    save.TakeDmgTimer = 0
    save.CurrentMap = -1
    s = cache.DNSM
    if cache.DNSM.arbAcc3 is not set:
        cache.DNSM.arbAcc3 = 0.444
    for i in range(20):
        s = save.MiscText
        if "ExpType5" not in save.MiscText:
            save.MiscText["ExpType" + round(5 + i)] = "LevelReq" + round(5 + i)
    save.CharacterClass = 10
    save.LvTotal0 = []
    save.LvTotal0.push(867)
    i = []
    t = Engine.engine
    save.ShopStock = i
    for i in range(len(CustomLists.ShopQTY())):
        save.DummyNumber = i
        this._dummyList = []
        for i in range(len(CustomLists.ShopQTY()[floor(save.DummyNumber)])):
            this._dummyList.push(CustomLists.ShopQTY()[floor(save.DummyNumber)][i])
        save.ShopStock.push(this._dummyList)
    for i in range(168): # walks save.ChestOrder[0..167]
        if null == save.ChestOrder[i]:
            if i < 24:
                save.ChestOrder.push("Blank")
            else:
                save.ChestOrder.push("LockedInvSpace")
            save.ChestQuantity.push(0)
            save.ChestMap.push(new StringMap())
    save.AnvilCraftStatus = []
    s = save.FamilyValuesMap
    if "WorldSelected" not in save.FamilyValuesMap:
        s = save.FamilyValuesMap
        s.WorldSelected = randomInt(0, 6)
    s = save.FamilyValuesMap
    if "MinigameHiscores" not in save.FamilyValuesMap:
        this._dummyList = []
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        save.FamilyValuesMap.MinigameHiscores = this._dummyList
    s = save.FamilyValuesMap
    if "ColosseumHighscores" not in save.FamilyValuesMap:
        this._dummyList = []
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        save.FamilyValuesMap.ColosseumHighscores = this._dummyList
    save.FamilyValuesMap.FishingToolkitOwned = []
    save.FamilyValuesMap.FishingToolkitOwned.push([])
    save.FamilyValuesMap.FishingToolkitOwned[0].push(0)
    save.FamilyValuesMap.FishingToolkitOwned.push([])
    save.FamilyValuesMap.FishingToolkitOwned[1].push(0)
    s = CustomLists
    i = CustomLists.ItemToCraftNAME()
    s.ItemToCraftNAME = i
    this._dummyList = []
    r = 0
    this._DummyNumber = 0
    while r < len(CustomLists.ItemToCraftNAME[floor(this._DummyNumber)]):
        i = r
        r += 1
        if i < 1400:
            this._dummyList.push(0)
        else:
            this._dummyList.push(-1)
    save.AnvilCraftStatus.push(this._dummyList)
    save.ObolEquippedOrder = []
    i = []
    t = Engine.engine
    save.ObolEquippedMap = i
    this._dummyList = []
    this._dummyList2 = []
    for i in range(21):
        this._dummyList.push("Blank")
        this._DummyMap = new StringMap()
        this._dummyList2.push(this._DummyMap)
    save.ObolEquippedOrder.push(this._dummyList)
    save.ObolEquippedMap.push(this._dummyList2)
    this._dummyList = []
    this._dummyList2 = []
    for i in range(24):
        this._dummyList.push("Blank")
        this._DummyMap = new StringMap()
        this._dummyList2.push(this._DummyMap)
    save.ObolEquippedOrder.push(this._dummyList)
    save.ObolEquippedMap.push(this._dummyList2)
    this._dummyList = []
    this._dummyList2 = []
    this._dummyList.push("Blank")
    this._DummyMap = new StringMap()
    this._dummyList2.push(this._DummyMap)
    this._dummyList.push("Blank")
    this._DummyMap = new StringMap()
    this._dummyList2.push(this._DummyMap)
    this._dummyList.push("Blank")
    this._DummyMap = new StringMap()
    this._dummyList2.push(this._DummyMap)
    save.ObolEquippedOrder.push(this._dummyList)
    save.ObolEquippedMap.push(this._dummyList2)
    this._dummyList = []
    this._dummyList2 = []
    this._dummyList.push("Blank")
    this._DummyMap = new StringMap()
    this._dummyList2.push(this._DummyMap)
    save.ObolEquippedOrder.push(this._dummyList)
    save.ObolEquippedMap.push(this._dummyList2)
    this._dummyList = []
    this._dummyList2 = []
    save.ObolInventoryOrder = []
    i = []
    t = Engine.engine
    save.ObolInventoryMap = i
    for i in range(4):
        this._DummyNumber = i
        this._dummyList = []
        this._dummyList2 = []
        for i in range(floor(4 * save.ObolInventorySlotsOwned[floor(this._DummyNumber)])):
            this._dummyList.push("Blank")
            this._DummyMap = new StringMap()
            this._dummyList2.push(this._DummyMap)
        if len(this._dummyList) < 16:
            o = 0
            while o < (16 - len(this._dummyList)):
                o += 1
                this._dummyList.push("LockedInvSpace")
                this._DummyMap = new StringMap()
                this._dummyList2.push(this._DummyMap)
        else:
            this._dummyList.push("LockedInvSpace")
            this._DummyMap = new StringMap()
            this._dummyList2.push(this._DummyMap)
            this._dummyList.push("LockedInvSpace")
            this._DummyMap = new StringMap()
            this._dummyList2.push(this._DummyMap)
            this._dummyList.push("LockedInvSpace")
            this._DummyMap = new StringMap()
            this._dummyList2.push(this._DummyMap)
            this._dummyList.push("LockedInvSpace")
            this._DummyMap = new StringMap()
            this._dummyList2.push(this._DummyMap)
        save.ObolInventoryOrder.push(this._dummyList)
        save.ObolInventoryMap.push(this._dummyList2)
    i = []
    save.StatueLevels = i
    for i in range(90):
        this._dummyList = []
        this._dummyList.push(0)
        this._dummyList.push(0)
        save.StatueLevels.push(this._dummyList)
    save.UserInfo = []
    save.UserInfo.push("Epic_Gamer")
    save.InventorySlotsOwned = 16
    save.displayData = new StringMap()
    save.PlayerMoveMaps = []
    i = []
    t = Engine.engine
    save.DummyList2 = i
    save.PlayerMoveMaps.push(new StringMap())
    save.PlayerMoveMaps.push(new StringMap())
    save.PlayerMoveMaps.push(new StringMap())
    save.PlayerMoveMaps.push(new StringMap())
    for i in range(112): # walks save.InventoryOrder[0..111], save.ItemQuantity[0..111], save.ItemMap[0..111]
        save.InventoryOrder[i] = "Blank"
        save.ItemQuantity[i] = 0
        this._DummyMap = new StringMap()
        save.ItemMap[i] = this._DummyMap
    i = []
    save.MonsterRespawnTime = i
    for i in range(2500):
        save.MonsterRespawnTime.push(0)
    save.SkillLevels = []
    save.KillsLeft2Advance = []
    i = []
    t = Engine.engine
    save.MonstersOnScreen = i
    for i in range(len(CustomLists.MapDetails())):
        this._DummyRepeatIndex = i
        this._dummyList = []
        for i in range(len(CustomLists.MapDetails()[floor(this._DummyRepeatIndex)][0])):
            this._dummyList.push(CustomLists.MapDetails()[floor(this._DummyRepeatIndex)][0][i])
        save.KillsLeft2Advance.push(this._dummyList)
        this._DummyDistance = CustomLists.MapDetails()[floor(this._DummyRepeatIndex)][1][0]
        save.MonstersOnScreen.push(this._DummyDistance)
    for i in range(48): # walks save.ForgeItemOrder[0..47], save.ForgeItemQuantity[0..47]
        save.ForgeItemOrder[i] = "Blank"
        save.ForgeItemQuantity[i] = 0
    i = []
    save.PlayerImgInst = i
    r = 0
    while r < 12:
        i = r
        r += 1
        if i < 8:
            save.PlayerImgInst.push(0)
        else:
            this._dummyList = []
            this._dummyList.push(0)
            this._dummyList.push(0)
            save.PlayerImgInst.push(this._dummyList)
    save.ForgeIntervalProgress = []
    save.ForgeIntervalProgress[0] = 0
    save.ForgeIntervalProgress[1] = 0
    save.ForgeIntervalProgress[2] = 0
    save.ForgeIntervalProgress[3] = 0
    save.ForgeIntervalProgress[4] = 0
    save.ForgeIntervalProgress[5] = 0
    save.ForgeIntervalProgress[6] = 0
    save.ForgeIntervalProgress[7] = 0
    save.ForgeIntervalProgress[8] = 0
    save.ForgeIntervalProgress[9] = 0
    save.ForgeIntervalProgress[10] = 0
    save.ForgeIntervalProgress[11] = 0
    save.ForgeIntervalProgress[12] = 0
    save.ForgeIntervalProgress[13] = 0
    save.ForgeIntervalProgress[14] = 0
    save.ForgeIntervalProgress[15] = 0
    save.ExpReq0 = []
    save.Lv0 = []
    i = []
    t = Engine.engine
    save.Exp0 = i
    r = 0
    while r < 25:
        i = r
        r += 1
        if i < 4:
            save.Lv0.push(1)
        elif i < 13:
            save.Lv0.push(0)
        else:
            save.Lv0.push(-1)
        save.Exp0.push(0)
        save.ExpReq0.push(15)
    save.Lv0[0] = 73
    save.Exp0[0] = 69420
    save.ExpReq0[0] = 183645
    save.Lv0[1] = 45
    save.Exp0[1] = 11644
    save.ExpReq0[1] = 35200
    save.Lv0[2] = 87
    save.Exp0[2] = 72532
    save.ExpReq0[2] = 72538
    save.Lv0[3] = 65
    save.Exp0[3] = 11500
    save.ExpReq0[3] = 65376
    save.PersonalValuesMap.InstaRevives = 5
    save.PersonalValuesMap.MinigamePlays = 5
    save.PersonalValuesMap.FishingToolkit = []
    save.PersonalValuesMap.FishingToolkit.push(0)
    save.PersonalValuesMap.FishingToolkit.push(0)
    save.PersonalValuesMap.FishingSpotIndex = 0
    i = []
    s = save.PersonalValuesMap
    save.PersonalValuesMap.StatList = i
    save.PersonalValuesMap.StatList.push(0)
    save.PersonalValuesMap.StatList.push(0)
    save.PersonalValuesMap.StatList.push(0)
    save.PersonalValuesMap.StatList.push(0)
    save.EquipmentOrder = []
    save.EquipmentQuantity = []
    i = []
    t = Engine.engine
    save.EquipmentMap = i
    this._dummyList = []
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    save.EquipmentOrder.push(this._dummyList)
    this._dummyList = []
    this._dummyList.push(0)
    this._dummyList.push(0)
    this._dummyList.push(0)
    this._dummyList.push(0)
    this._dummyList.push(0)
    this._dummyList.push(0)
    this._dummyList.push(0)
    this._dummyList.push(0)
    save.EquipmentQuantity.push(this._dummyList)
    this._dummyList = []
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    save.EquipmentMap.push(this._dummyList)
    this._dummyList = []
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    save.EquipmentOrder.push(this._dummyList)
    this._dummyList = []
    this._dummyList.push(0)
    this._dummyList.push(0)
    this._dummyList.push(0)
    this._dummyList.push(0)
    this._dummyList.push(0)
    this._dummyList.push(0)
    this._dummyList.push(0)
    this._dummyList.push(0)
    save.EquipmentQuantity.push(this._dummyList)
    this._dummyList = []
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    save.EquipmentMap.push(this._dummyList)
    this._dummyList = []
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    this._dummyList.push("Blank")
    save.EquipmentOrder.push(this._dummyList)
    this._dummyList = []
    this._dummyList.push(0)
    this._dummyList.push(0)
    this._dummyList.push(0)
    this._dummyList.push(0)
    this._dummyList.push(0)
    this._dummyList.push(0)
    this._dummyList.push(0)
    this._dummyList.push(0)
    save.EquipmentQuantity.push(this._dummyList)
    this._dummyList = []
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    this._DummyMap = new StringMap()
    this._dummyList.push(this._DummyMap)
    save.EquipmentMap.push(this._dummyList)
    for i in range(8):
        save.EquipmentOrder[0].push("Blank")
        save.EquipmentQuantity[0].push(0)
        save.EquipmentMap[0].push(new StringMap())
    save.QuestHelperMenu = []
    save.EquipmentOrder[0][1] = "EquipmentWeapons1"
    save.EquipmentQuantity[0][1] = 1
    save.EquipmentOrder[0][0] = "EquipmentHats83"
    save.EquipmentQuantity[0][0] = 1
    save.EquipmentOrder[0][12] = "EquipmentCape13"
    save.EquipmentQuantity[0][12] = 1
    save.EquipmentOrder[1][0] = "EquipmentTools7"
    save.EquipmentQuantity[1][0] = 1
    save.EquipmentOrder[1][1] = "EquipmentToolsHatchet10"
    save.EquipmentQuantity[1][1] = 1
if save.DoOnce == 0:
    save.AFKtarget = "Nothing"
    save.DoOnce = 0
    CustomLists = new StringMap()
    s = CustomLists
    s.ShopQTY = CustomLists.ShopQTY()
    s = CustomLists
    s.ShopNames = CustomLists.ShopNames()
    s = CustomLists
    s.TalentDescriptions = CustomLists.TalentDescriptions()
    s = CustomLists
    s.TalentIconNames = CustomLists.TalentIconNames()
    s = CustomLists
    s.ExpBarHues = CustomLists.ExpBarHues()
    s = CustomLists
    s.SkillNames = CustomLists.SkillNames()
    s = CustomLists
    s.SkillDescriptions = CustomLists.SkillDescriptions()
    s = CustomLists
    s.ObolXYcoords = CustomLists.ObolXYcoords()
    s = CustomLists
    s.ObolShapes = CustomLists.ObolShapes()
    s = CustomLists
    s.ObolRarities = CustomLists.ObolRarities()
    s = CustomLists
    s.ItemToCraftNAME = CustomLists.ItemToCraftNAME()
    s = CustomLists
    s.EquipmentTypeReq = CustomLists.EquipmentTypeReq()
    s = CustomLists
    s.SpeedNames = CustomLists.SpeedNames()
    s = CustomLists
    s.SceneTransitions = CustomLists.SceneTransitions()
    s = CustomLists
    s.PowerSuffixes = CustomLists.PowerSuffixes()
    s = CustomLists
    s.CarryCapItemNames = CustomLists.CarryCapItemNames()
    s = CustomLists
    s.ItemToCraftEXP = CustomLists.ItemToCraftEXP()
    s = CustomLists
    s.SceneNPCnodes = CustomLists.SceneNPCnodes()
    s = CustomLists
    s.SceneNPCquestOrder = CustomLists.SceneNPCquestOrder()
    s = CustomLists
    s.SceneNPCquestInfo = CustomLists.SceneNPCquestInfo()
    s = CustomLists
    s.ClassAccountBonus = CustomLists.ClassAccountBonus()
    s = CustomLists
    s.MapType = CustomLists.MapType()
    s = CustomLists
    s.MapDetails = CustomLists.MapDetails()
    s = CustomLists
    s.AnimationOffsets = CustomLists.AnimationOffsets()
    s = CustomLists
    s.StarSigns = CustomLists.StarSigns()
    s = CustomLists
    s.Genders = CustomLists.Genders()
    s = CustomLists
    s.StartingHat = CustomLists.StartingHat()
    s = CustomLists
    s.TalentOrder = CustomLists.TalentOrder()
    s = CustomLists
    s.WorldServerNames = CustomLists.WorldServerNames()
    s = CustomLists
    s.Num = CustomLists.Num()
    s = CustomLists
    s.CoinStrings = CustomLists.CoinStrings()
    s = CustomLists
    s.StampDescriptions = CustomLists.StampDescriptions()
    s = CustomLists
    s.MapName = CustomLists.MapName()
    s = CustomLists
    s.EquiptypeGens = CustomLists.EquiptypeGens()
    s = CustomLists
    s.PlayerSelectBG = CustomLists.PlayerSelectBG()
    s = CustomLists
    s.MapAFKtarget = CustomLists.MapAFKtarget()
    s = CustomLists
    s.MapMainNPC = CustomLists.MapMainNPC()
    s = CustomLists
    s.ClassPromotionChoices = CustomLists.ClassPromotionChoices()
    s = CustomLists
    s.BribeDescriptions = CustomLists.BribeDescriptions()
    s = CustomLists
    s.BossDetails = CustomLists.BossDetails()
    s = CustomLists
    s.BossAttackSequences = CustomLists.BossAttackSequences()
    s = CustomLists
    s.NonAFKmonsters = CustomLists.NonAFKmonsters()
    s = CustomLists
    s.AnvilProductionInfo = CustomLists.AnvilProductionInfo()
    s = CustomLists
    s.Hints = CustomLists3.Hints()
    s = CustomLists
    s.MapDispName = CustomLists.MapDispName()
    s = CustomLists
    s.OptionsTogglesData = CustomLists.OptionsTogglesData()
    s = CustomLists
    s.StampBonusIndex = CustomLists.StampBonusIndex()
    s = CustomLists
    s.NewCharLvReq = CustomLists.NewCharLvReq()
    s = CustomLists
    s.MapAFKtargetSide = CustomLists.MapAFKtargetSide()
    s = CustomLists
    s.StatueInfo = CustomLists.StatueInfo()
    s = CustomLists
    s.ColosseumInfo = CustomLists.ColosseumInfo()
    s = CustomLists
    s.ColosseumWaves = CustomLists.ColosseumWaves()
    s = CustomLists
    s.SkillLvReqSymbol = CustomLists.SkillLvReqSymbol()
    s = CustomLists
    s.FishToolkitInfo = CustomLists.FishToolkitInfo()
    s = CustomLists
    s.FishItemXYcoords = CustomLists.FishItemXYcoords()
    s = CustomLists
    s.ShopLocations = CustomLists.ShopLocations()
    s = CustomLists
    s.PostOfficePossibleOrders = CustomLists.PostOfficePossibleOrders()
    s = CustomLists
    s.PostOffUpgradeInfo = CustomLists2.PostOffUpgradeInfo()
    s = CustomLists
    s.NonDMGLinemonsterTypes = CustomLists.NonDMGLinemonsterTypes()
    s = CustomLists
    s.BugNestCurrentMap = CustomLists.BugNestCurrentMap()
    s = CustomLists
    s.BugNestInfo = CustomLists.BugNestInfo()
    s = CustomLists
    s.ClassNames = CustomLists.ClassNames()
    s = CustomLists
    s.BGselectOrder = CustomLists.BGselectOrder()
    s = CustomLists
    s.AlchemyCoords = CustomLists.AlchemyCoords()
    s = CustomLists
    s.AlchemyVialItems = CustomLists.AlchemyVialItems()
    s = CustomLists
    s.AlchemyDescription = CustomLists.AlchemyDescription()
    s = CustomLists
    s.AlchemyVialQTYreq = CustomLists.AlchemyVialQTYreq()
    s = CustomLists
    s.MTXinfo = CustomLists.MTXinfo()
    s = CustomLists
    s.MTXdescriptions = CustomLists.MTXdescriptions()
    s = CustomLists
    s.ClassFamilyBonuses = CustomLists.ClassFamilyBonuses()
    s = CustomLists
    s.ClassFamilyBonusDISPorder = CustomLists.ClassFamilyBonusDISPorder()
    s = CustomLists
    s.ChatboxMapRandoms = CustomLists.ChatboxMapRandoms()
    s = CustomLists
    s.CauldronP2Wbonuses = CustomLists.CauldronP2Wbonuses()
    s = CustomLists
    s.AlchemyVialItemsPCT = CustomLists.AlchemyVialItemsPCT()
    s = CustomLists
    s.QuestsToRECLAIM = CustomLists.QuestsToRECLAIM()
    s = CustomLists
    s.PlayerCapacities = CustomLists2.PlayerCapacities()
    s = CustomLists
    s.TaskDescriptions = CustomLists3.TaskDescriptions()
    s = CustomLists
    s.TaskShopDesc = CustomLists3.TaskShopDesc()
    s = CustomLists
    s.TaskUnlocks = CustomLists3.TaskUnlocks()
    s = CustomLists
    s.RANDOlist = CustomLists.RANDOlist()
    s = CustomLists
    s.CardStuff = CustomLists2.CardStuff()
    s = CustomLists
    s.CardsHideStats = CustomLists.CardsHideStats()
    s = CustomLists
    s.GuildBonuses = CustomLists2.GuildBonuses()
    s = CustomLists
    s.GuildIcons = CustomLists2.GuildIcons()
    s = CustomLists
    s.GuildGPtasks = CustomLists.GuildGPtasks()
    s = CustomLists
    s.SSignInfoUI = CustomLists3.SSignInfoUI()
    s = CustomLists
    s.StarQuests = CustomLists2.StarQuests()
    s = CustomLists
    s.CardSets = CustomLists2.CardSets()
    s = CustomLists
    s.WorshipInfo = CustomLists.WorshipInfo()
    s = CustomLists
    s.TrappingInfo = CustomLists3.TrappingInfo()
    s = CustomLists
    s.TrapBoxInfo = CustomLists3.TrapBoxInfo()
    s = CustomLists
    s.RefineryInfo = CustomLists3.RefineryInfo()
    s = CustomLists
    s.SteamAchieves = CustomLists3.SteamAchieves()
    s = CustomLists
    s.PrayerInfo = CustomLists2.PrayerInfo()
    s = CustomLists
    s.WorshipBASEinfos = CustomLists.WorshipBASEinfos()
    s = CustomLists
    s.WorshipNODESnETC = CustomLists.WorshipNODESnETC()
    s = CustomLists
    s.TDtraits = CustomLists3.TDtraits()
    s = CustomLists
    s.FlagReqs = CustomLists3.FlagReqs()
    s = CustomLists
    s.CogMatrices = CustomLists3.CogMatrices()
    s = CustomLists
    s.TowerInfo = CustomLists2.TowerInfo()
    s = CustomLists
    s.ShrineInfo = CustomLists2.ShrineInfo()
    s = CustomLists
    s.SaltLicks = CustomLists2.SaltLicks()
    s = CustomLists
    s.DeathNoteMobs = CustomLists.DeathNoteMobs()
    s = CustomLists
    s.CharFamInfo = CustomLists2.CharFamInfo()
    s = CustomLists
    s.YoutubeVideos = CustomLists2.YoutubeVideos()
    s = CustomLists
    s.AnvilRecipeHints = CustomLists2.AnvilRecipeHints()
    s = CustomLists
    s.DungPassiveStats = CustomLists2.DungPassiveStats()
    s = CustomLists
    s.DungEquipClassReq = CustomLists2.DungEquipClassReq()
    s = CustomLists
    s.RegAchieves = CustomLists3.RegAchieves()
    s = CustomLists
    s.AchieveSpacing = CustomLists2.AchieveSpacing()
    s = CustomLists
    s.DungPlatforms = CustomLists3.DungPlatforms()
    s = CustomLists
    s.AchieveOrderingz = CustomLists2.AchieveOrderingz()
    s = CustomLists
    s.AchSteam2Reg = CustomLists2.AchSteam2Reg()
    s = CustomLists
    s.ArcadeShopInfo = CustomLists2.ArcadeShopInfo()
    s = CustomLists
    s.DungEnhanceINFO = CustomLists2.DungEnhanceINFO()
    s = CustomLists
    s.AchBallzBonuses = CustomLists2.AchBallzBonuses()
    s = CustomLists
    s.UnlockinRNGitems = CustomLists2.UnlockinRNGitems()
    s = CustomLists
    s.DungPassiveStats2 = CustomLists2.DungPassiveStats2()
    s = CustomLists
    s.DungFlurboShop = CustomLists2.DungFlurboShop()
    s = CustomLists
    s.TraitDescriptions = CustomLists2.TraitDescriptions()
    s = CustomLists
    s.DungKEYCHAINS = CustomLists2.DungKEYCHAINS()
    s = CustomLists
    s.ArcadeRewardPossibilities = CustomLists2.ArcadeRewardPossibilities()
    s = CustomLists
    s.Dungeon3Jobs = CustomLists2.Dungeon3Jobs()
    s = CustomLists
    s.MealINFO = CustomLists2.MealINFO()
    s = CustomLists
    s.PetGenes = CustomLists3.PetGenes()
    s = CustomLists
    s.PetStats = CustomLists2.PetStats()
    s = CustomLists
    s.TerritoryInfo = CustomLists2.TerritoryInfo()
    s = CustomLists
    s.PetUpgradeINFO = CustomLists2.PetUpgradeINFO()
    s = CustomLists
    s.TerritoryINF = CustomLists2.TerritoryINF()
    s = CustomLists
    s.LabMainBonus = CustomLists2.LabMainBonus()
    s = CustomLists
    s.LabMainBonusDESC = CustomLists2.LabMainBonusDESC()
    s = CustomLists
    s.ChipDesc = CustomLists2.ChipDesc()
    s = CustomLists
    s.JewelDesc = CustomLists2.JewelDesc()
    s = CustomLists
    s.SigilDesc = CustomLists2.SigilDesc()
    s = CustomLists
    s.SkullShopDesc = CustomLists2.SkullShopDesc()
    s = CustomLists
    s.SailingMapPaths = CustomLists2.SailingMapPaths()
    s = CustomLists
    s.BoatsInHarbor = CustomLists2.BoatsInHarbor()
    s = CustomLists
    s.IslandInfo = CustomLists2.IslandInfo()
    s = CustomLists
    s.CloudsMap = CustomLists2.CloudsMap()
    s = CustomLists
    s.IslandInfobox = CustomLists2.IslandInfobox()
    s = CustomLists
    s.CaptainBonuses = CustomLists2.CaptainBonuses()
    s = CustomLists
    s.ArtifactInfo = CustomLists2.ArtifactInfo()
    s = CustomLists
    s.GamingUpgrades = CustomLists2.GamingUpgrades()
    s = CustomLists
    s.GamingBoxes = CustomLists2.GamingBoxes()
    s = CustomLists
    s.RandoListo2 = CustomLists2.RandoListo2()
    s = CustomLists
    s.SlabItemSort = CustomLists2.SlabItemSort()
    s = CustomLists
    s.AtomInfo = CustomLists2.AtomInfo()
    s = CustomLists
    s.RiftStuff = CustomLists2.RiftStuff()
    s = CustomLists
    s.CompanionDB = CustomLists2.CompanionDB()
    s = CustomLists
    s.IslandPlatformsInfo = CustomLists2.IslandPlatformsInfo()
    s = CustomLists
    s.WeeklySHOP = CustomLists2.WeeklySHOP()
    s = CustomLists
    s.WeeklyACTION = CustomLists2.WeeklyACTION()
    s = CustomLists
    s.WeeklyTASK = CustomLists2.WeeklyTASK()
    s = CustomLists
    s.WeeklyBOSS = CustomLists2.WeeklyBOSS()
    s = CustomLists
    s.DreamChallenge = CustomLists2.DreamChallenge()
    s = CustomLists
    s.DreamUpg = CustomLists2.DreamUpg()
    s = CustomLists
    s.SeedInfo = CustomLists2.SeedInfo()
    s = CustomLists
    s.MarketInfo = CustomLists2.MarketInfo()
    s = CustomLists
    s.NinjaInfo = CustomLists2.NinjaInfo()
    s = CustomLists
    s.NinjaUpg = CustomLists2.NinjaUpg()
    s = CustomLists
    s.JadeUpg = CustomLists2.JadeUpg()
    s = CustomLists
    s.SummonUnits = CustomLists2.SummonUnits()
    s = CustomLists
    s.SummonEnemies = CustomLists2.SummonEnemies()
    s = CustomLists
    s.SummonUPG = CustomLists3.SummonUPG()
    s = CustomLists
    s.Tome = CustomLists2.Tome()
    s = CustomLists
    s.Owlz = CustomLists2.Owlz()
    s = CustomLists
    s.LampWishes = CustomLists2.LampWishes()
    s = CustomLists
    s.HolesInfo = CustomLists2.HolesInfo()
    s = CustomLists
    s.HolesBuildings = CustomLists2.HolesBuildings()
    s = CustomLists
    s.CosmoUpgrades = CustomLists2.CosmoUpgrades()
    s = CustomLists
    s.GrimoireUpg = CustomLists2.GrimoireUpg()
    s = CustomLists
    s.UpgradeVault = CustomLists2.UpgradeVault()
    s = CustomLists
    s.CompanionSetsInfo = CustomLists2.CompanionSetsInfo()
    s = CustomLists
    s.CompassUpg = CustomLists3.CompassUpg()
    s = CustomLists
    s.Titans = CustomLists2.Titans()
    s = CustomLists
    s.EmperorBon = CustomLists2.EmperorBon()
    s = CustomLists
    s.ArcaneUpg = CustomLists2.ArcaneUpg()
    s = CustomLists
    s.Spelunky = CustomLists3.Spelunky()
    s = CustomLists
    s.SpelunkUpg = CustomLists3.SpelunkUpg()
    s = CustomLists
    s.SpelunkRocks = CustomLists3.SpelunkRocks()
    s = CustomLists
    s.SpelunkChapters = CustomLists3.SpelunkChapters()
    s = CustomLists
    s.GamingPalette = CustomLists3.GamingPalette()
    s = CustomLists
    s.MarketExoticInfo = CustomLists3.MarketExoticInfo()
    s = CustomLists
    s.CoralReef = CustomLists3.CoralReef()
    s = CustomLists
    s.LegendTalents = CustomLists3.LegendTalents()
    s = CustomLists
    s.ZenithMarket = CustomLists3.ZenithMarket()
    s = CustomLists
    s.BubbaUpg = CustomLists3.BubbaUpg()
    s = CustomLists
    s.Research = CustomLists3.Research()
    s = CustomLists
    s.ResGridSquares = CustomLists3.ResGridSquares()
    s = CustomLists
    s.Occurrences = CustomLists3.Occurrences()
    s = CustomLists
    s.TournyStuff = CustomLists3.TournyStuff()
    s = CustomLists
    s.EvolvingBundles = CustomLists3.EvolvingBundles()
    s = CustomLists
    s.AdvancedOptions = CustomLists3.AdvancedOptions()
    s = CustomLists
    s.TournyRewards = CustomLists3.TournyRewards()
    s = CustomLists
    s.ButtonTasks = CustomLists3.ButtonTasks()
    s = CustomLists
    s.SushiUPG = CustomLists3.SushiUPG()
    s = CustomLists
    s.HoleFountUPG = CustomLists3.HoleFountUPG()
    s = CustomLists
    s.ArmoryUpg = CustomLists3.ArmoryUpg()
    s = CustomLists
    s.RoyalResources = CustomLists3.RoyalResources()
    s = CustomLists
    s.OrbletMarket = CustomLists3.OrbletMarket()
    s = CustomLists
    s.JellyUPG = CustomLists3.JellyUPG()
    s = CustomLists
    s.LangMapName = LanguageLists.LangMapName()
    s = CustomLists
    s.TalentNamesLANG = LanguageLists.TalentNamesLANG()
    s = CustomLists
    s.TalentDescLANG = LanguageLists.TalentDescLANG()
    s = CustomLists
    s.BubbleLANG = LanguageLists3.BubbleLANG()
    s = CustomLists
    s.VialsLANG = LanguageLists3.VialsLANG()
    s = CustomLists
    s.AlchemyShopsLANG = LanguageLists3.AlchemyShopsLANG()
    s = CustomLists
    s.ItemNamesLANG = LanguageLists2.ItemNamesLANG()
    s = CustomLists
    s.MobNamesLANG = LanguageLists2.MobNamesLANG()
    s = CustomLists
    s.GemshopEtcLANG = LanguageLists2.GemshopEtcLANG()
    s = CustomLists
    s.gemshopDescLANG = LanguageLists2.gemshopDescLANG()
    s = CustomLists
    s.PlayerInfoStatsLANG = LanguageLists2.PlayerInfoStatsLANG()
    s = CustomLists
    s.ClassNamesLANG = LanguageLists2.ClassNamesLANG()
    s = CustomLists
    s.RandostuffLANG = LanguageLists2.RandostuffLANG()
    s = CustomLists
    s.EquipmentBonusMISC = LanguageLists2.EquipmentBonusMISC()
    s = CustomLists
    s.CardBonusDesc = LanguageLists2.CardBonusDesc()
    s = CustomLists
    s.SkillInfoDesc = LanguageLists2.SkillInfoDesc()
    s = CustomLists
    s.CompanionDefLANG = LanguageLists2.CompanionDefLANG()
    s = CustomLists
    s.CompanionDefLANG = LanguageLists2.CompanionDefLANG()
    save.AttackMoveGET = CustomMaps.get()
    save.AttackCooldowns = new StringMap()
    CustomMaps = new StringMap()
    s = CustomMaps
    s.NumberOfWeaponsMAP = CustomMapsREAL.NumberOfWeaponsMAP()
    s = CustomMaps
    s.TotalFramesPerSpriteForAnimationABC = CustomMapsREAL.TotalFramesPerSpriteForAnimationABC()
    s = CustomMaps
    s.AFKicons = CustomMapsREAL.AFKicons()
    s = CustomMaps
    s.AFKdescriptions = CustomMapsREAL.AFKdescriptions()
    s = CustomMaps
    s.MonsterDrops = CustomMapsREAL.MonsterDrops()
    s = CustomMaps
    s.DropTables = CustomMapsREAL.DropTables()
    s = CustomMaps
    s.ClassStatTypes = CustomMapsREAL.ClassStatTypes()
    s = CustomMaps
    s.GrassBossLimbs = CustomMapsREAL.GrassBossLimbs()
    s = CustomMaps
    s.ItemEquipDesc = CustomMapsREAL.ItemEquipDesc()
    s = CustomMaps
    s.ArrowBulletFrames = CustomMapsREAL.ArrowBulletFrames()
    s = CustomMaps
    s.Censorship = CustomMapsREAL.Censorship()
    s = CustomMaps
    s.ExtraLetters4Chat = CustomMapsREAL.ExtraLetters4Chat()
    s = CustomMaps
    s.MainQuests = CustomMapsREAL.MainQuests()
    s = CustomMaps
    s.NonAFKscreens = CustomMapsREAL.NonAFKscreens()
    s = CustomMaps
    s.MinigameANItoHS = CustomMapsREAL.MinigameANItoHS()
    s = CustomMaps
    s.FishPools = CustomMapsREAL.FishPools()
    s = CustomMaps
    s.NoReviveScreens = CustomMapsREAL.NoReviveScreens()
    s = CustomMaps
    s.IDforETCbonus = CustomMapsREAL.IDforETCbonus()
    s = CustomMaps
    s.TalentPow10Disp = CustomMapsREAL.TalentPow10Disp()
    s = CustomMaps
    s.DesertBossLimbs = CustomMapsREAL.DesertBossLimbs()
    s = CustomMaps
    s.ImgInstCards = CustomMapsREAL.ImgInstCards()
    s = CustomMaps
    s.IDforCardBonus = CustomMapsREAL.IDforCardBonus()
    s = CustomMaps
    s.AccountWideQuests = CustomMapsREAL.AccountWideQuests()
    s = CustomMaps
    s.TalentMultiDisp = CustomMapsREAL.TalentMultiDisp()
    s = CustomMaps
    s.GemShopExtraDisplay = CustomMapsREAL.GemShopExtraDisplay()
    s = CustomMaps
    s.IDforCardSETbonus = CustomMapsREAL.IDforCardSETbonus()
    s = CustomMaps
    s.MusicTracks = CustomMapsREAL.MusicTracks()
    s = CustomMaps
    s.WorshipMapType = CustomMapsREAL.WorshipMapType()
    s = CustomMaps
    s.CogMapKeys = CustomMapsREAL.CogMapKeys()
    s = CustomMaps
    s.CogMapSurroundDisp = CustomMapsREAL.CogMapSurroundDisp()
    s = CustomMaps
    s.GemPopupBundleMessages = CustomMapsREAL.GemPopupBundleMessages()
    s = CustomMaps
    s.DungMobs = CustomMapsREAL.DungMobs()
    s = CustomMaps
    s.DungItems = CustomMapsREAL.DungItems()
    s = CustomMaps
    s.XYoffsetCape = CustomMapsREAL.XYoffsetCape()
    s = CustomMaps
    s.SpecLetters = CustomMapsREAL.SpecLetters()
    s = CustomMaps
    s.SpecLetters2 = CustomMapsREAL.SpecLetters2()
    s = CustomMaps
    s.TalentEnhDisp = CustomMapsREAL.TalentEnhDisp()
    s = CustomMaps
    s.NjEQ = CustomMapsREAL.NjEQ()
    s = CustomMaps
    s.MapMulticharReq = CustomMapsREAL.MapMulticharReq()
    s = CustomMaps
    s.EquipmentSets = CustomMapsREAL.EquipmentSets()
    s = CustomMaps
    s.CompassIconz = CustomMapsREAL.CompassIconz()
    s = CustomMaps
    s.SpelunkingOverworldZones = CustomMapsREAL.SpelunkingOverworldZones()
    s = CustomMaps
    s.PetIDtoBundle = CustomMapsREAL.PetIDtoBundle()
    s = CustomMaps
    s.RG_KillReq = CustomMapsREAL.RG_KillReq()
    s = CustomMaps
    s.BuffChanger = CustomMapsREAL.BuffChanger()
    s = CustomMaps
    s.NPCdialogue0 = LanguageNPClist.NPCdialogue0()
    s = CustomMaps
    s.NPCdialogue1 = LanguageNPClist2.NPCdialogueGer()
    s = CustomMaps
    s.NPCdialogue2 = LanguageNPClist4.NPCdialogueKorea()
    s = CustomMaps
    s.NPCdialogue3 = LanguageNPClist3.NPCdialogueJapan()
    s = CustomMaps
    s.NPCdialogue4 = LanguageNPClist5.NPCdialogueChina()
    save.ItemDefinitionsGET = ItemDefinitions.get()
    t = Engine.engine
    save.DummyMap = ItemDefinitions2.get()
    r = save.DummyMap
    r = keys(r)
    temp = len(r)
    o = 0
    while o < temp:
        t = r[o++]
        s = save.ItemDefinitionsGET
        s[str(t)] = save.DummyMap[str(t)]
    save.DummyMap = new StringMap()
    t = Engine.engine
    save.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions3.get())
    r = save.DummyMap
    r = keys(r)
    temp = len(r)
    o = 0
    while o < temp:
        t = r[o++]
        s = save.ItemDefinitionsGET
        s[str(t)] = save.DummyMap[str(t)]
    save.DummyMap = new StringMap()
    ActionBlock("InitItemDefinitions", "no", 0, 0)
    save.MonsterDefinitionsGET = MonsterDefinitions.get()
    save.DialogueDefGET = DialogueDefinitions.get()
    save.MaxCarryCap = new StringMap()
    save.MaxCarryCap.Mining = 10
    save.MaxCarryCap.Chopping = 10
    save.MaxCarryCap.Foods = 10
    save.MaxCarryCap.Quests = 10
    save.MaxCarryCap.Statues = 10
    save.MaxCarryCap.bCraft = 10
    save.MaxCarryCap.fillerz = 10
    save.FoodCooldowns = []
    save.FoodCooldowns.push(0)
    save.FoodCooldowns.push(0)
    save.FoodCooldowns.push(0)
    save.FoodCooldowns.push(0)
    save.FoodCooldowns.push(0)
    save.FoodCooldowns.push(0)
    save.FoodCooldowns.push(0)
    save.FoodCooldowns.push(0)
    save.OptionsList = []
    save.OptionsList.push(0)
    save.OptionsList.push(0)
    save.OptionsList.push(2)
    save.OptionsList.push(0)
    save.OptionsList.push(1)
    save.OptionsList.push(0)
    save.OptionsList.push(0)
    save.OptionsList.push(0)
    save.OptionsList.push([])
    save.OptionsList.push(-1)
    save.OptionsList.push(0)
    save.OptionsList.push([])
    save.OptionsList[11].push(710)
    save.OptionsList[11].push(10)
    save.OptionsList.push(0)
    save.OptionsList.push([])
    save.OptionsList[13].push(1)
    save.OptionsList[13].push(0)
    save.OptionsList[13].push(null)
    save.OptionsList[13].push(0)
    save.OptionsList.push(0)
    save.OptionsList.push(0)
    save.OptionsList.push(0)
    save.OptionsList.push(0)
    save.OptionsList.push(0)
    save.OptionsList.push(0)
    save.OptionsList.push(1)
    save.OptionsList.push(1)
    save.OptionsList.push(1)
    save.OptionsList.push(0)
    save.OptionsList.push(0)
    save.OptionsList.push(1)
    save.OptionsList.push(0)
    save.OptionsList.push(1)
    save.OptionsList.push(1)
    save.OptionsList.push([])
    save.OptionsList[29].push(0)
    save.OptionsList[29].push(0)
    save.OptionsList[29].push(0)
    save.OptionsList[29].push(0)
    save.OptionsList[29].push(0)
    save.OptionsList[29].push(0)
    save.OptionsList[29].push(0)
    save.OptionsList[29].push(0)
    save.OptionsList.push(0)
    save.OptionsList.push(0)
    save.OptionsList.push(0)
    save.OptionsList.push(0)
    i = []
    t = Engine.engine
    save.PostOfficeInfo = i
    save.PostOfficeInfo.push([])
    save.PostOfficeInfo.push([])
    save.PostOfficeInfo.push([])
    for i in range(len(CustomLists.PostOfficePossibleOrders)):
        this._dummyList = []
        this._dummyList.push("Blank")
        this._dummyList.push(0)
        this._dummyList.push(-1)
        save.PostOfficeInfo[0].push(this._dummyList)
        this._dummyList = []
        this._dummyList.push(0)
        this._dummyList.push(0)
        save.PostOfficeInfo[1].push(this._dummyList)
        this._dummyList = []
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        save.PostOfficeInfo[2].push(this._dummyList)
        OfficeboxOrders("Change", i)
    s = save.CurrenciesOwned
    if "KeysAll" not in save.CurrenciesOwned:
        this._dummyList = []
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        save.CurrenciesOwned.KeysAll = this._dummyList
    s = save.CurrenciesOwned
    if "TalentPoints" not in save.CurrenciesOwned:
        this._dummyList = []
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        save.CurrenciesOwned.TalentPoints = this._dummyList
    s = save.CurrenciesOwned
    if "ObolFragments" not in save.CurrenciesOwned:
        save.CurrenciesOwned.ObolFragments = 0
    s = save.CurrenciesOwned
    if "AFKdoubles" not in save.CurrenciesOwned:
        save.CurrenciesOwned.AFKdoubles = 3
    s = save.CurrenciesOwned
    if "WorldTeleports" not in save.CurrenciesOwned:
        save.CurrenciesOwned.WorldTeleports = 25
    s = save.CurrenciesOwned
    if "CharSlotsMTX" not in save.CurrenciesOwned:
        save.CurrenciesOwned.CharSlotsMTX = 0
    s = save.CurrenciesOwned
    if "Gems" not in save.CurrenciesOwned:
        save.CurrenciesOwned.Gems = 0
    s = save.CurrenciesOwned
    if "ColosseumTickets" not in save.CurrenciesOwned:
        save.CurrenciesOwned.ColosseumTickets = 5
    s = save.CurrenciesOwned
    if "DeliveryBoxComplete" not in save.CurrenciesOwned:
        save.CurrenciesOwned.DeliveryBoxComplete = 0
    s = save.CurrenciesOwned
    if "DeliveryBoxStreak" not in save.CurrenciesOwned:
        save.CurrenciesOwned.DeliveryBoxStreak = 0
    s = save.CurrenciesOwned
    if "DeliveryBoxMisc" not in save.CurrenciesOwned:
        save.CurrenciesOwned.DeliveryBoxMisc = 0
    s = save.CurrenciesOwned
    if "SilverPens" not in save.CurrenciesOwned:
        save.CurrenciesOwned.SilverPens = 0
    s = save.CurrenciesOwned
    if "GoldPens" not in save.CurrenciesOwned:
        save.CurrenciesOwned.GoldPens = 0
    s = save.CurrenciesOwned
    if "AnvilTabsOwned" not in save.CurrenciesOwned:
        save.CurrenciesOwned.AnvilTabsOwned = 1
    i = []
    save.AttackLoadout = i
    this._DummyRepeatIndex = 0
    this._dummyList = []
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    save.AttackLoadout.push(this._dummyList)
    this._DummyRepeatIndex = 1
    this._dummyList = []
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    save.AttackLoadout.push(this._dummyList)
    this._DummyRepeatIndex = 2
    this._dummyList = []
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    save.AttackLoadout.push(this._dummyList)
    this._DummyRepeatIndex = 3
    this._dummyList = []
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    save.AttackLoadout.push(this._dummyList)
    this._DummyRepeatIndex = 4
    this._dummyList = []
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    this._dummyList.push("Null")
    save.AttackLoadout.push(this._dummyList)
    if len(save.StampLevel) == 0:
        save.StampLevel.push([])
        save.StampLevel.push([])
        save.StampLevel.push([])
        save.StampLevelMAX.push([])
        save.StampLevelMAX.push([])
        save.StampLevelMAX.push([])
    save.FoodSlotsOwned = 2
    for i in range(2):
        this._DummyNumber = i
        this._dummyList2 = []
        for i in range(len(CustomLists.StampDescriptions)):
            this._dummyList = []
            this._DummyRepeatIndex = i
            for index in range(len(CustomLists.StampDescriptions[floor(this._DummyRepeatIndex)])):
                if this._DummyNumber == 0:
                    if index < len(save.StampLevel[floor(this._DummyRepeatIndex)]):
                        this._dummyList.push(save.StampLevel[floor(this._DummyRepeatIndex)][index])
                    else:
                        this._dummyList.push(0)
                if this._DummyNumber == 1:
                    if index < len(save.StampLevelMAX[floor(this._DummyRepeatIndex)]):
                        this._dummyList.push(save.StampLevelMAX[floor(this._DummyRepeatIndex)][index])
                    else:
                        this._dummyList.push(0)
            this._dummyList2.push(this._dummyList)
        if this._DummyNumber == 0:
            save.StampLevel = this._dummyList2
        else:
            save.StampLevelMAX = this._dummyList2
    save.StampLevelMAX[0][0] = 5
    save.StampLevelMAX[0][1] = 5
    save.StampLevelMAX[1][0] = 5
    save.StampLevelMAX[1][1] = 5
    i = []
    save.BribeStatus = i
    r = 0
    while r < len(CustomLists.BribeDescriptions):
        i = r
        r += 1
        if i >= len(save.BribeStatus):
            if i < 6:
                save.BribeStatus.push(0)
            else:
                save.BribeStatus.push(-1)
    this._DummyNumber = len(save.BossInfo)
    for i in range(len(CustomLists.BossDetails)):
        if len(save.BossInfo) < len(CustomLists.BossDetails):
            this._dummyList = []
            this._dummyList.push(0)
            this._dummyList.push(CustomLists.BossDetails[floor(i
              + this._DummyNumber)][0][0])
            this._dummyList.push(CustomLists.BossDetails[floor(i
              + this._DummyNumber)][1][0])
            save.BossInfo.push(this._dummyList)
    for i in range(len(CustomLists.AnvilProductionInfo)):
        if len(save.AnvilPA) < round(i + 1):
            this._dummyList = []
            this._dummyList.push(0)
            this._dummyList.push(0)
            this._dummyList.push(0)
            this._dummyList.push(0)
            save.AnvilPA.push(this._dummyList)
    if len(save.AnvilPAselect) == 0:
        save.AnvilPAselect.push(-1)
    if len(save.AnvilPAstats) == 0:
        save.AnvilPAstats.push(1)
        save.AnvilPAstats.push(0)
        save.AnvilPAstats.push(0)
        save.AnvilPAstats.push(0)
        save.AnvilPAstats.push(0)
        save.AnvilPAstats.push(0)
    for i in range(len(CustomLists.Hints)):
        save.DummyNumber4 = i
        if i >= len(save.HintStatus):
            save.HintStatus.push([])
        temp = 0
        while temp < len(CustomLists.Hints[floor(save.DummyNumber4)]):
            i = temp
            temp += 1
            if i >= len(save.HintStatus[floor(save.DummyNumber4)]):
                save.DummyList3 = []
                save.DummyList3.push(-1)
                save.HintStatus[floor(save.DummyNumber4)].push(save.DummyList3)
    for i in range(len(CustomLists.AnvilProductionInfo)):
        if len(save.AnvilPA) < round(i + 1):
            this._dummyList = []
            this._dummyList.push(0)
            this._dummyList.push(0)
            this._dummyList.push(0)
            this._dummyList.push(0)
            save.AnvilPA.push(this._dummyList)
    if len(save.AnvilPAselect) == 0:
        save.AnvilPAselect.push(-1)
    if len(save.AnvilPAstats) == 0:
        save.AnvilPAstats.push(1)
        save.AnvilPAstats.push(0)
        save.AnvilPAstats.push(0)
        save.AnvilPAstats.push(0)
        save.AnvilPAstats.push(0)
        save.AnvilPAstats.push(0)
    i = []
    save.HintStatus = i
    for i in range(len(CustomLists.Hints)):
        save.DummyNumber4 = i
        if i >= len(save.HintStatus):
            save.HintStatus.push([])
        temp = 0
        while temp < len(CustomLists.Hints[floor(save.DummyNumber4)]):
            i = temp
            temp += 1
            if i >= len(save.HintStatus[floor(save.DummyNumber4)]):
                save.HintStatus[floor(save.DummyNumber4)].push(-1)
    save.SkillLevelsMAX = []
    i = []
    t = Engine.engine
    save.SkillLevels = i
    for i in range(len(CustomLists.TalentIconNames)):
        save.SkillLevelsMAX.push(-1)
        save.SkillLevels.push(0)
    r = 0
    while r < len(CustomLists.TalentIconNames):
        i = r
        r += 1
        if i < 10:
            save.SkillLevelsMAX[floor(CustomLists.TalentOrder[i])] = 100
    cache.DNSM.ExtraMinEff = 1
    this._dummyList = []
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    save.BugInfo.push(this._dummyList)
    this._dummyList = []
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    save.BugInfo.push(this._dummyList)
    this._dummyList = []
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    this._dummyList.push(-10)
    save.BugInfo.push(this._dummyList)
    for i in range(len(CustomLists.PostOfficePossibleOrders)):
        if len(save.PostOfficeInfo[0]) <= i:
            this._dummyList = []
            this._dummyList.push(0)
            this._dummyList.push(0)
            this._dummyList.push(-1)
            save.PostOfficeInfo[0].push(this._dummyList)
            this._dummyList = []
            this._dummyList.push(0)
            this._dummyList.push(0)
            save.PostOfficeInfo[1].push(this._dummyList)
            this._dummyList = []
            this._dummyList.push(0)
            this._dummyList.push(0)
            this._dummyList.push(0)
            this._dummyList.push(0)
            this._dummyList.push(0)
            this._dummyList.push(0)
            this._dummyList.push(0)
            this._dummyList.push(0)
            save.PostOfficeInfo[2].push(this._dummyList)
            OfficeboxOrders("Change", i)
initialize1()
for i in range(300):
    if len(save.GemItemsPurchased) < i + 1:
        save.GemItemsPurchased.push(0)
if len(save.CauldronInfo) == 0:
    save.CauldronInfo.push([])
    save.CauldronInfo.push([])
    save.CauldronInfo.push([])
    save.CauldronInfo.push([])
    save.CauldronInfo.push([])
    save.CauldronInfo.push([])
    save.CauldronInfo.push([])
    save.CauldronInfo.push([])
for i in range(5):
    this._DummyRepeatIndex = i
    if len(CustomLists.AlchemyCoords[i]) > len(save.CauldronInfo[i]):
        this._DummyNumber = len(CustomLists.AlchemyCoords[i])
          - len(save.CauldronInfo[i])
        for i in range(floor(this._DummyNumber)): # walks save.CauldronInfo[0..4]
            save.CauldronInfo[floor(this._DummyRepeatIndex)].push(1)
if len(save.CauldronInfo[5]) < 4:
    save.CauldronInfo[5].push(0)
    save.CauldronInfo[5].push(0)
    save.CauldronInfo[5].push(0)
    save.CauldronInfo[5].push(0)
if len(save.CauldronInfo[6]) < 4:
    save.CauldronInfo[6].push(0)
    save.CauldronInfo[6].push(-1)
    save.CauldronInfo[6].push(-1)
    save.CauldronInfo[6].push(-1)
if len(save.CauldronInfo[7]) < 4:
    save.CauldronInfo[7].push(0)
    save.CauldronInfo[7].push(0)
    save.CauldronInfo[7].push(0)
    save.CauldronInfo[7].push(0)
    save.CauldronInfo[7].push(0)
this._DummyDistance = 0
save.Platforms[0] = 0
save.Platforms[1] = 18
getActor(2).setX(0)
getActor(2).setY(335)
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
save.SceneEvents_n = "SceneEvents_20"
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemies", 0
)
save.CurrentMap = 20
i = ArbitraryCode("LevelReqPortals")
save.DummyNumber = i
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemiesTEMP", 0
)
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemies", 0
)
for i in range(floor(save.CurrentMap)): # walks save.MonstersOnScreen[0..floor(save.CurrentMap) - 1]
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
this._dummyList.push(20)
this._dummyList.push(324)
getValueForScene(save.SceneEvents_n, "_PortalsXY").push(this._dummyList)
this._dummyList = []
this._dummyList.push(905)
this._dummyList.push(274)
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
this._dummyList.push(2)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
save.NodeNeighbors.push(this._dummyList)
save.NodeNeighborType = []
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
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
i = []
t = Engine.engine
save.AnvilCraftStatus = i
this._dummyList = []
r = 0
this._DummyNumber = 0
s = len(CustomLists.ItemToCraftNAME[floor(this._DummyNumber)])
while r < s:
    i = r
    r += 1
    if i < 1 or i == 18:
        this._dummyList.push(0)
    else:
        this._dummyList.push(-1)
save.AnvilCraftStatus.push(this._dummyList)
save.NodeX[0] = 0
save.NodeX[1] = 261
save.NodeX[2] = 927
save.NodeLength[0] = 255
save.NodeLength[1] = 955
save.NodeLength[2] = 927
save.NodeY[0] = 401
save.NodeY[1] = 351
save.NodeY[2] = 351
this._MonsterAlive = []
save.MonsterWillDie.push(0)
save.MonsterAlive.push(1)
for i in range(7): # walks save.MonsterAlive[1..7]
    save.dummyMonsterID = i + 1
    save.MonsterWillDie.push(0)
    save.MonsterAlive.push(1)
    save.DummyNumber = 0
    save.dummyMonsterTYPE = "mushPtutorial"
    save.dummyMonsterNODE = 1
    temp = getActorType(1)
    o = randomInt(
        floor(save.NodeX[floor(save.dummyMonsterNODE)]),
        floor(save.NodeLength[floor(save.dummyMonsterNODE)])
    )
    g = save.NodeY[floor(save.dummyMonsterNODE)]
    s = MonsterDefinitions.get()
    s = g - s[save.dummyMonsterTYPE].HeightOfMonster
    t = MonsterDefinitions.get()
    createRecycledActor(
        temp, o, s
        + (t[save.dummyMonsterTYPE].HeightOfMonster - 50) / 2, 0
    )
    save.MapMonstersList.push(getLastCreatedActor())
    s = save.MonsterHP
    temp = MonsterDefinitions.get()
    s[i + 1] = temp[save.dummyMonsterTYPE].MonsterHPTotal
    save.MonsterAlive[i + 1] = 0
    if save.MonsterRespawnTime[floor(i + (1 + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies")))] <= 0:
        save.MonsterAlive[i + 1] = 1
save.PlayerHP = PlayerHPmax()
save.DummyNumber = ArbitraryCode("PlayerMoveMapsYOU")
save.DummyNumber = ArbitraryCode("MakeNewPlayerMap")
if this._LastMap == 21:
    save.dummyMonsterNODE = 1
    save.OptionsList[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][0]
else:
    save.dummyMonsterNODE = 0
    save.OptionsList[6] = 94
save.OptionsList[6] -= 24
s = save.PlayerMoveMaps[2]
t = str(save.UserInfo[0])
s[t] = save.dummyMonsterNODE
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
s = save.OtherPlayers
t = str(save.UserInfo[0])
s[t] = getLastCreatedActor()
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
    getActorType(47), 0, 540, 2
)
i = []
save.dummyActor = i
save.dummyActor.push(0)
save.dummyActor.push(1)
save.dummyActor.push(save.KillsLeft2Advance[floor(save.CurrentMap)][floor(save.dummyActor[0])])
createRecycledActor(
    getActorType(47), 905, 274, 2
)
getActor(2).sendToBack()
getActor(1).sendToBack()
if this._LastMap == 0:
    runLater(1500, null) given t:
        t = save.OtherPlayers
        n = t[str(save.UserInfo[0])].getX() - 67
        t = save.OtherPlayers
        t = DialogueETC(
            "Epic_Gamer", "Hmm..._outer_space,_I_guess_that's_a_cool_background_for_a_tutorial.", n,
            t[str(save.UserInfo[0])].getY() - 20
        )
        this._DummyTexto = str(t)
        this._DialogueBoxActors = []
        this._DialogueBoxActors.push(getLastCreatedActor())
        this._DialogueBoxCoord = []
        this._DialogueBoxCoord.push(getLastCreatedActor().getX())
        this._DialogueBoxCoord.push(getLastCreatedActor().getY())
        n = this._DialogueBoxCoord
        t = save.OtherPlayers
        n.push(t[str(save.UserInfo[0])].getX())
        n = this._DialogueBoxCoord
        t = save.OtherPlayers
        n.push(t[str(save.UserInfo[0])].getY())
    runLater(8000, null) given t:
        if len(this._DialogueBoxActors) != 0:
            recycleActor(this._DialogueBoxActors[0])
            this._DialogueBoxActors = []
        t = save.OtherPlayers
        if t[str(save.UserInfo[0])].getX() == 70:
            if Language() >= 0:
                n = str(CustomLists.RandostuffLANG[floor(Language())][3])
                t = save.OtherPlayers
                s = t[str(save.UserInfo[0])].getX() - 67
                t = save.OtherPlayers
                t = DialogueETC(
                    "Epic_Gamer", n, s,
                    t[str(save.UserInfo[0])].getY() - 20
                )
                this._DummyTexto = str(t)
            else:
                t = save.OtherPlayers
                n = t[str(save.UserInfo[0])].getX() - 67
                t = save.OtherPlayers
                s = DialogueETC(
                    "Epic_Gamer", "Well,_I_guess_thats_it,_I'm_stuck_here_forever_until_you_tap_the_screen._@temp...wait_a_minute,_YOURE_you!!!_Tap_the_screen_so_I_can_go_do_stuff!", n,
                    t[str(save.UserInfo[0])].getY() - 20
                )
                this._DummyTexto = str(s)
        elif Language() >= 0:
            n = str(CustomLists.RandostuffLANG[floor(Language())][4])
            t = save.OtherPlayers
            s = t[str(save.UserInfo[0])].getX() - 67
            t = save.OtherPlayers
            t = DialogueETC(
                "Epic_Gamer", n, s,
                t[str(save.UserInfo[0])].getY() - 20
            )
            this._DummyTexto = str(t)
        else:
            if save.KillsLeft2Advance[floor(save.CurrentMap)][0] < 1:
                t = save.OtherPlayers
                n = t[str(save.UserInfo[0])].getX() - 67
                t = save.OtherPlayers
                s = DialogueETC(
                    "Epic_Gamer", "The_portal_is_open!_Let's_go!", n,
                    t[str(save.UserInfo[0])].getY() - 20
                )
            else:
                t = save.OtherPlayers
                n = t[str(save.UserInfo[0])].getX() - 67
                t = save.OtherPlayers
                s = DialogueETC(
                    "Epic_Gamer", "That_portal_still_looks_closed_and_gray...", n,
                    t[str(save.UserInfo[0])].getY() - 20
                )
            this._DummyTexto = str(s)
        this._DialogueBoxActors = []
        this._DialogueBoxActors.push(getLastCreatedActor())
        this._DialogueBoxCoord = []
        this._DialogueBoxCoord.push(getLastCreatedActor().getX())
        this._DialogueBoxCoord.push(getLastCreatedActor().getY())
        n = this._DialogueBoxCoord
        t = save.OtherPlayers
        n.push(t[str(save.UserInfo[0])].getX())
        n = this._DialogueBoxCoord
        t = save.OtherPlayers
        n.push(t[str(save.UserInfo[0])].getY())
    runLater(16000, null):
        if len(this._DialogueBoxActors) != 0:
            recycleActor(this._DialogueBoxActors[0])
            this._DialogueBoxActors = []
    runLater(25000, null) given t:
        t = save.OtherPlayers
        if t[str(save.UserInfo[0])].getX() == 70:
            if len(this._DialogueBoxActors) != 0:
                recycleActor(this._DialogueBoxActors[0])
                this._DialogueBoxActors = []
            if Language() >= 0:
                this._DummyTexto = str(CustomLists.RandostuffLANG[floor(Language())][5])
            else:
                t = save.OtherPlayers
                n = t[str(save.UserInfo[0])].getX() - 67
                t = save.OtherPlayers
                t = DialogueETC(
                    "Epic_Gamer", "You_uh..._don't_kill_monsters_by_standing_still!_Tap_on_a_monster_and_I'll_go_fight_it.", n,
                    t[str(save.UserInfo[0])].getY() - 20
                )
                this._DummyTexto = str(t)
            this._DialogueBoxActors = []
            this._DialogueBoxActors.push(getLastCreatedActor())
            this._DialogueBoxCoord = []
            this._DialogueBoxCoord.push(getLastCreatedActor().getX())
            this._DialogueBoxCoord.push(getLastCreatedActor().getY())
            n = this._DialogueBoxCoord
            t = save.OtherPlayers
            n.push(t[str(save.UserInfo[0])].getX())
            n = this._DialogueBoxCoord
            t = save.OtherPlayers
            n.push(t[str(save.UserInfo[0])].getY())
    runLater(34000, null):
        if len(this._DialogueBoxActors) != 0:
            recycleActor(this._DialogueBoxActors[0])
            this._DialogueBoxActors = []
    runLater(75000, null) given t:
        if len(this._DialogueBoxActors) != 0:
            recycleActor(this._DialogueBoxActors[0])
            this._DialogueBoxActors = []
        if Language() >= 0:
            i = str(CustomLists.RandostuffLANG[floor(Language())][6])
            t = save.OtherPlayers
            s = t[str(save.UserInfo[0])].getX() - 67
            t = save.OtherPlayers
            t = DialogueETC(
                "Epic_Gamer", i, s,
                t[str(save.UserInfo[0])].getY() - 20
            )
            this._DummyTexto = str(t)
        else:
            t = save.OtherPlayers
            i = t[str(save.UserInfo[0])].getX() - 67
            t = save.OtherPlayers
            s = DialogueETC(
                "Epic_Gamer", "This_is_taking_longer_than_expected..._but_you'll_get_there_eventually!_The_entire_rest_of_the_game_is_counting_on_you!", i,
                t[str(save.UserInfo[0])].getY() - 20
            )
            this._DummyTexto = str(s)
        this._DialogueBoxActors = []
        this._DialogueBoxActors.push(getLastCreatedActor())
        this._DialogueBoxCoord = []
        this._DialogueBoxCoord.push(getLastCreatedActor().getX())
        this._DialogueBoxCoord.push(getLastCreatedActor().getY())
        i = this._DialogueBoxCoord
        t = save.OtherPlayers
        i.push(t[str(save.UserInfo[0])].getX())
        i = this._DialogueBoxCoord
        t = save.OtherPlayers
        i.push(t[str(save.UserInfo[0])].getY())
    runLater(400000, null):
        if len(this._DialogueBoxActors) != 0:
            recycleActor(this._DialogueBoxActors[0])
            this._DialogueBoxActors = []
this.addListener(
    Script.engine.whenDrawing,
    v(this, this._event_)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_Click)
)
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_Updating)
)
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_Updating2)
)
this.addListener(
    getRegion(0).whenMousedOver,
    v(this, this._event_Portal0)
)
this.addListener(
    getRegion(1).whenMousedOver,
    v(this, this._event_TEST)
)
runPeriodically(
    1000,
    v(this, this._event_TEST2), null
)
```

**Uses:** `ActionBlock`, `ArbitraryCode`, `DialogueETC`, `Language`, `OfficeboxOrders`, `PlayerHPmax`, `StarSigns`, `TalentCalc`, `addImgInst`, `addListener`, `getX`, `getY`, `initialize1`, `makeAlwaysSimulate`, `push`, `sendToBack`, `setAnimation`, `setX`, `setY`, `v`  
**Reads:** `AFKtarget`, `AnvilCraftStatus`, `AnvilPA`, `AnvilPAselect`, `AnvilPAstats`, `AttackCooldowns`, `AttackLoadout`, `AttackMoveGET`, `BossInfo`, `BribeStatus`, `BugInfo`, `CauldronInfo`, `CharacterClass`, `ChestMap`, `ChestOrder`, `ChestQuantity`, `CurrenciesOwned`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `DamagePixels`, `DialogueDefGET`, `DoOnce`, `DummyList2`, `DummyList3`, `DummyMap`, `DummyNumber`, `DummyNumber4`, `DummyText`, `EquipmentMap`, `EquipmentOrder`, `EquipmentQuantity`, `Exp0`, `ExpReq0`, `FamilyValuesMap`, `FoodCooldowns`, `FoodSlotsOwned`, `ForgeIntervalProgress`, `ForgeItemOrder`, `ForgeItemQuantity`, `GemItemsPurchased`, `HintStatus`, `InventoryOrder`, `InventorySlotsOwned`, `ItemDefinitionsGET`, `ItemGetPixelQueue`, `ItemMap`, `ItemQuantity`, `KillsLeft2Advance`, `Lv0`, `LvTotal0`, `MapMonstersList`, `MaxCarryCap`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `MiscText`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterRespawnTime`, `MonsterWillDie`, `MonstersOnScreen`, `NodeLength`, `NodeNeighborConnectorX`, `NodeNeighborType`, `NodeNeighbors`, `NodeX`, `NodeY`, `ObolEquippedMap`, `ObolEquippedOrder`, `ObolInventoryMap`, `ObolInventoryOrder`, `ObolInventorySlotsOwned`, `OptionsList`, `OtherPlayers`, `PersonalValuesMap`, `PixelHelperActor`, `Platforms`, `Player`, `PlayerHP`, `PlayerImgInst`, `PlayerMoveMaps`, `PostOfficeInfo`, `QuestHelperMenu`, `SceneEvents_n`, `ShopStock`, `SkillLevels`, `SkillLevelsMAX`, `StampLevel`, `StampLevelMAX`, `StatueLevels`, `TakeDmgTimer`, `UserInfo`, `displayData`, `dummyActor`, `dummyMonsterID`, `dummyMonsterNODE`, `dummyMonsterTYPE`  
