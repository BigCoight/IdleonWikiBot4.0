# ActorEvents_201

24 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_ChangeMapInfo](#_customevent_changemapinfo)
- [_customEvent_ChangeMapLines](#_customevent_changemaplines)
- [_customEvent_ChangeMapRes](#_customevent_changemapres)
- [_customEvent_CollectAll](#_customevent_collectall)
- [_customEvent_NextRound](#_customevent_nextround)
- [_customEvent_scroll4](#_customevent_scroll4)
- [_event_AnvilProdCFShold](#_event_anvilprodcfshold)
- [_event_AnvilProduce](#_event_anvilproduce)
- [_event_AnvilTab](#_event_anviltab)
- [_event_AutoCastAttacks](#_event_autocastattacks)
- [_event_ClickQuickCraft](#_event_clickquickcraft)
- [_event_CodexStuffs](#_event_codexstuffs)
- [_event_Colosseum](#_event_colosseum)
- [_event_ColosseumDoor](#_event_colosseumdoor)
- [_event_ColosseumDoor2](#_event_colosseumdoor2)
- [_event_FamilyBonuses](#_event_familybonuses)
- [_event_Hints](#_event_hints)
- [_event_Map](#_event_map)
- [_event_Mapoptions](#_event_mapoptions)
- [_event_OPTIONS](#_event_options)
- [_event_Options](#_event_options)
- [_event_ScrollCircle](#_event_scrollcircle)
- [_event_map](#_event_map)
- [init](#init)

---

### _customEvent_ChangeMapInfo

**Tables:** `MapAFKtargetSide[*][0]`, `MapAFKtarget[*]`, `MapMainNPC[*]`, `RiftStuff[2][*]`

```python
MapAFKtargetSide_entry = CustomLists.MapAFKtargetSide[floor(this._GenINFO[20])][0]
for index in range(len(this._UIinventory4[42])):
    if this._UIinventoryOn4[42][index] == 1:
        removeImage(this._UIinventory4[42][index])
        this._UIinventoryOn4[42][index] = 0
if this._GenINFO[20] == -1
    or this._GenINFO[20] == save.CurrentMap
    or save.MenuType != 4
    or this._GenINFO[20] % 50 == 0
    or "Z" == CustomLists.MapAFKtarget[floor(this._GenINFO[20])]:
    this._GenINFO[71] = "Nothing"
    this._GenINFO[72] = "Nothing"
    this._GenINFO[73] = "Nothing"
    this._GenINFO[74] = "Nothing"
else:
    this._GenINFO[71] = CustomLists.MapAFKtarget[floor(this._GenINFO[20])]
    e = CustomMaps.MonsterDrops
    if str(this._GenINFO[71]) in CustomMaps.MonsterDrops
        and len(CustomMaps.MonsterDrops[str(this._GenINFO[71])]) > 1:
        if "MINING" == save.MonsterDefinitionsGET[str(this._GenINFO[71])].AFKtype:
            this._GenINFO[72] = this._GenINFO[71]
        else:
            this._GenINFO[72] = if "Bug2" == this._GenINFO[71] then "Bug2" else if "FishSmall" == this._GenINFO[71] then "Fish1" else if "FishMed" == this._GenINFO[71] then "Fish5" else CustomMaps.MonsterDrops[str(this._GenINFO[71])][1][0]
    else:
        this._GenINFO[72] = "Nothing"
    if "temp" != MapAFKtargetSide_entry and "Z" != MapAFKtargetSide_entry:
        this._GenINFO[73] = MapAFKtargetSide_entry
    else:
        this._GenINFO[73] = "Nothing"
    if CustomLists.MapMainNPC[floor(this._GenINFO[20])] in this._NPCimginst:
        this._GenINFO[74] = CustomLists.MapMainNPC[floor(this._GenINFO[20])]
    else:
        this._GenINFO[74] = "Nothing"
    this._UIinventory4[42][0] = addImgInst("MapInfo"
      + floor(this._GenINFO[20] / 50)
      + ".png")
    attachImageToActor(this._UIinventory4[42][0], this.actor, 884, 30, 1)
    this._UIinventoryOn4[42][0] = 1
    if "Nothing" == this._GenINFO[71]:
        this._UIinventory4[42][1] = addImgInst("Blank.png")
    else:
        this._UIinventory4[42][1] = imginstACTOR(save.PixelHelperActor[22].ActorEvents_548._MobImgMap[str(this._GenINFO[71])].clone())
        if "riftAll" == this._GenINFO[71]:
            this._GenINFO[71] = CustomLists.RiftStuff[2 = WormholeMob][floor(RiftStuff("Mob", 0))]
            this._DummyNumber = 919 + save.PixelHelperActor[22].ActorEvents_548._MobWidth.riftAll
        else:
            this._DummyNumber = 919 + save.PixelHelperActor[22].ActorEvents_548._MobWidth[str(this._GenINFO[71])]
        this._DummyNumber2 = 142
        this._DummyNumber2 -= 2
            * (
                save.MonsterDefinitionsGET[str(this._GenINFO[71])].HeightOfMonster
                - PetStuff("Yoffset_PetDisplaySPECIFIC", str(this._GenINFO[71]), 0, 0)
            )
    AdjustImgInst("width", this._UIinventory4[42][1], -200)
    AdjustImgInst("height", this._UIinventory4[42][1], 200)
    attachImageToActor(this._UIinventory4[42][1], this.actor, floor(this._DummyNumber), floor(this._DummyNumber2), 1)
    this._UIinventoryOn4[42][1] = 1
    this._UIinventory4[42][2] = if "Nothing" == this._GenINFO[72]
        then addImgInst("Blank.png")
        else addImgInst(this._GenINFO[72] + "_x1.png")
    attachImageToActor(this._UIinventory4[42][2], this.actor, 904, 200, 1)
    this._UIinventoryOn4[42][2] = 1
    this._UIinventory4[42][3] = if "Nothing" == this._GenINFO[73]
        then addImgInst("Blank.png")
        else addImgInst(this._GenINFO[73] + "_x1.png")
    attachImageToActor(this._UIinventory4[42][3], this.actor, 904, 292, 1)
    this._UIinventoryOn4[42][3] = 1
    this._UIinventory4[42][4] = if "Nothing" == this._GenINFO[74]
        then addImgInst("Blank.png")
        else imginstACTOR(this._NPCimgMap[str(this._GenINFO[74])].clone())
    this.actor.getAnimation()
    this._DummyNumber = round(902
      - (this._NPCimgWidth[str(this._GenINFO[74])] - 41)
      / 2)
    this._DummyNumber2 = round(403 - (this._NPCimgHeight[str(this._GenINFO[74])] - 33))
    attachImageToActor(this._UIinventory4[42][4], this.actor, floor(this._DummyNumber), floor(this._DummyNumber2), 1)
    this._UIinventoryOn4[42][4] = 1
```

**Uses:** `AdjustImgInst`, `PetStuff`, `RiftStuff`, `addImgInst`, `clone`, `getAnimation`, `imginstACTOR`  
**Reads:** `CurrentMap`, `CustomLists`, `CustomMaps`, `MenuType`, `MonsterDefinitionsGET`, `PixelHelperActor`  

### _customEvent_ChangeMapLines

**Tables:** `MapDetails[*][2][0]`, `MapDetails[*][2][1]`, `RoyalResources[*][0]`, `RoyalResources[*][1]`

```python
for n in range(len(this._UIinventoryOn4[47])):
    if this._UIinventoryOn4[47][n] == 1:
        removeImage(this._UIinventory4[47][n])
        this._UIinventoryOn4[47][n] = 0
this._UIinventory4[47] = []
this._UIinventoryOn4[47] = []
for n in range(50):
    this._DummyRepeatIndex = n
    if len(save.RoyalMaps[round(this._DummyRepeatIndex + 50 * this._GenINFO[19])]) > 1:
        for index in range(2):
            this._DN3 = save.RoyalMaps[round(this._DummyRepeatIndex
              + 50 * this._GenINFO[19])][round(8
              + index)]
            if this._DN3 >= 0:
                this._DummyList = []
                this._DummyList.push(round(16
                  + CustomLists.MapDetails[round(this._DummyRepeatIndex
                  + 50 * this._GenINFO[19])][2][0]))
                this._DummyList.push(round(12
                  + CustomLists.MapDetails[round(this._DummyRepeatIndex
                  + 50 * this._GenINFO[19])][2][1]))
                if this._DN3 < 999:
                    this._DummyList.push(round(30
                      + CustomLists.RoyalResources[floor(this._DN3)][0]))
                    this._DummyList.push(round(23
                      + CustomLists.RoyalResources[floor(this._DN3)][1]))
                    if save.RoyalMaps[round(this._DummyRepeatIndex + 50 * this._GenINFO[19])][10] == 2:
                        this._UIinventory4[47].push(addImgInst("RGlineC.png"))
                    else:
                        this._UIinventory4[47].push(addImgInst("RGlineA.png"))
                else:
                    this._DummyList.push(round(16
                      + CustomLists.MapDetails[round(this._DN3 - 1000)][2][0]))
                    this._DummyList.push(round(12
                      + CustomLists.MapDetails[round(this._DN3 - 1000)][2][1]))
                    this._UIinventory4[47].push(addImgInst("RGlineB.png"))
                setOriginForImage(this._UIinventory4[47][round(len(this._UIinventory4[47])
                  - 1)], 0, 5 / (2 * Engine.SCALE))
                attachImageToActor(this._UIinventory4[47][round(len(this._UIinventory4[47])
                  - 1)], this.actor, floor(this._DummyList[0]), floor(this._DummyList[1]), 1)
                setOrderForImage(
                    this._UIinventory4[47][round(len(this._UIinventory4[47]) - 1)],
                    round(1 + getOrderForImage(this._UIinventory4[10]))
                )
                this._DummyList.push(57.29577951308402
                  * Math.atan2(this._DummyList[3]
                  - this._DummyList[1], this._DummyList[2]
                  - this._DummyList[0]))
                spinImageTo(this._UIinventory4[47][round(len(this._UIinventory4[47])
                  - 1)], this._DummyList[4], 0, Easing.linear)
                AdjustImgInst("width", this._UIinventory4[47][round(len(this._UIinventory4[47])
                  - 1)], 100 * floor(sqrt(pow(abs(this._DummyList[3] - this._DummyList[1]), 2)
                  + pow(abs(this._DummyList[2] - this._DummyList[0]), 2))))
                this._UIinventoryOn4[47].push(1)
```

**Uses:** `AdjustImgInst`, `addImgInst`, `push`  
**Reads:** `CustomLists`, `RoyalMaps`  

### _customEvent_ChangeMapRes

**Tables:** `RoyalResources[*][0]`, `RoyalResources[*][1]`, `RoyalResources[*][3]`

```python
for t in range(40):
    if this._UIinventoryOn4[46][t] == 1:
        removeImage(this._UIinventory4[46][t])
        this._UIinventoryOn4[46][t] = 0
if this._GenINFO[19] < RoyalG("MapWorldsUnlocked", 0, 0):
    for index in range(20):
        if CustomLists.RoyalResources[round(index + 20 * this._GenINFO[19])][3] != -1:
            this._UIinventory4[46][index] = addImgInst("RGresB"
              + min(49, round(save.RoyalG[5][round(index + 20 * this._GenINFO[19])]))
              + ".png")
            GrowImgInstREAL(this._UIinventory4[46][index], 0, 0, 0, "OriginCentered")
            attachImageToActor(
                this._UIinventory4[46][index], this.actor,
                round(CustomLists.RoyalResources[round(index
                  + 20 * this._GenINFO[19])][0]),
                round(CustomLists.RoyalResources[round(index
                  + 20 * this._GenINFO[19])][1]), 1
            )
            this._UIinventoryOn4[46][index] = 1
            this._UIinventory4[46][index
              + 20] = addImgInst("RGres"
              + round(CustomLists.RoyalResources[round(index
              + 20 * this._GenINFO[19])][3])
              + ".png")
            GrowImgInstREAL(this._UIinventory4[46][index
              + 20], 0, 0, 0, "OriginCentered")
            attachImageToActor(
                this._UIinventory4[46][index + 20], this.actor,
                round(14 + CustomLists.RoyalResources[round(index
                  + 20 * this._GenINFO[19])][0]),
                round(12 + CustomLists.RoyalResources[round(index
                  + 20 * this._GenINFO[19])][1]), 1
            )
            this._UIinventoryOn4[46][index + 20] = 1
```

**Uses:** `GrowImgInstREAL`, `RoyalG`, `addImgInst`  
**Reads:** `CustomLists`, `RoyalG`  

### _customEvent_CollectAll

**Tables:** `MapDetails`, `RoyalResources[*][3]`

```python
for i in range(len(CustomLists.MapDetails)):
    this._DummyRepeatIndex = i
    if RoyalG("HasOutpost", i, 0) == 1
        and len(save.RoyalMaps[floor(this._DummyRepeatIndex)]) > 2
        and save.RoyalMaps[floor(this._DummyRepeatIndex)][10] != 1:
        for index in range(2):
            this._DN3 = save.RoyalMaps[floor(this._DummyRepeatIndex)][round(8 + index)]
            if this._DN3 >= 0 and save.RoyalG[4][floor(this._DN3)] > -1:
                this._DN4 = RoyalG("OutpostResourceRate", this._DummyRepeatIndex, 0)
                    * (
                        1
                        + RoyalG("ResNodes_LVUPbon", 0, 0)
                        * save.RoyalG[5][floor(this._DN3)] / 100
                    )
                    * (save.RoyalG[3][0] / 3600)
                if save.RoyalMaps[floor(this._DummyRepeatIndex)][10] == 0:
                    if this._DN4 > RoyalG("ResNodeQTYmax", this._DN3, 0) - save.RoyalG[4][floor(this._DN3)]:
                        this._DN4 = RoyalG("ResNodeQTYmax", this._DN3, 0)
                          - save.RoyalG[4][floor(this._DN3)]
                    save.RoyalG[4][floor(this._DN3)] += this._DN4
                    save.RoyalG[1][floor(CustomLists.RoyalResources[floor(this._DN3)][3])] += this._DN4
                elif save.RoyalMaps[floor(this._DummyRepeatIndex)][10] == 2:
                    save.RoyalG[4][floor(this._DN3)] += RoyalG("SavageCollection", 0, 0)
                      * this._DN4
                if save.RoyalG[4][floor(this._DN3)] >= RoyalG("ResNodeQTYmax", this._DN3, 0):
                    save.RoyalG[4][floor(this._DN3)] = -1
for i in range(len(CustomLists.MapDetails)):
    this._DummyRepeatIndex = i
    if RoyalG("HasOutpost", this._DummyRepeatIndex, 0) == 1
        and len(save.RoyalMaps[floor(this._DummyRepeatIndex)]) > 2:
        save.RoyalMaps[floor(this._DummyRepeatIndex)][3] += RoyalG("BarExpRate", 0, this._DummyRepeatIndex)
            * RoyalG("TotalUnitsz", this._DummyRepeatIndex, 1)
            * (save.RoyalG[3][0] / 3600)
        save.RoyalMaps[floor(this._DummyRepeatIndex)][4] += RoyalG("BarExpRate", 1, this._DummyRepeatIndex)
            * RoyalG("TotalUnitsz", this._DummyRepeatIndex, 3)
            * (save.RoyalG[3][0] / 3600)
for i in range(8):
    this._DummyRepeatIndex = i
    for index2 in range(len(save.RoyalG[round(6 + 2 * this._DummyRepeatIndex)])):
        this._DN3 = save.RoyalG[round(6 + 2 * this._DummyRepeatIndex)][index2]
        this._DN4 = save.RoyalG[round(7 + 2 * this._DummyRepeatIndex)][index2]
        if this._DN3 >= 5:
            save.RoyalMaps[floor(this._DN4)][floor(this._DN3)] += RoyalG("BarExpRate", round(this._DN3
              - 3), this._DN4)
                * (save.RoyalG[3][0] / 3600)
        if this._DN3 == 4:
            if len(save.RoyalMaps[floor(this._DN4)]) > 0
                and len(save.RoyalMaps[floor(this._DN4)]) < 2:
                save.RoyalMaps[floor(this._DN4)][0] += RoyalG("UnitSpecEffect", 4, 0)
                    * (save.RoyalG[3][0] / 3600)
            elif RoyalG("ArmoryUpgBonus", 17, 0) >= 1:
                this._DN3 = 3
                this._DN6 = -1
                if RoyalG("OutpostEXPrank", this._DN4, 0) > this._DN6:
                    this._DN3 = 3
                    this._DN6 = RoyalG("OutpostEXPrank", this._DN4, 0)
                if RoyalG("OutpostEXPrank", this._DN4, 1) > this._DN6:
                    this._DN3 = 4
                    this._DN6 = RoyalG("OutpostEXPrank", this._DN4, 1)
                if RoyalG("OutpostEXPrank", this._DN4, 2) > this._DN6:
                    this._DN3 = 5
                    this._DN6 = RoyalG("OutpostEXPrank", this._DN4, 2)
                if RoyalG("OutpostEXPrank", this._DN4, 3) > this._DN6:
                    this._DN3 = 6
                    this._DN6 = RoyalG("OutpostEXPrank", this._DN4, 3)
                if RoyalG("OutpostEXPrank", this._DN4, 4) > this._DN6:
                    this._DN3 = 7
                    this._DN6 = RoyalG("OutpostEXPrank", this._DN4, 4)
                save.RoyalMaps[floor(this._DN4)][floor(this._DN3)] += RoyalG("BarExpRate", 3, this._DN4)
                  / 2
                    * (save.RoyalG[3][0] / 3600)
save.RoyalG[3][0] = 0
```

**Uses:** `RoyalG`  
**Reads:** `CustomLists`, `RoyalG`, `RoyalMaps`  

### _customEvent_NextRound

**Tables:** `ColosseumInfo[*][11]`, `ColosseumInfo[*][14]`, `ColosseumInfo[*][8]`, `ColosseumWaves[*]`, `ColosseumWaves[*][*]`, `ColosseumWaves[*][*][*]`

```python
if this._GenINFO[35] > 0:
    if this._GenINFO[32] != 1:
        this._GenINFO[30] += this._GenINFO[33] / 3
    this._GenINFO[33] = 1
    if save.QuestComplete.Centurion4 == 0 and this._GenINFO[29] == 2:
        save.QuestStatus.Centurion4[0] = this._GenINFO[32]
    if this._GenINFO[32] < len(CustomLists.ColosseumWaves[round(this._GenINFO[29] - 1)]):
        this._GenINFO[32] += 1
        this._GenINFO[39] = this._GenINFO[32]
        this._DummyList = CustomLists.ColosseumWaves[round(this._GenINFO[29]
          - 1)][round(this._GenINFO[32]
          - 1)]
        for index in range(len(this._DummyList)):
            this._DummyNumber = index
            this._DummyList2 = this._DummyList[index]
            if "Null" != this._DummyList2[0]:
                for index2 in range(floor(this._DummyList2[1])):
                    if save.CurrentMap == 164:
                        CreateMonster(str(this._DummyList2[0]), this._DummyList2[2], round(this._DummyList2[3]
                          + 40 * (index2 - this._DummyList2[1] / 2)))
                    else:
                        CreateMonster(str(this._DummyList2[0]), this._DummyList2[2], round(this._DummyList2[3]
                          + 10 * (index2 - this._DummyList2[1] / 2)))
        if this._GenINFO[49] == 1:
            TaskProgress(0, 8, "Guild", 1)
        elif this._GenINFO[49] == 2:
            TaskProgress(0, 9, "Guild", 1)
    else:
        if this._GenINFO[49] == 1:
            TaskProgress(0, 8, "Guild", 1)
            ProgressStarsign(7, 100)
        elif this._GenINFO[49] == 2:
            TaskProgress(0, 9, "Guild", 1)
            ProgressStarsign(16, 100)
        if save.QuestComplete.Centurion5 == 0:
            save.QuestStatus.Centurion5[floor(max(this._GenINFO[29]
              - 1, 0))] = this._GenINFO[35]
        ColosseumAction(this._GenINFO[31]
          * (this._GenINFO[35] / 300)
          / max(0.2 * floor(this._GenINFO[30] / 0.2), 1), "score", "TIME_BONUS")
        t = 0
        this._GenINFO[35] = 0
        while t < 3:
            n = [t++]
            runLater(100, this.actor) with t = n given i:
                if this._GenINFO[31] > CustomLists.ColosseumInfo[round(this._GenINFO[49] - 1)][8] * pow(t[0] + 1, 2):
                    i = Engine.engine
                    save.DummyNumber4 = floor(pow(this._GenINFO[31], 0.09))
                    CreateMonster(
                        "ChestC"
                        + this._GenINFO[49], CustomLists.ColosseumInfo[round(this._GenINFO[49]
                          - 1)][11], CustomLists.ColosseumInfo[round(this._GenINFO[49]
                          - 1)][14] + 100 * t[0]
                    )
            if this._GenINFO[49] == 4 and save.QuestComplete.Centurion6 == 0:
                save.QuestStatus.Centurion6[0] = 1
            if this._GenINFO[49] == 5 and save.QuestComplete.Centurion7 == 0:
                save.QuestStatus.Centurion7[0] = 1
            if this._GenINFO[49] == 6 and save.QuestComplete.Centurion8 == 0:
                save.QuestStatus.Centurion8[0] = 1
```

**Uses:** `ColosseumAction`, `CreateMonster`, `ProgressStarsign`, `TaskProgress`  
**Reads:** `CurrentMap`, `CustomLists`, `DummyNumber4`, `QuestComplete`, `QuestStatus`  

### _customEvent_scroll4

**Tables:** `AnvilProductionInfo`

```python
if IsXYmouseWithinBounds(84, 867, 35, 431) == 1
    and save.MenuType == 4
    and this._UIinventoryOn4[10] == 1
    and this._GenINFO[19] + (save.NONdummies[0] - this._GenINFO[56]) < this._GenINFO[58]
    and this._GenINFO[19] + (save.NONdummies[0] - this._GenINFO[56]) > -1:
    this._GenINFO[19] = round(max(0, min(this._GenINFO[58]
      - 1, round(this._GenINFO[19] + (save.NONdummies[0] - this._GenINFO[56])))))
    this._GenINFO[61] = this._GenINFO[19]
    this._GenINFO[20] = 50 * this._GenINFO[19]
    for t in range(7):
        if this._UIinventoryOn4[t + 10] == 1:
            removeImage(this._UIinventory4[t + 10])
            this._UIinventoryOn4[t + 10] = 0
        if this._UIinventoryOn4[23] == 1:
            removeImage(this._UIinventory4[23])
            this._UIinventoryOn4[23] = 0
    for t in range(len(this._UIinventory4[38])):
        if this._UIinventoryOn4[38][t] == 1:
            removeImage(this._UIinventory4[38][t])
            this._UIinventoryOn4[38][t] = 0
    this._UIinventory4[10] = addImgInst("UImap" + floor(1 + this._GenINFO[19]) + ".png")
    this._UIinventory4[23] = addImgInst("Crystalpointer"
      + floor(1 + this._GenINFO[19])
      + ".png")
    if this._UIinventoryOn4[41] == 1:
        removeImage(this._UIinventory4[41])
        this._UIinventoryOn4[41] = 0
    for t in range(len(this._UIinventory4[42])):
        if this._UIinventoryOn4[42][t] == 1:
            removeImage(this._UIinventory4[42][t])
            this._UIinventoryOn4[42][t] = 0
if IsXYmouseWithinBounds(275, 651, 131, 456) == 1:
    if save.MenuType2 == 17 and this._UIinventoryOn4[0] == 1:
        this._GenINFO[1] = min(374, max(this._GenINFO[1]
          + 20 * (this._GenINFO[56] - save.NONdummies[0]), 139))
        setYForImage(this._UIinventory4[3], round(this._GenINFO[1]))
        this._GenINFO[2] = floor((this._GenINFO[1] - 139)
          / (237 / (1 + round(len(CustomLists.AnvilProductionInfo) - 3))))
    elif save.MenuType == 3 and save.OptionsList[12] == 1:
        this._GenINFO[11] = min(430, max(this._GenINFO[11]
          + 20 * (this._GenINFO[56] - save.NONdummies[0]), 134))
        setYForImage(this._UIinventory4[8], round(this._GenINFO[11]))
        this._GenINFO[13] = floor((this._GenINFO[11] - 134)
          / 296 * max(this._GenINFO[14] - 134, 0))
    elif save.MenuType == 3 and save.OptionsList[12] == 4:
        this._GenINFO[50] = min(430, max(this._GenINFO[50]
          + 20 * (this._GenINFO[56] - save.NONdummies[0]), 134))
        setYForImage(this._UIinventory4[35], round(this._GenINFO[50]))
        this._GenINFO[51] = floor((this._GenINFO[50] - 134)
          / 296 * max(this._GenINFO[52] - 134, 0))
this._GenINFO[56] = save.NONdummies[0]
```

**Uses:** `IsXYmouseWithinBounds`, `addImgInst`  
**Reads:** `CustomLists`, `MenuType`, `MenuType2`, `NONdummies`, `OptionsList`  

### _event_AnvilProdCFShold

**Inputs:** `e`

**Tables:** `AnvilProductionInfo[*][0]`, `AnvilProductionInfo[*][1]`, `AnvilProductionInfo[*][2]`, `ItemToCraftEXP[*][*][0]`

```python
if this.wrapper.enabled:
    if this._GenINFO[0] == 1:
        this._GenINFO[57] = -1
        save.ExpType = 2
        this._GenINFO[0] = 0
        attachImageToActor(this._UIinventory4[0], this.actor, 272, 71, 1)
        this._UIinventoryOn4[0] = 1
        attachImageToActor(this._UIinventory4[3], this.actor, 545, round(this._GenINFO[1]), 1)
        this._UIinventoryOn4[3] = 1
        this._GenINFO[5] = 1
    elif save.MenuType2 == 17 and this._UIinventoryOn4[0] == 1:
        save.AnvilPAstats[0] = save.Lv0[2]
          + save.SkillLevels[281] + Talent(1, 281 = ACME ANVIL)
            * floor(save.Lv0[2] / 10) + (save.AnvilPAstats[1]
              + save.AnvilPAstats[2] - (save.AnvilPAstats[3]
              + (save.AnvilPAstats[4] + save.AnvilPAstats[5])))
        if this._GenINFO[2] != this._GenINFO[3]:
            this._GenINFO[3] = this._GenINFO[2]
            this._GenINFO[5] = 1
        if this._GenINFO[8] != this._GenINFO[9]:
            this._GenINFO[9] = this._GenINFO[8]
            this._GenINFO[5] = 1
        if this._GenINFO[10] != save.Lv0[2]:
            this._GenINFO[10] = save.Lv0[2]
            this._GenINFO[5] = 1
        if this._GenINFO[8] == 2 and this._GenINFO[62] == 1:
            this._GenINFO[64] += 1
            if this._GenINFO[64] > this._GenINFO[63]
                and getMouseX() > 287
                and save.AnvilPAstats[0] > 0:
                this._GenINFO[64] = 0
                this._GenINFO[63] = max(3, 0.94 * this._GenINFO[63])
                this._DummyNumber = AnvilProduceStats("LvUps")
                if getMouseX() < 366:
                    save.AnvilPAstats[3] = round(save.AnvilPAstats[3]
                      + this._DummyNumber)
                    save.PopupType = 5
                    save.DummyNumber = this._DummyNumber
                    createRecycledActor(
                        getActorType(40), randomInt(240, 311),
                        min(getMouseY() - 20, 412), 0
                    )
                elif getMouseX() < 445:
                    save.AnvilPAstats[4] = round(save.AnvilPAstats[4]
                      + this._DummyNumber)
                    save.PopupType = 5
                    save.DummyNumber = this._DummyNumber
                    createRecycledActor(
                        getActorType(40), randomInt(318, 389),
                        min(getMouseY() - 20, 412), 0
                    )
                elif getMouseX() < 521:
                    save.AnvilPAstats[5] = round(save.AnvilPAstats[5]
                      + this._DummyNumber)
                    save.PopupType = 5
                    save.DummyNumber = this._DummyNumber
                    createRecycledActor(
                        getActorType(40), randomInt(398, 469),
                        min(getMouseY() - 20, 412), 0
                    )
    elif save.MenuType2 != 17 and this._UIinventoryOn4[0] == 1:
        if save.MenuType2 != 2:
            save.ExpType = getValueForScene(
                save.SceneEvents_n, "_DefaultExpType"
            )
        removeImage(this._UIinventory4[0])
        this._UIinventoryOn4[0] = 0
        removeImage(this._UIinventory4[3])
        this._UIinventoryOn4[3] = 0
        removeImage(this._UIinventory4[6])
        this._UIinventoryOn4[6] = 0
        if this._UIinventoryOn4[7] == 1:
            removeImage(this._UIinventory4[7])
            this._UIinventoryOn4[7] = 0
        for index in range(3):
            if this._UIinventoryOn4[2][index] == 1:
                removeImage(this._UIinventory4[2][index])
                this._UIinventoryOn4[2][index] = 0
            if this._UIinventoryOn4[4][index] == 1:
                removeImage(this._UIinventory4[4][index])
                this._UIinventoryOn4[4][index] = 0
            if this._UIinventoryOn4[5][index] == 1:
                removeImage(this._UIinventory4[5][index])
                this._UIinventoryOn4[5][index] = 0
            if this._UIinventoryOn4[1][index] == 1:
                removeImage(this._UIinventory4[1][index])
                this._UIinventoryOn4[1][index] = 0
    if this._GenINFO[5] == 1 and save.MenuType2 == 17 and this._UIinventoryOn4[0] == 1:
        this._GenINFO[5] = 0
        for t in range(3):
            if this._UIinventoryOn4[2][t] == 1:
                removeImage(this._UIinventory4[2][t])
            if t + this._GenINFO[2] in save.AnvilPAselect:
                if save.AnvilPA[floor(t + this._GenINFO[2])][0] < AnvilProduceStats("Cap"):
                    this._UIinventory4[2][t] = addImgInst("UIanvilProduce2.png")
                else:
                    this._UIinventory4[2][t] = addImgInst("UIanvilProduce3.png")
            else:
                this._UIinventory4[2][t] = addImgInst("UIanvilProduce.png")
            attachImageToActor(this._UIinventory4[2][t], this.actor, 295, 157
              + 88 * t, 1)
            this._UIinventoryOn4[2][t] = 1
        for t in range(3):
            if this._UIinventoryOn4[4][t] == 1:
                removeImage(this._UIinventory4[4][t])
            if save.AnvilPA[floor(t + this._GenINFO[2])][0] > 0:
                this._GenINFO[57] = 1
                this._UIinventory4[4][t] = addImgInst(CustomLists.AnvilProductionInfo[floor(t
                  + this._GenINFO[2])][0] + ".png")
            else:
                this._UIinventory4[4][t] = addImgInst("Blank.png")
            attachImageToActor(this._UIinventory4[4][t], this.actor, 466, 145
              + 88 * t, 1)
            this._UIinventoryOn4[4][t] = 1
        for t in range(3):
            if this._UIinventoryOn4[5][t] == 1:
                removeImage(this._UIinventory4[5][t])
            attachImageToActor(this._UIinventory4[5][t], this.actor, 297, 204
              + 88 * t, 1)
            AdjustImgInst(
                "width", this._UIinventory4[5][t], 16500
                * min(
                    1,
                    save.AnvilPA[floor(t + this._GenINFO[2])][2]
                    / CustomLists.AnvilProductionInfo[floor(t + this._GenINFO[2])][1]
                )
            )
            this._UIinventoryOn4[5][t] = 1
        for t in range(3):
            if this._UIinventoryOn4[1][t] == 1:
                removeImage(this._UIinventory4[1][t])
            if save.Lv0[2] >= CustomLists.AnvilProductionInfo[floor(t + this._GenINFO[2])][2]:
                this._UIinventory4[1][t] = addImgInst("Blank.png")
            else:
                this._UIinventory4[1][t] = addImgInst("UIanvilLock.png")
            attachImageToActor(this._UIinventory4[1][t], this.actor, 291, 141
              + 88 * t, 1)
            this._UIinventoryOn4[1][t] = 1
        if this._UIinventoryOn4[6] == 1:
            removeImage(this._UIinventory4[6])
        this._UIinventory4[6] = addImgInst("UIabot"
          + round(this._GenINFO[8] + 1)
          + ".png")
        attachImageToActor(this._UIinventory4[6], this.actor, 287, 394, 1)
        this._UIinventoryOn4[6] = 1
        if this._UIinventoryOn4[7] == 1:
            removeImage(this._UIinventory4[7])
            this._UIinventoryOn4[7] = 0
        if this._GenINFO[8] == 1:
            this._UIinventory4[7] = addImgInst(RunCodeOfType("Costs2TypeAnvilPA")
              + "_x1.png")
            attachImageToActor(this._UIinventory4[7], this.actor, 416, 416, 1)
            this._UIinventoryOn4[7] = 1
    if save.MenuType2 == 2
        and save.MenuType2TabSelected == 0
        and this._GenINFO[65] == 1:
        this._GenINFO[67] += 1
        if this._GenINFO[67] > this._GenINFO[66]:
            this._GenINFO[67] = 0
            this._GenINFO[66] = max(1, 0.94 * this._GenINFO[66])
            if "Blank" in save.InventoryOrder:
                if save.Lv0[0] > 15:
                    this._DummyText = "b"
                    if save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[2] != 0:
                        i = save.ItemDefinitionsGET
                        if "a" != str(i[str(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftNAME[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])])].typeGen).charAt(0):
                            if save.Lv0[2] >= CustomLists.ItemToCraftEXP[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])][0]:
                                if not (save.AnvilCraftStatus[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])] < 1
                                    or save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0] == 1
                                    and save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1] == 41
                                    or save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0] == 1
                                    and save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1] == 58
                                    or save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0] == 1
                                    and save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1] == 41):
                                    e = 0
                                    while e < len(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftCostsNAMES[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])]):
                                        t = e++
                                        i = save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED
                                        if not (i[str(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftCostsNAMES[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])][t])] >= save.PixelHelperActor[0].ActorEvents_29._ItemToCraftCostsAMOUNTS[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])][t]):
                                            this._DummyText = "d"
                                            break
                                        this._DummyText = "e"
                            else:
                                this._DummyText = "d"
                    if "e" == this._DummyText:
                        if save.OptionsListAccount[34] == 0
                            or "Tutorial" in getCurrentSceneName():
                            TaskProgress(0, 4, "total", 0)
                            save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[66] = new StringMap()
                            this._GenINFO[60] = 1
                            for index2 in range(len(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftCostsNAMES[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])])):
                                removeitems(
                                    str(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftCostsNAMES[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])][index2]),
                                    save.PixelHelperActor[0].ActorEvents_29._ItemToCraftCostsAMOUNTS[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])][index2], "Storage"
                                )
                            save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[70] = 0
                            save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[69] = 1
                            save.PixelHelperActor[0].ActorEvents_29._TriggerCraft = 1
                            save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
                            save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
                        else:
                            save.PopupType = 143
                            save.DummyNumber = 0
                            createRecycledActor(
                                getActorType(40),
                                getMouseX(),
                                getMouseY(), 0
                            )
                            this._GenINFO[65] = 0
            else:
                save.PopupType = 142
                save.DummyNumber = 0
                createRecycledActor(
                    getActorType(40),
                    getMouseX(),
                    getMouseY(), 0
                )
                this._GenINFO[65] = 0
```

**Uses:** `AdjustImgInst`, `AnvilProduceStats`, `RunCodeOfType`, `Talent`, `TaskProgress`, `addImgInst`, `charAt`, `removeitems`, `shout`  
**Reads:** `AnvilCraftStatus`, `AnvilPA`, `AnvilPAselect`, `AnvilPAstats`, `CustomLists`, `DummyNumber`, `ExpType`, `InventoryOrder`, `ItemDefinitionsGET`, `Lv0`, `MenuType2`, `MenuType2TabSelected`, `OptionsListAccount`, `PixelHelperActor`, `PopupType`, `SceneEvents_n`, `SkillLevels`  

### _event_AnvilProduce

**Inputs:** `graphics`, `t`, `i`

**Tables:** `AnvilProductionInfo[*][0]`, `AnvilProductionInfo[*][1]`, `AnvilProductionInfo[*][2]`, `AnvilProductionInfo[*][3]`, `CoinStrings[*]`, `ItemToCraftEXP[*][*][0]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 2 and save.Lv0[0] > 15:
        this._DummyText = "temp"
        if save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[2] != 0
            and save.MenuType2TabSelected == 0
            and "Tutorial" not in getCurrentSceneName():
            if save.Lv0[2] >= CustomLists.ItemToCraftEXP[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])][0]:
                if not (save.AnvilCraftStatus[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])] < 1
                    or save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0] == 1
                    and save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1] == 41
                    or save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0] == 1
                    and save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1] == 58
                    or save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0] == 1
                    and save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1] == 41):
                    for index in range(len(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftCostsNAMES[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])])):
                        r = save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED
                        if not (r[str(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftCostsNAMES[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])][index])] >= save.PixelHelperActor[0].ActorEvents_29._ItemToCraftCostsAMOUNTS[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])][index]):
                            this._DummyText = "d"
                            break
                        this._DummyText = "e"
            else:
                this._DummyText = "temp"
        graphics.setFont(getFont(544))
        graphics.drawString(this._DummyText, 374, 83)
    if save.MenuType2 == 17 and this._UIinventoryOn4[0] == 1:
        if this._GenINFO[57] == -1:
            this._GenINFO[57] = 0
            for index2 in range(len(save.AnvilPA)):
                if save.AnvilPA[index2][0] > 0:
                    this._GenINFO[57] = 1
        this._DummyText = if this._GenINFO[57] == 1 then "f" else "g"
        graphics.setFont(getFont(318))
        graphics.drawString(this._DummyText, 399, 84)
        for s in range(3):
            AnvilPA_entry = save.AnvilPA[floor(s + this._GenINFO[2])][0]
            if save.Lv0[2] >= CustomLists.AnvilProductionInfo[floor(s + this._GenINFO[2])][2]:
                graphics.setFont(getFont(33))
                if Language() >= 2:
                    graphics.setFont(LANGUAGEfont())
                r = save.ItemDefinitionsGET
                graphics.drawString(
                    str(r[str(CustomLists.AnvilProductionInfo[floor(s
                      + this._GenINFO[2])][0])].displayName), 295, 144
                      + 88 * s
                )
                graphics.setFont(getFont(80))
                this._DummyText = NotateNumber(save.AnvilPA[floor(s
                  + this._GenINFO[2])][2], "Big")
                  + ("/" + NotateNumber(CustomLists.AnvilProductionInfo[floor(s
                  + this._GenINFO[2])][1], "Big"))
                graphics.drawString(
                    this._DummyText,
                    round(379 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 205
                      + 88 * s
                )
                AdjustImgInst(
                    "width", this._UIinventory4[5][s], 16500
                    * min(
                        1,
                        save.AnvilPA[floor(s + this._GenINFO[2])][2]
                        / CustomLists.AnvilProductionInfo[floor(s
                          + this._GenINFO[2])][1]
                    )
                )
                graphics.setFont(getFont(33))
                if AnvilPA_entry > 10000000:
                    graphics.setFont(getFont(151))
                    this._DummyText = floor(AnvilPA_entry / 1000000) + "M"
                elif AnvilPA_entry > 0.1:
                    this._DummyText = str(round(AnvilPA_entry))
                else:
                    this._DummyText = ""
                graphics.drawString(
                    this._DummyText,
                    round(531 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE), 200 + 88
                      * s
                )
                s + this._GenINFO[2] in save.AnvilPAselect
                this._DummyText = NotateNumber(
                    AnvilPA_entry
                    * AnvilProduceStats("ProdExpBonus")
                    * CustomLists.AnvilProductionInfo[floor(s
                      + this._GenINFO[2])][3], "Big"
                ) + "_Exp"
                graphics.setFont(getFont(109))
                graphics.drawString(
                    this._DummyText,
                    round(418 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 187
                      + 88 * s
                )
                i = 0
                this._DummyNumber = 0
                o = save.AnvilPAselect
                while i < len(o):
                    r = o[i]
                    i += 1
                    if r == s + this._GenINFO[2]:
                        this._DummyNumber = round(this._DummyNumber + 1)
                if this._DummyNumber > 1.9:
                    graphics.setFont(getFont(251))
                    graphics.drawString("{" + this._DummyNumber, 440, 167 + 88 * s)
            else:
                graphics.setFont(getFont(33))
                this._DummyText = "LV." + CustomLists.AnvilProductionInfo[floor(s
                  + this._GenINFO[2])][2]
                graphics.drawString(
                    this._DummyText,
                    round(406 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 149
                      + 88 * s
                )
        if this._GenINFO[8] == 1:
            if save.AnvilPAstats[1] < 600:
                if save.Money < AnvilProduceStats("Costs1"):
                    graphics.setFont(getFont(106))
                    graphics.drawString("!", 369, 406)
                save.DummyNumber = AnvilProduceStats("Costs1")
                graphics.setFont(getFont(33))
                save.DummyNumber2 = 0
                for s in range(5):
                    if save.DummyNumber < pow(100, s):
                        break
                    o = Engine.engine
                    save.DummyNumber2 += 1
                t = 0
                while t < floor(save.DummyNumber2):
                    s = t
                    t += 1
                    if s >= round(save.DummyNumber2 - 3):
                        save.DummyNumber4 = 14.5 * max(0, round(save.DummyNumber2 - 3))
                        graphics.drawString(
                            str(CustomLists.CoinStrings[s]),
                            round(
                                341
                                + save.DummyNumber4 - 29 * ceil(
                                    len(str(save.DummyNumber)) / 2
                                ) / 2
                                + (29 - 4 * floor(save.DummyNumber2 / 5))
                                  * (save.DummyNumber2 - (s + 1))
                            ), 428
                        )
                        if len(str(save.DummyNumber)) - (2 + 2 * s) >= 0
                            and "0" != str(save.DummyNumber).charAt(len(str(save.DummyNumber)) - (2 + 2 * s)):
                            o = Engine.engine
                            save.DummyText = str(save.DummyNumber).charAt(len(str(save.DummyNumber))
                              - (2 + 2 * s)) + str(save.DummyNumber).charAt(len(str(save.DummyNumber))
                              - (1 + 2 * s))
                        else:
                            o = Engine.engine
                            save.DummyText = "@@"
                              + str(save.DummyNumber).charAt(len(str(save.DummyNumber))
                              - (1 + 2 * s))
                        graphics.drawString(
                            save.DummyText,
                            round(
                                351
                                + save.DummyNumber4 - 29 * ceil(
                                    len(str(save.DummyNumber)) / 2
                                ) / 2
                                + (29 - 4 * floor(save.DummyNumber2 / 5))
                                  * (save.DummyNumber2 - (s + 1))
                            ), 440
                        )
            else:
                graphics.setFont(getFont(106))
                graphics.drawString(":", 369, 406)
                graphics.setFont(getFont(324))
                graphics.drawString("MAX_LV", 313, 433)
            if save.AnvilPAstats[2] < 700:
                r = save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap
                if r[str(RunCodeOfType("Costs2TypeAnvilPA"))] < AnvilProduceStats("Costs2"):
                    graphics.setFont(getFont(106))
                    graphics.drawString("!", 481, 406)
                r = save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap
                r = r[str(RunCodeOfType("Costs2TypeAnvilPA"))]
                save.DummyNumber = r
                save.DummyNumber2 = AnvilProduceStats("Costs2")
                if save.DummyNumber < save.DummyNumber2:
                    graphics.setFont(getFont(74))
                else:
                    graphics.setFont(getFont(33))
                save.DummyText2 = NotateNumber(save.DummyNumber, "Big")
                  + "]" + NotateNumber(save.DummyNumber2, "Big")
                graphics.drawString(
                    save.DummyText2, 441, 438
                )
            else:
                graphics.setFont(getFont(106))
                graphics.drawString(":", 481, 406)
                graphics.setFont(getFont(324))
                graphics.drawString("MAX_LV", 441, 437)
        elif this._GenINFO[8] == 2:
            if save.AnvilPAstats[0] > 0:
                save.DummyNumber4 = 1
            else:
                save.DummyNumber4 = 0
            save.DummyText2 = NotateNumber(
                100
                * (AnvilProduceStats("ProdExpBonus") - 1), "Big"
            ) + "%"
            graphics.setFont(getFont(33))
            graphics.drawString(
                save.DummyText2,
                round(
                    324
                    - (
                        graphics.font.getTextWidth(save.DummyText2) / Engine.SCALE + 22
                        * save.DummyNumber4
                    ) / 2
                ), 435
            )
            save.DummyText2 = str(NotateNumber(3600
              * AnvilProduceStats("ProductionSpeed"), "Big"))
            graphics.drawString(
                save.DummyText2,
                round(
                    404
                    - (
                        graphics.font.getTextWidth(save.DummyText2) / Engine.SCALE + 22
                        * save.DummyNumber4
                    ) / 2
                ), 435
            )
            save.DummyText2 = str(NotateNumber(AnvilProduceStats("Cap"), "Big"))
            graphics.drawString(
                save.DummyText2,
                round(
                    483
                    - (
                        graphics.font.getTextWidth(save.DummyText2) / Engine.SCALE + 22
                        * save.DummyNumber4
                    ) / 2
                ), 435
            )
            save.DummyText2 = str(save.AnvilPAstats[0])
            graphics.drawString(
                save.DummyText2,
                round(
                    546
                    - graphics.font.getTextWidth(save.DummyText2) / Engine.SCALE / 2
                ), 435
            )
            if save.AnvilPAstats[0] > 0:
                graphics.setFont(getFont(106))
                save.DummyText2 = NotateNumber(
                    100
                    * (AnvilProduceStats("ProdExpBonus") - 1), "Big"
                ) + "%"
                graphics.drawString(
                    "@",
                    round(
                        326
                        - (
                            getFont(33).getTextWidth(save.DummyText2)
                              / Engine.SCALE + 22
                        ) / 2
                        + getFont(33).getTextWidth(save.DummyText2) / Engine.SCALE
                    ), 431
                )
                save.DummyText2 = str(NotateNumber(3600
                  * AnvilProduceStats("ProductionSpeed"), "Big"))
                graphics.drawString(
                    "@",
                    round(
                        406
                        - (
                            getFont(33).getTextWidth(save.DummyText2)
                              / Engine.SCALE + 22
                        ) / 2
                        + getFont(33).getTextWidth(save.DummyText2) / Engine.SCALE
                    ), 431
                )
                save.DummyText2 = str(NotateNumber(AnvilProduceStats("Cap"), "Big"))
                graphics.drawString(
                    "@",
                    round(
                        485
                        - (
                            getFont(33).getTextWidth(save.DummyText2)
                              / Engine.SCALE + 22
                        ) / 2
                        + getFont(33).getTextWidth(save.DummyText2) / Engine.SCALE
                    ), 431
                )
```

**Uses:** `AdjustImgInst`, `AnvilProduceStats`, `LANGUAGEfont`, `Language`, `NotateNumber`, `RunCodeOfType`, `charAt`, `drawString`, `getTextWidth`, `setFont`  
**Reads:** `AnvilCraftStatus`, `AnvilPA`, `AnvilPAselect`, `AnvilPAstats`, `CustomLists`, `DummyNumber`, `DummyNumber2`, `DummyNumber4`, `DummyText`, `DummyText2`, `ItemDefinitionsGET`, `Lv0`, `MenuType2`, `MenuType2TabSelected`, `Money`, `PixelHelperActor`  

### _event_AnvilTab

**Tables:** `AnvilProductionInfo[*][2]`, `Hints`, `Hints[*]`, `Hints[*][*][0]`

```python
if this.wrapper.enabled:
    if getMouseY() > 63 and getMouseY() < 139:
        if save.MenuType2 == 2
            and save.PixelHelperActor[0].ActorEvents_29._UIAnvilOn[26] == 1:
            if "Tutorial" not in getCurrentSceneName()
                and getMouseX() > 460
                and getMouseX() < 569:
                save.OptionsListAccount[21] = 1
                save.MenuType2 = 17
                save.MenuType = 1
                this._GenINFO[0] = 1
        elif save.MenuType2 == 17
            and save.PixelHelperActor[0].ActorEvents_29._UIAnvilOn[26] == 0
            and getMouseX() > 259
            and getMouseX() < 368:
            save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[3] = -1
            save.MenuType = 0.1
            save.MenuType2 = 2
    if save.MenuType2 == 17 and this._UIinventoryOn4[0] == 1:
        for i in range(3):
            if getMouseX() > 287
                and getMouseX() < 380
                and getMouseY() > 156 + 88 * i
                and getMouseY() < 203 + 88 * i:
                if round(this._GenINFO[7] + 1) >= this._GenINFO[6]:
                    this._GenINFO[7] = 0
                else:
                    this._GenINFO[7] = round(this._GenINFO[7] + 1)
                if save.Lv0[2] >= CustomLists.AnvilProductionInfo[floor(i + this._GenINFO[2])][2]:
                    save.AnvilPAselect[floor(this._GenINFO[7])] = round(i
                      + this._GenINFO[2])
                    this._GenINFO[5] = 1
                break
        if getMouseY() > 403 and getMouseY() < 454:
            if this._GenINFO[8] == 0:
                if getMouseX() > 318 and getMouseX() < 405:
                    this._GenINFO[8] = 1
                elif getMouseX() > 435 and getMouseX() < 525:
                    this._GenINFO[8] = 2
            elif this._GenINFO[8] == 1:
                if getMouseX() > 514 and getMouseX() < 571:
                    this._GenINFO[8] = 0
                elif getMouseX() > 289 and getMouseX() < 393:
                    if save.OptionsListAccount[34] == 0:
                        if save.AnvilPAstats[1] < 600
                            and save.Money >= AnvilProduceStats("Costs1"):
                            save.Money -= AnvilProduceStats("Costs1")
                            save.AnvilPAstats[1] += 1
                            save.PopupType = 5
                            save.DummyNumber = 1
                            createRecycledActor(
                                getActorType(40),
                                getMouseX() - 47 + randomInt(-30, 30),
                                min(getMouseY() - 20, 412), 0
                            )
                    else:
                        save.PopupType = 143
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40),
                            getMouseX(),
                            getMouseY(), 0
                        )
                elif getMouseX() > 413 and getMouseX() < 504:
                    if save.OptionsListAccount[34] == 0:
                        if save.AnvilPAstats[2] < 700:
                            s = save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap
                            r = str(RunCodeOfType("Costs2TypeAnvilPA"))
                            if s[r] >= AnvilProduceStats("Costs2"):
                                save.DummyText2 = str(RunCodeOfType("Costs2TypeAnvilPA"))
                                r = AnvilProduceStats("Costs2")
                                save.DummyNumber4 = r
                                for index in range(floor(save.InventorySlotsOwned)):
                                    if save.DummyNumber4 <= 0:
                                        break
                                    if save.InventoryOrder[index] == save.DummyText2:
                                        save.DummyNumber3 = save.DummyNumber4
                                        save.DummyNumber4 -= min(
                                            save.ItemQuantity[index],
                                            save.DummyNumber3
                                        )
                                        s = save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap
                                        r = save.DummyText2
                                        o = save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap
                                        s[r] = o[save.DummyText2]
                                          - min(save.ItemQuantity[index], save.DummyNumber3)
                                        save.ItemQuantity[index] = round(save.ItemQuantity[index]
                                          - min(save.ItemQuantity[index], save.DummyNumber3))
                                        if save.ItemQuantity[index] <= 0:
                                            save.ItemQuantity[index] = 0
                                            save.InventoryOrder[index] = "Blank"
                                this._GenINFO[5] = 1
                                save.AnvilPAstats[2] += 1
                                save.PopupType = 5
                                save.DummyNumber = 1
                                createRecycledActor(
                                    getActorType(40),
                                    getMouseX() - 47 + randomInt(-30, 30),
                                    min(getMouseY() - 20, 412), 0
                                )
                    else:
                        save.PopupType = 143
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40),
                            getMouseX(),
                            getMouseY(), 0
                        )
            elif this._GenINFO[8] == 2:
                if getMouseX() > 566 and getMouseX() < 625:
                    this._GenINFO[8] = 0
                elif getMouseX() > 287 and save.AnvilPAstats[0] > 0:
                    this._DummyNumber = AnvilProduceStats("LvUps")
                    if getMouseX() < 366:
                        save.AnvilPAstats[3] = round(save.AnvilPAstats[3]
                          + this._DummyNumber)
                        save.PopupType = 5
                        save.DummyNumber = this._DummyNumber
                        createRecycledActor(
                            getActorType(40), randomInt(240, 311),
                            min(getMouseY() - 20, 412), 0
                        )
                    elif getMouseX() < 445:
                        save.AnvilPAstats[4] = round(save.AnvilPAstats[4]
                          + this._DummyNumber)
                        save.PopupType = 5
                        save.DummyNumber = this._DummyNumber
                        createRecycledActor(
                            getActorType(40), randomInt(318, 389),
                            min(getMouseY() - 20, 412), 0
                        )
                    elif getMouseX() < 521:
                        save.AnvilPAstats[5] = round(save.AnvilPAstats[5]
                          + this._DummyNumber)
                        save.PopupType = 5
                        save.DummyNumber = this._DummyNumber
                        createRecycledActor(
                            getActorType(40), randomInt(398, 469),
                            min(getMouseY() - 20, 412), 0
                        )
    elif save.MenuType == 3 and save.OptionsList[12] == 1:
        if getMouseX() > 400
            and getMouseX() < 600
            and getMouseY() > 156
            and getMouseY() < 452:
            r = floor((getMouseY() + 6 - (143 - round(this._GenINFO[13]))) / 24)
            save.DummyNumber2 = r
            if "???" != this._GenINFO[16][floor(save.DummyNumber2)]
                and "_Hints" not in str(this._GenINFO[16][floor(save.DummyNumber2)]):
                if this._GenINFO[16][floor(save.DummyNumber2)] == this._GenINFO[15]:
                    this._GenINFO[15] = "nuuut"
                    this._GenINFO[18] = "temp"
                else:
                    this._GenINFO[15] = this._GenINFO[16][floor(save.DummyNumber2)]
                    this._GenINFO[18] = "*"
                      + this._GenINFO[17][floor(save.DummyNumber2)]
                    for index2 in range(len(CustomLists.Hints)):
                        save.DummyNumber4 = index2
                        for index3 in range(len(CustomLists.Hints[floor(save.DummyNumber4)])):
                            if this._GenINFO[15] == CustomLists.Hints[floor(save.DummyNumber4)][index3][0]
                                and save.HintStatus[floor(save.DummyNumber4)][index3] == 0:
                                save.HintStatus[floor(save.DummyNumber4)][index3] = 1
        elif "nuuut" == this._GenINFO[15]:
            this._DummyNumber = floor((getMouseX() - 659) / 94) + 3
                * floor((getMouseY() - 203) / 73)
            if IsXYmouseWithinBounds(671, 939, 209, 290) == 1
                and this._DummyNumber >= 0:
                CustomLists
    elif save.MenuType == 3 and save.OptionsList[12] == 2:
        if IsXYmouseWithinBounds(840, 945, 417, 462) == 1:
            save.MenuType = 0
            save.MenuType2 = 72
        elif IsXYmouseWithinBounds(576, 760, 417, 462) == 1:
            if not isTransitioning():
                this._DummyNumber2 = 0
                s = save.BundlesReceived
                if s[FirebaseStorage.getServerVarLoadString("GemBundleOffer3")] != 1:
                    this._DummyNumber2 = round(this._DummyNumber2 + 1)
                s = save.BundlesReceived
                if s[FirebaseStorage.getServerVarLoadString("GemBundleOffer2")] != 1:
                    this._DummyNumber2 = round(this._DummyNumber2 + 1)
                s = save.BundlesReceived
                if s[FirebaseStorage.getServerVarLoadString("GemBundleOffer")] != 1:
                    this._DummyNumber2 = round(this._DummyNumber2 + 1)
                if this._DummyNumber2 >= 1:
                    GemShop(3, -1, -1)
        elif IsXYmouseWithinBounds(403, 506, 417, 462) == 1:
            if save.NONdummies[37] == 1:
                save.NONdummies[37] = 0
            else:
                save.NONdummies[37] = 1
    runLater(10, this.actor):
        this._GenINFO[4] = 0
        this._GenINFO[12] = 0
        this._GenINFO[53] = 0
        this._GenINFO[62] = 0
        this._GenINFO[63] = 25
        this._GenINFO[64] = 0
        this._GenINFO[65] = 0
        this._GenINFO[66] = 25
        this._GenINFO[67] = 0
        this._GenINFO[75] = 0
        this._GenINFO[76] = 0.5
        this._GenINFO[77] = 0.5
    if this._UIinventoryOn4[22] == 1:
        removeImage(this._UIinventory4[22])
        this._UIinventoryOn4[22] = 0
```

**Uses:** `AnvilProduceStats`, `GemShop`, `IsXYmouseWithinBounds`, `RunCodeOfType`  
**Reads:** `AnvilPAselect`, `AnvilPAstats`, `BundlesReceived`, `CustomLists`, `DummyNumber`, `DummyNumber2`, `DummyNumber3`, `DummyNumber4`, `DummyText2`, `HintStatus`, `InventoryOrder`, `InventorySlotsOwned`, `ItemQuantity`, `Lv0`, `MenuType`, `MenuType2`, `Money`, `NONdummies`, `OptionsList`, `OptionsListAccount`, `PixelHelperActor`, `PopupType`  

### _event_AutoCastAttacks

**Inputs:** `e`

**Tables:** `RANDOlist[43]`, `TalentIconNames[*]`

```python
if this.wrapper.enabled
    and save.OptionsList[25] == 1
    and save.PlayerAutoMoveTOGGLE == 1
    and save.PlayerHP > 0.1
    and "Da" != Player("actor")[0].getAnimation()
    and save.AttackSelected == -1:
    this._BuffsActiveID = []
    for i in range(len(save.BuffsActive)):
        if save.BuffsActive[i][1] > 20
            or save.BuffsActive[i][0] == 168
            or save.BuffsActive[i][0] == 198
            or save.BuffsActive[i][0] == 318
            or save.BuffsActive[i][0] == 423:
            this._BuffsActiveID.push(save.BuffsActive[i][0])
    for i in range(4):
        this._DummyNumber = i
        for i in range(6):
            this._DummyText = str(save.AttackLoadout[floor(this._DummyNumber)][i])
            if Dungon() == -1 or str(this._DummyText) in CustomLists.RANDOlist[43]:
                if "Null" != this._DummyText
                    and save.AttackCooldowns[this._DummyText] <= 0:
                    i = save.AttackMoveGET
                    this._DummyMap = i[str(CustomLists.TalentIconNames[floor(this._DummyText)])]
                    if save.PlayerMP >= this._DummyMap.manaCost:
                        if this._DummyMap.AFKactivity != save.ExpType
                            and this._DummyMap.AFKactivity != -1:
                            if this._DummyMap.AFKactivity == 0:
                                i = save.MonsterDefinitionsGET
                                i = "FIGHTING" == i[save.AFKtarget].AFKtype
                            else:
                                i = false
                        else:
                            i = true
                    else:
                        i = false
                    if i:
                        if "auto" == this._DummyMap.AFKtype:
                            i = Engine.engine
                            save.AttackSelected = this._DummyText
                        elif "buff" == this._DummyMap.AFKtype:
                            if this._DummyText in this._BuffsActiveID:
                                if save.BuffsActive[this._BuffsActiveID.indexOf(this._DummyText)][1] < 10:
                                    i = Engine.engine
                                    save.AttackSelected = this._DummyText
                            else:
                                i = Engine.engine
                                save.AttackSelected = this._DummyText
                        else:
                            if "line" not in str(this._DummyMap.AFKtype):
                                i = save.OtherPlayers
                                i = null != i[str(save.UserInfo[0])].ActorEvents_20._TargetEnemy and "target" in str(this._DummyMap.AFKtype)
                            else:
                                i = true
                            if i:
                                i = 0
                                while i < len(save.MapMonstersList):
                                    r = i++
                                    if save.MonsterWillDie[r + 1] == 0
                                        and save.MonsterAlive[r + 1] == 1:
                                        if "multi" not in str(this._DummyMap.AFKtype):
                                            temp = save.OtherPlayers
                                            temp = temp[str(save.UserInfo[0])].ActorEvents_20._PlayerNode == save.MapMonstersList[r].ActorEvents_1._MonsterNODE
                                        else:
                                            temp = true
                                        if temp:
                                            r = save.MapMonstersList[r].getXCenter()
                                            temp = save.OtherPlayers
                                            this._DummyNumber2 = r
                                              - temp[str(save.UserInfo[0])].getXCenter()
                                            r = save.OtherPlayers
                                            if r[str(save.UserInfo[0])].ActorEvents_20._PlayerDirection == 1:
                                                if this._DummyNumber2 < this._DummyMap.AFKrange
                                                    and this._DummyNumber2 > 0:
                                                    i = Engine.engine
                                                    save.AttackSelected = this._DummyText
                                                    break
                                            elif this._DummyNumber2 > -1 * this._DummyMap.AFKrange
                                                and this._DummyNumber2 < 0:
                                                i = Engine.engine
                                                save.AttackSelected = this._DummyText
                                                break
                            if "circle" in str(this._DummyMap.AFKtype):
                                i = 0
                                while i < len(save.MapMonstersList):
                                    temp = i++
                                    if save.MonsterWillDie[temp + 1] == 0
                                        and save.MonsterAlive[temp + 1] == 1:
                                        r = save.MapMonstersList[temp].getXCenter()
                                        temp = save.MapMonstersList[temp].getYCenter()
                                        o = save.OtherPlayers
                                        o = o[str(save.UserInfo[0])].getXCenter()
                                        this._DummyNumber2 = DistanceEqn(
                                            r, temp, o,
                                            save.OtherPlayers[str(save.UserInfo[0])].getYCenter()
                                        )
                                        if this._DummyNumber2 < this._DummyMap.AFKrange
                                            and this._DummyNumber2 > 0:
                                            i = Engine.engine
                                            save.AttackSelected = this._DummyText
                                            break
                if save.AttackSelected != -1:
                    break
        if save.AttackSelected != -1:
            break
```

**Uses:** `DistanceEqn`, `Dungon`, `Player`, `getAnimation`, `getXCenter`, `getYCenter`, `indexOf`, `push`  
**Reads:** `AFKtarget`, `AttackCooldowns`, `AttackLoadout`, `AttackMoveGET`, `AttackSelected`, `BuffsActive`, `CustomLists`, `ExpType`, `MapMonstersList`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterWillDie`, `OptionsList`, `OtherPlayers`, `PlayerAutoMoveTOGGLE`, `PlayerHP`, `PlayerMP`, `UserInfo`  

### _event_ClickQuickCraft

**Tables:** `AnvilProductionInfo[*][0]`, `ItemToCraftEXP[*][*][0]`, `MapDetails[*][2][0]`, `MapDetails[*][2][1]`

```python
MapDetails_entry = CustomLists.MapDetails[floor(this._DummyRepeatIndex)][2][0]
if this.wrapper.enabled:
    if save.MenuType2 == 2
        and IsXYmouseWithinBounds(369, 459, 78, 121) == 1
        and save.MenuType2TabSelected == 0:
        this._GenINFO[65] = 1
        if "Blank" in save.InventoryOrder:
            if save.Lv0[0] > 15:
                this._DummyText = "b"
                if save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[2] != 0:
                    if save.Lv0[2] >= CustomLists.ItemToCraftEXP[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])][0]:
                        if not (save.AnvilCraftStatus[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])] < 1
                            or save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0] == 1
                            and save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1] == 41
                            or save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0] == 1
                            and save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1] == 58
                            or save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0] == 1
                            and save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1] == 41):
                            e = 0
                            while e < len(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftCostsNAMES[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])]):
                                i = e++
                                s = save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED
                                if not (s[str(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftCostsNAMES[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])][i])] >= save.PixelHelperActor[0].ActorEvents_29._ItemToCraftCostsAMOUNTS[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])][i]):
                                    this._DummyText = "d"
                                    break
                                this._DummyText = "e"
                    else:
                        this._DummyText = "d"
                if "e" == this._DummyText:
                    if save.OptionsListAccount[34] == 0
                        or "Tutorial" in getCurrentSceneName():
                        TaskProgress(0, 4, "total", 0)
                        save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[66] = new StringMap()
                        this._GenINFO[60] = 1
                        for index in range(len(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftCostsNAMES[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])])):
                            removeitems(
                                str(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftCostsNAMES[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])][index]),
                                save.PixelHelperActor[0].ActorEvents_29._ItemToCraftCostsAMOUNTS[floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[0])][floor(save.PixelHelperActor[0].ActorEvents_29._ItemToCraftID[1])][index], "Storage"
                            )
                        save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[70] = 0
                        save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[69] = 1
                        this._GenINFO[78] = 1
                        save.PixelHelperActor[0].ActorEvents_29._TriggerCraft = 1
                        PlaySound("bAnvil" + randomInt(1, 3))
                        save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
                        save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
                        runLater(30, this.actor):
                            save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
                            save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
                    else:
                        save.PopupType = 143
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40),
                            getMouseX(),
                            getMouseY(), 0
                        )
        else:
            save.PopupType = 142
            save.DummyNumber = 0
            createRecycledActor(
                getActorType(40),
                getMouseX(),
                getMouseY(), 0
            )
    if save.MenuType2 == 17 and this._UIinventoryOn4[0] == 1:
        if getMouseX() > 539
            and getMouseX() < 598
            and getMouseY() > 122
            and getMouseY() < 398:
            this._GenINFO[4] = 1
        elif IsXYmouseWithinBounds(394, 471, 81, 119) == 1:
            save.DummyNumber3 = AnvilProduceStats("QuickDespositALL")
            this._GenINFO[5] = 1
            this._GenINFO[57] = -1
        elif getMouseX() > 462
            and getMouseX() < 539
            and getMouseY() > 139
            and getMouseY() < 390:
            if save.OptionsListAccount[34] == 0:
                save.DummyNumber3 = floor((getMouseY() - 139) / 88 + this._GenINFO[2])
                if save.AnvilPA[floor(save.DummyNumber3)][0] > 0:
                    save.DummyPixelType = 1
                    save.DummyText = str(CustomLists.AnvilProductionInfo[floor(save.DummyNumber3)][0])
                    save.DummyNumber4 = min(
                        save.AnvilPA[floor(save.DummyNumber3)][0],
                        MaxCapacity("bCraft")
                    )
                    createRecycledActor(
                        getActorType(131),
                        getMouseX(),
                        getMouseY(), 0
                    )
            else:
                save.PopupType = 143
                save.DummyNumber = 0
                createRecycledActor(
                    getActorType(40),
                    getMouseX(),
                    getMouseY(), 0
                )
        elif this._GenINFO[8] == 2:
            this._GenINFO[62] = 1
    elif save.MenuType == 3 and save.OptionsList[12] == 1:
        if getMouseY() > 125
            and getMouseY() < 472
            and getMouseX() > 615
            and getMouseX() < 670:
            this._GenINFO[12] = 1
    elif save.MenuType == 3
        and save.OptionsList[12] == 4
        and getMouseY() > 125
        and getMouseY() < 472
        and getMouseX() > 615
        and getMouseX() < 670:
        this._GenINFO[53] = 1
    if getMouseX() < 65
        and getMouseY() < 65
        and (save.MenuType == 0 and save.MenuType2 == 0 or save.MenuType == 6 and save.AttackSelected == -1)
        and this._UIinventoryOn4[22] == 0
        and this._UIinventoryOn4[21] == 1:
        s = CustomMaps.NonAFKscreens
        if str(save.CurrentMap) not in CustomMaps.NonAFKscreens:
            save.MenuType = 0
            save.MenuType2 = 0
            GrowImgInstREAL(this._UIinventory4[21], 100, 100, 0.4, "none")
            attachImageToActor(this._UIinventory4[22], this.actor, 82, 5, 1)
            this._GenINFO[26] = HourlyKillRate("SurvivabilityPCT")
            this._UIinventoryOn4[22] = 1
            this._GenINFO[25] = 0
    if save.MenuType2 == 4
        and save.PixelHelperActor[0].ActorEvents_29._UIinventoryOn[187] == 1
        and IsXYmouseWithinBounds(273, 338, 441, 471) == 1:
        if save.OptionsListAccount[3] == 0:
            save.OptionsListAccount[3] = 1
            if save.OptionsListAccount[4] == 0:
                save.OptionsListAccount[4] = 1
                save.DummyText3 = "KillDialogueEarly"
                if save.Lv0[0] < 8:
                    this._DummyText = "And_I_gotta_say_"
                      + save.UserInfo[0] + ",_I'm_impressed!_Most_players_don't_find_this_feature_until_lv_15_at_least!"
                    save.DummyNumber = 16
                elif save.Lv0[0] > 14:
                    this._DummyText = "Wait,_you're_lv_"
                      + round(save.Lv0[0]) + "?_Ooof,_sorry_you_had_to_go_that_whole_time_without_this_on!"
                    save.DummyNumber = 16
                else:
                    this._DummyText = "Well,_see_ya_lol"
                    save.DummyNumber = 11
                save.DummyText2 = str(DialogueETC("Lava_Flame2", "You_just_enabled_Quick_Tap!temp@_With_this_on,_you_can_buy_and_sell_items_by_just_clicking,_no_need_to_drag!temp@temp"
                  + this._DummyText, 14, 370))
        else:
            save.OptionsListAccount[3] = 0
    if save.MenuType2 == 17
        and this._UIinventoryOn4[0] == 1
        and this._GenINFO[8] == 1
        and IsXYmouseWithinBounds(289, 504, 403, 454) == 1:
        this._GenINFO[75] = 1
    if this._GenINFO[29] != 0
        and this._GenINFO[35] > 0
        and IsXYmouseWithinBounds(0, 370, 0, 90) == 1:
        save.BlockMovement = 1
    if save.MenuType == 4 and RoyalG("KingdomEnabled", 0, 0) == 1:
        if this._GenINFO[81] == 0:
            this._DummyRepeatIndex = 50
            this._DummyRepeatIndex2 = -1
            for index2 in range(len(this._MapsUnlocked)):
                this._DummyList = []
                this._DummyList.push(CustomLists.MapDetails[floor(this._MapsUnlocked[index2])][2][0]
                  + 15)
                this._DummyList.push(CustomLists.MapDetails[floor(this._MapsUnlocked[index2])][2][1])
                this._DummyList.push(DistanceEqn(this._DummyList[0], this._DummyList[1]
                  + 4, getMouseX(), getMouseY()))
                if this._DummyList[2] < this._DummyRepeatIndex:
                    this._DummyRepeatIndex = this._DummyList[2]
                    if this._DummyList[1] < 800:
                        this._DummyRepeatIndex2 = this._MapsUnlocked[index2]
                if index2 == round(len(this._MapsUnlocked) - 1)
                    and this._DummyRepeatIndex < 30
                    and len(save.RoyalMaps[floor(this._DummyRepeatIndex2)]) > 1:
                    this._GenINFO[83] = this._DummyRepeatIndex2
                    if RoyalG("CanWeDoubleConnect", 0, 0) == 1:
                        save.RoyalMaps[floor(this._GenINFO[83])][8] = -1
                        save.RoyalMaps[floor(this._GenINFO[83])][9] = -1
        if this._GenINFO[81] == 2:
            this._DN3 = -1
            for index3 in range(50):
                this._DummyRepeatIndex = index3 + 50 * this._GenINFO[19]
                this._DummyText = ""
                this._DummyList = []
                for index4 in range(len(save.RoyalG[round(7 + 2 * this._GenINFO[19])])):
                    if save.RoyalG[round(7 + 2 * this._GenINFO[19])][index4] == round(this._DummyRepeatIndex):
                        this._DummyText += str("....=;'/".split("")[floor(save.RoyalG[round(6
                          + 2 * this._GenINFO[19])][index4])])
                        this._DummyList.push(index4)
                if "" != this._DummyText
                    and IsXYmouseWithinBounds(round(15 + MapDetails_entry - getFont(784).getTextWidth(this._DummyText) / Engine.SCALE / 2), round(13 + MapDetails_entry + getFont(784).getTextWidth(this._DummyText) / Engine.SCALE / 2), round(CustomLists.MapDetails[floor(this._DummyRepeatIndex)][2][1] + -12), round(CustomLists.MapDetails[floor(this._DummyRepeatIndex)][2][1] + 10)) == 1
                    and this._DN3 == -1:
                    this._DN3 = this._DummyList[floor(min(floor((getMouseX() - round(15 + MapDetails_entry - getFont(784).getTextWidth(this._DummyText) / Engine.SCALE / 2))
                      / 16), round(len(this._DummyList)
                      - 1)))]
                    break
            if this._DN3 >= 0:
                this._GenINFO[84] = this._DN3
```

**Uses:** `AnvilProduceStats`, `DialogueETC`, `DistanceEqn`, `GrowImgInstREAL`, `HourlyKillRate`, `IsXYmouseWithinBounds`, `MaxCapacity`, `PlaySound`, `RoyalG`, `TaskProgress`, `getTextWidth`, `push`, `removeitems`, `shout`, `split`  
**Reads:** `AnvilCraftStatus`, `AnvilPA`, `AttackSelected`, `BlockMovement`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DummyNumber`, `DummyNumber3`, `DummyNumber4`, `DummyPixelType`, `DummyText`, `DummyText2`, `DummyText3`, `InventoryOrder`, `Lv0`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `OptionsList`, `OptionsListAccount`, `PixelHelperActor`, `PopupType`, `RoyalG`, `RoyalMaps`, `UserInfo`  

### _event_CodexStuffs

**Inputs:** `e`

**Tables:** `CharFamInfo[*][0]`, `CharFamInfo[*][1]`, `CharFamInfo[*][2]`

```python
if this.wrapper.enabled:
    if save.MenuType == 3
        and save.OptionsList[12] == 1
        and this._UIinventoryOn4[8] == 0:
        attachImageToActor(this._UIinventory4[8], this.actor, 625, round(this._GenINFO[11]), 1)
        this._UIinventoryOn4[8] = 1
        attachImageToActor(this._UIinventory4[9], this.actor, 402, 10, 1)
        this._UIinventoryOn4[9] = 1
    elif not (save.MenuType == 3
        and save.OptionsList[12] == 1
        and this._UIinventoryOn4[8] == 1
        or (save.MenuType != 3 or save.OptionsList[12] == 1)
        and save.MenuType == 3
        or this._UIinventoryOn4[8] != 1):
        removeImage(this._UIinventory4[8])
        this._UIinventoryOn4[8] = 0
        removeImage(this._UIinventory4[9])
        this._UIinventoryOn4[9] = 0
    if save.MenuType == 3
        and save.OptionsList[12] == 4
        and this._UIinventoryOn4[35] == 0:
        attachImageToActor(this._UIinventory4[35], this.actor, 625, round(this._GenINFO[50]), 1)
        this._UIinventoryOn4[35] = 1
        for i in range(len(this._UIinventory4[36])):
            if this._UIinventoryOn4[36][i] == 0:
                attachImageToActor(this._UIinventory4[36][i], this.actor, 401, 10, 1)
                this._UIinventoryOn4[36][i] = 1
        for i in range(len(this._UIinventory4[39])):
            if CustomLists.CharFamInfo[i][2] != 3
                and CustomLists.CharFamInfo[i][2] != 0
                or CustomLists.CharFamInfo[i][2] == 3
                and null != cache.DNSM.FamBonusQTYs[str(2 * (i + 1))]:
                attachImageToActor(
                    this._UIinventory4[39][i], this.actor,
                    round(CustomLists.CharFamInfo[i][0] - 10),
                    round(CustomLists.CharFamInfo[i][1] - 10), 1
                )
                this._UIinventoryOn4[39][i] = 1
        setOrderForImage(
            this._UIinventory4[39][9],
            getOrderForImage(this._UIinventory4[39][39])
        )
        setOrderForImage(
            this._UIinventory4[39][11],
            getOrderForImage(this._UIinventory4[39][39])
        )
        setOrderForImage(
            this._UIinventory4[39][21],
            getOrderForImage(this._UIinventory4[39][39])
        )
        setOrderForImage(
            this._UIinventory4[39][24],
            getOrderForImage(this._UIinventory4[39][39])
        )
        setOrderForImage(
            this._UIinventory4[39][33],
            getOrderForImage(this._UIinventory4[39][39])
        )
        setOrderForImage(
            this._UIinventory4[39][35],
            getOrderForImage(this._UIinventory4[39][39])
        )
        attachImageToActor(this._UIinventory4[37], this.actor, 401, 134, 1)
        this._UIinventoryOn4[37] = 1
    elif (save.MenuType != 3 or save.OptionsList[12] != 4 or this._UIinventoryOn4[35] != 1)
        and (save.MenuType == 3 and save.OptionsList[12] != 4 or save.MenuType != 4)
        and this._UIinventoryOn4[35] == 1:
        removeImage(this._UIinventory4[35])
        this._UIinventoryOn4[35] = 0
        for i in range(len(this._UIinventory4[36])):
            if this._UIinventoryOn4[36][i] == 1:
                removeImage(this._UIinventory4[36][i])
                this._UIinventoryOn4[36][i] = 0
        for i in range(len(this._UIinventory4[39])):
            if this._UIinventoryOn4[39][i] == 1:
                removeImage(this._UIinventory4[39][i])
                this._UIinventoryOn4[39][i] = 0
        removeImage(this._UIinventory4[37])
        this._UIinventoryOn4[37] = 0
```

**Reads:** `CustomLists`, `DNSM`, `MenuType`, `OptionsList`  

### _event_Colosseum

**Inputs:** `e`

**Tables:** `ColosseumInfo`, `ColosseumInfo[*][0]`, `ColosseumInfo[*][10]`, `ColosseumInfo[*][12]`, `ColosseumInfo[*][13]`, `ColosseumInfo[*][3]`, `ColosseumInfo[*][6]`, `ColosseumInfo[*][7]`, `ColosseumInfo[*][9]`

```python
if this.wrapper.enabled:
    if this._GenINFO[29] != 0 and this._UIinventoryOn4[24] == 0:
        attachImageToActor(this._UIinventory4[24], this.actor, 10, 8, 1)
        this._UIinventoryOn4[24] = 1
        attachImageToActor(this._UIinventory4[25], this.actor, 26, 14, 1)
        this._UIinventoryOn4[25] = 1
        attachImageToActor(this._UIinventory4[31], this.actor, 308, 8, 1)
        this._UIinventoryOn4[31] = 1
        attachImageToActor(this._UIinventory4[30], this.actor, 308, 8, 1)
        this._UIinventoryOn4[30] = 1
        attachImageToActor(this._UIinventory4[32], this.actor, 308, 43, 1)
        this._UIinventoryOn4[32] = 1
        attachImageToActor(this._UIinventory4[27], this.actor, 22, 67, 1)
        this._UIinventoryOn4[27] = 1
        attachImageToActor(this._UIinventory4[28], this.actor, 23, 67, 1)
        this._UIinventoryOn4[28] = 1
        attachImageToActor(this._UIinventory4[29], this.actor, 23, 66, 1)
        this._UIinventoryOn4[29] = 1
    elif this._GenINFO[29] != 0 and this._UIinventoryOn4[24] == 1:
        this._GenINFO[36] = floor(this._GenINFO[30])
        if this._GenINFO[36] != this._GenINFO[37]:
            this._GenINFO[37] = this._GenINFO[36]
            if this._UIinventoryOn4[27] == 1:
                removeImage(this._UIinventory4[27])
                this._UIinventory4[27] = addImgInst("MultiBarB"
                  + min(this._GenINFO[36], 3)
                  + ".png")
                attachImageToActor(this._UIinventory4[27], this.actor, 22, 67, 1)
            if this._UIinventoryOn4[28] == 1:
                removeImage(this._UIinventory4[28])
                this._UIinventory4[28] = addImgInst("MultiBarA"
                  + min(this._GenINFO[36], 3)
                  + ".png")
                attachImageToActor(this._UIinventory4[28], this.actor, 23, 67, 1)
            if this._UIinventoryOn4[29] == 1:
                removeImage(this._UIinventory4[29])
                this._UIinventory4[29] = addImgInst("MultiBarC"
                  + min(this._GenINFO[36], 3)
                  + ".png")
                attachImageToActor(this._UIinventory4[29], this.actor, 23, 66, 1)
        AdjustImgInst("width", this._UIinventory4[28], (this._GenINFO[30]
          - 1 - 0.2 * floor((this._GenINFO[30] - 1) / 0.2))
          / 0.2 * 4100)
        setXForImage(this._UIinventory4[29], 23
          + (this._GenINFO[30] - 1 - 0.2 * floor((this._GenINFO[30] - 1) / 0.2))
          / 0.2 * 39)
        if len(save.MapMonstersList) == 0:
            this._customEvent_NextRound()
        else:
            for index in range(len(save.MapMonstersList)):
                if save.MapMonstersList[index].ActorEvents_1._PetStatus == 0:
                    break
                if index == round(len(save.MapMonstersList) - 1):
                    this._customEvent_NextRound()
        if this._GenINFO[35] == 0 and this._GenINFO[40] == 1:
            this._GenINFO[40] = 0
        if this._GenINFO[40] != this._GenINFO[41]:
            this._GenINFO[41] = this._GenINFO[40]
            if this._GenINFO[40] == 1:
                moveImageTo(this._UIinventory4[31], 372, 8, 0.35, Easing.quadOut)
            else:
                moveImageTo(this._UIinventory4[31], 308, 8, 0.25, Easing.quadOut)
        if this._GenINFO[35] <= 0 and this._GenINFO[42] == 1:
            this._GenINFO[42] = 0
            setFilterForImage(
                this._UIinventory4[30],
                createSaturationFilter(0)
            )
            setFilterForImage(
                this._UIinventory4[31],
                createSaturationFilter(0)
            )
        elif this._GenINFO[32] % 5 != 0
            and this._GenINFO[42] == 0
            and this._GenINFO[35] > 0:
            this._GenINFO[42] = 1
            clearFiltersForImage(this._UIinventory4[30])
            clearFiltersForImage(this._UIinventory4[31])
        if (this._GenINFO[32] % 5 == 0 or this._GenINFO[35] <= 0)
            and this._GenINFO[43] == 1:
            this._GenINFO[43] = 0
            setFilterForImage(
                this._UIinventory4[32],
                createSaturationFilter(0)
            )
        elif this._GenINFO[32] % 5 != 0
            and this._GenINFO[43] == 0
            and this._GenINFO[35] > 0:
            this._GenINFO[43] = 1
            clearFiltersForImage(this._UIinventory4[32])
        if this._GenINFO[35] <= 0 and this._GenINFO[44] == 0:
            if this._GenINFO[29] == 1 and this._GenINFO[31] > 24999:
                Reg_ach_add_status(24, 1)
            elif this._GenINFO[29] == 2 and this._GenINFO[31] > 199999:
                Reg_ach_add_status(103, 1)
            elif this._GenINFO[29] == 3 and this._GenINFO[31] > 2499999:
                Reg_ach_add_status(183, 1)
            elif this._GenINFO[29] == 4 and this._GenINFO[31] > 9999999:
                Reg_ach_add_status(235, 1)
            if this._GenINFO[31] > save.FamilyValuesMap.ColosseumHighscores[floor(this._GenINFO[29])]:
                save.FamilyValuesMap.ColosseumHighscores[floor(this._GenINFO[29])] = this._GenINFO[31]
            this._GenINFO[44] = 1
            save.DummyText3 = str(RunCodeOfType("KillTempMonsters"))
            for s in range(3):
                if this._GenINFO[31] > CustomLists.ColosseumInfo[round(this._GenINFO[49] - 1)][6] * pow(s, 5):
                    save.DummyNumber4 = floor(pow(this._GenINFO[31], 0.16))
                    CreateMonster(
                        "ChestA"
                        + this._GenINFO[49], CustomLists.ColosseumInfo[round(this._GenINFO[49]
                          - 1)][9], 88 * s
                        + CustomLists.ColosseumInfo[round(this._GenINFO[49] - 1)][12]
                    )
            for s in range(2):
                if this._GenINFO[31] > CustomLists.ColosseumInfo[round(this._GenINFO[49] - 1)][7] * pow(s + 1, 4):
                    save.DummyNumber4 = floor(pow(this._GenINFO[31], 0.12))
                    CreateMonster(
                        "ChestB"
                        + this._GenINFO[49], CustomLists.ColosseumInfo[round(this._GenINFO[49]
                          - 1)][10], 84 * s
                        + CustomLists.ColosseumInfo[round(this._GenINFO[49] - 1)][13]
                    )
    if save.MenuType == 0 and save.MenuType2 == 18 and this._UIinventoryOn4[33] == 0:
        attachImageToActor(
            this._UIinventory4[33],
            save.OriginPixelActor[0], floor(this._GenINFO[48][0]), floor(this._GenINFO[48][1]), 1
        )
        this._UIinventoryOn4[33] = 1
        for index2 in range(len(CustomLists.ColosseumInfo)):
            if save.CurrentMap == CustomLists.ColosseumInfo[index2][0]:
                this._UIinventory4[25] = addImgInst("ColName"
                  + max(this._GenINFO[49], 1)
                  + ".png")
        attachImageToActor(
            this._UIinventory4[25],
            save.OriginPixelActor[0], floor(this._GenINFO[48][0]
              + 17), floor(this._GenINFO[48][1]
              + 7), 1
        )
        this._UIinventoryOn4[25] = 1
        attachImageToActor(
            this._UIinventory4[34],
            save.OriginPixelActor[0], floor(this._GenINFO[48][0]
              + 124), floor(this._GenINFO[48][1]
              + 76), 1
        )
        this._UIinventoryOn4[34] = 1
        if save.CurrenciesOwned.ColosseumTickets < CustomLists.ColosseumInfo[round(this._GenINFO[49] - 1)][3]:
            setFilterForImage(
                this._UIinventory4[34],
                createSaturationFilter(0)
            )
        else:
            clearFiltersForImage(this._UIinventory4[34])
    elif not (save.MenuType == 0
        and save.MenuType2 == 18
        and this._UIinventoryOn4[33] == 1
        or save.MenuType2 == 18
        or this._UIinventoryOn4[33] != 1):
        removeImage(this._UIinventory4[33])
        this._UIinventoryOn4[33] = 0
        removeImage(this._UIinventory4[25])
        this._UIinventoryOn4[25] = 0
        removeImage(this._UIinventory4[34])
        this._UIinventoryOn4[34] = 0
    if save.NONdummies[0] != this._GenINFO[56]:
        this._customEvent_scroll4()
```

**Uses:** `AdjustImgInst`, `CreateMonster`, `Reg_ach_add_status`, `RunCodeOfType`, `_customEvent_NextRound`, `_customEvent_scroll4`, `addImgInst`  
**Reads:** `CurrenciesOwned`, `CurrentMap`, `CustomLists`, `DummyNumber4`, `DummyText3`, `FamilyValuesMap`, `MapMonstersList`, `MenuType`, `MenuType2`, `NONdummies`, `OriginPixelActor`  

### _event_ColosseumDoor

**Inputs:** `graphics`, `i`, `n`

**Tables:** `ColosseumInfo[*][3]`

```python
if this.wrapper.enabled:
    if this._GenINFO[29] != 0 and (save.MenuType != 4 or this._UIinventoryOn4[10] != 1):
        if this._GenINFO[31] != this._GenINFO[34]:
            this._GenINFO[34] = this._GenINFO[31]
            this._GenINFO[38] = 0.5
            this.abortTweenNumber("_ColosseumScoreDisp")
            r = this.attributeTweens._ColosseumScoreDisp
            if null == r:
                (r = new TweenFloat()).doOnUpdate():
                    this._ColosseumScoreDisp = r.value
                this.attributeTweens._ColosseumScoreDisp = r
            r.tween(this._ColosseumScoreDisp, this._GenINFO[31], Easing.linear, 500)
            if save.QuestComplete.Centurion3 == 0:
                save.QuestStatus.Centurion3[0] = round(this._GenINFO[31])
            if save.QuestComplete.Centurion4 == 0:
                save.QuestStatus.Centurion4[1] = round(this._GenINFO[31])
            if save.QuestComplete.Royal_Worm3 == 0:
                save.QuestStatus.Royal_Worm3[0] = round(this._GenINFO[31])
        this._DummyText = "Score:" + CommaNotation(this._ColosseumScoreDisp)
        if this._GenINFO[38] > 0:
            graphics.setFont(getFont(223))
        else:
            graphics.setFont(getFont(109))
        graphics.drawString(
            this._DummyText,
            round(138 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 44
        )
        graphics.setFont(getFont(109))
        this._DummyText = "Round_" + this._GenINFO[32]
        graphics.drawString(
            this._DummyText,
            round(138 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 63
        )
        if this._GenINFO[35] > 0:
            this._DummyText = floor(this._GenINFO[35] / 60) + "|"
            this._DummyNumber = this._GenINFO[35] - 60 * floor(this._GenINFO[35] / 60)
            this._DummyText = if this._DummyNumber < 10 then this._DummyText
              + "0" + this._DummyNumber else str(this._DummyText)
              + this._DummyNumber
        else:
            this._DummyText = "0|00"
        graphics.drawString(
            this._DummyText,
            round(269 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 54
        )
        if this._GenINFO[30] < 2:
            graphics.setFont(getFont(220))
        elif this._GenINFO[30] < 3:
            graphics.setFont(getFont(221))
        else:
            graphics.setFont(getFont(222))
        this._DummyText = "x" + round(2 * floor(this._GenINFO[30] / 0.2)) / 10
        if len(this._DummyText) == 2:
            this._DummyText += ".0"
        graphics.drawString(this._DummyText, 22, 45)
    if save.MenuType == 0 and save.MenuType2 == 18 and this._UIinventoryOn4[33] == 1:
        graphics.setFont(getFont(109))
        save.DummyText2 = "Best_Score:"
          + CommaNotation(save.FamilyValuesMap.ColosseumHighscores[floor(this._GenINFO[49])])
        graphics.drawString(
            save.DummyText2,
            round(
                this._GenINFO[48][0]
                + (100 - getScreenX())
                - graphics.font.getTextWidth(save.DummyText2) / Engine.SCALE / 2
            ),
            round(this._GenINFO[48][1] + (41 - getScreenY()))
        )
        graphics.setFont(getFont(33))
        save.DummyText2 = str(NotateNumber(save.CurrenciesOwned.ColosseumTickets, "Big"))
        graphics.drawString(
            save.DummyText2,
            round(
                this._GenINFO[48][0]
                + (88 - getScreenX())
                - graphics.font.getTextWidth(save.DummyText2) / Engine.SCALE
            ),
            round(this._GenINFO[48][1] + (86 - getScreenY()))
        )
        save.DummyText2 = str(round(CustomLists.ColosseumInfo[round(this._GenINFO[49]
          - 1)][3]))
        graphics.drawString(
            save.DummyText2,
            round(this._GenINFO[48][0] + (100 - getScreenX())),
            round(this._GenINFO[48][1] + (93 - getScreenY()))
        )
```

**Uses:** `CommaNotation`, `NotateNumber`, `abortTweenNumber`, `doOnUpdate`, `drawString`, `getTextWidth`, `setFont`, `tween`  
**Reads:** `CurrenciesOwned`, `CustomLists`, `DummyText2`, `FamilyValuesMap`, `MenuType`, `MenuType2`, `QuestComplete`, `QuestStatus`  

### _event_ColosseumDoor2

**Tables:** `ColosseumInfo[*][2]`, `ColosseumInfo[*][3]`, `ColosseumWaves[*]`, `MapName[*]`

```python
if this.wrapper.enabled:
    if this._GenINFO[29] != 0 and this._GenINFO[35] > 0:
        if getMouseY() > 11 and getMouseY() < 36:
            if getMouseX() > 311 and getMouseX() < 366 and this._GenINFO[40] == 0:
                this._GenINFO[40] = 1
            elif getMouseX() > 375 and getMouseX() < 430 and this._GenINFO[40] == 1:
                this._GenINFO[35] = 0
        elif getMouseX() > 310
            and getMouseX() < 370
            and getMouseY() > 50
            and getMouseY() < 83:
            if this._GenINFO[32] % 5 != 0
                and save.PlayerHP > 0.5
                and round(this._GenINFO[32] + 1) < len(CustomLists.ColosseumWaves[round(this._GenINFO[29] - 1)]):
                e = 0
                while e < 8:
                    e += 1
                    save.DummyPixelType = 10
                    if this._GenINFO[30] < 2:
                        save.DummyNumber = randomInt(-10, 10)
                    elif this._GenINFO[30] < 3:
                        i = Engine.engine
                        save.DummyNumber = -55 + randomInt(-10, 10)
                    else:
                        i = Engine.engine
                        save.DummyNumber = -30 + randomInt(-10, 10)
                    createRecycledActor(
                        getActorType(38), 44 - randomInt(-10, 10), 53
                          - randomInt(-10, 10), 0
                    )
                this._customEvent_NextRound()
        else:
            this._GenINFO[40] = 0
    if save.MenuType == 0 and save.MenuType2 == 18 and this._UIinventoryOn4[33] == 1:
        if IsXYmouseWithinBounds(this._GenINFO[48][0] + (-10 - getScreenX()), this._GenINFO[48][0] + (220 - getScreenX()), this._GenINFO[48][1] + (-10 - getScreenY()), this._GenINFO[48][1] + (140 - getScreenY())) == 1:
            if IsXYmouseWithinBounds(this._GenINFO[48][0] + (115 - getScreenX()), this._GenINFO[48][0] + (197 - getScreenX()), this._GenINFO[48][1] + (62 - getScreenY()), this._GenINFO[48][1] + (114 - getScreenY())) == 1
                and save.CurrenciesOwned.ColosseumTickets >= CustomLists.ColosseumInfo[round(this._GenINFO[49] - 1)][3]
                and not isTransitioning():
                e = save.CurrenciesOwned
                e.ColosseumTickets = save.CurrenciesOwned.ColosseumTickets
                  - CustomLists.ColosseumInfo[round(this._GenINFO[49] - 1)][3]
                e = GameModel.get().scenes
                e = e[getIDForScene(str(CustomLists.MapName[floor(CustomLists.ColosseumInfo[round(this._GenINFO[49] - 1)][2])]))].getID()
                n = 0
                t = 0
                i = 0
                if null == n:
                    n = 0
                if null == t:
                    t = 0
                if null == i:
                    i = 0
                n = 0
                t = 0
                i = 0
                if null == t:
                    t = 0
                if null == i:
                    i = 0
                switchScene(
                    e,
                    createFadeOut(1, i << 16 | t << 8 | n),
                    createFadeIn(0.3, i << 16 | t << 8 | n)
                )
        else:
            save.MenuType = 0
            save.MenuType2 = 0
            save.MenuType2TabSelected = 0
```

**Uses:** `IsXYmouseWithinBounds`, `_customEvent_NextRound`, `getID`  
**Reads:** `CurrenciesOwned`, `CustomLists`, `DummyNumber`, `DummyPixelType`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `PlayerHP`  

### _event_FamilyBonuses

**Inputs:** `graphics`, `t`, `i`

**Tables:** `ClassFamilyBonusDISPorder`, `ClassFamilyBonusDISPorder[*]`, `ClassFamilyBonuses[*]`, `ClassFamilyBonuses[*][0]`, `ClassFamilyBonuses[*][1]`, `ClassFamilyBonuses[*][2]`, `ClassFamilyBonuses[*][3]`, `ClassFamilyBonuses[*][4]`, `ClassFamilyBonuses[*][5]`, `ClassFamilyBonuses[*][6]`

```python
if this.wrapper.enabled and save.MenuType == 3 and this._UIinventoryOn4[35] == 1:
    this._Ydraw = this._GenINFO[54] - round(this._GenINFO[51])
    for n in range(len(CustomLists.ClassFamilyBonusDISPorder)):
        save.DummyNumber4 = n
        s = cache.DNSM.FamBonusQTYs
        r = str(2 * CustomLists.ClassFamilyBonusDISPorder[n])
        if null == s[r]:
            save.DummyText2 = "??????????"
        else:
            this._DummyList2 = CustomLists.ClassFamilyBonuses[floor(CustomLists.ClassFamilyBonusDISPorder[n])]
            save.DummyText2 = str(this._DummyList2[0])
            s = CustomLists.ClassFamilyBonusDISPorder[n]
            r = cache.DNSM.FamBonusQTYs
            this._DummyNumber = FamilyBonsuesREAL(
                s, 0,
                r[(2 * CustomLists.ClassFamilyBonusDISPorder[n] + "list")][1]
            )
            save.UserInfo
            cache.DNSM
            CustomLists.ClassFamilyBonusDISPorder[n]
            s = Engine.engine
            r = StringTools.replace(
                str(save.DummyText2), "{",
                str(FormatBonuses(this._DummyNumber, str(this._DummyList2[3]), this._DummyList2[1], this._DummyList2[2]))
            )
            save.DummyText2 = r
            if "}" in save.DummyText2:
                s = CustomLists.ClassFamilyBonusDISPorder[n]
                r = cache.DNSM.FamBonusQTYs
                this._DummyNumber = FamilyBonsuesREAL(
                    s, 1,
                    r[(2 * CustomLists.ClassFamilyBonusDISPorder[n] + "list")][1]
                )
                n = Engine.engine
                save.DummyText2 = StringTools.replace(
                    str(save.DummyText2), "}",
                    str(FormatBonuses(this._DummyNumber, str(this._DummyList2[6]), this._DummyList2[4], this._DummyList2[5]))
                )
        if "|" in save.DummyText2:
            this._DummyList3 = save.DummyText2.split("|")
        else:
            this._DummyList3 = []
            this._DummyList3.push(save.DummyText2)
            this._DummyList3.push("temp")
        n = 0
        while n < 3:
            s = n
            n += 1
            if s < 2:
                save.DummyText2 = str(this._DummyList3[s])
                if s == 0 and "temp" == this._DummyList3[1]:
                    this._Ydraw += 10
            elif this._Ydraw > this._GenINFO[54] - 29 and this._Ydraw < 452:
                r = cache.DNSM.FamBonusQTYs
                temp = 2
                    * CustomLists.ClassFamilyBonusDISPorder[floor(save.DummyNumber4)]
                      + "list"
                if cache.DNSM.FamBonusQTYs[temp] is set:
                    r = Engine.engine
                    temp = cache.DNSM.FamBonusQTYs
                    temp = str(temp[(2 * CustomLists.ClassFamilyBonusDISPorder[floor(save.DummyNumber4)]
                      + "list")][0])
                    o = cache.DNSM.FamBonusQTYs
                    save.DummyText2 = "*" + temp
                      + "temp(Lv." + o[(2 * CustomLists.ClassFamilyBonusDISPorder[floor(save.DummyNumber4)]
                      + "list")][1] + ")"
                else:
                    save.DummyText2 = "temp"
            else:
                save.DummyText2 = "temp"
            if s == 0:
                this._UIinventory4[36][floor(save.DummyNumber4)].set_alpha(0)
            if this._Ydraw > this._GenINFO[54] - 29 and this._Ydraw < 438 and s == 0:
                this._UIinventory4[36][floor(save.DummyNumber4)].set_alpha(1)
                setYForImage(
                    this._UIinventory4[36][floor(save.DummyNumber4)], round(max(this._GenINFO[54], min(this._Ydraw, 422)))
                )
                if this._Ydraw < this._GenINFO[54] or this._Ydraw > 425:
                    this._UIinventory4[36][floor(save.DummyNumber4)].set_alpha(0.5)
            if this._Ydraw > this._GenINFO[54] - 9 and this._Ydraw < 442:
                if this._Ydraw < this._GenINFO[54] or this._Ydraw > 438:
                    graphics.alpha = 0.5
                if s == 2:
                    graphics.setFont(getFont(109))
                else:
                    graphics.setFont(getFont(251))
                    if "??????????" == save.DummyText2:
                        graphics.setFont(getFont(33))
                this._DummyNumber = if s == 0 or s == 1 then 450 else 447
                graphics.drawString(
                    save.DummyText2, this._DummyNumber, round(max(this._GenINFO[54], min(this._Ydraw, 434)))
                )
            graphics.alpha = 1
            this._Ydraw = if s == 0 then if "temp" == this._DummyList3[1] then this._Ydraw
              + 3 else this._Ydraw + 13 else if s == 1 then this._Ydraw
              + 16 else this._Ydraw + 25
    this._GenINFO[52] = this._Ydraw + round(this._GenINFO[51]) - 300
```

**Uses:** `FamilyBonsuesREAL`, `FormatBonuses`, `drawString`, `push`, `setFont`, `set_alpha`, `split`  
**Reads:** `CustomLists`, `DNSM`, `DummyNumber4`, `DummyText2`, `MenuType`, `UserInfo`  

### _event_Hints

**Inputs:** `graphics`, `t`, `i`

**Tables:** `Hints`, `Hints[*]`, `Hints[*][*][0]`, `Hints[*][*][1]`

```python
if this.wrapper.enabled:
    if save.MenuType == 3 and save.OptionsList[12] == 2:
        graphics.setFont(getFont(318))
        graphics.drawString("8", 816, 420)
        for index in range(3):
            if 1 in save.PixelHelperActor[21].ActorEvents_510._GenINFO[58][index]:
                graphics.drawString("9", 400, 421)
                break
        if save.KillsLeft2Advance[100][0] <= 0:
            this._DummyNumber2 = 0
            t = save.BundlesReceived
            if t[FirebaseStorage.getServerVarLoadString("GemBundleOffer3")] != 1:
                this._DummyNumber2 = round(this._DummyNumber2 + 1)
            t = save.BundlesReceived
            if t[FirebaseStorage.getServerVarLoadString("GemBundleOffer2")] != 1:
                this._DummyNumber2 = round(this._DummyNumber2 + 1)
            t = save.BundlesReceived
            if t[FirebaseStorage.getServerVarLoadString("GemBundleOffer")] != 1:
                this._DummyNumber2 = round(this._DummyNumber2 + 1)
            if this._DummyNumber2 == 0:
                graphics.setFont(getFont(318))
                graphics.drawString("센", 605, 425)
            else:
                graphics.setFont(getFont(318))
                graphics.drawString("셈", 577, 422)
                graphics.drawString("셀", 620, 426)
                graphics.setFont(getFont(108))
                graphics.drawString(str(this._DummyNumber2), 608, 426)
        if not (Companions(2 = Dedotated Ram) != 1 and Companions(30 = Mr Pig) != 1):
            graphics.setFont(getFont(106))
            graphics.drawString("~", 577, 133)
        if save.PixelHelperActor[25].ActorEvents_670._UIinventory15On[61] == 2:
            graphics.setFont(getFont(101))
            graphics.drawString(
                "T", 841,
                round(350 + 6 * Trigg("sin", 0, 2.8))
            )
    if this._UIinventoryOn4[22] == 1 and this._UIinventoryOn4[21] == 1:
        graphics.setFont(getFont(218))
        this._DummyText = round(10 * this._GenINFO[26]) / 10 + "%"
        graphics.drawString(
            this._DummyText,
            round(209 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 87
        )
    if save.MenuType == 3 and save.OptionsList[12] == 1:
        if "nuuut" == this._GenINFO[15]:
            graphics.setFont(getFont(259))
            this._DummyText = "TAP_A_HINT_FOR_MORE_INFO!"
            graphics.drawString(
                this._DummyText,
                round(802 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 147
            )
            graphics.setFont(getFont(472))
            this._DummyText = "temp"
            graphics.drawString(
                this._DummyText,
                round(802 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 192
            )
        this._UIinventory4[9].set_alpha(0)
        this._Ydraw = 143 - round(this._GenINFO[13])
        this._GenINFO[16] = []
        for s in range(len(CustomLists.Hints)):
            save.DummyNumber4 = s
            save.DummyText2 = "World_" + round(save.DummyNumber4 + 1) + "_Hints_兵"
            this._GenINFO[16].push(save.DummyText2)
            this._GenINFO[17].push("nah")
            graphics.setFont(getFont(33))
            if this._Ydraw > 134 and this._Ydraw < 452:
                graphics.alpha = if this._Ydraw < 143 or this._Ydraw > 436 then 0.5 else 1
                graphics.drawString(
                    save.DummyText2, 416, round(max(143, min(this._Ydraw, 442)))
                )
            graphics.alpha = 1
            this._Ydraw += 24
            for index2 in range(len(CustomLists.Hints[floor(save.DummyNumber4)])):
                if save.HintStatus[floor(save.DummyNumber4)][index2] == -1:
                    save.DummyText2 = "???"
                else:
                    save.DummyText2 = str(CustomLists.Hints[floor(save.DummyNumber4)][index2][0])
                this._GenINFO[16].push(save.DummyText2)
                this._GenINFO[17].push(CustomLists.Hints[floor(save.DummyNumber4)][index2][1])
                if this._Ydraw > 134 and this._Ydraw < 452:
                    if this._GenINFO[15] == save.DummyText2:
                        this._UIinventory4[9].set_alpha(1)
                        setYForImage(this._UIinventory4[9], round(max(143, min(this._Ydraw, 442)))
                          - 5)
                    if this._Ydraw < 143 or this._Ydraw > 436:
                        graphics.alpha = 0.5
                        if this._GenINFO[15] == save.DummyText2:
                            this._UIinventory4[9].set_alpha(0.5)
                    graphics.setFont(getFont(75))
                    graphics.drawString(
                        "*"
                        + save.DummyText2, 416, round(max(143, min(this._Ydraw, 442)))
                    )
                    if save.HintStatus[floor(save.DummyNumber4)][index2] == 0:
                        graphics.setFont(getFont(106))
                        graphics.drawString("*", 405, round(max(138, min(this._Ydraw - 5, 437))))
                    graphics.alpha = 1
                this._Ydraw += 24
        this._GenINFO[14] = this._Ydraw + round(this._GenINFO[13]) - 300
        if "nuuut" != this._GenINFO[15]:
            graphics.setFont(getFont(33))
            graphics.drawString(str(this._GenINFO[15]), 672, 137)
            save.DummyText = str(this._GenINFO[18])
            temp = []
            save.DummyList = temp
            r = Engine.engine
            temp = save.DummyText.split("temp")
            save.DummyList2 = temp
            save.DummyList2.push("")
            save.DummyText2 = ""
            graphics.setFont(getFont(75))
            for s in range(round(len(save.DummyList2) - 1)):
                if "@" != save.DummyList2[s]:
                    if graphics.font.getTextWidth(str(save.DummyText2) + save.DummyList2[s]) / Engine.SCALE < 254:
                        r = Engine.engine
                        save.DummyText2 = str(save.DummyText2)
                          + save.DummyList2[s] + "temp"
                    else:
                        save.DummyList.push(save.DummyText2)
                        r = Engine.engine
                        save.DummyText2 = save.DummyList2[s] + "temp"
                    if s == round(len(save.DummyList2) - 2):
                        save.DummyList.push(save.DummyText2)
                else:
                    save.DummyList.push(save.DummyText2)
                    save.DummyText2 = "*"
            for s in range(len(save.DummyList)):
                graphics.drawString(
                    str(save.DummyList[s]), 681, 161 + 20 * s
                )
```

**Uses:** `Companions`, `Trigg`, `drawString`, `getTextWidth`, `push`, `setFont`, `set_alpha`, `split`  
**Reads:** `BundlesReceived`, `CustomLists`, `DummyList`, `DummyList2`, `DummyNumber4`, `DummyText`, `DummyText2`, `HintStatus`, `KillsLeft2Advance`, `MenuType`, `OptionsList`, `PixelHelperActor`  

### _event_Map

**Inputs:** `e`

**Tables:** `MapDetails[*][2][0]`, `MapDetails[*][2][1]`, `MapName`, `SceneTransitions`, `SceneTransitions[*]`, `SceneTransitions[*][*][1]`

```python
if this.wrapper.enabled:
    if save.MenuType == 4 and this._UIinventoryOn4[10] == 0:
        this._GenINFO[20] = -1
        this._GenINFO[21] = -1
        this._GenINFO[81] = -1
        this._GenINFO[83] = -1
        this._GenINFO[84] = -1
        if this._GenINFO[61] != -1:
            this._GenINFO[20] = round(50 * this._GenINFO[61])
        attachImageToActor(this._UIinventory4[10], this.actor, 75, 27, 1)
        this._UIinventoryOn4[10] = 1
        attachImageToActor(this._UIinventory4[14], this.actor, 86, 9, 1)
        this._UIinventoryOn4[14] = 1
        attachImageToActor(this._UIinventory4[16], this.actor, 85, 418, 1)
        this._UIinventoryOn4[16] = 1
        if this._GenINFO[58] > 1:
            for index in range(floor(this._GenINFO[58])):
                clearFiltersForImage(this._UIinventory4[38][index])
                attachImageToActor(this._UIinventory4[38][index], this.actor, 1, floor(41
                  + 32 * (this._GenINFO[58] - (index + 1))), 1)
                this._UIinventoryOn4[38][index] = 1
                if this._GenINFO[19] != index:
                    setFilterForImage(
                        this._UIinventory4[38][index],
                        createBrightnessFilter(-40)
                    )
        if 1 + this._GenINFO[19] == 4
            and this._UIinventoryOn4[41] == 0
            and this._GenINFO[70] == 1:
            attachImageToActor(this._UIinventory4[41], this.actor, 741, 33, 1)
            this._UIinventoryOn4[41] = 1
        if this._UIinventoryOn4[12] == 1:
            removeImage(this._UIinventory4[12])
            this._UIinventoryOn4[12] = 0
        s = save.OtherPlayers
        e = str(save.UserInfo[0])
        if "4" != s[e].getAnimation():
            i = this._UIinventory4
            s = save.OtherPlayers
            i[12] = new BitmapWrapper(new Bitmap(getImageForActor(s[str(save.UserInfo[0])].ActorEvents_20._HelmetActor)))
            AdjustImgInst("width", this._UIinventory4[12], 200)
            AdjustImgInst("height", this._UIinventory4[12], 200)
        this._MapsUnlocked = []
        if this._GenINFO[19] == 0:
            this._MapsUnlocked.push(0)
            this._MapsUnlocked.push(6)
            s = save.PlayerDATABASE
            if s[str(save.GetPlayersUsernames[0])].Lv0[0] > 16:
                this._MapsUnlocked.push(41)
            if save.OptionsListAccount[265] == 1
                and Windwalker("CompassTempest", 0, 0) == 0
                and ArcaneType("TesseractArcanist", 0, 0) == 0:
                this._MapsUnlocked.push(42)
            if Windwalker("CanWeEnterPortal", 14, 1) == 1:
                this._MapsUnlocked.push(17)
            if save.KillsLeft2Advance[0][0] > 0:
                attachImageToActor(this._UIinventory4[23], this.actor, 546, 306, 1)
                this._UIinventoryOn4[23] = 1
                this._GenINFO[27] = 306
        elif this._GenINFO[19] == 1:
            this._MapsUnlocked.push(50)
            this._MapsUnlocked.push(51)
            this._MapsUnlocked.push(54)
            if save.OptionsListAccount[266] == 1
                and Windwalker("CompassTempest", 0, 0) == 0
                and ArcaneType("TesseractArcanist", 0, 0) == 0:
                this._MapsUnlocked.push(73)
            if save.KillsLeft2Advance[50][0] > 0:
                attachImageToActor(this._UIinventory4[23], this.actor, 803, 193, 1)
                this._UIinventoryOn4[23] = 1
                this._GenINFO[27] = 193
        elif this._GenINFO[19] == 2:
            this._MapsUnlocked.push(100)
            this._MapsUnlocked.push(101)
            this._MapsUnlocked.push(102)
            if save.KillsLeft2Advance[100][0] > 0:
                attachImageToActor(this._UIinventory4[23], this.actor, 750, 101, 1)
                this._UIinventoryOn4[23] = 1
                this._GenINFO[27] = 101
            if save.Dream[2] >= 1
                and Windwalker("CompassTempest", 0, 0) == 0
                and ArcaneType("TesseractArcanist", 0, 0) == 0:
                this._MapsUnlocked.push(120)
        elif this._GenINFO[19] == 3:
            this._MapsUnlocked.push(150)
            if save.KillsLeft2Advance[150][0] > 0:
                attachImageToActor(this._UIinventory4[23], this.actor, 649, 148, 1)
                this._UIinventoryOn4[23] = 1
                this._GenINFO[27] = 148
            if this._GenINFO[70] == 1
                and Windwalker("CompassTempest", 0, 0) == 0
                and ArcaneType("TesseractArcanist", 0, 0) == 0:
                this._MapsUnlocked.push(166)
        elif this._GenINFO[19] == 4:
            this._MapsUnlocked.push(200)
            if save.KillsLeft2Advance[200][0] > 0:
                attachImageToActor(this._UIinventory4[23], this.actor, 160, 244, 1)
                this._UIinventoryOn4[23] = 1
                this._GenINFO[27] = 244
            if save.Holes[1][0] >= 1
                and Windwalker("CompassTempest", 0, 0) == 0
                and ArcaneType("TesseractArcanist", 0, 0) == 0:
                this._MapsUnlocked.push(216)
        elif this._GenINFO[19] == 5:
            this._MapsUnlocked.push(250)
            if save.KillsLeft2Advance[200][0] > 0:
                attachImageToActor(this._UIinventory4[23], this.actor, 239, 71, 1)
                this._UIinventoryOn4[23] = 1
                this._GenINFO[27] = 71
        elif this._GenINFO[19] == 6:
            this._MapsUnlocked.push(300)
            if save.KillsLeft2Advance[250][0] > 0:
                attachImageToActor(this._UIinventory4[23], this.actor, 239, 71, 1)
                this._UIinventoryOn4[23] = 1
                this._GenINFO[27] = 71
        for s in range(50):
            this._DummyRepeatIndex = s + 50 * this._GenINFO[19]
            if this._DummyRepeatIndex < len(CustomLists.SceneTransitions):
                for s in range(round(len(CustomLists.SceneTransitions[floor(this._DummyRepeatIndex)]) - 1)):
                    this._DummyRepeatIndex2 = round(s + 1)
                    this._DummyRepeatIndex3 = CustomLists.MapName.indexOf(CustomLists.SceneTransitions[floor(this._DummyRepeatIndex)][floor(this._DummyRepeatIndex2)][1])
                    if Windwalker("CanWeEnterPortal", this._DummyRepeatIndex, round(this._DummyRepeatIndex2 - 1)) == 1
                        and this._DummyRepeatIndex3 not in this._MapsUnlocked
                        and this._DummyRepeatIndex3 >= 50 * this._GenINFO[19]
                        and this._DummyRepeatIndex3 < 50 * (this._GenINFO[19] + 1):
                        s = CustomMaps.MapMulticharReq
                        if str(this._DummyRepeatIndex) in CustomMaps.MapMulticharReq
                            and round(this._DummyRepeatIndex2 - 1) == 0:
                            if Summoning("RegionLockMulticharProg", this._DummyRepeatIndex, 0) >= CustomMaps.MapMulticharReq[str(this._DummyRepeatIndex)]:
                                this._MapsUnlocked.push(this._DummyRepeatIndex3)
                        else:
                            this._MapsUnlocked.push(this._DummyRepeatIndex3)
        if 15 in this._MapsUnlocked:
            this._MapsUnlocked.push(8)
        this._DummyList = []
        this._DummyList.push(
            CustomLists.MapDetails[floor(save.CurrentMap)][2][0] + 9
        )
        this._DummyList.push(CustomLists.MapDetails[floor(save.CurrentMap)][2][1])
        if floor(save.CurrentMap / 50) == this._GenINFO[19]:
            if this._UIinventoryOn4[11] == 0:
                attachImageToActor(this._UIinventory4[11], this.actor, floor(this._DummyList[0]
                  - 5), floor(this._DummyList[1]
                  - 17), 1)
                this._UIinventoryOn4[11] = 1
            if this._UIinventoryOn4[12] == 0:
                attachImageToActor(this._UIinventory4[12], this.actor, floor(this._DummyList[0]
                  - 27), floor(this._DummyList[1]
                  - 53), 1)
                this._UIinventoryOn4[12] = 1
        this._customEvent_ChangeMapInfo()
        if RoyalG("KingdomEnabled", 0, 0) == 1:
            if this._UIinventory4[46] < 2:
                e = 0
                while e < 40:
                    e += 1
                    this._UIinventory4[46].push(addImgInst("Blank.png"))
                    this._UIinventoryOn4[46].push(0)
            this._customEvent_ChangeMapLines()
            this._customEvent_ChangeMapRes()
            for index2 in range(3):
                if this._UIinventoryOn4[45][index2] == 0:
                    this._UIinventory4[45][index2] = addImgInst("RGmapB"
                      + index2 + ".png")
                    attachImageToActor(this._UIinventory4[45][index2], this.actor, round(438
                      + 112 * index2), 4, 1)
                    if RoyalG("MapButtonsUnlock", index2, 0) == 0:
                        this._UIinventory4[45][index2].set_alpha(0)
                    this._UIinventoryOn4[45][index2] = 1
                    setOrderForImage(this._UIinventory4[45][index2], 0)
                    this._GenINFO[82] = -99
    elif save.MenuType == 4 and this._UIinventoryOn4[10] == 1:
        this._DummyList = []
        this._DummyList.push(
            CustomLists.MapDetails[floor(save.CurrentMap)][2][0] + 9
        )
        this._DummyList.push(CustomLists.MapDetails[floor(save.CurrentMap)][2][1])
        if this._UIinventoryOn4[11] == 1:
            setYForImage(
                this._UIinventory4[11],
                round(this._DummyList[1] - 17
                  + 3 * save.PixelHelperActor[0].ActorEvents_29._SineTimes[0])
            )
        if this._UIinventoryOn4[12] == 1:
            setYForImage(
                this._UIinventory4[12],
                round(this._DummyList[1] - 53
                  + 3 * save.PixelHelperActor[0].ActorEvents_29._SineTimes[0])
            )
        if this._UIinventoryOn4[23] == 1:
            setYForImage(
                this._UIinventory4[23],
                round(this._GenINFO[27] + 3
                  * save.PixelHelperActor[0].ActorEvents_29._SineTimes[2])
            )
        if this._GenINFO[20] != this._GenINFO[21]:
            this._DummyList = []
            this._DummyList.push(CustomLists.MapDetails[floor(this._GenINFO[20])][2][0]
              + 2)
            this._DummyList.push(CustomLists.MapDetails[floor(this._GenINFO[20])][2][1]
              - -2)
            this._GenINFO[21] = this._GenINFO[20]
            if this._UIinventoryOn4[13] == 1:
                removeImage(this._UIinventory4[13])
                this._UIinventoryOn4[13] = 0
            if this._UIinventoryOn4[13] == 0:
                if this._GenINFO[20] % 50 == 0:
                    this._UIinventory4[13] = addImgInst("UImapselB.png")
                    attachImageToActor(this._UIinventory4[13], this.actor, round(this._DummyList[0]
                      + -3), round(this._DummyList[1]), 1)
                else:
                    this._UIinventory4[13] = addImgInst("UImapsel.png")
                    attachImageToActor(this._UIinventory4[13], this.actor, floor(this._DummyList[0]), floor(this._DummyList[1]), 1)
                this._UIinventoryOn4[13] = 1
            if this._UIinventoryOn4[15] == 1:
                removeImage(this._UIinventory4[15])
                this._UIinventoryOn4[15] = 0
            if this._UIinventoryOn4[15] == 0:
                clearFiltersForImage(this._UIinventory4[15])
                attachImageToActor(this._UIinventory4[15], this.actor, 280, 418, 1)
                this._UIinventoryOn4[15] = 1
                if this._GenINFO[20] == save.CurrentMap
                    or save.CurrenciesOwned.WorldTeleports < 1
                    and this._GenINFO[20] not in this._GenINFO[59]:
                    setFilterForImage(
                        this._UIinventory4[15],
                        createSaturationFilter(0)
                    )
            this._customEvent_ChangeMapInfo()
        if this._GenINFO[81] != this._GenINFO[82]:
            if this._GenINFO[82] >= 0:
                clearFiltersForImage(this._UIinventory4[45][floor(this._GenINFO[82])])
                moveImageTo(this._UIinventory4[45][floor(this._GenINFO[82])], round(438
                  + 112 * this._GenINFO[82]), 4, 0.25, Easing.backOut)
            this._GenINFO[82] = this._GenINFO[81]
            if this._GenINFO[81] >= 0:
                setFilterForImage(
                    this._UIinventory4[45][floor(this._GenINFO[81])],
                    createBrightnessFilter(15)
                )
                moveImageTo(this._UIinventory4[45][floor(this._GenINFO[81])], round(438
                  + 112 * this._GenINFO[81]), 0, 0.25, Easing.expoOut)
    elif save.MenuType != 4 and this._UIinventoryOn4[10] == 1:
        for s in range(7):
            if this._UIinventoryOn4[s + 10] == 1:
                removeImage(this._UIinventory4[s + 10])
                this._UIinventoryOn4[s + 10] = 0
            if this._UIinventoryOn4[23] == 1:
                removeImage(this._UIinventory4[23])
                this._UIinventoryOn4[23] = 0
        for s in range(len(this._UIinventory4[38])):
            if this._UIinventoryOn4[38][s] == 1:
                removeImage(this._UIinventory4[38][s])
                this._UIinventoryOn4[38][s] = 0
        if this._UIinventoryOn4[41] == 1:
            removeImage(this._UIinventory4[41])
            this._UIinventoryOn4[41] = 0
        for s in range(len(this._UIinventory4[42])):
            if this._UIinventoryOn4[42][s] == 1:
                removeImage(this._UIinventory4[42][s])
                this._UIinventoryOn4[42][s] = 0
        if save.RoyalMaps[1][8] != -1 and save.RoyalG[3][3] == 1:
            save.RoyalG[3][3] = 2
        this._DN3 = 45
        for s in range(len(this._UIinventory4[floor(this._DN3)])):
            if this._UIinventoryOn4[floor(this._DN3)][s] == 1:
                clearFiltersForImage(this._UIinventory4[floor(this._DN3)][s])
                removeImage(this._UIinventory4[floor(this._DN3)][s])
                this._UIinventoryOn4[floor(this._DN3)][s] = 0
        this._DN3 = 46
        for s in range(len(this._UIinventory4[floor(this._DN3)])):
            if this._UIinventoryOn4[floor(this._DN3)][s] == 1:
                clearFiltersForImage(this._UIinventory4[floor(this._DN3)][s])
                removeImage(this._UIinventory4[floor(this._DN3)][s])
                this._UIinventoryOn4[floor(this._DN3)][s] = 0
        this._DN3 = 47
        for s in range(len(this._UIinventory4[floor(this._DN3)])):
            if this._UIinventoryOn4[floor(this._DN3)][s] == 1:
                clearFiltersForImage(this._UIinventory4[floor(this._DN3)][s])
                removeImage(this._UIinventory4[floor(this._DN3)][s])
                this._UIinventoryOn4[floor(this._DN3)][s] = 0
```

**Uses:** `AdjustImgInst`, `ArcaneType`, `RoyalG`, `Summoning`, `Windwalker`, `_customEvent_ChangeMapInfo`, `_customEvent_ChangeMapLines`, `_customEvent_ChangeMapRes`, `addImgInst`, `getAnimation`, `indexOf`, `push`, `set_alpha`  
**Reads:** `CurrenciesOwned`, `CurrentMap`, `CustomLists`, `CustomMaps`, `Dream`, `GetPlayersUsernames`, `Holes`, `KillsLeft2Advance`, `MenuType`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `PlayerDATABASE`, `RoyalG`, `RoyalMaps`, `UserInfo`  

### _event_Mapoptions

**Inputs:** `graphics`, `t`, `i`

**Tables:** `AdvancedOptions`, `AdvancedOptions[*]`, `LangMapName[*][*]`, `LangMapName[*][48]`, `LangMapName[*][49]`, `MapDetails`, `MapDetails[*][2][0]`, `MapDetails[*][2][1]`, `MapDetails[*][2][2]`, `MapDispName[*]`, `Research[43]`, `RoyalResources[*][0]`, `RoyalResources[*][1]`, `RoyalResources[*][3]`

```python
RoyalMaps_entry5 = save.RoyalMaps[floor(this._GenINFO[20])][0]
RoyalMaps_entry4 = len(save.RoyalMaps[floor(this._GenINFO[20])])
RoyalMaps_entry3 = save.RoyalMaps[floor(this._DummyRepeatIndex)][0]
RoyalMaps_entry2 = save.RoyalMaps[floor(this._DummyRepeatIndex)][10]
RoyalMaps_entry = len(save.RoyalMaps[floor(this._DummyRepeatIndex)])
MapDetails_entry2 = CustomLists.MapDetails[floor(this._DummyRepeatIndex)][2][1]
MapDetails_entry = CustomLists.MapDetails[floor(this._DummyRepeatIndex)][2][0]
if this.wrapper.enabled:
    if save.MenuType == 4 and this._UIinventoryOn4[10] == 1:
        if save.QuestComplete.Scripticus4 == 0
            and save.QuestStatus.Scripticus4[2] == 0
            and save.CurrentMap == 2:
            graphics.setFont(getFont(734))
            if this._GenINFO[20] != 0:
                graphics.drawString(
                    "`", 515,
                    round(112 + 3 * Trigg("sin", 0, 2))
                )
            else:
                graphics.drawString(
                    "|", 256,
                    round(355 + 3 * Trigg("sin", 0, 2))
                )
        if this._UIinventoryOn4[42][0] == 1:
            for index in range(4):
                graphics.setFont(getFont(109))
                if Language() >= 2:
                    graphics.setFont(LANGUAGEfont())
                this._DummyList = []
                this._texto = getFont(109)
                this._DummyList.push(61)
                this._DummyList.push(1)
                this._DummyList.push("")
                this._DummyList.push(this._texto)
                this._DummyList2 = []
                if "Nothing" == this._GenINFO[round(71 + index)]:
                    this._DummyList2 = linesofText("temp", this._DummyList)
                elif index == 0:
                    if graphics.font.getTextWidth(str(save.MonsterDefinitionsGET[str(this._GenINFO[71])].Name)) / Engine.SCALE < 73:
                        this._DummyList2.push(save.MonsterDefinitionsGET[str(this._GenINFO[71])].Name)
                    else:
                        this._DummyList2 = linesofText(
                            str(save.MonsterDefinitionsGET[str(this._GenINFO[71])].Name), this._DummyList
                        )
                elif index == 1:
                    if graphics.font.getTextWidth(StringTools.replace(str(save.ItemDefinitionsGET[str(this._GenINFO[72])].displayName), "|", "temp")) / Engine.SCALE < 73:
                        this._DummyList2.push(StringTools.replace(str(save.ItemDefinitionsGET[str(this._GenINFO[72])].displayName), "|", "temp"))
                    else:
                        this._DummyList2 = linesofText(
                            StringTools.replace(str(save.ItemDefinitionsGET[str(this._GenINFO[72])].displayName), "|", "temp"), this._DummyList
                        )
                elif index == 2:
                    if graphics.font.getTextWidth(StringTools.replace(str(save.ItemDefinitionsGET[str(this._GenINFO[73])].displayName), "|", "temp")) / Engine.SCALE < 73:
                        this._DummyList2.push(StringTools.replace(str(save.ItemDefinitionsGET[str(this._GenINFO[73])].displayName), "|", "temp"))
                    else:
                        this._DummyList2 = linesofText(
                            StringTools.replace(str(save.ItemDefinitionsGET[str(this._GenINFO[73])].displayName), "|", "temp"), this._DummyList
                        )
                elif graphics.font.getTextWidth(str(this._GenINFO[74])) / Engine.SCALE < 73:
                    this._DummyList2.push(this._GenINFO[74])
                else:
                    this._DummyList2 = linesofText(str(this._GenINFO[74]), this._DummyList)
                    if len(this._DummyList2) > 1:
                        this._DummyList = []
                        this._DummyList.push(this._DummyList2[0])
                        this._DummyList2 = this._DummyList
                this._DummyNumber = index
                for index2 in range(floor(min(2, len(this._DummyList2)))):
                    graphics.drawString(
                        str(this._DummyList2[index2]),
                        round(922 - graphics.font.getTextWidth(str(this._DummyList2[index2]))
                          / Engine.SCALE / 2), round(147
                          + 92 * this._DummyNumber
                          + 18 * floor(this._DummyNumber / 3)
                          + 14 * index2)
                    )
        graphics.setFont(getFont(109))
        if Language() >= 2:
            graphics.setFont(LANGUAGEfont())
        if this._GenINFO[20] == -1 or this._GenINFO[20] == save.CurrentMap:
            this._DummyText = "Current_Map:temp"
              + CustomLists.MapDispName[floor(save.CurrentMap)]
        else:
            this._DummyText = "Selected_Map:temp"
              + CustomLists.MapDispName[floor(this._GenINFO[20])]
        if Language() >= 0:
            if this._GenINFO[20] == -1 or this._GenINFO[20] == save.CurrentMap:
                this._DummyText = CustomLists.LangMapName[floor(Language())][49]
                  + ":temp" + CustomLists.LangMapName[floor(Language())][floor(save.CurrentMap)]
            else:
                this._DummyText = CustomLists.LangMapName[floor(Language())][48]
                  + ":temp" + CustomLists.LangMapName[floor(Language())][floor(this._GenINFO[20])]
        if Language() >= 2:
            graphics.drawString(
                this._DummyText,
                round(256 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 14
            )
        else:
            graphics.drawString(
                this._DummyText,
                round(256 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 17
            )
        graphics.setFont(getFont(33))
        graphics.drawString(
            str(round(save.CurrenciesOwned.WorldTeleports)), 234, 427
        )
        if this._GenINFO[20] != -1
            and this._GenINFO[20] != save.CurrentMap
            and (this._GenINFO[20] in this._GenINFO[59] or Companions(30 = Mr Pig) == 1 or save.CurrentMap % 50 == 0 and this._GenINFO[20] % 50 == 0 and save.OptionsListAccount[95] == 1):
            graphics.setFont(getFont(544))
            graphics.drawString("{", 280, 418)
        graphics.setFont(getFont(106))
        for i in range(50):
            this._DummyRepeatIndex = i + 50 * this._GenINFO[19]
            if this._DummyRepeatIndex < len(CustomLists.MapDetails):
                this._DummyList = []
                this._DummyList.push(MapDetails_entry + 9)
                this._DummyList.push(MapDetails_entry2 + 10)
                this._DummyList.push(CustomLists.MapDetails[floor(this._DummyRepeatIndex)][2][2])
                if this._DummyList[1] < 800:
                    if save.CurrentMap == this._DummyRepeatIndex:
                        if this._DummyRepeatIndex % 50 == 0:
                            graphics.drawString("¥", round(this._DummyList[0]
                              - 8), round(this._DummyList[1]
                              + -5))
                        else:
                            graphics.drawString("'", round(this._DummyList[0]
                              - 5), round(this._DummyList[1]
                              - 5))
                    elif this._DummyRepeatIndex in this._MapsUnlocked:
                        if this._DummyRepeatIndex % 50 == 0:
                            graphics.drawString("₹", round(this._DummyList[0]
                              - 8), round(this._DummyList[1]
                              + -5))
                        else:
                            graphics.drawString("[", round(this._DummyList[0]
                              - 5), round(this._DummyList[1]
                              - 5))
                    elif this._DummyList[2] == 0:
                        graphics.drawString("]", round(this._DummyList[0]
                          - 5), round(this._DummyList[1]
                          - 5))
                    if RoyalG("KingdomEnabled", 0, 0) == 1
                        and this._GenINFO[19] < RoyalG("MapWorldsUnlocked", 0, 0)
                        and RoyalG("HasOutpost", this._DummyRepeatIndex, 0) == 1:
                        if RoyalMaps_entry > 2:
                            if RoyalMaps_entry2 == 0:
                                this._DummyText = "脾"
                            elif RoyalMaps_entry2 == 1:
                                this._DummyText = "뭘"
                            elif RoyalMaps_entry2 == 2:
                                this._DummyText = "얼"
                            else:
                                this._DummyText = "temp"
                            graphics.drawString(this._DummyText, round(this._DummyList[0]
                              - 21), round(this._DummyList[1]
                              - 3))
                        elif save.CurrentMap != this._DummyRepeatIndex:
                            if this._DummyRepeatIndex in save.RoyalG[round(7 + 2 * this._GenINFO[19])]:
                                if max(0, RoyalG("OutpostKillsReq", this._DummyRepeatIndex, 0) - RoyalMaps_entry3) <= 0:
                                    graphics.drawString("젓", round(this._DummyList[0]), round(this._DummyList[1]
                                      - 13))
                                else:
                                    graphics.drawString("젠", round(this._DummyList[0]), round(this._DummyList[1]
                                      - 13))
                            elif max(0, RoyalG("OutpostKillsReq", this._DummyRepeatIndex, 0) - RoyalMaps_entry3) <= 0:
                                graphics.drawString("제", round(this._DummyList[0]), round(this._DummyList[1]
                                  - 13))
                            else:
                                graphics.drawString("言", round(this._DummyList[0]), round(this._DummyList[1]
                                  - 13))
                        if RoyalMaps_entry > 2:
                            if save.RoyalMaps[floor(this._DummyRepeatIndex)][12] == 1:
                                graphics.drawString("팡", round(this._DummyList[0]
                                  - 5), round(this._DummyList[1]
                                  - -2))
                            if this._GenINFO[81] == 1:
                                this._DN6 = RoyalG("OutpostPTSleft", this._DummyRepeatIndex, 0)
                                if this._DN6 >= 1:
                                    graphics.setFont(getFont(151))
                                    graphics.drawString("셀", round(this._DummyList[0]
                                      - 10), round(this._DummyList[1]
                                      - 16))
                                    this._DummyText = this._DN6 + "셈"
                                    graphics.drawString(
                                        this._DummyText,
                                        round(this._DummyList[0]
                                          + 6 - graphics.font.getTextWidth(this._DummyText)
                                          / Engine.SCALE / 2), round(this._DummyList[1]
                                          - 15)
                                    )
                                    graphics.setFont(getFont(106))
        if this._GenINFO[19] == 6:
            this._DummyText = "664,249;627,291;504,338;351,388;218,387;541,382;638,368;720,352"
            this._DummyList = this._DummyText.split(";")
            for index3 in range(len(this._DummyList)):
                graphics.drawString("]", round(str(this._DummyList[index3]).split(",")[0]
                  + 4), round(5 + str(this._DummyList[index3]).split(",")[1]))
        if RoyalG("KingdomEnabled", 0, 0) == 1
            and this._GenINFO[19] < RoyalG("MapWorldsUnlocked", 0, 0):
            if this._GenINFO[81] != 1:
                graphics.setFont(getFont(784))
                getFont(784).set_letterSpacing(-1)
                if this._GenINFO[84] >= 0:
                    graphics.alpha = 1
                for index4 in range(50):
                    if save.CurrentMap != round(index4 + 50 * this._GenINFO[19])
                        or this._GenINFO[81] == 2:
                        this._DummyRepeatIndex = index4 + 50 * this._GenINFO[19]
                        this._DummyText = ""
                        for index5 in range(len(save.RoyalG[round(7 + 2 * this._GenINFO[19])])):
                            if save.RoyalG[round(7 + 2 * this._GenINFO[19])][index5] == round(this._DummyRepeatIndex):
                                this._DummyText += str("....=;'/".split("")[floor(save.RoyalG[round(6
                                  + 2 * this._GenINFO[19])][index5])])
                        if "" != this._DummyText:
                            graphics.drawString(
                                this._DummyText,
                                round(15 + MapDetails_entry
                                  - graphics.font.getTextWidth(this._DummyText)
                                  / Engine.SCALE / 2), round(MapDetails_entry2
                                  + -9)
                            )
                            if RoyalMaps_entry < 2
                                and max(0, RoyalG("OutpostKillsReq", this._DummyRepeatIndex, 0) - RoyalMaps_entry3) <= 0:
                                graphics.drawString(
                                    "~",
                                    round(15 + MapDetails_entry
                                      - graphics.font.getTextWidth(this._DummyText)
                                      / Engine.SCALE / -2), round(MapDetails_entry2
                                      + -9)
                                )
                getFont(784).set_letterSpacing(0)
                graphics.alpha = 1
            for i in range(20):
                if CustomLists.RoyalResources[round(i + 20 * this._GenINFO[19])][3] != -1:
                    graphics.setFont(getFont(80))
                    getFont(80).set_letterSpacing(-1)
                    this._DN3 = RoyalG("ResNodeQTYmax", round(i
                      + 20 * this._GenINFO[19]), 0)
                      - save.RoyalG[4][round(i
                      + 20 * this._GenINFO[19])]
                    if this._DN3 < 0:
                        this._DN3 = 0
                    this._DummyText = if this._DN3 < 10000000
                        then str(CommaNotation(this._DN3))
                        else str(NotateNumber(this._DN3, "Big"))
                    if save.RoyalG[4][round(i + 20 * this._GenINFO[19])] == -1:
                        this._DummyText = "딜"
                    graphics.drawString(
                        this._DummyText,
                        round(
                            CustomLists.RoyalResources[round(i
                              + 20 * this._GenINFO[19])][0]
                            + (28 - graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE / 2)
                        ),
                        round(CustomLists.RoyalResources[round(i
                          + 20 * this._GenINFO[19])][1]
                          + 2)
                    )
            if this._GenINFO[20] >= 0
                and RoyalG("HasOutpost", this._GenINFO[20], 0) == 1
                and this._GenINFO[81] == 1:
                this._DummyNumber = CustomLists.MapDetails[floor(this._GenINFO[20])][2][0]
                  + 26
                if this._DummyNumber > 456:
                    this._DummyNumber -= 445
                if RoyalMaps_entry4 < 2:
                    this._DummyNumber2 = -50
                      + CustomLists.MapDetails[floor(this._GenINFO[20])][2][1]
                else:
                    this._DummyNumber2 = RoyalG("Yi_OutpostInfo", 0, 0)
                graphics.setFont(getFont(784))
                graphics.drawString("!", round(this._DummyNumber), round(this._DummyNumber2))
                graphics.setFont(getFont(336))
                this._DummyText = CustomLists.MapDispName[floor(this._GenINFO[20])]
                  + "_Outpost"
                if RoyalMaps_entry4 < 2:
                    this._DummyText = "Monster_Territory"
                if graphics.font.getTextWidth(this._DummyText) / Engine.SCALE > 396:
                    getFont(336).set_letterSpacing(-1)
                if graphics.font.getTextWidth(this._DummyText) / Engine.SCALE > 396:
                    this._DummyText = StringTools.replace(this._DummyText, "temp", "@")
                graphics.drawString(
                    this._DummyText,
                    round(this._DummyNumber
                      + (212 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2)), round(this._DummyNumber2
                      + 9)
                )
                getFont(336).set_letterSpacing(0)
                graphics.setFont(getFont(360))
                this._DN3 = save.RoyalMaps[floor(this._GenINFO[20])][10]
                this._DummyText = str(["RESOURCE_DEPOT", "칩", "渎"][floor(this._DN3)])
                if RoyalMaps_entry4 < 2:
                    graphics.setFont(getFont(74))
                    this._DummyText = "UNCONTROLLED_AREA"
                    if max(0, RoyalG("OutpostKillsReq", this._GenINFO[20], 0) - RoyalMaps_entry5) <= 0:
                        graphics.setFont(getFont(151))
                        this._DummyText = "UNCONTESTED_AREA"
                graphics.drawString(
                    this._DummyText,
                    round(this._DummyNumber
                      + (212 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2)), round(this._DummyNumber2
                      + 37)
                )
                this._DummyText = ""
                graphics.setFont(getFont(360))
                if RoyalG("OutpostTypesUnlocked", 0, 0) >= 2 and RoyalMaps_entry4 >= 2:
                    if round(this._DN3 + 1) >= RoyalG("OutpostTypesUnlocked", 0, 0):
                        graphics.drawString(
                            "}",
                            round(this._DummyNumber
                              + (286 + graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE / 2)), round(this._DummyNumber2
                              + 33)
                        )
                    else:
                        graphics.drawString(
                            ">",
                            round(this._DummyNumber
                              + (286 + graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE / 2)), round(this._DummyNumber2
                              + 33)
                        )
                    if this._DN3 == 0:
                        graphics.drawString(
                            "{",
                            round(this._DummyNumber
                              + (120 - graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE / 2)), round(this._DummyNumber2
                              + 33)
                        )
                    else:
                        graphics.drawString(
                            "<",
                            round(this._DummyNumber
                              + (120 - graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE / 2)), round(this._DummyNumber2
                              + 33)
                        )
                this._DummyNumber2 = round(this._DummyNumber2 + 54)
                if RoyalMaps_entry4 < 2:
                    graphics.setFont(getFont(784))
                    graphics.drawString("$", round(this._DummyNumber), round(this._DummyNumber2))
                    r = 29
                    s = 76
                    n = 247
                    n = n << 16 | s << 8 | r
                    graphics.fillColor = if n < 0 then n + 16777216 else n
                    graphics.fillRect(
                        round(this._DummyNumber + 5), round(this._DummyNumber2 + 1), 413
                        * max(0, min(1, 1 - RoyalMaps_entry5
                          / RoyalG("OutpostKillsReq", this._GenINFO[20], 0))), 14
                    )
                    r = 8
                    s = 8
                    if null == s:
                        s = 0
                    n = 188
                    n = n << 16 | s << 8 | r
                    graphics.fillColor = if n < 0 then n + 16777216 else n
                    graphics.fillRect(
                        round(this._DummyNumber + 5), round(this._DummyNumber2 + 2), 413
                        * max(0, min(1, 1 - RoyalMaps_entry5
                          / RoyalG("OutpostKillsReq", this._GenINFO[20], 0))), 12
                    )
                    graphics.setFont(getFont(80))
                    this._DN3 = max(0, RoyalG("OutpostKillsReq", this._GenINFO[20], 0)
                      - RoyalMaps_entry5)
                    this._DummyText = if this._DN3 < 10000000
                        then "番_" + CommaNotation(this._DN3)
                        else "番_" + NotateNumber(this._DN3, "Big")
                    if this._DN3 <= 0:
                        this._DummyText = "贫"
                    graphics.drawString(
                        this._DummyText,
                        round(this._DummyNumber
                          + (212 - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2)), round(this._DummyNumber2
                          + 3)
                    )
                    this._DummyNumber2 = round(this._DummyNumber2 + 17)
                    graphics.setFont(getFont(784))
                    graphics.drawString("^", round(this._DummyNumber), round(this._DummyNumber2))
                    graphics.setFont(getFont(315))
                    if this._DN3 <= 0:
                        this._DummyText = "赌"
                        graphics.drawString(
                            this._DummyText,
                            round(this._DummyNumber
                              + (212 - graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE / 2)), round(this._DummyNumber2)
                        )
                    else:
                        graphics.alpha = (60 + 20 * Trigg("sin", 1, 2)) / 100
                        this._DummyText = "Clear_away_all_threatening_monsters_in_order_to_build_an_Outpost!"
                        graphics.drawString(
                            this._DummyText,
                            round(this._DummyNumber
                              + (212 - graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE / 2)), round(this._DummyNumber2
                              + 3)
                        )
                    graphics.alpha = 1
                else:
                    for i in range(5):
                        if RoyalG("MapOutpostBarUnlocked", i, 0) == 1:
                            this._DN3 = save.RoyalMaps[floor(this._GenINFO[20])][round(3
                              + i)]
                            this._DN4 = RoyalG("OutpostEXPreq", this._GenINFO[20], i)
                            this._DN5 = RoyalG("OutpostEXPrank", this._GenINFO[20], i)
                            this._DN6 = RoyalG("OutpostEXPreqPREV", this._GenINFO[20], i)
                            graphics.setFont(getFont(784))
                            graphics.drawString("$", round(this._DummyNumber), round(this._DummyNumber2))
                            this._DummyText = "74,229,74;249,130,114;255,214,97;158,216,216;236,214,133"
                            this._DummyText2 = "11,143,59;131,61,148;68,138,166;144,117,113;158,51,73"
                            n = floor(str(this._DummyText.split(";")[i]).split(",")[0])
                            s = floor(str(this._DummyText.split(";")[i]).split(",")[1])
                            r = floor(str(this._DummyText.split(";")[i]).split(",")[2])
                            if null == r:
                                r = 0
                            if null == s:
                                s = 0
                            if null == n:
                                n = 0
                            n = n << 16 | s << 8 | r
                            graphics.fillColor = if n < 0 then n + 16777216 else n
                            graphics.fillRect(round(this._DummyNumber
                              + 5), round(this._DummyNumber2
                              + 1), 413 * max(0, min(1, (this._DN3 - this._DN6)
                              / (this._DN4 - this._DN6))), 14)
                            n = floor(str(this._DummyText2.split(";")[i]).split(",")[0])
                            s = floor(str(this._DummyText2.split(";")[i]).split(",")[1])
                            r = floor(str(this._DummyText2.split(";")[i]).split(",")[2])
                            if null == r:
                                r = 0
                            if null == s:
                                s = 0
                            if null == n:
                                n = 0
                            n = n << 16 | s << 8 | r
                            graphics.fillColor = if n < 0 then n + 16777216 else n
                            graphics.fillRect(round(this._DummyNumber
                              + 5), round(this._DummyNumber2
                              + 2), 413 * max(0, min(1, (this._DN3 - this._DN6)
                              / (this._DN4 - this._DN6))), 12)
                            graphics.setFont(getFont(80))
                            graphics.drawString(["刺", "制", "刮", "到", "利"][i]
                              + ("赖_" + this._DN5), round(this._DummyNumber
                              + 7), round(this._DummyNumber2
                              + 3))
                            this._DummyText = if this._DN4 < 10000000
                                then CommaNotation(this._DN3)
                                  + ("/" + CommaNotation(this._DN4))
                                else NotateNumber(this._DN3, "Big")
                                  + ("/" + NotateNumber(this._DN4, "Big"))
                            graphics.drawString(
                                this._DummyText,
                                round(this._DummyNumber
                                  + (212 - graphics.font.getTextWidth(this._DummyText)
                                  / Engine.SCALE / 2)), round(this._DummyNumber2
                                  + 3)
                            )
                            this._DummyNumber2 = round(this._DummyNumber2 + 17)
                    graphics.setFont(getFont(784))
                    graphics.drawString("%", round(this._DummyNumber), round(this._DummyNumber2))
                    graphics.setFont(getFont(151))
                    this._DummyText = "YOU_HAVE;"
                      + RoyalG("OutpostPTSleft", this._GenINFO[20], 0)
                      + "稍"
                    graphics.drawString(
                        this._DummyText,
                        round(this._DummyNumber
                          + (212 - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2)), round(this._DummyNumber2
                          + 2)
                    )
                    if RoyalG("UnitsUnlocked", 0, 0) > 1 and save.RoyalG[3][4] == 0:
                        graphics.setFont(getFont(496))
                        graphics.drawString(
                            "病",
                            round(this._DummyNumber
                              + (33 + 4 * Trigg("sin", 1, 2))), round(this._DummyNumber2
                              + 66)
                        )
                        graphics.setFont(getFont(33))
                        graphics.drawString("CLICK_THE_WORKER_TO", round(this._DummyNumber
                          + 109), round(this._DummyNumber2
                          + 70))
                        graphics.drawString("CHANGE_THEIR_PROFESSION!", round(this._DummyNumber
                          + 109), round(this._DummyNumber2
                          + 86))
                    for i in range(3):
                        this._DummyRepeatIndex = i
                        if not (i == 2 and RoyalG("GEDunlocked", 0, 0) == 0):
                            graphics.setFont(getFont(784))
                            if RoyalG("OutpostPTSleft", this._GenINFO[20], 0) < RoyalG("OutpostCost", this._GenINFO[20], i):
                                this._DummyText = "*"
                            elif isMouseDown()
                                and IsXYmouseWithinBounds(346 + this._DummyNumber, 412 + this._DummyNumber, round(this._DummyNumber2 + 21 + 96 * i), round(this._DummyNumber2 + 89 + 96 * i)) == 1:
                                this._DummyText = "#"
                            else:
                                this._DummyText = "@"
                            graphics.drawString(this._DummyText, round(this._DummyNumber
                              + 346), round(round(this._DummyNumber2 + 22 + 96 * i)))
                            graphics.setFont(getFont(137))
                            this._DummyText = "许"
                              + RoyalG("OutpostCost", this._GenINFO[20], i)
                              + "讲"
                            graphics.drawString(
                                this._DummyText,
                                round(this._DummyNumber
                                  + (379 - graphics.font.getTextWidth(this._DummyText)
                                  / Engine.SCALE / 2)), round(round(this._DummyNumber2
                                  + 89 + 96 * i))
                            )
                        graphics.setFont(getFont(472))
                        this._DummyText = ["Expanded_Barracks", "Advanced_Logistics", "Greater_Education"][i]
                          + ("temp-_Lv." + round(save.RoyalMaps[floor(this._GenINFO[20])][round(i)]))
                        if i == 2 and RoyalG("GEDunlocked", 0, 0) == 0:
                            this._DummyText = "绚_Locked"
                        graphics.drawString(this._DummyText, round(this._DummyNumber
                          + 8), round(round(this._DummyNumber2 + 21 + 96 * i)
                          + 2))
                        graphics.setFont(getFont(109))
                        this._DummyList = []
                        this._DummyText = str(["Adds_a_new_stationary_unit_slots!", "Increases_Resource_Collection_rate_by_+{%_and_connection_range_by_+$_pixels._@_Collection_Rate:temp&/hr_@_Max_Range:temp^px", "Boosts_all_EXP_earned_from_all_units_at_this_Outpost_by_+{%"][floor(this._DummyRepeatIndex)])
                        if save.RoyalMaps[floor(this._GenINFO[20])][10] == 1
                            and this._DummyRepeatIndex == 1:
                            this._DummyText = "Boosts_all_Rank_EXP_gain_by_*x_and_Collection_Rate_by_|x_for_all_connected_outposts_@___@_Max_Range:temp^px"
                        this._DummyText = StringTools.replace(
                            this._DummyText, "{",
                            str(CommaNotation(RoyalG("OutpostLV_Bonuses", i, 0)
                              * round(save.RoyalMaps[floor(this._GenINFO[20])][round(i)])))
                        )
                        if this._DummyRepeatIndex == 0 and RoyalMaps_entry5 >= 5:
                            this._DummyText = StringTools.replace(str(NotateNumber(1
                              + 10 * round(RoyalMaps_entry5 - 5)
                              / 100, "MultiplierInfo")), "#", "")
                              + "x_Resource_Collection_Rate!"
                        if this._DummyRepeatIndex == 1:
                            this._DummyText = StringTools.replace(
                                this._DummyText, "$",
                                str(floor(RoyalG("OutpostLV_Bonuses", 1, 1)
                                  * (save.RoyalMaps[floor(this._GenINFO[20])][1]
                                  / (save.RoyalMaps[floor(this._GenINFO[20])][1] + 100))))
                            )
                            this._DN6 = RoyalG("OutpostResourceRate", this._GenINFO[20], 0)
                            this._DummyText = if this._DN6 < 1000000000
                                then StringTools.replace(this._DummyText, "&", str(CommaNotation(this._DN6)))
                                else StringTools.replace(this._DummyText, "&", str(NotateNumber(this._DN6, "Big")))
                            this._DummyText = StringTools.replace(this._DummyText, "^", str(floor(RoyalG("OutpostRange", this._GenINFO[20], 0))))
                            this._DummyText = StringTools.replace(
                                this._DummyText, "*",
                                StringTools.replace(
                                    str(NotateNumber(1
                                      + RoyalG("SupportEXP", this._GenINFO[20], 99)
                                      / 100, "MultiplierInfo")), "#", ""
                                )
                            )
                            this._DummyText = StringTools.replace(
                                this._DummyText, "|",
                                StringTools.replace(
                                    str(NotateNumber(1
                                      + RoyalG("SupportCollection", this._GenINFO[20], 99)
                                      / 100, "MultiplierInfo")), "#", ""
                                )
                            )
                        if this._DummyRepeatIndex == 2:
                            if RoyalG("GEDunlocked", 0, 0) == 0:
                                this._DummyText = "Your_kingdom_does_not_yet_value_education_nor_respect_it's_impact_on_broader_society._@_Unlock_this_upgrade_from_Armory_Shelf_议"
                                  + round(CustomLists.Research[43 = ArmoryUpgradeOrder].indexOf("57") + 1)
                            else:
                                this._DummyText = StringTools.replace(this._DummyText, "$", str("green_bar green_bar green_and_purple_bars green,_purple,_and_blue_bars green,_purple,_blue,_and_grey_bars green,_purple,_blue,_grey,_and_red_bars".split(" ")[floor(RoyalG("MapOutpostBarUnlockedTot", 0, 0))]))
                        this._texto = getFont(109)
                        this._DummyList.push(328)
                        this._DummyList.push(1)
                        this._DummyList.push("")
                        this._DummyList.push(this._texto)
                        this._DummyList2 = linesofText(this._DummyText, this._DummyList)
                        s = len(this._DummyList2)
                        for index6 in range(s):
                            graphics.drawString(str(this._DummyList2[index6]), round(this._DummyNumber
                              + 8), round(round(this._DummyNumber2 + 42 + 96 * this._DummyRepeatIndex)
                              + 16 * index6))
                        if i == 0:
                            this._DummyText = str(save.RoyalMaps[floor(this._GenINFO[20])][11])
                            this._DN6 = 0
                            graphics.setFont(getFont(784))
                            for index7 in range(len(this._DummyText)):
                                if "1" != this._DummyText.charAt(index7):
                                    graphics.drawString("&", round(this._DummyNumber
                                      + (9 + 32 * this._DN6)), round(round(this._DummyNumber2
                                      + 43 + 48)))
                                    graphics.drawString(str("__{}[]".split("")[floor(this._DummyText.charAt(index7))]), round(this._DummyNumber
                                      + (7 + 32 * this._DN6)), round(round(this._DummyNumber2 + 43 + 21)))
                                    this._DN6 += 1
            if this._GenINFO[83] >= 0 and this._GenINFO[81] == 0:
                graphics.alpha = (83 + 17 * Trigg("sin", 2, 6)) / 100
                this._DummyNumber = CustomLists.MapDetails[floor(this._GenINFO[83])][2][0]
                  + 17
                this._DummyNumber2 = 14 + CustomLists.MapDetails[floor(this._GenINFO[83])][2][1]
                this._DN4 = getMouseX()
                this._DN5 = getMouseY()
                this._DN3 = sqrt(pow(this._DN4 - this._DummyNumber, 2)
                  + pow(this._DN5 - this._DummyNumber2, 2))
                if this._DN3 > RoyalG("OutpostRange", this._GenINFO[83], 0):
                    n = 255
                    r = 0
                    s = 0
                elif save.RoyalMaps[floor(this._GenINFO[83])][10] == 0:
                    n = 247
                    s = 222
                    r = 42
                elif save.RoyalMaps[floor(this._GenINFO[83])][10] == 1:
                    n = 49
                    s = 206
                    r = 240
                else:
                    n = 248
                    s = 180
                    r = 248
                if null == r:
                    r = 0
                if null == s:
                    s = 0
                if null == n:
                    n = 0
                graphics.strokeColor = n << 16 | s << 8 | r
                graphics.strokeSize = 4
                graphics.drawLine(
                    this._DummyNumber, this._DummyNumber2, this._DummyNumber
                    + (this._DN4 - this._DummyNumber)
                      * (min(this._DN3, RoyalG("OutpostRange", this._GenINFO[83], 0))
                      / this._DN3), this._DummyNumber2
                    + (this._DN5 - this._DummyNumber2)
                      * (min(this._DN3, RoyalG("OutpostRange", this._GenINFO[83], 0))
                      / this._DN3)
                )
                graphics.alpha = 1
            if this._GenINFO[84] >= 0:
                graphics.setFont(getFont(784))
                this._DummyText = str("....()|+".split("")[floor(save.RoyalG[round(6
                  + 2 * this._GenINFO[19])][floor(this._GenINFO[84])])])
                graphics.drawString(
                    this._DummyText,
                    round(getMouseX() + -12),
                    round(getMouseY() + -12)
                )
    if save.MenuType == 5 and save.MenuType2 == 12 and this._UIinventoryOn4[17] == 1:
        graphics.setFont(getFont(318))
        this._DummyText = "肥"
        if IsXYmouseWithinBounds(660, 795, 60, 102) == 1:
            this._DummyText = "肢"
        graphics.drawString(this._DummyText, 657, 58)
        graphics.setFont(getFont(295))
        graphics.drawString("|", 338, 68)
        if this._GenINFO[68] == 1:
            graphics.setFont(getFont(295))
            if this._GenINFO[69] > -0.5:
                graphics.drawString("/", 65, 140 + 41 * this._GenINFO[69])
            graphics.drawString(":", 77, 144)
            graphics.drawString('"', 77, 258)
            graphics.drawString("?", 67, 66)
            for index8 in range(6): # walks save.OptionsListAccount[140..145], save.OptionsListAccount[146..151]
                OptionsListAccount_entry = save.OptionsListAccount[140 + index8]
                graphics.setFont(getFont(95))
                this._DummyText = if index8 == 0 then "JUMP]ROPE]PORTAL" else if index8 == 1 then "JUMP_DOWN" else if index8 == 2 then "MOVE_LEFT" else if index8 == 3 then "MOVE_RIGHT" else if index8 == 4 then "INTERACT]TALK" else "ATTACK_MONSTER"
                graphics.drawString(this._DummyText, 114, 144 + 41 * index8)
                graphics.setFont(getFont(591))
                this._DummyText = str(save.OptionsListAccount[146
                  + index8]).toUpperCase()
                if OptionsListAccount_entry == 32:
                    this._DummyText = "SPACE"
                elif OptionsListAccount_entry == 18:
                    this._DummyText = "ALT"
                elif OptionsListAccount_entry == 15:
                    this._DummyText = "WIN"
                elif OptionsListAccount_entry == 45:
                    this._DummyText = "INS"
                elif OptionsListAccount_entry == 36:
                    this._DummyText = "HOME"
                elif OptionsListAccount_entry == 33:
                    this._DummyText = "PGUP"
                elif OptionsListAccount_entry == 34:
                    this._DummyText = "PGDN"
                elif OptionsListAccount_entry == 35:
                    this._DummyText = "END"
                graphics.drawString("Bound_Key:temp"
                  + this._DummyText, 114, 162
                  + 41 * index8)
        graphics.setFont(getFont(295))
        graphics.drawString("[", 709, 377)
        graphics.drawString("q", 629, 377)
        graphics.drawString("r", 570, 377)
        if save.OptionsListAccount[27] == 0:
            graphics.drawString("p", 714, 443)
        if save.OptionsListAccount[28] == 0:
            graphics.drawString("p", 627, 443)
    if save.MenuType == 5 and save.MenuType2 == 100 and this._UIinventoryOn4[43] == 1:
        for index9 in range(len(CustomLists.AdvancedOptions)): # walks save.OptionsListAccount[523..522 + len(CustomLists.AdvancedOptions)]
            graphics.setFont(getFont(472))
            graphics.drawString(
                str(str(CustomLists.AdvancedOptions[index9]).split("|")[0]), round(160
                  + 333 * (index9 - 2 * floor(index9 / 2))), round(96
                  + 24 * floor(index9 / 2))
            )
            this._DummyText = if floor(index9 / 2) % 2 == 0 then "肖" else "肋"
            graphics.drawString(this._DummyText, round(412
              + 333 * (index9 - 2 * floor(index9 / 2))), round(94
              + 24 * floor(index9 / 2)))
            if save.OptionsListAccount[round(523 + index9)] == 1:
                this._DummyText = "肥"
            else:
                this._DummyText = "肢"
            graphics.drawString(
                this._DummyText,
                this._UIinventory4[44][index9].get_x() / Engine.SCALE,
                this._UIinventory4[44][index9].get_y() / Engine.SCALE
            )
            graphics.setFont(getFont(318))
            if index9 == this._GenINFO[80]:
                graphics.drawString("職", round(153
                  + 323 * (index9 - 2 * floor(index9 / 2))), round(90
                  + 24 * floor(index9 / 2)))
            graphics.setFont(getFont(109))
            if this._GenINFO[80] >= 0:
                this._DummyText = str(str(CustomLists.AdvancedOptions[floor(this._GenINFO[80])]).split("|")[1])
                this._DummyText = StringTools.replace(this._DummyText, "$", str(save.GetPlayersUsernames[0]))
                if save.ServerGemsReceived < 4000:
                    this._DummyText = StringTools.replace(
                        this._DummyText, "#", "You_must_buy_a_total_of_4000_gems_from_any_packs_to_disable_'Daily'_Pack_Popups,_and_instead_only_get_notified_when_a_new_pack_is_added_or_rotated_in._@_You've_bought_"
                        + CommaNotation(save.ServerGemsReceived)
                          + "_gems,_hope_you've_had_fun_so_far!"
                    )
                else:
                    this._DummyText = StringTools.replace(this._DummyText, "#", "Thank_you_for_supporting_IdleOn!_You_no_longer_get_daily_Pack_Popups,_and_instead_will_only_see_them_when_a_new_pack_is_added_or_rotated_in!")
                    if save.OptionsListAccount[523] == 0 and this._GenINFO[80] == 0:
                        this._DummyText += "temp@_I_don't_really_care_if_you_turn_this_off,_you_still_won't_get_daily_Pack_Popups."
            else:
                this._DummyText = "Hover_over_a_Feature_Toggle_to_see_more_info_on_what_it_does!_They're_REALLY_convenient!"
            this._DummyList = []
            this._texto = getFont(109)
            this._DummyList.push(115)
            this._DummyList.push(1)
            this._DummyList.push("")
            this._DummyList.push(this._texto)
            this._DummyList2 = linesofText(this._DummyText, this._DummyList)
            for index10 in range(len(this._DummyList2)):
                graphics.drawString(str(this._DummyList2[index10]), 12, round(97
                  + 16 * index10))
```

**Uses:** `CommaNotation`, `Companions`, `IsXYmouseWithinBounds`, `LANGUAGEfont`, `Language`, `NotateNumber`, `RoyalG`, `Trigg`, `charAt`, `drawLine`, `drawString`, `fillRect`, `getTextWidth`, `get_x`, `get_y`, `indexOf`, `linesofText`, `push`, `setFont`, `set_letterSpacing`, `split`, `toUpperCase`  
**Reads:** `CurrenciesOwned`, `CurrentMap`, `CustomLists`, `GetPlayersUsernames`, `ItemDefinitionsGET`, `MenuType`, `MenuType2`, `MonsterDefinitionsGET`, `OptionsListAccount`, `QuestComplete`, `QuestStatus`, `RoyalG`, `RoyalMaps`, `ServerGemsReceived`  

### _event_OPTIONS

**Inputs:** `e`

**Tables:** `AdvancedOptions`

```python
if this.wrapper.enabled:
    if save.MenuType == 5 and save.MenuType2 == 12 and this._UIinventoryOn4[17] == 0:
        attachImageToActor(this._UIinventory4[17], this.actor, 327, 58, 1)
        this._UIinventoryOn4[17] = 1
        for index in range(floor(this._GenINFO[23])):
            attachImageToActor(this._UIinventory4[18][index], this.actor, 479
              + 226 * (index - 2 * floor(index / 2)), 123
              + 44 * floor(index / 2), 1)
            this._UIinventoryOn4[18][index] = 1
            attachImageToActor(this._UIinventory4[19][index], this.actor, floor(479
              + 46 * this._GenINFO[22][index]
              + 226 * (index - 2 * floor(index / 2))), 123
              + 44 * floor(index / 2), 1)
            this._UIinventoryOn4[19][index] = 1
            if this._GenINFO[22][index] == 1:
                setFilterForImage(
                    this._UIinventory4[18][index],
                    createHueFilter(147)
                )
                setFilterForImage(
                    this._UIinventory4[19][index],
                    createHueFilter(147)
                )
    elif save.MenuType == 5 and save.MenuType2 == 12 and this._UIinventoryOn4[17] == 1:
        for index2 in range(floor(this._GenINFO[23])):
            if this._GenINFO[24][index2] == 1
                and (this._DummyNumber = round(this._UIinventory4[19][index2].get_x() / Engine.SCALE), abs(this._DummyNumber - round(479 + 226 * (index2 - 2 * floor(index2 / 2)))) < 3 or abs(this._DummyNumber - round(525 + 226 * (index2 - 2 * floor(index2 / 2)))) < 3):
                this._GenINFO[24][index2] = 0
                clearFiltersForImage(this._UIinventory4[18][index2])
                clearFiltersForImage(this._UIinventory4[19][index2])
                if this._GenINFO[22][index2] == 1:
                    setFilterForImage(
                        this._UIinventory4[18][index2],
                        createHueFilter(147)
                    )
                    setFilterForImage(
                        this._UIinventory4[19][index2],
                        createHueFilter(147)
                    )
    elif save.MenuType2 != 12 and this._UIinventoryOn4[17] == 1:
        this._GenINFO[68] = 0
        this._GenINFO[69] = -1
        removeImage(this._UIinventory4[17])
        this._UIinventoryOn4[17] = 0
        for i in range(floor(this._GenINFO[23])):
            if this._UIinventoryOn4[18][i] == 1:
                removeImage(this._UIinventory4[18][i])
                this._UIinventoryOn4[18][i] = 0
        for i in range(floor(this._GenINFO[23])):
            if this._UIinventoryOn4[19][i] == 1:
                removeImage(this._UIinventory4[19][i])
                this._UIinventoryOn4[19][i] = 0
        for i in range(len(this._UIinventoryOn4[40])):
            if this._UIinventoryOn4[40][i] == 1:
                removeImage(this._UIinventory4[40][i])
                this._UIinventoryOn4[40][i] = 0
    if save.MenuType == 5 and save.MenuType2 == 100 and this._UIinventoryOn4[43] == 0:
        this._UIinventory4[43] = addImgInst("UIoptionsAdv.png")
        attachImageToActor(this._UIinventory4[43], this.actor, 2, 45, 1)
        this._UIinventoryOn4[43] = 1
        for index3 in range(len(this._UIinventoryOn4[44])): # walks save.OptionsListAccount[523..522 + len(this._UIinventoryOn4[44])]
            attachImageToActor(
                this._UIinventory4[44][index3], this.actor,
                round(415 + 19 * save.OptionsListAccount[round(523 + index3)]
                  + 333 * (index3 - 2 * floor(index3 / 2))), round(97
                  + 24 * floor(index3 / 2)), 1
            )
            this._UIinventoryOn4[44][index3] = 1
    elif save.MenuType == 5 and save.MenuType2 == 100 and this._UIinventoryOn4[43] == 1:
        this._GenINFO[80] = -1
        isMouseDown()
        for index4 in range(len(CustomLists.AdvancedOptions)):
            this._DummyNumber = 157 + 333 * (index4 - 2 * floor(index4 / 2))
            this._DummyNumber2 = 90 + 24 * floor(index4 / 2)
            if IsXYmouseWithinBounds(this._DummyNumber, this._DummyNumber + 320, this._DummyNumber2, this._DummyNumber2 + 26) == 1:
                this._GenINFO[80] = index4
    elif save.MenuType2 != 100 and this._UIinventoryOn4[43] == 1:
        removeImage(this._UIinventory4[43])
        this._UIinventoryOn4[43] = 0
        for index5 in range(floor(this._UIinventoryOn4[44])):
            if this._UIinventoryOn4[44][index5] == 1:
                removeImage(this._UIinventory4[44][index5])
                this._UIinventoryOn4[44][index5] = 0
```

**Uses:** `IsXYmouseWithinBounds`, `addImgInst`, `get_x`  
**Reads:** `CustomLists`, `MenuType`, `MenuType2`, `OptionsListAccount`  

### _event_Options

**Tables:** `AdvancedOptions`, `OptionsTogglesData[*][0]`, `OptionsTogglesData[*][1]`, `OptionsTogglesData[*][2]`

```python
OptionsTogglesData_entry = floor(CustomLists.OptionsTogglesData[floor(this._DummyNumber)][0])
if this.wrapper.enabled:
    if save.MenuType == 5 and save.MenuType2 == 12 and this._UIinventoryOn4[17] == 1:
        if IsXYmouseWithinBounds(338, 450, 68, 100) == 1:
            if this._GenINFO[68] == 1:
                this._GenINFO[69] = -1
                this._GenINFO[68] = 0
                for index in range(len(this._UIinventoryOn4[40])):
                    if this._UIinventoryOn4[40][index] == 1:
                        removeImage(this._UIinventory4[40][index])
                        this._UIinventoryOn4[40][index] = 0
            else:
                this._GenINFO[69] = -1
                this._GenINFO[68] = 1
                for index2 in range(len(this._UIinventoryOn4[40])):
                    if this._UIinventoryOn4[40][index2] == 0:
                        this._DummyNumber2 = if index2 == 0 then 58 else if index2 < 9 then 194
                          + 22 * (index2 - 1) else 359
                        attachImageToActor(this._UIinventory4[40][index2], this.actor, 37, floor(this._DummyNumber2), 1)
                        this._UIinventoryOn4[40][index2] = 1
        if this._GenINFO[68] == 1:
            if IsXYmouseWithinBounds(62, 263, 140, 181) == 1:
                this._GenINFO[69] = 0
            if IsXYmouseWithinBounds(62, 263, 181, 222) == 1:
                this._GenINFO[69] = 1
            if IsXYmouseWithinBounds(62, 263, 222, 263) == 1:
                this._GenINFO[69] = 2
            if IsXYmouseWithinBounds(62, 263, 263, 304) == 1:
                this._GenINFO[69] = 3
            if IsXYmouseWithinBounds(62, 263, 304, 345) == 1:
                this._GenINFO[69] = 4
            if IsXYmouseWithinBounds(62, 263, 345, 386) == 1:
                this._GenINFO[69] = 5
        if getMouseY() > 115 and getMouseY() < 418:
            this._DummyNumber = -1
            if getMouseX() > 470 and getMouseX() < 558:
                this._DummyNumber = 2 * floor((getMouseY() - 115) / 44)
            elif getMouseX() > 695 and getMouseX() < 785:
                this._DummyNumber = 1 + 2 * floor((getMouseY() - 115) / 44)
            if this._DummyNumber != -1 and this._DummyNumber < this._GenINFO[23]:
                if this._GenINFO[22][floor(this._DummyNumber)] == 0:
                    this._GenINFO[22][floor(this._DummyNumber)] = 1
                    save.OptionsList[OptionsTogglesData_entry] = CustomLists.OptionsTogglesData[floor(this._DummyNumber)][2]
                else:
                    this._GenINFO[22][floor(this._DummyNumber)] = 0
                    save.OptionsList[OptionsTogglesData_entry] = CustomLists.OptionsTogglesData[floor(this._DummyNumber)][1]
                e = save.PlayerDATABASE
                e = keys(e)
                i = len(e)
                n = 0
                while n < i:
                    s = e[n++]
                    save.PlayerDATABASE[str(s)].OptionsList[OptionsTogglesData_entry] = save.OptionsList[OptionsTogglesData_entry]
                save.OptionsListAccount[13] = save.OptionsList[21]
                save.OptionsListAccount[36] = save.OptionsList[26]
                this._GenINFO[24][floor(this._DummyNumber)] = 1
                moveImageTo(this._UIinventory4[19][floor(this._DummyNumber)], round(479
                  + 46 * this._GenINFO[22][floor(this._DummyNumber)]
                  + 226 * (this._DummyNumber - 2 * floor(this._DummyNumber / 2))), 123
                  + 44 * floor(this._DummyNumber
                  / 2), 0.2, Easing.quadOut)
                clearFiltersForImage(this._UIinventory4[18][floor(this._DummyNumber)])
                clearFiltersForImage(this._UIinventory4[19][floor(this._DummyNumber)])
                if this._GenINFO[22][floor(this._DummyNumber)] == 1:
                    setFilterForImage(
                        this._UIinventory4[18][floor(this._DummyNumber)],
                        createHueFilter(147)
                    )
                    setFilterForImage(
                        this._UIinventory4[19][floor(this._DummyNumber)],
                        createHueFilter(147)
                    )
                if this._DummyNumber == 11:
                    this._customEvent_AnitAliasing()
            if IsXYmouseWithinBounds(732, 790, 377, 447) == 1:
                openURLInBrowser("https://discord.com/invite/idleon")
                runLater(800, this.actor) given e:
                    if save.OptionsListAccount[27] == 0:
                        save.GemsOwned += 50
                        save.OptionsListAccount[27] = 1
            elif IsXYmouseWithinBounds(648, 724, 377, 447) == 1:
                openURLInBrowser("https://www.twitch.tv/lava_flame2")
                runLater(800, this.actor) given e:
                    if save.OptionsListAccount[28] == 0:
                        save.GemsOwned += 50
                        save.OptionsListAccount[28] = 1
            elif IsXYmouseWithinBounds(566, 644, 377, 447) == 1:
                openURLInBrowser("https://idleon.wiki/wiki/Main_Page")
        if IsXYmouseWithinBounds(660, 795, 60, 102) == 1:
            save.MenuType2 = 100
    if save.MenuType == 5 and save.MenuType2 == 100 and this._UIinventoryOn4[43] == 1:
        for index3 in range(len(CustomLists.AdvancedOptions)): # walks save.OptionsListAccount[523..522 + len(CustomLists.AdvancedOptions)]
            this._DummyNumber = 157 + 333 * (index3 - 2 * floor(index3 / 2))
            this._DummyNumber2 = 90 + 24 * floor(index3 / 2)
            if not (IsXYmouseWithinBounds(this._DummyNumber, this._DummyNumber + 320, this._DummyNumber2, this._DummyNumber2 + 26) != 1
                or index3 == 0
                and save.ServerGemsReceived < 4000):
                if save.OptionsListAccount[round(523 + index3)] == 0:
                    moveImageTo(this._UIinventory4[44][index3], round(this._DummyNumber
                      + 277), round(this._DummyNumber2
                      + 7), 0.25, Easing.quadOut)
                    save.OptionsListAccount[round(523 + index3)] = 1
                else:
                    moveImageTo(this._UIinventory4[44][index3], round(this._DummyNumber
                      + 258), round(this._DummyNumber2
                      + 7), 0.25, Easing.quadOut)
                    save.OptionsListAccount[round(523 + index3)] = 0
        if IsXYmouseWithinBounds(700, 794, 48, 86) == 1:
            save.MenuType2 = 12
```

**Uses:** `IsXYmouseWithinBounds`, `_customEvent_AnitAliasing`  
**Reads:** `CustomLists`, `GemsOwned`, `MenuType`, `MenuType2`, `OptionsList`, `OptionsListAccount`, `PlayerDATABASE`, `ServerGemsReceived`  

### _event_ScrollCircle

**Inputs:** `e`

**Tables:** `AnvilProductionInfo`

```python
if this.wrapper.enabled:
    if this._GenINFO[4] == 1:
        this._GenINFO[1] = min(374, max(getMouseY() - 13, 139))
        setYForImage(this._UIinventory4[3], round(this._GenINFO[1]))
        this._GenINFO[2] = floor((this._GenINFO[1] - 139)
          / (237 / (1 + round(len(CustomLists.AnvilProductionInfo) - 3))))
    elif this._GenINFO[12] == 1:
        this._GenINFO[11] = min(430, max(getMouseY() - 13, 134))
        setYForImage(this._UIinventory4[8], round(this._GenINFO[11]))
        this._GenINFO[13] = floor((this._GenINFO[11] - 134)
          / 296 * max(this._GenINFO[14] - 134, 0))
    elif this._GenINFO[53] == 1:
        this._GenINFO[50] = min(430, max(getMouseY() - 13, 134))
        setYForImage(this._UIinventory4[35], round(this._GenINFO[50]))
        this._GenINFO[51] = floor((this._GenINFO[50] - 134)
          / 296 * max(this._GenINFO[52] - 134, 0))
```

**Reads:** `CustomLists`  

### _event_map

**Tables:** `MapDetails[*][2][0]`, `MapDetails[*][2][1]`, `MapName[*]`, `RoyalResources[*][0]`, `RoyalResources[*][1]`, `RoyalResources[*][3]`

```python
MapDetails_entry2 = CustomLists.MapDetails[floor(this._GenINFO[20])][2][1]
MapDetails_entry = CustomLists.MapDetails[floor(this._GenINFO[20])][2][0]
if this.wrapper.enabled and save.MenuType == 4 and this._UIinventoryOn4[10] == 1:
    this._DN3 = 0
    if RoyalG("KingdomEnabled", 0, 0) == 1:
        if this._GenINFO[20] >= 0
            and RoyalG("HasOutpost", this._GenINFO[20], 0) == 1
            and this._GenINFO[81] == 1:
            this._DummyNumber = MapDetails_entry + 26
            if this._DummyNumber > 456:
                this._DummyNumber -= 445
            if len(save.RoyalMaps[floor(this._GenINFO[20])]) < 2:
                if len(save.RoyalMaps[floor(this._GenINFO[20])]) >= 1
                    and IsXYmouseWithinBounds(this._DummyNumber, this._DummyNumber + 423, MapDetails_entry2 + -50, MapDetails_entry2 + 50) == 1:
                    if IsXYmouseWithinBounds(this._DummyNumber + 400, this._DummyNumber + 423, MapDetails_entry2 + -50, MapDetails_entry2 + -20) == 1:
                        this._GenINFO[20] = round(50 * this._GenINFO[19])
                    elif save.RoyalMaps[floor(this._GenINFO[20])][0] >= RoyalG("OutpostKillsReq", this._GenINFO[20], 0)
                        and IsXYmouseWithinBounds(this._DummyNumber + 126, this._DummyNumber + 293, MapDetails_entry2 + 6, MapDetails_entry2 + 50) == 1:
                        ActionBlock("MakeOutpost_RG", "nah", this._GenINFO[20], 0)
                    this._DN3 = 1
            elif IsXYmouseWithinBounds(this._DummyNumber, this._DummyNumber + 423, RoyalG("Yi_OutpostInfo", 0, 0), RoyalG("Yi_OutpostInfo", 0, 0) + 349 + 17 * RoyalG("MapOutpostBarUnlockedTot", 0, 0)) == 1:
                if IsXYmouseWithinBounds(this._DummyNumber + 400, this._DummyNumber + 423, RoyalG("Yi_OutpostInfo", 0, 0), RoyalG("Yi_OutpostInfo", 0, 0) + 22) == 1:
                    this._GenINFO[20] = round(50 * this._GenINFO[19])
                this._DummyNumber2 = RoyalG("Yi_OutpostInfo", 0, 0)
                if IsXYmouseWithinBounds(this._DummyNumber + 100, this._DummyNumber + 350, round(this._DummyNumber2 + 31), round(this._DummyNumber2 + 53)) == 1:
                    if save.RoyalMaps[floor(this._GenINFO[20])][10] > 0
                        and getMouseX() < this._DummyNumber + 210:
                        this._DN5 = round(save.RoyalMaps[floor(this._GenINFO[20])][10]
                          - 1)
                        this._DN6 = 0
                        for index in range(50):
                            if len(save.RoyalMaps[round(50 * floor(this._GenINFO[20] / 50) + index)]) > 2
                                and this._DN5 == save.RoyalMaps[round(50 * floor(this._GenINFO[20] / 50) + index)][10]:
                                this._DN6 = round(this._DN6 + 1)
                                if this._DN6 >= RoyalG("OutpostTypesAllowed", this._DN5, 0):
                                    save.RoyalMaps[round(50
                                      * floor(this._GenINFO[20] / 50)
                                      + index)][10] = 0
                                    save.RoyalMaps[round(50
                                      * floor(this._GenINFO[20] / 50)
                                      + index)][8] = -1
                                    save.RoyalMaps[round(50
                                      * floor(this._GenINFO[20] / 50)
                                      + index)][9] = -1
                        save.RoyalMaps[floor(this._GenINFO[20])][10] = this._DN5
                        save.RoyalMaps[floor(this._GenINFO[20])][8] = -1
                        save.RoyalMaps[floor(this._GenINFO[20])][9] = -1
                        this._customEvent_ChangeMapLines()
                        i = cache.DNSM
                        if cache.DNSM.RG_suppo is set:
                            deletei.RG_suppo
                    elif save.RoyalMaps[floor(this._GenINFO[20])][10] < round(RoyalG("OutpostTypesUnlocked", 0, 0) - 1)
                        and getMouseX() >= this._DummyNumber + 210:
                        this._DN5 = round(save.RoyalMaps[floor(this._GenINFO[20])][10]
                          - -1)
                        this._DN6 = 0
                        for index2 in range(50):
                            if len(save.RoyalMaps[round(50 * floor(this._GenINFO[20] / 50) + index2)]) > 2
                                and this._DN5 == save.RoyalMaps[round(50 * floor(this._GenINFO[20] / 50) + index2)][10]:
                                this._DN6 = round(this._DN6 + 1)
                                if this._DN6 >= RoyalG("OutpostTypesAllowed", this._DN5, 0):
                                    save.RoyalMaps[round(50
                                      * floor(this._GenINFO[20] / 50)
                                      + index2)][10] = 0
                                    save.RoyalMaps[round(50
                                      * floor(this._GenINFO[20] / 50)
                                      + index2)][8] = -1
                                    save.RoyalMaps[round(50
                                      * floor(this._GenINFO[20] / 50)
                                      + index2)][9] = -1
                        save.RoyalMaps[floor(this._GenINFO[20])][10] = this._DN5
                        save.RoyalMaps[floor(this._GenINFO[20])][8] = -1
                        save.RoyalMaps[floor(this._GenINFO[20])][9] = -1
                        this._customEvent_ChangeMapLines()
                        i = cache.DNSM
                        if cache.DNSM.RG_suppo is set:
                            deletei.RG_suppo
                if IsXYmouseWithinBounds(this._DummyNumber + 9, this._DummyNumber + 295, round(this._DummyNumber2 + (54 + 17 * RoyalG("MapOutpostBarUnlockedTot", 0, 0)) + 61), round(this._DummyNumber2 + (54 + 17 * RoyalG("MapOutpostBarUnlockedTot", 0, 0)) + 106)) == 1:
                    this._DummyRepeatIndex = floor((getMouseX()
                      - (this._DummyNumber + 9))
                      / 32)
                    if this._DummyRepeatIndex < RoyalG("OutpostUnitSlots", this._GenINFO[20], 0):
                        this._DN6 = str(save.RoyalMaps[floor(this._GenINFO[20])][11]).charAt(floor(this._DummyRepeatIndex))
                        if this._DN6 == round(RoyalG("UnitsUnlocked", 0, 0) + 1):
                            save.RoyalMaps[floor(this._GenINFO[20])][11] = round(save.RoyalMaps[floor(this._GenINFO[20])][11]
                              - round(RoyalG("UnitsUnlocked", 0, 0) - 1)
                              * pow(10, 8 - this._DummyRepeatIndex))
                        else:
                            save.RoyalMaps[floor(this._GenINFO[20])][11] = round(save.RoyalMaps[floor(this._GenINFO[20])][11]
                              + pow(10, 8 - this._DummyRepeatIndex))
                        t = cache.DNSM.TotUnitzAllMapz
                        n = str(this._GenINFO[20])
                        if n in t:
                            deletei[n]
                        save.RoyalG[3][4] = 1
                        for t in range(2):
                            if save.RoyalMaps[floor(this._GenINFO[20])][round(8 + t)] != -1:
                                if save.RoyalMaps[floor(this._GenINFO[20])][10] == 1:
                                    if floor(RoyalG("OutpostRange", this._GenINFO[20], 0)) + 8 < sqrt(pow(MapDetails_entry + 15 - (CustomLists.MapDetails[round(save.RoyalMaps[floor(this._GenINFO[20])][round(8 + t)] - 1000)][2][0] + 15), 2) + pow(MapDetails_entry2 + 13 - (CustomLists.MapDetails[round(save.RoyalMaps[floor(this._GenINFO[20])][round(8 + t)] - 1000)][2][1] + 13), 2)):
                                        save.RoyalMaps[floor(this._GenINFO[20])][round(8
                                          + t)] = -1
                                        this._customEvent_ChangeMapLines()
                                elif floor(RoyalG("OutpostRange", this._GenINFO[20], 0)) + 15 < sqrt(pow(MapDetails_entry + 15 - (CustomLists.RoyalResources[floor(save.RoyalMaps[floor(this._GenINFO[20])][round(8 + t)])][0] + 28), 2) + pow(MapDetails_entry2 + 13 - (CustomLists.RoyalResources[floor(save.RoyalMaps[floor(this._GenINFO[20])][round(8 + t)])][1] + 26), 2)):
                                    save.RoyalMaps[floor(this._GenINFO[20])][round(8
                                      + t)] = -1
                                    this._customEvent_ChangeMapLines()
                for t in range(3):
                    if IsXYmouseWithinBounds(this._DummyNumber + 346, this._DummyNumber + 412, round(this._DummyNumber2 + (54 + 17 * RoyalG("MapOutpostBarUnlockedTot", 0, 0)) + 21 + 96 * t), round(this._DummyNumber2 + (54 + 17 * RoyalG("MapOutpostBarUnlockedTot", 0, 0)) + 89 + 96 * t)) == 1
                        and (t != 2 or RoyalG("GEDunlocked", 0, 0) != 0)
                        and RoyalG("OutpostPTSleft", this._GenINFO[20], 0) >= RoyalG("OutpostCost", this._GenINFO[20], t):
                        save.RoyalMaps[floor(this._GenINFO[20])][t] = round(save.RoyalMaps[floor(this._GenINFO[20])][t]
                          + 1)
                        i = cache.DNSM.TotKngdSt
                        n = "1"
                        if cache.DNSM.TotKngdSt[n] is set:
                            deletei[n]
                        if t == 0
                            and str(save.RoyalMaps[floor(this._GenINFO[20])][11]).indexOf("1") < 7
                            and str(save.RoyalMaps[floor(this._GenINFO[20])][11]).indexOf("1") > 0:
                            save.RoyalMaps[floor(this._GenINFO[20])][11] = round(save.RoyalMaps[floor(this._GenINFO[20])][11]
                              + pow(10, 8 - round(str(save.RoyalMaps[floor(this._GenINFO[20])][11]).indexOf("1"))))
                            t = cache.DNSM.TotUnitzAllMapz
                            n = str(this._GenINFO[20])
                            if cache.DNSM.TotUnitzAllMapz[n] is set:
                                deletet[n]
                        if save.RoyalG[3][3] == 3:
                            save.RoyalG[3][3] = 4
                this._DN3 = 1
        if this._GenINFO[83] >= 0 and this._GenINFO[81] == 0:
            if save.RoyalMaps[floor(this._GenINFO[83])][10] == 0
                or save.RoyalMaps[floor(this._GenINFO[83])][10] == 2:
                this._DummyRepeatIndex = 30
                this._DummyRepeatIndex2 = -1
                for index3 in range(20):
                    if CustomLists.RoyalResources[round(index3 + 20 * this._GenINFO[19])][3] != -1:
                        this._DummyList = []
                        this._DummyList.push(CustomLists.RoyalResources[round(index3
                          + 20 * this._GenINFO[19])][0]
                          + 28)
                        this._DummyList.push(CustomLists.RoyalResources[round(index3
                          + 20 * this._GenINFO[19])][1]
                          + 26)
                        this._DummyList.push(DistanceEqn(this._DummyList[0], this._DummyList[1]
                          + 4, getMouseX(), getMouseY()))
                        if this._DummyList[2] < this._DummyRepeatIndex:
                            this._DummyRepeatIndex = this._DummyList[2]
                            if this._DummyList[1] < 800:
                                this._DummyRepeatIndex2 = round(index3
                                  + 20 * this._GenINFO[19])
                    if index3 == 19
                        and this._DummyRepeatIndex < 30
                        and floor(RoyalG("OutpostRange", this._GenINFO[83], 0)) + 15 >= sqrt(pow(CustomLists.MapDetails[floor(this._GenINFO[83])][2][0] + 15 - (CustomLists.RoyalResources[floor(this._DummyRepeatIndex2)][0] + 28), 2) + pow(CustomLists.MapDetails[floor(this._GenINFO[83])][2][1] + 13 - (CustomLists.RoyalResources[floor(this._DummyRepeatIndex2)][1] + 26), 2)):
                        if save.RoyalMaps[floor(this._GenINFO[83])][8] == -1
                            or RoyalG("CanWeDoubleConnect", 0, 0) == 0:
                            save.RoyalMaps[floor(this._GenINFO[83])][8] = this._DummyRepeatIndex2
                        elif RoyalG("CanWeDoubleConnect", 0, 0) == 1:
                            save.RoyalMaps[floor(this._GenINFO[83])][9] = this._DummyRepeatIndex2
            elif save.RoyalMaps[floor(this._GenINFO[83])][10] == 1:
                this._DummyRepeatIndex = 50
                this._DummyRepeatIndex2 = -1
                for index4 in range(len(this._MapsUnlocked)):
                    this._DummyList = []
                    this._DummyList.push(CustomLists.MapDetails[floor(this._MapsUnlocked[index4])][2][0]
                      + 15)
                    this._DummyList.push(CustomLists.MapDetails[floor(this._MapsUnlocked[index4])][2][1])
                    this._DummyList.push(DistanceEqn(this._DummyList[0], this._DummyList[1]
                      + 4, getMouseX(), getMouseY()))
                    if this._DummyList[2] < this._DummyRepeatIndex:
                        this._DummyRepeatIndex = this._DummyList[2]
                        if this._DummyList[1] < 800:
                            this._DummyRepeatIndex2 = this._MapsUnlocked[index4]
                    if index4 == round(len(this._MapsUnlocked) - 1)
                        and this._DummyRepeatIndex < 30
                        and len(save.RoyalMaps[floor(this._DummyRepeatIndex2)]) >= 2
                        and floor(RoyalG("OutpostRange", this._GenINFO[83], 0)) + 8 >= sqrt(pow(CustomLists.MapDetails[floor(this._GenINFO[83])][2][0] + 15 - (CustomLists.MapDetails[floor(this._DummyRepeatIndex2)][2][0] + 15), 2) + pow(CustomLists.MapDetails[floor(this._GenINFO[83])][2][1] + 13 - (CustomLists.MapDetails[floor(this._DummyRepeatIndex2)][2][1] + 13), 2)):
                        if save.RoyalMaps[floor(this._GenINFO[83])][8] == -1
                            or RoyalG("CanWeDoubleConnect", 0, 0) == 0:
                            save.RoyalMaps[floor(this._GenINFO[83])][8] = round(1000
                              + this._DummyRepeatIndex2)
                        elif RoyalG("CanWeDoubleConnect", 0, 0) == 1:
                            save.RoyalMaps[floor(this._GenINFO[83])][9] = round(1000
                              + this._DummyRepeatIndex2)
                i = cache.DNSM
                if cache.DNSM.RG_suppo is set:
                    deletei.RG_suppo
            this._customEvent_ChangeMapLines()
            this._DN3 = 1
        if this._GenINFO[84] >= 0 and this._GenINFO[81] == 2:
            this._DummyRepeatIndex = 50
            this._DummyRepeatIndex2 = -1
            for index5 in range(len(this._MapsUnlocked)):
                this._DummyList = []
                this._DummyList.push(CustomLists.MapDetails[floor(this._MapsUnlocked[index5])][2][0]
                  + 15)
                this._DummyList.push(CustomLists.MapDetails[floor(this._MapsUnlocked[index5])][2][1])
                this._DummyList.push(DistanceEqn(this._DummyList[0], this._DummyList[1]
                  + 4, getMouseX(), getMouseY()))
                if this._DummyList[2] < this._DummyRepeatIndex:
                    this._DummyRepeatIndex = this._DummyList[2]
                    if this._DummyList[1] < 800:
                        this._DummyRepeatIndex2 = this._MapsUnlocked[index5]
                if index5 == round(len(this._MapsUnlocked) - 1)
                    and this._DummyRepeatIndex < 40
                    and RoyalG("HasOutpost", this._DummyRepeatIndex2, 0) == 1
                    and (len(save.RoyalMaps[floor(this._DummyRepeatIndex2)]) >= 2 or save.RoyalG[round(6 + 2 * this._GenINFO[19])][floor(this._GenINFO[84])] == 4):
                    save.RoyalG[round(7 + 2
                      * this._GenINFO[19])][floor(this._GenINFO[84])] = this._DummyRepeatIndex2
            this._DN3 = 1
        this._GenINFO[83] = -1
        this._GenINFO[84] = -1
    if this._DN3 == 0:
        this._DummyNumber2 = 0
        this._DummyRepeatIndex = 50
        this._DummyRepeatIndex2 = -1
        n = len(this._MapsUnlocked)
        for t in range(n):
            this._DummyList = []
            this._DummyList.push(CustomLists.MapDetails[floor(this._MapsUnlocked[t])][2][0]
              + 15)
            this._DummyList.push(CustomLists.MapDetails[floor(this._MapsUnlocked[t])][2][1])
            this._DummyList.push(DistanceEqn(this._DummyList[0], this._DummyList[1]
              + 4, getMouseX(), getMouseY()))
            if this._DummyList[2] < this._DummyRepeatIndex:
                this._DummyRepeatIndex = this._DummyList[2]
                if this._DummyList[1] < 800:
                    this._DummyRepeatIndex2 = this._MapsUnlocked[t]
            if t == round(len(this._MapsUnlocked) - 1) and this._DummyRepeatIndex < 30:
                if this._GenINFO[20] == this._DummyRepeatIndex2:
                    if this._GenINFO[81] == 1:
                        this._GenINFO[20] = 50 * floor(this._GenINFO[20] / 50)
                    else:
                        this._DummyNumber2 = 1
                this._GenINFO[20] = this._DummyRepeatIndex2
        if getMouseX() < 75 and this._GenINFO[58] > 1:
            n = floor(this._GenINFO[58])
            for index6 in range(n):
                if getMouseY() > 39 + 32 * index6
                    and getMouseY() < 39 + 32 * (index6 + 1):
                    if this._GenINFO[19] == round(this._GenINFO[58] - (index6 + 1)):
                        this._DummyNumber2 = 1
                    this._GenINFO[19] = round(this._GenINFO[58] - (index6 + 1))
                    this._GenINFO[61] = this._GenINFO[19]
                    for index7 in range(7):
                        if this._UIinventoryOn4[index7 + 10] == 1:
                            removeImage(this._UIinventory4[index7 + 10])
                            this._UIinventoryOn4[index7 + 10] = 0
                        if this._UIinventoryOn4[23] == 1:
                            removeImage(this._UIinventory4[23])
                            this._UIinventoryOn4[23] = 0
                    for n in range(len(this._UIinventory4[38])):
                        if this._UIinventoryOn4[38][n] == 1:
                            removeImage(this._UIinventory4[38][n])
                            this._UIinventoryOn4[38][n] = 0
                    this._UIinventory4[10] = addImgInst("UImap"
                      + floor(1 + this._GenINFO[19])
                      + ".png")
                    this._UIinventory4[23] = addImgInst("Crystalpointer"
                      + floor(1 + this._GenINFO[19])
                      + ".png")
                    if this._UIinventoryOn4[41] == 1:
                        removeImage(this._UIinventory4[41])
                        this._UIinventoryOn4[41] = 0
                    for n in range(len(this._UIinventory4[42])):
                        if this._UIinventoryOn4[42][n] == 1:
                            removeImage(this._UIinventory4[42][n])
                            this._UIinventoryOn4[42][n] = 0
                    this._DN3 = 45
                    for n in range(len(this._UIinventory4[floor(this._DN3)])):
                        if this._UIinventoryOn4[floor(this._DN3)][n] == 1:
                            clearFiltersForImage(this._UIinventory4[floor(this._DN3)][n])
                            removeImage(this._UIinventory4[floor(this._DN3)][n])
                            this._UIinventoryOn4[floor(this._DN3)][n] = 0
                    this._DN3 = 46
                    for n in range(len(this._UIinventory4[floor(this._DN3)])):
                        if this._UIinventoryOn4[floor(this._DN3)][n] == 1:
                            clearFiltersForImage(this._UIinventory4[floor(this._DN3)][n])
                            removeImage(this._UIinventory4[floor(this._DN3)][n])
                            this._UIinventoryOn4[floor(this._DN3)][n] = 0
                    this._DN3 = 47
                    for n in range(len(this._UIinventory4[floor(this._DN3)])):
                        if this._UIinventoryOn4[floor(this._DN3)][n] == 1:
                            clearFiltersForImage(this._UIinventory4[floor(this._DN3)][n])
                            removeImage(this._UIinventory4[floor(this._DN3)][n])
                            this._UIinventoryOn4[floor(this._DN3)][n] = 0
                    break
        if (this._DummyNumber2 == 1 or getMouseX() > 277 and getMouseX() < 355 and getMouseY() > 407 and getMouseY() < 446)
            and this._GenINFO[20] != save.CurrentMap
            and this._GenINFO[20] >= 0
            and (save.CurrenciesOwned.WorldTeleports > 0 or Companions(30 = Mr Pig) == 1 or save.CurrentMap % 50 == 0 and this._GenINFO[20] % 50 == 0 and save.OptionsListAccount[95] == 1 or this._GenINFO[20] in this._GenINFO[59] and this._GenINFO[20] != -1)
            and isTransitioning() != 1
            and not (save.QuestComplete.Gobo5 != 1 and this._GenINFO[20] > 150 or save.QuestComplete.Lafu_Shi6 != 1 and this._GenINFO[20] > 250):
            if "Quest105" in save.InventoryOrder:
                save.MenuType = 0
                for index8 in range(len(save.InventoryOrder)): # walks save.ItemQuantity[0..len(save.InventoryOrder) - 1]
                    if "Quest105" == save.InventoryOrder[index8]:
                        save.InventoryOrder[index8] = "Blank"
                        save.ItemQuantity[index8] = 0
                        cache.DNSM.RelqPoz = 0
                runLater(50, this.actor) given e:
                    save.DummyText = "etcPixelDropLol"
                    save.dummyDamageDealt = 0
                    save.dummyDisplayPopup = "reliquarium_exploded"
                    save.DummyText2 = "lastlonger$"
                    save.dummyDisplayEXPTYPE = "Null"
                    createRecycledActor(
                        getActorType(34), 8, 457, 2
                    )
                    save.dummyDisplayEXPTYPE = "Null"
                    save.DummyText2 = str(DealDmgToPlayer(999999999, "none", "none"))
                    save.PlayerHP = 0
            else:
                save.NONdummies[31] = save.TimeAway.GlobalTime - 200
                save.BlockMovement = 1
                t = GameModel.get().scenes
                e = t[getIDForScene(str(CustomLists.MapName[floor(this._GenINFO[20])]))].getID()
                i = 0
                n = 0
                t = 0
                if null == n:
                    n = 0
                if null == t:
                    t = 0
                i = 0
                n = 0
                t = 0
                if null == n:
                    n = 0
                if null == t:
                    t = 0
                switchScene(
                    e,
                    createFadeOut(0.3, t << 16 | n << 8 | i),
                    createFadeIn(0.3, t << 16 | n << 8 | i)
                )
                if not (this._GenINFO[20] in this._GenINFO[59]
                    or Companions(30 = Mr Pig) == 1
                    or Companions(30 = Mr Pig) == 1.5
                    or save.CurrentMap % 50 == 0
                    and this._GenINFO[20] % 50 == 0
                    and save.OptionsListAccount[95] == 1):
                    t = save.CurrenciesOwned
                    t.WorldTeleports = round(save.CurrenciesOwned.WorldTeleports - 1)
                if save.QuestComplete.Scripticus4 == 0:
                    save.QuestStatus.Scripticus4[2] = 1
                save.NONdummies[66] = 0
                save.MenuType = 0
        if RoyalG("KingdomEnabled", 0, 0) == 1:
            if RoyalG("MapButtonsUnlock", 0, 0) == 1
                and IsXYmouseWithinBounds(438, 546, 0, 32) == 1:
                this._GenINFO[20] = round(50 * this._GenINFO[19])
                this._GenINFO[81] = if this._GenINFO[81] == 0 then -1 else 0
            if RoyalG("MapButtonsUnlock", 1, 0) == 1
                and IsXYmouseWithinBounds(550, 658, 0, 32) == 1:
                this._GenINFO[20] = round(50 * this._GenINFO[19])
                this._GenINFO[81] = if this._GenINFO[81] == 1 then -1 else 1
            if RoyalG("MapButtonsUnlock", 2, 0) == 1
                and IsXYmouseWithinBounds(662, 770, 0, 32) == 1:
                this._GenINFO[20] = round(50 * this._GenINFO[19])
                this._GenINFO[81] = if this._GenINFO[81] == 2 then -1 else 2
```

**Uses:** `ActionBlock`, `Companions`, `DealDmgToPlayer`, `DistanceEqn`, `IsXYmouseWithinBounds`, `RoyalG`, `_customEvent_ChangeMapLines`, `addImgInst`, `charAt`, `getID`, `indexOf`, `push`  
**Reads:** `BlockMovement`, `CurrenciesOwned`, `CurrentMap`, `CustomLists`, `DNSM`, `DummyText`, `DummyText2`, `InventoryOrder`, `ItemQuantity`, `MenuType`, `NONdummies`, `OptionsListAccount`, `PlayerHP`, `QuestComplete`, `QuestStatus`, `RoyalG`, `RoyalMaps`, `TimeAway`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  

### init

**Tables:** `AdvancedOptions`, `CharFamInfo`, `CharFamInfo[*][2]`, `ClassFamilyBonusDISPorder`, `ClassFamilyBonusDISPorder[*]`, `ColosseumInfo`, `ColosseumInfo[*][0]`, `ColosseumInfo[*][2]`, `ColosseumInfo[*][4]`, `ColosseumInfo[*][5]`, `OptionsTogglesData[*][0]`, `OptionsTogglesData[*][1]`

```python
this._customEvent_AnitAliasing()
if save.OptionsListAccount[13] == 1 and save.Lv0[0] > 10:
    save.OptionsList[21] = 1
else:
    runLater(100, this.actor):
        save.OptionsList[21] = 0
this._NPCimgMap = new StringMap()
this._NPCimginst = []
this._NPCimgHeight = new StringMap()
this._NPCimgWidth = new StringMap()
this.actor.anchorToScreen()
this._Ydraw = 0
this._DeleteAcc = 0
save.PixelHelperActor[3] = this.actor
createRecycledActor(
    getActorType(229), 0, 0, 0
)
this._GenINFO = []
this._GenINFO.push(0)
this._GenINFO.push(139)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(1)
if "a2" in save.CauldronBubbles[save.GetPlayersUsernames.indexOf(save.UserInfo[0])]
    or Companions(4 = Sheepie) == 1:
    this._GenINFO[6] += 1
if save.GemItemsPurchased[103] == 1:
    this._GenINFO[6] += 1
if len(save.AnvilPAselect) < this._GenINFO[6]:
    save.AnvilPAselect.push(-1)
for s in range(floor(len(save.AnvilPAselect) - this._GenINFO[6])):
    save.AnvilPAselect.splice(
        len(save.AnvilPAselect) - 1, 1
    )
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(134)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push("nuuut")
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push("temp")
this._GenINFO.push(floor(save.CurrentMap / 50))
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._DummyList = []
for s in range(12):
    if save.OptionsList[floor(CustomLists.OptionsTogglesData[s][0])] == CustomLists.OptionsTogglesData[s][1]:
        this._DummyList.push(0)
    else:
        this._DummyList.push(1)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(12)
this._DummyList = []
for s in range(floor(this._GenINFO[23])):
    this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(1)
this._GenINFO.push(6.9)
this._GenINFO.push(0)
this._GenINFO.push(0)
for s in range(len(CustomLists.ColosseumInfo)):
    if not (save.CurrentMap != CustomLists.ColosseumInfo[s][0]
        and save.CurrentMap != CustomLists.ColosseumInfo[s][2]):
        this._GenINFO.push(s + 1)
if len(this._GenINFO) != 30:
    this._GenINFO.push(0)
this._GenINFO.push(1)
this._GenINFO.push(0)
this._ColosseumScoreDisp = 0
this._GenINFO.push(0)
this._GenINFO.push(1)
this._GenINFO.push(0)
if save.CurrentMap == 215:
    this._GenINFO.push(150)
elif save.CurrentMap == 265:
    this._GenINFO.push(180)
else:
    this._GenINFO.push(300)
this._GenINFO.push(1)
this._GenINFO.push(1)
this._GenINFO.push(-0.5)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(1)
this._GenINFO.push(1)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[48].push(CustomLists.ColosseumInfo[round(max(this._GenINFO[29], 1)
  - 1)][4])
this._GenINFO[48].push(CustomLists.ColosseumInfo[round(max(this._GenINFO[29], 1)
  - 1)][5])
this._GenINFO.push(this._GenINFO[29])
for s in range(len(CustomLists.ColosseumInfo)):
    if save.CurrentMap == CustomLists.ColosseumInfo[s][0]:
        this._GenINFO[29] = 0
this._GenINFO.push(134)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(163)
this._GenINFO.push(save.OptionsListAccount[3])
this._GenINFO.push(save.NONdummies[0])
this._GenINFO.push(-1)
this._GenINFO.push(1)
if Windwalker("CompassTempest", 0, 0) == 1
    or ArcaneType("TesseractArcanist", 0, 0) == 1:
    if Windwalker("CanWeEnterPortal", 0, 0) == 1:
        this._GenINFO[58] = 2
    if Windwalker("CanWeEnterPortal", 50, 0) == 1:
        this._GenINFO[58] = 3
    if Windwalker("CanWeEnterPortal", 100, 0) == 1:
        this._GenINFO[58] = 4
    if Windwalker("CanWeEnterPortal", 150, 0) == 1:
        this._GenINFO[58] = 5
    if Windwalker("CanWeEnterPortal", 200, 0) == 1:
        this._GenINFO[58] = 6
else:
    if save.KillsLeft2Advance[0][0] <= 0:
        this._GenINFO[58] = 2
    if save.KillsLeft2Advance[50][0] <= 0:
        this._GenINFO[58] = 3
    if save.KillsLeft2Advance[100][0] <= 0:
        this._GenINFO[58] = 4
    if save.KillsLeft2Advance[150][0] <= 0:
        this._GenINFO[58] = 5
    if save.KillsLeft2Advance[200][0] <= 0:
        this._GenINFO[58] = 6
    if save.KillsLeft2Advance[250][0] <= 0:
        this._GenINFO[58] = 7
this._GenINFO.push([])
if AchieveStatus(41 = Nice Fur Suit) == 1:
    this._GenINFO[59].push(27)
if AchieveStatus(45 = Million Null 'n Void) == 1:
    this._GenINFO[59].push(11)
if AchieveStatus(114 = Your Skin My Skin) == 1:
    this._GenINFO[59].push(65)
if Holes("B_UPG", 2, 1) >= 1:
    this._GenINFO[59].push(216)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(25)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(25)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
if save.QuestComplete.Rift_Ripper1 == 1:
    this._GenINFO[70] = 1
this._GenINFO.push("Nothing")
this._GenINFO.push("Nothing")
this._GenINFO.push("Nothing")
this._GenINFO.push("Nothing")
this._GenINFO.push(0)
this._GenINFO.push(0.5)
this._GenINFO.push(0.7)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._UIinventory4 = []
this._UIinventoryOn4 = []
this._UIinventory4.push(addImgInst("UIanvilBodyCraft2.png"))
this._UIinventoryOn4.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("UIanvilLock.png"))
this._DummyList.push(addImgInst("UIanvilLock.png"))
this._DummyList.push(addImgInst("UIanvilLock.png"))
this._UIinventory4.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn4.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("UIanvilProduce.png"))
this._DummyList.push(addImgInst("UIanvilProduce.png"))
this._DummyList.push(addImgInst("UIanvilProduce.png"))
this._UIinventory4.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn4.push(this._DummyList)
this._UIinventory4.push(addImgInst("UIAnvilScrollCircle3.png"))
this._UIinventoryOn4.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._UIinventory4.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn4.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("UIabar.png"))
this._DummyList.push(addImgInst("UIabar.png"))
this._DummyList.push(addImgInst("UIabar.png"))
this._UIinventory4.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn4.push(this._DummyList)
this._UIinventory4.push(addImgInst("UIabot" + round(this._GenINFO[8] + 1) + ".png"))
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("Blank.png"))
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("UIAnvilScrollCircle3.png"))
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("UIqsel.png"))
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("UImap" + floor(1 + save.CurrentMap / 50) + ".png"))
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("headBIG.png"))
this._UIinventoryOn4.push(0)
i = save.CharacterClass
save.DummyNumber2 = i
if save.DummyNumber2 > 1:
    if save.DummyNumber2 < 5:
        setFilterForImage(
            this._UIinventory4[11],
            createHueFilter(10)
        )
    elif save.DummyNumber2 < 6:
        setFilterForImage(
            this._UIinventory4[111],
            createHueFilter(136)
        )
    elif save.DummyNumber2 < 18:
        setFilterForImage(
            this._UIinventory4[11],
            createHueFilter(182)
        )
    elif save.DummyNumber2 < 30:
        setFilterForImage(
            this._UIinventory4[11],
            createHueFilter(300)
        )
    elif save.DummyNumber2 < 250:
        setFilterForImage(
            this._UIinventory4[11],
            createHueFilter(90)
        )
