# ActorEvents_312

19 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_GuildStuff](#_customevent_guildstuff)
- [_customEvent_TaskStuff](#_customevent_taskstuff)
- [_customEvent_cardStuff](#_customevent_cardstuff)
- [_customEvent_scroll7](#_customevent_scroll7)
- [_event_](#_event_)
- [_event_2](#_event_2)
- [_event_3](#_event_3)
- [_event_4](#_event_4)
- [_event_5](#_event_5)
- [_event_8](#_event_8)
- [_event_CARDS](#_event_cards)
- [_event_EveryNsecs2](#_event_everynsecs2)
- [_event_GUILDS](#_event_guilds)
- [_event_Release](#_event_release)
- [_event_StatueNewAnvilmark](#_event_statuenewanvilmark)
- [_event_StorgInfoTALENT](#_event_storginfotalent)
- [_event_TASKS](#_event_tasks)
- [_event_resetTalPresets](#_event_resettalpresets)
- [init](#init)

---

### _customEvent_GuildStuff

**Tables:** `GuildBonuses[*]`, `GuildBonuses[*][10]`, `GuildBonuses[*][11]`, `GuildBonuses[*][7]`, `GuildBonuses[*][8]`, `GuildBonuses[*][9]`, `GuildIcons[*][1]`

```python
if "a" in this._TriggerTEXT:
    if this._UIinventoryOn7[54][0] == 1:
        removeImage(this._UIinventory7[54][0])
        this._UIinventoryOn7[54][0] = 0
    if this._UIinventoryOn7[54][1] == 1:
        removeImage(this._UIinventory7[54][1])
        this._UIinventoryOn7[54][1] = 0
    if this._UIinventoryOn7[54][2] == 1:
        removeImage(this._UIinventory7[54][2])
        this._UIinventoryOn7[54][2] = 0
    if this._UIinventoryOn7[54][3] == 1:
        removeImage(this._UIinventory7[54][3])
        this._UIinventoryOn7[54][3] = 0
    if this._UIinventoryOn7[54][4] == 1:
        removeImage(this._UIinventory7[54][4])
        this._UIinventoryOn7[54][4] = 0
    if this._UIinventoryOn7[54][5] == 1:
        removeImage(this._UIinventory7[54][5])
        this._UIinventoryOn7[54][5] = 0
    if this._UIinventoryOn7[54][6] == 1:
        removeImage(this._UIinventory7[54][6])
        this._UIinventoryOn7[54][6] = 0
    for index in range(7):
        if index + this._GenINFO[62] < len(this._GenINFO[55]):
            this._UIinventory7[54][index] = addImgInst("ClassIcons"
              + max(0, min(40, this._GenINFO[55][floor(this._GenINFO[65][floor(min(index + this._GenINFO[62], len(this._GenINFO[65]) - 1))])][2]))
              + ".png")
            this._DummyNumber = 0.3 + (this._GenINFO[69] - 223)
              / (219 / max(len(this._GenINFO[55]) - 7, 1))
            attachImageToActor(this._UIinventory7[54][index], this.actor, 572, floor(min(422, max(218, floor(232 + 34 * index - 34 * (this._DummyNumber - floor(this._DummyNumber + 0.0001)))))), 1)
            this._UIinventoryOn7[54][index] = 1
if "b" in this._TriggerTEXT:
    if this._UIinventoryOn7[53][0] == 1:
        removeImage(this._UIinventory7[53][0])
        this._UIinventoryOn7[53][0] = 0
    if this._UIinventoryOn7[53][1] == 1:
        removeImage(this._UIinventory7[53][1])
        this._UIinventoryOn7[53][1] = 0
    if "b1" in this._TriggerTEXT:
        this._DummyText = "Gbutton1.png"
        this._DummyText2 = "Gbutton8.png"
    elif "b2" in this._TriggerTEXT:
        this._DummyText = "Gbutton1.png"
        this._DummyText2 = "Gbutton5.png"
    elif "b3" in this._TriggerTEXT:
        this._DummyText = "Gbutton4.png"
        if this._GenINFO[55][floor(this._GenINFO[66])][6] == 5:
            this._DummyText2 = "Gbutton3.png"
        else:
            this._DummyText2 = "Gbutton9.png"
    elif "b4" in this._TriggerTEXT:
        this._DummyText2 = "Blank.png"
        this._DummyText = "Blank.png"
    elif "b5" in this._TriggerTEXT:
        this._DummyText = "Gbutton7.png"
        this._DummyText2 = "Gbutton6.png"
    elif "b6" in this._TriggerTEXT:
        this._DummyText = "Gbutton1.png"
        this._DummyText2 = "Gbutton9.png"
    this._UIinventory7[53][0] = addImgInst(this._DummyText)
    this._UIinventory7[53][1] = addImgInst(this._DummyText2)
    attachImageToActor(this._UIinventory7[53][0], this.actor, 827, 129, 1)
    this._UIinventoryOn7[53][0] = 1
    attachImageToActor(this._UIinventory7[53][1], this.actor, 888, 129, 1)
    this._UIinventoryOn7[53][1] = 1
    if "b3" in this._TriggerTEXT and this._GenINFO[66] != -1:
        this._DummyNumber = this._GenINFO[55][floor(this._GenINFO[66])][6]
        if not ((this._GenINFO[75] == 0 or this._GenINFO[75] + 1 < this._DummyNumber)
            and this._GenINFO[66] != -1
            and this._GenINFO[75] <= 1
            and save.UserInfo[0] != this._GenINFO[55][floor(this._GenINFO[66])][0]):
            setFilterForImage(
                this._UIinventory7[53][0],
                createBrightnessFilter(-40)
            )
        if this._GenINFO[75] >= this._DummyNumber:
            setFilterForImage(
                this._UIinventory7[53][1],
                createBrightnessFilter(-40)
            )
elif "c" in this._TriggerTEXT:
    this._GenINFO[73] = this._TriggerTEXT.charAt(round(this._TriggerTEXT.indexOf("c")
      + 1))
    this._DummyList = []
    for index2 in range(len(this._GenINFO[65])):
        this._DummyRepeatIndex = index2
        this._DummyList2 = this._GenINFO[55][floor(this._GenINFO[65][floor(this._DummyRepeatIndex)])]
        if this._DummyRepeatIndex == 0:
            this._DummyList.push(this._GenINFO[65][floor(this._DummyRepeatIndex)])
        else:
            for index3 in range(round(len(this._DummyList))):
                this._DummyRepeatIndex2 = index3
                if GuildSorting(this._GenINFO[73]) != 1:
                    this._DummyList.splice(len(this._DummyList)
                      - index3, 0, this._GenINFO[65][floor(this._DummyRepeatIndex)])
                    break
                if round(len(this._DummyList) - index3) == 1:
                    this._DummyList.splice(0, 0, this._GenINFO[65][floor(this._DummyRepeatIndex)])
                    break
    this._GenINFO[65] = this._DummyList
    this._TriggerTEXT = "a"
    this._customEvent_GuildStuff()
if "d" in this._TriggerTEXT:
    if IsXYmouseWithinBounds(385, 951, 193, 466) == 1:
        this._GenINFO[69] = min(442, max(this._GenINFO[69]
          + (this._GenINFO[74] - save.NONdummies[0])
          * (219 / max(len(this._GenINFO[55]) - 7, 1)), 223))
        setYForImage(this._UIinventory7[55], round(this._GenINFO[69]))
        this._GenINFO[67] = floor(0.0001
          + (this._GenINFO[69] - 223)
          / 219 * max(34 * (len(this._GenINFO[55]) - 7), 0))
        this._DummyNumber = 0.3 + (this._GenINFO[69] - 223)
          / (219 / max(len(this._GenINFO[55]) - 7, 1))
        this._GenINFO[62] = max(min(floor(this._DummyNumber
          + 0.0001), len(this._GenINFO[55])
          - 7), 0)
        if this._GenINFO[72] != this._GenINFO[62]:
            this._TriggerTEXT = "a"
            this._customEvent_GuildStuff()
            this._GenINFO[72] = this._GenINFO[62]
        for index4 in range(7):
            if this._UIinventoryOn7[54][index4] == 1:
                setYForImage(this._UIinventory7[54][index4], min(422, max(218, floor(232 + 34 * index4 - 34 * (this._DummyNumber - floor(this._DummyNumber + 0.0001))))))
    this._GenINFO[74] = save.NONdummies[0]
if "e" in this._TriggerTEXT:
    FirebaseStorage.kickGuild(str(this._GenINFO[55][floor(this._GenINFO[66])][7]))
    this._GenINFO[66] = -1
    this._TriggerTEXT = "b1"
    this._customEvent_GuildStuff()
if "f" in this._TriggerTEXT:
    for index5 in range(18):
        if this._UIinventoryOn7[57][index5] == 1:
            if this._GenINFO[59][index5] > 0:
                clearFiltersForImage(this._UIinventory7[57][index5])
            else:
                setFilterForImage(
                    this._UIinventory7[57][index5],
                    createBrightnessFilter(-60)
                )
        if this._UIinventoryOn7[61][index5] == 1:
            this._DummyNumber = this._UIinventory7[61][index5].get_x() / Engine.SCALE
            this._DummyNumber2 = this._UIinventory7[61][index5].get_y() / Engine.SCALE
            this._DummyList = CustomLists.GuildBonuses[index5]
            if this._GenINFO[59][floor(this._DummyList[8])] >= this._DummyList[9]:
                removeImage(this._UIinventory7[61][index5])
                this._UIinventory7[61][index5] = addImgInst("Blank.png")
                attachImageToActor(this._UIinventory7[61][index5], this.actor, floor(this._DummyNumber), floor(this._DummyNumber2), 1)
                setOrderForImage(
                    this._UIinventory7[61][index5],
                    getOrderForImage(this._UIinventoryOn7[57][17]) + 1
                )
        if this._UIinventoryOn7[58] == 1
            and this._GenINFO[64] >= 0
            and this._GenINFO[75] <= 1:
            if round(this._GenINFO[59][floor(this._GenINFO[64])]) < round(CustomLists.GuildBonuses[floor(this._GenINFO[64])][7])
                and FirebaseStorage.getGuildPoints() >= CustomLists.GuildBonuses[floor(this._GenINFO[64])][10] + this._GenINFO[59][floor(this._GenINFO[64])] * CustomLists.GuildBonuses[floor(this._GenINFO[64])][11]
                and this._GenINFO[59][floor(CustomLists.GuildBonuses[floor(this._GenINFO[64])][8])] >= CustomLists.GuildBonuses[floor(this._GenINFO[64])][9]:
                clearFiltersForImage(this._UIinventory7[58])
            else:
                setFilterForImage(
                    this._UIinventory7[58],
                    createBrightnessFilter(-60)
                )
if "g" in this._TriggerTEXT:
    if this._UIinventoryOn7[62][0] == 1:
        removeImage(this._UIinventory7[62][0])
    this._UIinventory7[62][0] = addImgInst("G2icon"
      + round(CustomLists.GuildIcons[floor(this._GenINFO[85])][1] + this._GenINFO[86])
      + ".png")
    attachImageToActor(this._UIinventory7[62][0], this.actor, 141, 267, 1)
    this._UIinventoryOn7[62][0] = 1
if "h" in this._TriggerTEXT:
    this._DummyNumber = 0
    this._DummyNumber = FirebaseStorage.getGuildPoints()
    this._GenINFO[56] = this._DummyNumber
if "i" in this._TriggerTEXT:
    for index6 in range(4):
        if this._UIinventoryOn7[74 + index6] == 1:
            removeImage(this._UIinventory7[74 + index6])
            this._UIinventoryOn7[74 + index6] = 0
        this._UIinventory7[74 + index6] = addImgInst("StatueG"
          + (index6 + save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[1] + 1)
          + ".png")
        if save.StatueG[floor(index6 + save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[1])] >= 1:
            attachImageToActor(this._UIinventory7[74
              + index6], this.actor, 348, 142
              + 59 * index6, 1)
            this._UIinventoryOn7[74 + index6] = 1
```

**Uses:** `GuildSorting`, `IsXYmouseWithinBounds`, `_customEvent_GuildStuff`, `addImgInst`, `charAt`, `get_x`, `get_y`, `indexOf`, `push`, `splice`  
**Reads:** `CustomLists`, `NONdummies`, `PixelHelperActor`, `StatueG`, `UserInfo`  

### _customEvent_TaskStuff

**Tables:** `AchieveOrderingz[*][*]`, `AchieveSpacing[*][0]`, `AchieveSpacing[*][1]`, `AchieveSpacing[*][2]`, `AchieveSpacing[*][3]`, `TaskDescriptions[*][*]`, `TaskDescriptions[*][*][*]`, `TaskDescriptions[*][*][5]`, `TaskShopDesc[*][*]`, `TaskShopDesc[*][*][10]`, `TaskShopDesc[*][*][2]`, `TaskShopDesc[*][*][3]`, `TaskShopDesc[*][*][4]`, `TaskShopDesc[*][*][5]`, `TaskShopDesc[*][*][6]`, `TaskUnlocks[*]`, `TaskUnlocks[*][*]`, `TaskUnlocks[*][*][*][0]`, `TaskUnlocks[*][*][0][0]`

```python
AchieveSpacing_entry = CustomLists.AchieveSpacing[floor(this._GenINFO[2])][3]
if "a" in this._TriggerTEXT:
    for index in range(4):
        this._DummyRepeatIndex = index
        if this._DummyRepeatIndex == 1 or this._DummyRepeatIndex == 2:
            for index2 in range(len(this._UIinventory7[floor(6 + this._DummyRepeatIndex)])):
                if this._UIinventoryOn7[floor(6 + this._DummyRepeatIndex)][index2] == 1:
                    removeImage(this._UIinventory7[floor(6
                      + this._DummyRepeatIndex)][index2])
                    this._UIinventoryOn7[floor(6 + this._DummyRepeatIndex)][index2] = 0
        elif this._UIinventoryOn7[floor(6 + this._DummyRepeatIndex)] == 1:
            removeImage(this._UIinventory7[floor(6 + this._DummyRepeatIndex)])
            this._UIinventoryOn7[floor(6 + this._DummyRepeatIndex)] = 0
        for r in range(len(this._UIinventoryOn7[31])):
            if this._UIinventoryOn7[31][r] == 1:
                removeImage(this._UIinventory7[31][r])
                this._UIinventoryOn7[31][r] = 0
if "b" in this._TriggerTEXT:
    for index3 in range(4):
        this._DummyRepeatIndex = index3
        if this._DummyRepeatIndex == 1 or this._DummyRepeatIndex == 2:
            for index4 in range(len(this._UIinventory7[floor(6 + this._DummyRepeatIndex)])):
                this._UIinventory7[floor(6
                  + this._DummyRepeatIndex)][index4] = if this._DummyRepeatIndex == 1
                    then addImgInst("TaskBGB" + round(this._GenINFO[2] + 1) + ".png")
                    else addImgInst("TaskBGBb" + round(this._GenINFO[2] + 1) + ".png")
                attachImageToActor(this._UIinventory7[floor(6
                  + this._DummyRepeatIndex)][index4], this.actor, 7
                  + 480 * index4, 91, 1)
                this._UIinventoryOn7[floor(6 + this._DummyRepeatIndex)][index4] = 1
        else:
            this._UIinventory7[floor(6
              + this._DummyRepeatIndex)] = if this._DummyRepeatIndex == 0
                then addImgInst("TaskBGA1.png")
                else addImgInst("TaskBGC" + round(this._GenINFO[2] + 1) + ".png")
            attachImageToActor(this._UIinventory7[floor(6
              + this._DummyRepeatIndex)], this.actor, 7, 91, 1)
            this._UIinventoryOn7[floor(6 + this._DummyRepeatIndex)] = 1
    attachImageToActor(this._UIinventory7[31][0], this.actor, 0, 89, 1)
    this._UIinventoryOn7[31][0] = 1
    attachImageToActor(this._UIinventory7[31][1], this.actor, 953, 89, 1)
    this._UIinventoryOn7[31][1] = 1
if "A" in this._TriggerTEXT:
    for index5 in range(6):
        this._DummyRepeatIndex = index5
        if this._DummyRepeatIndex in (2, 3, 4, 5):
            for index6 in range(len(this._UIinventory7[floor(10 + this._DummyRepeatIndex)])):
                if this._UIinventoryOn7[floor(10 + this._DummyRepeatIndex)][index6] == 1:
                    removeImage(this._UIinventory7[floor(10
                      + this._DummyRepeatIndex)][index6])
                    this._UIinventoryOn7[floor(10 + this._DummyRepeatIndex)][index6] = 0
        elif this._UIinventoryOn7[floor(10 + this._DummyRepeatIndex)] == 1:
            removeImage(this._UIinventory7[floor(10 + this._DummyRepeatIndex)])
            this._UIinventoryOn7[floor(10 + this._DummyRepeatIndex)] = 0
if "C" in this._TriggerTEXT:
    for index7 in range(4):
        this._DummyRepeatIndex = index7
        if this._DummyRepeatIndex in (0, 1, 2, 3):
            for index8 in range(len(this._UIinventory7[floor(17 + this._DummyRepeatIndex)])):
                if this._UIinventoryOn7[floor(17 + this._DummyRepeatIndex)][index8] == 1:
                    removeImage(this._UIinventory7[floor(17
                      + this._DummyRepeatIndex)][index8])
                    this._UIinventoryOn7[floor(17 + this._DummyRepeatIndex)][index8] = 0
        elif this._UIinventoryOn7[floor(17 + this._DummyRepeatIndex)] == 1:
            removeImage(this._UIinventory7[floor(17 + this._DummyRepeatIndex)])
            this._UIinventoryOn7[floor(17 + this._DummyRepeatIndex)] = 0
    save.PixelHelperActor[13].growTo(2, 2, 0.01, Easing.linear)
if "E" in this._TriggerTEXT:
    for index9 in range(10):
        this._DummyRepeatIndex = index9
        if this._DummyRepeatIndex in (3, 4, 5, 6, 7, 9):
            for index10 in range(len(this._UIinventory7[floor(21 + this._DummyRepeatIndex)])):
                if this._UIinventoryOn7[floor(21 + this._DummyRepeatIndex)][index10] == 1:
                    removeImage(this._UIinventory7[floor(21
                      + this._DummyRepeatIndex)][index10])
                    this._UIinventoryOn7[floor(21
                      + this._DummyRepeatIndex)][index10] = 0
        elif this._UIinventoryOn7[floor(21 + this._DummyRepeatIndex)] == 1:
            removeImage(this._UIinventory7[floor(21 + this._DummyRepeatIndex)])
            this._UIinventoryOn7[floor(21 + this._DummyRepeatIndex)] = 0
if "B" in this._TriggerTEXT:
    this._UIinventory7[10] = addImgInst("TaskBGD"
      + round(this._GenINFO[2] + 1)
      + ".png")
    attachImageToActor(this._UIinventory7[10], this.actor, 22, 141, 1)
    this._UIinventoryOn7[10] = 1
    this._UIinventory7[11] = addImgInst("TaskBGE"
      + round(this._GenINFO[2] + 1)
      + ".png")
    attachImageToActor(this._UIinventory7[11], this.actor, 7, 91, 1)
    this._UIinventoryOn7[11] = 1
    for i in range(9):
        this._UIinventory7[12][i] = addImgInst("TaskBoard"
          + round(this._GenINFO[2] + 1)
          + ".png")
        attachImageToActor(this._UIinventory7[12][i], this.actor, 22
          + 305 * (i - 3 * floor(i / 3)), 141
          + 101 * floor(i / 3), 1)
        this._UIinventoryOn7[12][i] = 1
    for i in range(9):
        this._UIinventory7[14][i] = addImgInst("TaskBar"
          + round(this._GenINFO[2] + 1)
          + ".png")
        this._DummyNumber = save.Tasks[0][floor(this._GenINFO[2])][i]
        this._DummyNumber2 = if i < 8
            then CustomLists.TaskDescriptions[floor(this._GenINFO[2])][i][floor(5
              + save.Tasks[1][floor(this._GenINFO[2])][i])]
            else CustomLists.TaskDescriptions[floor(this._GenINFO[2])][floor(8
              + save.Tasks[5][floor(this._GenINFO[2])])][5]
        if 5 + save.Tasks[1][floor(this._GenINFO[2])][i] < len(CustomLists.TaskDescriptions[floor(this._GenINFO[2])][i])
            or i == 8:
            AdjustImgInst("width", this._UIinventory7[14][i], 271
              * ceil(100 * min(1, max(0, this._DummyNumber / this._DummyNumber2))))
        else:
            AdjustImgInst("width", this._UIinventory7[14][i], 27100)
        attachImageToActor(this._UIinventory7[14][i], this.actor, 38
          + 305 * (i - 3 * floor(i / 3)), 224
          + 101 * floor(i / 3), 1)
        this._UIinventoryOn7[14][i] = 1
    for i in range(9):
        this._UIinventory7[15][i] = addImgInst("TaskRank"
          + round(save.Tasks[1][floor(this._GenINFO[2])][i])
          + ".png")
        attachImageToActor(this._UIinventory7[15][i], this.actor, 29
          + 305 * (i - 3 * floor(i / 3)), 143
          + 101 * floor(i / 3), 1)
        this._UIinventoryOn7[15][i] = 1
    this._UIinventory7[13][0] = addImgInst("TaskShopButton"
      + round(this._GenINFO[2] + 1)
      + ".png")
    attachImageToActor(this._UIinventory7[13][0], this.actor, 800, 89, 1)
    this._UIinventoryOn7[13][0] = 1
if "D" in this._TriggerTEXT:
    for i in range(floor(this._GenINFO[19][floor(this._GenINFO[2])])):
        this._UIinventory7[17][i] = addImgInst("TaskShopBoard"
          + round(this._GenINFO[2] + 1)
          + ".png")
        attachImageToActor(this._UIinventory7[17][i], this.actor, 154
          + 387 * (i - 2 * floor(i / 2)), 89
          + 90 * floor(i / 2), 1)
        this._UIinventoryOn7[17][i] = 1
    for i in range(floor(this._GenINFO[19][floor(this._GenINFO[2])])):
        this._UIinventory7[18][i] = addImgInst(CustomLists.TaskShopDesc[floor(this._GenINFO[2])][i][10]
          + ".png")
        attachImageToActor(this._UIinventory7[18][i], this.actor, 184
          + 387 * (i - 2 * floor(i / 2)), 102
          + 90 * floor(i / 2), 1)
        this._UIinventoryOn7[18][i] = 1
        this._UIinventory7[19][i + 1] = addImgInst("TaskBuy"
          + round(this._GenINFO[2] + 1)
          + ".png")
        attachImageToActor(this._UIinventory7[19][i
          + 1], this.actor, 442 + 387
          * (i - 2 * floor(i / 2)), 141
          + 90 * floor(i / 2), 1)
        this._UIinventoryOn7[19][i + 1] = 1
        clearFiltersForImage(this._UIinventory7[19][i + 1])
        this._DummyList = CustomLists.TaskShopDesc[floor(this._GenINFO[2])][i]
        if not (save.Tasks[4][floor(this._GenINFO[2] + 1)] >= this._DummyList[6]
            and save.Tasks[2][floor(this._GenINFO[2])][i] < this._DummyList[5]
            and (this._DummyList[2] == 0 or save.Tasks[1][floor(this._GenINFO[2])][floor(this._DummyList[3])] >= this._DummyList[4] + save.Tasks[2][floor(this._GenINFO[2])][i])):
            setFilterForImage(
                this._UIinventory7[19][i + 1],
                createBrightnessFilter(-30)
            )
    this._UIinventory7[20][17] = addImgInst("TaskNPCshad"
      + round(this._GenINFO[2] + 1)
      + ".png")
    attachImageToActor(this._UIinventory7[20][17], this.actor, 29, 416, 1)
    this._UIinventoryOn7[20][17] = 1
    this._UIinventory7[19][0] = addImgInst("TaskRet"
      + round(this._GenINFO[2] + 1)
      + ".png")
    attachImageToActor(this._UIinventory7[19][0], this.actor, 16, 89, 1)
    this._UIinventoryOn7[19][0] = 1
    attachImageToActor(this._UIinventory7[20][13], this.actor, 21, 272, 1)
    this._UIinventoryOn7[20][13] = 1
    if this._GenINFO[2] == 0:
        save.PixelHelperActor[13].setAnimation("Grasslands_Gary")
    elif this._GenINFO[2] == 1:
        save.PixelHelperActor[13].setAnimation("Desert_Davey")
    elif this._GenINFO[2] == 2:
        save.PixelHelperActor[13].setAnimation("Iceland_Irwin")
    elif this._GenINFO[2] == 3:
        save.PixelHelperActor[13].setAnimation("Nebula_Neddy")
    elif this._GenINFO[2] == 4:
        save.PixelHelperActor[13].setAnimation("Lava_Larry")
    elif this._GenINFO[2] == 5:
        save.PixelHelperActor[13].setAnimation("Spirit_Sungmin")
    elif this._GenINFO[2] == 6:
        save.PixelHelperActor[13].setAnimation("Wavey_Wayne")
    this._GenINFO[12] = []
    for i in range(save.PixelHelperActor[13].getNumFrames()):
        save.PixelHelperActor[13].setCurrentFrame(i)
        this._UIinventory7[20][i] = new BitmapWrapper(new Bitmap(getImageForActor(save.PixelHelperActor[13]).clone()))
        this._UIinventory7[20][i].set_scaleY(2)
        this._UIinventory7[20][i].set_scaleX(-2)
        this._GenINFO[12].push(save.PixelHelperActor[13].currAnimation.getFrameDurations()[i])
        attachImageToActor(this._UIinventory7[20][0], this.actor, 131, 340, 1)
        this._UIinventoryOn7[20][0] = 1
    save.PixelHelperActor[13].setAnimation("questDisp")
if "F" in this._TriggerTEXT:
    this._GenINFO[18] = TaskStuff("UnlockPtsOwned", 0, "0")
    attachImageToActor(this._UIinventory7[21], this.actor, 0, 88, 1)
    this._UIinventoryOn7[21] = 1
    attachImageToActor(this._UIinventory7[22], this.actor, 748, 392, 1)
    this._UIinventoryOn7[22] = 1
    this._DummyNumber = save.Tasks[4][0] - TaskStuff("TaskPointREQ", 1, "0")
    this._DummyNumber2 = TaskStuff("TaskPointREQ", 0, "0")
      - TaskStuff("TaskPointREQ", 1, "0")
    AdjustImgInst("width", this._UIinventory7[22], 186
      * ceil(100 * min(1, max(0, this._DummyNumber / this._DummyNumber2))))
    attachImageToActor(this._UIinventory7[23], this.actor, 750, 394, 1)
    this._UIinventoryOn7[23] = 1
    for i in range(14):
        attachImageToActor(this._UIinventory7[24][i], this.actor, 47
          * (i - 2 * floor(i / 2)) + 102
          * floor(i / 2) + 30, 435, 1)
        this._UIinventoryOn7[24][i] = 1
        this._DummyNumber = floor(i / 2)
        clearFiltersForImage(this._UIinventory7[24][i])
        if i % 2 == 0:
            if this._GenINFO[10][floor(this._DummyNumber)] <= 0:
                setFilterForImage(
                    this._UIinventory7[24][i],
                    createBrightnessFilter(-30)
                )
        elif len(CustomLists.TaskUnlocks[floor(this._DummyNumber)]) <= round(4 * (this._GenINFO[10][floor(this._DummyNumber)] + 1)):
            setFilterForImage(
                this._UIinventory7[24][i],
                createBrightnessFilter(-30)
            )
    for i in range(28):
        attachImageToActor(this._UIinventory7[25][i], this.actor, 26
          + 102 * floor(i / 4), 148 + 86
          * (i - 4 * floor(i / 4)), 1)
        this._UIinventoryOn7[25][i] = 1
    for i in range(28):
        if this._UIinventoryOn7[26][i] == 1:
            removeImage(this._UIinventory7[26][i])
            this._UIinventoryOn7[26][i] = 0
        this._UIinventory7[26][i] = addImgInst(CustomLists.TaskUnlocks[floor(i
          / 4)][floor(4 * this._GenINFO[10][floor(i / 4)]
          + (i - 4 * floor(i / 4)))][0][0]
          + ".png")
        attachImageToActor(this._UIinventory7[26][i], this.actor, 32
          + 102 * floor(i / 4), 96 + 86
          * (i - 4 * floor(i / 4)), 1)
        this._UIinventoryOn7[26][i] = 1
    for i in range(28):
        if save.Tasks[3][floor(i / 4)][floor(i - 4 * floor(i / 4) + 4 * this._GenINFO[10][floor(i / 4)])] == 1:
            this._UIinventory7[27][i] = addImgInst("TaskCheck1.png")
        else:
            this._UIinventory7[27][i] = addImgInst("TaskCheck0.png")
        attachImageToActor(this._UIinventory7[27][i], this.actor, 71
          + 102 * floor(i / 4), 96 + 86
          * (i - 4 * floor(i / 4)), 1)
        this._UIinventoryOn7[27][i] = 1
    for i in range(7):
        if TaskStuff("UnlockColumnsOpened", 0, "0") > round(i):
            this._UIinventory7[28][i] = addImgInst("Blank.png")
        attachImageToActor(this._UIinventory7[28][i], this.actor, 119
          + 102 * (i - 1), 99, 1)
        this._UIinventoryOn7[28][i] = 1
    if this._GenINFO[4][1] != -1:
        attachImageToActor(this._UIinventory7[30][0], this.actor, 763, 178, 1)
        this._UIinventoryOn7[30][0] = 1
        e = 0
        while e < 2:
            i = e
            e += 1
            if i == 1
                and len(CustomLists.TaskUnlocks[floor(this._GenINFO[4][0])][floor(this._GenINFO[4][1])]) != 2:
                this._UIinventory7[30][1 + i] = addImgInst("Blank.png")
            else:
                this._UIinventory7[30][1 + i] = addImgInst(CustomLists.TaskUnlocks[floor(this._GenINFO[4][0])][floor(this._GenINFO[4][1])][i][0]
                  + ".png")
            attachImageToActor(this._UIinventory7[30][1
              + i], this.actor, 761 + 89
              * i, 176, 1)
            this._UIinventoryOn7[30][1 + i] = 1
    attachImageToActor(this._UIinventory7[29], this.actor, 0, 0, 1)
    this._UIinventoryOn7[29] = 1
    if this._GenINFO[4][1] == -1:
        this._UIinventory7[29].set_alpha(0)
    else:
        this._UIinventory7[29].set_alpha(1)
        setXForImage(this._UIinventory7[29], 58 + 102 * this._GenINFO[4][0])
        this._DummyNumber = round(
            7 * Math.sin(save.PixelHelperActor[2].ActorEvents_167._GeneralInfo[14])
              + 92 + 86 * (this._GenINFO[4][1]
              - 4 * this._GenINFO[10][floor(this._GenINFO[4][0])])
        )
        setYForImage(this._UIinventory7[29], this._DummyNumber)
        if not (this._DummyNumber > 78 and this._DummyNumber < 393):
            this._UIinventory7[29].set_alpha(0)
if "G" in this._TriggerTEXT:
    for index11 in range(6):
        this._DummyRepeatIndex = 78 + index11
        if this._DummyRepeatIndex in (80, 81, 999, 999):
            for index12 in range(len(this._UIinventory7[floor(this._DummyRepeatIndex)])):
                if this._UIinventoryOn7[floor(this._DummyRepeatIndex)][index12] == 1:
                    removeImage(this._UIinventory7[floor(this._DummyRepeatIndex)][index12])
                    this._UIinventoryOn7[floor(this._DummyRepeatIndex)][index12] = 0
        elif this._UIinventoryOn7[floor(this._DummyRepeatIndex)] == 1:
            removeImage(this._UIinventory7[floor(this._DummyRepeatIndex)])
            this._UIinventoryOn7[floor(this._DummyRepeatIndex)] = 0
if "H" in this._TriggerTEXT:
    this._UIinventory7[78] = addImgInst("TaskAchBoard"
      + round(this._GenINFO[2] + 1)
      + ".png")
    attachImageToActor(this._UIinventory7[78], this.actor, 13, 89, 1)
    this._UIinventoryOn7[78] = 1
    this._GenINFO[125] = -1
    this._UIinventory7[79] = addImgInst("Blank.png")
    attachImageToActor(this._UIinventory7[79], this.actor, 94, 170, 1)
    this._UIinventoryOn7[79] = 1
    this._UIinventory7[82] = addImgInst("TaskRet"
      + round(this._GenINFO[2] + 1)
      + ".png")
    attachImageToActor(this._UIinventory7[82], this.actor, 16, 89, 1)
    this._UIinventoryOn7[82] = 1
    for index13 in range(floor(CustomLists.AchieveSpacing[floor(this._GenINFO[2])][2])):
        this._UIinventory7[80][index13] = addImgInst("TaskAch"
          + save.Number2Letter[round(this._GenINFO[2] + 27)]
          + round(1 + CustomLists.AchieveOrderingz[floor(this._GenINFO[2])][floor(min(index13, CustomLists.AchieveSpacing[floor(this._GenINFO[2])][2] - 1))])
          + ".png")
        if save.AchieveReg[round(70 * this._GenINFO[2] + CustomLists.AchieveOrderingz[floor(this._GenINFO[2])][index13])] != -1:
            setFilterForImage(
                this._UIinventory7[80][index13],
                createBrightnessFilter(-50)
            )
        attachImageToActor(
            this._UIinventory7[80][index13], this.actor,
            round(234 + CustomLists.AchieveSpacing[floor(this._GenINFO[2])][0]
              * (index13 - floor(index13 / AchieveSpacing_entry)
              * AchieveSpacing_entry)),
            round(114 + CustomLists.AchieveSpacing[floor(this._GenINFO[2])][1]
              * floor(index13 / AchieveSpacing_entry)), 1
        )
        this._UIinventory7[81][index13] = addImgInst("TaskAchBorder"
          + round(this._GenINFO[2] + 1)
          + ".png")
        if save.AchieveReg[round(70 * this._GenINFO[2] + CustomLists.AchieveOrderingz[floor(this._GenINFO[2])][index13])] != -1:
            setFilterForImage(
                this._UIinventory7[81][index13],
                createBrightnessFilter(-40)
            )
        attachImageToActor(
            this._UIinventory7[81][index13], this.actor,
            round(225 + CustomLists.AchieveSpacing[floor(this._GenINFO[2])][0]
              * (index13 - floor(index13 / AchieveSpacing_entry)
              * AchieveSpacing_entry)),
            round(104 + CustomLists.AchieveSpacing[floor(this._GenINFO[2])][1]
              * floor(index13 / AchieveSpacing_entry)), 1
        )
        this._UIinventoryOn7[80][index13] = 1
        this._UIinventoryOn7[81][index13] = 1
if "I" in this._TriggerTEXT:
    if this._UIinventoryOn7[79] == 1:
        removeImage(this._UIinventory7[79])
        this._UIinventoryOn7[79] = 0
    if this._GenINFO[125] >= 0:
        this._UIinventory7[79] = addImgInst("TaskAch"
          + save.Number2Letter[round(this._GenINFO[2] + 27)]
          + round(round(this._GenINFO[125] - 70 * floor(this._GenINFO[125] / 70)) + 1)
          + ".png")
        if save.AchieveReg[round(this._GenINFO[125])] != -1:
            setFilterForImage(
                this._UIinventory7[79],
                createBrightnessFilter(-50)
            )
        attachImageToActor(this._UIinventory7[79], this.actor, 94, 171, 1)
        this._UIinventoryOn7[79] = 1
```

**Uses:** `AdjustImgInst`, `TaskStuff`, `addImgInst`, `clone`, `getFrameDurations`, `getNumFrames`, `growTo`, `push`, `setAnimation`, `setCurrentFrame`, `set_alpha`, `set_scaleX`, `set_scaleY`  
**Reads:** `AchieveReg`, `CustomLists`, `Number2Letter`, `PixelHelperActor`, `Tasks`  

### _customEvent_cardStuff

**Tables:** `CardSets[*][0]`, `CardSets[*][2]`, `CardStuff`, `CardStuff[*][*]`, `MapAFKtarget`, `MapDetails[*][0][0]`

```python
if "z" == this._TriggerTEXT:
    this._DummyNumber3 = this._TriggerNUM
    this._DummyNumber2 = this._DummyNumber3 - 8 * floor(this._DummyNumber3 / 8)
    this._DummyNumber3 = floor(this._DummyNumber3 / 8)
    this._DummyNumber3 = round(this._GenINFO[31][floor(this._DummyNumber3)])
    this._DummyNumber = 0
    this._DummyNumber4 = 0
    for index in range(len(this._GenINFO[34])):
        if not (this._DummyNumber3 >= this._GenINFO[34][index]):
            break
        this._DummyNumber4 = index
        this._DummyNumber = this._DummyNumber3 - this._GenINFO[34][index]
    if this._DummyNumber4 < len(CustomLists.CardStuff):
        this._DummyList = CustomLists.CardStuff[floor(this._DummyNumber4)][round(this._DummyNumber2
          + 8 * this._DummyNumber)]
        this._GenINFO[36][floor(this._TriggerNUM)] = this._DummyList
if "y" == this._TriggerTEXT:
    this._GenINFO[38].enableActorDrawing()
    t = CustomMaps.ImgInstCards
    if str(this._GenINFO[23]) in CustomMaps.ImgInstCards:
        this._GenINFO[38].disableActorDrawing()
        if this._UIinventoryOn7[40][1] == 1:
            removeImage(this._UIinventory7[40][1])
        this._UIinventory7[40][1] = addImgInst(this._GenINFO[23] + ".png")
        attachImageToActor(
            this._UIinventory7[40][1], this.actor,
            floor(CustomMaps.ImgInstCards[str(this._GenINFO[23])][0]),
            floor(CustomMaps.ImgInstCards[str(this._GenINFO[23])][1]), 1
        )
        this._UIinventoryOn7[40][1] = 1
    else:
        this._GenINFO[38].ActorEvents_1._MonsterType = str(this._GenINFO[23])
        t = save.MonsterDefinitionsGET
        s = t[this._GenINFO[38].ActorEvents_1._MonsterType].DeathFrame
        this._GenINFO[38].ActorEvents_1._DeathFrame = s
        t = save.MonsterDefinitionsGET
        s = t[this._GenINFO[38].ActorEvents_1._MonsterType].MovingFrame
        this._GenINFO[38].ActorEvents_1._MovingFrame = s
        this._GenINFO[38].clearFilters()
        if "Tree" in str(this._GenINFO[23]) or "SaharanFoal" == this._GenINFO[23]:
            this._GenINFO[38].setAnimation("Tree")
            this._GenINFO[38].setCurrentFrame(floor(this._GenINFO[38].ActorEvents_1._DeathFrame))
        elif str(this._GenINFO[23]).startswith("Bug"):
            this._GenINFO[38].setAnimation("Bugs")
            this._GenINFO[38].setCurrentFrame(floor(this._GenINFO[38].ActorEvents_1._DeathFrame))
        elif str(this._GenINFO[23]).startswith("Fish"):
            this._GenINFO[38].setAnimation("FishMob")
            this._GenINFO[38].setCurrentFrame(floor(this._GenINFO[38].ActorEvents_1._DeathFrame))
        elif "frogGR" in str(this._GenINFO[23]):
            this._GenINFO[38].setAnimation("frogGR")
            this._GenINFO[38].ActorEvents_1._MonsterType = "frogGR"
            t = save.MonsterDefinitionsGET
            s = t[this._GenINFO[38].ActorEvents_1._MonsterType].DeathFrame
            this._GenINFO[38].ActorEvents_1._DeathFrame = s
            t = save.MonsterDefinitionsGET
            s = t[this._GenINFO[38].ActorEvents_1._MonsterType].MovingFrame
            this._GenINFO[38].ActorEvents_1._MovingFrame = s
            if "frogGR2" == this._GenINFO[23]:
                this._GenINFO[38].setFilter([createHueFilter(145)])
            elif "frogGR3" == this._GenINFO[23]:
                this._GenINFO[38].setFilter([createHueFilter(90)])
            elif "frogGR4" == this._GenINFO[23]:
                this._GenINFO[38].setFilter([createSaturationFilter(0)])
        elif "snakeZ" in str(this._GenINFO[23]):
            this._GenINFO[38].setAnimation("snakeZ")
            this._GenINFO[38].ActorEvents_1._MonsterType = "snakeZ"
            t = save.MonsterDefinitionsGET
            s = t[this._GenINFO[38].ActorEvents_1._MonsterType].DeathFrame
            this._GenINFO[38].ActorEvents_1._DeathFrame = s
            t = save.MonsterDefinitionsGET
            s = t[this._GenINFO[38].ActorEvents_1._MonsterType].MovingFrame
            this._GenINFO[38].ActorEvents_1._MovingFrame = s
            if "snakeZ2" == this._GenINFO[23]:
                this._GenINFO[38].setFilter([createHueFilter(60)])
            elif "snakeZ3" == this._GenINFO[23]:
                this._GenINFO[38].setFilter([createHueFilter(200)])
        elif "iceBossZ" in str(this._GenINFO[23]):
            this._GenINFO[38].setAnimation("iceBossZ")
            this._GenINFO[38].ActorEvents_1._MonsterType = "iceBossZ"
            t = save.MonsterDefinitionsGET
            s = t[this._GenINFO[38].ActorEvents_1._MonsterType].DeathFrame
            this._GenINFO[38].ActorEvents_1._DeathFrame = s
            t = save.MonsterDefinitionsGET
            s = t[this._GenINFO[38].ActorEvents_1._MonsterType].MovingFrame
            this._GenINFO[38].ActorEvents_1._MovingFrame = s
            if "iceBossZ2" == this._GenINFO[23]:
                this._GenINFO[38].setFilter([createHueFilter(220)])
            elif "iceBossZ3" == this._GenINFO[23]:
                this._GenINFO[38].setFilter([createHueFilter(290)])
        else:
            this._GenINFO[38].setAnimation(str(this._GenINFO[23]))
        this._GenINFO[38].setX(round(891 - this._GenINFO[38].getWidth() / 2))
        this._DummyNumber6 = 0
        if "frogBIG" == this._GenINFO[38].getAnimation():
            this._DummyNumber6 = -20
        s = this._GenINFO[38]
        e = 223 + this._DummyNumber6
        t = save.MonsterDefinitionsGET
        s.setY(round(e - t[this._GenINFO[38].ActorEvents_1._MonsterType].HeightOfMonster))
        this._GenINFO[38].moveToLayer(Script.engine.getLayerByName(this.actor.getLayerName()))
        this._GenINFO[38].moveToTop()
if "x" == this._TriggerTEXT:
    this._GenINFO[41] = 0
    this._DummyNumber3 = CustomLists.MapAFKtarget.indexOf(this._GenINFO[23])
    if this._DummyNumber3 >= 0:
        e = save.PlayerDATABASE
        e = keys(e)
        i = len(e)
        t = 0
        while t < i:
            s = e[t++]
            if save.UserInfo[0] != s:
                this._GenINFO[41] += (CustomLists.MapDetails[floor(this._DummyNumber3)][0][0]
                  - save.PlayerDATABASE[str(s)].KillsLeft2Advance[floor(this._DummyNumber3)][0])
if "a" in this._TriggerTEXT:
    save.CardPreset[floor(save.PlayerStuff[2])] = FirebaseStorage.deepCopyList(save.Cards[2])
    if this._UIinventoryOn7[84] == 1:
        removeImage(this._UIinventory7[84])
        this._UIinventoryOn7[84] = 0
    for i in range(4):
        this._DummyRepeatIndex = i
        if this._DummyRepeatIndex in (0, 999, 999, 99):
            if this._UIinventoryOn7[floor(32 + this._DummyRepeatIndex)] == 1:
                removeImage(this._UIinventory7[floor(32 + this._DummyRepeatIndex)])
                this._UIinventoryOn7[floor(32 + this._DummyRepeatIndex)] = 0
        else:
            for index2 in range(len(this._UIinventory7[floor(32 + this._DummyRepeatIndex)])):
                if this._UIinventoryOn7[floor(32 + this._DummyRepeatIndex)][index2] == 1:
                    removeImage(this._UIinventory7[floor(32
                      + this._DummyRepeatIndex)][index2])
                    this._UIinventoryOn7[floor(32 + this._DummyRepeatIndex)][index2] = 0
    this._DummyRepeatIndex = 0
    for s in range(len(this._UIinventory7[floor(38 + this._DummyRepeatIndex)])):
        if this._UIinventoryOn7[floor(38 + this._DummyRepeatIndex)][s] == 1:
            removeImage(this._UIinventory7[floor(38 + this._DummyRepeatIndex)][s])
            this._UIinventoryOn7[floor(38 + this._DummyRepeatIndex)][s] = 0
    this._DummyRepeatIndex = 1
    for s in range(len(this._UIinventory7[floor(38 + this._DummyRepeatIndex)])):
        if this._UIinventoryOn7[floor(38 + this._DummyRepeatIndex)][s] == 1:
            removeImage(this._UIinventory7[floor(38 + this._DummyRepeatIndex)][s])
            this._UIinventoryOn7[floor(38 + this._DummyRepeatIndex)][s] = 0
    for i in range(5):
        this._DummyRepeatIndex = i
        if this._DummyRepeatIndex in (0, 999, 999, 999):
            if this._UIinventoryOn7[floor(66 + this._DummyRepeatIndex)] == 1:
                removeImage(this._UIinventory7[floor(66 + this._DummyRepeatIndex)])
                this._UIinventoryOn7[floor(66 + this._DummyRepeatIndex)] = 0
        else:
            for index3 in range(len(this._UIinventory7[floor(66 + this._DummyRepeatIndex)])):
                if this._UIinventoryOn7[floor(66 + this._DummyRepeatIndex)][index3] == 1:
                    removeImage(this._UIinventory7[floor(66
                      + this._DummyRepeatIndex)][index3])
                    this._UIinventoryOn7[floor(66 + this._DummyRepeatIndex)][index3] = 0
if "b" in this._TriggerTEXT:
    for index4 in range(2):
        this._DummyRepeatIndex = index4
        if this._DummyRepeatIndex in (999, 999, 999, 99):
            if this._UIinventoryOn7[floor(36 + this._DummyRepeatIndex)] == 1:
                removeImage(this._UIinventory7[floor(36 + this._DummyRepeatIndex)])
                this._UIinventoryOn7[floor(36 + this._DummyRepeatIndex)] = 0
        else:
            for index5 in range(len(this._UIinventory7[floor(36 + this._DummyRepeatIndex)])):
                if this._UIinventoryOn7[floor(36 + this._DummyRepeatIndex)][index5] == 1:
                    removeImage(this._UIinventory7[floor(36
                      + this._DummyRepeatIndex)][index5])
                    this._UIinventoryOn7[floor(36 + this._DummyRepeatIndex)][index5] = 0
    this._DummyRepeatIndex = 0
    for s in range(len(this._UIinventory7[floor(40 + this._DummyRepeatIndex)])):
        if this._UIinventoryOn7[floor(40 + this._DummyRepeatIndex)][s] == 1:
            removeImage(this._UIinventory7[floor(40 + this._DummyRepeatIndex)][s])
            this._UIinventoryOn7[floor(40 + this._DummyRepeatIndex)][s] = 0
if "c" in this._TriggerTEXT:
    this._TriggerTEXT = "d"
    this._customEvent_cardStuff()
    attachImageToActor(this._UIinventory7[40][0], this.actor, 656, 125, 1)
    this._GenINFO[46] = 1
    this._UIinventoryOn7[40][0] = 1
    this._DummyNumber = 1000
    for i in range(len(this._UIinventory7[34])):
        this._DummyNumber2 = DistanceEqn(
            getMouseX() - 14,
            getMouseY() - 18,
            this._UIinventory7[34][i].get_x() / Engine.SCALE,
            this._UIinventory7[34][i].get_y() / Engine.SCALE
        )
        if this._DummyNumber2 < this._DummyNumber:
            this._DummyNumber = this._DummyNumber2
            this._DummyNumber3 = i
    this._TriggerNUM = this._DummyNumber3
    this._TriggerTEXT = "z"
    this._customEvent_cardStuff()
    e = 0
    while e < 10:
        i = e
        e += 1
        if i < len(this._GenINFO[40]):
            if "DropTable" in str(this._GenINFO[40][i][0])
                or this._GenINFO[40][i][0] in save.Cards[1]:
                this._UIinventory7[36][i] = addImgInst("DropTblbg"
                  + round(this._GenINFO[47] + 1)
                  + ".png")
            else:
                this._UIinventory7[36][i] = addImgInst("DropTblbg0.png")
            attachImageToActor(this._UIinventory7[36][i], this.actor, round(665
              + 141 * (i - 2 * floor(i / 2))), round(238
              + 44 * floor(i / 2)), 1)
            this._UIinventoryOn7[36][i] = 1
            clearFiltersForImage(this._UIinventory7[37][i])
            if "DropTable" in str(this._GenINFO[40][i][0]):
                if "SuperDropTable" in str(this._GenINFO[40][i][0]):
                    this._UIinventory7[37][i] = addImgInst("RareLootDrop_x1.png")
                else:
                    this._UIinventory7[37][i] = addImgInst("LootDrop_x1.png")
            else:
                this._UIinventory7[37][i] = addImgInst(this._GenINFO[40][i][0]
                  + "_x1.png")
                if this._GenINFO[40][i][0] not in save.Cards[1]:
                    setFilterForImage(
                        this._UIinventory7[37][i],
                        createBrightnessFilter(-100)
                    )
            attachImageToActor(this._UIinventory7[37][i], this.actor, round(668
              + 141 * (i - 2 * floor(i / 2))), round(241
              + 44 * floor(i / 2)), 1)
            this._UIinventoryOn7[37][i] = 1
    t = CustomMaps.ImgInstCards
    if str(this._GenINFO[23]) in CustomMaps.ImgInstCards:
        if this._UIinventoryOn7[40][1] == 1:
            removeImage(this._UIinventory7[40][1])
        this._UIinventory7[40][1] = addImgInst(this._GenINFO[23] + ".png")
        attachImageToActor(
            this._UIinventory7[40][1], this.actor,
            floor(CustomMaps.ImgInstCards[str(this._GenINFO[23])][0]),
            floor(CustomMaps.ImgInstCards[str(this._GenINFO[23])][1]), 1
        )
        this._UIinventoryOn7[40][1] = 1
if "d" in this._TriggerTEXT:
    for index6 in range(3):
        this._DummyRepeatIndex = index6
        if this._DummyRepeatIndex in (0, 999, 999, 99):
            if this._UIinventoryOn7[floor(41 + this._DummyRepeatIndex)] == 1:
                removeImage(this._UIinventory7[floor(41 + this._DummyRepeatIndex)])
                this._UIinventoryOn7[floor(41 + this._DummyRepeatIndex)] = 0
        else:
            for index7 in range(len(this._UIinventory7[floor(41 + this._DummyRepeatIndex)])):
                if this._UIinventoryOn7[floor(41 + this._DummyRepeatIndex)][index7] == 1:
                    removeImage(this._UIinventory7[floor(41
                      + this._DummyRepeatIndex)][index7])
                    this._UIinventoryOn7[floor(41 + this._DummyRepeatIndex)][index7] = 0
if "e" in this._TriggerTEXT:
    this._GenINFO[23] = "Blank"
    attachImageToActor(this._UIinventory7[41], this.actor, 656, 125, 1)
    this._UIinventoryOn7[41] = 1
    for index8 in range(8):
        Cards_entry = str(save.Cards[2][index8])
        if this._GenINFO[48] <= index8:
            this._UIinventory7[42][index8] = addImgInst("Blank.png")
            this._UIinventory7[43][index8] = addImgInst("CardEquipBorder0.png")
        elif "B" == save.Cards[2][index8]:
            this._UIinventory7[42][index8] = addImgInst("Blank.png")
            this._UIinventory7[43][index8] = addImgInst("Blank.png")
        else:
            if RunCodeOfTypeXforThingY("CardLv", Cards_entry) == 0
                or RunCodeOfTypeXforThingY("CardLv", Cards_entry) == 1:
                this._UIinventory7[43][index8] = addImgInst("Blank.png")
            else:
                this._UIinventory7[43][index8] = addImgInst("CardEquipBorder"
                  + round(RunCodeOfTypeXforThingY("CardLv", Cards_entry) - 1)
                  + ".png")
            s = this._UIinventory7[42]
            t = this._GenINFO[45]
            s[index8] = addImgInst("2Cards" + t[Cards_entry][1] + ".png")
        attachImageToActor(this._UIinventory7[42][index8], this.actor, round(674
          + 68 * (index8 - 4 * floor(index8 / 4))), round(295
          + 90 * floor(index8 / 4)), 1)
        this._UIinventoryOn7[42][index8] = 1
        attachImageToActor(this._UIinventory7[43][index8], this.actor, round(668
          + 68 * (index8 - 4 * floor(index8 / 4))), round(291
          + 90 * floor(index8 / 4)), 1)
        this._UIinventoryOn7[43][index8] = 1
if "f" in this._TriggerTEXT:
    for i in range(4):
        this._DummyRepeatIndex = i
        for index9 in range(len(this._UIinventory7[floor(67 + this._DummyRepeatIndex)])):
            if not (this._UIinventoryOn7[floor(67 + this._DummyRepeatIndex)][index9] != 1
                or 67 + this._DummyRepeatIndex == 70
                and index9 > 2):
                removeImage(this._UIinventory7[floor(67
                  + this._DummyRepeatIndex)][index9])
                this._UIinventoryOn7[floor(67 + this._DummyRepeatIndex)][index9] = 0
    for i in range(3):
        this._DummyText = str(CustomLists.CardSets[floor(i
          + 3 * this._GenINFO[111])][0])
        t = save.Cards[3]
        if this._DummyText in save.Cards[3]:
            this._UIinventory7[70][i] = addImgInst("CardsetButton2.png")
        else:
            this._UIinventory7[70][i] = addImgInst("CardsetButton1.png")
        this._UIinventory7[67][i] = addImgInst("Cardsetbg"
          + round(3 * this._GenINFO[111] + i)
          + ".png")
        if this._GenINFO[113][floor(i + 3 * this._GenINFO[111])][3] == 0:
            this._UIinventory7[68][i] = addImgInst("CardsBlank.png")
            setFilterForImage(
                this._UIinventory7[70][i],
                createBrightnessFilter(-40)
            )
        else:
            this._UIinventory7[68][i] = addImgInst(str(CustomLists.CardSets[floor(i
              + 3 * this._GenINFO[111])][2]))
        this._UIinventory7[69][i] = addImgInst("CardsBorder"
          + max(1, this._GenINFO[113][round(3 * this._GenINFO[111] + i)][3])
          + ".png")
    for i in range(3):
        if round(i + 3 * this._GenINFO[111]) < len(CustomLists.CardStuff):
            attachImageToActor(this._UIinventory7[70][i], this.actor, floor(625
              + this._CardSetXoff), 316 + 46
              * i, 1)
            this._UIinventoryOn7[70][i] = 1
            setOrderForImage(
                this._UIinventory7[70][i],
                getOrderForImage(this._UIinventory7[66]) + 1
            )
            attachImageToActor(this._UIinventory7[69][i], this.actor, floor(592
              + this._CardSetXoff), 317 + 46
              * i, 1)
            this._UIinventoryOn7[69][i] = 1
            setOrderForImage(
                this._UIinventory7[69][i],
                getOrderForImage(this._UIinventory7[66]) + 1
            )
            attachImageToActor(this._UIinventory7[68][i], this.actor, floor(592
              + this._CardSetXoff), 317 + 46
              * i, 1)
            this._UIinventoryOn7[68][i] = 1
            setOrderForImage(
                this._UIinventory7[68][i],
                getOrderForImage(this._UIinventory7[66]) + 1
            )
            attachImageToActor(this._UIinventory7[67][i], this.actor, floor(401
              + this._CardSetXoff), 314 + 46
              * i, 1)
            this._UIinventoryOn7[67][i] = 1
            setOrderForImage(
                this._UIinventory7[67][i],
                getOrderForImage(this._UIinventory7[66]) + 1
            )
if "g" in this._TriggerTEXT:
    for i in range(16):
        if this._UIinventoryOn7[70][4 + i] == 1:
            removeImage(this._UIinventory7[70][4 + i])
        clearFiltersForImage(this._UIinventory7[70][4 + i])
        if "Blank" == save.PrinterXtra[floor(120 + i + 16 * save.NONdummies[57])]:
            this._UIinventory7[70][4 + i] = addImgInst("DropTblbg0.png")
            setFilterForImage(
                this._UIinventory7[70][4 + i],
                createBrightnessFilter(-5)
            )
        else:
            this._UIinventory7[70][4 + i] = addImgInst("DropTblbg1.png")
        attachImageToActor(this._UIinventory7[70][4
          + i], this.actor, floor(400
          + 141 * (i - 2 * floor(i / 2))
          + this._FiltersXoff), 117 + 44
          * floor(i / 2), 1)
        this._UIinventoryOn7[70][4 + i] = 1
    for i in range(16):
        if this._UIinventoryOn7[70][20 + i] == 1:
            removeImage(this._UIinventory7[70][20 + i])
        this._UIinventory7[70][20 + i] = addImgInst(save.PrinterXtra[floor(120
          + i + 16 * save.NONdummies[57])]
          + "_x1.png")
        attachImageToActor(this._UIinventory7[70][20
          + i], this.actor, floor(403
          + 141 * (i - 2 * floor(i / 2))
          + this._FiltersXoff), 120 + 44
          * floor(i / 2), 1)
        this._UIinventoryOn7[70][20 + i] = 1
    for i in range(32):
        setOrderForImage(
            this._UIinventory7[70][35 - i],
            getOrderForImage(this._UIinventory7[70][3]) + 1
        )
    this._TriggerTEXT += "h"
if "h" in this._TriggerTEXT:
    this._GenINFO[133] = []
    for index10 in range(floor(Thingies("Filterslots", 0, 0))): # walks save.PrinterXtra[120..119 + floor(Thingies("Filterslots", 0, 0))]
        this._GenINFO[133].push(save.PrinterXtra[120 + index10])
```

**Uses:** `DistanceEqn`, `RunCodeOfTypeXforThingY`, `Thingies`, `_customEvent_cardStuff`, `addImgInst`, `clearFilters`, `disableActorDrawing`, `enableActorDrawing`, `getAnimation`, `getLayerByName`, `getLayerName`, `getWidth`, `get_x`, `get_y`, `indexOf`, `moveToLayer`, `moveToTop`, `push`, `setAnimation`, `setCurrentFrame`, `setFilter`, `setX`, `setY`  
**Reads:** `CardPreset`, `Cards`, `CustomLists`, `CustomMaps`, `MonsterDefinitionsGET`, `NONdummies`, `PlayerDATABASE`, `PlayerStuff`, `PrinterXtra`, `UserInfo`  

### _customEvent_scroll7

**Tables:** `TaskUnlocks[*]`

```python
if save.MenuType == 3 and save.OptionsList[12] == 3 and this._UIinventoryOn7[32] == 1:
    if IsXYmouseWithinBounds(397, 655, 126, 473) == 1:
        this._GenINFO[27] = 1
        this._GenINFO[33] = 1
        this._GenINFO[29] = max(-1 * this._GenINFO[30][round(len(this._GenINFO[30])
          - 1)] + 338, min(this._GenINFO[29]
          + 170 * (save.NONdummies[0] - this._GenINFO[114]), 0))
        this._GenINFO[27] = 0
elif save.MenuType == 0
    and save.MenuType2 == 23
    and this._UIinventoryOn7[5] == 1
    and IsXYmouseWithinBounds(19, 730, 95, 430) == 1
    and this._GenINFO[2] == 9:
    for index in range(28):
        clearFiltersForImage(this._UIinventory7[25][index])
    this._DummyNumber = floor((getMouseX() - 19) / 102)
    if save.NONdummies[0] - this._GenINFO[114] >= 0:
        if this._GenINFO[10][floor(this._DummyNumber)] > 0:
            this._GenINFO[10][floor(this._DummyNumber)] = round(this._GenINFO[10][floor(this._DummyNumber)]
              - 1)
    elif len(CustomLists.TaskUnlocks[floor(this._DummyNumber)]) > round(4 * (this._GenINFO[10][floor(this._DummyNumber)] + 1)):
        this._GenINFO[10][floor(this._DummyNumber)] = round(this._GenINFO[10][floor(this._DummyNumber)]
          + 1)
    if this._GenINFO[4][1] >= 4 * this._GenINFO[10][floor(this._GenINFO[4][0])]
        and this._GenINFO[4][1] < 4 * (this._GenINFO[10][floor(this._GenINFO[4][0])] + 1):
        setFilterForImage(
            this._UIinventory7[25][floor(this._GenINFO[4][1]
              - 4 * this._GenINFO[10][floor(this._GenINFO[4][0])]
              + 4 * this._GenINFO[4][0])],
            createBrightnessFilter(50)
        )
    this._GenINFO[114] = save.NONdummies[0]
    this._TriggerTEXT = "EF"
    this._customEvent_TaskStuff()
this._GenINFO[114] = save.NONdummies[0]
```

**Uses:** `IsXYmouseWithinBounds`, `_customEvent_TaskStuff`  
**Reads:** `CustomLists`, `MenuType`, `MenuType2`, `NONdummies`, `OptionsList`  

### _event_

**Tables:** `AchieveOrderingz[*][*]`, `AchieveSpacing[*][0]`, `AchieveSpacing[*][1]`, `AchieveSpacing[*][2]`, `AchieveSpacing[*][3]`, `TaskDescriptions[*][*]`, `TaskShopDesc[*][*]`, `TaskShopDesc[*][*][2]`, `TaskShopDesc[*][*][3]`, `TaskShopDesc[*][*][4]`, `TaskShopDesc[*][*][5]`, `TaskShopDesc[*][*][6]`, `TaskUnlocks[*]`, `TaskUnlocks[*][*]`, `TaskUnlocks[*][*][*][0]`, `TaskUnlocks[*][*][*][1]`, `TaskUnlocks[*][*][*][2]`

```python
if this.wrapper.enabled
    and save.MenuType == 0
    and save.MenuType2 == 23
    and this._UIinventoryOn7[5] == 1:
    this._GenINFO[21] = 0
    if IsXYmouseWithinBounds(5, 956, 31, 84) == 1:
        this._DummyNumber = floor((getMouseX() - 5) / 79)
        if this._DummyNumber <= this._GenINFO[22] or this._DummyNumber == 9:
            if this._DummyNumber != 8 and this._DummyNumber != 10:
                for index in range(12):
                    if this._DummyNumber == index:
                        clearFiltersForImage(this._UIinventory7[16][index])
                    elif index != 11:
                        setFilterForImage(
                            this._UIinventory7[16][index],
                            createBrightnessFilter(-30)
                        )
                if this._DummyNumber == 6:
                    this._GenINFO[123] = 0
                this._GenINFO[2] = this._DummyNumber
        elif this._DummyNumber == 11:
            save.MenuType = 0
            save.MenuType2 = 0
    elif IsXYmouseWithinBounds(20, 911, 137, 420) == 1
        and this._GenINFO[6] == 0
        and this._GenINFO[123] == 0
        and this._GenINFO[2] <= 7:
        this._DummyNumber = round(
            floor((getMouseX() - 20) / 305) + 3
            * floor((getMouseY() - 137) / 101)
        )
        if this._GenINFO[2] == 1 and this._DummyNumber == 3:
            save.OptionsListAccount[19] = "none.|"
        this._DummyList = if this._DummyNumber < 8
            then CustomLists.TaskDescriptions[floor(this._GenINFO[2])][floor(this._DummyNumber)]
            else CustomLists.TaskDescriptions[floor(this._GenINFO[2])][floor(8
              + save.Tasks[5][floor(this._GenINFO[2])])]
        this._DummyNumber2 = if this._DummyNumber < 8 then this._DummyList[floor(5
          + save.Tasks[1][floor(this._GenINFO[2])][floor(this._DummyNumber)])] else this._DummyList[5]
        if (this._DummyNumber != 8 and 5 + save.Tasks[1][floor(this._GenINFO[2])][floor(this._DummyNumber)] < len(this._DummyList) or this._DummyNumber == 8 and save.Tasks[1][floor(this._GenINFO[2])][floor(this._DummyNumber)] != 1)
            and save.Tasks[0][floor(this._GenINFO[2])][floor(this._DummyNumber)] >= this._DummyNumber2:
            this._DummyText = str(this._DummyList[4])
            this._DummyList3 = this._DummyText.split("|")
            if this._DummyList3[1] == 1:
                save.Tasks[0][floor(this._GenINFO[2])][floor(this._DummyNumber)] = 0
            save.Tasks[4][0] = round(save.Tasks[4][0]
              + floor(this._DummyList[3]
              + (this._GenINFO[2] + 1) * save.Tasks[1][floor(this._GenINFO[2])][floor(this._DummyNumber)]))
            if this._DummyNumber != 8:
                save.Tasks[4][floor(this._GenINFO[2]
                  + 1)] = round(save.Tasks[4][floor(this._GenINFO[2] + 1)]
                  + TaskStuff("MeritsGiven", save.Tasks[1][floor(this._GenINFO[2])][floor(this._DummyNumber)], "0"))
            save.Tasks[1][floor(this._GenINFO[2])][floor(this._DummyNumber)] += 1
            this._TriggerTEXT = "AB"
            this._customEvent_TaskStuff()
    elif IsXYmouseWithinBounds(793, 930, 91, 137) == 1
        and this._GenINFO[6] == 0
        and this._GenINFO[123] == 0
        and this._GenINFO[2] <= 7:
        this._GenINFO[6] = 1
    elif IsXYmouseWithinBounds(33, 163, 89, 138) == 1
        and this._GenINFO[123] == 0
        and this._GenINFO[6] == 0
        and this._GenINFO[2] <= 7:
        if this._GenINFO[2] < 6:
            this._GenINFO[123] = 1
    elif IsXYmouseWithinBounds(442, 919, 141, 468) == 1
        and this._GenINFO[6] == 1
        and this._GenINFO[2] <= 7:
        for index2 in range(floor(this._GenINFO[19][floor(this._GenINFO[2])])):
            if IsXYmouseWithinBounds(442 + 387 * (index2 - 2 * floor(index2 / 2)), 387 * (index2 - 2 * floor(index2 / 2)) + 532, 141 + 90 * floor(index2 / 2), 90 * floor(index2 / 2) + 169) == 1:
                if save.OptionsListAccount[34] == 0:
                    this._DummyList = CustomLists.TaskShopDesc[floor(this._GenINFO[2])][index2]
                    if save.Tasks[4][floor(this._GenINFO[2] + 1)] >= this._DummyList[6]
                        and save.Tasks[2][floor(this._GenINFO[2])][index2] < this._DummyList[5]
                        and (this._DummyList[2] == 0 or save.Tasks[1][floor(this._GenINFO[2])][floor(this._DummyList[3])] >= round(this._DummyList[4] + save.Tasks[2][floor(this._GenINFO[2])][index2])):
                        this._TriggerNUM = index2
                        this._customEvent_TaskShopPurchase()
                        save.Tasks[4][floor(this._GenINFO[2]
                          + 1)] = round(save.Tasks[4][floor(this._GenINFO[2] + 1)]
                          - CustomLists.TaskShopDesc[floor(this._GenINFO[2])][index2][6])
                        save.Tasks[2][floor(this._GenINFO[2])][index2] = round(save.Tasks[2][floor(this._GenINFO[2])][index2]
                          + 1)
                        this._TriggerTEXT = "CD"
                        this._customEvent_TaskStuff()
                else:
                    save.PopupType = 143
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40),
                        getMouseX(),
                        getMouseY(), 0
                    )
    elif IsXYmouseWithinBounds(33, 163, 89, 138) == 1
        and this._GenINFO[6] == 1
        and this._GenINFO[2] <= 7:
        this._GenINFO[6] = 0
    elif IsXYmouseWithinBounds(33, 163, 89, 138) == 1
        and this._GenINFO[123] == 1
        and this._GenINFO[2] <= 7:
        this._GenINFO[123] = 0
    elif IsXYmouseWithinBounds(19, 730, 95, 430) == 1 and this._GenINFO[2] == 9:
        this._DummyNumber = floor((getMouseX() - 19) / 100)
        this._DummyNumber2 = floor((getMouseY() - 95) / 86)
        if TaskStuff("UnlockColumnsOpened", 0, "0") >= this._DummyNumber + 1:
            for index3 in range(28):
                clearFiltersForImage(this._UIinventory7[25][index3])
            if this._DummyNumber == this._GenINFO[4][0]
                and round(this._DummyNumber2 + 4 * this._GenINFO[10][floor(this._DummyNumber)]) == this._GenINFO[4][1]:
                this._GenINFO[4][0] = -1
                this._GenINFO[4][1] = -1
            else:
                this._GenINFO[4][0] = this._DummyNumber
                this._GenINFO[4][1] = round(this._DummyNumber2
                  + 4 * this._GenINFO[10][floor(this._DummyNumber)])
                setFilterForImage(
                    this._UIinventory7[25][floor(4
                      * this._DummyNumber + this._DummyNumber2)],
                    createBrightnessFilter(50)
                )
        this._TriggerTEXT = "EF"
        this._customEvent_TaskStuff()
    elif IsXYmouseWithinBounds(19, 730, 430, 465) == 1 and this._GenINFO[2] == 9:
        for index4 in range(28):
            clearFiltersForImage(this._UIinventory7[25][index4])
        this._DummyNumber = floor((getMouseX() - 19) / 102)
        if getMouseX() - 19 - 102 * floor((getMouseX() - 19) / 102) < 54:
            if this._GenINFO[10][floor(this._DummyNumber)] > 0:
                this._GenINFO[10][floor(this._DummyNumber)] = round(this._GenINFO[10][floor(this._DummyNumber)]
                  - 1)
        elif len(CustomLists.TaskUnlocks[floor(this._DummyNumber)]) > round(4 * (this._GenINFO[10][floor(this._DummyNumber)] + 1)):
            this._GenINFO[10][floor(this._DummyNumber)] = round(this._GenINFO[10][floor(this._DummyNumber)]
              + 1)
        if this._GenINFO[4][1] >= 4 * this._GenINFO[10][floor(this._GenINFO[4][0])]
            and this._GenINFO[4][1] < 4 * (this._GenINFO[10][floor(this._GenINFO[4][0])] + 1):
            setFilterForImage(
                this._UIinventory7[25][floor(this._GenINFO[4][1]
                  - 4 * this._GenINFO[10][floor(this._GenINFO[4][0])]
                  + 4 * this._GenINFO[4][0])],
                createBrightnessFilter(50)
            )
        this._TriggerTEXT = "EF"
        this._customEvent_TaskStuff()
    elif IsXYmouseWithinBounds(792, 889, 336, 387) == 1
        and this._GenINFO[2] == 9
        and this._GenINFO[4][1] != -1:
        this._DummyList = CustomLists.TaskUnlocks[floor(this._GenINFO[4][0])][floor(this._GenINFO[4][1])]
        if TaskStuff("AvailableUnlocks", 0, "0") >= 1
            and save.Tasks[3][floor(this._GenINFO[4][0])][floor(this._GenINFO[4][1])] == 0:
            if save.OptionsListAccount[34] == 0:
                for index5 in range(len(this._DummyList)):
                    if "PremiumGem" == this._DummyList[index5][0]:
                        save.GemsOwned = round(save.GemsOwned
                          + this._DummyList[index5][1])
                        save.PixelHelperActor[8].ActorEvents_481._GenINFO[26] = save.GemsOwned
                    else:
                        save.AnvilCraftStatus[floor(this._DummyList[index5][1])][floor(this._DummyList[index5][2])] = 0
                save.Tasks[3][floor(this._GenINFO[4][0])][floor(this._GenINFO[4][1])] = 1
                this._TriggerTEXT = "EF"
                this._customEvent_TaskStuff()
            else:
                save.PopupType = 143
                save.DummyNumber = 0
                createRecycledActor(
                    getActorType(40),
                    getMouseX(),
                    getMouseY(), 0
                )
    elif IsXYmouseWithinBounds(750, 927, 172, 250) == 1
        and this._GenINFO[2] == 9
        and this._GenINFO[4][1] != -1:
        this._DummyNumber = floor((getMouseX() - 750) / 93)
        this._DummyList = CustomLists.TaskUnlocks[floor(this._GenINFO[4][0])][floor(this._GenINFO[4][1])]
        if len(this._DummyList) > this._DummyNumber:
            if save.ShowItemDescriptionBox == 0:
                save.ShowItemDescriptionBox = 1
                save.ItemToDisplayStats = str(this._DummyList[floor(this._DummyNumber)][0])
                save.ItemMapToDisplayStats = new StringMap()
            save.ItemMapToDisplayStats.SuperFunItemDisplayType = "TaskUnlock"
            this._GenINFO[21] = 1
    elif this._GenINFO[123] == 1
        and this._GenINFO[2] >= 0
        and this._GenINFO[2] <= this._GenINFO[22]
        and IsXYmouseWithinBounds(229, 229 + CustomLists.AchieveSpacing[floor(this._GenINFO[2])][0] * CustomLists.AchieveSpacing[floor(this._GenINFO[2])][3], 109, 442) == 1:
        this._DummyNumber = round(
            70 * this._GenINFO[2]
            + max(
                0,
                min(
                    CustomLists.AchieveSpacing[floor(this._GenINFO[2])][2],
                    CustomLists.AchieveOrderingz[floor(this._GenINFO[2])][floor(floor((getMouseX()
                      - 229) / CustomLists.AchieveSpacing[floor(this._GenINFO[2])][0])
                      + floor((getMouseY() - 109)
                      / CustomLists.AchieveSpacing[floor(this._GenINFO[2])][1])
                      * CustomLists.AchieveSpacing[floor(this._GenINFO[2])][3])]
                )
            )
        )
        this._GenINFO[125] = if this._GenINFO[125] == this._DummyNumber then -1 else this._DummyNumber
```

**Uses:** `IsXYmouseWithinBounds`, `TaskStuff`, `_customEvent_TaskShopPurchase`, `_customEvent_TaskStuff`, `split`  
**Reads:** `AnvilCraftStatus`, `CustomLists`, `DummyNumber`, `GemsOwned`, `ItemMapToDisplayStats`, `ItemToDisplayStats`, `MenuType`, `MenuType2`, `OptionsListAccount`, `PixelHelperActor`, `PopupType`, `ShowItemDescriptionBox`, `Tasks`  

### _event_2

**Inputs:** `graphics`, `t`, `i`

**Tables:** `AchSteam2Reg`, `RegAchieves[*][0]`, `RegAchieves[*][1]`, `RegAchieves[*][2]`, `RegAchieves[*][3]`, `SteamAchieves[*][0]`, `TaskDescriptions[*][*]`, `TaskDescriptions[*][*][0]`, `TaskShopDesc[*][*]`, `TaskShopDesc[*][*][0]`, `TaskShopDesc[*][*][11]`, `TaskShopDesc[*][*][1]`, `TaskShopDesc[*][*][2]`, `TaskShopDesc[*][*][3]`, `TaskShopDesc[*][*][4]`, `TaskShopDesc[*][*][5]`, `TaskShopDesc[*][*][6]`, `TaskShopDesc[*][*][9]`, `TaskUnlocks[*][*]`, `TaskUnlocks[*][*][0][0]`, `TaskUnlocks[*][*][0][1]`, `TaskUnlocks[*][*][1][0]`, `TaskUnlocks[*][*][1][1]`

```python
Tasks_entry2 = save.Tasks[0][floor(this._GenINFO[2])][floor(this._DummyRepeatIndex)]
Tasks_entry = save.Tasks[1][floor(this._GenINFO[2])][floor(this._DummyRepeatIndex)]
if this.wrapper.enabled
    and save.MenuType == 0
    and save.MenuType2 == 23
    and this._UIinventoryOn7[5] == 1:
    if TaskStuff("RecipesUnlockedNUM", 0, "0") < 5
        and TaskStuff("AvailableUnlocks", 0, "0") > 0:
        graphics.setFont(getFont(544))
        graphics.alpha = round(55 + 45 * SinTime(1)) / 100
        graphics.drawString("k", 529, 39)
        graphics.alpha = 1
    if this._GenINFO[2] < 8:
        if this._GenINFO[6] == 0 and this._GenINFO[123] == 0:
            graphics.setFont(getFont(496))
            if this._GenINFO[2] == 0:
                this._DummyText = "i"
            elif this._GenINFO[2] == 1:
                this._DummyText = "j"
            elif this._GenINFO[2] == 2:
                this._DummyText = "k"
            elif this._GenINFO[2] == 3:
                this._DummyText = "~"
            elif this._GenINFO[2] == 4:
                this._DummyText = "l"
            elif this._GenINFO[2] == 5:
                this._DummyText = "?"
            elif this._GenINFO[2] == 6:
                this._DummyText = "術"
            graphics.drawString(this._DummyText, 16, 88)
            graphics.setFont(getFont(316))
            for i in range(9):
                this._DummyRepeatIndex = i
                this._DummyList = if i < 8
                    then CustomLists.TaskDescriptions[floor(this._GenINFO[2])][i]
                    else CustomLists.TaskDescriptions[floor(this._GenINFO[2])][floor(8
                      + save.Tasks[5][floor(this._GenINFO[2])])]
                graphics.setFont(getFont(319))
                this._DummyText = str(this._DummyList[0])
                this._DummyNumber2 = Tasks_entry
                if i < 8:
                    if 5 + Tasks_entry < len(this._DummyList):
                        this._DummyText += "temp"
                          + round(min(this._DummyNumber2 + 1, 10))
                    else:
                        this._DummyText += "*"
                graphics.drawString(
                    this._DummyText,
                    round(max(84, 187 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2) + 305
                      * (i - 3 * floor(i / 3))), 154
                      + 101 * floor(i / 3)
                )
                this._DummyNumber2 = if this._DummyRepeatIndex < 8 then this._DummyList[floor(5
                  + Tasks_entry)] else this._DummyList[5]
                graphics.setFont(getFont(316))
                this._DummyText = str(this._DummyList[1])
                this._fonto = getFont(75)
                this._DummyList2 = []
                this._DummyList2.push(266)
                this._DummyList2.push(0)
                this._DummyList2.push("")
                this._DummyList2.push(this._fonto)
                this._DummyText = StringTools.replace(this._DummyText, "{", str(NotateNumber(this._DummyNumber2, "Big")))
                if "Blank420q" != this._DummyList[2]:
                    this._DummyText = StringTools.replace(this._DummyText, "}", str(str(this._DummyList[2]).split("|")[floor(Tasks_entry)]))
                if not (5 + Tasks_entry < len(this._DummyList)
                    or this._DummyRepeatIndex == 8):
                    this._DummyText = str(str(this._DummyList[4]).split("|")[2])
                    if "{" in this._DummyText:
                        this._DummyNumber2 = Tasks_entry2
                        this._DummyText = StringTools.replace(this._DummyText, "{", str(NotateNumber(this._DummyNumber2, "Big")))
                this._DummyList2 = linesofText(this._DummyText, this._DummyList2)
                if this._DummyRepeatIndex == 8 and Tasks_entry == 1:
                    this._DummyList2 = []
                    this._DummyList2.push("You_did_it_gamer!_You_did_the_thing,_woo!")
                    this._DummyList2.push(
                        "New_Daily_Task_in_"
                        + TimerDisplay(save.TimeAway.ShopRestock)
                    )
                for index in range(len(this._DummyList2)):
                    this._DummyText = str(this._DummyList2[index])
                    graphics.drawString(this._DummyText, round(39
                      + 305 * (this._DummyRepeatIndex
                      - 3 * floor(this._DummyRepeatIndex / 3))), 175
                      + 15 * index + 101 * floor(this._DummyRepeatIndex
                      / 3))
                if this._DummyRepeatIndex != 8
                    and 5 + Tasks_entry < len(this._DummyList)
                    or this._DummyRepeatIndex == 8
                    and Tasks_entry == 0:
                    this._DummyText = NotateNumber(min(Tasks_entry2, this._DummyNumber2), "Big")
                      + ("/" + NotateNumber(this._DummyNumber2, "Big"))
                    graphics.drawString(this._DummyText, round(39
                      + 305 * (i - 3 * floor(i / 3))), 211
                      + 101 * floor(i / 3))
                    if Tasks_entry2 >= this._DummyNumber2:
                        graphics.setFont(getFont(137))
                        graphics.drawString("Tap_to_Complete!", round(118
                          + 305 * (i - 3 * floor(i / 3))), 210
                          + 101 * floor(i / 3))
                        graphics.setFont(getFont(316))
                    this._DummyNumber = 0
                    for index2 in range(4):
                        this._DummyText = if index2 == 0 then if this._DummyRepeatIndex < 8
                            then str(NotateNumber(TaskStuff("MeritsGiven", Tasks_entry, "0"), "Big"))
                            else str(NotateNumber(0, "Big")) else if index2 == 1 then str(this._GenINFO[17][floor(this._GenINFO[2])]) else if index2 == 2
                            then str(NotateNumber(floor(this._DummyList[3]
                              + (1 + this._GenINFO[2])
                              * Tasks_entry), "Big")) else "^"
                        this._DummyNumber += graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE
                        graphics.drawString(this._DummyText, round(306
                          + 305 * (this._DummyRepeatIndex
                          - 3 * floor(this._DummyRepeatIndex / 3))
                          - this._DummyNumber), 211
                          - 5 * (index2 - 2 * floor(index2
                          / 2)) + 101 * floor(this._DummyRepeatIndex
                          / 3))
        elif this._GenINFO[6] == 1:
            graphics.setFont(getFont(318))
            if this._GenINFO[2] == 4:
                graphics.drawString("*", 41, 287)
            else:
                graphics.drawString(str(this._GenINFO[17][floor(this._GenINFO[2])]), 41, 287)
            graphics.setFont(getFont(259))
            graphics.drawString(
                str(round(save.Tasks[4][floor(this._GenINFO[2] + 1)])), 74, 305
            )
            for index3 in range(floor(this._GenINFO[19][floor(this._GenINFO[2])])):
                Tasks_entry = save.Tasks[2][floor(this._GenINFO[2])][index3]
                graphics.setFont(getFont(316))
                this._DummyRepeatIndex = index3
                this._DummyList = CustomLists.TaskShopDesc[floor(this._GenINFO[2])][index3]
                this._DummyText = str(this._DummyList[0])
                if "Blank420q" != this._DummyList[9]:
                    this._DummyText = StringTools.replace(this._DummyText, "}", str(str(this._DummyList[9]).split("|")[floor(save.Tasks[2][floor(this._GenINFO[2])][floor(this._DummyRepeatIndex)])]))
                this._DummyText = StringTools.replace(this._DummyText, "{", str(this._DummyList[11]
                  * save.Tasks[2][floor(this._GenINFO[2])][floor(this._DummyRepeatIndex)]))
                graphics.drawString(this._DummyText, round(269
                  + 387 * (index3 - 2 * floor(index3 / 2))), 113
                  + 90 * floor(index3 / 2))
                if this._DummyList[2] == 0:
                    this._DummyText = str(this._DummyList[1])
                else:
                    this._DummyText = "\\Complete_"
                      + CustomLists.TaskDescriptions[floor(this._GenINFO[2])][floor(this._DummyList[3])][0]
                      + "temp" + round(this._DummyList[4] + Tasks_entry)
                      + "temp"
                    if save.Tasks[1][floor(this._GenINFO[2])][floor(this._DummyList[3])] >= round(this._DummyList[4] + Tasks_entry):
                        graphics.setFont(getFont(137))
                    else:
                        graphics.setFont(getFont(315))
                graphics.drawString(this._DummyText, round(269
                  + 387 * (index3 - 2 * floor(index3 / 2))), 128
                  + 90 * floor(index3 / 2))
                graphics.setFont(getFont(316))
                this._DummyText = "Purchases:" + Tasks_entry + "/" + this._DummyList[5]
                graphics.drawString(this._DummyText, round(269
                  + 387 * (index3 - 2 * floor(index3 / 2))), 154
                  + 90 * floor(index3 / 2))
                this._DummyNumber = 0
                this._DummyText = str(NotateNumber(this._DummyList[6], "Big"))
                this._DummyNumber += graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE
                graphics.drawString(this._DummyText, round(527
                  + 387 * (this._DummyRepeatIndex
                  - 2 * floor(this._DummyRepeatIndex / 2))
                  - this._DummyNumber), 150
                  + 90 * floor(this._DummyRepeatIndex
                  / 2))
                this._DummyText = str(this._GenINFO[17][floor(this._GenINFO[2])])
                this._DummyNumber += graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE
                graphics.drawString(this._DummyText, round(527
                  + 387 * (this._DummyRepeatIndex
                  - 2 * floor(this._DummyRepeatIndex / 2))
                  - this._DummyNumber), 145
                  + 90 * floor(this._DummyRepeatIndex
                  / 2))
        elif this._GenINFO[123] == 1:
            if this._GenINFO[125] == -1:
                graphics.setFont(getFont(472))
                this._DummyText = "Select_Achievement"
                graphics.drawString(
                    this._DummyText,
                    round(115 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 222
                )
            else:
                graphics.setFont(getFont(472))
                this._DummyText = str(CustomLists.RegAchieves[floor(this._GenINFO[125])][0])
                graphics.drawString(
                    this._DummyText,
                    round(115 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 222
                )
                graphics.setFont(getFont(75))
                this._fonto = getFont(75)
                this._DummyList = []
                this._DummyList.push(140)
                this._DummyList.push(1)
                this._DummyList.push("")
                this._DummyList.push(this._fonto)
                this._DummyText = StringTools.replace(
                    str(CustomLists.RegAchieves[floor(this._GenINFO[125])][2]), "{",
                    str(CustomLists.RegAchieves[floor(this._GenINFO[125])][1])
                )
                this._DummyList = linesofText(this._DummyText, this._DummyList)
                if save.AchieveReg[floor(this._GenINFO[125])] > -0.5:
                    if CustomLists.RegAchieves[floor(this._GenINFO[125])][1] > 2.5:
                        this._DummyList.push("Progress:"
                          + save.AchieveReg[floor(this._GenINFO[125])])
                    elif this._GenINFO[125] in CustomLists.AchSteam2Reg
                        and CustomLists.SteamAchieves[CustomLists.AchSteam2Reg.indexOf(this._GenINFO[125])][0] > 2.5:
                        this._DummyList.push(
                            "Progress:"
                            + save.SteamAchieve[CustomLists.AchSteam2Reg.indexOf(this._GenINFO[125])]
                        )
                for i in range(len(this._DummyList)):
                    graphics.drawString(str(this._DummyList[i]), 42, round(243
                      + 16 * i))
                graphics.setFont(getFont(472))
                this._DummyText = "Rewards"
                graphics.drawString(
                    this._DummyText,
                    round(115 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 355
                )
                graphics.setFont(getFont(75))
                this._DummyText = str(CustomLists.RegAchieves[floor(this._GenINFO[125])][3])
                this._DummyList = this._DummyText.split("&")
                for i in range(len(this._DummyList)):
                    graphics.drawString(str(this._DummyList[i]), 42, round(379
                      + 16 * i))
                    if str(this._DummyList[i]).startswith("*STEAM_EX"):
                        graphics.setFont(getFont(544))
                        graphics.drawString("-", 41, 170)
                    graphics.setFont(getFont(75))
    else:
        graphics.setFont(getFont(75))
        for i in range(6):
            this._DummyNumber = round(this._GenINFO[20][i]
              - TaskStuff("RecipesUnlockedNUM", 0, "0"))
            if this._DummyNumber > 0:
                if not (this._GenINFO[21] == 1 and i > 2):
                    graphics.drawString(str(this._DummyNumber), round(180
                      + 102 * i), 245)
            elif save.CurrenciesOwned.AnvilTabsOwned < i + 2:
                graphics.drawString("0", round(180 + 102 * i), 245)
                graphics.drawString("Unlock_Anvil", round(130 + 102 * i), 315)
                graphics.drawString("Tab_"
                  + (i + 2) + "_First", round(131 + 102 * i), 328)
        this._DummyText = "Available_Unlocks:" + TaskStuff("AvailableUnlocks", 0, "0")
        graphics.drawString(
            this._DummyText,
            round(865 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 402
        )
        this._DummyText = NotateNumber(save.Tasks[4][0], "Big")
          + ("/" + NotateNumber(TaskStuff("TaskPointREQ", 0, "0"), "Big"))
        graphics.drawString(
            this._DummyText,
            round(865 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 431
        )
        if this._GenINFO[4][1] == -1:
            this._DummyNumber = 143
            t = 0
            while t < 9:
                i = t
                t += 1
                if i == 0:
                    this._DummyText = "*Earn_PTS_by_completing_Tasks!"
                elif i == 1:
                    this._DummyText = "*Get_enough_PTS,_and_you_can"
                    this._DummyNumber += 24
                elif i == 2:
                    this._DummyText = "@@@unlock_another_recipe."
                    this._DummyNumber += 15
                elif i == 3:
                    this._DummyText = "*PTS_never_go_down,_the_REQ"
                    this._DummyNumber += 24
                elif i == 4:
                    this._DummyText = "@@@for_another_Unlock_just"
                    this._DummyNumber += 15
                elif i == 5:
                    this._DummyText = "@@@keeps_increasing!"
                    this._DummyNumber += 15
                elif i == 6:
                    this._DummyText = "*You'll_be_able_to_unlock"
                    this._DummyNumber += 24
                elif i == 7:
                    this._DummyText = "@@@every_recipe_eventually!"
                    this._DummyNumber += 15
                elif i == 8:
                    this._DummyText = "_Select_an_item_to_see_its_info!"
                    this._DummyNumber += 99
                graphics.drawString(this._DummyText, 746, this._DummyNumber)
        else:
            this._DummyNumber = 143
            t = 0
            while t < 4:
                i = t
                t += 1
                if i == 0:
                    this._DummyText = "This_selection_includes_the"
                elif i == 1:
                    this._DummyText = "following_item_recipes:"
                    this._DummyNumber += 15
                elif i == 2:
                    n = save.ItemDefinitionsGET
                    s = str(CustomLists.TaskUnlocks[floor(this._GenINFO[4][0])][floor(this._GenINFO[4][1])][0][0])
                    this._DummyText = "*" + StringTools.replace(str(n[s].displayName), "|", "temp")
                    this._DummyNumber += 100
                    if len(this._DummyText) > 28:
                        this._DummyText = this._DummyText.substring(0, 27) + "..."
                    if "PremiumGem" == CustomLists.TaskUnlocks[floor(this._GenINFO[4][0])][floor(this._GenINFO[4][1])][0][0]:
                        this._DummyText = StringTools.replace(this._DummyText, "*", "*"
                          + CustomLists.TaskUnlocks[floor(this._GenINFO[4][0])][floor(this._GenINFO[4][1])][0][1]
                          + "temp") + "s"
                elif i == 3:
                    if len(CustomLists.TaskUnlocks[floor(this._GenINFO[4][0])][floor(this._GenINFO[4][1])]) != 2:
                        this._DummyText = "temp"
                    else:
                        n = save.ItemDefinitionsGET
                        s = str(CustomLists.TaskUnlocks[floor(this._GenINFO[4][0])][floor(this._GenINFO[4][1])][1][0])
                        this._DummyText = "*" + StringTools.replace(str(n[s].displayName), "|", "temp")
                        if "PremiumGem" == CustomLists.TaskUnlocks[floor(this._GenINFO[4][0])][floor(this._GenINFO[4][1])][1][0]:
                            this._DummyText = StringTools.replace(this._DummyText, "*", "*"
                              + CustomLists.TaskUnlocks[floor(this._GenINFO[4][0])][floor(this._GenINFO[4][1])][1][1]
                              + "temp") + "s"
                    this._DummyNumber += 17
                    if len(this._DummyText) > 28:
                        this._DummyText = this._DummyText.substring(0, 27) + "..."
                if "PremiumGem" == CustomLists.TaskUnlocks[floor(this._GenINFO[4][0])][floor(this._GenINFO[4][1])][0][0]:
                    if i == 0:
                        this._DummyNumber = 143
                        this._DummyText = "This_selection_will_instantly"
                    elif i == 1:
                        this._DummyNumber = 143
                        this._DummyText = "give_your_account_gems:"
                        this._DummyNumber += 15
                    graphics.setFont(getFont(295))
                    graphics.drawString(".", 743, 272)
                    graphics.setFont(getFont(75))
                if Language() >= 2:
                    graphics.setFont(LANGUAGEfont())
                graphics.drawString(this._DummyText, 746, this._DummyNumber)
            graphics.setFont(getFont(295))
            if save.Tasks[3][floor(this._GenINFO[4][0])][floor(this._GenINFO[4][1])] == 1:
                this._DummyText = "i"
            elif TaskStuff("AvailableUnlocks", 0, "0") >= 1:
                this._DummyText = "g"
            else:
                this._DummyText = "h"
            graphics.drawString(this._DummyText, 799, 341)
```

**Uses:** `LANGUAGEfont`, `Language`, `NotateNumber`, `SinTime`, `TaskStuff`, `TimerDisplay`, `drawString`, `getTextWidth`, `indexOf`, `linesofText`, `push`, `setFont`, `split`, `substring`  
**Reads:** `AchieveReg`, `CurrenciesOwned`, `CustomLists`, `ItemDefinitionsGET`, `MenuType`, `MenuType2`, `SteamAchieve`, `Tasks`, `TimeAway`  

### _event_3

**Inputs:** `graphics`, `t`, `i`

**Tables:** `CardBonusDesc[*][*]`, `CardSets`, `CardSets[*][0]`, `CardSets[*][1]`, `CardStuff`, `CardsHideStats`, `MapAFKtarget`, `MapDetails[*][0][0]`, `NinjaInfo[30]`

```python
Cards_entry = save.Cards[0][str(this._GenINFO[23])]
MonsterDefinitionsGET_entry = save.MonsterDefinitionsGET[str(this._GenINFO[23])]
MonsterDrops_entry2 = CustomMaps.MonsterDrops[str(this._GenINFO[23])][0][2]
MonsterDrops_entry = CustomMaps.MonsterDrops[str(this._GenINFO[23])][0][0]
if this.wrapper.enabled
    and save.MenuType == 3
    and save.OptionsList[12] == 3
    and this._UIinventoryOn7[32] == 1:
    if this._UIinventoryOn7[41] == 1:
        if save.Lv0[0] > 29:
            t = true
        else:
            n = save.PlayerDATABASE
            t = n[str(save.GetPlayersUsernames[0])].Lv0[0] > 29
        if t:
            graphics.setFont(getFont(496))
            graphics.drawString("%", 680, 207)
            t = 0
            while t < 7:
                i = t
                t += 1
                if i < this._GenINFO[122]:
                    if i != save.PlayerStuff[2]:
                        graphics.drawString("#", 686 + 36 * i, 222)
                else:
                    graphics.drawString("$", 686 + 36 * i, 222)
    if this._GenINFO[109] == 1:
        graphics.setFont(getFont(109))
        this._DummyList = Utils.mapToList(
            cache.DNSM.CardBonusS_old, "keys"
        )
        t = 0
        while t < 10:
            i = t
            t += 1
            if i < len(this._DummyList) and 405 + this._CardSetXoff < 120:
                if cache.DNSM.CardBonusS[str(this._DummyList[i])] < 100:
                    this._DummyText = StringTools.replace(str(this._DummyList[i]), "{", str(floor(10
                      * cache.DNSM.CardBonusS[str(this._DummyList[i])])
                      / 10))
                else:
                    this._DummyText = StringTools.replace(str(this._DummyList[i]), "{", str(floor(cache.DNSM.CardBonusS[str(this._DummyList[i])])))
                graphics.drawString(this._DummyText, 405
                  + this._CardSetXoff, 122 + 19
                  * i)
        for i in range(3):
            if round(i + 3 * this._GenINFO[111]) < len(CustomLists.CardStuff):
                graphics.setFont(getFont(109))
                if 406 + this._CardSetXoff < 210:
                    this._DummyText = "+" + StringTools.replace(
                        str(CustomLists.CardSets[floor(i
                          + 3 * this._GenINFO[111])][0]), "{",
                        str(round(this._GenINFO[113][floor(i
                          + 3 * this._GenINFO[111])][3]
                          * CustomLists.CardSets[floor(i
                          + 3 * this._GenINFO[111])][1]))
                    )
                    graphics.drawString(this._DummyText, 406
                      + this._CardSetXoff, 342
                      + 46 * i)
                graphics.setFont(getFont(319))
                if 648 + this._CardSetXoff < 348:
                    if this._GenINFO[113][floor(i + 3 * this._GenINFO[111])][3] == 6:
                        graphics.setFont(getFont(244))
                    elif this._GenINFO[113][floor(i + 3 * this._GenINFO[111])][3] == 5:
                        graphics.setFont(getFont(74))
                    elif this._GenINFO[113][floor(i + 3 * this._GenINFO[111])][3] == 4:
                        graphics.setFont(getFont(564))
                    elif this._GenINFO[113][floor(i + 3 * this._GenINFO[111])][3] == 3:
                        graphics.setFont(getFont(324))
                    elif this._GenINFO[113][floor(i + 3 * this._GenINFO[111])][3] == 2:
                        graphics.setFont(getFont(323))
                    elif this._GenINFO[113][floor(i + 3 * this._GenINFO[111])][3] == 1:
                        graphics.setFont(getFont(322))
                    this._DummyNumber = this._GenINFO[113][floor(i
                      + 3 * this._GenINFO[111])][4]
                    if round(this._GenINFO[113][floor(i + 3 * this._GenINFO[111])][4]) == round(this._GenINFO[113][floor(i + 3 * this._GenINFO[111])][5]):
                        this._DummyText = "MAX"
                    else:
                        this._DummyText = round(this._GenINFO[113][floor(i
                          + 3 * this._GenINFO[111])][4])
                          + "]" + this._GenINFO[113][floor(i
                          + 3 * this._GenINFO[111])][5]
                    graphics.drawString(
                        this._DummyText,
                        round(650 + this._CardSetXoff
                          - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2), 344
                          + 46 * i
                    )
        graphics.setFont(getFont(33))
        for i in range(ceil(len(CustomLists.CardSets) / 3)):
            if 660 + this._CardSetXoff < 368:
                if i == 0:
                    graphics.drawString("<", 400 + this._CardSetXoff, 451)
                    graphics.drawString(">", 660 + this._CardSetXoff, 451)
                    graphics.setFont(getFont(318))
                this._DummyText = if i == this._GenINFO[111] then "y" else "z"
                graphics.drawString(
                    this._DummyText, 220 + 20 * i - 10
                    * ceil(len(CustomLists.CardSets) / 3), 453
                )
    if this._GenINFO[109] == 2:
        graphics.setFont(getFont(33))
        if save.NONdummies[57] > 0 and 401 + this._FiltersXoff < 380:
            graphics.drawString("<", 401 + this._FiltersXoff, 90)
        if save.NONdummies[57] < round(Thingies("Filterslots", 0, 0) / 16 - 1)
            and 658 + this._FiltersXoff < 380:
            graphics.drawString(">", 658 + this._FiltersXoff, 90)
        for index in range(16):
            graphics.setFont(getFont(75))
            if Language() >= 2:
                graphics.setFont(LANGUAGEfont())
            n = save.ItemDefinitionsGET
            this._DummyText = str(n[str(save.PrinterXtra[floor(120
              + index + 16 * save.NONdummies[57])])].displayName)
            if "Blank" == save.PrinterXtra[floor(120 + index + 16 * save.NONdummies[57])]:
                this._DummyText = "temp"
            else:
                this._DummyText = StringTools.replace(this._DummyText, "|", "temp")
                if not (graphics.font.getTextWidth(this._DummyText) / Engine.SCALE < 93):
                    if Language() >= 2:
                        this._DummyText2 = this._DummyText.substring(0, floor(min(4, len(this._DummyText))))
                        for index2 in range(floor(max(len(this._DummyText) - 4, 0))):
                            if not (graphics.font.getTextWidth(this._DummyText2 + this._DummyText.charAt(index2 + 4)) / Engine.SCALE < 83):
                                this._DummyText2 += "..."
                                break
                            this._DummyText2 += this._DummyText.charAt(index2 + 4)
                    else:
                        this._DummyText2 = this._DummyText.substring(0, floor(min(11, len(this._DummyText))))
                        for index3 in range(floor(max(len(this._DummyText) - 11, 0))):
                            if not (graphics.font.getTextWidth(this._DummyText2 + this._DummyText.charAt(index3 + 11)) / Engine.SCALE < 83):
                                this._DummyText2 += "..."
                                break
                            this._DummyText2 += this._DummyText.charAt(index3 + 11)
                    this._DummyText = this._DummyText2
            if 442 + this._FiltersXoff + 141 * (index - 2 * floor(index / 2)) < 300:
                graphics.drawString(this._DummyText, 442
                  + this._FiltersXoff + 141
                  * (index - 2 * floor(index / 2)), 132
                  + 44 * floor(index / 2))
    if "Blank" != this._GenINFO[23]:
        t = 0
        while t < 9:
            i = t
            t += 1
            if i == 0:
                graphics.setFont(getFont(95))
                if Language() >= 2:
                    graphics.setFont(LANGUAGEfont())
                this._DummyText = str(MonsterDefinitionsGET_entry.Name)
                if this._GenINFO[23] in save.Compass[3]:
                    this._DummyText = "蒸" + this._DummyText
                this._DummyNumber = 673
                this._DummyNumber2 = 133
            elif i == 5:
                graphics.setFont(getFont(319))
                this._DummyText = str(this._GenINFO[44][3])
                if Language() >= 0:
                    n = CustomMaps.IDforCardBonus
                    n = keys(n)
                    s = len(n)
                    r = 0
                    while r < s:
                        temp = n[r++]
                        if CustomMaps.IDforCardBonus[str(temp)] == this._DummyText:
                            this._DummyText = str(CustomLists.CardBonusDesc[floor(Language())][floor(temp)])
                if Language() >= 2:
                    graphics.setFont(LANGUAGEfont())
                this._fonto = getFont(319)
                if Language() >= 2:
                    this._fonto = LANGUAGEfont()
                this._DummyList2 = []
                this._DummyList2.push(152)
                this._DummyList2.push(0)
                this._DummyList2.push("__")
                this._DummyList2.push(this._fonto)
                this._DummyNumber2 = RunCodeOfTypeXforThingY("CardLv", str(this._GenINFO[23]))
                  * this._GenINFO[44][4]
                this._DummyText = if this._DummyNumber2 < 10 then StringTools.replace(StringTools.replace(this._DummyText, "{", str(floor(10 * this._DummyNumber2)
                  / 10)), "+", "") else StringTools.replace(StringTools.replace(this._DummyText, "{", str(NotateNumber(this._DummyNumber2, "Big"))), "+", "")
                if str(this._GenINFO[44][3]) in this._GenINFO[128]:
                    this._DummyText += "temp(P)"
                this._DummyList2 = linesofText(this._DummyText, this._DummyList2)
                this._DummyText = "*@" + this._DummyList2[0]
                this._DummyNumber = 669
                this._DummyNumber2 = if len(this._DummyList2) > 1 then 190 else 196
                if Language() >= 2:
                    graphics.setFont(LANGUAGEfont())
                    if RunCodeOfTypeXforThingY("CardLv", str(this._GenINFO[23])) > 1:
                        this._DummyText = RunCodeOfTypeXforThingY("CardLv", str(this._GenINFO[23]))
                          + ("*@" + this._DummyList2[0])
                elif RunCodeOfTypeXforThingY("CardLv", str(this._GenINFO[23])) == 2:
                    graphics.setFont(getFont(322))
                elif RunCodeOfTypeXforThingY("CardLv", str(this._GenINFO[23])) == 3:
                    graphics.setFont(getFont(323))
                elif RunCodeOfTypeXforThingY("CardLv", str(this._GenINFO[23])) == 4:
                    graphics.setFont(getFont(324))
                elif RunCodeOfTypeXforThingY("CardLv", str(this._GenINFO[23])) == 5:
                    graphics.setFont(getFont(564))
                elif RunCodeOfTypeXforThingY("CardLv", str(this._GenINFO[23])) == 6:
                    graphics.setFont(getFont(74))
                    this._DummyText = "[@" + this._DummyList2[0]
                elif RunCodeOfTypeXforThingY("CardLv", str(this._GenINFO[23])) == 7:
                    graphics.setFont(getFont(244))
                    this._DummyText = "贷@" + this._DummyList2[0]
            elif i == 6:
                this._DummyText = if len(this._DummyList2) > 1 then str(this._DummyList2[1]) else "temp"
                this._DummyNumber = 669
                this._DummyNumber2 = 203
            elif i == 7:
                graphics.setFont(getFont(75))
                if RunCodeOfTypeXforThingY("CardLv", str(this._GenINFO[23])) < round(5 + (RiftStuff("5starCards", 0) + Spelunk("6starCards", 0, 0))):
                    if RunCodeOfTypeXforThingY("CardsTillNextLV", str(this._GenINFO[23])) + 1 > 100000000:
                        this._DummyText = NotateNumber(
                            RunCodeOfTypeXforThingY("CardsTillNextLV", str(this._GenINFO[23])), "Big"
                        ) + "_more_cards_to_Lv_Up"
                    else:
                        this._DummyText = CommaNotation(round(RunCodeOfTypeXforThingY("CardsTillNextLV", str(this._GenINFO[23]))
                          + 1)) + "_more_cards_to_Lv_Up"
                elif Cards_entry > 1000000:
                    this._DummyText = "You've_collected_"
                      + NotateNumber(Cards_entry, "Big")
                      + "_cards"
                else:
                    this._DummyText = "You've_collected_"
                      + CommaNotation(Cards_entry)
                      + "_cards"
                this._DummyNumber = 673
                this._DummyNumber2 = 219
            elif i < 5:
                if this._GenINFO[23] not in CustomLists.CardsHideStats:
                    graphics.setFont(getFont(319))
                    if i == 1:
                        this._DummyNumber4 = MonsterDefinitionsGET_entry.MonsterHPTotal
                        if this._DummyNumber4 < 1000000:
                            this._DummyText = str(CommaNotation(round(this._DummyNumber4)))
                        elif this._DummyNumber4 >= 10000000000000000000:
                            this._DummyText = str(NotateNumber(this._DummyNumber4
                              / 1000000000000000000, "Big"))
                            graphics.setFont(getFont(564))
                        else:
                            this._DummyText = str(NotateNumber(this._DummyNumber4, "Big"))
                    elif i == 2:
                        this._DummyNumber4 = MonsterDefinitionsGET_entry.Damages[0]
                        this._DummyText = if this._DummyNumber4 < 10000
                            then str(CommaNotation(round(this._DummyNumber4)))
                            else str(NotateNumber(this._DummyNumber4, "Big"))
                    elif i == 3:
                        this._DummyNumber3 = CustomLists.MapAFKtarget.indexOf(this._GenINFO[23])
                        this._DummyNumber4 = 0
                        if this._DummyNumber3 >= 0
                            and "fm_rat" != this._GenINFO[23]
                            and "fillerz" != this._GenINFO[23]
                            and "fillerz2" != this._GenINFO[23]:
                            if Summoning("GrimoireWraith", 0, 0) == 1:
                                if "COIN" == MonsterDrops_entry:
                                    this._DummyNumber4 = Summoning("GrimoireBoneQTYbase", MonsterDrops_entry2, 0)
                            elif Windwalker("CompassTempest", 0, 0) == 1:
                                if "COIN" == MonsterDrops_entry:
                                    this._DummyNumber4 = Windwalker("CompassDustQTYbase", MonsterDrops_entry2, 0)
                            elif ArcaneType("TesseractArcanist", 0, 0) == 1:
                                if "COIN" == MonsterDrops_entry:
                                    this._DummyNumber4 = ArcaneType("ArcaneTachyonQTYbase", MonsterDrops_entry2, 0)
                            else:
                                this._DummyNumber4 = CustomLists.MapDetails[floor(this._DummyNumber3)][0][0]
                                  - save.KillsLeft2Advance[floor(this._DummyNumber3)][0]
                        elif "caveB" == this._GenINFO[23]:
                            this._DummyNumber4 = save.Holes[11][28]
                        elif "caveC" == this._GenINFO[23]:
                            this._DummyNumber4 = save.Holes[11][63]
                        elif "caveD" == this._GenINFO[23]:
                            this._DummyNumber4 = save.OptionsListAccount[668]
                        elif this._GenINFO[23] in CustomLists.NinjaInfo[30 = OverkillQTY]:
                            this._DummyNumber4 = save.Ninja[105][CustomLists.NinjaInfo[30 = OverkillQTY].indexOf(this._GenINFO[23])]
                        this._DummyText = if this._DummyNumber4 < 100000
                            then str(CommaNotation(round(this._DummyNumber4)))
                            else str(NotateNumber(this._DummyNumber4, "Big"))
                    else:
                        this._DummyNumber4 = 1.5 * MonsterDefinitionsGET_entry.Defence
                        this._DummyText = if this._DummyNumber4 < 10000
                            then str(CommaNotation(round(this._DummyNumber4)))
                            else str(NotateNumber(this._DummyNumber4, "Big"))
                    this._DummyNumber = 692 + 76 * (i - 1 - 2 * floor((i - 1) / 2))
                    this._DummyNumber2 = 154 + 18 * floor((i - 1) / 2)
            elif i == 8 and this._GenINFO[23] not in CustomLists.CardsHideStats:
                if Summoning("GrimoireWraith", 0, 0) == 1:
                    graphics.setFont(getFont(318))
                    this._DummyText = "拳"
                    this._DummyNumber = 672
                    this._DummyNumber2 = 150
                    graphics.drawString(this._DummyText, this._DummyNumber, this._DummyNumber2)
                    graphics.setFont(getFont(650))
                    graphics.drawString(
                        str(["船", "般", "航", "舞"][floor(Summoning("GrimoireBoneType", MonsterDrops_entry2, 0))]), 668, 167
                    )
                elif Windwalker("CompassTempest", 0, 0) == 1:
                    graphics.setFont(getFont(318))
                    this._DummyText = "拳"
                    this._DummyNumber = 672
                    this._DummyNumber2 = 150
                    graphics.drawString(this._DummyText, this._DummyNumber, this._DummyNumber2)
                    graphics.setFont(getFont(555))
                    graphics.drawString(
                        str(["蔑", "蓬", "蒸", "蒲", "蒲"][floor(Windwalker("CompassDustType", MonsterDrops_entry2, 0))]), 668, 168
                    )
                    graphics.setFont(getFont(650))
                elif ArcaneType("TesseractArcanist", 0, 0) == 1:
                    graphics.setFont(getFont(318))
                    this._DummyText = "拳"
                    this._DummyNumber = 672
                    this._DummyNumber2 = 150
                    graphics.drawString(this._DummyText, this._DummyNumber, this._DummyNumber2)
                    graphics.setFont(getFont(650))
                    graphics.drawString(
                        str("募勝務攻棄敗".split("")[floor(ArcaneType("ArcaneTachyonType", MonsterDrops_entry2, 0))]), 664, 163
                    )
                else:
                    graphics.setFont(getFont(318))
                    this._DummyText = "."
                    this._DummyNumber = 672
                    this._DummyNumber2 = 150
                    graphics.drawString(this._DummyText, this._DummyNumber, this._DummyNumber2)
                    if "Blank" != this._GenINFO[23]:
                        n = Engine.engine
                        s = CustomLists.MapAFKtarget
                        save.DummyNumber3 = s.indexOf(this._GenINFO[23])
                        if save.DummyNumber3 >= 0:
                            save.DummyNumber4 = 0
                            if save.DummyNumber3 >= 0:
                                save.DummyNumber4 = CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                                  - save.KillsLeft2Advance[floor(save.DummyNumber3)][0]
                                n = save.PlayerDATABASE
                                n = keys(n)
                                s = len(n)
                                r = 0
                                while r < s:
                                    o = n[r++]
                                    if save.UserInfo[0] != o:
                                        save.DummyNumber4 += (
                                            CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                                            - save.PlayerDATABASE[str(o)].KillsLeft2Advance[floor(save.DummyNumber3)][0]
                                        )
                            this._DummyNumber4 = WorkbenchStuff(
                                "DeathNoteRank",
                                save.DummyNumber4, 0
                            )
                            if this._DummyNumber4 > 1:
                                graphics.setFont(getFont(6))
                                this._DummyText = str(save.Number2Letter[floor(max(5, round(this._DummyNumber4 - 1 - floor(this._DummyNumber4 / 7) - 2 * floor(this._DummyNumber4 / 10) + 4)))])
                                if this._DummyNumber4 == 20:
                                    this._DummyText = str(save.Number2Letter[11])
                                graphics.drawString(this._DummyText, 670, 168)
                    if "Blank" != this._GenINFO[23]
                        and MonsterDefinitionsGET_entry.MonsterHPTotal >= 10000000000000000000:
                        graphics.setFont(getFont(564))
                        graphics.drawString("有", 671, 150)
                    graphics.setFont(getFont(318))
            if not (i == 8
                or this._GenINFO[23] in CustomLists.CardsHideStats
                and i != 0
                and i != 5
                and i != 6
                and i != 7):
                graphics.drawString(this._DummyText, this._DummyNumber, this._DummyNumber2)
        for i in range(len(this._GenINFO[40])):
            this._DRI = i
            s = 0
            while s < 2:
                r = s
                s += 1
                if r == 0:
                    graphics.setFont(getFont(75))
                    if "DropTable" in str(this._GenINFO[40][floor(this._DRI)][0]):
                        if "SuperDropTable" in str(this._GenINFO[40][floor(this._DRI)][0]):
                            this._DummyText = "Mega-Rare_\\"
                        else:
                            this._DummyText = "Rare_Drop"
                        graphics.setFont(getFont(75))
                        if ceil((this._DRI + 1) / 2) == ceil(len(this._GenINFO[40]) / 2)
                            and this._DRI < 8
                            and this._GenINFO[136] == 1:
                            graphics.drawString("Tap@to@see_Drop_Table", 665
                              + 141 * (this._DRI - 2 * floor(this._DRI / 2)), 284
                              + 44 * floor(this._DRI / 2))
                    elif Language() >= 2:
                        graphics.setFont(LANGUAGEfont())
                    this._DummyText = str(save.ItemDefinitionsGET[str(this._GenINFO[40][floor(this._DRI)][0])].displayName)
                    if this._GenINFO[40][floor(this._DRI)][0] in save.Cards[1]:
                        this._DummyText = StringTools.replace(this._DummyText, "|", "temp")
                        if not (graphics.font.getTextWidth(this._DummyText) / Engine.SCALE < 95):
                            if Language() >= 2:
                                this._DummyText2 = this._DummyText.substring(0, floor(min(4, len(this._DummyText))))
                                for index4 in range(floor(max(len(this._DummyText) - 4, 0))):
                                    if not (graphics.font.getTextWidth(this._DummyText2 + this._DummyText.charAt(index4 + 4)) / Engine.SCALE < 83):
                                        this._DummyText2 += "..."
                                        break
                                    this._DummyText2 += this._DummyText.charAt(index4
                                      + 4)
                            else:
                                this._DummyText2 = this._DummyText.substring(0, floor(min(11, len(this._DummyText))))
                                for index5 in range(floor(max(len(this._DummyText) - 11, 0))):
                                    if not (graphics.font.getTextWidth(this._DummyText2 + this._DummyText.charAt(index5 + 11)) / Engine.SCALE < 83):
                                        this._DummyText2 += "..."
                                        break
                                    this._DummyText2 += this._DummyText.charAt(index5
                                      + 11)
                            this._DummyText = this._DummyText2
                    else:
                        this._DummyText = "???"
                elif r == 1:
                    if 1 / this._GenINFO[40][floor(this._DRI)][1] >= 980000000:
                        this._DummyText = "1>"
                          + round(ceil(round(1 / this._GenINFO[40][floor(this._DRI)][1]
                          / 10000000))) / 100 + "解"
                    elif 1 / this._GenINFO[40][floor(this._DRI)][1] >= 10000000:
                        this._DummyText = "1>"
                          + round(ceil(round(1 / this._GenINFO[40][floor(this._DRI)][1]
                          / 1000000))) + "角"
                    else:
                        this._DummyText = "1>"
                          + CommaNotation(round(ceil(1
                          / this._GenINFO[40][floor(this._DRI)][1])))
                    graphics.setFont(getFont(319))
                    if this._GenINFO[40][floor(this._DRI)][0] in this._GenINFO[133]:
                        this._DummyText = "}"
                        graphics.setFont(getFont(74))
                graphics.drawString(this._DummyText, 707
                  + 141 * (this._DRI - 2 * floor(this._DRI / 2)), 21
                  * r + 44 * floor(this._DRI / 2)
                  + 243)
        if "Blank" != this._GenINFO[42]:
            graphics.setFont(getFont(319))
            graphics.drawString("|RETURN_TO_MAIN_LOOT", 716, 460)
        else:
            graphics.setFont(getFont(319))
            if save.Cards[2] == this._GenINFO[23]:
                this._DummyText = "TAP_HERE_TO_UNEQUIP"
            else:
                if RunCodeOfTypeXforThingY("CardLv", str(this._GenINFO[23])) == 4:
                    graphics.setFont(getFont(544))
                    graphics.drawString("R", 664, 430)
                    if save.OptionsListAccount[92] == 0:
                        graphics.drawString("S", 888, 434)
                    graphics.setFont(getFont(108))
                    graphics.drawString(
                        str(round(save.OptionsListAccount[92])), 851, 437
                    )
                if RunCodeOfTypeXforThingY("CardLv", str(this._GenINFO[23])) == 5:
                    graphics.setFont(getFont(544))
                    graphics.drawString("0", 666, 430)
                    if save.OptionsListAccount[156] == 0:
                        graphics.drawString("美", 888, 434)
                    graphics.setFont(getFont(319))
                    graphics.drawString(
                        str(round(save.OptionsListAccount[156])), 852, 438
                    )
                if RunCodeOfTypeXforThingY("CardLv", str(this._GenINFO[23])) == 6:
                    graphics.setFont(getFont(544))
                    graphics.drawString("材", 666, 430)
                    if save.OptionsListAccount[602] == 0:
                        graphics.drawString("美", 888, 434)
                    graphics.setFont(getFont(319))
                    graphics.drawString(
                        str(round(save.OptionsListAccount[602])), 852, 438
                    )
                graphics.setFont(getFont(319))
                this._DummyText = "$TAP_CARD_AGAIN_TO_EQUIP"
                if this._GenINFO[23] in save.Cards[2]:
                    this._DummyText = "$TAP_CARD_TO_UNEQUIP"
                if this._GenINFO[136] == 0:
                    this._DummyText = "TAP_TO_SELECT"
            graphics.drawString(
                this._DummyText,
                round(804 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 460
            )
        if "Blank" == this._GenINFO[23]:
            for index6 in range(floor(this._GenINFO[48])):
                if "B" != save.Cards[2][index6]:
                    graphics.setFont(getFont(75))
                    graphics.drawString("(Tap_to_Unequip)", 836, 271)
                    break
```

**Uses:** `ArcaneType`, `CommaNotation`, `LANGUAGEfont`, `Language`, `NotateNumber`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `Spelunk`, `Summoning`, `Thingies`, `Windwalker`, `WorkbenchStuff`, `charAt`, `drawString`, `getTextWidth`, `indexOf`, `linesofText`, `push`, `setFont`, `split`, `substring`  
**Reads:** `Cards`, `Compass`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyNumber3`, `DummyNumber4`, `GetPlayersUsernames`, `Holes`, `ItemDefinitionsGET`, `KillsLeft2Advance`, `Lv0`, `MenuType`, `MonsterDefinitionsGET`, `NONdummies`, `Ninja`, `Number2Letter`, `OptionsList`, `OptionsListAccount`, `PlayerDATABASE`, `PlayerStuff`, `PrinterXtra`, `UserInfo`  

### _event_4

**Tables:** `GuildBonuses`, `GuildBonuses[*][10]`, `GuildBonuses[*][11]`, `GuildBonuses[*][1]`, `GuildBonuses[*][2]`, `GuildBonuses[*][7]`, `GuildBonuses[*][8]`, `GuildBonuses[*][9]`, `GuildIcons`, `GuildIcons[*]`, `GuildIcons[*][1]`

```python
if this.wrapper.enabled:
    if save.MenuType == 3
        and save.OptionsList[12] == 6
        and this._UIinventoryOn7[48] == 1
        and this._GenINFO[68] == 0:
        if this._GenINFO[76] == 5:
            this._GenINFO[106] = 1
            if this._GenINFO[90] < -2:
                if IsXYmouseWithinBounds(292, 343, 246, 284) == 1:
                    if round(this._GenINFO[85] + 1) >= len(CustomLists.GuildIcons):
                        this._GenINFO[85] = 0
                    else:
                        this._GenINFO[85] = round(this._GenINFO[85] + 1)
                    this._GenINFO[86] = 0
                if IsXYmouseWithinBounds(172, 223, 246, 284) == 1:
                    if round(this._GenINFO[85] - 1) < 0:
                        this._GenINFO[85] = round(len(CustomLists.GuildIcons) - 1)
                    else:
                        this._GenINFO[85] = round(this._GenINFO[85] - 1)
                    this._GenINFO[86] = 0
                if IsXYmouseWithinBounds(292, 343, 284, 323) == 1:
                    if round(this._GenINFO[86] + 1) > round(len(CustomLists.GuildIcons[floor(this._GenINFO[85])]) - 4):
                        this._GenINFO[86] = 0
                    else:
                        this._GenINFO[86] = round(this._GenINFO[86] + 1)
                if IsXYmouseWithinBounds(172, 223, 284, 323) == 1:
                    if round(this._GenINFO[86] - 1) < 0:
                        this._GenINFO[86] = round(len(CustomLists.GuildIcons[floor(this._GenINFO[85])])
                          - 4)
                    else:
                        this._GenINFO[86] = round(this._GenINFO[86] - 1)
            if IsXYmouseWithinBounds(129, 197, 327, 356) == 1:
                if this._GenINFO[90] < -2:
                    this._GenINFO[81][0] = 0
                    this._GenINFO[76] = -1
                    this._GenINFO[90] = -4
            elif IsXYmouseWithinBounds(261, 335, 327, 356) == 1:
                if len(str(this._GenINFO[78])) > 2:
                    this._GenINFO[87] = 1
            elif IsXYmouseWithinBounds(210, 260, 327, 356) == 1
                and this._GenINFO[87] == 1
                and this._GenINFO[90] < -2
                and len(str(this._GenINFO[78])) > 2:
                this._GenINFO[90] = 0
                FirebaseStorage.requestCreateGuild(
                    str(this._GenINFO[78]),
                    str(save.UserInfo[0]),
                    round(save.CharacterClass),
                    round(save.Lv0[0]),
                    round(CustomLists.GuildIcons[floor(this._GenINFO[85])][1]
                      + this._GenINFO[86])
                )
        elif this._GenINFO[76] == 7:
            if IsXYmouseWithinBounds(123, 160, 400, 431) == 1:
                this._GenINFO[81][0] = 0
                this._GenINFO[76] = -1
        elif this._GenINFO[76] != -1 and this._GenINFO[76] != 5:
            this._GenINFO[106] = 1
            if IsXYmouseWithinBounds(120, 210, 246, 315) == 1:
                this._GenINFO[81][0] = 0
                this._GenINFO[76] = -1
            elif IsXYmouseWithinBounds(240, 330, 246, 315) == 1:
                if this._GenINFO[76] == 0:
                    if len(this._GenINFO[55]) < this._GenINFO[99]:
                        FirebaseStorage.sendGuildInvite(str(this._GenINFO[78]))
                    this._GenINFO[81][0] = 0
                elif this._GenINFO[76] == 1:
                    this._TriggerTEXT = "e"
                    this._customEvent_GuildStuff()
                elif this._GenINFO[76] == 2:
                    FirebaseStorage.leaveGuild()
                elif this._GenINFO[76] == 3:
                    if save.OptionsListAccount[26] == 0:
                        FirebaseStorage.requestJoinGuild(
                            str(this._GenINFO[78]),
                            str(save.UserInfo[0]),
                            round(save.Lv0[0])
                        )
                    this._GenINFO[81][0] = 0
                elif this._GenINFO[76] == 6:
                    FirebaseStorage.guildChangeRank(str(this._GenINFO[55][floor(this._GenINFO[66])][7]), 0)
                    for index in range(len(this._GenINFO[55])):
                        if this._GenINFO[55][index][0] in save.GetPlayersUsernames:
                            FirebaseStorage.guildChangeRank(str(this._GenINFO[55][index][7]), 1)
                            break
                elif this._GenINFO[76] == 8 and this._GenINFO[107] == 1:
                    this._GenINFO[107] = 0
                    FirebaseStorage.updateGuildRep(
                        str(save.UserInfo[0]),
                        round(save.CharacterClass),
                        round(save.Lv0[0])
                    )
                this._GenINFO[76] = -1
        elif IsXYmouseWithinBounds(821, 885, 127, 167) == 1:
            if len(this._GenINFO[55]) == 0:
                if save.Lv0[0] >= 30:
                    this._GenINFO[76] = 5
                    this._GenINFO[78] = ""
                    this._GenINFO[87] = 0
                else:
                    save.PopupType = 144
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40),
                        getMouseX(),
                        getMouseY(), 0
                    )
            elif this._GenINFO[66] == -1
                or this._GenINFO[75] > 1
                or save.UserInfo[0] == this._GenINFO[55][floor(this._GenINFO[66])][0]:
                if this._GenINFO[71] == 1:
                    this._GenINFO[71] = 0
                    if this._GenINFO[61] != 0:
                        r = this.attributeTweens._GuildBonusXoffset
                        if null == r:
                            (r = new TweenFloat()).doOnUpdate():
                                this._GuildBonusXoffset = r.value
                            this.attributeTweens._GuildBonusXoffset = r
                        r.tween(this._GuildBonusXoffset, 0, Easing.quadInOut, 300)
                        temp = this.attributeTweens._GuildBonusXoffset2
                        if null == temp:
                            (temp = new TweenFloat()).doOnUpdate():
                                this._GuildBonusXoffset2 = temp.value
                            this.attributeTweens._GuildBonusXoffset2 = temp
                        temp.tween(this._GuildBonusXoffset2, 0, Easing.quadInOut, 300)
                        this._GenINFO[61] = 0
                    else:
                        this._GenINFO[64] = -1
                        if this._UIinventoryOn7[58] == 1:
                            removeImage(this._UIinventory7[58])
                        if this._GenINFO[75] <= 1:
                            this._UIinventory7[58] = addImgInst("Gupg.png")
                        else:
                            this._UIinventory7[58] = addImgInst("GupgB.png")
                        attachImageToActor(this._UIinventory7[58], this.actor, floor(608
                          + this._DummyNumber), 101, 1)
                        setOrderForImage(
                            this._UIinventory7[58],
                            getOrderForImage(this._UIinventory7[49]) + 1
                        )
                        this._TriggerTEXT = "f"
                        this._customEvent_GuildStuff()
                        o = this.attributeTweens._GuildBonusXoffset
                        if null == o:
                            (o = new TweenFloat()).doOnUpdate():
                                this._GuildBonusXoffset = o.value
                            this.attributeTweens._GuildBonusXoffset = o
                        o.tween(this._GuildBonusXoffset, -314, Easing.quadInOut, 300)
                        this._GenINFO[61] = 1
                    runLater(400, this.actor):
                        this._GenINFO[71] = 1
            elif this._GenINFO[66] != -1
                and this._GenINFO[75] <= 1
                and save.UserInfo[0] != this._GenINFO[55][floor(this._GenINFO[66])][0]:
                this._DummyNumber = this._GenINFO[55][floor(this._GenINFO[66])][6]
                if this._GenINFO[75] + 1 < this._DummyNumber:
                    FirebaseStorage.guildChangeRank(str(this._GenINFO[55][floor(this._GenINFO[66])][7]), round(max(this._DummyNumber
                      - 1, this._GenINFO[75] + 1)))
                    if this._GenINFO[75] + 1 >= this._GenINFO[55][floor(this._GenINFO[66])][6]:
                        setFilterForImage(
                            this._UIinventory7[53][0],
                            createBrightnessFilter(-40)
                        )
                elif this._GenINFO[75] == 0 and this._DummyNumber == 1:
                    this._GenINFO[76] = 6
                    this._GenINFO[78] = this._GenINFO[55][floor(this._GenINFO[66])][0]
                this._TriggerTEXT = "b3"
                this._customEvent_GuildStuff()
        elif IsXYmouseWithinBounds(885, 941, 127, 167) == 1:
            if len(this._GenINFO[55]) == 0:
                this._GenINFO[76] = 3
                this._GenINFO[78] = ""
            elif this._GenINFO[66] != -1 and this._GenINFO[75] <= 1:
                if save.UserInfo[0] != this._GenINFO[55][floor(this._GenINFO[66])][0]:
                    if this._GenINFO[55][floor(this._GenINFO[66])][6] == 5:
                        this._GenINFO[76] = 1
                        this._GenINFO[78] = this._GenINFO[55][floor(this._GenINFO[66])][0]
                    elif this._GenINFO[75] < this._GenINFO[55][floor(this._GenINFO[66])][6]:
                        FirebaseStorage.guildChangeRank(str(this._GenINFO[55][floor(this._GenINFO[66])][7]), round(min(this._GenINFO[55][floor(this._GenINFO[66])][6]
                          + 1, 5)))
                        if this._GenINFO[55][floor(this._GenINFO[66])][6] == 5:
                            this._TriggerTEXT = "b3"
                            this._customEvent_GuildStuff()
            elif this._GenINFO[66] == -1 and this._GenINFO[75] <= 1:
                if this._GenINFO[71] == 1:
                    this._GenINFO[71] = 0
                    if this._GenINFO[61] != 0:
                        m = this.attributeTweens._GuildBonusXoffset
                        if null == m:
                            (m = new TweenFloat()).doOnUpdate():
                                this._GuildBonusXoffset = m.value
                            this.attributeTweens._GuildBonusXoffset = m
                        m.tween(this._GuildBonusXoffset, 0, Easing.quadInOut, 300)
                        g = this.attributeTweens._GuildBonusXoffset2
                        if null == g:
                            (g = new TweenFloat()).doOnUpdate():
                                this._GuildBonusXoffset2 = g.value
                            this.attributeTweens._GuildBonusXoffset2 = g
                        g.tween(this._GuildBonusXoffset2, 0, Easing.quadInOut, 300)
                        this._GenINFO[61] = 0
                        this._GenINFO[80] = 8
                        for index2 in range(9):
                            runLater(1000 * (0.01 + 0.04 * index2), this.actor):
                                this._GenINFO[80] = round(this._GenINFO[80] + -1)
                    else:
                        l = this.attributeTweens._GuildBonusXoffset
                        if null == l:
                            (l = new TweenFloat()).doOnUpdate():
                                this._GuildBonusXoffset = l.value
                            this.attributeTweens._GuildBonusXoffset = l
                        l.tween(this._GuildBonusXoffset, -314, Easing.quadInOut, 300)
                        this._GenINFO[61] = 2
                    runLater(400, this.actor) given t:
                        this._GenINFO[71] = 1
                        this._GenINFO[80] = -1
                        for index3 in range(9):
                            runLater(1000 * (0.01 + 0.03 * index3), this.actor):
                                if this._GenINFO[61] == 2:
                                    this._GenINFO[80] = round(this._GenINFO[80] + 1)
            elif not (this._GenINFO[66] != -1 or this._GenINFO[75] <= 1):
                this._GenINFO[76] = 2
                this._GenINFO[78] = this._GenINFO[57]
        elif IsXYmouseWithinBounds(393, 920, 186, 222) == 1:
            if IsXYmouseWithinBounds(393, 423, 186, 222) == 1:
                this._GenINFO[73] = if this._GenINFO[73] == 0 then 1 else 0
                this._TriggerTEXT = "c" + this._GenINFO[73]
                this._customEvent_GuildStuff()
            elif IsXYmouseWithinBounds(482, 518, 186, 222) == 1:
                this._GenINFO[73] = if this._GenINFO[73] == 2 then 3 else 2
                this._TriggerTEXT = "c" + this._GenINFO[73]
                this._customEvent_GuildStuff()
            elif IsXYmouseWithinBounds(612, 642, 186, 222) == 1:
                this._GenINFO[73] = if this._GenINFO[73] == 4 then 5 else 4
                this._TriggerTEXT = "c" + this._GenINFO[73]
                this._customEvent_GuildStuff()
            elif IsXYmouseWithinBounds(745, 775, 186, 222) == 1:
                this._GenINFO[73] = if this._GenINFO[73] == 6 then 7 else 6
                this._TriggerTEXT = "c" + this._GenINFO[73]
                this._customEvent_GuildStuff()
            elif IsXYmouseWithinBounds(894, 924, 186, 222) == 1:
                this._GenINFO[73] = if this._GenINFO[73] == 8 then 9 else 8
                this._TriggerTEXT = "c" + this._GenINFO[73]
                this._customEvent_GuildStuff()
        elif IsXYmouseWithinBounds(398, 587, 222, 456) == 1:
            if "" != save.OptionsListAccount[37]:
                this._DummyNumber = floor((getMouseY()
                  + 4 - (201 - this._GenINFO[67] + 34 * this._GenINFO[62] + 26))
                  / 34)
                this._DummyNumber = this._GenINFO[65][round(this._GenINFO[62]
                  + this._DummyNumber)]
                if this._DummyNumber < len(this._GenINFO[55])
                    and this._GenINFO[55][floor(this._DummyNumber)][0] not in save.GetPlayersUsernames:
                    if this._GenINFO[66] == this._DummyNumber:
                        this._GenINFO[66] = -1
                        if this._GenINFO[75] < 2:
                            if this._GenINFO[75] <= 1:
                                this._TriggerTEXT = "b1"
                            else:
                                this._TriggerTEXT = "b2"
                            this._customEvent_GuildStuff()
                    elif save.UserInfo[0] != this._GenINFO[55][floor(this._DummyNumber)][0]:
                        this._GenINFO[66] = this._DummyNumber
                        if this._GenINFO[75] <= 1:
                            this._TriggerTEXT = "b3"
                            this._customEvent_GuildStuff()
                    elif this._GenINFO[75] == 1:
                        this._GenINFO[66] = this._DummyNumber
                        this._TriggerTEXT = "b6"
                        this._customEvent_GuildStuff()
        elif IsXYmouseWithinBounds(277, 361, 163, 457) == 1 and this._GenINFO[61] == 2:
            this._DummyNumber = floor((getMouseY() - 163) / 33)
            if this._DummyNumber < len(this._GenINFO[79]):
                if getMouseX() < 317:
                    this._GenINFO[105][str(this._GenINFO[79][floor(this._DummyNumber)][0])] = 2
                    FirebaseStorage.handleGuildRequestN(str(this._GenINFO[79][floor(this._DummyNumber)][2]))
                else:
                    this._GenINFO[105][str(this._GenINFO[79][floor(this._DummyNumber)][0])] = 1
                    if len(this._GenINFO[55]) < this._GenINFO[99]:
                        FirebaseStorage.handleGuildRequestY(str(this._GenINFO[79][floor(this._DummyNumber)][2]))
        elif IsXYmouseWithinBounds(83, 138, 419, 459) == 1
            and (this._GenINFO[75] == 1 or this._GenINFO[75] == 0 and len(FirebaseStorage.getGuildMembers()) == 1)
            and this._GenINFO[61] == 2
            and len(this._GenINFO[79]) < 9:
            this._GenINFO[76] = 2
            this._GenINFO[78] = this._GenINFO[57]
        elif IsXYmouseWithinBounds(285, 366, 71, 132) == 1:
            if this._GenINFO[61] == 1:
                if this._GenINFO[64] == -1
                    and IsXYmouseWithinBounds(334, 364, 71, 98) == 1:
                    this._GenINFO[76] = 7
                    this._GenINFO[78] = "temp"
                elif this._GenINFO[64] == -1
                    and IsXYmouseWithinBounds(292, 330, 71, 98) == 1:
                    this._GenINFO[76] = 8
                    this._GenINFO[78] = save.UserInfo[0]
                elif IsXYmouseWithinBounds(285, 366, 93, 132) == 1:
                    if this._GenINFO[75] <= 1:
                        if this._GenINFO[64] >= 0
                            and this._GenINFO[93] == 0
                            and this._GenINFO[59][floor(CustomLists.GuildBonuses[floor(this._GenINFO[64])][8])] >= CustomLists.GuildBonuses[floor(this._GenINFO[64])][9]
                            and this._GenINFO[56] >= CustomLists.GuildBonuses[floor(this._GenINFO[64])][10] + this._GenINFO[59][floor(this._GenINFO[64])] * CustomLists.GuildBonuses[floor(this._GenINFO[64])][11]
                            and round(this._GenINFO[59][floor(this._GenINFO[64])]) < round(CustomLists.GuildBonuses[floor(this._GenINFO[64])][7])
                            and this._GenINFO[93] == 0:
                            FirebaseStorage.levelUpGuild(round(this._GenINFO[64]))
                            this._GenINFO[93] = 1
                            this._GenINFO[94] = this._GenINFO[64]
                            this._GenINFO[95] = this._GenINFO[59][floor(this._GenINFO[64])]
                              + 1
                            this._TriggerTEXT = "f"
                            this._customEvent_GuildStuff()
                    elif this._GenINFO[64] >= 0:
                        FirebaseStorage.setWantedBonus(round(this._GenINFO[64]))
                        for index4 in range(len(this._GenINFO[55])):
                            if this._GenINFO[55][index4][0] in save.GetPlayersUsernames:
                                this._GenINFO[55][index4][5] = this._GenINFO[64]
            elif this._GenINFO[61] == 2
                and IsXYmouseWithinBounds(285, 366, 93, 132) == 1:
                this._GenINFO[81][0] = 1
                this._GenINFO[76] = 0
                this._GenINFO[78] = "temp"
        elif this._GenINFO[61] == 1 and this._GuildBonusXoffset < -312:
            for index5 in range(len(CustomLists.GuildBonuses)):
                if IsXYmouseWithinBounds(CustomLists.GuildBonuses[index5][1] - 3, CustomLists.GuildBonuses[index5][1] + 59, CustomLists.GuildBonuses[index5][2] - 3, CustomLists.GuildBonuses[index5][2] + 59) == 1:
                    if this._GenINFO[64] == index5:
                        this._GenINFO[64] = -1
                    else:
                        this._GenINFO[64] = index5
                        if this._GenINFO[75] <= 1:
                            if this._GenINFO[56] >= CustomLists.GuildBonuses[floor(this._GenINFO[64])][10] + this._GenINFO[59][floor(this._GenINFO[64])] * CustomLists.GuildBonuses[floor(this._GenINFO[64])][11]
                                and this._GenINFO[59][floor(CustomLists.GuildBonuses[floor(this._GenINFO[64])][8])] >= CustomLists.GuildBonuses[floor(this._GenINFO[64])][9]:
                                clearFiltersForImage(this._UIinventory7[58])
                            else:
                                setFilterForImage(
                                    this._UIinventory7[58],
                                    createBrightnessFilter(-60)
                                )
                    break
    if "Tutorial" not in getCurrentSceneName():
        runLater(10, this.actor):
            this._GenINFO[68] = 0
```

**Uses:** `IsXYmouseWithinBounds`, `_customEvent_GuildStuff`, `addImgInst`, `doOnUpdate`, `tween`  
**Reads:** `CharacterClass`, `CustomLists`, `DummyNumber`, `GetPlayersUsernames`, `Lv0`, `MenuType`, `OptionsList`, `OptionsListAccount`, `PopupType`, `UserInfo`  

### _event_5

**Inputs:** `graphics`, `t`, `i`

**Tables:** `GuildBonuses`, `GuildBonuses[*]`, `GuildBonuses[*][0]`, `GuildBonuses[*][10]`, `GuildBonuses[*][11]`, `GuildBonuses[*][1]`, `GuildBonuses[*][2]`, `GuildBonuses[*][3]`, `GuildBonuses[*][4]`, `GuildBonuses[*][5]`, `GuildBonuses[*][6]`, `GuildBonuses[*][7]`, `GuildBonuses[*][8]`, `GuildBonuses[*][9]`, `GuildGPtasks[*]`, `GuildGPtasks[*][0]`, `GuildGPtasks[*][1]`, `GuildGPtasks[*][2]`, `GuildIcons[*][*]`, `GuildIcons[*][0]`, `GuildIcons[*][1]`

```python
GuildBonuses_entry = round(CustomLists.GuildBonuses[floor(this._GenINFO[64])][7])
if this.wrapper.enabled:
    if save.MenuType == 3 and save.OptionsList[12] == 6:
        if "" == save.OptionsListAccount[37]:
            this._DummyText = "No_Guild"
            graphics.setFont(getFont(336))
            graphics.drawString(this._DummyText, 409, 137)
            this._GenINFO[96] = 0
            this._GenINFO[102] = 0
        else:
            graphics.setFont(getFont(259))
            this._DummyText = "#" + this._GenINFO[98]
            graphics.drawString(
                this._DummyText,
                round(434 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 128
            )
            this._DummyText = "*" + min(len(this._GenINFO[55]), this._GenINFO[99])
              + "/" + this._GenINFO[99]
            graphics.drawString(this._DummyText, 842, 169)
            this._DummyText = str(save.OptionsListAccount[37])
            graphics.setFont(getFont(336))
            graphics.drawString(this._DummyText, 518, 135)
            graphics.setFont(getFont(75))
            this._DummyText = "Guild_XP;@"
              + CommaNotation(this._GenINFO[96])
              + "@/@" + CommaNotation(this._GenINFO[97])
            graphics.drawString(this._DummyText, 472, 165)
        if 6 + this._GenINFO[62] > len(this._GenINFO[55]):
            this._GenINFO[62] = max(len(this._GenINFO[55]) - 7, 0)
            this._GenINFO[67] = floor((this._GenINFO[69] - 223)
              / 219 * max(34 * (len(this._GenINFO[55]) - 7), 0))
            this._TriggerTEXT = "a"
            this._customEvent_GuildStuff()
            this._GenINFO[72] = this._GenINFO[62]
        for i in range(7):
            if len(this._GenINFO[55]) > i + this._GenINFO[62]:
                this._DrawY = min(403, max(199, floor(201
                  - this._GenINFO[67] + 34 * (i + this._GenINFO[62]))))
                this._DummyList = this._GenINFO[55][floor(this._GenINFO[65][floor(i
                  + this._GenINFO[62])])]
                graphics.setFont(getFont(318))
                if this._GenINFO[66] == this._GenINFO[65][floor(i + this._GenINFO[62])]:
                    graphics.drawString("{", 398, 27 + this._DrawY)
                graphics.drawString(str(this._DummyList[6]), 410, 26 + this._DrawY)
                graphics.setFont(getFont(75))
                this._DummyText = str(this._DummyList[0])
                if "" != this._DummyList[1]:
                    this._DummyText += "temp(" + this._DummyList[1] + ")"
                    if graphics.font.getTextWidth(this._DummyText) / Engine.SCALE > 135:
                        while graphics.font.getTextWidth(this._DummyText) / Engine.SCALE > 135:
                            this._DummyText = this._DummyText.substring(0, round(len(this._DummyText)
                              - 1))
                        this._DummyText += "...)"
                graphics.drawString(this._DummyText, 449, 33 + this._DrawY)
                this._DummyNumber = round(417
                  + graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE)
                if this._DummyList[0] == save.UserInfo[0] and this._GenINFO[116] == 0:
                    this._GenINFO[116] = 1
                    if save.SteamAchieve[12] != -1:
                        save.SteamAchieve[12] = 0
                        steamachieve(12, this._DummyList[4])
                    if save.SteamAchieve[13] != -1:
                        save.SteamAchieve[13] = 0
                        steamachieve(13, this._DummyList[4])
                    if save.SteamAchieve[50] != -1:
                        save.SteamAchieve[50] = 0
                        steamachieve(50, this._DummyList[4])
                this._DummyText = "temp"
                graphics.setFont(getFont(318))
                graphics.drawString(this._DummyText, this._DummyNumber
                  + 3, 32 + this._DrawY)
                graphics.setFont(getFont(75))
                graphics.drawString("Lv." + this._DummyList[3], 611, 33 + this._DrawY)
                this._DummyText = str(this._DummyList[4])
                this._DummyNumber = 720
                graphics.drawString(this._DummyText, this._DummyNumber, 33
                  + this._DrawY)
                graphics.setFont(getFont(318))
                if this._DummyList[4] > 500000 or this._DummyList[4] > 50000:
                    this._DummyText = "x"
                elif this._DummyList[4] > 25000:
                    this._DummyText = "w"
                elif this._DummyList[4] > 10000:
                    this._DummyText = "v"
                elif this._DummyList[4] > 5000:
                    this._DummyText = "p"
                elif this._DummyList[4] > 2500:
                    this._DummyText = "j"
                elif this._DummyList[4] > 1000:
                    this._DummyText = "k"
                elif this._DummyList[4] > 500:
                    this._DummyText = "l"
                else:
                    this._DummyText = "m"
                graphics.drawString(this._DummyText, round(this._DummyNumber - 26), 25
                  + this._DrawY)
                graphics.setFont(getFont(75))
                if this._DummyList[6] == 0:
                    this._DummyText = "N/A_(King)"
                elif this._DummyList[6] == 1:
                    this._DummyText = "N/A_(Leader)"
                else:
                    this._DummyText = str(CustomLists.GuildBonuses[floor(min(len(CustomLists.GuildBonuses), max(this._DummyList[5], 0)))][0])
                graphics.drawString(
                    this._DummyText,
                    round(858 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 33
                      + this._DrawY
                )
        if this._GenINFO[73] != -1:
            graphics.setFont(getFont(318))
            if floor(this._GenINFO[73] / 2) == 0:
                this._DummyNumber2 = 414
            elif floor(this._GenINFO[73] / 2) == 1:
                this._DummyNumber2 = 488
            elif floor(this._GenINFO[73] / 2) == 2:
                this._DummyNumber2 = 623
            elif floor(this._GenINFO[73] / 2) == 3:
                this._DummyNumber2 = 763
            elif floor(this._GenINFO[73] / 2) == 4:
                this._DummyNumber2 = 902
            if this._GenINFO[73] % 2 == 0:
                graphics.drawString("^", this._DummyNumber2, 199)
            else:
                graphics.drawString("&", this._DummyNumber2, 210)
        if this._GenINFO[76] >= 0:
            this._DummyText = str(this._GenINFO[78])
            if (this._GenINFO[76] in (0, 3, 5, 999)) and SinTime(8) > 0:
                this._DummyText += "^"
            graphics.setFont(getFont(109))
            graphics.drawString(
                this._DummyText,
                round(228 - graphics.font.getTextWidth(StringTools.replace(this._DummyText, "^", ""))
                  / Engine.SCALE / 2), 230
            )
            if this._GenINFO[76] == 5:
                if this._GenINFO[87] == 1:
                    graphics.drawString("`Confirm`", 196, 332)
                this._DummyText = str(CustomLists.GuildIcons[floor(this._GenINFO[85])][0])
                graphics.drawString(
                    this._DummyText,
                    round(256 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 263
                )
                this._DummyText = str(CustomLists.GuildIcons[floor(this._GenINFO[85])][floor(3
                  + this._GenINFO[86])])
                graphics.drawString(
                    this._DummyText,
                    round(256 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 295
                )
            if this._GenINFO[76] == 7:
                for index in range(5):
                    this._DummyList = str(this._GenINFO[92][index]).split(",")
                    this._DummyText = str(this._DummyList[1])
                    graphics.setFont(getFont(109))
                    graphics.drawString(
                        this._DummyText,
                        round(235 - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2), 194
                          + 44 * index
                    )
                    this._DummyText = str(this._DummyList[2])
                    graphics.drawString(
                        this._DummyText,
                        round(250 - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2), 209
                          + 44 * index
                    )
                    graphics.setFont(getFont(318))
                    graphics.drawString(
                        "m",
                        round(
                            226
                            - getFont(109).getTextWidth(this._DummyText)
                              / Engine.SCALE / 2
                        ), 201 + 44 * index
                    )
        elif this._GenINFO[61] == 2 and this._GenINFO[71] == 1:
            for index2 in range(9):
                if len(this._GenINFO[79]) > index2 and this._GenINFO[80] >= index2:
                    this._DummyList = this._GenINFO[79][index2]
                    graphics.setFont(getFont(75))
                    this._DummyText = str(this._DummyList[0])
                    graphics.drawString(
                        this._DummyText,
                        round(140 - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2), 177
                          + 33 * index2
                    )
                    this._DummyText = "Lv._" + this._DummyList[1]
                    graphics.drawString(this._DummyText, 210, 177 + 33 * index2)
                    if str(this._DummyList[0]) in this._GenINFO[105]:
                        if this._GenINFO[105][str(this._DummyList[0])] == 1:
                            graphics.setFont(getFont(137))
                            this._DummyNumber6 = index2
                            this._DummyText = "Accepting..."
                        else:
                            graphics.setFont(getFont(137))
                            this._DummyNumber6 = index2
                            this._DummyText = "Rejecting..."
                        graphics.drawString(
                            this._DummyText,
                            round(318 - graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE / 2), 168
                              + 33 * this._DummyNumber6
                        )
                        this._DummyText = "Please_Wait"
                        graphics.drawString(
                            this._DummyText, round(318
                              - graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE / 2), 16
                              + 33 * this._DummyNumber6
                              + 168
                        )
                    else:
                        graphics.setFont(getFont(318))
                        graphics.drawString("-", 286, 168 + 33 * index2)
                elif index2 == 8
                    and this._GenINFO[80] >= index2
                    and (this._GenINFO[75] == 1 or this._GenINFO[75] == 0 and len(FirebaseStorage.getGuildMembers()) == 1):
                    graphics.setFont(getFont(318))
                    graphics.drawString("q", 86, 422)
        elif this._GenINFO[61] == 1 and this._GuildBonusXoffset < -120:
            graphics.setFont(getFont(318))
            t = 0
            while t < 18:
                i = t
                t += 1
                if i == this._GenINFO[64]:
                    graphics.drawString(
                        "}",
                        CustomLists.GuildBonuses[i][1] - 2,
                        CustomLists.GuildBonuses[i][2] - 2
                    )
                    break
            graphics.setFont(getFont(319))
            if this._GenINFO[64] == -1:
                graphics.drawString("SELECT_A_BONUS", round(409
                  + this._GuildBonusXoffset), 78)
                if this._GuildBonusXoffset < -280:
                    graphics.setFont(getFont(318))
                    graphics.drawString("r", round(608 + this._GuildBonusXoffset), 72)
            else:
                this._DummyText = str(CustomLists.GuildBonuses[floor(this._GenINFO[64])][0])
                graphics.drawString(this._DummyText, 92, 73)
                if this._GenINFO[59][floor(CustomLists.GuildBonuses[floor(this._GenINFO[64])][8])] >= CustomLists.GuildBonuses[floor(this._GenINFO[64])][9]:
                    graphics.setFont(getFont(33))
                    this._DummyText = "LV."
                      + round(this._GenINFO[59][floor(this._GenINFO[64])])
                      + "]" + GuildBonuses_entry
                    graphics.drawString(this._DummyText, 92, 119)
                    if round(this._GenINFO[59][floor(this._GenINFO[64])]) < GuildBonuses_entry:
                        this._DummyText = "GP;"
                          + NotateNumber(max(this._GenINFO[56], 0), "Big")
                          + "]" + NotateNumber(CustomLists.GuildBonuses[floor(this._GenINFO[64])][10]
                          + CustomLists.GuildBonuses[floor(this._GenINFO[64])][11]
                          * this._GenINFO[59][floor(this._GenINFO[64])], "Big")
                        graphics.drawString(
                            this._DummyText,
                            round(285 - graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE), 119
                        )
                else:
                    graphics.setFont(getFont(33))
                    this._DummyText = "Req;@"
                    graphics.drawString(this._DummyText, 92, 118)
                    this._DummyNumber = round(
                        getFont(33).getTextWidth(this._DummyText) / Engine.SCALE
                    )
                    graphics.setFont(getFont(109))
                    this._DummyText = CustomLists.GuildBonuses[floor(CustomLists.GuildBonuses[floor(this._GenINFO[64])][8])][0]
                      + "_Lv.@" + CustomLists.GuildBonuses[floor(this._GenINFO[64])][9]
                      + "+"
                    graphics.drawString(this._DummyText, round(92
                      + this._DummyNumber), 119)
                graphics.setFont(getFont(109))
                this._DummyList3 = CustomLists.GuildBonuses[floor(this._GenINFO[64])]
                this._DummyText = str(this._DummyList3[3])
                this._DummyText = StringTools.replace(
                    this._DummyText, "{",
                    str(FormatBonuses(ArbitraryCode5Inputs(str(this._DummyList3[6]), this._DummyList3[4], this._DummyList3[5], this._GenINFO[59][floor(this._GenINFO[64])], 0, 0), str(this._DummyList3[6]), this._DummyList3[4], this._DummyList3[5]))
                )
                if "}" in this._DummyText:
                    this._DummyText = StringTools.replace(
                        this._DummyText, "}",
                        str(FormatBonuses(100 - ArbitraryCode5Inputs(str(this._DummyList3[6]), this._DummyList3[4], this._DummyList3[5], this._GenINFO[59][floor(this._GenINFO[64])], 0, 0), str(this._DummyList3[6]), this._DummyList3[4], this._DummyList3[5]))
                    )
                    this._DummyText = StringTools.replace(this._DummyText, "]", str(round(this._GenINFO[59][floor(this._GenINFO[64])]
                      + 10)))
                this._DummyList = []
                this._DummyList.push(193)
                this._DummyList.push(16)
                this._DummyList.push("")
                this._fonto = getFont(109)
                this._DummyList.push(this._fonto)
                if this._GenINFO[64] == 0:
                    if SinTime(0.6) > 0:
                        this._DummyText = "...Storage_Chest_every_week._Next_in_"
                          + TimerDisplay(round(save.TimeAway.ShopRestock
                          + 86400 * save.OptionsListAccount[39]))
                elif this._GenINFO[64] == 9:
                    if SinTime(0.5) > 0:
                        this._DummyText = "...Upgrading_this_DECREASES_the_bonus_%@GP,_but_raises_the_Cap"
                elif round(this._GenINFO[59][floor(this._GenINFO[64])]) < GuildBonuses_entry
                    and SinTime(0.45) > 0.2:
                    this._DummyText = str(this._DummyList3[3])
                    this._DummyText = StringTools.replace(
                        this._DummyText, "{",
                        str(FormatBonuses(ArbitraryCode5Inputs(str(this._DummyList3[6]), this._DummyList3[4], this._DummyList3[5], this._GenINFO[59][floor(this._GenINFO[64])]
                          + 1, 0, 0), str(this._DummyList3[6]), this._DummyList3[4], this._DummyList3[5]))
                    )
                    this._DummyText += "temp(Next_Lv)"
                this._DummyList2 = linesofText(this._DummyText, this._DummyList)
                for index3 in range(len(this._DummyList2)):
                    graphics.drawString(str(this._DummyList2[index3]), 92, round(88
                      + 14 * index3 + 6 * (2 - len(this._DummyList2))))
                if this._GenINFO[93] == 1:
                    graphics.setFont(getFont(223))
                    graphics.drawString(
                        "Upgrading...",
                        round(330 - graphics.font.getTextWidth("Upgrading...")
                          / Engine.SCALE / 2), 75
                    )
                    graphics.drawString(
                        "Please_Wait",
                        round(330 - graphics.font.getTextWidth("Please_Wait")
                          / Engine.SCALE / 2), 88
                    )
        elif this._GenINFO[61] == 3:
            for i in range(2):
                this._DummyText = if i == 0
                    then str(TimerDisplay(save.TimeAway.ShopRestock))
                    else str(TimerDisplay(round(save.TimeAway.ShopRestock
                      + 86400 * save.OptionsListAccount[39])))
                graphics.setFont(getFont(109))
                if round(232 + (314 + this._GuildBonusXoffset2) + graphics.font.getTextWidth(this._DummyText) / Engine.SCALE / 2) < 392:
                    graphics.drawString(
                        this._DummyText,
                        round(232 + (314 + this._GuildBonusXoffset2)
                          - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2), round(137
                          + 180 * i)
                    )
            for i in range(9): # walks save.GuildTasks[1..9]
                this._DummyList3 = CustomLists.GuildGPtasks[floor(save.GuildTasks[i
                  + 1][0])]
                this._DrawY = 167 + 29 * i + 38 * floor(i / 5)
                if save.GuildTasks[i + 1][1] == 1:
                    this._DummyText = if i < 5 then "n" else "o"
                else:
                    this._DummyText = "h"
                this._DummyNumber = round(402 + this._GuildBonusXoffset2)
                graphics.setFont(getFont(318))
                if this._DummyNumber + graphics.font.getTextWidth(this._DummyText) / Engine.SCALE < 392:
                    graphics.drawString(this._DummyText, this._DummyNumber, round(this._DrawY
                      - 3))
                this._DummyText = this._DummyList3[0] + ":"
                this._DummyNumber = round(418 + this._GuildBonusXoffset2)
                graphics.setFont(getFont(109))
                if this._DummyNumber + graphics.font.getTextWidth(this._DummyText) / Engine.SCALE < 392:
                    graphics.drawString(this._DummyText, this._DummyNumber, round(this._DrawY
                      - 1))
                this._DummyNumber = round(418
                  + this._GuildBonusXoffset2
                  + graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE)
                this._DummyNumber4 = this._DummyList3[1]
                this._DummyText = save.GuildTasks[i + 1][2] + ("/" + this._DummyNumber4)
                graphics.setFont(getFont(109))
                if this._DummyNumber + graphics.font.getTextWidth(this._DummyText) / Engine.SCALE < 392:
                    graphics.drawString(this._DummyText, this._DummyNumber, round(this._DrawY
                      - 1))
                if save.GuildTasks[i + 1][1] == 0
                    and save.GuildTasks[i + 1][2] >= this._DummyNumber4:
                    this._DummyText = if i < 5 then "[" else "{"
                else:
                    this._DummyText = if i < 5 then "]" else "}"
                this._DummyNumber = round(624 + this._GuildBonusXoffset2)
                graphics.setFont(getFont(309))
                if this._DummyNumber + graphics.font.getTextWidth(this._DummyText) / Engine.SCALE < 392:
                    graphics.drawString(this._DummyText, this._DummyNumber, round(this._DrawY
                      - 9))
                this._DummyText = str(this._DummyList3[2])
                this._DummyNumber = round(636
                  - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2 + this._GuildBonusXoffset2)
                if this._DummyNumber + graphics.font.getTextWidth(this._DummyText) / Engine.SCALE < 392:
                    graphics.drawString(this._DummyText, this._DummyNumber, round(this._DrawY
                      - 5))
    if "Tutorial" not in getCurrentSceneName():
        if this._GenINFO[90] > -2:
            this._GenINFO[90] = FirebaseStorage.getCreateGuildStatus()
            if this._GenINFO[90] == 0:
                if save.MenuType == 3 and save.OptionsList[12] == 6:
                    graphics.setFont(getFont(223))
                    this._DummyText = "Creating_Guild,_Please_Wait..."
                    graphics.drawString(
                        this._DummyText,
                        round(229 - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2), 312
                    )
            elif this._GenINFO[90] == 1:
                this._GenINFO[90] = -4
                this._GenINFO[76] = -1
                this._GenINFO[57] = this._GenINFO[78]
                save.OptionsListAccount[37] = this._GenINFO[78]
                save.OptionsListAccount[38] = round(CustomLists.GuildIcons[floor(this._GenINFO[85])][1]
                  + this._GenINFO[86])
                this._GenINFO[58] = save.OptionsListAccount[38]
                save.displayData.GN = this._GenINFO[78]
                t = save.displayData
                t.Gi = save.OptionsListAccount[38]
                t = save.OtherPlayers
                t[str(save.UserInfo[0])].ActorEvents_20._Pinfo[2] = save.displayData.GN
                t = save.OtherPlayers
                t[str(save.UserInfo[0])].ActorEvents_20._Pinfo[3] = save.displayData.Gi
                this._GenINFO[55] = FirebaseStorage.getGuildMembers()
                if len(this._GenINFO[55]) == 0:
                    this._DummyList = []
                    this._DummyList.push(save.UserInfo[0])
                    this._DummyList.push("")
                    this._DummyList.push(save.CharacterClass)
                    this._DummyList.push(save.Lv0[0])
                    this._DummyList.push(0)
                    this._DummyList.push(-1)
                    this._DummyList.push(0)
                    this._GenINFO[65].push(0)
                    this._GenINFO[55].push(this._DummyList)
                this._GenINFO[75] = 0
                this._GenINFO[81][0] = 0
                this._GenINFO[76] = -1
                this._TriggerTEXT = "ab1"
                this._customEvent_GuildStuff()
            elif this._GenINFO[90] == -1:
                this._GenINFO[87] = 0
                this._GenINFO[90] = -6
        if this._GenINFO[90] == -6 and save.MenuType == 3 and save.OptionsList[12] == 6:
            graphics.setFont(getFont(315))
            this._DummyText = "Guild_Name_Taken,_try_again!"
            graphics.drawString(
                this._DummyText,
                round(229 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 312
            )
```

**Uses:** `ArbitraryCode5Inputs`, `CommaNotation`, `FormatBonuses`, `NotateNumber`, `SinTime`, `TimerDisplay`, `_customEvent_GuildStuff`, `drawString`, `getTextWidth`, `linesofText`, `push`, `setFont`, `split`, `steamachieve`, `substring`  
**Reads:** `CharacterClass`, `CustomLists`, `GuildTasks`, `Lv0`, `MenuType`, `OptionsList`, `OptionsListAccount`, `OtherPlayers`, `SteamAchieve`, `TimeAway`, `UserInfo`, `displayData`  

### _event_8

**Tables:** `GuildGPtasks[*]`, `GuildGPtasks[*][1]`, `GuildGPtasks[*][2]`, `RANDOlist[26]`

```python
if this.wrapper.enabled and "Tutorial" not in getCurrentSceneName():
    if save.MenuType2TabSelected == 55:
        runLater(10, this.actor) given t:
            for index in range(len(CustomLists.RANDOlist[26])):
                clearFiltersForImage(this._UIinventory7[72][index])
                if save.CurrenciesOwned.NPC[index] <= 0:
                    setFilterForImage(
                        this._UIinventory7[72][index],
                        createBrightnessFilter(-100)
                    )
    if round(save.OptionsListAccount[69]) >= 1
        and save.MenuType2TabSelected < 1
        and save.MenuType2 == 3
        and save.PixelHelperActor[0].ActorEvents_29._UIinventoryOn[171] == 1:
        if this._GenINFO[117] == 1:
            i = 0
            while i < 4:
                s = i++
                if IsXYmouseWithinBounds(477, 560, 136 + 59 * s, 172 + 59 * s) == 1:
                    if save.Money > Tower2Stats("StatueGoldCost", 0, 1 + (s + save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[1]))
                        and save.StatueG[floor(s + save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[1])] == 0:
                        save.Money -= Tower2Stats(
                            "StatueGoldCost", 0, 1 + s
                            + save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[1]
                        )
                        save.StatueG[floor(s + save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[1])] = 1
                        this._DummyNumber6 = s
                          + save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[1]
                        this._DummyText = "F"
                        this._DummyNumber2 = 0
                        this._DummyNumber3 = 0
                        s = save.PlayerDATABASE
                        s = keys(s)
                        i = len(s)
                        r = 0
                        while r < i:
                            temp = s[r++]
                            if temp == save.UserInfo[0]:
                                if save.StatueLevels[floor(this._DummyNumber6)][0] > this._DummyNumber3:
                                    this._DummyNumber3 = save.StatueLevels[floor(this._DummyNumber6)][0]
                                    this._DummyNumber2 = save.StatueLevels[floor(this._DummyNumber6)][1]
                                    this._DummyText = str(temp)
                            elif save.PlayerDATABASE[str(temp)].StatueLevels[floor(this._DummyNumber6)][0] > this._DummyNumber3:
                                this._DummyNumber3 = save.PlayerDATABASE[str(temp)].StatueLevels[floor(this._DummyNumber6)][0]
                                this._DummyNumber2 = save.PlayerDATABASE[str(temp)].StatueLevels[floor(this._DummyNumber6)][1]
                                this._DummyText = str(temp)
                        if "F" != this._DummyText:
                            s = save.PlayerDATABASE
                            s = keys(s)
                            i = len(s)
                            r = 0
                            while r < i:
                                temp = s[r++]
                                save.PlayerDATABASE[str(temp)].StatueLevels[floor(this._DummyNumber6)][0] = this._DummyNumber3
                                save.PlayerDATABASE[str(temp)].StatueLevels[floor(this._DummyNumber6)][1] = this._DummyNumber2
                                if save.UserInfo[0] == temp
                                    and save.UserInfo[0] != this._DummyText:
                                    save.StatueLevels[floor(this._DummyNumber6)][0] = this._DummyNumber3
                                    save.StatueLevels[floor(this._DummyNumber6)][1] = this._DummyNumber2
                            save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[2] = -1
                    break
        if IsXYmouseWithinBounds(325, 403, 76, 124) == 1 and this._GenINFO[117] == 1:
            clearFiltersForImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[172])
            this._GenINFO[117] = 0
            setFilterForImage(
                save.PixelHelperActor[0].ActorEvents_29._UIinventory[173],
                createBrightnessFilter(-20)
            )
            if this._UIinventoryOn7[73] == 1:
                removeImage(this._UIinventory7[73])
                this._UIinventoryOn7[73] = 0
            if this._UIinventoryOn7[74] == 1:
                removeImage(this._UIinventory7[74])
                this._UIinventoryOn7[74] = 0
            if this._UIinventoryOn7[75] == 1:
                removeImage(this._UIinventory7[75])
                this._UIinventoryOn7[75] = 0
            if this._UIinventoryOn7[76] == 1:
                removeImage(this._UIinventory7[76])
                this._UIinventoryOn7[76] = 0
            if this._UIinventoryOn7[77] == 1:
                removeImage(this._UIinventory7[77])
                this._UIinventoryOn7[77] = 0
        elif IsXYmouseWithinBounds(524, 602, 76, 124) == 1 and this._GenINFO[117] == 0:
            clearFiltersForImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[173])
            this._GenINFO[117] = 1
            setFilterForImage(
                save.PixelHelperActor[0].ActorEvents_29._UIinventory[172],
                createBrightnessFilter(-20)
            )
            if this._UIinventoryOn7[73] == 0:
                attachImageToActor(this._UIinventory7[73], this.actor, 329, 139, 1)
                this._UIinventoryOn7[73] = 1
            this._TriggerTEXT = "i"
            this._customEvent_GuildStuff()
        elif IsXYmouseWithinBounds(424, 502, 76, 124) == 1
            and round(save.OptionsListAccount[69]) == 2
            or IsXYmouseWithinBounds(403, 462, 76, 124) == 1
            and round(save.OptionsListAccount[69]) == 3:
            save.PopupType = 166
            save.DummyNumber = 0
            createRecycledActor(
                getActorType(40), -42, 30, 0
            )
        elif IsXYmouseWithinBounds(465, 524, 76, 124) == 1
            and round(save.OptionsListAccount[69]) == 3:
            save.PopupType = 186
            save.DummyNumber = 0
            createRecycledActor(
                getActorType(40), -42, 184, 0
            )
    if (save.MenuType == 0 and save.MenuType2 == 0 or save.MenuType == 6 and save.AttackSelected == -1)
        and len(this._GenINFO[83]) != 0
        and this._GenINFO[83][0] == 0:
        if IsXYmouseWithinBounds(127, 217, 411, 480) == 1:
            if this._GenINFO[84] == 0:
                if "" == save.OptionsListAccount[37] and this._GenINFO[108] == 0:
                    FirebaseStorage.acceptGuildInvite(
                        str(this._GenINFO[82][0][3]),
                        str(save.UserInfo[0]),
                        round(save.CharacterClass),
                        round(save.Lv0[0])
                    )
                else:
                    FirebaseStorage.rejectGuildInvite(str(this._GenINFO[82][0][3]))
                this._GenINFO[82].splice(0, 1)
                this._GenINFO[83].splice(0, 1)
                this._GenINFO[84] = -1
                save.BlockMovement = 3
                this._GenINFO[108] = 1
        elif IsXYmouseWithinBounds(7, 97, 411, 480) == 1:
            if this._GenINFO[84] == 0:
                FirebaseStorage.rejectGuildInvite(str(this._GenINFO[82][0][3]))
            this._GenINFO[82].splice(0, 1)
            this._GenINFO[83].splice(0, 1)
            this._GenINFO[84] = -1
            save.BlockMovement = 2
    if save.MenuType == 3
        and save.OptionsList[12] == 6
        and this._UIinventoryOn7[48] == 1:
        if this._GenINFO[71] == 1
            and (this._GenINFO[61] == 0 and IsXYmouseWithinBounds(340, 392, 121, 200) == 1 or this._GenINFO[61] == 3 and IsXYmouseWithinBounds(26, 78, 121, 200) == 1):
            if "0" != save.OptionsListAccount[37]
                and "" != save.OptionsListAccount[37]
                and this._GenINFO[71] == 1:
                this._GenINFO[71] = 0
                if this._GenINFO[61] != 0:
                    o = this.attributeTweens._GuildBonusXoffset
                    if null == o:
                        (o = new TweenFloat()).doOnUpdate():
                            this._GuildBonusXoffset = o.value
                        this.attributeTweens._GuildBonusXoffset = o
                    o.tween(this._GuildBonusXoffset, 0, Easing.quadInOut, 300)
                    m = this.attributeTweens._GuildBonusXoffset2
                    if null == m:
                        (m = new TweenFloat()).doOnUpdate():
                            this._GuildBonusXoffset2 = m.value
                        this.attributeTweens._GuildBonusXoffset2 = m
                    m.tween(this._GuildBonusXoffset2, 0, Easing.quadInOut, 300)
                    this._GenINFO[61] = 0
                else:
                    g = this.attributeTweens._GuildBonusXoffset2
                    if null == g:
                        (g = new TweenFloat()).doOnUpdate():
                            this._GuildBonusXoffset2 = g.value
                        this.attributeTweens._GuildBonusXoffset2 = g
                    g.tween(this._GuildBonusXoffset2, -314, Easing.quadInOut, 340)
                    this._GenINFO[61] = 3
                runLater(400, this.actor):
                    this._GenINFO[71] = 1
        elif this._GenINFO[61] == 3 and this._GenINFO[71] == 1:
            this._DummyNumber = -1
            if IsXYmouseWithinBounds(300, 365, 156, 300) == 1:
                this._DummyNumber = floor((getMouseY() - 156) / 29)
            elif IsXYmouseWithinBounds(300, 365, 339, 454) == 1:
                this._DummyNumber = 5 + floor((getMouseY() - 339) / 29)
            if this._DummyNumber >= 0:
                this._DummyList3 = CustomLists.GuildGPtasks[floor(save.GuildTasks[floor(this._DummyNumber
                  + 1)][0])]
                if "0" != save.OptionsListAccount[37]
                    and "" != save.OptionsListAccount[37]
                    and save.GuildTasks[floor(this._DummyNumber + 1)][1] == 0
                    and save.GuildTasks[floor(this._DummyNumber + 1)][2] >= this._DummyList3[1]:
                    contributeGP(round(this._DummyList3[2]))
                    TaskProgress(0, 5, "Guild", this._DummyList3[2])
                    save.GuildTasks[floor(this._DummyNumber + 1)][1] = 1
                    this._GenINFO[115] = 0
                    for index2 in range(9):
                        this._DummyNumber4 = CustomLists.GuildGPtasks[floor(save.GuildTasks[index2
                          + 1][0])][1]
                        if save.GuildTasks[index2 + 1][1] == 0
                            and save.GuildTasks[index2 + 1][2] >= this._DummyNumber4:
                            this._GenINFO[115] = 1
                            break
```

**Uses:** `IsXYmouseWithinBounds`, `TaskProgress`, `Tower2Stats`, `_customEvent_GuildStuff`, `contributeGP`, `doOnUpdate`, `splice`, `tween`  
**Reads:** `AttackSelected`, `BlockMovement`, `CharacterClass`, `CurrenciesOwned`, `CustomLists`, `DummyNumber`, `GuildTasks`, `Lv0`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `Money`, `OptionsList`, `OptionsListAccount`, `PixelHelperActor`, `PlayerDATABASE`, `PopupType`, `StatueG`, `StatueLevels`, `UserInfo`  

### _event_CARDS

**Inputs:** `e`

**Tables:** `CardStuff[*][*]`, `CardStuff[*][*][0]`

```python
if this.wrapper.enabled:
    if save.MenuType == 3
        and save.OptionsList[12] == 3
        and this._UIinventoryOn7[32] == 0:
        this._TriggerTEXT = "h"
        this._customEvent_cardStuff()
        this._GenINFO[35] = 1
        this._GenINFO[136] = 0
        this._GenINFO[127] = 0
        attachImageToActor(this._UIinventory7[66], this.actor, 397, 65, 1)
        if this._GenINFO[109] == 2:
            this._GenINFO[127] = 1
            setXForImage(this._UIinventory7[66], 400)
        else:
            moveImageTo(this._UIinventory7[66], 345, 65, 0.3, Easing.expoOut)
        this._UIinventoryOn7[66] = 1
        this._TriggerTEXT = "f"
        this._customEvent_cardStuff()
        attachImageToActor(this._UIinventory7[70][3], this.actor, 397, 65, 1)
        this._UIinventoryOn7[70][3] = 1
        if this._GenINFO[109] == 1:
            this._GenINFO[127] = 1
            setXForImage(this._UIinventory7[70][3], 400)
        else:
            runLater(70, this.actor) given e:
                moveImageTo(this._UIinventory7[70][3], 345, 65, 0.3, Easing.expoOut)
                runLater(350, this.actor):
                    this._GenINFO[127] = 1
        this._TriggerTEXT = "g"
        this._customEvent_cardStuff()
        UnlockHint(0, 18)
        for n in range(16):
            attachImageToActor(this._UIinventory7[38][n], this.actor, 397, 150, 1)
            this._UIinventoryOn7[38][n] = 1
        for n in range(72):
            this._TriggerNUM = n
            this._TriggerTEXT = "z"
            this._customEvent_cardStuff()
            if save.Cards[0][str(this._GenINFO[36][n][0])] > 0:
                this._UIinventory7[34][n] = addImgInst("Cards"
                  + this._GenINFO[36][n][1]
                  + ".png")
            else:
                this._UIinventory7[34][n] = if "Blank" == this._GenINFO[36][n][0]
                    then addImgInst("Blank.png")
                    else addImgInst("CardsBlank.png")
            GrowImgInstREAL(this._UIinventory7[34][n], 0, 0, 0, "OriginCentered")
            attachImageToActor(this._UIinventory7[34][n], this.actor, 404
              + 31 * (n - 8 * floor(n / 8)), 157
              + 43 * floor(n / 8), 1)
            this._DummyNumber4 = RunCodeOfTypeXforThingY("CardLv", str(this._GenINFO[36][n][0]))
            this._UIinventory7[35][n] = if this._DummyNumber4 > 1
                then addImgInst("CardsBorder" + round(this._DummyNumber4) + ".png")
                else addImgInst("CardsBorder1.png")
            GrowImgInstREAL(this._UIinventory7[35][n], 0, 0, 0, "OriginCentered")
            attachImageToActor(this._UIinventory7[35][n], this.actor, 404
              + 31 * (n - 8 * floor(n / 8)), 157
              + 43 * floor(n / 8), 1)
            this._UIinventoryOn7[34][n] = 1
            this._UIinventoryOn7[35][n] = 1
        attachImageToActor(this._UIinventory7[32], this.actor, 393, 65, 1)
        this._UIinventoryOn7[32] = 1
        for n in range(7):
            attachImageToActor(this._UIinventory7[33][n], this.actor, 402
              + 78 * n, 74, 1)
            this._UIinventoryOn7[33][n] = 1
            setFilterForImage(
                this._UIinventory7[33][n],
                createBrightnessFilter(-30)
            )
            if n == 3:
                clearFiltersForImage(this._UIinventory7[33][n])
        this._GenINFO[33] = 1
        if save.PlayerAutoMoveTOGGLE == 1:
            this._UIinventory7[39][0] = addImgInst("cardbar2.png")
        else:
            this._UIinventory7[39][0] = addImgInst("cardbar.png")
        if Language() >= 0:
            this._UIinventory7[39][0] = addImgInst("cardbar"
              + save.Number2Letter[floor(Language())]
              + ".png")
        attachImageToActor(this._UIinventory7[39][0], this.actor, 393, 456, 1)
        this._UIinventoryOn7[39][0] = 1
        if this._GenINFO[132] == 0:
            this._GenINFO[132] = 1
            e = cache.DNSM
            s = addImgInst("Blank.png")
            e.InstaceImgZz2 = s
            e = save.WeeklyBoss
            if null != e[("set" + save.GetPlayersUsernames.indexOf(save.UserInfo[0]))]:
                e = save.WeeklyBoss
                if e[("set" + save.GetPlayersUsernames.indexOf(save.UserInfo[0]))] != 0:
                    e = cache.DNSM
                    s = save.Number2Letter
                    r = save.WeeklyBoss
                    s = getExternalImage(
                        "UImain_"
                        + s[floor(r[("set" + save.GetPlayersUsernames.indexOf(save.UserInfo[0]))])]
                          + ".png"
                    ).clone()
                    e.InstaceImgZz2 = s
                    clearImageUsingMask(
                        cache.DNSM.InstaceImgZz2,
                        getExternalImage("UIbuttons1.png"), 413, 6
                    )
                    clearImageUsingMask(
                        cache.DNSM.InstaceImgZz2,
                        getExternalImage("UIbuttons1.png"), 554, 6
                    )
                    clearImageUsingMask(
                        cache.DNSM.InstaceImgZz2,
                        getExternalImage("UIbuttons1.png"), 619, 6
                    )
                    clearImageUsingMask(
                        cache.DNSM.InstaceImgZz2,
                        getExternalImage("UIbuttonsA1.png"), 477, 6
                    )
                    e = cache.DNSM
                    e.InstaceImgZz2 = getSubImage(
                        cache.DNSM.InstaceImgZz2, 393, 0, 277, 65
                    )
                    e = cache.DNSM
                    e.InstaceImgZz2 = new BitmapWrapper(new Bitmap(cache.DNSM.InstaceImgZz2))
                    cache.DNSM.InstaceImgZz2.set_scaleY(
                        100 * Engine.SCALE / 100
                    )
                    cache.DNSM.InstaceImgZz2.set_scaleX(
                        100 * Engine.SCALE / 100
                    )
            this._UIinventory7[84] = cache.DNSM.InstaceImgZz2
        attachImageToActor(this._UIinventory7[84], this.actor, 393, 474, 1)
        this._UIinventoryOn7[84] = 1
        if "Blank" != this._GenINFO[23]:
            this._TriggerTEXT = "x"
            this._customEvent_cardStuff()
            e = CustomMaps.ImgInstCards
            if str(this._GenINFO[23]) not in CustomMaps.ImgInstCards:
                this._GenINFO[38].enableActorDrawing()
            this._GenINFO[38].moveToLayer(Script.engine.getLayerByName(this.actor.getLayerName()))
            this._GenINFO[38].moveToTop()
            this._TriggerTEXT = "bc"
        else:
            this._TriggerTEXT = "de"
        this._customEvent_cardStuff()
    if this._GenINFO[114] != save.NONdummies[0]:
        this._customEvent_scroll7()
    if save.MenuType == 3
        and save.OptionsList[12] == 3
        and this._UIinventoryOn7[32] == 1:
        if this._GenINFO[127] == 1:
            if this._GenINFO[109] == 1
                and this._UIinventory7[66].get_x() / Engine.SCALE != 31
                or this._GenINFO[109] == 0
                and this._UIinventory7[66].get_x() / Engine.SCALE != 345
                or this._GenINFO[109] == 2
                and this._UIinventory7[66].get_x() / Engine.SCALE != 400:
                setXForImage(this._UIinventory7[66], floor(345 + this._CardSetXoff))
                setXForImage(this._UIinventory7[67][0], floor(401 + this._CardSetXoff))
                setXForImage(this._UIinventory7[67][1], floor(401 + this._CardSetXoff))
                setXForImage(this._UIinventory7[67][2], floor(401 + this._CardSetXoff))
                setXForImage(this._UIinventory7[68][0], floor(592 + this._CardSetXoff))
                setXForImage(this._UIinventory7[68][1], floor(592 + this._CardSetXoff))
                setXForImage(this._UIinventory7[68][2], floor(592 + this._CardSetXoff))
                setXForImage(this._UIinventory7[69][0], floor(592 + this._CardSetXoff))
                setXForImage(this._UIinventory7[69][1], floor(592 + this._CardSetXoff))
                setXForImage(this._UIinventory7[69][2], floor(592 + this._CardSetXoff))
                setXForImage(this._UIinventory7[70][0], floor(625 + this._CardSetXoff))
                setXForImage(this._UIinventory7[70][1], floor(625 + this._CardSetXoff))
                setXForImage(this._UIinventory7[70][2], floor(625 + this._CardSetXoff))
            if this._GenINFO[109] == 2
                and this._UIinventory7[70][3].get_x() / Engine.SCALE != 31
                or this._GenINFO[109] == 0
                and this._UIinventory7[70][3].get_x() / Engine.SCALE != 345
                or this._GenINFO[109] == 1
                and this._UIinventory7[70][3].get_x() / Engine.SCALE != 400:
                setXForImage(this._UIinventory7[70][3], floor(345 + this._FiltersXoff))
                for n in range(16):
                    if this._UIinventoryOn7[70][4 + n] == 1:
                        setXForImage(this._UIinventory7[70][4
                          + n], floor(400 + 141 * (n - 2 * floor(n / 2))
                          + this._FiltersXoff))
                for n in range(16):
                    if this._UIinventoryOn7[70][20 + n] == 1:
                        setXForImage(this._UIinventory7[70][20
                          + n], floor(403 + 141 * (n - 2 * floor(n / 2))
                          + this._FiltersXoff))
        if abs(getMouseY() - this._GenINFO[26]) > 5 and this._GenINFO[27] == 0.5:
            this._GenINFO[39] = 0
            this._GenINFO[35] = 0
            this._GenINFO[27] = 1
        if this._GenINFO[27] == 1 or this._GenINFO[33] == 1:
            if this._GenINFO[27] == 1:
                this._GenINFO[29] = this._GenINFO[28]
                  + (getMouseY() - this._GenINFO[26])
                this._GenINFO[29] = max(-1
                  * this._GenINFO[30][round(len(this._GenINFO[30]) - 1)]
                  + 338, min(this._GenINFO[29], 0))
            for n in range(9):
                this._DRI = n
                this._DummyNumber = this._GenINFO[30][floor(this._GenINFO[31][floor(this._DRI)])]
                  + this._GenINFO[29]
                if this._DummyNumber < -76
                    and this._GenINFO[31][floor(this._DRI)] + 9 < len(this._GenINFO[30]):
                    this._GenINFO[31][floor(this._DRI)] += 9
                    this._DummyNumber = this._GenINFO[30][floor(min(this._GenINFO[31][floor(this._DRI)], len(this._GenINFO[30])
                      - 1))] + this._GenINFO[29]
                elif this._DummyNumber > 352
                    and this._GenINFO[31][floor(this._DRI)] > 8:
                    this._GenINFO[31][floor(this._DRI)] -= 9
                    this._DummyNumber = this._GenINFO[30][floor(max(this._GenINFO[31][floor(this._DRI)], 0))]
                      + this._GenINFO[29]
                this._DummyNumber = 157 + min(max(this._DummyNumber, -76), 352)
                this._DummyNumber6 = round(this._DummyNumber)
                this._DummyList3 = []
                this._DummyList3.push(this._UIinventory7[34][floor(8
                  * this._DRI)].get_y() / Engine.SCALE)
                if not (abs(this._DummyList3[0] - 81) < 4 or abs(this._DummyList3[0] - 509) < 4)
                    or not (abs(this._DummyNumber6 - 81) < 4 or abs(this._DummyNumber6 - 509) < 4)
                    or this._GenINFO[33] == 1:
                    s = 0
                    while s < 8:
                        n = s
                        s += 1
                        if n == 0
                            and this._GenINFO[31][floor(this._DRI)] != this._GenINFO[37][floor(this._DRI)]:
                            for index in range(8):
                                this._GenINFO[37][floor(this._DRI)] = this._GenINFO[31][floor(this._DRI)]
                                this._TriggerNUM = index + 8 * this._DRI
                                this._TriggerTEXT = "z"
                                this._customEvent_cardStuff()
                                removeImage(this._UIinventory7[34][floor(index
                                  + 8 * this._DRI)])
                                if save.Cards[0][str(this._GenINFO[36][floor(index + 8 * this._DRI)][0])] > 0:
                                    this._UIinventory7[34][floor(index
                                      + 8 * this._DRI)] = addImgInst("Cards"
                                      + this._GenINFO[36][floor(index
                                      + 8 * this._DRI)][1]
                                      + ".png")
                                else:
                                    this._UIinventory7[34][floor(index
                                      + 8 * this._DRI)] = if "Blank" == this._GenINFO[36][floor(index
                                      + 8 * this._DRI)][0]
                                        then addImgInst("Blank.png")
                                        else addImgInst("CardsBlank.png")
                                GrowImgInstREAL(this._UIinventory7[34][floor(index
                                  + 8 * this._DRI)], 0, 0, 0, "OriginCentered")
                                attachImageToActor(this._UIinventory7[34][floor(index
                                  + 8 * this._DRI)], this.actor, 404
                                  + 31 * (index - 8 * floor(index / 8)), 150, 1)
                                setOrderForImage(
                                    this._UIinventory7[34][floor(index
                                      + 8 * this._DRI)],
                                    getOrderForImage(this._UIinventory7[32]) - 1
                                )
                                removeImage(this._UIinventory7[35][floor(index
                                  + 8 * this._DRI)])
                                this._DummyNumber4 = RunCodeOfTypeXforThingY("CardLv", str(this._GenINFO[36][floor(index
                                  + 8 * this._DRI)][0]))
                                this._UIinventory7[35][floor(index
                                  + 8 * this._DRI)] = if this._DummyNumber4 > 1
                                    then addImgInst("CardsBorder"
                                      + round(this._DummyNumber4)
                                      + ".png")
                                    else addImgInst("CardsBorder1.png")
                                GrowImgInstREAL(this._UIinventory7[35][floor(index
                                  + 8 * this._DRI)], 0, 0, 0, "OriginCentered")
                                attachImageToActor(this._UIinventory7[35][floor(index
                                  + 8 * this._DRI)], this.actor, 404
                                  + 31 * (index - 8 * floor(index / 8)), 150, 1)
                                setOrderForImage(
                                    this._UIinventory7[35][floor(index
                                      + 8 * this._DRI)],
                                    getOrderForImage(this._UIinventory7[32]) - 1
                                )
                        setYForImage(this._UIinventory7[34][floor(n
                          + 8 * this._DRI)], this._DummyNumber6)
                        setYForImage(this._UIinventory7[35][floor(n
                          + 8 * this._DRI)], this._DummyNumber6)
            for n in range(len(this._UIinventory7[38])):
                this._DummyNumber = if n < round(len(this._GenINFO[32])
                  - 1) then this._GenINFO[32][n]
                  + this._GenINFO[29] else 352
                this._DummyNumber = 155 + min(max(this._DummyNumber, -71), 352)
                setYForImage(this._UIinventory7[38][n], this._DummyNumber)
            this._GenINFO[33] = 0
        if save.PlayerAutoMoveTOGGLE != this._GenINFO[89]:
            if this._UIinventoryOn7[39][0] == 1:
                removeImage(this._UIinventory7[39][0])
            if save.PlayerAutoMoveTOGGLE == 1:
                this._UIinventory7[39][0] = addImgInst("cardbar2.png")
            else:
                this._UIinventory7[39][0] = addImgInst("cardbar.png")
            if Language() >= 0:
                this._UIinventory7[39][0] = addImgInst("cardbar"
                  + save.Number2Letter[floor(Language())]
                  + ".png")
            attachImageToActor(this._UIinventory7[39][0], this.actor, 393, 456, 1)
            if this._UIinventoryOn7[84] == 1:
                bringImageToFront(this._UIinventory7[84])
            this._UIinventoryOn7[39][0] = 1
            this._GenINFO[89] = save.PlayerAutoMoveTOGGLE
            this._TriggerTEXT = "de"
            this._customEvent_cardStuff()
        if DistanceEqn(getMouseX(), getMouseY(), this._GenINFO[137], this._GenINFO[138]) > 18
            and this._GenINFO[137] != 0:
            this._GenINFO[35] = 1
            this._GenINFO[137] = 0
            this._GenINFO[138] = 0
        if this._GenINFO[136] == 0:
            this._GenINFO[134] = "Blank"
            if IsXYmouseWithinBounds(397, 655, 126, 473) == 1
                and this._GenINFO[35] == 1:
                this._DummyNumber = 1000
                for n in range(len(this._UIinventory7[34])):
                    this._DummyNumber2 = DistanceEqn(
                        getMouseX() - 2,
                        getMouseY(),
                        this._UIinventory7[34][n].get_x() / Engine.SCALE,
                        this._UIinventory7[34][n].get_y() / Engine.SCALE
                    )
                    if this._DummyNumber2 < this._DummyNumber:
                        this._DummyNumber = this._DummyNumber2
                        this._DummyNumber3 = n
                if this._DummyNumber3 >= 0
                    and this._UIinventoryOn7[34][floor(this._DummyNumber3)] == 1:
                    this._DummyNumber6 = this._DummyNumber3
                this._DummyNumber2 = this._DummyNumber3
                this._DummyNumber3 = floor(this._DummyNumber3 / 8)
                this._DummyNumber3 = round(this._GenINFO[31][floor(this._DummyNumber3)])
                this._DummyNumber = 0
                this._DummyNumber4 = 0
                for n in range(len(this._GenINFO[34])):
                    if this._DummyNumber3 >= this._GenINFO[34][n]:
                        this._DummyNumber4 = n
                        this._DummyNumber = this._DummyNumber3 - this._GenINFO[34][n]
                this._DummyNumber3 = floor((max(min(getMouseX(), 640), 404) - 404) / 31)
                this._GenINFO[47] = this._DummyNumber4
                this._DummyText = str(CustomLists.CardStuff[floor(this._DummyNumber4)][round(this._DummyNumber3
                  + 8 * this._DummyNumber)][0])
                if save.Cards[0][this._DummyText] > 0:
                    this._GenINFO[44] = CustomLists.CardStuff[floor(this._DummyNumber4)][round(this._DummyNumber3
                      + 8 * this._DummyNumber)]
                    this._GenINFO[42] = "Blank"
                    this._GenINFO[134] = this._DummyText
                    e = CustomMaps.ImgInstCards
                    if str(this._GenINFO[134]) not in CustomMaps.ImgInstCards:
                        this._GenINFO[38].enableActorDrawing()
                    this._DummyList2 = CustomMaps.MonsterDrops[str(this._GenINFO[134])]
                    this._GenINFO[40] = []
                    for index2 in range(len(this._DummyList2)):
                        this._DummyList = []
                        if "N/A" == this._DummyList2[index2][3]
                            and "Cards" not in str(this._DummyList2[index2][0])
                            and "COIN" != this._DummyList2[index2][0]:
                            this._DummyList.push(this._DummyList2[index2][0])
                            this._DummyList.push(this._DummyList2[index2][1])
                            this._GenINFO[40].push(this._DummyList)
            if this._GenINFO[23] != this._GenINFO[134]:
                this._GenINFO[23] = this._GenINFO[134]
                if "Blank" == this._GenINFO[23]:
                    this._GenINFO[38].disableActorDrawing()
                else:
                    this._UIinventory7[34][floor(this._DummyNumber6)].set_rotation(-18)
                    spinImageTo(this._UIinventory7[34][floor(this._DummyNumber6)], 0, 1, Easing.backOut)
                    this._UIinventory7[35][floor(this._DummyNumber6)].set_rotation(-18)
                    spinImageTo(this._UIinventory7[35][floor(this._DummyNumber6)], 0, 1, Easing.backOut)
        if not (this._GenINFO[23] == this._GenINFO[24]
            and this._GenINFO[42] == this._GenINFO[43]):
            if "Blank" == this._GenINFO[23]:
                this._TriggerTEXT = "bde"
            else:
                this._TriggerTEXT = "y"
                this._customEvent_cardStuff()
                this._TriggerTEXT = "bc"
            this._customEvent_cardStuff()
            this._GenINFO[24] = this._GenINFO[23]
            this._GenINFO[43] = this._GenINFO[42]
    elif not (save.MenuType == 3
        and save.OptionsList[12] == 3
        or this._UIinventoryOn7[32] != 1):
        this._GenINFO[38].disableActorDrawing()
        this._TriggerTEXT = "abd"
        this._customEvent_cardStuff()
```

**Uses:** `DistanceEqn`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `Language`, `RunCodeOfTypeXforThingY`, `UnlockHint`, `_customEvent_cardStuff`, `_customEvent_scroll7`, `addImgInst`, `clone`, `disableActorDrawing`, `enableActorDrawing`, `getLayerByName`, `getLayerName`, `get_x`, `get_y`, `indexOf`, `moveToLayer`, `moveToTop`, `push`, `set_rotation`, `set_scaleX`, `set_scaleY`  
**Reads:** `Cards`, `CustomLists`, `CustomMaps`, `DummyNumbersStatManager`, `GetPlayersUsernames`, `MenuType`, `NONdummies`, `Number2Letter`, `OptionsList`, `PlayerAutoMoveTOGGLE`, `UserInfo`, `WeeklyBoss`  

### _event_EveryNsecs2

**Inputs:** `e`

**Tables:** `GuildGPtasks[*][1]`

```python
if this.wrapper.enabled:
    this._GenINFO[115] = 0
    for index in range(9):
        this._DummyNumber4 = CustomLists.GuildGPtasks[floor(save.GuildTasks[index
          + 1][0])][1]
        if save.GuildTasks[index + 1][1] == 0
            and save.GuildTasks[index + 1][2] >= this._DummyNumber4:
            this._GenINFO[115] = 1
            break
```

**Reads:** `CustomLists`, `GuildTasks`  

### _event_GUILDS

**Inputs:** `e`

**Tables:** `GuildBonuses[*][10]`, `GuildBonuses[*][11]`, `GuildBonuses[*][1]`, `GuildBonuses[*][2]`, `GuildIcons[*][1]`

```python
if this.wrapper.enabled:
    if save.MenuType == 3
        and save.OptionsList[12] == 6
        and this._UIinventoryOn7[48] == 0:
        this._GenINFO[55] = FirebaseStorage.getGuildMembers()
        UnlockHint(0, 25)
        this._DummyNumber = FirebaseStorage.getGuildPoints()
        for t in range(18):
            if save.GuildTasks[0][t] != 0:
                this._DummyNumber += round(ArbitraryCode5Inputs("PtsSpentOnGuildBonus", CustomLists.GuildBonuses[t][10], CustomLists.GuildBonuses[t][11], save.GuildTasks[0][t], 0, 0))
        this._GenINFO[96] = this._DummyNumber
        this._GenINFO[97] = InputsTxtAndNUM("GuildGpREQ", this._GenINFO[96])
        this._GenINFO[98] = InputsTxtAndNUM("GuildLv", this._GenINFO[96])
        this._GenINFO[99] = InputsTxtAndNUM("GuildMaxMembers", this._GenINFO[98])
        this._GenINFO[100] = InputsTxtAndNUM("GuildGpREQprev", this._GenINFO[96])
        this._GenINFO[102] = max(this._GenINFO[102], this._GenINFO[96])
        this._GenINFO[96] = max(this._GenINFO[102], this._GenINFO[96])
        if "" == save.OptionsListAccount[37]:
            this._GuildBonusXoffset2 = 0
            this._GuildBonusXoffset = 0
            this._GenINFO[61] = 0
            this._GenINFO[97] = 10
            this._GenINFO[98] = 1
            this._GenINFO[99] = 0
            this._GenINFO[100] = 0
        attachImageToActor(this._UIinventory7[49], this.actor, floor(393
          + this._GuildBonusXoffset), 65, 1)
        this._UIinventoryOn7[49] = 1
        this._DummyNumber = if this._GenINFO[61] == 1 then this._GuildBonusXoffset else 0
        for t in range(18):
            attachImageToActor(
                this._UIinventory7[57][t], this.actor,
                round(CustomLists.GuildBonuses[t][1] + 314 + this._DummyNumber),
                floor(CustomLists.GuildBonuses[t][2]), 1
            )
            this._UIinventoryOn7[57][t] = 1
            attachImageToActor(
                this._UIinventory7[61][t], this.actor,
                round(CustomLists.GuildBonuses[t][1] + 313 + this._DummyNumber),
                floor(CustomLists.GuildBonuses[t][2]), 1
            )
            this._UIinventoryOn7[61][t] = 1
        attachImageToActor(this._UIinventory7[58], this.actor, floor(608
          + this._DummyNumber), 101, 1)
        this._UIinventoryOn7[58] = 1
        this._DummyNumber = if this._GenINFO[61] == 2 then this._GuildBonusXoffset else 0
        attachImageToActor(this._UIinventory7[60], this.actor, floor(402
          + this._DummyNumber), 69, 1)
        this._UIinventoryOn7[60] = 1
        attachImageToActor(this._UIinventory7[63][0], this.actor, 345, 65, 1)
        this._UIinventoryOn7[63][0] = 1
        this._customEvent_GuildGPcheck()
        attachImageToActor(this._UIinventory7[48], this.actor, 393, 65, 1)
        this._UIinventoryOn7[48] = 1
        this._UIinventory7[50] = addImgInst("Gflag"
          + min(45, max(1, this._GenINFO[98]))
          + ".png")
        if "" == save.OptionsListAccount[37]:
            this._UIinventory7[50] = addImgInst("Blank.png")
        attachImageToActor(this._UIinventory7[50], this.actor, 401, 122, 1)
        this._UIinventoryOn7[50] = 1
        attachImageToActor(this._UIinventory7[51], this.actor, 400, 171, 1)
        this._UIinventoryOn7[51] = 1
        attachImageToActor(this._UIinventory7[52], this.actor, 403, 177, 1)
        this._UIinventoryOn7[52] = 1
        attachImageToActor(this._UIinventory7[55], this.actor, 932, round(this._GenINFO[69]), 1)
        this._UIinventoryOn7[55] = 1
        this._UIinventory7[56] = addImgInst("G2icon"
          + save.OptionsListAccount[38]
          + ".png")
        if "" == save.OptionsListAccount[37]:
            this._UIinventory7[56] = addImgInst("Blank.png")
        attachImageToActor(this._UIinventory7[56], this.actor, 472, 129, 1)
        this._UIinventoryOn7[56] = 1
        AdjustImgInst("width", this._UIinventory7[52], 434
          * ceil(100 * min(1, max(0, (this._GenINFO[96] - this._GenINFO[100]) / (this._GenINFO[97] - this._GenINFO[100])))))
        if "" == save.OptionsListAccount[37]:
            AdjustImgInst("width", this._UIinventory7[52], 0)
        this._GenINFO[76] = -1
        this._GenINFO[66] = -1
        if len(this._GenINFO[55]) == 0:
            this._TriggerTEXT = "ab5"
        elif this._GenINFO[75] <= 1:
            this._TriggerTEXT = "ab1"
        else:
            this._TriggerTEXT = "ab2"
        this._customEvent_GuildStuff()
    elif save.MenuType == 3
        and save.OptionsList[12] == 6
        and this._UIinventoryOn7[48] == 1:
        if len(FirebaseStorage.getGuildMembers()) < len(this._GenINFO[55]):
            this._DummyList = []
            for t in range(len(this._GenINFO[55])):
                this._DummyList.push(this._GenINFO[55][t][7])
            this._DummyList2 = []
            for t in range(len(FirebaseStorage.getGuildMembers())):
                this._DummyList2.push(FirebaseStorage.getGuildMembers()[t][7])
            this._DummyList3 = []
            for t in range(len(this._DummyList)):
                if this._DummyList[t] not in this._DummyList2:
                    this._DummyList3.push(t)
            for t in range(len(this._DummyList3)):
                this._DummyRepeatIndex = t
                HxOverrides.remove(this._GenINFO[65], this._DummyList3[t])
                for s in range(len(this._GenINFO[65])):
                    if this._GenINFO[65][s] > this._DummyList3[floor(this._DummyRepeatIndex)]:
                        this._GenINFO[65][s] -= 1
                for s in range(len(this._DummyList3)):
                    if this._DummyList3[s] > this._DummyList3[floor(this._DummyRepeatIndex)]:
                        this._DummyList3[s] = round(this._DummyList3[s] - 1)
            this._GenINFO[66] = -1
            if this._GenINFO[75] <= 1:
                this._TriggerTEXT = "ab1"
            else:
                this._TriggerTEXT = "ab2"
            this._customEvent_GuildStuff()
            this._GenINFO[55] = FirebaseStorage.getGuildMembers()
            if 7 + this._GenINFO[62] > len(this._GenINFO[55]):
                this._GenINFO[62] = max(len(this._GenINFO[55]) - 7, 0)
                this._GenINFO[67] = floor((this._GenINFO[69] - 223)
                  / 219 * max(34 * (len(this._GenINFO[55]) - 7), 0))
                this._TriggerTEXT = "a"
                this._customEvent_GuildStuff()
        this._GenINFO[55] = FirebaseStorage.getGuildMembers()
        if this._GenINFO[93] == 1
            and this._GenINFO[95] == this._GenINFO[59][floor(this._GenINFO[94])]:
            this._GenINFO[93] = 0
            this._GenINFO[56] = FirebaseStorage.getGuildPoints()
            this._TriggerTEXT = "f"
            this._customEvent_GuildStuff()
        while len(this._GenINFO[55]) > len(this._GenINFO[65]):
            this._GenINFO[65].push(round(len(this._GenINFO[65])))
        if this._UIinventoryOn7[49] == 1:
            setXForImage(this._UIinventory7[49], 393 + this._GuildBonusXoffset)
        if this._GenINFO[61] == 1
            or this._GenINFO[61] != 2
            and this._UIinventory7[58].get_x() / Engine.SCALE < 605:
            for index in range(18):
                if this._UIinventoryOn7[57][index] == 1:
                    setXForImage(
                        this._UIinventory7[57][index],
                        round(CustomLists.GuildBonuses[index][1]
                          + 314 + this._GuildBonusXoffset)
                    )
                if this._UIinventoryOn7[61][index] == 1:
                    setXForImage(
                        this._UIinventory7[61][index],
                        round(CustomLists.GuildBonuses[index][1]
                          + 313 + this._GuildBonusXoffset)
                    )
            if this._UIinventoryOn7[58] == 1:
                setXForImage(this._UIinventory7[58], 608 + this._GuildBonusXoffset)
        if (this._GenINFO[61] == 2 or this._GenINFO[61] != 1 and this._UIinventory7[60].get_x() / Engine.SCALE < 399)
            and this._UIinventoryOn7[60] == 1:
            setXForImage(this._UIinventory7[60], 402 + this._GuildBonusXoffset)
        if this._UIinventoryOn7[63][0] == 1:
            setXForImage(this._UIinventory7[63][0], round(345
              + this._GuildBonusXoffset2
              - this._GuildBonusXoffset / 6))
        if this._GenINFO[77] != this._GenINFO[76]:
            this._InputText = ""
            if this._UIinventoryOn7[59] == 1:
                removeImage(this._UIinventory7[59])
                this._UIinventoryOn7[59] = 0
                this._GenINFO[81][0] = 0
            if not (this._GenINFO[76] != 0
                and this._GenINFO[76] != 3
                and this._GenINFO[76] != 5
                and this._GenINFO[76] != 999):
                FirebaseStorage.showKeyboard(0)
                this._GenINFO[81][0] = 1
            for t in range(len(this._UIinventoryOn7[62])):
                if this._UIinventoryOn7[62][t] == 1:
                    removeImage(this._UIinventory7[62][t])
                    this._UIinventoryOn7[62][t] = 0
            if this._GenINFO[76] >= 0:
                this._UIinventory7[59] = addImgInst("Gpopup"
                  + this._GenINFO[76] + ".png")
                if this._GenINFO[76] == 7:
                    attachImageToActor(this._UIinventory7[59], this.actor, 123, 152, 1)
                    for index2 in range(5):
                        this._UIinventory7[62][index2] = addImgInst("G2icon"
                          + str(this._GenINFO[92][index2]).split(",")[0]
                          + ".png")
                        attachImageToActor(this._UIinventory7[62][index2], this.actor, 136, 190
                          + 44 * index2, 1)
                        this._UIinventoryOn7[62][index2] = 1
                else:
                    attachImageToActor(this._UIinventory7[59], this.actor, 123, 187, 1)
                this._UIinventoryOn7[59] = 1
            if this._GenINFO[76] == 5:
                this._TriggerTEXT = "g"
                this._customEvent_GuildStuff()
            this._GenINFO[77] = this._GenINFO[76]
        if round(CustomLists.GuildIcons[floor(this._GenINFO[85])][1] + this._GenINFO[86]) != this._GenINFO[88]:
            this._TriggerTEXT = "g"
            this._customEvent_GuildStuff()
            this._GenINFO[88] = round(CustomLists.GuildIcons[floor(this._GenINFO[85])][1]
              + this._GenINFO[86])
        if this._GenINFO[58] != save.OptionsListAccount[38]:
            if this._UIinventoryOn7[56] == 1:
                removeImage(this._UIinventory7[56])
            if "0" == save.OptionsListAccount[37] or "" == save.OptionsListAccount[37]:
                this._UIinventory7[56] = addImgInst("Blank.png")
            else:
                this._UIinventory7[56] = addImgInst("G2icon"
                  + save.OptionsListAccount[38]
                  + ".png")
            this._UIinventoryOn7[56] = 1
            attachImageToActor(this._UIinventory7[56], this.actor, 475, 132, 1)
            this._GenINFO[58] = save.OptionsListAccount[38]
        if this._GenINFO[91] >= 1:
            this._GenINFO[79] = FirebaseStorage.getGuildApplicants()
            this._GenINFO[91] = 0
            this._TriggerTEXT = "f"
            this._customEvent_GuildStuff()
            this._TriggerTEXT = "h"
            this._customEvent_GuildStuff()
            this._DummyNumber = FirebaseStorage.getGuildPoints()
            for index3 in range(18):
                if save.GuildTasks[0][index3] != 0:
                    this._DummyNumber += round(ArbitraryCode5Inputs("PtsSpentOnGuildBonus", CustomLists.GuildBonuses[index3][10], CustomLists.GuildBonuses[index3][11], save.GuildTasks[0][index3], 0, 0))
            this._GenINFO[96] = this._DummyNumber
            this._GenINFO[97] = InputsTxtAndNUM("GuildGpREQ", this._GenINFO[96])
            this._GenINFO[98] = InputsTxtAndNUM("GuildLv", this._GenINFO[96])
            this._GenINFO[99] = InputsTxtAndNUM("GuildMaxMembers", this._GenINFO[98])
            this._GenINFO[100] = InputsTxtAndNUM("GuildGpREQprev", this._GenINFO[96])
            this._GenINFO[102] = max(this._GenINFO[102], this._GenINFO[96])
            this._GenINFO[96] = max(this._GenINFO[102], this._GenINFO[96])
            if this._GenINFO[98] != this._GenINFO[101]:
                this._GenINFO[101] = this._GenINFO[98]
                if this._UIinventoryOn7[50] == 1:
                    removeImage(this._UIinventory7[50])
                this._UIinventory7[50] = addImgInst("Gflag"
                  + min(45, max(1, this._GenINFO[98]))
                  + ".png")
                if "" == save.OptionsListAccount[37]:
                    this._UIinventory7[50] = addImgInst("Blank.png")
                attachImageToActor(this._UIinventory7[50], this.actor, 401, 122, 1)
            AdjustImgInst("width", this._UIinventory7[52], 434
              * ceil(100 * min(1, max(0, (this._GenINFO[96] - this._GenINFO[100]) / (this._GenINFO[97] - this._GenINFO[100])))))
            if "" == save.OptionsListAccount[37]:
                AdjustImgInst("width", this._UIinventory7[52], 0)
    elif (save.MenuType != 3 or save.OptionsList[12] != 6)
        and this._UIinventoryOn7[48] == 1:
        for index4 in range(16):
            this._DummyRepeatIndex = index4
            if this._DummyRepeatIndex in (5, 6, 9, 13, 14, 15):
                for index5 in range(len(this._UIinventory7[floor(48 + this._DummyRepeatIndex)])):
                    if this._UIinventoryOn7[floor(48 + this._DummyRepeatIndex)][index5] == 1:
                        removeImage(this._UIinventory7[floor(48
                          + this._DummyRepeatIndex)][index5])
                        this._UIinventoryOn7[floor(48
                          + this._DummyRepeatIndex)][index5] = 0
            elif this._UIinventoryOn7[floor(48 + this._DummyRepeatIndex)] == 1:
                removeImage(this._UIinventory7[floor(48 + this._DummyRepeatIndex)])
                this._UIinventoryOn7[floor(48 + this._DummyRepeatIndex)] = 0
    if "Tutorial" not in getCurrentSceneName()
        and save.NONdummies[0] != this._GenINFO[74]
        and save.MenuType == 3
        and save.OptionsList[12] == 6
        and this._UIinventoryOn7[48] == 1:
        this._TriggerTEXT = "d"
        this._customEvent_GuildStuff()
```

**Uses:** `AdjustImgInst`, `ArbitraryCode5Inputs`, `InputsTxtAndNUM`, `UnlockHint`, `_customEvent_GuildGPcheck`, `_customEvent_GuildStuff`, `addImgInst`, `get_x`, `push`, `split`  
**Reads:** `CustomLists`, `GuildTasks`, `MenuType`, `NONdummies`, `OptionsList`, `OptionsListAccount`  

### _event_Release

**Tables:** `CardSets`, `CardSets[*][0]`, `CardSets[*][1]`, `CardStuff[*][*]`, `CardStuff[*][*][0]`

```python
if this.wrapper.enabled:
    if save.MenuType == 3
        and save.OptionsList[12] == 3
        and this._UIinventoryOn7[32] == 1:
        if this._UIinventoryOn7[41] == 1:
            if save.Lv0[0] > 29:
                i = true
            else:
                s = save.PlayerDATABASE
                i = str(save.GetPlayersUsernames[0])
                i = s[i].Lv0[0] > 29
            if i:
                for index in range(7):
                    if IsXYmouseWithinBounds(679 + 36 * index, 714 + 36 * index, 207, 266) == 1:
                        if index != save.PlayerStuff[2] and index < this._GenINFO[122]:
                            save.CardPreset[floor(save.PlayerStuff[2])] = FirebaseStorage.deepCopyList(save.Cards[2])
                            save.PlayerStuff[2] = index
                            save.Cards[2] = FirebaseStorage.deepCopyList(save.CardPreset[index])
                            this._TriggerTEXT = "de"
                            this._customEvent_cardStuff()
                            save.DummyNumber4 = TalentCalc(-4)
                        break
        this._GenINFO[27] = 0
        if IsXYmouseWithinBounds(397, 655, 126, 473) == 1:
            if this._GenINFO[35] == 1:
                this._DummyNumber = 1000
                for temp in range(len(this._UIinventory7[34])):
                    this._DummyNumber2 = DistanceEqn(
                        getMouseX() - 2,
                        getMouseY(),
                        this._UIinventory7[34][temp].get_x() / Engine.SCALE,
                        this._UIinventory7[34][temp].get_y() / Engine.SCALE
                    )
                    if this._DummyNumber2 < this._DummyNumber:
                        this._DummyNumber = this._DummyNumber2
                        this._DummyNumber3 = temp
                if this._DummyNumber3 >= 0
                    and this._UIinventoryOn7[34][floor(this._DummyNumber3)] == 1:
                    this._DummyNumber6 = this._DummyNumber3
                this._DummyNumber2 = this._DummyNumber3
                this._DummyNumber3 = floor(this._DummyNumber3 / 8)
                this._DummyNumber3 = round(this._GenINFO[31][floor(this._DummyNumber3)])
                this._DummyNumber = 0
                this._DummyNumber4 = 0
                for temp in range(len(this._GenINFO[34])):
                    if this._DummyNumber3 >= this._GenINFO[34][temp]:
                        this._DummyNumber4 = temp
                        this._DummyNumber = this._DummyNumber3 - this._GenINFO[34][temp]
                this._DummyNumber3 = floor((max(min(getMouseX(), 640), 404) - 404) / 31)
                this._GenINFO[47] = this._DummyNumber4
                this._DummyText = str(CustomLists.CardStuff[floor(this._DummyNumber4)][round(this._DummyNumber3
                  + 8 * this._DummyNumber)][0])
                if this._GenINFO[23] == this._DummyText and this._GenINFO[136] == 1:
                    if "Blank" == this._GenINFO[23]
                        or this._GenINFO[23] in save.Cards[2]:
                        if "Blank" != this._GenINFO[23]
                            and this._GenINFO[23] in save.Cards[2]:
                            for index2 in range(floor(this._GenINFO[48])):
                                if save.Cards[2][index2] == this._GenINFO[23]:
                                    save.Cards[2][index2] = "B"
                                    save.DummyNumber4 = TalentCalc(-4)
                                    break
                    else:
                        for index3 in range(floor(this._GenINFO[48])):
                            if "B" == save.Cards[2][index3]:
                                save.Cards[2][index3] = this._GenINFO[23]
                                save.DummyNumber4 = TalentCalc(-4)
                                break
                    this._GenINFO[42] = "Blank"
                    this._GenINFO[23] = "Blank"
                    this._GenINFO[136] = 0
                    this._GenINFO[38].disableActorDrawing()
                    this._GenINFO[35] = 0
                    this._GenINFO[137] = getMouseX()
                    this._GenINFO[138] = getMouseY()
                    AdjustImgInst("width", this._UIinventory7[34][floor(this._DummyNumber6)], 25)
                    AdjustImgInst("height", this._UIinventory7[34][floor(this._DummyNumber6)], 25)
                    AdjustImgInst("width", this._UIinventory7[35][floor(this._DummyNumber6)], 25)
                    AdjustImgInst("height", this._UIinventory7[35][floor(this._DummyNumber6)], 25)
                    GrowImgInstREAL(this._UIinventory7[34][floor(this._DummyNumber6)], 100, 100, 0.7, "Bounce Out")
                    GrowImgInstREAL(this._UIinventory7[35][floor(this._DummyNumber6)], 100, 100, 0.7, "Bounce Out")
                elif save.Cards[0][this._DummyText] > 0:
                    this._GenINFO[44] = CustomLists.CardStuff[floor(this._DummyNumber4)][round(this._DummyNumber3
                      + 8 * this._DummyNumber)]
                    this._GenINFO[42] = "Blank"
                    this._GenINFO[23] = this._DummyText
                    this._GenINFO[136] = 1
                    for temp in range(len(this._UIinventory7[34])):
                        if this._UIinventoryOn7[34][temp] == 1
                            and this._UIinventoryOn7[35][temp] == 1:
                            GrowImgInstREAL(this._UIinventory7[34][temp], 100, 100, 0.25, "none")
                            GrowImgInstREAL(this._UIinventory7[35][temp], 100, 100, 0.25, "none")
                    GrowImgInstREAL(this._UIinventory7[34][floor(this._DummyNumber6)], 130, 130, 0.25, "Back Out")
                    GrowImgInstREAL(this._UIinventory7[35][floor(this._DummyNumber6)], 130, 130, 0.25, "Back Out")
                    s = CustomMaps.ImgInstCards
                    if str(this._GenINFO[23]) not in CustomMaps.ImgInstCards:
                        this._GenINFO[38].enableActorDrawing()
                    this._DummyList2 = CustomMaps.MonsterDrops[str(this._GenINFO[23])]
                    this._GenINFO[40] = []
                    for temp in range(len(this._DummyList2)):
                        this._DummyList = []
                        if "N/A" == this._DummyList2[temp][3]
                            and "Cards" not in str(this._DummyList2[temp][0])
                            and "COIN" != this._DummyList2[temp][0]:
                            this._DummyList.push(this._DummyList2[temp][0])
                            this._DummyList.push(this._DummyList2[temp][1])
                            this._GenINFO[40].push(this._DummyList)
                elif "Blank" == this._DummyText:
                    this._GenINFO[42] = "Blank"
                    this._GenINFO[23] = "Blank"
                    this._GenINFO[38].disableActorDrawing()
            else:
                this._GenINFO[35] = 1
        elif IsXYmouseWithinBounds(854, 929, 138, 221) == 1:
            if this._GenINFO[46] == 1:
                this._GenINFO[46] = 0
                this._GenINFO[38].setCurrentFrame(floor(this._GenINFO[38].ActorEvents_1._DeathFrame))
        elif IsXYmouseWithinBounds(665, 940, 238, 454) == 1:
            if "Blank" != this._GenINFO[23]:
                if IsXYmouseWithinBounds(872, 937, 420, 454) == 1:
                    if "Blank" != this._GenINFO[23]:
                        if RunCodeOfTypeXforThingY("CardLv", str(this._GenINFO[23])) == 4:
                            if save.OptionsListAccount[92] > 0.5:
                                s = save.Cards[0]
                                i = str(this._GenINFO[23])
                                temp = save.Cards[0][str(this._GenINFO[23])]
                                  + (RunCodeOfTypeXforThingY("CardsTillNextLV", str(this._GenINFO[23]))
                                  + 2)
                                s[i] = temp
                                save.OptionsListAccount[92] = round(save.OptionsListAccount[92]
                                  - 1)
                                for temp in range(len(this._UIinventory7[35])):
                                    this._DRI = temp
                                    if this._GenINFO[36][floor(this._DRI)][0] == this._GenINFO[23]
                                        and this._UIinventoryOn7[35][temp] == 1:
                                        this._DummyNumber = this._UIinventory7[35][floor(this._DRI)].get_y()
                                          / Engine.SCALE
                                        removeImage(this._UIinventory7[35][floor(this._DRI)])
                                        this._UIinventory7[35][floor(this._DRI)] = addImgInst("CardsBorder5.png")
                                        attachImageToActor(this._UIinventory7[35][floor(this._DRI)], this.actor, 404
                                          + 31 * (temp - 8 * floor(temp / 8)), ceil(this._DummyNumber + 1), 1)
                                        setOrderForImage(
                                            this._UIinventory7[35][floor(this._DRI)],
                                            getOrderForImage(this._UIinventory7[32]) - 1
                                        )
                                        break
                            else:
                                GemShop(1, 3, 5)
                        elif RunCodeOfTypeXforThingY("CardLv", str(this._GenINFO[23])) == 5:
                            if save.OptionsListAccount[156] > 0.5:
                                save.OptionsListAccount[156] = round(save.OptionsListAccount[156]
                                  - 1)
                                s = save.Cards[0]
                                i = str(this._GenINFO[23])
                                temp = save.Cards[0][str(this._GenINFO[23])]
                                  + (RunCodeOfTypeXforThingY("CardsTillNextLV", str(this._GenINFO[23]))
                                  + 2)
                                s[i] = temp
                                save.OptionsListAccount[155] += (","
                                  + this._GenINFO[23])
                                for temp in range(len(this._UIinventory7[35])):
                                    this._DRI = temp
                                    if this._GenINFO[36][floor(this._DRI)][0] == this._GenINFO[23]
                                        and this._UIinventoryOn7[35][temp] == 1:
                                        this._DummyNumber = this._UIinventory7[35][floor(this._DRI)].get_y()
                                          / Engine.SCALE
                                        removeImage(this._UIinventory7[35][floor(this._DRI)])
                                        this._UIinventory7[35][floor(this._DRI)] = addImgInst("CardsBorder6.png")
                                        attachImageToActor(this._UIinventory7[35][floor(this._DRI)], this.actor, 404
                                          + 31 * (temp - 8 * floor(temp / 8)), ceil(this._DummyNumber + 1), 1)
                                        setOrderForImage(
                                            this._UIinventory7[35][floor(this._DRI)],
                                            getOrderForImage(this._UIinventory7[32]) - 1
                                        )
                                        break
                        elif RunCodeOfTypeXforThingY("CardLv", str(this._GenINFO[23])) == 6
                            and save.OptionsListAccount[602] > 0.5:
                            save.OptionsListAccount[602] = round(save.OptionsListAccount[602]
                              - 1)
                            s = save.Cards[0]
                            i = str(this._GenINFO[23])
                            temp = save.Cards[0][str(this._GenINFO[23])]
                              + (RunCodeOfTypeXforThingY("CardsTillNextLV", str(this._GenINFO[23]))
                              + 2)
                            s[i] = temp
                            save.OptionsListAccount[603] += ("," + this._GenINFO[23])
                            for temp in range(len(this._UIinventory7[35])):
                                this._DRI = temp
                                if this._GenINFO[36][floor(this._DRI)][0] == this._GenINFO[23]
                                    and this._UIinventoryOn7[35][temp] == 1:
                                    this._DummyNumber = this._UIinventory7[35][floor(this._DRI)].get_y()
                                      / Engine.SCALE
                                    removeImage(this._UIinventory7[35][floor(this._DRI)])
                                    this._UIinventory7[35][floor(this._DRI)] = addImgInst("CardsBorder7.png")
                                    attachImageToActor(this._UIinventory7[35][floor(this._DRI)], this.actor, 404
                                      + 31 * (temp - 8 * floor(temp / 8)), ceil(this._DummyNumber + 1), 1)
                                    setOrderForImage(
                                        this._UIinventory7[35][floor(this._DRI)],
                                        getOrderForImage(this._UIinventory7[32]) - 1
                                    )
                                    break
                else:
                    this._DummyNumber = floor((getMouseX() - 655) / 140) + 2
                        * floor((getMouseY() - 238) / 44)
                    if this._DummyNumber < len(this._GenINFO[40]):
                        if "DropTable" in str(this._GenINFO[40][floor(this._DummyNumber)][0]):
                            this._GenINFO[42] = this._GenINFO[40][floor(this._DummyNumber)][0]
                            this._DummyList2 = CustomMaps.DropTables[str(this._GenINFO[42])]
                            this._GenINFO[40] = []
                            for index4 in range(len(this._DummyList2)):
                                this._DummyList = []
                                if "N/A" == this._DummyList2[index4][3]
                                    and "Cards" not in str(this._DummyList2[index4][0])
                                    and "COIN" != this._DummyList2[index4][0]:
                                    this._DummyList.push(this._DummyList2[index4][0])
                                    this._DummyList.push(this._DummyList2[index4][1])
                                    this._GenINFO[40].push(this._DummyList)
                        else:
                            s = save.ItemDefinitionsGET
                            if str(this._GenINFO[40][floor(this._DummyNumber)][0]) in save.ItemDefinitionsGET:
                                this._DummyNumber6 = 0
                                for index5 in range(floor(Thingies("Filterslots", 0, 0))):
                                    if save.PrinterXtra[120 + index5] == this._GenINFO[40][floor(this._DummyNumber)][0]:
                                        save.PrinterXtra[120 + index5] = "Blank"
                                        this._TriggerTEXT = "g"
                                        this._customEvent_cardStuff()
                                        break
                                    if index5 == round(Thingies("Filterslots", 0, 0) - 1):
                                        for index6 in range(floor(Thingies("Filterslots", 0, 0))):
                                            if "Blank" == save.PrinterXtra[120 + index6]
                                                and this._GenINFO[40][floor(this._DummyNumber)][0] in save.Cards[1]:
                                                save.PrinterXtra[120
                                                  + index6] = this._GenINFO[40][floor(this._DummyNumber)][0]
                                                this._TriggerTEXT = "g"
                                                this._customEvent_cardStuff()
                                                break
            elif IsXYmouseWithinBounds(669, 937, 291, 460) == 1:
                this._DummyNumber6 = round(
                    floor((getMouseX() - 669) / 68) + 4
                    * floor((getMouseY() - 291) / 90)
                )
                if "B" != save.Cards[2][floor(this._DummyNumber6)]:
                    save.Cards[2][floor(this._DummyNumber6)] = "B"
                    this._TriggerTEXT = "de"
                    this._customEvent_cardStuff()
                    save.DummyNumber4 = TalentCalc(-4)
                if this._DummyNumber6 >= this._GenINFO[48]:
                    GemShop(1, 3, 4)
        elif IsXYmouseWithinBounds(665, 940, 456, 470) == 1:
            if "Blank" == this._GenINFO[42]:
                if "Blank" != this._GenINFO[23]
                    and this._GenINFO[23] not in save.Cards[2]:
                    for index7 in range(floor(this._GenINFO[48])):
                        if "B" == save.Cards[2][index7]:
                            save.Cards[2][index7] = this._GenINFO[23]
                            break
                    save.DummyNumber4 = TalentCalc(-4)
            else:
                this._GenINFO[42] = "Blank"
                this._DummyList2 = CustomMaps.MonsterDrops[str(this._GenINFO[23])]
                this._GenINFO[40] = []
                for index8 in range(len(this._DummyList2)):
                    this._DummyList = []
                    if "N/A" == this._DummyList2[index8][3]
                        and "Cards" not in str(this._DummyList2[index8][0])
                        and "COIN" != this._DummyList2[index8][0]:
                        this._DummyList.push(this._DummyList2[index8][0])
                        this._DummyList.push(this._DummyList2[index8][1])
                        this._GenINFO[40].push(this._DummyList)
        if this._GenINFO[23] != this._GenINFO[24]
            or this._GenINFO[42] != this._GenINFO[43]:
            if "Blank" == this._GenINFO[23]:
                this._TriggerTEXT = "bde"
            else:
                this._TriggerTEXT = "y"
                this._customEvent_cardStuff()
                this._TriggerTEXT = "bc"
            this._customEvent_cardStuff()
            this._GenINFO[24] = this._GenINFO[23]
            this._GenINFO[43] = this._GenINFO[42]
        elif IsXYmouseWithinBounds(341 + this._CardSetXoff, 393 + this._CardSetXoff, 119, 194) == 1:
            if this._CardSetXoff == 0 and this._GenINFO[109] == 0:
                this._GenINFO[109] = 1
                g = this.attributeTweens._CardSetXoff
                if null == g:
                    (g = new TweenFloat()).doOnUpdate():
                        this._CardSetXoff = g.value
                    this.attributeTweens._CardSetXoff = g
                g.tween(this._CardSetXoff, -314, Easing.quadInOut, 300)
                l = this.attributeTweens._FiltersXoff
                if null == l:
                    (l = new TweenFloat()).doOnUpdate():
                        this._FiltersXoff = l.value
                    this.attributeTweens._FiltersXoff = l
                l.tween(this._FiltersXoff, 55, Easing.quadInOut, 300)
            elif this._CardSetXoff == -314 and this._GenINFO[109] == 1:
                runLater(100, this.actor):
                    this._GenINFO[109] = 0
                d = this.attributeTweens._CardSetXoff
                if null == d:
                    (d = new TweenFloat()).doOnUpdate():
                        this._CardSetXoff = d.value
                    this.attributeTweens._CardSetXoff = d
                d.tween(this._CardSetXoff, 0, Easing.quadInOut, 300)
                b = this.attributeTweens._FiltersXoff
                if null == b:
                    (b = new TweenFloat()).doOnUpdate():
                        this._FiltersXoff = b.value
                    this.attributeTweens._FiltersXoff = b
                b.tween(this._FiltersXoff, 0, Easing.quadInOut, 300)
        elif IsXYmouseWithinBounds(341 + this._FiltersXoff, 393 + this._FiltersXoff, 193, 268) == 1:
            if this._FiltersXoff == 0 and this._GenINFO[109] == 0:
                this._GenINFO[109] = 2
                p = this.attributeTweens._FiltersXoff
                if null == p:
                    (p = new TweenFloat()).doOnUpdate():
                        this._FiltersXoff = p.value
                    this.attributeTweens._FiltersXoff = p
                p.tween(this._FiltersXoff, -314, Easing.quadInOut, 300)
                N = this.attributeTweens._CardSetXoff
                if null == N:
                    (N = new TweenFloat()).doOnUpdate():
                        this._CardSetXoff = N.value
                    this.attributeTweens._CardSetXoff = N
                N.tween(this._CardSetXoff, 55, Easing.quadInOut, 300)
            elif this._FiltersXoff == -314 and this._GenINFO[109] == 2:
                runLater(100, this.actor):
                    this._GenINFO[109] = 0
                R = this.attributeTweens._FiltersXoff
                if null == R:
                    (R = new TweenFloat()).doOnUpdate():
                        this._FiltersXoff = R.value
                    this.attributeTweens._FiltersXoff = R
                R.tween(this._FiltersXoff, 0, Easing.quadInOut, 300)
                y = this.attributeTweens._CardSetXoff
                if null == y:
                    (y = new TweenFloat()).doOnUpdate():
                        this._CardSetXoff = y.value
                    this.attributeTweens._CardSetXoff = y
                y.tween(this._CardSetXoff, 0, Easing.quadInOut, 300)
        if this._GenINFO[109] == 1 and this._CardSetXoff < -310:
            r = 0
            while r < 3:
                temp = r++
                if IsXYmouseWithinBounds(304, 369, 310 + 46 * temp, 355 + 46 * temp) == 1:
                    this._DummyText = str(CustomLists.CardSets[floor(temp
                      + 3 * this._GenINFO[111])][0])
                    this._DummyNumber = round(this._GenINFO[113][floor(temp
                      + 3 * this._GenINFO[111])][3]
                      * CustomLists.CardSets[floor(temp
                      + 3 * this._GenINFO[111])][1])
                    s = save.Cards[3]
                    if this._DummyText in save.Cards[3]:
                        s = save.Cards[3]
                        i = this._DummyText
                        if i in save.Cards[3]:
                            deletes[i]
                    elif this._GenINFO[113][floor(temp + 3 * this._GenINFO[111])][3] != 0:
                        if len(save.Cards[3]) > 0:
                            r = save.Cards[3]
                            i = str(Utils.mapToList(save.Cards[3], "keys")[0])
                            if i in save.Cards[3]:
                                deleter[i]
                        save.Cards[3][this._DummyText] = this._DummyNumber
                    this._TriggerTEXT = "f"
                    this._customEvent_cardStuff()
                    break
        if this._GenINFO[109] == 1:
            if IsXYmouseWithinBounds(60, 110, 443, 475) == 1:
                this._GenINFO[111] = max(this._GenINFO[111] - 1, 0)
                this._TriggerTEXT = "f"
                this._customEvent_cardStuff()
            elif IsXYmouseWithinBounds(310, 375, 443, 475) == 1:
                this._GenINFO[111] = min(this._GenINFO[111]
                  + 1, ceil(len(CustomLists.CardSets) / 3 - 1))
                this._TriggerTEXT = "f"
                this._customEvent_cardStuff()
        if this._GenINFO[109] == 2:
            if IsXYmouseWithinBounds(88, 360, 119, 464) == 1:
                this._DummyNumber = max(
                    0,
                    min(
                        15,
                        floor((getMouseX() - 88) / 141) + 2
                        * floor((getMouseY() - 119) / 44)
                    )
                )
                if this._FiltersXoff < -250
                    and "Blank" != save.PrinterXtra[floor(120 + this._DummyNumber + 16 * save.NONdummies[57])]:
                    save.PrinterXtra[floor(120
                      + this._DummyNumber + 16
                      * save.NONdummies[57])] = "Blank"
                    this._TriggerTEXT = "g"
                    this._customEvent_cardStuff()
            if IsXYmouseWithinBounds(322, 369, 83, 115) == 1:
                save.NONdummies[57] = min(round(save.NONdummies[57]
                  + 1), round(Thingies("Filterslots", 0, 0)
                  / 16 - 1))
                this._TriggerTEXT = "g"
                this._customEvent_cardStuff()
            elif IsXYmouseWithinBounds(79, 126, 83, 115) == 1:
                save.NONdummies[57] = max(round(save.NONdummies[57] - 1), 0)
                this._TriggerTEXT = "g"
                this._customEvent_cardStuff()
    if save.MenuType2 == 1:
        if IsXYmouseWithinBounds(315, 395, 430, 467) == 1:
            if save.OptionsListAccount[23] == 0:
                save.OptionsListAccount[23] = 1
            else:
                save.OptionsListAccount[23] = 0
        elif IsXYmouseWithinBounds(493, 573, 430, 467) == 1:
            for index9 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1]
                if "LockedInvSpace" != str(save.InventoryOrder[index9])
                    and "Blank" != str(save.InventoryOrder[index9]):
                    s = save.ItemDefinitionsGET
                    i = str(save.InventoryOrder[index9])
                    if "bOre" != s[i].typeGen:
                        s = save.ItemDefinitionsGET
                        i = str(save.InventoryOrder[index9])
                        i = "cOil" == s[i].typeGen
                    else:
                        i = true
                else:
                    i = false
                if i:
                    save.DummyPixelType = 2.02
                    s = Engine.engine
                    save.DummyNumber = round(index9 - 16 * save.InventorySelected)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX(),
                        getMouseY(), 0
                    )
```

**Uses:** `AdjustImgInst`, `DistanceEqn`, `GemShop`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `RunCodeOfTypeXforThingY`, `TalentCalc`, `Thingies`, `_customEvent_cardStuff`, `addImgInst`, `disableActorDrawing`, `doOnUpdate`, `enableActorDrawing`, `get_x`, `get_y`, `push`, `setCurrentFrame`, `tween`  
**Reads:** `CardPreset`, `Cards`, `CustomLists`, `CustomMaps`, `DummyNumber`, `DummyNumber4`, `DummyPixelType`, `GetPlayersUsernames`, `InventoryOrder`, `InventorySelected`, `InventorySlotsOwned`, `ItemDefinitionsGET`, `Lv0`, `MenuType`, `MenuType2`, `NONdummies`, `OptionsList`, `OptionsListAccount`, `PlayerDATABASE`, `PlayerStuff`, `PrinterXtra`  

### _event_StatueNewAnvilmark

**Inputs:** `graphics`, `t`, `i`

**Tables:** `AnvilRecipeHints[*][*]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 3
        and save.PixelHelperActor[0].ActorEvents_29._UIinventoryOn[171] == 1:
        if this._GenINFO[117] == 1:
            for index in range(4):
                graphics.setFont(getFont(95))
                graphics.drawString(
                    str(save.PixelHelperActor[0].ActorEvents_29._StatueNames[floor(2
                      * (index + save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[1]))]), 398, 142
                      + 59 * index
                )
                this._DummyNumber6 = index
                this._DummyNumber4 = Tower2Stats(
                    "StatueGoldCost", 0, 1 + index
                    + save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[1]
                )
                if save.StatueG[floor(index + save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[1])] == 0:
                    graphics.setFont(getFont(33))
                    this._DummyList = organizeCoinTXT(this._DummyNumber4)
                    for index2 in range(len(this._DummyList[0])):
                        graphics.drawString(str(this._DummyList[0][index2]), 549
                          + 16 * floor(len(this._DummyList[0]) / 5)
                          - 30 * len(this._DummyList[0])
                          + (30 - 4 * floor(len(this._DummyList[0]) / 5))
                          * (len(this._DummyList[0]) - (index2 + 1)), 164
                          + 59 * this._DummyNumber6)
                        graphics.drawString(str(this._DummyList[1][index2]), 549
                          + 16 * floor(len(this._DummyList[0]) / 5)
                          - 30 * len(this._DummyList[0])
                          + 10 + (30 - 4 * floor(len(this._DummyList[0]) / 5))
                          * (len(this._DummyList[0]) - (index2 + 1)), 59
                          * this._DummyNumber6 + 181)
                    graphics.setFont(getFont(484))
                    if save.Money >= this._DummyNumber4:
                        graphics.drawString("5", 484, 143 + 59 * index)
                    else:
                        graphics.drawString("6", 484, 143 + 59 * index)
                else:
                    graphics.setFont(getFont(484))
                    graphics.drawString("7", 422, 173 + 59 * index)
    elif save.MenuType2 == 2 and this._GenINFO[120] != -1 and this._GenINFO[121] != -1:
        graphics.setFont(getFont(496))
        graphics.drawString("@", 572, 432)
        graphics.setFont(getFont(109))
        graphics.drawString(
            str(CustomLists.AnvilRecipeHints[floor(this._GenINFO[120])][floor(this._GenINFO[121])]), 598, 440
        )
```

**Uses:** `Tower2Stats`, `drawString`, `organizeCoinTXT`, `setFont`  
**Reads:** `CustomLists`, `MenuType2`, `Money`, `PixelHelperActor`, `StatueG`  

### _event_StorgInfoTALENT

**Inputs:** `graphics`, `t`, `i`

**Tables:** `GodsInfo[*][0]`, `PlayerCapacities[2]`, `PlayerCapacities[2][*]`, `PlayerCapacities[2][*][0]`, `RANDOlist[94][*]`, `SkillNames[*]`, `TalentIconNames[*]`

```python
if this.wrapper.enabled:
    if save.MenuType == 1 and save.MenuType2 == 0:
        if save.MenuType2TabSelected == 51:
            this._DummyText = "Inventory_Slots_Owned:"
            graphics.setFont(getFont(75))
            graphics.drawString(this._DummyText, 212, 168)
            this._DummyText = str(save.InventorySlotsOwned)
            graphics.setFont(getFont(33))
            graphics.drawString(this._DummyText, 367, 167)
        elif save.MenuType2TabSelected == 52:
            this._DummyText = "Storage_Slots_Owned:"
            graphics.setFont(getFont(75))
            graphics.drawString(this._DummyText, 212, 168)
            this._DummyText = str(save.ChestSlotsOwned)
            graphics.setFont(getFont(33))
            graphics.drawString(this._DummyText, 367, 167)
        elif save.MenuType2TabSelected == 53:
            for index in range(round(len(CustomLists.PlayerCapacities[2]) - 1)):
                this._DummyList3 = CustomLists.PlayerCapacities[2][index + 1]
                this._DummyText = if "bCraft" == this._DummyList3[0] then "Materials:" else this._DummyList3[0]
                  + ":"
                this._DummyText2 = if "Mining" == this._DummyList3[0]
                    then str(NotateNumber(MaxCapacity("bOre"), "Big")) else if "Foods" == this._DummyList3[0]
                    then str(NotateNumber(MaxCapacity("cFood"), "Big")) else if "Chopping" == this._DummyList3[0]
                    then str(NotateNumber(MaxCapacity("bLog"), "Big")) else if "Bugs" == this._DummyList3[0]
                    then str(NotateNumber(MaxCapacity("dBugs"), "Big")) else if "Fishing" == this._DummyList3[0]
                    then str(NotateNumber(MaxCapacity("dFish"), "Big")) else if "Critters" == this._DummyList3[0]
                    then str(NotateNumber(MaxCapacity("dCritters"), "Big")) else if "Souls" == this._DummyList3[0]
                    then str(NotateNumber(MaxCapacity("dSouls"), "Big"))
                    else str(NotateNumber(MaxCapacity(str(this._DummyList3[0])), "Big"))
                graphics.setFont(getFont(75))
                graphics.drawString(
                    this._DummyText,
                    round(241 - (getFont(75).getTextWidth(this._DummyText)
                      / Engine.SCALE + getFont(33).getTextWidth(this._DummyText2)
                      / Engine.SCALE) / 2 + 117
                      * (index - 2 * floor(index / 2))), 198
                      + 51 * floor(index / 2)
                )
                graphics.setFont(getFont(33))
                graphics.drawString(
                    this._DummyText2,
                    round(241 - (getFont(33).getTextWidth(this._DummyText2)
                      / Engine.SCALE - getFont(75).getTextWidth(this._DummyText)
                      / Engine.SCALE) / 2 + 117
                      * (index - 2 * floor(index / 2))), 197
                      + 51 * floor(index / 2)
                )
        elif save.MenuType2TabSelected == 54:
            this._DummyText = "Account-wide_Items:"
            graphics.setFont(getFont(75))
            graphics.drawString(
                this._DummyText,
                round(301 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 168
            )
            t = 0
            while t < 13:
                s = t
                t += 1
                if s < 4:
                    this._DummyText2 = str(NotateNumber(save.CurrenciesOwned.KeysAll[s], "Big"))
                    if save.CurrenciesOwned.KeysAll[s] <= 0:
                        this._DummyText2 = "temp"
                elif s == 4:
                    this._DummyText2 = str(save.CurrenciesOwned.ColosseumTickets)
                elif s == 5:
                    this._DummyText2 = str(save.OptionsListAccount[33])
                elif s == 6:
                    this._DummyText2 = str(save.CurrenciesOwned.WorldTeleports)
                    this._DummyText = 1 + (
                        min(GetBribeBonus("11" = Fake Teleport Tickets), 2)
                        + GetBribeBonus("13" = Counterfeit Telepassports)
                    ) + 7
                        * save.GemItemsPurchased[71] + "/day"
                    graphics.setFont(getFont(75))
                    graphics.drawString(
                        this._DummyText,
                        round(221 - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2 + 54
                          * (s - 4 * floor(s / 4))), 218
                          + 65 * floor(s / 4)
                    )
                elif s == 7:
                    this._DummyText2 = str(save.CurrenciesOwned.ObolFragments)
                elif s == 8:
                    this._DummyText2 = str(save.GemsOwned)
                elif s == 9:
                    this._DummyText2 = str(save.OptionsListAccount[74])
                elif s == 10:
                    this._DummyText2 = str(save.OptionsListAccount[55])
                elif s == 11:
                    this._DummyText2 = str(save.OptionsListAccount[310])
                elif s == 12:
                    this._DummyText2 = str(NotateNumber(save.CurrenciesOwned.KeysAll[4], "Big"))
                    if save.CurrenciesOwned.KeysAll[4] <= 0:
                        this._DummyText2 = "temp"
                else:
                    this._DummyText2 = "temp"
                graphics.setFont(getFont(33))
                graphics.drawString(
                    this._DummyText2,
                    round(240 - graphics.font.getTextWidth(this._DummyText2)
                      / Engine.SCALE + 54 * (s - 4 * floor(s / 4))), 219
                      + 51 * floor(s / 4)
                )
        elif save.MenuType2TabSelected == 55:
            this._DummyText = "("
            graphics.setFont(getFont(101))
            graphics.drawString(this._DummyText, 391, 164)
            this._DummyText = "Tap_a_token_to_Reclaim:"
            graphics.setFont(getFont(75))
            graphics.drawString(
                this._DummyText,
                round(301 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 168
            )
            for index2 in range(len(save.CurrenciesOwned.NPC)):
                this._DummyText2 = str(round(save.CurrenciesOwned.NPC[index2]))
                if save.CurrenciesOwned.NPC[index2] <= 0:
                    this._DummyText2 = "temp"
                graphics.setFont(getFont(33))
                graphics.drawString(
                    this._DummyText2,
                    round(229 - graphics.font.getTextWidth(this._DummyText2)
                      / Engine.SCALE + 36 * (index2 - 6 * floor(index2 / 6))), 212
                      + 44 * floor(index2 / 6)
                )
    if save.MenuType == 2:
        if not (this._GenINFO[1] != 10
            and this._GenINFO[1] != 11
            and this._GenINFO[1] != 12
            or Language() >= 0):
            graphics.setFont(getFont(721))
            graphics.drawString("d", 333, 71)
        if save.MenuType2 != 7:
            t = CustomMaps.TalentPow10Disp
            if str(this._GenINFO[1]) in CustomMaps.TalentPow10Disp:
                this._DummyText3 = "%"
                if this._GenINFO[1] == 86:
                    this._DummyNumber = PlayerHPmax()
                    this._DummyText2 = str(NotateNumber(Talent(1, 86 = MEAT SHANK)
                      * getLOG(this._DummyNumber), "Small"))
                elif this._GenINFO[1] == 101:
                    this._DummyNumber = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.Copper
                    this._DummyText2 = str(NotateNumber(Talent(1, 101 = COPPER COLLECTOR)
                      * (getLOG(this._DummyNumber)
                      + AtomCollider("AtomBonuses", 1, 0)), "Small"))
                elif this._GenINFO[1] == 131:
                    this._DummyNumber = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.Refinery1
                    this._DummyText2 = str(NotateNumber(Talent(1, 131 = REDOX RATES)
                      * (getLOG(this._DummyNumber)
                      + AtomCollider("AtomBonuses", 1, 0)), "Small"))
                elif this._GenINFO[1] == 178:
                    this._DummyNumber = save.OptionsListAccount[138]
                    this._DummyText2 = str(NotateNumber(Talent(1, 178 = KING OF THE REMEMBERED)
                      * getLOG(this._DummyNumber), "Small"))
                elif this._GenINFO[1] == 202:
                    this._DummyNumber = SkillStats("FishingEfficiency")
                    this._DummyText2 = str(NotateNumber(Talent(1, 202 = FAMINE O' FISH)
                      * getLOG(this._DummyNumber), "Small"))
                    this._DummyText3 = "%_and_" + NotateNumber(
                        Talent(2, 202 = FAMINE O' FISH)
                          * getLOG(this._DummyNumber), "Small"
                    ) + "%_DMG"
                elif this._GenINFO[1] == 208:
                    this._DummyNumber = save.OptionsListAccount[329]
                    this._DummyText2 = str(NotateNumber(Talent(1, 208 = WRAITH OVERLORD)
                      * getLOG(this._DummyNumber), "Small"))
                    this._DummyText3 = "%temp(Multiplicative!)"
                elif this._GenINFO[1] == 295:
                    this._DummyNumber = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.OakTree
                    this._DummyText2 = str(NotateNumber(Talent(1, 295 = TELEKI'NET'IC LOGS)
                      * (getLOG(this._DummyNumber)
                      + AtomCollider("AtomBonuses", 1, 0)), "Small"))
                elif this._GenINFO[1] == 311:
                    this._DummyNumber = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.Critter1
                    this._DummyText2 = str(NotateNumber(Talent(1, 311 = INVASIVE SPECIES)
                      * (getLOG(this._DummyNumber)
                      + AtomCollider("AtomBonuses", 1, 0)), "Small"))
                elif this._GenINFO[1] == 328:
                    this._DummyNumber = save.OptionsListAccount[139]
                    this._DummyText2 = str(NotateNumber(Talent(1, 328 = ARCHLORD OF THE PIRATES)
                      * getLOG(this._DummyNumber), "Small"))
                    this._DummyText3 = "%temp(Multiplicative!)"
                elif this._GenINFO[1] == 433:
                    this._DummyNumber = save.OptionsListAccount[362]
                    this._DummyText2 = str(NotateNumber(Talent(1, 433 = DUSTWALKER)
                      * getLOG(this._DummyNumber), "Small"))
                    this._DummyText3 = "%temp(Multiplicative!)"
                elif this._GenINFO[1] == 365:
                    this._DummyNumber = save.PetsStored[0][2]
                    this._DummyText2 = str(NotateNumber(Talent(1, 365 = ANIMALISTIC FEROCITY)
                      * getLOG(this._DummyNumber), "Small"))
                    this._DummyText3 = "_Weapon_Power"
                elif this._GenINFO[1] == 446:
                    this._DummyNumber = PlayerMPmax()
                    this._DummyText2 = str(NotateNumber(Talent(1, 446 = OVERCLOCKED ENERGY)
                      * getLOG(this._DummyNumber), "Small"))
                elif this._GenINFO[1] == 461:
                    this._DummyNumber = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.Leaf1
                    this._DummyText2 = str(NotateNumber(Talent(1, 461 = LEAF THIEF)
                      * (getLOG(this._DummyNumber)
                      + AtomCollider("AtomBonuses", 1, 0)), "Small"))
                elif this._GenINFO[1] == 476:
                    this._DummyNumber = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.Soul1
                    this._DummyText2 = str(NotateNumber(Talent(1, 476 = SOOOULS)
                      * (getLOG(this._DummyNumber)
                      + AtomCollider("AtomBonuses", 1, 0)), "Small"))
                elif this._GenINFO[1] == 508:
                    this._DummyNumber = save.OptionsListAccount[152]
                    this._DummyText2 = str(NotateNumber(Talent(1, 508 = WORMHOLE EMPEROR)
                      * getLOG(this._DummyNumber), "Small"))
                    this._DummyText3 = "%temp(Multiplicative!)"
                elif this._GenINFO[1] == 598:
                    this._DummyNumber = save.OptionsListAccount[394]
                    this._DummyText2 = str(NotateNumber(Talent(1, 598 = TACHYON TRUTH)
                      * getLOG(this._DummyNumber), "Small"))
                    this._DummyText3 = "%_Chance"
                elif this._GenINFO[1] == 638:
                    this._DummyNumber = save.OptionsListAccount[71]
                    this._DummyText2 = str(NotateNumber(Talent(1, 638 = DUNGEONIC DAMAGE)
                      * getLOG(this._DummyNumber), "Small"))
                elif this._GenINFO[1] == 649:
                    this._DummyNumber = save.OptionsListAccount[161]
                    this._DummyText2 = str(NotateNumber(Talent(1, 649 = FILTHY DAMAGE)
                      * getLOG(this._DummyNumber), "Small"))
                elif this._GenINFO[1] == 653:
                    this._DummyNumber = save.OptionsListAccount[172]
                    this._DummyText2 = str(NotateNumber(Talent(1, 653 = DUMMY THICC STATS)
                      * getLOG(this._DummyNumber), "Small"))
                    this._DummyText3 = "%_All_Stat"
                elif this._GenINFO[1] == 645:
                    i = floor(PlayerAccTot())
                    t = save.MonsterDefinitionsGET
                    if i > 1.5 * t[save.AFKtarget].Defence:
                        i = floor(PlayerAccTot())
                        t = save.MonsterDefinitionsGET
                        this._DummyNumber = i - 1.5 * t[save.AFKtarget].Defence
                    else:
                        this._DummyNumber = 0
                    this._DummyText2 = str(NotateNumber(Talent(1, 645 = OVERACCURATE CRIT)
                      * getLOG(this._DummyNumber), "Small"))
                this._DummyText = str(NotateNumber(this._DummyNumber, "Big"))
                if Language() < 0:
                    graphics.setFont(getFont(721))
                    graphics.drawString("f", 333, 101)
                graphics.setFont(getFont(75))
                graphics.drawString(
                    str(this._DummyText)
                    + CustomMaps.TalentPow10Disp[str(this._GenINFO[1])], 406, 236
                )
                graphics.drawString(this._DummyText2 + this._DummyText3, 423, 262)
            else:
                t = CustomMaps.TalentMultiDisp
                if str(this._GenINFO[1]) in CustomMaps.TalentMultiDisp:
                    this._DummyText3 = "%temp"
                    if this._GenINFO[1] == 31:
                        this._DummyNumber = 1000
                        t = 0
                        while t < 9:
                            s = t
                            t += 1
                            if (not (s > 8) or save.KillsLeft2Advance[100][0] < 1)
                                and save.Lv0[1 + s] < this._DummyNumber:
                                this._DummyNumber = save.Lv0[1 + s]
                                this._DummyText3 = str(CustomLists.SkillNames[floor(max(s, 0))])
                        this._DummyText2 = str(NotateNumber(Talent(1, 31 = SKILLAGE DAMAGE)
                          * floor(this._DummyNumber / 5), "Small"))
                    elif this._GenINFO[1] == 45:
                        this._DummyNumber = save.OptionsListAccount[158]
                        this._DummyText2 = str(NotateNumber(Talent(2, 45 = VOID TRIAL RERUN)
                          * this._DummyNumber, "Small"))
                        this._DummyText3 = "_Void_Talent_Pts"
                    elif this._GenINFO[1] == 57:
                        this._DummyNumber = save.Lv0[7] + save.Lv0[9]
                        this._DummyText2 = str(NotateNumber(Talent(1, 57 = SPECIES EPOCH)
                          * max(0, this._DummyNumber - 100), "Small"))
                        this._DummyText3 = "%_Critters_and_Souls"
                    elif this._GenINFO[1] == 58:
                        this._DummyNumber = save.OptionsListAccount[158]
                        this._DummyText2 = str(NotateNumber(Talent(1, 58 = MASTER OF THE SYSTEM)
                          * floor(this._DummyNumber / 5), "Small"))
                        this._DummyText3 = "%_Multikill_Per_Tier"
                    elif this._GenINFO[1] == 59:
                        this._DummyNumber = cache.DNSM.CalcTalentMAP[59]
                        this._DummyText2 = str(NotateNumber(TalentCalc(59 = BLOOD MARROW), "Big"))
                        this._DummyText3 = "%_Cooking_Spd"
                    elif this._GenINFO[1] == 103:
                        this._DummyNumber = save.Lv0[1]
                        this._DummyText2 = str(NotateNumber(Talent(1, 103 = TOOL PROFICIENCY)
                          * (this._DummyNumber / 10), "Small"))
                    elif this._GenINFO[1] == 110:
                        this._DummyNumber = TalentCalc(110 = APOCALYPSE ZOW)
                            / max(Talent(1, 110 = APOCALYPSE ZOW), 0.01)
                        if this._DummyNumber > Talent(2, 110 = APOCALYPSE ZOW):
                            this._DummyText3 = "(Capped)"
                        this._DummyText2 = str(NotateNumber(Talent(1, 110 = APOCALYPSE ZOW)
                          * min(this._DummyNumber, Talent(2, 110 = APOCALYPSE ZOW)), "Small"))
                    elif this._GenINFO[1] == 116:
                        this._DummyNumber = save.FamilyValuesMap.MinigameHiscores[1]
                        this._DummyText3 = "_Power"
                        if this._DummyNumber > Talent(2, 116 = BOBBIN' BOBBERS):
                            this._DummyText3 += "(Capped)"
                        this._DummyText2 = str(NotateNumber(min(this._DummyNumber, Talent(2, 116 = BOBBIN' BOBBERS)), "Small"))
                    elif this._GenINFO[1] == 125:
                        if TalentCalc(125 = PRECISION POWER) > 0:
                            this._DummyNumber = TalentCalc(125 = PRECISION POWER)
                        else:
                            this._DummyNumber = 0
                        this._DummyText2 = str(NotateNumber(Talent(1, 125 = PRECISION POWER)
                          * this._DummyNumber, "Small"))
                    elif this._GenINFO[1] == 140:
                        this._DummyNumber = save.Lv0[10]
                        this._DummyText2 = str(NotateNumber(Talent(1, 140 = TOUGH STEAKS)
                          * floor(this._DummyNumber / 10), "Small"))
                        this._DummyText3 = "_Weapon_Power"
                    elif this._GenINFO[1] == 170:
                        this._DummyNumber = save.Lv0[15]
                        this._DummyText2 = str(NotateNumber(Talent(1, 170 = GAMER STRENGTH)
                          * floor(this._DummyNumber / 10), "Small"))
                        this._DummyText3 = "_Weapon_Power"
                    elif this._GenINFO[1] == 177:
                        this._DummyNumber = save.Lv0[15]
                        this._DummyText2 = str(NotateNumber(Talent(1, 177 = BITTY LITTY)
                          * this._DummyNumber, "Small"))
                        this._DummyText3 = "%_Bit_Gain"
                    elif this._GenINFO[1] == 141:
                        this._DummyNumber = TotalStats("STR")
                        this._DummyText2 = str(NotateNumber(Talent(1, 141 = CHARRED SKULLS)
                          * (this._DummyNumber / 1000), "Small"))
                    elif this._GenINFO[1] == 146:
                        this._DummyNumber = TalentCalc(146 = APOCALYPSE CHOW)
                            / max(Talent(1, 146 = APOCALYPSE CHOW), 0.01)
                        if this._DummyNumber > Talent(2, 146 = APOCALYPSE CHOW):
                            this._DummyText3 = "(Capped)"
                        this._DummyText2 = str(NotateNumber(Talent(1, 146 = APOCALYPSE CHOW)
                          * min(this._DummyNumber, Talent(2, 146 = APOCALYPSE CHOW)), "Small"))
                    elif this._GenINFO[1] == 200:
                        this._DummyNumber = Summoning("GrimoireUpgTotal", 0, 0)
                        this._DummyText2 = str(NotateNumber(Talent(1, 200 = MARAUDER STYLE)
                          * (this._DummyNumber / 100), "Small"))
                    elif this._GenINFO[1] == 201:
                        this._DummyNumber = Summoning("GrimoireUpgTotal", 0, 0)
                        this._DummyText2 = str(NotateNumber(Talent(1, 201 = BULWARK STYLE)
                          * (this._DummyNumber / 100), "Small"))
                    elif this._GenINFO[1] == 209:
                        this._DummyNumber = TalentCalc(209 = APOCALYPSE WOW)
                            / max(Talent(1, 209 = APOCALYPSE WOW), 0.00001)
                        if Talent(1, 209 = APOCALYPSE WOW) == 0:
                            this._DummyNumber = 0
                            this._DummyText3 = "temp(Must_Upgrade_Talent)"
                        else:
                            this._DummyText3 = "%_Gold_Food_Effect"
                        this._DummyText2 = str(NotateNumber(Talent(1, 209 = APOCALYPSE WOW)
                          * this._DummyNumber, "Small"))
                    elif this._GenINFO[1] == 235:
                        this._DummyNumber = cache.DNSM.CalcTalentMAP[235]
                        this._DummyText2 = str(NotateNumber(Talent(1, 235 = AMBER HOARD)
                          * this._DummyNumber, "Small"))
                        this._DummyText3 = "%_cheaper_Shop"
                    elif this._GenINFO[1] == 239:
                        this._DummyNumber = RoyalG("TotalStatz", 0, 0)
                        this._DummyText2 = str(NotateNumber(Talent(1, 239 = GRADED RATE)
                          * this._DummyNumber, "Small"))
                        this._DummyText3 = "%_Drop_Rate"
                    elif this._GenINFO[1] == 284:
                        this._DummyNumber = min(100, save.Lv0[2])
                        this._DummyText2 = str(NotateNumber(Talent(1, 284 = VEINS OF THE INFERNAL)
                          * (this._DummyNumber / 10), "Small"))
                    elif this._GenINFO[1] == 282:
                        this._DummyNumber = TotalStats("AGI")
                        this._DummyText2 = str(NotateNumber(min(Talent(1, 282 = YEA I ALREADY KNOW)
                          * (this._DummyNumber / 250), Talent(2, 282 = YEA I ALREADY KNOW)), "Small"))
                        if Talent(1, 282 = YEA I ALREADY KNOW) * (this._DummyNumber / 250) > Talent(2, 282 = YEA I ALREADY KNOW):
                            this._DummyText3 = "(Capped)"
                    elif this._GenINFO[1] == 290:
                        this._DummyNumber = ceil(min(1000, 100
                          * (PlayerSpeedBonus() - 1)))
                        this._DummyText2 = str(NotateNumber(Talent(1, 290 = SPEEDNA)
                          * (this._DummyNumber / 15), "Small"))
                    elif this._GenINFO[1] == 305:
                        this._DummyNumber = TalentCalc(305 = LOOTY MC SHOOTY)
                            / max(Talent(1, 305 = LOOTY MC SHOOTY), 0.01)
                        this._DummyText2 = str(NotateNumber(Talent(1, 305 = LOOTY MC SHOOTY)
                          * (this._DummyNumber / 50), "Small"))
                    elif this._GenINFO[1] == 320:
                        this._DummyNumber = save.Lv0[13]
                        this._DummyText2 = str(NotateNumber(Talent(1, 320 = CREW ROWING STRENGTH)
                          * floor(this._DummyNumber / 10), "Small"))
                        this._DummyText3 = "_Weapon_Power"
                    elif this._GenINFO[1] == 325:
                        this._DummyNumber = save.SkillLevels[325]
                        this._DummyText2 = str(NotateNumber(Talent(1, 325 = UNENDING LOOT SEARCH), "Small"))
                        this._DummyText3 = "%_Chest_Loot"
                    elif this._GenINFO[1] == 366:
                        this._DummyNumber = TotalStats("AGI")
                        this._DummyText2 = str(NotateNumber(Talent(1, 366 = STACKED SKULLS)
                          * (this._DummyNumber / 1000), "Small"))
                    elif this._GenINFO[1] == 425:
                        this._DummyNumber = Windwalker("CompassUpgTotal", 0, 0)
                        this._DummyText2 = str(NotateNumber(Talent(1, 425 = WINDBORNE)
                          * (this._DummyNumber / 100), "Big"))
                        this._DummyText3 = "%_DEF_and_ACC"
                    elif this._GenINFO[1] == 426:
                        this._DummyNumber = Windwalker("CompassUpgTotal", 0, 0)
                        this._DummyText2 = str(NotateNumber(Talent(1, 426 = ELEMENTAL MAYHEM)
                          * (this._DummyNumber / 100), "Big"))
                        this._DummyText3 = "%_DMG_and_Multishot"
                    elif this._GenINFO[1] == 427:
                        this._DummyNumber = Windwalker("TotBreedzWWz", 0, 0)
                        this._DummyText2 = str(NotateNumber(Talent(1, 427 = PUMPIN' POWER)
                          * floor(this._DummyNumber / 25), "Big"))
                        this._DummyText3 = "%_Crit_Chance"
                    elif this._GenINFO[1] == 430:
                        this._DummyNumber = cache.DNSM.CalcTalentMAP[430]
                        this._DummyText2 = str(NotateNumber(1
                          + 0.01 * Talent(1, 430 = PRICE RECESSION)
                          * floor(this._DummyNumber / 10), "Small"))
                        this._DummyText3 = "x_Cheaper_Upgrades"
                    elif this._GenINFO[1] == 434:
                        this._DummyNumber = Windwalker("TotalTitanKills", 0, 0)
                        this._DummyText2 = StringTools.replace(
                            str(NotateNumber(pow(Talent(1, 434 = SLAYER ABOMINATOR), this._DummyNumber), "MultiplierInfo")), "#", ""
                        )
                        this._DummyText3 = "x_Class_EXP_for_all"
                    elif this._GenINFO[1] == 463:
                        this._DummyNumber = save.FamilyValuesMap.MinigameHiscores[0]
                        this._DummyText2 = str(NotateNumber(Talent(1, 463 = CHOPPIN IT UP EZ)
                          * (this._DummyNumber / 25), "Small"))
                        this._DummyText3 = "%_game_/temp" + NotateNumber(
                            Talent(2, 463 = CHOPPIN IT UP EZ)
                              * (this._DummyNumber / 25), "Small"
                        ) + "%_dmg"
                    elif this._GenINFO[1] == 470:
                        this._DummyNumber = TalentCalc(470 = PAPERWORK GREAT...)
                            / max(Talent(1, 470 = PAPERWORK GREAT...), 0.01)
                        this._DummyText2 = str(NotateNumber(Talent(1, 470 = PAPERWORK GREAT...)
                          * (this._DummyNumber / 10), "Small"))
                    elif this._GenINFO[1] == 485:
                        this._DummyNumber = TalentCalc(485 = VIRILE VIALS)
                            / max(Talent(1, 485 = VIRILE VIALS), 0.01)
                        this._DummyText2 = str(NotateNumber(Talent(1, 485 = VIRILE VIALS)
                          * this._DummyNumber, "Small"))
                    elif this._GenINFO[1] == 498:
                        this._DummyNumber = Talent(2, 498 = DIMENSIONAL WORMHOLE)
                        this._DummyText2 = "temp"
                        this._DummyText3 = "Also_respawns_mobs!"
                    elif this._GenINFO[1] == 500:
                        this._DummyNumber = save.Lv0[14]
                        this._DummyText2 = str(NotateNumber(Talent(1, 500 = BELIEVER STRENGTH)
                          * floor(this._DummyNumber / 10), "Small"))
                        this._DummyText3 = "_Weapon_Power"
                    elif this._GenINFO[1] == 505:
                        this._DummyText2 = str(NotateNumber(Talent(1, 505 = POLYTHEISM), "Small"))
                        this._DummyText3 = "%_Divinity_Points"
                    elif this._GenINFO[1] == 507:
                        this._DummyNumber = max(0, save.Divinity[25] - 10)
                        this._DummyText2 = str(NotateNumber(Talent(1, 507 = GODS CHOSEN CHILDREN)
                          * floor(this._DummyNumber), "Small"))
                    elif this._GenINFO[1] == 530:
                        this._DummyNumber = save.Lv0[12]
                        this._DummyText2 = str(NotateNumber(Talent(1, 530 = WIRED IN POWER)
                          * floor(this._DummyNumber / 10), "Small"))
                        this._DummyText3 = "_Weapon_Power"
                    elif this._GenINFO[1] == 531:
                        this._DummyNumber = TotalStats("WIS")
                        this._DummyText2 = str(NotateNumber(Talent(1, 531 = MEMORIAL SKULLS)
                          * (this._DummyNumber / 1000), "Small"))
                    elif this._GenINFO[1] == 590:
                        this._DummyNumber = ArcaneType("ArcaneUpgTotal", 0, 0)
                        this._DummyText2 = str(NotateNumber(Talent(1, 590 = GHASTLY POWER)
                          * (this._DummyNumber / 100), "Small"))
                        this._DummyText3 = "%_DMG,temp" + NotateNumber(
                            Talent(2, 590 = GHASTLY POWER)
                              * (this._DummyNumber / 100), "Small"
                        ) + "%_Aspd"
                    elif this._GenINFO[1] == 591:
                        this._DummyNumber = ArcaneType("ArcaneUpgTotal", 0, 0)
                        this._DummyText2 = str(NotateNumber(Talent(1, 591 = GHOULISH POWER)
                          * (this._DummyNumber / 100), "Small"))
                        this._DummyText3 = "%_ACC_and_DEF"
                    elif this._GenINFO[1] == 592:
                        this._DummyNumber = save.Lv0[12]
                        this._DummyText2 = str(NotateNumber(Talent(1, 592 = LABOTOMIZER)
                          * floor(this._DummyNumber / 10), "Small"))
                        this._DummyText3 = "%_Crit_Chance"
                    elif this._GenINFO[1] == 595:
                        this._DummyNumber = cache.DNSM.CalcTalentMAP[595]
                        this._DummyText2 = str(NotateNumber(1
                          + 0.01 * Talent(1, 595 = ESSENTIAL ESSENCE)
                          * floor(this._DummyNumber / 100), "Small"))
                        this._DummyText3 = "x_Cheaper_Upgrades"
                    elif this._GenINFO[1] == 616:
                        this._DummyNumber = cache.DNSM.CalcTalentMAP[616]
                        this._DummyText2 = str(NotateNumber(TalentCalc(616 = BEGINNER BEST CLASS), "Small"))
                        this._DummyText3 = "_Weapon_Power"
                    elif this._GenINFO[1] == 617:
                        this._DummyNumber = ArbitraryCode("TotalQuestsComplete")
                        this._DummyText2 = str(NotateNumber(min(0.1
                          * this._DummyNumber, Talent(1, 617 = STUDIOUS QUESTER)), "Small"))
                        this._DummyText3 = "%_Efficiency"
                    elif this._GenINFO[1] == 618:
                        this._DummyNumber = ArbitraryCode("TotalQuestsComplete")
                        this._DummyText2 = str(NotateNumber(min(this._DummyNumber, Talent(1, 618 = QUEST CHUNGUS)), "Small"))
                        this._DummyText3 = "_LUK"
                    elif this._GenINFO[1] == 658:
                        this._DummyNumber = ArbitraryCode("TotalQuestsComplete")
                        this._DummyText2 = str(NotateNumber(min(this._DummyNumber, Talent(1, 658 = QUEST KAPOW!)), "Small"))
                        this._DummyText3 = "%_Damage"
                    elif this._GenINFO[1] == 620:
                        this._DummyNumber = cache.DNSM.CalcTalentMAP[620]
                        this._DummyText2 = str(NotateNumber(TalentCalc(620 = WILL OF THE ELDEST), "Small"))
                        this._DummyText3 = "_All_Stat"
                    elif this._GenINFO[1] == 643:
                        this._DummyNumber = TalentCalc(643 = COINS FOR CHARON)
                            / max(Talent(1, 643 = COINS FOR CHARON), 0.01)
                        this._DummyText2 = str(NotateNumber(Talent(1, 643 = COINS FOR CHARON)
                          * this._DummyNumber, "Small"))
                    elif this._GenINFO[1] == 644:
                        this._DummyNumber = TalentCalc(644 = AMERICAN TIPPER)
                            / max(Talent(1, 644 = AMERICAN TIPPER), 0.01) * 10
                        this._DummyText2 = str(NotateNumber(Talent(1, 644 = AMERICAN TIPPER)
                          * (this._DummyNumber / 10), "Small"))
                    elif this._GenINFO[1] == 650:
                        this._DummyNumber = TalentCalc(650 = RANDO EVENT LOOTY)
                            / max(Talent(1, 650 = RANDO EVENT LOOTY), 0.01)
                        this._DummyText2 = str(NotateNumber(round(Talent(1, 650 = RANDO EVENT LOOTY)
                          * this._DummyNumber), "Small"))
                        this._DummyText3 = "%_AFK_Gains"
                    elif this._GenINFO[1] == 654:
                        this._DummyNumber = ArbitraryCode("StatueOnyxOwned")
                        this._DummyText2 = str(NotateNumber(Talent(1, 654 = MONOLITHIALISM)
                          * this._DummyNumber, "Small"))
                    elif this._GenINFO[1] == 655:
                        this._DummyNumber = save.OptionsListAccount[189]
                        this._DummyText2 = str(NotateNumber(Talent(1, 655 = BOSS BATTLE SPILLOVER)
                          * this._DummyNumber, "Small"))
                    elif this._GenINFO[1] == 656:
                        this._DummyNumber = round(
                            TalentCalc(656 = DREAMER DAMAGE)
                            / max(Talent(1, 656 = DREAMER DAMAGE), 0.01)
                        )
                        this._DummyText2 = str(NotateNumber(Talent(1, 656 = DREAMER DAMAGE)
                          * this._DummyNumber, "Small"))
                    if this._GenINFO[1] == 505:
                        SkillLevels_value = save.SkillLevels[505] - 10
                            * floor(save.SkillLevels[505] / 10)
                        if save.Divinity[25] <= SkillLevels_value:
                            this._DummyText = "God_Not_Unlocked"
                        elif SkillLevels_value == 6:
                            this._DummyText = "God_Not_Allowed"
                        elif save.Divinity[save.GetPlayersUsernames.indexOf(save.UserInfo[0]) + 12] == SkillLevels_value:
                            this._DummyText = "No_Double_Linking"
                        else:
                            this._DummyText = str(CustomLists.GodsInfo[floor(SkillLevels_value)][0])
                    elif this._GenINFO[1] == 588:
                        this._DummyText = "No_Crystal_Deployed"
                        this._DummyText3 = "Bruh..."
                        t = 0
                        i = getActorsOfType(getActorType(575))
                        while t < len(i):
                            s = i[t]
                            t += 1
                            if null != s
                                and not s.dead
                                and not s.recycled
                                and "19" == s.getAnimation():
                                this._DummyText3 = "temp"
                                if s.getCurrentFrame() == 0:
                                    this._DummyText = "_Purple_Kills"
                                    this._DummyNumber = save.MapBon[floor(save.CurrentMap)][0]
                                elif s.getCurrentFrame() == 1:
                                    this._DummyText = "_Yellow_Kills"
                                    this._DummyNumber = save.MapBon[floor(save.CurrentMap)][1]
                                else:
                                    this._DummyText = "_Blue_Kills"
                                    this._DummyNumber = save.MapBon[floor(save.CurrentMap)][2]
                                this._DummyText = str(NotateNumber(this._DummyNumber, "Big"))
                                  + this._DummyText
                                this._DummyNumber4 = this._DummyNumber
                                if floor(1000 * ArcaneType("ArcaneMapMulti", this._DummyNumber, 0)) == floor(1000 * ArcaneType("ArcaneMapMulti", this._DummyNumber4 + pow(10, 5), 0)):
                                    this._DummyText2 = "Increases_in_TONS_of_kills"
                                else:
                                    this._DummyNumber6 = 4
                                    s = 0
                                    while s < 5:
                                        s += 1
                                        while floor(10 * ArcaneType("ArcaneMapMulti", this._DummyNumber, 0)) == floor(10 * ArcaneType("ArcaneMapMulti", this._DummyNumber4 + pow(10, this._DummyNumber6), 0)):
                                            this._DummyNumber4 += pow(10, this._DummyNumber6)
                                        this._DummyNumber6 -= 1
                                    this._DummyText2 = "Increases_in_"
                                      + NotateNumber(this._DummyNumber4
                                      - this._DummyNumber, "Big")
                                      + "_kills"
                    else:
                        this._DummyText = str(NotateNumber(this._DummyNumber, "Big"))
                    if Language() < 0:
                        graphics.setFont(getFont(721))
                        graphics.drawString("e", 333, 101)
                    graphics.setFont(getFont(75))
                    if this._GenINFO[1] == 125
                        and TalentCalc(125 = PRECISION POWER) == 0:
                        graphics.drawString("Not_Enough_Accuracy.", 406, 236)
                    elif this._GenINFO[1] == 31:
                        graphics.drawString(
                            this._DummyText3 + "_Lv." + this._DummyText
                            + "temp(Lowest_Skill)", 406, 236
                        )
                        this._DummyText3 = "%_damage"
                    else:
                        graphics.drawString(
                            str(this._DummyText)
                            + CustomMaps.TalentMultiDisp[str(this._GenINFO[1])], 406, 236
                        )
                    graphics.drawString(this._DummyText2 + this._DummyText3, 423, 262)
            t = CustomMaps.TalentEnhDisp
            if str(this._GenINFO[1]) in CustomMaps.TalentEnhDisp
                and (TalentEnh(this._GenINFO[1]) > 0.01 or this._GenINFO[1] == 49):
                this._DummyList = []
                this._DummyList.push(235)
                this._DummyList.push(16)
                this._DummyList.push("")
                this._fonto = getFont(109)
                this._DummyList.push(this._fonto)
                this._DummyText = str(CustomMaps.TalentEnhDisp[str(this._GenINFO[1])])
                if ">" in this._DummyText:
                    this._DummyText2 = "Talents:"
                    for index3 in range(floor(min(10, save.SkillLevels[49] / 25))):
                        this._DummyText3 = str(CustomLists.TalentIconNames[floor(CustomLists.RANDOlist[94][index3])]).toLowerCase()
                        this._DummyText2 += this._DummyText3.charAt(0).toUpperCase()
                          + this._DummyText3.substring(1, len(this._DummyText3))
                        if index3 + 1 < floor(min(10, save.SkillLevels[49] / 25)):
                            this._DummyText2 += ",temp"
                    if floor(save.SkillLevels[49] / 25) < 1:
                        this._DummyText2 = "No_Talents_currently_enhanced._Put_in_at_least_25_talent_points."
                    this._DummyText = StringTools.replace(this._DummyText, ">", this._DummyText2)
                if "}" in this._DummyText:
                    this._DummyText2 = str(NotateNumber(100
                      * TalentEnh(35 = LUCKY CHARMS), "Small"))
                    this._DummyText = StringTools.replace(this._DummyText, "}", this._DummyText2)
                if "{" in this._DummyText:
                    if max(1, TalentEnh(146 = APOCALYPSE CHOW)) < 10000:
                        this._DummyText2 = "You_have_"
                          + cache.DNSM.CalcTalentMAP["49_4"]
                          + ",_for_a_total_bonus_of_"
                          + NotateNumber(max(1, TalentEnh(146 = APOCALYPSE CHOW)), "Small")
                          + "x"
                    else:
                        this._DummyText2 = "You_have_"
                          + cache.DNSM.CalcTalentMAP["49_4"]
                          + ",_for_a_total_bonus_of_"
                          + NotateNumber(max(1, TalentEnh(146 = APOCALYPSE CHOW)), "Big")
                          + "x"
                    this._DummyText = StringTools.replace(this._DummyText, "{", this._DummyText2)
                this._DummyList2 = linesofText(this._DummyText, this._DummyList)
                graphics.setFont(getFont(109))
                for s in range(len(this._DummyList2)):
                    graphics.drawString(str(this._DummyList2[s]), 341, round(24
                      + 15 * s + 3 * floor((8 - len(this._DummyList2)) / 5)))
                if floor(save.SkillLevels[49] / 25) != this._GenINFO[131]
                    and save.SkillLevels[49] > 5:
                    this._GenINFO[131] = floor(save.SkillLevels[49] / 25)
                    t = save.PlayerDATABASE
                    t[str(save.UserInfo[0])].SkillLevels[49] = save.SkillLevels[49]
                    save.DummyNumber4 = TalentCalc(-1)
                    this._DummyNumber = TalentEnh(-1)
```

**Uses:** `ArbitraryCode`, `ArcaneType`, `AtomCollider`, `GetBribeBonus`, `Language`, `MaxCapacity`, `NotateNumber`, `PlayerAccTot`, `PlayerHPmax`, `PlayerMPmax`, `PlayerSpeedBonus`, `RoyalG`, `SkillStats`, `Summoning`, `Talent`, `TalentCalc`, `TalentEnh`, `TotalStats`, `Windwalker`, `charAt`, `drawString`, `getAnimation`, `getCurrentFrame`, `getLOG`, `getTextWidth`, `indexOf`, `linesofText`, `push`, `setFont`, `substring`, `toLowerCase`, `toUpperCase`  
**Reads:** `AFKtarget`, `ChestSlotsOwned`, `CurrenciesOwned`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `Divinity`, `DummyNumber4`, `FamilyValuesMap`, `GemItemsPurchased`, `GemsOwned`, `GetPlayersUsernames`, `InventorySlotsOwned`, `KillsLeft2Advance`, `Lv0`, `MapBon`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `MonsterDefinitionsGET`, `OptionsListAccount`, `PetsStored`, `PixelHelperActor`, `PlayerDATABASE`, `SkillLevels`, `UserInfo`  

### _event_TASKS

**Inputs:** `e`

**Tables:** `RegAchieves[*][0]`

```python
if this.wrapper.enabled:
    if save.MenuType == 0 and save.MenuType2 == 23 and this._UIinventoryOn7[5] == 0:
        TaskProgress(0, 7, "total", 0)
        TaskProgress(1, 7, "total", 0)
        TaskProgress(2, 7, "total", 0)
        TaskProgress(3, 7, "total", 0)
        TaskProgress(4, 7, "total", 0)
        TaskProgress(5, 7, "total", 0)
        for t in range(420): # walks save.AchieveReg[0..419]
            if save.AchieveReg[t] == -1
                and "FILLERZZZ_ACH" != CustomLists.RegAchieves[t][0]:
                TaskProgress(floor(t / 70), 7, "add", 1)
        if save.QuestComplete.Desert_Davey2 == 1:
            this._GenINFO[22] = 1
            this._UIinventory7[16][1] = addImgInst("TaskTab2.png")
        if save.QuestComplete.Iceland_Irwin1 == 1:
            this._GenINFO[22] = 2
            this._UIinventory7[16][2] = addImgInst("TaskTab3.png")
        if save.QuestComplete.Nebula_Neddy1 == 1:
            this._GenINFO[22] = 3
            this._UIinventory7[16][3] = addImgInst("TaskTab4.png")
        if save.QuestComplete.Lava_Larry1 == 1:
            this._GenINFO[22] = 4
            this._UIinventory7[16][4] = addImgInst("TaskTab5.png")
        if save.QuestComplete.Spirit_Sungmin1 == 1:
            this._GenINFO[22] = 5
            this._UIinventory7[16][5] = addImgInst("TaskTab6.png")
        if save.QuestComplete.Wavey_Wayne1 == 1:
            this._GenINFO[22] = 6
            this._UIinventory7[16][6] = addImgInst("TaskTab7.png")
        UnlockHint(0, 19)
        this._customEvent_TasksOpenedRefresh()
        attachImageToActor(this._UIinventory7[5], this.actor, 0, 33, 1)
        this._UIinventoryOn7[5] = 1
        for t in range(12):
            attachImageToActor(this._UIinventory7[16][t], this.actor, 8 + 79 * t, 45, 1)
            this._UIinventoryOn7[16][t] = 1
            if this._GenINFO[2] == t:
                clearFiltersForImage(this._UIinventory7[16][t])
            elif t != 11:
                setFilterForImage(
                    this._UIinventory7[16][t],
                    createBrightnessFilter(-30)
                )
        this._TriggerTEXT = if this._GenINFO[2] == 9 then "F" else if this._GenINFO[6] == 1 then "bD" else "bB"
        this._customEvent_TaskStuff()
    elif save.MenuType == 0 and save.MenuType2 == 23 and this._UIinventoryOn7[5] == 1:
        if this._GenINFO[2] < 8:
            if this._UIinventoryOn7[7][0] == 1:
                setXForImage(this._UIinventory7[7][0], round(this._GenINFO[8]))
            if this._UIinventoryOn7[7][1] == 1:
                setXForImage(this._UIinventory7[7][1], round(this._GenINFO[8] + 480))
            if this._UIinventoryOn7[7][2] == 1:
                setXForImage(this._UIinventory7[7][2], round(this._GenINFO[8] + 960))
            if this._UIinventoryOn7[8][0] == 1:
                setXForImage(this._UIinventory7[8][0], round(this._GenINFO[9]))
            if this._UIinventoryOn7[8][1] == 1:
                setXForImage(this._UIinventory7[8][1], round(this._GenINFO[9] + 480))
            if this._UIinventoryOn7[8][2] == 1:
                setXForImage(this._UIinventory7[8][2], round(this._GenINFO[9] + 960))
            if this._GenINFO[2] == 0:
                this._GenINFO[8] -= 0.17
            this._GenINFO[9] -= 0.3
            if this._GenINFO[8] < -480:
                this._GenINFO[8] += 480
            if this._GenINFO[9] < -480:
                this._GenINFO[9] += 480
        if this._GenINFO[2] != this._GenINFO[3]:
            this._GenINFO[124] = this._GenINFO[123]
            this._GenINFO[126] = this._GenINFO[125]
            if this._GenINFO[3] < 8:
                this._TriggerTEXT = if this._GenINFO[6] == 0 then if this._GenINFO[123] == 0 then "aA" else "aG" else "aC"
            elif this._GenINFO[3] == 9:
                this._TriggerTEXT = "E"
            if this._GenINFO[2] < 8:
                this._TriggerTEXT = if this._GenINFO[6] == 0 then if this._GenINFO[123] == 0 then this._TriggerTEXT
                  + "bB" else this._TriggerTEXT
                  + "bH" else this._TriggerTEXT
                  + "bD"
            elif this._GenINFO[2] == 9:
                this._TriggerTEXT += "F"
            this._customEvent_TaskStuff()
            this._GenINFO[3] = this._GenINFO[2]
        elif this._GenINFO[6] != this._GenINFO[7]:
            this._TriggerTEXT = if this._GenINFO[6] == 0 then "CB" else "AD"
            this._customEvent_TaskStuff()
            this._GenINFO[7] = this._GenINFO[6]
        elif this._GenINFO[123] != this._GenINFO[124]:
            this._TriggerTEXT = if this._GenINFO[123] == 0 then "GB" else "AH"
            this._customEvent_TaskStuff()
            this._GenINFO[124] = this._GenINFO[123]
        elif this._GenINFO[125] != this._GenINFO[126]:
            this._TriggerTEXT = "I"
            this._customEvent_TaskStuff()
            this._GenINFO[126] = this._GenINFO[125]
        if this._GenINFO[4][1] != -1 and this._UIinventoryOn7[29] == 1:
            this._DummyNumber = round(
                5 * Math.sin(1.6 * save.PixelHelperActor[2].ActorEvents_167._GeneralInfo[14])
                  + 92 + 86 * (this._GenINFO[4][1]
                  - 4 * this._GenINFO[10][floor(this._GenINFO[4][0])])
            )
            setYForImage(this._UIinventory7[29], this._DummyNumber)
            if not (this._DummyNumber > 78 and this._DummyNumber < 393):
                this._UIinventory7[29].set_alpha(0)
        if this._GenINFO[6] == 1 and this._GenINFO[2] < 8:
            if this._GenINFO[14] >= this._GenINFO[12][floor(this._GenINFO[13])]:
                for index in range(13):
                    if this._UIinventoryOn7[20][index] == 1:
                        removeImage(this._UIinventory7[20][index])
                        this._UIinventoryOn7[20][index] = 0
                this._GenINFO[14] = 0
                this._GenINFO[13] += 1
                if this._GenINFO[13] >= len(this._GenINFO[12]):
                    this._GenINFO[13] = 0
                attachImageToActor(this._UIinventory7[20][floor(this._GenINFO[13])], this.actor, 131, 340, 1)
                this._UIinventoryOn7[20][floor(this._GenINFO[13])] = 1
            if this._GenINFO[15] >= 0.105:
                if this._UIinventoryOn7[20][13] == 1:
                    removeImage(this._UIinventory7[20][13])
                    this._UIinventoryOn7[20][13] = 0
                if this._UIinventoryOn7[20][14] == 1:
                    removeImage(this._UIinventory7[20][14])
                    this._UIinventoryOn7[20][14] = 0
                if this._UIinventoryOn7[20][15] == 1:
                    removeImage(this._UIinventory7[20][15])
                    this._UIinventoryOn7[20][15] = 0
                if this._UIinventoryOn7[20][16] == 1:
                    removeImage(this._UIinventory7[20][16])
                    this._UIinventoryOn7[20][16] = 0
                this._GenINFO[15] = 0
                this._GenINFO[16] += 1
                if this._GenINFO[16] >= 4:
                    this._GenINFO[16] = 0
                attachImageToActor(this._UIinventory7[20][floor(13
                  + this._GenINFO[16])], this.actor, 21, 272, 1)
                this._UIinventoryOn7[20][floor(13 + this._GenINFO[16])] = 1
    elif save.MenuType2 != 23 and this._UIinventoryOn7[5] == 1:
        save.PixelHelperActor[13].setAnimation("questDisp")
        removeImage(this._UIinventory7[5])
        this._UIinventoryOn7[5] = 0
        for index2 in range(12):
            if this._UIinventoryOn7[16][index2] == 1:
                removeImage(this._UIinventory7[16][index2])
                this._UIinventoryOn7[16][index2] = 0
        this._GenINFO[123] = 0
        this._GenINFO[124] = 0
        this._GenINFO[125] = -1
        this._GenINFO[126] = -1
        this._TriggerTEXT = "aACEG"
        this._customEvent_TaskStuff()
        save.OptionsListAccount[34] = 0
```

**Uses:** `TaskProgress`, `UnlockHint`, `_customEvent_TaskStuff`, `_customEvent_TasksOpenedRefresh`, `addImgInst`, `setAnimation`, `set_alpha`  
**Reads:** `AchieveReg`, `CustomLists`, `MenuType`, `MenuType2`, `OptionsListAccount`, `PixelHelperActor`, `QuestComplete`  

### _event_resetTalPresets

**Tables:** `TaskUnlocks[*][*]`, `TaskUnlocks[*][*][*][0]`, `TaskUnlocks[*][*][*][1]`, `TaskUnlocks[*][*][*][2]`

```python
if this.wrapper.enabled:
    if save.MenuType == 0
        and save.MenuType2 == 23
        and this._UIinventoryOn7[5] == 1
        and IsXYmouseWithinBounds(796, 887, 336, 387) == 1:
        for t in range(2):
            this._DummyRepeatIndex = t
            t = 0
            while t < len(save.Tasks[3][floor(this._DummyRepeatIndex)]):
                this._DummyNumber6 = t++
                if save.Tasks[3][floor(this._DummyRepeatIndex)][floor(this._DummyNumber6)] == 1:
                    this._DummyList = CustomLists.TaskUnlocks[floor(this._DummyRepeatIndex)][floor(this._DummyNumber6)]
                    for index in range(len(this._DummyList)):
                        if "PremiumGem" != this._DummyList[index][0]:
                            save.AnvilCraftStatus[floor(this._DummyList[index][1])][floor(this._DummyList[index][2])] = max(0, save.AnvilCraftStatus[floor(this._DummyList[index][1])][floor(this._DummyList[index][2])])
    if save.MenuType == 2
        and save.MenuType2 != 7
        and (save.SkillTabSelected in (1, 6, 18, 30))
        and save.PixelHelperActor[0].ActorEvents_29._SkillIconSelected == -1
        and save.Lv0[0] >= 15:
        e = 0
        while e < 2:
            t = e++
            if IsXYmouseWithinBounds(696 + 90 * t, 752 + 90 * t, 403, 460) == 1
                and Windwalker("CompassTempest", 0, 0) == 0
                and ArcaneType("TesseractArcanist", 0, 0) == 0:
                if t != save.PlayerStuff[1] and save.Lv0[0] > 14:
                    if save.CharacterClass == 29
                        and save.OptionsListAccount[387] == 1
                        and save.PixelHelperActor[3].ActorEvents_201._GenINFO[58] < 6:
                        save.DummyText3 = "KillDialogueEarly"
                        save.DummyNumber = 20
                        e = Engine.engine
                        save.DummyText = str(DialogueETC("Lava_Flame2", "No_changing_talents,_it's_part_of_the_rules.", getScreenX()
                          + 50, getScreenY() + 300))
                    elif save.CurrentMap % 50 == 0 or save.Lv0[0] < 10000:
                        if t == 0:
                            save.OptionsListAccount[129] = 1
                        save.TalPresetLISTS[floor(save.PlayerStuff[1])] = FirebaseStorage.deepCopyList(save.SkillLevels)
                        save.TalPresetATTACKS[floor(save.PlayerStuff[1])] = FirebaseStorage.deepCopyList(save.AttackLoadout)
                        save.PlayerStuff[1] = t
                        save.SkillLevels = FirebaseStorage.deepCopyList(save.TalPresetLISTS[t])
                        e = Engine.engine
                        save.AttackLoadout = FirebaseStorage.deepCopyList(save.TalPresetATTACKS[t])
                        save.PixelHelperActor[0].ActorEvents_29._SkillTabSelectedd = -2
                    else:
                        this._GenINFO[119] = 3
                break
```

**Uses:** `ArcaneType`, `DialogueETC`, `IsXYmouseWithinBounds`, `Windwalker`  
**Reads:** `AnvilCraftStatus`, `AttackLoadout`, `CharacterClass`, `CurrentMap`, `CustomLists`, `DummyNumber`, `DummyText`, `DummyText3`, `Lv0`, `MenuType`, `MenuType2`, `OptionsListAccount`, `PixelHelperActor`, `PlayerStuff`, `SkillLevels`, `SkillTabSelected`, `TalPresetATTACKS`, `TalPresetLISTS`, `Tasks`  

### init

**Tables:** `AchieveSpacing[*][2]`, `CardSets`, `CardSets[*][0]`, `CardSets[*][1]`, `CardStuff`, `CardStuff[*]`, `CardStuff[*][*]`, `CardStuff[*][*][0]`, `GuildBonuses[*][10]`, `GuildBonuses[*][11]`, `GuildGPtasks[*]`, `GuildGPtasks[*][1]`, `GuildGPtasks[*][2]`, `PlayerCapacities[0]`, `PlayerCapacities[0][*]`, `PlayerCapacities[0][*][0]`, `PlayerCapacities[0][*][1]`, `PlayerCapacities[0][*][2]`, `PlayerCapacities[1]`, `PlayerCapacities[1][*]`, `PlayerCapacities[1][*][0]`, `PlayerCapacities[1][*][1]`, `PlayerCapacities[1][*][2]`, `PlayerCapacities[2]`, `PlayerCapacities[2][*]`, `PlayerCapacities[2][*][*]`, `PlayerCapacities[2][*][0]`, `PlayerCapacities[2][0]`, `RANDOlist[25]`, `RANDOlist[25][*]`, `RANDOlist[26]`, `RANDOlist[26][*]`, `TaskUnlocks[*][*][0][0]`

```python
this._InputText = ""
this.actor.anchorToScreen()
save.PixelHelperActor[6] = this.actor
this._FiltersXoff = 0
this._GenINFO = []
this._GenINFO.push(0)
this._GenINFO.push(-1)
createRecycledActor(
    getActorType(340), 0, 0, 0
)
if save.CurrentMap < 50:
    this._GenINFO.push(0)
elif save.CurrentMap < 100:
    if save.QuestComplete.Desert_Davey2 == 1:
        this._GenINFO.push(1)
    else:
        this._GenINFO.push(0)
elif save.CurrentMap < 150:
    if save.QuestComplete.Iceland_Irwin1 == 1:
        this._GenINFO.push(2)
    else:
        this._GenINFO.push(0)
elif save.CurrentMap < 200:
    if save.QuestComplete.Nebula_Neddy1 == 1:
        this._GenINFO.push(3)
    else:
        this._GenINFO.push(0)
elif save.CurrentMap < 250:
    if save.QuestComplete.Lava_Larry1 == 1:
        this._GenINFO.push(4)
    else:
        this._GenINFO.push(0)
elif save.CurrentMap < 300:
    if save.QuestComplete.Spirit_Sungmin1 == 1:
        this._GenINFO.push(5)
    else:
        this._GenINFO.push(0)
elif save.CurrentMap < 350 and save.QuestComplete.Wavey_Wayne1 == 1:
    this._GenINFO.push(6)
else:
    this._GenINFO.push(0)
this._GenINFO.push(this._GenINFO[2])
this._DummyList = []
this._DummyList.push(-1)
this._DummyList.push(-1)
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(-1)
this._DummyList.push(-1)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DummyList = []
this._DummyList.push("|")
this._DummyList.push("\\")
this._DummyList.push("#")
this._DummyList.push(")")
this._DummyList.push("&")
this._DummyList.push("迷")
this._DummyList.push("在")
this._DummyList.push("|")
this._GenINFO.push(this._DummyList)
this._GenINFO.push(TaskStuff("UnlockPtsOwned", 0, "0"))
this._DummyList = []
this._DummyList.push(7)
this._DummyList.push(8)
this._DummyList.push(7)
this._DummyList.push(7)
this._DummyList.push(7)
this._DummyList.push(6)
this._DummyList.push(6)
this._DummyList.push(6)
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(7)
this._DummyList.push(22)
this._DummyList.push(60)
this._DummyList.push(90)
this._DummyList.push(106)
this._DummyList.push(119)
this._DummyList.push(999)
this._DummyList.push(999)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(0)
this._GenINFO.push(1)
this._GenINFO.push("Blank")
this._GenINFO.push("Blank")
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DummyNumber4 = 0
this._DummyList3 = []
this._DummyList2 = []
this._DummyList = []
this._DummyNumber3 = 0
this._DummyList.push(this._DummyNumber3)
this._DummyList3.push(this._DummyNumber4)
this._DummyList2.push(this._DummyNumber3 - 29)
for s in range(len(CustomLists.CardStuff)):
    this._DummyNumber4 += 1
    this._DummyNumber2 = round(ceil(len(CustomLists.CardStuff[s]) / 8) - 1)
    for index in range(floor(this._DummyNumber2)):
        this._DummyNumber4 += 1
        this._DummyNumber3 += 43
        this._DummyList.push(this._DummyNumber3)
    this._DummyNumber3 += 79
    this._DummyList.push(this._DummyNumber3)
    this._DummyList2.push(this._DummyNumber3 - 29)
    this._DummyList3.push(this._DummyNumber4)
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(1)
this._DummyList.push(2)
this._DummyList.push(3)
this._DummyList.push(4)
this._DummyList.push(5)
this._DummyList.push(6)
this._DummyList.push(7)
this._DummyList.push(8)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(this._DummyList2)
this._GenINFO.push(1)
this._GenINFO.push(this._DummyList3)
this._GenINFO.push(0)
this._DummyList = []
for s in range(72):
    this._DummyList.push([])
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(1)
this._DummyList.push(2)
this._DummyList.push(3)
this._DummyList.push(4)
this._DummyList.push(5)
this._DummyList.push(6)
this._DummyList.push(7)
this._DummyList.push(8)
this._GenINFO.push(this._DummyList)
save.DummyText = "ThisMonsterIsForUseInTheCardsSectionOfCodex!"
createRecycledActor(
    getActorType(1), 873, 150, 0
)
save.DummyText = "ehNvm"
this._GenINFO.push(getLastCreatedActor())
this._GenINFO[38].disableActorDrawing()
runLater(150, this.actor):
    this._GenINFO[38].moveToLayer(Script.engine.getLayerByName("3"))
    this._GenINFO[38].bringToFront()
this._GenINFO.push(1)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(0)
this._GenINFO.push("Blank")
this._GenINFO.push("Blank")
this._GenINFO.push([])
this._GenINFO.push(new StringMap())
for s in range(len(CustomLists.CardStuff)):
    this._DRI = s
    for index2 in range(len(CustomLists.CardStuff[floor(this._DRI)])):
        g = this._GenINFO[45]
        d = str(CustomLists.CardStuff[floor(this._DRI)][index2][0])
        g[d] = CustomLists.CardStuff[floor(this._DRI)][index2]
s = TalentCalc(-4)
save.DummyNumber4 = s
this._GenINFO.push(1)
this._GenINFO.push(0)
this._GenINFO.push(round(4 + save.GemItemsPurchased[63]))
this._GenINFO.push([])
i = len(CustomLists.CardStuff)
for s in range(i):
    this._DRI = s
    for index3 in range((8 * floor(len(CustomLists.CardStuff[floor(this._DRI)]) / 8))):
        this._DummyList = []
        this._DummyList.push(this._DRI)
        this._DummyList.push(index3)
        this._GenINFO[49].push(this._DummyList)
for s in range(72):
    this._TriggerNUM = s
    this._TriggerTEXT = "z"
    this._customEvent_cardStuff()
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[54].push(0)
this._GenINFO[54].push(0)
this._GenINFO[54].push(0)
this._GenINFO[54].push(0)
this._GenINFO[54].push(0)
this._GenINFO[54].push(0)
this._GenINFO[54].push(0)
this._GenINFO[54].push(0)
this._GenINFO[54].push(0)
this._GenINFO[54].push(0)
this._GenINFO[54].push(0)
this._GenINFO[54].push(0)
this._GenINFO[54].push(0)
this._GenINFO[54].push(0)
this._GenINFO[54][0] = 1
this._GenINFO[54][1] = 1
this._GenINFO[54][13] = 1
if save.NPCdialogue.Grasslands_Gary >= 9999:
    this._GenINFO[54][3] = 1
if save.NPCdialogue.Mr_Pigibank >= 9999:
    this._GenINFO[54][2] = 1
if save.NPCdialogue.Obol_Altar >= 2:
    this._GenINFO[54][4] = 1
if save.NPCdialogue.Builder_Bird >= 2:
    this._GenINFO[54][5] = 1
this._GenINFO[54][6] = 1
if save.NPCdialogue.Builder_Bird >= 2:
    this._GenINFO[54][7] = 1
if save.KillsLeft2Advance[50][0] < 1:
    this._GenINFO[54][8] = 1
if save.KillsLeft2Advance[150][0] < 1:
    this._GenINFO[54][9] = 1
if save.KillsLeft2Advance[50][0] < 1 and save.TowerInfo[0] >= 1:
    this._GenINFO[54][10] = 1
if Ninja("EmporiumBonus", 0, 0) == 1:
    this._GenINFO[54][11] = 1
if Spelunk("QuickRefUnlocked", 0, 0) == 1:
    this._GenINFO[54][12] = 1
if "Tutorial" not in getCurrentSceneName():
    this._GuildBonusXoffset2 = 0
    this._GuildBonusXoffset = 0
    this._DummyList = []
    this._GenINFO.push(this._DummyList)
    this._GenINFO[55] = FirebaseStorage.getGuildMembers()
    this._GenINFO.push(FirebaseStorage.getGuildPoints())
    this._GenINFO.push(save.OptionsListAccount[37])
    this._GenINFO.push(save.OptionsListAccount[38])
    this._GenINFO.push(save.GuildTasks[0])
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(-1)
    this._GenINFO.push(-1)
    this._DummyList2 = []
    for s in range(len(this._GenINFO[55])):
        this._DummyList2.push(s)
    this._GenINFO.push(this._DummyList2)
    this._GenINFO.push(-1)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(223)
    this._GenINFO.push(0)
    this._GenINFO.push(1)
    this._GenINFO.push(1)
    this._GenINFO.push(-1)
    this._GenINFO.push(save.NONdummies[0])
    this._GenINFO.push(5)
    t = 0
    i = this._GenINFO[55]
    while t < len(i):
        r = i[t]
        t += 1
        if r[0] in save.GetPlayersUsernames:
            this._GenINFO[75] = r[6]
            break
    this._GenINFO.push(-1)
    this._GenINFO.push(-1)
    this._GenINFO.push("temp")
    this._GenINFO.push(FirebaseStorage.getGuildApplicants())
    this._GenINFO.push(-1)
    this._DummyList = []
    this._DummyList.push(0)
    this._DummyList.push(0)
    this._DummyList.push(0)
    this._GenINFO.push(this._DummyList)
    this._DummyList = []
    this._GenINFO.push(this._DummyList)
    this._DummyList = []
    this._GenINFO.push(this._DummyList)
    this._GenINFO.push(-1)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(save.PlayerAutoMoveTOGGLE)
    this._GenINFO.push(-4)
    this._GenINFO.push(0)
    this._GenINFO.push(FirebaseStorage.getServerVarLoadList("GuildRank"))
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._DummyNumber = this._GenINFO[56]
    for s in range(18):
        if save.GuildTasks[0][s] != 0:
            this._DummyNumber += round(ArbitraryCode5Inputs("PtsSpentOnGuildBonus", CustomLists.GuildBonuses[s][10], CustomLists.GuildBonuses[s][11], save.GuildTasks[0][s], 0, 0))
    this._GenINFO.push(this._DummyNumber)
    this._GenINFO.push(InputsTxtAndNUM("GuildGpREQ", this._GenINFO[96]))
    this._GenINFO.push(InputsTxtAndNUM("GuildLv", this._GenINFO[96]))
    this._GenINFO.push(InputsTxtAndNUM("GuildMaxMembers", this._GenINFO[98]))
    this._GenINFO.push(InputsTxtAndNUM("GuildGpREQprev", this._GenINFO[96]))
    this._GenINFO.push(InputsTxtAndNUM("GuildLv", this._GenINFO[96]))
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(new StringMap())
    this._GenINFO.push(0)
    this._GenINFO.push(1)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._CardSetXoff = 0
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push([])
    this._GenINFO.push([])
    for s in range(len(CustomLists.CardSets)):
        this._GenINFO[113].push([])
    for s in range(len(CustomLists.CardStuff)):
        this._DummyRepeatIndex = s
        this._DummyList = []
        this._DummyList.push(0)
        this._DummyList.push(0)
        this._DummyList.push(0)
        this._DummyList.push(0)
        this._DummyList.push(0)
        this._DummyList.push(0)
        this._DummyNumber4 = 5
        for index4 in range(len(CustomLists.CardStuff[floor(this._DummyRepeatIndex)])):
            if "Blank" != CustomLists.CardStuff[floor(this._DummyRepeatIndex)][index4][0]:
                this._DummyList[0] += 1
                this._DummyNumber = RunCodeOfTypeXforThingY(
                    "CardLv",
                    str(CustomLists.CardStuff[floor(this._DummyRepeatIndex)][index4][0])
                )
                if this._DummyNumber != 0:
                    this._DummyList[floor(this._DummyNumber)] += 1
                this._DummyNumber4 = min(this._DummyNumber, this._DummyNumber4)
        this._GenINFO[113][floor(this._DummyRepeatIndex)].push(this._DummyNumber4)
        if this._DummyNumber4 == 0:
            this._GenINFO[113][floor(this._DummyRepeatIndex)].push(round(this._DummyList[0]
              - (this._DummyList[1] + (this._DummyList[2] + (this._DummyList[3] + (this._DummyList[4] + this._DummyList[5]))))))
        else:
            this._GenINFO[113][floor(this._DummyRepeatIndex)].push(this._DummyList[floor(this._DummyNumber4)])
        this._GenINFO[113][floor(this._DummyRepeatIndex)].push(this._DummyList[0])
        this._DummyList = []
        this._DummyList.push(0)
        this._DummyList.push(0)
        this._DummyNumber4 = 0
        for index5 in range(len(CustomLists.CardStuff[floor(this._DummyRepeatIndex)])):
            if "Blank" != CustomLists.CardStuff[floor(this._DummyRepeatIndex)][index5][0]:
                this._DummyList[0] = round(this._DummyList[0]
                  + RunCodeOfTypeXforThingY("CardLv", str(CustomLists.CardStuff[floor(this._DummyRepeatIndex)][index5][0])))
                this._DummyList[1] = round(this._DummyList[1] + 1)
        this._GenINFO[113][floor(this._DummyRepeatIndex)].push(floor(this._DummyList[0]
          / max(this._DummyList[1], 1)))
        this._GenINFO[113][floor(this._DummyRepeatIndex)].push(floor(this._DummyList[0]))
        this._GenINFO[113][floor(this._DummyRepeatIndex)].push(floor(this._DummyList[1]
          * (min(round(5 + Spelunk("6starCards", 0, 0)), floor(this._DummyList[0] / max(this._DummyList[1], 1)))
          + 1)))
    g = save.Cards[3]
    temp = keys(g)
    o = len(temp)
    d = 0
    while d < o:
        r = temp[d++]
        this._DummyNumber = -1
        for index6 in range(len(CustomLists.CardSets)):
            if r == CustomLists.CardSets[index6][0]:
                g = save.Cards[3]
                g[str(r)] = round(this._GenINFO[113][index6][3]
                  * CustomLists.CardSets[index6][1])
                break
    this._GenINFO.push(save.NONdummies[0])
    this._GenINFO.push(0)
    for s in range(9):
        this._DummyNumber4 = CustomLists.GuildGPtasks[floor(save.GuildTasks[s
          + 1][0])][1]
        if save.GuildTasks[s + 1][1] == 0
            and save.GuildTasks[s + 1][2] >= this._DummyNumber4:
            if save.OptionsListAccount[524] != 1:
                this._GenINFO[115] = 1
                break
            this._DummyList3 = CustomLists.GuildGPtasks[floor(save.GuildTasks[s
              + 1][0])]
            contributeGP(round(this._DummyList3[2]))
            TaskProgress(0, 5, "Guild", this._DummyList3[2])
            save.GuildTasks[s + 1][1] = 1
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(-1)
    this._GenINFO.push(0)
    this._GenINFO.push(-1)
    this._GenINFO.push(-1)
    this._GenINFO.push(2 + save.GemItemsPurchased[66])
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(-1)
    this._GenINFO.push(-1)
    this._GenINFO.push(0)
    this._GenINFO.push(new StringMap())
    if RiftStuff("RiftSkillBonus,0", 2) > 0.1:
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[24])] = 1
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[25])] = 1
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[33])] = 1
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[34])] = 1
    if RiftStuff("RiftSkillBonus,2", 2) > 0.1:
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[27])] = 1
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[28])] = 1
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[36])] = 1
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[37])] = 1
    if RiftStuff("RiftSkillBonus,3", 2) > 0.1:
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[30])] = 1
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[31])] = 1
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[39])] = 1
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[45])] = 1
    if RiftStuff("RiftSkillBonus,5", 2) > 0.1:
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[32])] = 1
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[40])] = 1
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[41])] = 1
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[75])] = 1
    if RiftStuff("RiftSkillBonus,6", 2) > 0.1:
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[53])] = 1
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[57])] = 1
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[58])] = 1
    if RiftStuff("RiftSkillBonus,8", 2) > 0.1:
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[54])] = 1
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[55])] = 1
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[52])] = 1
    if RiftStuff("RiftSkillBonus,18", 2) > 0.1:
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[97])] = 1
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[98])] = 1
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[99])] = 1
    if Summoning("VaultUpgBonus", 44, 0) > 0.1:
        g = this._GenINFO[128]
        g[str(CustomMaps.IDforCardBonus[12])] = 0
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push("Blank")
this._GenINFO.push("Blank")
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DummyList = []
this._DummyList2 = []
this._UIinventory7 = []
this._UIinventoryOn7 = []
for s in range(len(CustomLists.PlayerCapacities[0])):
    this._DummyList3 = CustomLists.PlayerCapacities[0][s]
    if this._DummyList3[1] == 0:
        this._DummyList.push(addImgInst("InvBagNoneX_x1.png"))
    else:
        g = save.InvBagsUsed
        if str(this._DummyList3[0]) in save.InvBagsUsed:
            this._DummyList.push(addImgInst(this._DummyList3[2] + "_x1.png"))
        else:
            this._DummyList.push(addImgInst("InvBagNone_x1.png"))
    this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for s in range(len(CustomLists.PlayerCapacities[1])):
    this._DummyList3 = CustomLists.PlayerCapacities[1][s]
    if this._DummyList3[1] == 0:
        this._DummyList.push(addImgInst("InvStorageNoneX_x1.png"))
    else:
        g = save.InvStorageUsed
        if str(this._DummyList3[0]) in save.InvStorageUsed:
            this._DummyList.push(addImgInst(this._DummyList3[2] + "_x1.png"))
        else:
            this._DummyList.push(addImgInst("InvStorageNone_x1.png"))
    this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for s in range(round(len(CustomLists.PlayerCapacities[2]) - 1)):
    this._DummyList3 = CustomLists.PlayerCapacities[2][s + 1]
    if save.MaxCarryCap[str(this._DummyList3[0])] == 10:
        this._DummyList.push(addImgInst("MaxCapBagNone.png"))
    elif str(save.MaxCarryCap[str(this._DummyList3[0])]) not in CustomLists.PlayerCapacities[2][0]:
        this._DummyList.push(addImgInst("Blank.png"))
    else:
        this._DummyList.push(addImgInst(this._DummyList3[CustomLists.PlayerCapacities[2][0].indexOf(str(save.MaxCarryCap[str(this._DummyList3[0])]))]
          + "_x1.png"))
    this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("StorageInfoA.png"))
this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
if Language() >= 0:
    this._UIinventory7.push(addImgInst("TalPopupPOW"
      + save.Number2Letter[floor(Language())]
      + ".png"))
else:
    this._UIinventory7.push(addImgInst("TalPopupPOW.png"))
this._UIinventoryOn7.push(0)
this._UIinventory7.push(addImgInst("TaskUI.png"))
this._UIinventoryOn7.push(0)
this._UIinventory7.push(addImgInst("TaskBGA1.png"))
this._UIinventoryOn7.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("TaskBGB" + round(this._GenINFO[2] + 1) + ".png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskBGB" + round(this._GenINFO[2] + 1) + ".png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskBGB" + round(this._GenINFO[2] + 1) + ".png"))
this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("TaskBGBb" + round(this._GenINFO[2] + 1) + ".png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskBGBb" + round(this._GenINFO[2] + 1) + ".png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskBGBb" + round(this._GenINFO[2] + 1) + ".png"))
this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._UIinventory7.push(addImgInst("TaskBGC" + round(this._GenINFO[2] + 1) + ".png"))
this._UIinventoryOn7.push(0)
this._UIinventory7.push(addImgInst("TaskBGD" + round(this._GenINFO[2] + 1) + ".png"))
this._UIinventoryOn7.push(0)
this._UIinventory7.push(addImgInst("TaskBGE" + round(this._GenINFO[2] + 1) + ".png"))
this._UIinventoryOn7.push(0)
this._DummyList = []
this._DummyList2 = []
for s in range(9):
    this._DummyList.push(addImgInst("TaskBoard" + round(this._GenINFO[2] + 1) + ".png"))
    this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("TaskShopButton"
  + round(this._GenINFO[2] + 1) + ".png"))
this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for s in range(9):
    this._DummyList.push(addImgInst("TaskBar" + round(this._GenINFO[2] + 1) + ".png"))
    this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("TaskRank0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskRank0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskRank0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskRank0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskRank0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskRank0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskRank0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskRank0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskRank0.png"))
this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for s in range(12):
    this._DummyList.push(addImgInst("TaskTab" + round(s + 1) + ".png"))
    this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for s in range(8):
    this._DummyList.push(addImgInst("TaskShopBoard"
      + round(this._GenINFO[2] + 1)
      + ".png"))
    this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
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
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("TaskRet" + round(this._GenINFO[2] + 1) + ".png"))
this._DummyList2.push(0)
for s in range(8):
    this._DummyList.push(addImgInst("TaskBuy" + round(this._GenINFO[2] + 1) + ".png"))
    this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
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
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskBubble1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskBubble2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskBubble3.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskBubble4.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskNPCshad" + round(this._GenINFO[2] + 1) + ".png"))
this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._UIinventory7.push(addImgInst("TaskUpgBG.png"))
this._UIinventoryOn7.push(0)
this._UIinventory7.push(addImgInst("TaskUpgDbar.png"))
this._UIinventoryOn7.push(0)
this._UIinventory7.push(addImgInst("TaskUpgDisp.png"))
this._UIinventoryOn7.push(0)
this._DummyList = []
this._DummyList2 = []
for s in range(14):
    this._DummyList.push(addImgInst("TaskUpgArrow" + round(s + 1) + ".png"))
    this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for s in range(28):
    this._DummyList.push(addImgInst("TaskShad.png"))
    this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for s in range(28):
    this._DummyList.push(addImgInst(CustomLists.TaskUnlocks[floor(s / 4)][s
      - 4 * floor(s / 4)][0][0] + ".png"))
    this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for s in range(28):
    this._DummyList.push(addImgInst("TaskCheck0.png"))
    this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("TaskUpgBlock0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskUpgBlock1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskUpgBlock2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskUpgBlock3.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskUpgBlock4.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskUpgBlock5.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskUpgBlock6.png"))
this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._UIinventory7.push(addImgInst("TaskUpgSel.png"))
this._UIinventoryOn7.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("TaskUnlBox.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("TaskBorder1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TaskBorder2.png"))
this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
t = 0
while t < 12:
    s = t
    t += 1
    if s == 0 or s > 7 or s == 1 and save.QuestComplete.Desert_Davey2 == 1:
        if s < 8:
            this._GenINFO[22] = s
    else:
        this._UIinventory7[16][s] = addImgInst("Blank.png")
this._UIinventory7.push(addImgInst("CardTop.png"))
this._UIinventoryOn7.push(0)
this._DummyList = []
this._DummyList2 = []
for s in range(7):
    if Language() >= 0:
        this._DummyList.push(addImgInst("uiqT"
          + save.Number2Letter[floor(Language())]
          + round(s + 1) + ".png"))
    else:
        this._DummyList.push(addImgInst("uiqT" + round(s + 1) + ".png"))
    this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for s in range(72):
    this._DummyList.push(addImgInst("CardsA" + (s - 11 * floor(s / 11)) + ".png"))
    this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
for s in range(72):
    this._TriggerNUM = s
    this._TriggerTEXT = "z"
    this._customEvent_cardStuff()
    if save.Cards[0][str(this._GenINFO[36][s][0])] > 0:
        this._UIinventory7[34][s] = addImgInst("Cards"
          + this._GenINFO[36][s][1] + ".png")
    else:
        this._UIinventory7[34][s] = if "Blank" == this._GenINFO[36][s][0]
            then addImgInst("Blank.png")
            else addImgInst("CardsBlank.png")
this._DummyList = []
this._DummyList2 = []
for s in range(72):
    this._DummyList.push(addImgInst("CardsBorder1.png"))
    this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("DropTblbg1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DropTblbg1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DropTblbg1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DropTblbg1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DropTblbg1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DropTblbg1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DropTblbg1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DropTblbg1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DropTblbg1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DropTblbg1.png"))
this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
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
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for s in range(16):
    this._DummyList.push(addImgInst("CardBanner" + round(s + 1) + ".png"))
    this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
if save.PlayerAutoMoveTOGGLE == 1:
    this._DummyList.push(addImgInst("cardbar2.png"))
else:
    this._DummyList.push(addImgInst("cardbar.png"))
if Language() >= 0:
    this._DummyList[0] = addImgInst("cardbar"
      + save.Number2Letter[floor(Language())]
      + ".png")
this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("CardBG.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._UIinventory7.push(addImgInst("CardsUI.png"))
this._UIinventoryOn7.push(0)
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
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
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
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
this._UIinventory7.push(addImgInst("Blank.png"))
this._UIinventoryOn7.push(0)
this._UIinventory7.push(addImgInst("Blank.png"))
this._UIinventoryOn7.push(0)
this._UIinventory7.push(addImgInst("UIQRmiddle.png"))
this._UIinventoryOn7.push(0)
this._DummyList = []
this._DummyList2 = []
for s in range(14):
    if this._GenINFO[54][s] == 1:
        if s == 13:
            this._DummyList.push(addImgInst("UIquickref14_"
              + save.OptionsListAccount[495]
              + ".png"))
        else:
            this._DummyList.push(addImgInst("UIquickref" + round(s + 1) + ".png"))
    else:
        this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory7.push(this._DummyList)
this._UIinventoryOn7.push(this._DummyList2)
if "Tutorial" not in getCurrentSceneName():
    this._UIinventory7.push(addImgInst("Gbase.png"))
    this._UIinventoryOn7.push(0)
    this._UIinventory7.push(addImgInst("Gbase2.png"))
    this._UIinventoryOn7.push(0)
    this._UIinventory7.push(addImgInst("Gflag"
      + min(30, max(1, this._GenINFO[98]))
      + ".png"))
    this._UIinventoryOn7.push(0)
    this._UIinventory7.push(addImgInst("Goverlay.png"))
    this._UIinventoryOn7.push(0)
    this._UIinventory7.push(addImgInst("Gbar.png"))
    this._UIinventoryOn7.push(0)
    this._DummyList = []
    this._DummyList2 = []
    this._DummyList.push(addImgInst("Gbutton1.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("Gbutton2.png"))
    this._DummyList2.push(0)
    this._UIinventory7.push(this._DummyList)
    this._UIinventoryOn7.push(this._DummyList2)
    this._DummyList = []
    this._DummyList2 = []
    this._DummyList.push(addImgInst("ClassIcons1.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("ClassIcons1.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("ClassIcons1.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("ClassIcons1.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("ClassIcons1.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("ClassIcons1.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("ClassIcons1.png"))
    this._DummyList2.push(0)
    this._UIinventory7.push(this._DummyList)
    this._UIinventoryOn7.push(this._DummyList2)
    this._UIinventory7.push(addImgInst("Gscroll.png"))
    this._UIinventoryOn7.push(0)
    if "0" == this._GenINFO[57]:
        this._UIinventory7.push(addImgInst("Blank.png"))
    else:
        this._UIinventory7.push(addImgInst("G2icon" + this._GenINFO[58] + ".png"))
    this._UIinventoryOn7.push(0)
    this._DummyList = []
    this._DummyList2 = []
    for s in range(18):
        this._DummyList.push(addImgInst("Gbonus" + round(s) + ".png"))
        this._DummyList2.push(0)
    this._UIinventory7.push(this._DummyList)
    this._UIinventoryOn7.push(this._DummyList2)
    this._UIinventory7.push(addImgInst("Gupg.png"))
    this._UIinventoryOn7.push(0)
    this._UIinventory7.push(addImgInst("Blank.png"))
    this._UIinventoryOn7.push(0)
    this._UIinventory7.push(addImgInst("Goverlay2.png"))
    this._UIinventoryOn7.push(0)
    this._DummyList = []
    this._DummyList2 = []
    for s in range(18):
        this._DummyList.push(addImgInst("Glock.png"))
        this._DummyList2.push(0)
    this._UIinventory7.push(this._DummyList)
    this._UIinventoryOn7.push(this._DummyList2)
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
    this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
    this._UIinventory7.push(this._DummyList)
    this._UIinventoryOn7.push(this._DummyList2)
    this._DummyList = []
    this._DummyList2 = []
    this._DummyList.push(addImgInst("Gbase3.png"))
    this._DummyList2.push(0)
    this._UIinventory7.push(this._DummyList)
    this._UIinventoryOn7.push(this._DummyList2)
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
    this._UIinventory7.push(this._DummyList)
    this._UIinventoryOn7.push(this._DummyList2)
    if Language() >= 0:
        this._UIinventory7.push(addImgInst("TalPopupMULTI"
          + save.Number2Letter[floor(Language())]
          + ".png"))
    else:
        this._UIinventory7.push(addImgInst("TalPopupMULTI.png"))
    this._UIinventoryOn7.push(0)
    this._UIinventory7.push(addImgInst("Cbg.png"))
    this._UIinventoryOn7.push(0)
    this._DummyList = []
    this._DummyList2 = []
    this._DummyList.push(addImgInst("Cardsetbg0.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("Cardsetbg1.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("Cardsetbg2.png"))
    this._DummyList2.push(0)
    this._UIinventory7.push(this._DummyList)
    this._UIinventoryOn7.push(this._DummyList2)
    this._DummyList = []
    this._DummyList2 = []
    if this._GenINFO[113][floor(3 * this._GenINFO[111])][0] == 0:
        this._DummyList.push(addImgInst("CardsBlank.png"))
    else:
        this._DummyList.push(addImgInst("CardSet0.png"))
    this._DummyList2.push(0)
    if this._GenINFO[113][floor(1 + 3 * this._GenINFO[111])][0] == 0:
        this._DummyList.push(addImgInst("CardsBlank.png"))
    else:
        this._DummyList.push(addImgInst("CardSet1.png"))
    this._DummyList2.push(0)
    if this._GenINFO[113][floor(2 + 3 * this._GenINFO[111])][0] == 0:
        this._DummyList.push(addImgInst("CardsBlank.png"))
    else:
        this._DummyList.push(addImgInst("CardSet2.png"))
    this._DummyList2.push(0)
    this._UIinventory7.push(this._DummyList)
    this._UIinventoryOn7.push(this._DummyList2)
    this._DummyList = []
    this._DummyList2 = []
    this._DummyList.push(addImgInst("CardsBorder1.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("CardsBorder1.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("CardsBorder1.png"))
    this._DummyList2.push(0)
    this._UIinventory7.push(this._DummyList)
    this._UIinventoryOn7.push(this._DummyList2)
    this._DummyList = []
    this._DummyList2 = []
    this._DummyList.push(addImgInst("CardsetButton1.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("CardsetButton1.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("CardsetButton1.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("Cbg2.png"))
    this._DummyList2.push(0)
    for s in range(16):
        this._DummyList.push(addImgInst("DropTblbg0.png"))
        this._DummyList2.push(0)
    for s in range(16):
        this._DummyList.push(addImgInst("Blank.png"))
        this._DummyList2.push(0)
    this._DummyList2.push(0)
    this._UIinventory7.push(this._DummyList)
    this._UIinventoryOn7.push(this._DummyList2)
    this._DummyList = []
    this._DummyList2 = []
    t = 0
    while t < len(CustomLists.RANDOlist[25]):
        s = t
        t += 1
        if s < 4:
            if save.CurrenciesOwned.KeysAll[s] <= 0:
                this._DummyList.push(addImgInst("Blank.png"))
            else:
                this._DummyList.push(addImgInst(str(CustomLists.RANDOlist[25][s])))
        elif s == 12 and save.CurrenciesOwned.KeysAll[4] <= 0:
            this._DummyList.push(addImgInst("Blank.png"))
        else:
            this._DummyList.push(addImgInst(str(CustomLists.RANDOlist[25][s])))
        this._DummyList2.push(0)
    this._UIinventory7.push(this._DummyList)
    this._UIinventoryOn7.push(this._DummyList2)
    this._DummyList = []
    this._DummyList2 = []
    for s in range(len(CustomLists.RANDOlist[26])):
        this._DummyList.push(addImgInst(CustomLists.RANDOlist[26][s] + "_x1.png"))
        if save.CurrenciesOwned.NPC[s] <= 0:
            setFilterForImage(
                this._DummyList[s],
                createBrightnessFilter(-100)
            )
        this._DummyList2.push(0)
    this._UIinventory7.push(this._DummyList)
    this._UIinventoryOn7.push(this._DummyList2)
    this._UIinventory7.push(addImgInst("StatueGcover.png"))
    this._UIinventoryOn7.push(0)
    this._UIinventory7.push(addImgInst("Blank.png"))
    this._UIinventoryOn7.push(0)
    this._UIinventory7.push(addImgInst("Blank.png"))
    this._UIinventoryOn7.push(0)
    this._UIinventory7.push(addImgInst("Blank.png"))
    this._UIinventoryOn7.push(0)
    this._UIinventory7.push(addImgInst("Blank.png"))
    this._UIinventoryOn7.push(0)
    this._UIinventory7.push(addImgInst("TaskAchBoard"
      + round(this._GenINFO[2] + 1)
      + ".png"))
    this._UIinventoryOn7.push(0)
    this._UIinventory7.push(addImgInst("Blank.png"))
    this._UIinventoryOn7.push(0)
    this._DummyList = []
    this._DummyList2 = []
    for s in range(70):
        this._DummyList.push(addImgInst("TaskAch"
          + save.Number2Letter[round(this._GenINFO[2] + 27)]
          + round(min(s + 1, CustomLists.AchieveSpacing[floor(this._GenINFO[2])][2]))
          + ".png"))
        this._DummyList2.push(0)
    this._UIinventory7.push(this._DummyList)
    this._UIinventoryOn7.push(this._DummyList2)
    this._DummyList = []
    this._DummyList2 = []
    for s in range(60):
        this._DummyList.push(addImgInst("TaskAchBorder"
          + round(this._GenINFO[2] + 1)
          + ".png"))
        this._DummyList2.push(0)
    this._UIinventory7.push(this._DummyList)
    this._UIinventoryOn7.push(this._DummyList2)
    this._UIinventory7.push(addImgInst("TaskRet"
      + round(this._GenINFO[2] + 1)
      + ".png"))
    this._UIinventoryOn7.push(0)
    this._UIinventory7.push(addImgInst("TalPopupENH.png"))
    this._UIinventoryOn7.push(0)
    this._UIinventory7.push(addImgInst("Blank.png"))
    this._UIinventoryOn7.push(0)
if save.NONdummies[9] != 11:
    save.NONdummies[9] = 11
    for s in range(len(save.StatueG)):
        if save.StatueG[s] >= 1:
            this._DummyNumber6 = s
            this._DummyText = "F"
            this._DummyNumber2 = 0
            this._DummyNumber3 = 0
            g = save.PlayerDATABASE
            temp = keys(g)
            o = len(temp)
            d = 0
            while d < o:
                r = temp[d++]
                if r == save.UserInfo[0]:
                    if save.StatueLevels[floor(this._DummyNumber6)][0] >= this._DummyNumber3
                        and save.StatueLevels[floor(this._DummyNumber6)][1] > this._DummyNumber2:
                        this._DummyNumber3 = save.StatueLevels[floor(this._DummyNumber6)][0]
                        this._DummyNumber2 = save.StatueLevels[floor(this._DummyNumber6)][1]
                        this._DummyText = str(r)
                elif save.PlayerDATABASE[str(r)].StatueLevels[floor(this._DummyNumber6)][0] >= this._DummyNumber3
                    and save.PlayerDATABASE[str(r)].StatueLevels[floor(this._DummyNumber6)][1] >= this._DummyNumber2:
                    this._DummyNumber3 = save.PlayerDATABASE[str(r)].StatueLevels[floor(this._DummyNumber6)][0]
                    this._DummyNumber2 = save.PlayerDATABASE[str(r)].StatueLevels[floor(this._DummyNumber6)][1]
                    this._DummyText = str(r)
            if "F" != this._DummyText:
                g = save.PlayerDATABASE
                g = keys(g)
                s = len(g)
                r = 0
                while r < s:
                    temp = g[r++]
                    save.PlayerDATABASE[str(temp)].StatueLevels[floor(this._DummyNumber6)][0] = this._DummyNumber3
                    save.PlayerDATABASE[str(temp)].StatueLevels[floor(this._DummyNumber6)][1] = this._DummyNumber2
                    if save.UserInfo[0] == temp and save.UserInfo[0] != this._DummyText:
                        save.StatueLevels[floor(this._DummyNumber6)][0] = this._DummyNumber3
                        save.StatueLevels[floor(this._DummyNumber6)][1] = this._DummyNumber2
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_StatueNew)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_StatueNewAnvilmark)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_StorageInfoTALENT)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_StorgInfoTALENT)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_TASKS)
)
runPeriodically(
    20,
    v(this, this._event_EveryNsecs), this.actor
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_2)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_CARDS)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_3)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_Tap)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_Release)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_resetTalPresets)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_quickForge)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_cardQuickRef)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_QuickRefGuildScroll)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_GUILDS)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_4)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_5)
)
this.addListener(
    Script.engine.whenAnyKeyPressed,
    v(this, this._event_PCTYPING)
)
this.addListener(
    Script.engine.whenAnyKeyReleased,
    v(this, this._event_6)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_UniquePopups)
)
runPeriodically(
    15000,
    v(this, this._event_EveryNsecs2), this.actor
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_8)
)
```

**Uses:** `ArbitraryCode5Inputs`, `InputsTxtAndNUM`, `Language`, `Ninja`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `Spelunk`, `Summoning`, `TalentCalc`, `TaskProgress`, `TaskStuff`, `_customEvent_cardStuff`, `addImgInst`, `addListener`, `anchorToScreen`, `bringToFront`, `contributeGP`, `disableActorDrawing`, `getLayerByName`, `indexOf`, `moveToLayer`, `push`, `v`  
**Reads:** `Cards`, `CurrenciesOwned`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DummyNumber4`, `DummyText`, `GemItemsPurchased`, `GetPlayersUsernames`, `GuildTasks`, `InvBagsUsed`, `InvStorageUsed`, `KillsLeft2Advance`, `MaxCarryCap`, `NONdummies`, `NPCdialogue`, `Number2Letter`, `OptionsListAccount`, `PixelHelperActor`, `PlayerAutoMoveTOGGLE`, `PlayerDATABASE`, `QuestComplete`, `StatueG`, `StatueLevels`, `TowerInfo`, `UserInfo`  