this._UIinventory4.push(addImgInst("headBIG.png"))
this._UIinventoryOn4.push(0)
runLater(50, this.actor) given t:
    if "Tutorial" not in getCurrentSceneName():
        if this._UIinventoryOn4[12] == 1:
            removeImage(this._UIinventory4[12])
            t = this._UIinventory4
            i = save.OtherPlayers
            t[12] = new BitmapWrapper(new Bitmap(getImageForActor(i[str(save.UserInfo[0])].ActorEvents_20._HelmetActor)))
            this._UIinventory4[12].set_scaleY(200 * Engine.SCALE / 100)
            this._UIinventory4[12].set_scaleX(200 * Engine.SCALE / 100)
            attachImageToActor(this._UIinventory4[12], this.actor, floor(this._DummyList[0]
              - 27), floor(this._DummyList[1]
              - 23), 1)
        else:
            t = this._UIinventory4
            i = save.OtherPlayers
            t[12] = new BitmapWrapper(new Bitmap(getImageForActor(i[str(save.UserInfo[0])].ActorEvents_20._HelmetActor)))
            this._UIinventory4[12].set_scaleY(200 * Engine.SCALE / 100)
            this._UIinventory4[12].set_scaleX(200 * Engine.SCALE / 100)
this._UIinventory4.push(addImgInst("UImapsel.png"))
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("UImapbg.png"))
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("UImapbg3.png"))
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("UImapbg2.png"))
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("UIoptions.png"))
this._UIinventoryOn4.push(0)
this._DummyList = []
for s in range(floor(this._GenINFO[23])):
    this._DummyList.push(addImgInst("UIoptionB.png"))
this._UIinventory4.push(this._DummyList)
this._DummyList = []
for s in range(floor(this._GenINFO[23])):
    this._DummyList.push(0)
this._UIinventoryOn4.push(this._DummyList)
this._DummyList = []
for s in range(floor(this._GenINFO[23])):
    this._DummyList.push(addImgInst("UIoptionC.png"))
this._UIinventory4.push(this._DummyList)
this._DummyList = []
for s in range(floor(this._GenINFO[23])):
    this._DummyList.push(0)
this._UIinventoryOn4.push(this._DummyList)
if Language() >= 0:
    this._UIinventory4.push(addImgInst("TalPopupSTAT"
      + save.Number2Letter[floor(Language())]
      + ".png"))
else:
    this._UIinventory4.push(addImgInst("TalPopupSTAT.png"))
this._UIinventoryOn4.push(0)
t = CustomMaps.NonAFKscreens
if str(save.CurrentMap) in CustomMaps.NonAFKscreens:
    this._UIinventory4.push(addImgInst("Blank.png"))
else:
    this._UIinventory4.push(addImgInst("SurvivTriangle.png"))
setOriginForImage(
    this._UIinventory4[21],
    this._UIinventory4[21].get_width() / Engine.SCALE / (2 * Engine.SCALE),
    this._UIinventory4[21].get_height() / Engine.SCALE / (2 * Engine.SCALE)
)
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("SurvivPopup.png"))
this._UIinventoryOn4.push(0)
runLater(100, this.actor) given t:
    if HourlyKillRate("SurvivabilityPCT") < 20 and this._UIinventoryOn4[21] == 0:
        attachImageToActor(
            this._UIinventory4[21],
            save.OriginPixelActor[1], 16, 16, 1
        )
        AdjustImgInst("width", this._UIinventory4[21], 97)
        this._UIinventoryOn4[21] = 1
    if this._GenINFO[25] == 1
        and this._UIinventoryOn4[21] == 1
        and this._UIinventory4[21].get_width() / Engine.SCALE < 43:
        GrowImgInstREAL(this._UIinventory4[21], 115, 115, 0.75, "none")
        runLater(900, this.actor):
            if this._UIinventoryOn4[21] == 1:
                GrowImgInstREAL(this._UIinventory4[21], 80, 80, 1.2, "none")
this._UIinventory4.push(addImgInst("Crystalpointer"
  + floor(1 + save.CurrentMap / 50)
  + ".png"))
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("ColBase.png"))
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("ColName" + max(this._GenINFO[49], 1) + ".png"))
this._UIinventoryOn4.push(0)
this._DummyList = []
this._UIinventory4.push(addImgInst("Blank.png"))
this._UIinventoryOn4.push(0)
this._DummyList = []
this._UIinventory4.push(addImgInst("MultiBarB" + this._GenINFO[36] + ".png"))
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("MultiBarA" + this._GenINFO[36] + ".png"))
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("MultiBarC" + this._GenINFO[36] + ".png"))
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("MultiButtonA.png"))
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("MultiButtonB.png"))
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("MultiButtonC.png"))
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("ColEntrybase.png"))
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("Benter.png"))
this._UIinventoryOn4.push(0)
this._UIinventory4.push(addImgInst("UIAnvilScrollCircle3.png"))
this._UIinventoryOn4.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList3 = []
for s in range(len(CustomLists.ClassFamilyBonusDISPorder)):
    this._DummyList.push(addImgInst("ClassIconsQmark.png"))
    this._DummyList2.push(0)
this._UIinventory4.push(this._DummyList)
this._UIinventoryOn4.push(this._DummyList2)
runLater(200, this.actor) given t:
    if save.MenuType != 3 or this._UIinventoryOn4[35] != 1:
        for index in range(len(CustomLists.ClassFamilyBonusDISPorder)):
            if null != cache.DNSM.FamBonusQTYs[str(2 * CustomLists.ClassFamilyBonusDISPorder[index])]:
                this._UIinventory4[36][index] = addImgInst("ClassIcons"
                  + round(CustomLists.ClassFamilyBonusDISPorder[index])
                  + ".png")
this._UIinventory4.push(addImgInst("PlayBon.png"))
this._UIinventoryOn4.push(0)
this._DummyList = []
this._DummyList2 = []
for s in range(7):
    if this._GenINFO[58] > s:
        this._DummyList.push(addImgInst("Wb" + (s + 1) + ".png"))
    else:
        this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory4.push(this._DummyList)
this._UIinventoryOn4.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for s in range(len(CustomLists.CharFamInfo)):
    if CustomLists.CharFamInfo[s][2] != 1:
        CustomLists
    this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory4.push(this._DummyList)
this._UIinventoryOn4.push(this._DummyList2)
runLater(200, this.actor) given t:
    if save.MenuType != 3 or this._UIinventoryOn4[35] != 1:
        for index2 in range(len(CustomLists.CharFamInfo)):
            if index2 == 0
                or CustomLists.CharFamInfo[index2][2] == 1
                or CustomLists.CharFamInfo[index2][2] == 2
                or null != cache.DNSM.FamBonusQTYs[str(2 * (index2 + 1))]
                and CustomLists.CharFamInfo[index2][2] == 3:
                this._UIinventory4[39][index2] = addImgInst("CharFam" + index2 + ".png")
            if index2 != 0 and null == cache.DNSM.FamBonusQTYs[str(2 * (index2 + 1))]:
                setFilterForImage(
                    this._UIinventory4[39][index2],
                    createBrightnessFilter(-100)
                )
                this._UIinventory4[39][index2].set_alpha(0.6)
this._DummyList = []
this._DummyList2 = []
t = 0
while t < 10:
    s = t
    t += 1
    if s == 0:
        this._DummyList.push(addImgInst("UIafktop.png"))
    elif s < 9:
        this._DummyList.push(addImgInst("UIafkmid.png"))
    else:
        this._DummyList.push(addImgInst("UIafkbot.png"))
    this._DummyList2.push(0)
this._UIinventory4.push(this._DummyList)
this._UIinventoryOn4.push(this._DummyList2)
this._UIinventory4.push(addImgInst("UIMap4b.png"))
this._UIinventoryOn4.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._UIinventory4.push(this._DummyList)
this._UIinventoryOn4.push(this._DummyList2)
this._UIinventory4.push(addImgInst("Blank.png"))
this._UIinventoryOn4.push(0)
this._DummyList = []
this._DummyList2 = []
for s in range(len(CustomLists.AdvancedOptions)):
    this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory4.push(this._DummyList)
this._UIinventoryOn4.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._UIinventory4.push(this._DummyList)
this._UIinventoryOn4.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._UIinventory4.push(this._DummyList)
this._UIinventoryOn4.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._UIinventory4.push(this._DummyList)
this._UIinventoryOn4.push(this._DummyList2)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_AnvilTab)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_ClickQuickCraft)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_AnvilProdCFShold)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_AnvilProduce)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_ShopRestock)
)
runPeriodically(
    1000,
    v(this, this._event_1sec), this.actor
)
runPeriodically(
    100,
    v(this, this._event_01sec), this.actor
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_ScrollCircle)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_CodexStuffs)
)
runPeriodically(
    1000,
    v(this, this._event_AutoCastAttacks), this.actor
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_Hints)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_FamilyBonuses)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_map)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_OPTIONS)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_Options)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_Mapoptions)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_TalentPopups)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_ColosseumDoor)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Colosseum)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_ColosseumDoor2)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Map)
)
```

**Uses:** `AchieveStatus`, `AdjustImgInst`, `ArcaneType`, `Companions`, `GrowImgInstREAL`, `Holes`, `HourlyKillRate`, `Language`, `Windwalker`, `_customEvent_AnitAliasing`, `addImgInst`, `addListener`, `anchorToScreen`, `get_height`, `get_width`, `indexOf`, `push`, `set_alpha`, `set_scaleX`, `set_scaleY`, `splice`, `v`  
**Reads:** `AnvilPAselect`, `CauldronBubbles`, `CharacterClass`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyNumber2`, `GemItemsPurchased`, `GetPlayersUsernames`, `KillsLeft2Advance`, `Lv0`, `MenuType`, `NONdummies`, `Number2Letter`, `OptionsList`, `OptionsListAccount`, `OriginPixelActor`, `OtherPlayers`, `PixelHelperActor`, `QuestComplete`, `UserInfo`  
