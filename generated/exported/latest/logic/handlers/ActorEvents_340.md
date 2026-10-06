# ActorEvents_340

21 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_PrayerStuff](#_customevent_prayerstuff)
- [_customEvent_RefineryStuff](#_customevent_refinerystuff)
- [_customEvent_StarSignStuff](#_customevent_starsignstuff)
- [_customEvent_SteamAchieveDrops](#_customevent_steamachievedrops)
- [_customEvent_TrapStuff](#_customevent_trapstuff)
- [_customEvent_WorshipStuff](#_customevent_worshipstuff)
- [_event_](#_event_)
- [_event_01sec](#_event_01sec)
- [_event_10](#_event_10)
- [_event_11](#_event_11)
- [_event_1sec](#_event_1sec)
- [_event_2](#_event_2)
- [_event_3](#_event_3)
- [_event_4](#_event_4)
- [_event_5](#_event_5)
- [_event_6](#_event_6)
- [_event_7](#_event_7)
- [_event_8](#_event_8)
- [_event_9](#_event_9)
- [_event_Trapping](#_event_trapping)
- [init](#init)

---

### _customEvent_PrayerStuff

**Tables:** `PrayerInfo[*][5]`, `RANDOlist[8][*]`, `RefineryInfo[*][12]`

```python
if "a" in this._TRIGGEREDtext:
    for index in range(4):
        this._DummyRepeatIndex = 34 + index
        if this._DummyRepeatIndex in (35, 999, 999, 999):
            for index2 in range(len(this._UIinventory8[floor(this._DummyRepeatIndex)])):
                if this._UIinventoryOn8[floor(this._DummyRepeatIndex)][index2] == 1:
                    removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)][index2])
                    this._UIinventoryOn8[floor(this._DummyRepeatIndex)][index2] = 0
        elif this._UIinventoryOn8[floor(this._DummyRepeatIndex)] == 1:
            removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)])
            this._UIinventoryOn8[floor(this._DummyRepeatIndex)] = 0
if "b" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory8[34], this.actor, 166, 0, 1)
    this._UIinventoryOn8[34] = 1
    attachImageToActor(this._UIinventory8[36], this.actor, 0, 0, 1)
    this._UIinventory8[36].set_alpha(0)
    this._UIinventoryOn8[36] = 1
    attachImageToActor(this._UIinventory8[37], this.actor, 0, 0, 1)
    this._UIinventory8[37].set_alpha(0)
    this._UIinventoryOn8[37] = 1
    for index3 in range(25): # walks save.PrayersUnlocked[0..24]
        if this._UIinventoryOn8[35][index3] == 1:
            removeImage(this._UIinventory8[35][index3])
        if save.PrayersUnlocked[index3] < 1:
            this._UIinventory8[35][index3] = addImgInst("PrayerNone.png")
        else:
            this._UIinventory8[35][index3] = addImgInst("Prayer"
              + round(index3) + ".png")
        attachImageToActor(
            this._UIinventory8[35][index3], this.actor,
            round(CustomLists.RANDOlist[8][2 * index3]),
            round(CustomLists.RANDOlist[8][1 + 2 * index3]), 1
        )
        this._UIinventoryOn8[35][index3] = 1
if "c" in this._TRIGGEREDtext:
    if this._GenINFO[43] >= 0 and this._GenINFO[43] <= 24:
        this._UIinventory8[36].set_alpha(1)
        setXForImage(
            this._UIinventory8[36],
            round(CustomLists.RANDOlist[8][floor(2 * this._GenINFO[43])] - 16)
        )
        setYForImage(
            this._UIinventory8[36],
            round(CustomLists.RANDOlist[8][floor(1 + 2 * this._GenINFO[43])] - 16)
        )
        if this._UIinventoryOn8[37] == 1:
            removeImage(this._UIinventory8[37])
        this._UIinventory8[37] = addImgInst("Soul"
          + CustomLists.PrayerInfo[floor(this._GenINFO[43])][5]
          + "_x1.png")
        attachImageToActor(this._UIinventory8[37], this.actor, 0, 0, 1)
        this._UIinventoryOn8[37] = 1
        this._UIinventory8[37].set_alpha(1)
        if save.PrayersUnlocked[floor(this._GenINFO[43])] <= 0:
            this._UIinventory8[37].set_alpha(0)
        e = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED
        this._DummyNumber2 = e[("Soul"
          + CustomLists.PrayerInfo[floor(this._GenINFO[43])][5])]
        this._DummyNumber3 = WorshipStuff("PrayerCost", this._GenINFO[43])
        setXForImage(
            this._UIinventory8[37],
            round(
                675
                - (
                    37
                    + getFont(472).getTextWidth(NotateNumber(this._DummyNumber2, "Big")
                      + ("/" + NotateNumber(this._DummyNumber3, "Big")))
                      / Engine.SCALE
                ) / 2
            )
        )
        setYForImage(this._UIinventory8[37], 387)
    else:
        this._UIinventory8[36].set_alpha(0)
        this._UIinventory8[37].set_alpha(0)
if "d" in this._TRIGGEREDtext:
    for index4 in range(25): # walks save.PrayersUnlocked[0..24]
        clearFiltersForImage(this._UIinventory8[35][index4])
        if save.PrayersUnlocked[index4] >= 1:
            if index4 not in save.PrayersActive:
                setFilterForImage(
                    this._UIinventory8[35][index4],
                    createBrightnessFilter(-40)
                )
if "y" in this._TRIGGEREDtext:
    for index5 in range(12): # walks save.PrayersActive[0..11]
        if this._UIinventoryOn8[39][index5] == 1:
            removeImage(this._UIinventory8[39][index5])
        if save.PrayersActive[index5] == -1:
            if index5 >= this._GenINFO[49]:
                this._UIinventory8[39][index5] = addImgInst("PrayerSmolNone2.png")
            else:
                this._UIinventory8[39][index5] = addImgInst("PrayerSmolNone.png")
        else:
            this._UIinventory8[39][index5] = addImgInst("PrayerSmol"
              + round(save.PrayersActive[index5])
              + ".png")
        attachImageToActor(this._UIinventory8[39][index5], this.actor, round(581
          + 14 * floor(index5 / 6) + 29
          * (index5 - 6 * floor(index5 / 6))), round(363
          + 23 * floor(index5 / 6)), 1)
        this._GenINFO[50] = -1
        this._UIinventoryOn8[39][index5] = 1
if "z" in this._TRIGGEREDtext:
    this._DummyRepeatIndex = 39
    for index6 in range(len(this._UIinventory8[floor(this._DummyRepeatIndex)])):
        if this._UIinventoryOn8[floor(this._DummyRepeatIndex)][index6] == 1:
            removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)][index6])
            this._UIinventoryOn8[floor(this._DummyRepeatIndex)][index6] = 0
if "e" in this._TRIGGEREDtext:
    for index7 in range(7):
        if ceil(save.Refinery[0][0] / 3) > index7:
            this._DRI2 = index7
            for index8 in range(3):
                this._DummyRepeatIndex = index8
                if save.Refinery[0][0] > 3 * this._DRI2 + index8
                    and ("Blank" in save.Refinery[1] or CustomLists.RefineryInfo[floor(index8 + 3 * this._DRI2)][12] in save.Refinery[1])
                    and save.Refinery[floor(3 + (3 * this._DRI2 + index8))][4] > 0.00001
                    and save.Refinery[floor(3 + (3 * this._DRI2 + index8))][0] / Refinery("PowerCAP", save.Refinery[floor(3 + (3 * this._DRI2 + index8))][1]) * 100 >= save.Refinery[floor(3 + (3 * this._DRI2 + index8))][4]
                    and not (Refinery("RewardPct", save.Refinery[floor(3 + (3 * this._DRI2 + index8))][0]) < 1):
                    for index9 in range(8):
                        if save.Refinery[1][index9] == CustomLists.RefineryInfo[floor(this._DummyRepeatIndex + 3 * this._DRI2)][12]:
                            save.Refinery[2][index9] += Refinery("RewardPct", save.Refinery[floor(3
                              + (3 * this._DRI2 + this._DummyRepeatIndex))][0])
                            break
                        if index9 == 7:
                            for index10 in range(8):
                                if "Blank" == save.Refinery[1][index10]:
                                    save.Refinery[1][index10] = CustomLists.RefineryInfo[floor(3
                                      * this._DRI2 + this._DummyRepeatIndex)][12]
                                    save.Refinery[2][index10] = Refinery("RewardPct", save.Refinery[floor(3
                                      + (3 * this._DRI2 + this._DummyRepeatIndex))][0])
                                    break
                    save.Refinery[floor(3 + (3 * this._DRI2 + index8))][0] = 0
```

**Uses:** `NotateNumber`, `Refinery`, `WorshipStuff`, `addImgInst`, `getTextWidth`, `set_alpha`  
**Reads:** `CustomLists`, `PixelHelperActor`, `PrayersActive`, `PrayersUnlocked`, `Refinery`  

### _customEvent_RefineryStuff

**Tables:** `RefineryInfo[*][*]`

```python
if "z" == this._TRIGGEREDtext:
    save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
    save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
else:
    if "b" in this._TRIGGEREDtext:
        for i in range(13):
            this._DummyRepeatIndex = 21 + i
            if this._DummyRepeatIndex in (21, 22, 25, 999):
                if this._UIinventoryOn8[floor(this._DummyRepeatIndex)] == 1:
                    removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)])
                    this._UIinventoryOn8[floor(this._DummyRepeatIndex)] = 0
            else:
                for index in range(len(this._UIinventory8[floor(this._DummyRepeatIndex)])):
                    if this._UIinventoryOn8[floor(this._DummyRepeatIndex)][index] == 1:
                        removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)][index])
                        this._UIinventoryOn8[floor(this._DummyRepeatIndex)][index] = 0
        this._DummyRepeatIndex = 45
        for i in range(len(this._UIinventory8[floor(this._DummyRepeatIndex)])):
            if this._UIinventoryOn8[floor(this._DummyRepeatIndex)][i] == 1:
                removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)][i])
                this._UIinventoryOn8[floor(this._DummyRepeatIndex)][i] = 0
    if "a" in this._TRIGGEREDtext:
        attachImageToActor(this._UIinventory8[21], this.actor, 12, 39, 1)
        this._UIinventoryOn8[21] = 1
        attachImageToActor(this._UIinventory8[22], this.actor, 41, 55, 1)
        this._UIinventoryOn8[22] = 1
        for index2 in range(8):
            attachImageToActor(this._UIinventory8[27][index2], this.actor, round(62
              + 105 * index2), 18, 1)
            this._UIinventoryOn8[27][index2] = 1
            clearFiltersForImage(this._UIinventory8[27][index2])
            if index2 == this._GenINFO[35]
                and this._GenINFO[35] == this._GenINFO[37]
                or index2 == 7:
                setYForImage(this._UIinventory8[27][index2], 7)
            elif index2 == this._GenINFO[35]:
                setYForImage(this._UIinventory8[27][index2], 18)
                moveImageBy(this._UIinventory8[27][index2], 0, -11, 0.23, Easing.quadOut)
            elif index2 == this._GenINFO[37]:
                setYForImage(this._UIinventory8[27][index2], 7)
                moveImageBy(this._UIinventory8[27][index2], 0, 11, 0.23, Easing.quadOut)
                setFilterForImage(
                    this._UIinventory8[27][index2],
                    createBrightnessFilter(-40)
                )
            elif index2 != 7:
                setFilterForImage(
                    this._UIinventory8[27][index2],
                    createBrightnessFilter(-40)
                )
            setOrderForImage(
                this._UIinventory8[27][index2],
                round(getOrderForImage(this._UIinventory8[21]) - 1)
            )
            attachImageToActor(this._UIinventory8[26][index2], this.actor, round(71
              + 105 * index2), 22, 1)
            this._UIinventoryOn8[26][index2] = 1
        attachImageToActor(this._UIinventory8[45][0], this.actor, 771, 409, 1)
        this._UIinventoryOn8[45][0] = 1
    if "c" in this._TRIGGEREDtext:
        this._UIinventory8[24][0] = addImgInst("RefSlotBG"
          + round(1 + 3 * this._GenINFO[35])
          + ".png")
        attachImageToActor(this._UIinventory8[24][0], this.actor, 49, 93, 1)
        this._UIinventoryOn8[24][0] = 1
        this._UIinventory8[24][1] = addImgInst("RefSlotBG"
          + round(3 * this._GenINFO[35] + 1 + 1)
          + ".png")
        attachImageToActor(this._UIinventory8[24][1], this.actor, 49, 218, 1)
        this._UIinventoryOn8[24][1] = 1
        this._UIinventory8[24][2] = addImgInst("RefSlotBG"
          + round(3 * this._GenINFO[35] + 2 + 1)
          + ".png")
        attachImageToActor(this._UIinventory8[24][2], this.actor, 49, 343, 1)
        this._UIinventoryOn8[24][2] = 1
        for i in range(3):
            attachImageToActor(this._UIinventory8[30][i], this.actor, 627, round(133
              + 125 * i), 1)
            this._DummyNumber = max(
                0,
                floor(
                    78
                    * (
                        1
                        - save.Refinery[floor(3 + (3 * this._GenINFO[35] + i))][0]
                        / Refinery(
                            "PowerCAP",
                            save.Refinery[floor(3 + (3 * this._GenINFO[35] + i))][1]
                        )
                    )
                )
            )
            AdjustImgInst("width", this._UIinventory8[30][i], 100 * this._DummyNumber)
            setXForImage(this._UIinventory8[30][i], round(628 - this._DummyNumber))
            this._UIinventoryOn8[30][i] = 1
            attachImageToActor(this._UIinventory8[32][i], this.actor, 55, round(116
              + 125 * i), 1)
            this._UIinventoryOn8[32][i] = 1
            attachImageToActor(this._UIinventory8[29][i], this.actor, 55, round(162
              + 125 * i), 1)
            this._UIinventoryOn8[29][i] = 1
            clearFiltersForImage(this._UIinventory8[32][i])
            clearFiltersForImage(this._UIinventory8[29][i])
            if save.Refinery[floor(3 + (3 * this._GenINFO[35] + i))][3] == 1:
                setYForImage(this._UIinventory8[29][i], round(116 + 125 * i))
                setFilterForImage(
                    this._UIinventory8[32][i],
                    createHueFilter(147)
                )
                setFilterForImage(
                    this._UIinventory8[29][i],
                    createHueFilter(147)
                )
        for i in range(18):
            if "Blank" != CustomLists.RefineryInfo[floor(floor(i / 6) + 3 * this._GenINFO[35])][i - 6 * floor(i / 6)]:
                this._UIinventory8[23][i] = addImgInst("RefSlot"
                  + round(1 + (3 * this._GenINFO[35] + floor(i / 6)))
                  + ".png")
                this._UIinventory8[28][i] = addImgInst(CustomLists.RefineryInfo[floor(floor(i
                  / 6) + 3 * this._GenINFO[35])][i
                  - 6 * floor(i / 6)] + "_x1.png")
            else:
                this._UIinventory8[23][i] = addImgInst("RefSlot0.png")
                this._UIinventory8[28][i] = addImgInst("Blank.png")
            attachImageToActor(this._UIinventory8[23][i], this.actor, round(32
              * (floor(i / 3) - 2 * floor(i / 6))
              + 126 * (i - 3 * floor(i / 3))
              + 113), 108 + 41 * (floor(i / 3)
              - 2 * floor(i / 6)) + 125 * floor(i
              / 6), 1)
            this._UIinventoryOn8[23][i] = 1
            attachImageToActor(this._UIinventory8[28][i], this.actor, round(32
              * (floor(i / 3) - 2 * floor(i / 6))
              + 126 * (i - 3 * floor(i / 3))
              + 117), 110 + 41 * (floor(i / 3)
              - 2 * floor(i / 6)) + 125 * floor(i
              / 6), 1)
            this._UIinventoryOn8[28][i] = 1
        if this._GenINFO[38] == 0:
            if this._UIinventoryOn8[25] == 1:
                removeImage(this._UIinventory8[25])
            this._UIinventory8[25] = addImgInst("RefTitle"
              + round(this._GenINFO[35] + 1)
              + ".png")
            attachImageToActor(this._UIinventory8[25], this.actor, 109, 59, 1)
            this._UIinventoryOn8[25] = 1
        for i in range(len(this._UIinventory8[31])):
            if this._UIinventoryOn8[31][i] == 1:
                removeImage(this._UIinventory8[31][i])
            this._UIinventory8[31][i] = addImgInst("RefRankOverlay"
              + round(1 + (3 * this._GenINFO[35] + i))
              + ".png")
            if this._GenINFO[38] == 1:
                attachImageToActor(this._UIinventory8[31][i], this.actor, 542, 112
                  + 125 * i, 1)
                this._UIinventoryOn8[31][i] = 1
        for i in range(3):
            if save.Refinery[0][0] <= i + 3 * this._GenINFO[35]:
                attachImageToActor(this._UIinventory8[45][2
                  * i + 2], this.actor, 209, 133
                  + 125 * i, 1)
                this._UIinventoryOn8[45][2 * i + 2] = 1
                this._UIinventory8[45][2 * i
                  + 3] = addImgInst("Refinery"
                  + round(i + 3 * this._GenINFO[35])
                  + "_x1.png")
                attachImageToActor(this._UIinventory8[45][2
                  * i + 3], this.actor, 209, 131
                  + 125 * i, 1)
                this._UIinventoryOn8[45][2 * i + 3] = 1
    if "d" in this._TRIGGEREDtext:
        for index3 in range(8):
            if this._UIinventoryOn8[26][index3] == 1
                and (index3 < 1 + (min(1, floor(save.Refinery[0][0] / 3)) + max(0, ResearchStuff("RefineryTabsOwned", 0, 0) - 2)) or index3 == 7):
                removeImage(this._UIinventory8[26][index3])
                this._UIinventoryOn8[26][index3] = 0
    if "e" in this._TRIGGEREDtext:
        for index4 in range(8):
            if this._UIinventoryOn8[33][index4] == 1:
                removeImage(this._UIinventory8[33][index4])
                this._UIinventoryOn8[33][index4] = 0
            if save.MenuType == 0
                and save.MenuType2 == 26
                and this._UIinventoryOn8[21] == 1:
                this._UIinventory8[33][index4] = addImgInst(save.Refinery[1][index4]
                  + ".png")
                attachImageToActor(this._UIinventory8[33][index4], this.actor, 748
                  + 78 * (index4 - 2 * floor(index4 / 2)), 102
                  + 78 * floor(index4 / 2), 1)
                this._UIinventoryOn8[33][index4] = 1
    if "f" in this._TRIGGEREDtext
        and save.MenuType == 0
        and save.MenuType2 == 26
        and this._UIinventoryOn8[21] == 1:
        for index5 in range(3):
            this._DummyNumber = floor(
                78
                * (
                    1
                    - save.Refinery[floor(3 + (3 * this._GenINFO[35] + index5))][0]
                    / Refinery(
                        "PowerCAP",
                        save.Refinery[floor(3 + (3 * this._GenINFO[35] + index5))][1]
                    )
                )
            )
            AdjustImgInst("width", this._UIinventory8[30][index5], 100
              * this._DummyNumber)
            setXForImage(this._UIinventory8[30][index5], round(628 - this._DummyNumber))
    if "g" in this._TRIGGEREDtext:
        setFilterForImage(
            this._UIinventory8[45][0],
            createBrightnessFilter(-30)
        )
        for index6 in range(8):
            if save.Refinery[2][index6] >= 1:
                clearFiltersForImage(this._UIinventory8[45][0])
                break
    this._TRIGGEREDtext.indexOf("h")
```

**Uses:** `AdjustImgInst`, `Refinery`, `ResearchStuff`, `addImgInst`, `indexOf`, `shout`  
**Reads:** `CustomLists`, `MenuType`, `MenuType2`, `PixelHelperActor`, `Refinery`  

### _customEvent_StarSignStuff

**Tables:** `SSignInfoUI[*][0]`, `SSignInfoUI[*][1]`, `SSignInfoUI[*][2]`, `SSignInfoUI[*][3]`, `StarSigns[*][0]`

```python
Number2Letter_entry = save.Number2Letter[floor(this._GenINFO[75] + 1)]
SSignInfoUI_entry = CustomLists.SSignInfoUI[floor(this._DummyNumber4)][0]
if "c" in this._TRIGGEREDtext:
    for index in range(4):
        this._DummyRepeatIndex = index
        if this._DummyRepeatIndex == 1 or this._DummyRepeatIndex == 999:
            for index2 in range(len(this._UIinventory8[floor(this._DummyRepeatIndex)])):
                if this._UIinventoryOn8[floor(this._DummyRepeatIndex)][index2] == 1:
                    removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)][index2])
                    this._UIinventoryOn8[floor(this._DummyRepeatIndex)][index2] = 0
        elif this._UIinventoryOn8[floor(this._DummyRepeatIndex)] == 1:
            removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)])
            this._UIinventoryOn8[floor(this._DummyRepeatIndex)] = 0
        this._DummyRepeatIndex = 47
        for n in range(len(this._UIinventory8[floor(this._DummyRepeatIndex)])):
            if this._UIinventoryOn8[floor(this._DummyRepeatIndex)][n] == 1:
                removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)][n])
                this._UIinventoryOn8[floor(this._DummyRepeatIndex)][n] = 0
if "a" in this._TRIGGEREDtext:
    this._DummyNumber2 = 0
    for t in range(len(this._UIinventory8[1])):
        if this._UIinventoryOn8[1][t] == 1:
            removeImage(this._UIinventory8[1][t])
            this._UIinventoryOn8[1][t] = 0
    if this._GenINFO[75] == 0:
        this._DummyNumber2 = 34
    elif this._GenINFO[75] == 1 or this._GenINFO[75] == 2:
        this._DummyNumber2 = 30
    for t in range(floor(this._DummyNumber2)):
        if this._GenINFO[75] == 0:
            this._DummyNumber4 = t
        elif this._GenINFO[75] == 1:
            this._DummyNumber4 = 34 + t
        elif this._GenINFO[75] == 2:
            this._DummyNumber4 = 64 + t
        if this._UIinventoryOn8[1][t] == 1:
            removeImage(this._UIinventory8[1][t])
            this._UIinventoryOn8[1][t] = 0
        if SSignInfoUI_entry in str(save.PersonalValuesMap.StarSign).split(","):
            this._UIinventory8[1][t] = addImgInst("SignStar3"
              + Number2Letter_entry + ".png")
            if t == 21 and this._GenINFO[0] == 0 and this._GenINFO[75] == 0:
                this._UIinventory8[1][t] = addImgInst("SignStar3"
                  + Number2Letter_entry + ".png")
            this._GenINFO[4][floor(this._DummyNumber4)] = 3
        else:
            n = save.StarSignsUnlocked
            if str(CustomLists.StarSigns[floor(SSignInfoUI_entry)][0]) in save.StarSignsUnlocked
                or t == 0
                and this._GenINFO[75] == 0:
                this._UIinventory8[1][t] = addImgInst("SignStar2"
                  + Number2Letter_entry + ".png")
                if t == 21 and this._GenINFO[0] == 0 and this._GenINFO[75] == 0:
                    this._UIinventory8[1][t] = addImgInst("SignStarA2.png")
                elif t == 9 and this._GenINFO[0] == 0 and this._GenINFO[75] == 1:
                    this._UIinventory8[1][t] = addImgInst("SignStarB2.png")
                elif t == 15 and this._GenINFO[0] == 0 and this._GenINFO[75] == 2:
                    this._UIinventory8[1][t] = addImgInst("SignStarC2.png")
                this._GenINFO[4][floor(this._DummyNumber4)] = 2
            else:
                n = save.StarSignsUnlocked
                if str(CustomLists.StarSigns[floor(CustomLists.SSignInfoUI[floor(CustomLists.SSignInfoUI[floor(this._DummyNumber4)][3])][0])][0]) in save.StarSignsUnlocked:
                    this._UIinventory8[1][t] = addImgInst("SignStar1"
                      + Number2Letter_entry + ".png")
                    if t == 21 and this._GenINFO[0] == 0 and this._GenINFO[75] == 0:
                        this._UIinventory8[1][t] = addImgInst("SignStarA1.png")
                    elif t == 9 and this._GenINFO[0] == 0 and this._GenINFO[75] == 1:
                        this._UIinventory8[1][t] = addImgInst("SignStarB1.png")
                    elif t == 15 and this._GenINFO[0] == 0 and this._GenINFO[75] == 2:
                        this._UIinventory8[1][t] = addImgInst("SignStarC1.png")
                    this._GenINFO[4][floor(this._DummyNumber4)] = 1
                else:
                    this._UIinventory8[1][t] = addImgInst("SignStar0"
                      + Number2Letter_entry + ".png")
                    if t == 21 and this._GenINFO[0] == 0 and this._GenINFO[75] == 0:
                        this._UIinventory8[1][t] = addImgInst("SignStarA0.png")
                    elif t == 9 and this._GenINFO[0] == 0 and this._GenINFO[75] == 1:
                        this._UIinventory8[1][t] = addImgInst("SignStarB0.png")
                    elif t == 15 and this._GenINFO[0] == 0 and this._GenINFO[75] == 2:
                        this._UIinventory8[1][t] = addImgInst("SignStarC0.png")
                    this._GenINFO[4][floor(this._DummyNumber4)] = 0
        attachImageToActor(
            this._UIinventory8[1][t], this.actor,
            floor(CustomLists.SSignInfoUI[floor(this._DummyNumber4)][1]),
            floor(CustomLists.SSignInfoUI[floor(this._DummyNumber4)][2]), 1
        )
        this._UIinventoryOn8[1][t] = 1
        if RiftStuff("enabledStarSigns", 0) > SSignInfoUI_entry:
            if this._GenINFO[75] == 0:
                this._UIinventory8[1][t + 34] = addImgInst("SignStarInf0.png")
            elif this._GenINFO[75] == 1:
                this._UIinventory8[1][t + 34] = addImgInst("SignStarInf1.png")
            elif this._GenINFO[75] == 2:
                this._UIinventory8[1][t + 34] = addImgInst("SignStarInf2.png")
            if this._GenINFO[4][floor(this._DummyNumber4)] >= 2
                and SSignInfoUI_entry != 33
                and SSignInfoUI_entry != 43
                and SSignInfoUI_entry != 79:
                attachImageToActor(
                    this._UIinventory8[1][t + 34], this.actor,
                    round(20 + CustomLists.SSignInfoUI[floor(this._DummyNumber4)][1]),
                    round(22 + CustomLists.SSignInfoUI[floor(this._DummyNumber4)][2]), 1
                )
                this._UIinventoryOn8[1][t + 34] = 1
if "b" in this._TRIGGEREDtext:
    if this._UIinventoryOn8[2] == 1:
        removeImage(this._UIinventory8[2])
        this._UIinventoryOn8[2] = 0
    if this._GenINFO[1] != -1:
        attachImageToActor(this._UIinventory8[2], this.actor, floor(this._GenINFO[3][0]), floor(this._GenINFO[3][1]), 1)
        this._UIinventoryOn8[2] = 1
```

**Uses:** `RiftStuff`, `addImgInst`, `split`  
**Reads:** `CustomLists`, `Number2Letter`, `PersonalValuesMap`, `StarSignsUnlocked`  

### _customEvent_SteamAchieveDrops

**Tables:** `SteamAchieves[*][1]`, `SteamAchieves[*][2]`, `SteamAchieves[*][3]`

```python
runLater(500, this.actor) given t:
    if CustomLists.SteamAchieves[floor(cache.DNSM.SteamAchievedTrigger)][1] > 0:
        t = 0
        while t < floor(CustomLists.SteamAchieves[floor(cache.DNSM.SteamAchievedTrigger)][1]):
            s = t++
            runLater(1000 * (0.2 + 0.05 * s), this.actor) given e:
                t = save.NodeX
                e = save.OtherPlayers
                s = floor(t[floor(e[str(save.UserInfo[0])].ActorEvents_20._PlayerNode)])
                t = save.NodeLength
                e = save.OtherPlayers
                t = randomInt(s, floor(t[floor(e[str(save.UserInfo[0])].ActorEvents_20._PlayerNode)]))
                e = save.OtherPlayers
                DropSomething(
                    "PremiumGem", 1, 0, 0, 0, 0, 0, t,
                    e[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                )
    if CustomLists.SteamAchieves[floor(cache.DNSM.SteamAchievedTrigger)][2] > 0:
        t = 0
        i = floor(CustomLists.SteamAchieves[floor(cache.DNSM.SteamAchievedTrigger)][2])
        while t < i:
            s = t++
            runLater(400, this.actor) given e:
                e = "Timecandy" + CustomLists.SteamAchieves[floor(cache.DNSM.SteamAchievedTrigger)][3]
                t = randomInt(0, 960)
                i = save.OtherPlayers
                DropSomething(
                    e, 1, 0, 0, 0, 0, 0, t,
                    i[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                )
```

**Uses:** `DropSomething`  
**Reads:** `CustomLists`, `DNSM`, `NodeLength`, `NodeX`, `OtherPlayers`, `UserInfo`  

### _customEvent_TrapStuff

**Tables:** `TrapBoxInfo[*]`, `WorshipBASEinfos[*][6]`

```python
if "ZZZ" == this._TRIGGEREDtext:
    save.PlayerStuff[0] = max(save.PlayerStuff[0]
      - CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][6], 0)
    giveEXP(
        9,
        WorshipStuff("ExpRewards", 0)
    )
    this._DummyNumber4 = WorshipStuff("SoulRewards", 0)
    this._DummyNumber2 = if this._GenINFO[17][round(len(this._GenINFO[17]) - 1)] == 1
        then save.NodeX[floor(this._GenINFO[16][round(len(this._GenINFO[16]) - 1)])]
          + 15
        else save.NodeLength[floor(this._GenINFO[16][round(len(this._GenINFO[16])
          - 1)])] - 15
    if save.CurrentMap == 100:
        this._DummyNumber2 = 722
    for index in range(4):
        if index == 3:
            DropSomething(
                "Soul"
                + round(1 + WorshipStuff("TrialType", save.CurrentMap)), floor(min(1000000000, this._DummyNumber4 % 4
                  + this._DummyNumber4 / 4)), 0, 5
                  * this._GenINFO[17][round(len(this._GenINFO[17])
                  - 1)] + index, 8, this._GenINFO[16][round(len(this._GenINFO[16])
                  - 1)], 0, this._DummyNumber2, this._GenINFO[16][round(len(this._GenINFO[16])
                  - 1)]
            )
        else:
            DropSomething(
                "Soul"
                + round(1 + WorshipStuff("TrialType", save.CurrentMap)), floor(min(1000000000, this._DummyNumber4
                  / 4)), 0, 5 * this._GenINFO[17][round(len(this._GenINFO[17])
                  - 1)] + index, 8, this._GenINFO[16][round(len(this._GenINFO[16])
                  - 1)], 0, this._DummyNumber2, this._GenINFO[16][round(len(this._GenINFO[16])
                  - 1)]
            )
    if randomFloat() / ArbitraryCode("CardChanceMulti") < 0.05:
        if WorshipStuff("TrialType", save.CurrentMap) < 2:
            save.DummyText2 = "CardsD" + (
                17
                + WorshipStuff(
                    "TrialType",
                    save.CurrentMap
                )
            )
        elif WorshipStuff("TrialType", save.CurrentMap) == 2:
            save.DummyText2 = "CardsF3"
        elif WorshipStuff("TrialType", save.CurrentMap) < 5:
            save.DummyText2 = "CardsF" + (
                7
                + WorshipStuff(
                    "TrialType",
                    save.CurrentMap
                )
            )
        elif WorshipStuff("TrialType", save.CurrentMap) == 5:
            save.DummyText2 = "CardsF28"
        elif WorshipStuff("TrialType", save.CurrentMap) == 6:
            save.DummyText2 = "CardsF36"
        else:
            save.DummyText2 = "CardsF45"
        DropSomething(
            save.DummyText2, 1, 0, 9 * this._GenINFO[17][round(len(this._GenINFO[17])
              - 1)], 10, this._GenINFO[16][round(len(this._GenINFO[16])
              - 1)], 1, this._DummyNumber2, this._GenINFO[16][round(len(this._GenINFO[16])
              - 1)]
        )
    ConsumeFoods(-10)
elif "ZZZb" == this._TRIGGEREDtext:
    save.PlayerStuff[0] = max(save.PlayerStuff[0]
      - CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][6]
      * max(1, this._WorshipRewardMulti), 0)
    giveEXP(
        9,
        WorshipStuff("ExpRewards", 0)
        * max(1, this._WorshipRewardMulti * ResearchStuff("MSA_BonusRewards", 0, 0))
    )
    this._DummyNumber4 = WorshipStuff("SoulRewards", 0)
        * max(1, this._WorshipRewardMulti * ResearchStuff("MSA_BonusRewards", 0, 0))
    this._DummyNumber2 = if this._GenINFO[17][round(len(this._GenINFO[17]) - 1)] == 1
        then save.NodeX[floor(this._GenINFO[16][round(len(this._GenINFO[16]) - 1)])]
          + 15
        else save.NodeLength[floor(this._GenINFO[16][round(len(this._GenINFO[16])
          - 1)])] - 15
    if save.CurrentMap == 100:
        this._DummyNumber2 = 722
    e = 0
    while e < 4:
        t = e
        e += 1
        if t == 3:
            save.DummyText2 = "YESputInChest8910nocap"
            t = Engine.engine
            save.DummyText2 = str(GiveItem("Soul"
              + round(1 + WorshipStuff("TrialType", save.CurrentMap)), floor(min(2000000000, this._DummyNumber4 % 4 + this._DummyNumber4 / 4))))
        else:
            save.DummyText2 = "YESputInChest8910nocap"
            t = Engine.engine
            save.DummyText2 = str(GiveItem("Soul"
              + round(1 + WorshipStuff("TrialType", save.CurrentMap)), floor(min(2000000000, this._DummyNumber4 / 4))))
    if randomFloat() / ArbitraryCode("CardChanceMulti") < 0.05:
        if WorshipStuff("TrialType", save.CurrentMap) < 2:
            save.DummyText2 = "CardsD" + (
                17
                + WorshipStuff(
                    "TrialType",
                    save.CurrentMap
                )
            )
        elif WorshipStuff("TrialType", save.CurrentMap) == 2:
            save.DummyText2 = "CardsF3"
        elif WorshipStuff("TrialType", save.CurrentMap) < 5:
            save.DummyText2 = "CardsF" + (
                7
                + WorshipStuff(
                    "TrialType",
                    save.CurrentMap
                )
            )
        elif WorshipStuff("TrialType", save.CurrentMap) == 5:
            save.DummyText2 = "CardsF28"
        elif WorshipStuff("TrialType", save.CurrentMap) == 6:
            save.DummyText2 = "CardsF36"
        else:
            save.DummyText2 = "CardsF45"
        DropSomething(
            save.DummyText2, 1, 0, 9 * this._GenINFO[17][round(len(this._GenINFO[17])
              - 1)], 10, this._GenINFO[16][round(len(this._GenINFO[16])
              - 1)], 1, this._DummyNumber2, this._GenINFO[16][round(len(this._GenINFO[16])
              - 1)]
        )
    ConsumeFoods(-10)
else:
    if "b" in this._TRIGGEREDtext:
        for index2 in range(3):
            this._DummyRepeatIndex = 15 + index2
            if this._DummyRepeatIndex == 16 or this._DummyRepeatIndex == 999:
                for index3 in range(len(this._UIinventory8[floor(this._DummyRepeatIndex)])):
                    if this._UIinventoryOn8[floor(this._DummyRepeatIndex)][index3] == 1:
                        removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)][index3])
                        this._UIinventoryOn8[floor(this._DummyRepeatIndex)][index3] = 0
            elif this._UIinventoryOn8[floor(this._DummyRepeatIndex)] == 1:
                removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)])
                this._UIinventoryOn8[floor(this._DummyRepeatIndex)] = 0
    if "a" in this._TRIGGEREDtext:
        this._GenINFO[25] = -1
        this._GenINFO[26] = -1
        this._DummyNumber = 10
        this._DummyNumber2 = 50
        attachImageToActor(this._UIinventory8[15], this.actor, floor(this._DummyNumber), floor(this._DummyNumber2), 1)
        this._UIinventoryOn8[15] = 1
        e = 0
        while e < 6:
            t = e
            e += 1
            if t < len(CustomLists.TrapBoxInfo[floor(this._GenINFO[33])]):
                this._UIinventory8[16][t] = addImgInst("TrapSel"
                  + this._GenINFO[33] + ".png")
            else:
                this._UIinventory8[16][t] = addImgInst("Blank.png")
            attachImageToActor(this._UIinventory8[16][t], this.actor, floor(this._DummyNumber
              + (10 + 135 * (t - 3 * floor(t / 3)))), floor(this._DummyNumber2
              + (57 + 55 * floor(t / 3))), 1)
            this._UIinventoryOn8[16][t] = 1
        attachImageToActor(this._UIinventory8[17], this.actor, floor(this._DummyNumber
          + 279), floor(this._DummyNumber2
          + 12), 1)
        this._UIinventoryOn8[17] = 1
```

**Uses:** `ArbitraryCode`, `ConsumeFoods`, `DropSomething`, `GiveItem`, `ResearchStuff`, `WorshipStuff`, `addImgInst`, `giveEXP`  
**Reads:** `CurrentMap`, `CustomLists`, `DummyText2`, `NodeLength`, `NodeX`, `PlayerStuff`  

### _customEvent_WorshipStuff

**Tables:** `PrayerInfo`, `PrayerInfo[*][7]`, `PrayerInfo[*][8]`, `TDtraits[*][1]`, `TDtraits[*][2]`, `TDtraits[*][4]`, `TDtraits[*][5]`, `WorshipBASEinfos[*][0]`, `WorshipBASEinfos[*][1]`, `WorshipBASEinfos[*][2]`, `WorshipBASEinfos[*][4]`, `WorshipBASEinfos[*][5]`, `WorshipInfo[*]`, `WorshipInfo[*][*]`

```python
TDtraits_entry3 = CustomLists.TDtraits[floor(this._DummyList[0])][4]
TDtraits_entry2 = str(CustomLists.TDtraits[floor(this._DummyList[0])][5])
TDtraits_entry = str(CustomLists.TDtraits[floor(this._DummyList[0])][2])
WorshipBASEinfos_entry = CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][1]
if "z" == this._TRIGGEREDtext:
    for r in range(len(this._GenINFO[56])):
        this._DummyNumber = r
        this._DummyMap = new StringMap()
        this._DummyList = this._GenINFO[56][floor(this._DummyNumber)]
        for o in range(len(str(this._DummyList[9]))):
            if "A" == str(this._DummyList[9]).charAt(o):
                o = this._DummyMap
                m = TDtraits_entry
                g = CustomLists.TDtraits[floor(this._DummyList[0])][1]
                d = this._DummyMap
                g += d[TDtraits_entry]
                o[m] = g
            else:
                N = this._DummyMap
                R = TDtraits_entry2
                g = TDtraits_entry3
                d = this._DummyMap
                g += d[TDtraits_entry2]
                N[R] = g
        this._GenINFO[56][floor(this._DummyNumber)][10] = this._DummyMap
    for r in range(len(this._GenINFO[56])):
        this._DummyNumber = r
        this._DummyList = this._GenINFO[56][floor(this._DummyNumber)]
        for o in range(len(str(this._DummyList[9]))):
            if "A" == str(this._DummyList[9]).charAt(o):
                if this._DummyList[0] == 5:
                    for o in range(len(this._GenINFO[56])):
                        if TowerStats("range", this._DummyList[0], this._DummyList[5]) + 10 > DistanceEqn(this._GenINFO[56][o][6].getXCenter(), this._GenINFO[56][o][6].getYCenter(), this._DummyList[6].getXCenter(), this._DummyList[6].getYCenter()):
                            this._DummyList2 = this._GenINFO[56][o]
                            o = this._DummyList2[10]
                            m = TDtraits_entry
                            g = CustomLists.TDtraits[floor(this._DummyList[0])][1]
                            d = this._DummyList2[10]
                            g += d[TDtraits_entry]
                            o[m] = g
            elif this._DummyList[0] == 4:
                o = 0
                while o < len(this._GenINFO[56]):
                    N = o
                    o += 1
                    if N != this._DummyNumber
                        and TowerStats("range", this._DummyList[0], this._DummyList[5]) + 10 > DistanceEqn(this._GenINFO[56][N][6].getXCenter(), this._GenINFO[56][N][6].getYCenter(), this._DummyList[6].getXCenter(), this._DummyList[6].getYCenter()):
                        this._DummyList2 = this._GenINFO[56][N]
                        N = this._DummyList2[10]
                        R = TDtraits_entry2
                        g = TDtraits_entry3
                        d = this._DummyList2[10]
                        g += d[TDtraits_entry2]
                        N[R] = g
            elif this._DummyList[0] == 5 or this._DummyList[0] == 8:
                o = 0
                while o < len(this._GenINFO[56]):
                    N = o
                    o += 1
                    if N != this._DummyNumber:
                        this._DummyList2 = this._GenINFO[56][N]
                        N = this._DummyList2[10]
                        R = TDtraits_entry2
                        g = TDtraits_entry3
                        d = this._DummyList2[10]
                        g += d[TDtraits_entry2]
                        N[R] = g
    for r in range(len(this._GenINFO[56])):
        this._DummyList = this._GenINFO[56][r]
        this._DummyList[8] = TowerStats("atkcd", this._DummyList[0], this._DummyList[5])
          / (1 + this._DummyList[10][0] / 100)
else:
    if "b" in this._TRIGGEREDtext:
        save.ExpType = getValueForScene(
            save.SceneEvents_n, "_DefaultExpType"
        )
        for r in range(4):
            this._DummyRepeatIndex = r + 4
            if this._DummyRepeatIndex == 4
                or this._DummyRepeatIndex == 5
                or this._DummyRepeatIndex == 6:
                if this._UIinventoryOn8[floor(this._DummyRepeatIndex)] == 1:
                    removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)])
                    this._UIinventoryOn8[floor(this._DummyRepeatIndex)] = 0
            else:
                for index in range(len(this._UIinventoryOn8[floor(this._DummyRepeatIndex)])):
                    if this._UIinventoryOn8[floor(this._DummyRepeatIndex)][index] == 1:
                        removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)][index])
                        this._UIinventoryOn8[floor(this._DummyRepeatIndex)][index] = 0
        for r in range(len(this._UIinventoryOn8[46])):
            if this._UIinventoryOn8[46][r] == 1:
                removeImage(this._UIinventory8[46][r])
                this._UIinventoryOn8[46][r] = 0
    if "a" in this._TRIGGEREDtext:
        this._UIinventory8[5] = addImgInst("WorshipTop" + this._GenINFO[6] + ".png")
        this._UIinventory8[6] = addImgInst("Soul"
          + round(this._GenINFO[6] + 1)
          + "_x1.png")
        this._DummyNumber = this._GenINFO[10][0]
        this._DummyNumber2 = this._GenINFO[10][1] + this._GenINFO[12]
        attachImageToActor(
            this._UIinventory8[4],
            save.OriginPixelActor[2], floor(this._DummyNumber), floor(this._DummyNumber2), 1
        )
        attachImageToActor(
            this._UIinventory8[5],
            save.OriginPixelActor[2], floor(this._DummyNumber
              + 3), floor(this._DummyNumber2
              + 6), 1
        )
        attachImageToActor(
            this._UIinventory8[6],
            save.OriginPixelActor[2], floor(this._DummyNumber
              + 96), floor(this._DummyNumber2
              + 40), 1
        )
        this._GenINFO[11] = 1
        runLater(320, this.actor):
            this._GenINFO[11] = 2
        this._UIinventoryOn8[4] = 1
        moveImageBy(this._UIinventory8[4], 0, -1
          * this._GenINFO[12], 0.3, Easing.quadOut)
        this._UIinventory8[4].set_alpha(0)
        fadeImageTo(this._UIinventory8[4], 1, 0.25, Easing.quadOut)
        this._UIinventoryOn8[5] = 1
        moveImageBy(this._UIinventory8[5], 0, -1
          * this._GenINFO[12], 0.3, Easing.quadOut)
        this._UIinventory8[5].set_alpha(0)
        fadeImageTo(this._UIinventory8[5], 1, 0.25, Easing.quadOut)
        this._UIinventoryOn8[6] = 1
        moveImageBy(this._UIinventory8[6], 0, -1
          * this._GenINFO[12], 0.3, Easing.quadOut)
        this._UIinventory8[6].set_alpha(0)
        fadeImageTo(this._UIinventory8[6], 1, 0.25, Easing.quadOut)
        attachImageToActor(
            this._UIinventory8[7][0],
            save.OriginPixelActor[2], floor(this._DummyNumber
              + 9), floor(this._DummyNumber2
              + 90), 1
        )
        moveImageBy(this._UIinventory8[7][0], 0, -1
          * this._GenINFO[12], 0.3, Easing.quadOut)
        this._UIinventory8[7][0].set_alpha(0)
        fadeImageTo(this._UIinventory8[7][0], 1, 0.25, Easing.quadOut)
        this._UIinventoryOn8[7][0] = 1
        attachImageToActor(
            this._UIinventory8[7][1],
            save.OriginPixelActor[2], floor(this._DummyNumber
              + 9 + 152), floor(this._DummyNumber2
              + 90), 1
        )
        moveImageBy(this._UIinventory8[7][1], 0, -1
          * this._GenINFO[12], 0.3, Easing.quadOut)
        this._UIinventory8[7][1].set_alpha(0)
        fadeImageTo(this._UIinventory8[7][1], 1, 0.25, Easing.quadOut)
        this._UIinventoryOn8[7][1] = 1
    if "c" in this._TRIGGEREDtext:
        this._DummyNumber = StringTools.replace(this._TRIGGEREDtext, "c", "")
        this._GenINFO[85] = -10
        if WorshipStuff("TrialType", save.CurrentMap) == 0
            and this._GenINFO[88] == 1
            and this._DummyNumber > save.OptionsListAccount[209]:
            save.OptionsListAccount[209] = this._DummyNumber
        if this._DummyNumber == 51 and this._GenINFO[74] == 1:
            if WorshipStuff("TrialType", save.CurrentMap) == 0:
                Reg_ach_add_status(152, 1)
            elif WorshipStuff("TrialType", save.CurrentMap) == 1:
                Reg_ach_add_status(167, 1)
            elif WorshipStuff("TrialType", save.CurrentMap) == 2:
                Reg_ach_add_status(178, 1)
            elif WorshipStuff("TrialType", save.CurrentMap) == 4:
                this._DummyNumber4 = 0
                for index2 in range(len(this._GenINFO[56])):
                    if this._GenINFO[56][index2][0] == 7
                        and this._GenINFO[56][index2][5] >= 5:
                        this._DummyNumber4 += 1
                if this._DummyNumber4 >= 3:
                    Reg_ach_add_status(238, 1)
            elif WorshipStuff("TrialType", save.CurrentMap) == 5:
                Reg_ach_add_status(286, 1)
            elif WorshipStuff("TrialType", save.CurrentMap) == 6:
                Reg_ach_add_status(378, 1)
        if WorshipStuff("TrialType", save.CurrentMap) == 4
            and save.QuestComplete.Royal_Worm5 == 0:
            save.QuestStatus.Royal_Worm5[0] = this._DummyNumber
        if WorshipStuff("TrialType", save.CurrentMap) == 3 and this._DummyNumber >= 11:
            ProgressStarsign(27, 100)
        if this._DummyNumber == 1:
            this._GenINFO[74] = 1
            this._GenINFO[88] = 1
        if this._DummyNumber == 0:
            ActionBlock("KillWormholeMobs", "yo", 0, 0)
            save.DummyText3 = "isEtcPortal"
            createRecycledActor(
                getActorType(47),
                CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][4],
                CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][5], 0
            )
            this._GenINFO[14] = getLastCreatedActor()
            this._GenINFO[15] = 1
    if "e" in this._TRIGGEREDtext:
        this._DummyRepeatIndex = 8
        if this._UIinventoryOn8[floor(this._DummyRepeatIndex)] == 1:
            removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)])
            this._UIinventoryOn8[floor(this._DummyRepeatIndex)] = 0
        this._DummyRepeatIndex = 9
        if this._UIinventoryOn8[floor(this._DummyRepeatIndex)] == 1:
            removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)])
            this._UIinventoryOn8[floor(this._DummyRepeatIndex)] = 0
        this._DummyRepeatIndex = 10
        if this._UIinventoryOn8[floor(this._DummyRepeatIndex)] == 1:
            removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)])
            this._UIinventoryOn8[floor(this._DummyRepeatIndex)] = 0
        this._DummyRepeatIndex = 22
        for r in range(len(this._GenINFO[floor(this._DummyRepeatIndex)])):
            removeImage(this._GenINFO[floor(this._DummyRepeatIndex)][r])
        for r in range(4):
            this._DummyRepeatIndex = r + 40
            if this._DummyRepeatIndex == 40
                or this._DummyRepeatIndex == 9999
                or this._DummyRepeatIndex == 9999:
                if this._UIinventoryOn8[floor(this._DummyRepeatIndex)] == 1:
                    removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)])
                    this._UIinventoryOn8[floor(this._DummyRepeatIndex)] = 0
            else:
                for index3 in range(len(this._UIinventoryOn8[floor(this._DummyRepeatIndex)])):
                    if this._UIinventoryOn8[floor(this._DummyRepeatIndex)][index3] == 1:
                        removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)][index3])
                        this._UIinventoryOn8[floor(this._DummyRepeatIndex)][index3] = 0
    if "d" in this._TRIGGEREDtext:
        attachImageToActor(
            this._UIinventory8[40],
            save.OriginPixelActor[5], 260, -60, 1
        )
        this._UIinventoryOn8[40] = 1
        for r in range(9):
            attachImageToActor(
                this._UIinventory8[41][r],
                save.OriginPixelActor[5], 263 + 49 * r, -58, 1
            )
            attachImageToActor(
                this._UIinventory8[42][r],
                save.OriginPixelActor[5], 263 + 49 * r, -58, 1
            )
            this._UIinventoryOn8[41][r] = 1
            this._UIinventoryOn8[42][r] = 1
        this._DummyNumber = 224
        this._DummyNumber2 = -55
        attachImageToActor(
            this._UIinventory8[8],
            save.OriginPixelActor[5], floor(this._DummyNumber), floor(this._DummyNumber2), 1
        )
        attachImageToActor(
            this._UIinventory8[10],
            save.OriginPixelActor[5], floor(this._DummyNumber
              + 143), floor(this._DummyNumber2
              + 32), 1
        )
        attachImageToActor(
            this._UIinventory8[9],
            save.OriginPixelActor[5], floor(this._DummyNumber
              + 128), floor(this._DummyNumber2
              + 6), 1
        )
        this._UIinventoryOn8[8] = 1
        moveImageBy(this._UIinventory8[8], 0, 55, 0.3, Easing.quadOut)
        this._UIinventoryOn8[9] = 1
        moveImageBy(this._UIinventory8[9], 0, 55, 0.3, Easing.quadOut)
        this._UIinventoryOn8[10] = 1
        moveImageBy(this._UIinventory8[10], 0, 55, 0.3, Easing.quadOut)
        for r in range(6):
            this._UIinventoryOn8[43][r] = 1
            if r > 3:
                attachImageToActor(
                    this._UIinventory8[43][r],
                    save.OriginPixelActor[5], 890, -55, 1
                )
            else:
                attachImageToActor(
                    this._UIinventory8[43][r],
                    save.OriginPixelActor[5], round(752
                      + -713 * floor((98 + r) / 100)
                      + -122 * floor((97 + r) / 100)
                      + 61 * r), -55, 1
                )
            clearFiltersForImage(this._UIinventory8[43][r])
            moveImageBy(this._UIinventory8[43][r], 0, 58, 0.3, Easing.quadOut)
    if "f" in this._TRIGGEREDtext:
        for index4 in range(len(CustomLists.PrayerInfo)): # walks save.PrayersUnlocked[0..len(CustomLists.PrayerInfo) - 1]
            if CustomLists.PrayerInfo[index4][8] == WorshipStuff("TrialType", save.CurrentMap)
                and save.PrayersUnlocked[index4] == 0
                and StringTools.replace(this._TRIGGEREDtext, "f", "") >= CustomLists.PrayerInfo[index4][7]:
                save.PrayersUnlocked[index4] = 1
                this._GenINFO[68] = []
                this._GenINFO[68].push(addImgInst("NewPray.png"))
                this._GenINFO[68].push(addImgInst("Prayer" + index4 + ".png"))
                attachImageToActor(this._GenINFO[68][1], this.actor, 10, -122, 1)
                attachImageToActor(this._GenINFO[68][0], this.actor, 4, -55, 1)
                moveImageTo(this._GenINFO[68][0], 4, 72, 1, Easing.linear)
                moveImageTo(this._GenINFO[68][1], 10, 6, 1, Easing.linear)
                runLater(6000, this.actor):
                    moveImageTo(this._GenINFO[68][0], 4, -55, 0.75, Easing.quadOut)
                    moveImageTo(this._GenINFO[68][1], 10, -122, 0.75, Easing.quadOut)
        this._DummyNumber = StringTools.replace(this._TRIGGEREDtext, "f", "")
        this._DummyList = FirebaseStorage.deepCopyList(CustomLists.WorshipInfo[floor(WorshipStuff("TrialType", save.CurrentMap))][floor(min(max(0, round(WorshipStuff("waveAdjustment", this._DummyNumber - 1))), round(len(CustomLists.WorshipInfo[floor(WorshipStuff("TrialType", save.CurrentMap))]) - 1)))])
        if WorshipStuff("waveAdjustmentTIER", this._DummyNumber - 1) > 0:
            this._DummyList[0] = ceil(this._DummyList[0]
              * (1 + WorshipStuff("waveAdjustmentTIER", this._DummyNumber - 1) / 3))
            this._DummyList[1] = round(this._DummyList[1]
              + 2 * WorshipStuff("waveAdjustmentTIER", this._DummyNumber - 1))
        this._GenINFO[53] = round(this._GenINFO[53]
          - ceil(CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][0]
          * 2inputs("WorshipMobHpMulti", this._DummyList[2], this._DummyList[1])))
        save.DummyText3 = "WorshipMobboSpawn"
        this._GenINFO[24][0] = 2inputs("WorshipMobHpMulti", this._DummyList[2], this._DummyList[1])
        this._GenINFO[24][1] = 1
        this._GenINFO[24][2] = 1
        if save.CurrentMap == 308:
            this._GenINFO[24][3] = (1.5 - pow((this._DummyList[2] - 1) / 3, 0.7)) / 1.2
        else:
            this._GenINFO[24][3] = 1.5 - pow((this._DummyList[2] - 1) / 3, 0.7)
        this._GenINFO[24][4] = this._DummyList[2]
        this._GenINFO[24][5] = this._DummyList[1]
        this._DummyNumber3 = if this._GenINFO[17][0] == 0
            then save.NodeX[floor(this._GenINFO[16][0])]
            else save.NodeLength[floor(this._GenINFO[16][0])]
        CreateMonster(
            str(CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][2]), this._GenINFO[16][0], this._DummyNumber3
        )
        AddStatusToMonster(
            "StatusSkull" + min(this._DummyList[1], 16),
            getLastCreatedActor(), 36000
        )
        if this._DummyList[3] == 1:
            getLastCreatedActor().setFilter([createHueFilter(5
              - WorshipBASEinfos_entry)])
        elif this._DummyList[3] == 2:
            getLastCreatedActor().setFilter([createHueFilter(220
              - WorshipBASEinfos_entry)])
        elif this._DummyList[3] == 3:
            getLastCreatedActor().setFilter([createHueFilter(130
              - WorshipBASEinfos_entry)])
        elif this._DummyList[3] == 4:
            getLastCreatedActor().setFilter([createHueFilter(64
              - WorshipBASEinfos_entry)])
        elif this._DummyList[3] == 5:
            getLastCreatedActor().setFilter([createHueFilter(295
              - WorshipBASEinfos_entry)])
        else:
            getLastCreatedActor().setFilter([createSaturationFilter(0)])
        save.DummyText3 = "nana"
    if "g" in this._TRIGGEREDtext:
        i = 0
        s = getActorsOfType(getActorType(1))
        while i < len(s):
            r = [s[i]]
            i += 1
            if not (null == r[0] or r[0].dead or r[0].recycled):
                o = save.MonsterDefinitionsGET
                if "Monster" == o[r[0].ActorEvents_1._MonsterType].Type:
                    save.MonsterHP[floor(r[0].ActorEvents_1._MonsterID)] = -1
                    runLater(1000, this.actor) with e = r:
                        if e[0].ActorEvents_1._TempMonster != 1:
                            save.MonsterRespawnTime[floor(e[0].ActorEvents_1._MonsterID
                              + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies"))] = 999999
    if "h" in this._TRIGGEREDtext:
        i = 0
        s = getActorsOfType(getActorType(1))
        while i < len(s):
            r = s[i]
            i += 1
            if not (null == r or r.dead or r.recycled):
                if save.MonsterRespawnTime[floor(r.ActorEvents_1._MonsterID + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies"))] > 999:
                    save.MonsterRespawnTime[floor(r.ActorEvents_1._MonsterID
                      + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies"))] = 2
    if "i" in this._TRIGGEREDtext:
        for r in range(30):
            if this._UIinventoryOn8[46][r] == 1:
                removeImage(this._UIinventory8[46][r])
                this._UIinventoryOn8[46][r] = 0
        if this._GenINFO[23][1] >= 1:
            i = 0
            s = getActorsOfType(getActorType(358))
            while i < len(s):
                r = s[i]
                i += 1
                if not (null == r
                    or r.dead
                    or r.recycled
                    or "Wizard" != r.getAnimation()):
                    this._DummyList = this._GenINFO[56][floor(r.ActorEvents_358._PersonalLIST[1])]
                    this._DummyNumber2 = r.getXCenter()
                    this._DummyNumber3 = r.getYCenter()
                    if this._GenINFO[51] >= TowerStats("cost", this._DummyList[0], this._DummyList[5]):
                        attachImageToActor(
                            this._UIinventory8[46][floor(r.ActorEvents_358._PersonalLIST[1])],
                            save.OriginPixelActor[6], floor(this._DummyNumber2
                              + -9), floor(this._DummyNumber3
                              + -87), 2
                        )
                        this._UIinventoryOn8[46][floor(r.ActorEvents_358._PersonalLIST[1])] = 1
```

**Uses:** `2inputs`, `ActionBlock`, `AddStatusToMonster`, `CreateMonster`, `DistanceEqn`, `ProgressStarsign`, `Reg_ach_add_status`, `TowerStats`, `WorshipStuff`, `addImgInst`, `charAt`, `getAnimation`, `getXCenter`, `getYCenter`, `push`, `setFilter`, `set_alpha`  
**Reads:** `CurrentMap`, `CustomLists`, `DummyText3`, `ExpType`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterRespawnTime`, `NodeLength`, `NodeX`, `OptionsListAccount`, `OriginPixelActor`, `PrayersUnlocked`, `QuestComplete`, `QuestStatus`, `SceneEvents_n`  

### _event_

**Tables:** `SSignInfoUI[*][0]`, `SSignInfoUI[*][1]`, `SSignInfoUI[*][2]`, `SSignInfoUI[*][4]`, `StarSigns[*][0]`

```python
SSignInfoUI_entry2 = CustomLists.SSignInfoUI[floor(this._GenINFO[1])][0]
entry_entry = floor(SSignInfoUI_entry2)
if this.wrapper.enabled
    and save.MenuType == 0
    and save.MenuType2 == 24
    and this._UIinventoryOn8[0] == 1:
    this._GenINFO[87] = 0
    if IsXYmouseWithinBounds(0, 116 + 106 * len(this._UIinventory8[47]), 0, 36) == 1:
        this._DummyNumber2 = max(0, min(round(len(this._UIinventory8[47])
          - 1), floor((getMouseX() - 10)
          / 106)))
        if this._GenINFO[77] > this._DummyNumber2:
            this._GenINFO[75] = this._DummyNumber2
    else:
        if this._GenINFO[1] == -1
            or IsXYmouseWithinBounds(this._GenINFO[3][0] - 5, this._GenINFO[3][0] + 175, this._GenINFO[3][1] - 5, this._GenINFO[3][1] + 130) == 0:
            if this._GenINFO[75] == 0:
                this._DummyNumber4 = 34
            elif this._GenINFO[75] == 1 or this._GenINFO[75] == 2:
                this._DummyNumber4 = 30
            for index in range(floor(this._DummyNumber4)):
                if this._GenINFO[75] == 0:
                    this._DummyNumber4 = index
                elif this._GenINFO[75] == 1:
                    this._DummyNumber4 = 34 + index
                elif this._GenINFO[75] == 2:
                    this._DummyNumber4 = 64 + index
                if this._GenINFO[4][floor(this._DummyNumber4)] != 0
                    and IsXYmouseWithinBounds(CustomLists.SSignInfoUI[floor(this._DummyNumber4)][1] - 10, CustomLists.SSignInfoUI[floor(this._DummyNumber4)][1] + 40, CustomLists.SSignInfoUI[floor(this._DummyNumber4)][2] - 10, CustomLists.SSignInfoUI[floor(this._DummyNumber4)][2] + 40) == 1:
                    this._DummyNumber = this._DummyNumber4
                    if this._DummyNumber == this._GenINFO[1]:
                        this._GenINFO[87] = 1
                    else:
                        this._GenINFO[1] = this._DummyNumber
                        this._GenINFO[3][0] = round(min(777, max(16, CustomLists.SSignInfoUI[floor(this._DummyNumber)][1]
                          - 20)))
                        this._GenINFO[3][1] = CustomLists.SSignInfoUI[floor(this._DummyNumber)][2]
                          + 34
                        if this._GenINFO[3][1] < 59:
                            this._GenINFO[3][1] += 165
                        if this._GenINFO[3][1] > 303:
                            this._GenINFO[3][1] += -165
                    this._TRIGGEREDtext = "b"
                    this._customEvent_StarSignStuff()
                    break
                if index == 34 + -4 * floor((this._GenINFO[75] + 99) / 100) - 1:
                    this._GenINFO[1] = -1
                    this._TRIGGEREDtext = "b"
                    this._customEvent_StarSignStuff()
        if not (this._GenINFO[87] != 1
            and IsXYmouseWithinBounds(this._GenINFO[3][0] - 5, this._GenINFO[3][0] + 175, this._GenINFO[3][1] - 5, this._GenINFO[3][1] + 130) != 1
            or this._GenINFO[87] != 1
            and IsXYmouseWithinBounds(this._GenINFO[3][0] - -42, this._GenINFO[3][0] + 138, this._GenINFO[3][1] - -84, this._GenINFO[3][1] + 120) != 1):
            if save.OptionsListAccount[34] == 0:
                if this._GenINFO[4][floor(this._GenINFO[1])] == 3:
                    for i in range(len(this._GenINFO[5])):
                        if this._GenINFO[5][i] == SSignInfoUI_entry2:
                            this._GenINFO[5][i] = "temp"
                            break
                    this._DummyText = ""
                    for i in range(len(this._GenINFO[5])):
                        this._DummyText += this._GenINFO[5][i] + ","
                    save.PersonalValuesMap.StarSign = this._DummyText
                    StarSigns(0)
                elif this._GenINFO[4][floor(this._GenINFO[1])] == 2:
                    if (this._GenINFO[1] != 21 or this._GenINFO[0] != 0)
                        and this._GenINFO[1] != 43
                        and this._GenINFO[1] != 79:
                        if "temp" not in this._GenINFO[5]:
                            this._GenINFO[5][0] = "temp"
                        for i in range(len(this._GenINFO[5])):
                            if "temp" == this._GenINFO[5][i]:
                                this._GenINFO[5][i] = SSignInfoUI_entry2
                                break
                        this._DummyText = ""
                        for i in range(len(this._GenINFO[5])):
                            this._DummyText += this._GenINFO[5][i] + ","
                        save.PersonalValuesMap.StarSign = this._DummyText
                        StarSigns(0)
                elif this._GenINFO[4][floor(this._GenINFO[1])] == 1
                    and this._GenINFO[87] != 1
                    and save.OptionsListAccount[40] >= CustomLists.SSignInfoUI[floor(this._GenINFO[1])][4]:
                    save.OptionsListAccount[40] = round(save.OptionsListAccount[40]
                      - CustomLists.SSignInfoUI[floor(this._GenINFO[1])][4])
                    t = save.StarSignsUnlocked
                    t[str(CustomLists.StarSigns[entry_entry][0])] = 1
                    if "Chronus_Cosmos" == CustomLists.StarSigns[entry_entry][0]
                        or "Hydron_Cosmos" == CustomLists.StarSigns[entry_entry][0]:
                        t = save.PersonalValuesMap
                        t.StarSign = save.PersonalValuesMap.StarSign + "temp,"
                        this._GenINFO[5].push("temp")
                    else:
                        CustomLists
                        SSignInfoUI_entry2
                    this._DummyNumber2 = 0
                    for index2 in range(64):
                        t = save.StarSignsUnlocked
                        if str(CustomLists.StarSigns[floor(CustomLists.SSignInfoUI[index2][0])][0]) in save.StarSignsUnlocked
                            or index2 == 0:
                            this._DummyNumber2 += 1
                    if this._DummyNumber2 > 23:
                        if this._GenINFO[77] == 1:
                            this._GenINFO[76] = -1
                        this._GenINFO[77] = 2
                    if this._DummyNumber2 > 57:
                        if this._GenINFO[77] == 2:
                            this._GenINFO[76] = -1
                        this._GenINFO[77] = 3
                    SaveGamee()
                this._TRIGGEREDtext = "ab"
                this._customEvent_StarSignStuff()
                if this._GenINFO[87] == 1:
                    this._GenINFO[1] = -1
                    this._TRIGGEREDtext = "b"
                    this._customEvent_StarSignStuff()
            else:
                save.PopupType = 143
                save.DummyNumber = 0
                createRecycledActor(
                    getActorType(40),
                    getMouseX(),
                    getMouseY(), 0
                )
```

**Uses:** `IsXYmouseWithinBounds`, `SaveGamee`, `StarSigns`, `_customEvent_StarSignStuff`, `push`  
**Reads:** `CustomLists`, `DummyNumber`, `MenuType`, `MenuType2`, `OptionsListAccount`, `PersonalValuesMap`, `PopupType`, `StarSignsUnlocked`  

### _event_01sec

**Inputs:** `e`

**Tables:** `TrappingInfo`, `TrappingInfo[*][0]`, `TrappingInfo[*][1]`

```python
if this.wrapper.enabled:
    this._GenINFO[39] = 0
    if this._GenINFO[41] > 0:
        this._GenINFO[41] -= 0.1
        if this._GenINFO[41] <= 0:
            this._GenINFO[40] = "Blank"
    e = 0
    s = getActorsOfType(getActorType(1))
    while e < len(s):
        r = s[e]
        e += 1
        if null != r
            and not r.dead
            and not r.recycled
            and r.ActorEvents_1._IsWorshipMob == 1:
            NodeY_entry = save.NodeY[floor(r.ActorEvents_1._MonsterNODE)]
            NodeX_entry = save.NodeX[floor(r.ActorEvents_1._MonsterNODE)]
            NodeLength_entry = save.NodeLength[floor(r.ActorEvents_1._MonsterNODE)]
            if r.getXCenter() > NodeLength_entry - 20
                and this._GenINFO[17][this._GenINFO[16].indexOf(r.ActorEvents_1._MonsterNODE)] == 0
                or r.getXCenter() < 20 + NodeX_entry
                and this._GenINFO[17][this._GenINFO[16].indexOf(r.ActorEvents_1._MonsterNODE)] == 1:
                if this._GenINFO[16].indexOf(r.ActorEvents_1._MonsterNODE) < round(len(this._GenINFO[16]) - 1):
                    this._DummyNumber = r.ActorEvents_1._MonsterNODE
                    r.ActorEvents_1._MonsterNODE = this._GenINFO[16][this._GenINFO[16].indexOf(r.ActorEvents_1._MonsterNODE)
                      + 1]
                elif save.MonsterHP[floor(r.ActorEvents_1._MonsterID)] > 0:
                    r.ActorEvents_1._MonsterNODE = this._GenINFO[16][0]
                    this._GenINFO[23][1] -= 1
                else:
                    save.MonsterHP[floor(r.ActorEvents_1._MonsterID)] = 0
                if this._GenINFO[17][this._GenINFO[16].indexOf(r.ActorEvents_1._MonsterNODE)] == 0:
                    r.setXCenter(NodeX_entry + 10)
                else:
                    r.setXCenter(NodeLength_entry - 10)
                temp = NodeY_entry
                o = save.MonsterDefinitionsGET
                temp -= o[r.ActorEvents_1._MonsterType].HeightOfMonster
                o = save.MonsterDefinitionsGET
                r.setY(temp + (o[r.ActorEvents_1._MonsterType].HeightOfMonster - 50)
                  / 2)
                if r.getX() > NodeX_entry + (NodeLength_entry - NodeX_entry) / 2:
                    r.growTo(-100 * r.ActorEvents_1._SizeMulti
                      / 100, 100 * r.ActorEvents_1._SizeMulti
                      / 100, 0.01, Easing.linear)
                    if save.MonsterAlive[floor(r.ActorEvents_1._MonsterID)] == 1:
                        r.setXVelocity(-1 * r.ActorEvents_1._MoveSPEED)
                else:
                    r.growTo(100 * r.ActorEvents_1._SizeMulti
                      / 100, 100 * r.ActorEvents_1._SizeMulti
                      / 100, 0.01, Easing.linear)
                    if save.MonsterAlive[floor(r.ActorEvents_1._MonsterID)] == 1:
                        r.setXVelocity(r.ActorEvents_1._MoveSPEED)
                temp = save.OtherPlayers
                o = str(save.UserInfo[0])
                if temp[o].ActorEvents_20._TargetEnemy == r:
                    temp = save.PlayerMoveMaps[2]
                    o = save.OtherPlayers
                    o = o[str(save.UserInfo[0])].ActorEvents_20._PlayerID
                    temp[o] = r.ActorEvents_1._MonsterNODE
            temp = NodeY_entry
            o = save.MonsterDefinitionsGET
            temp -= o[r.ActorEvents_1._MonsterType].HeightOfMonster
            o = save.MonsterDefinitionsGET
            if abs(temp + (o[r.ActorEvents_1._MonsterType].HeightOfMonster - 50) / 2 - this.actor.getY()) >= 4:
                temp = NodeY_entry
                o = save.MonsterDefinitionsGET
                temp -= o[r.ActorEvents_1._MonsterType].HeightOfMonster
                o = save.MonsterDefinitionsGET
                r.setY(temp + (o[r.ActorEvents_1._MonsterType].HeightOfMonster - 50)
                  / 2)
    if "Blank" != this._GenINFO[27]:
        this._DummyNumber2 = 0
        for index in range(len(CustomLists.TrappingInfo)):
            if CustomLists.TrappingInfo[index][0] == save.CurrentMap
                and Player("actor")[0].ActorEvents_20._PlayerNode == CustomLists.TrappingInfo[index][1]
                and save.OptionsListAccount[47] > index:
                if getValueForScene(save.SceneEvents_n, "_DefaultExpType") != 7:
                    this._GenINFO[30] = getValueForScene(save.SceneEvents_n, "_DefaultExpType")
                    if this._UIinventoryOn8[18] == 0:
                        attachImageToActor(this._UIinventory8[18], this.actor, 15, -25, 1)
                        if FirebaseStorage.getServerVarLoad("0TwitchLive") == 0:
                            moveImageBy(this._UIinventory8[18], 0, 30, 0.4, Easing.quadOut)
                        else:
                            moveImageBy(this._UIinventory8[18], 0, 68, 0.4, Easing.quadOut)
                        this._UIinventoryOn8[18] = 1
                        this._UIinventory8[18].set_alpha(1)
                setValueForScene(
                    save.SceneEvents_n, "_DefaultExpType", 7
                )
                this._DummyNumber2 = 1
        if this._DummyNumber2 == 0 and this._GenINFO[30] != -1:
            setValueForScene(
                save.SceneEvents_n, "_DefaultExpType", this._GenINFO[30]
            )
            this._GenINFO[30] = -1
            if this._UIinventoryOn8[18] == 1:
                if FirebaseStorage.getServerVarLoad("0TwitchLive") == 0:
                    moveImageBy(this._UIinventory8[18], 0, -30, 0.4, Easing.quadOut)
                else:
                    moveImageBy(this._UIinventory8[18], 0, -68, 0.4, Easing.quadOut)
                runLater(400, this.actor):
                    if this._UIinventoryOn8[18] == 1:
                        removeImage(this._UIinventory8[18])
                        this._UIinventoryOn8[18] = 0
    if this._GenINFO[8] != -5
        and this._GenINFO[8] != -1
        and len(this._GenINFO[54]) != 0:
        for r in range(len(this._GenINFO[54])):
            this._GenINFO[54][r][3] -= 0.1
            if this._GenINFO[54][r][3] <= 0:
                this._GenINFO[54][r][1] -= 1
                this._GenINFO[54][r][3] = this._GenINFO[54][r][2]
                this._TRIGGEREDtext = "f" + this._GenINFO[54][r][0]
                this._customEvent_WorshipStuff()
        this._DummyNumber2 = 0
        for r in range(len(this._GenINFO[54])):
            if this._GenINFO[54][floor(this._DummyNumber2)][1] <= 0:
                this._GenINFO[54].splice(floor(this._DummyNumber2), 1)
                this._DummyNumber2 -= 1
            this._DummyNumber2 = round(this._DummyNumber2 + 1)
    s = len(this._GenINFO[56])
    for r in range(s):
        if this._GenINFO[56][r][4] > 0:
            this._GenINFO[56][r][4] -= 0.1
            if this._GenINFO[56][r][4] <= 0:
                this._GenINFO[56][r][7].setCurrentFrame(floor(1
                  + 15 * this._GenINFO[56][r][0]))
    if this._GenINFO[8] != -1:
        e = 0
        s = getActorsOfType(getActorType(358))
        while e < len(s):
            r = s[e]
            e += 1
            if not (null == r or r.dead or r.recycled):
                if "Tower" == r.getAnimation():
                    r.setZIndex(
                        save.MapMonstersList[floor(save.MapMonstersList[round(len(save.MapMonstersList)
                          - 1)])].getZIndex() - 1
                    )
                if "Wizard" == r.getAnimation():
                    r.setZIndex(
                        r.ActorEvents_358._PersonalLIST[7].getZIndex() + 1
                    )
    if this._GenINFO[8] != -1:
        if this._GenINFO[63] == 0 and this._GenINFO[13] > 999:
            this._GenINFO[63] = 1
            setFilterForImage(
                this._UIinventory8[43][2],
                createBrightnessFilter(-40)
            )
        elif this._GenINFO[63] == 1 and this._GenINFO[13] < 999:
            this._GenINFO[63] = 0
            clearFiltersForImage(this._UIinventory8[43][2])
```

**Uses:** `Player`, `_customEvent_WorshipStuff`, `getAnimation`, `getX`, `getXCenter`, `getY`, `getZIndex`, `growTo`, `indexOf`, `setCurrentFrame`, `setXCenter`, `setXVelocity`, `setY`, `setZIndex`, `set_alpha`, `splice`  
**Reads:** `CurrentMap`, `CustomLists`, `MapMonstersList`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `NodeLength`, `NodeX`, `NodeY`, `OptionsListAccount`, `OtherPlayers`, `PlayerMoveMaps`, `SceneEvents_n`, `UserInfo`  

### _event_10

**Tables:** `PrayerInfo[*][5]`, `RANDOlist[8][*]`, `TrappingInfo`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 41:
        if IsXYmouseWithinBounds(this._GenINFO[79] + 2 - getScreenX(), this._GenINFO[79] + 198 - getScreenX(), this._GenINFO[80] + 45 - getScreenY(), this._GenINFO[80] + 160 - getScreenY()) == 1:
            this._DummyNumber = round(
                floor(
                    (
                        getMouseX()
                        - (this._GenINFO[79] + 2 - getScreenX())
                    ) / 41
                ) + 5
                * floor(
                    (
                        getMouseY()
                        - (this._GenINFO[80] + 45 - getScreenY())
                    ) / 41
                )
            )
            if this._DummyNumber < min(len(CustomLists.TrappingInfo), save.OptionsListAccount[47]):
                this._DummyNumber = max(
                    0,
                    min(
                        min(
                            len(CustomLists.TrappingInfo),
                            save.OptionsListAccount[47]
                        ) - 1, this._DummyNumber
                    )
                )
                this._GenINFO[78] = this._DummyNumber
                this._GenINFO[27] = "Critter" + round(this._GenINFO[78] + 1)
                this._UIinventory8[14] = addImgInst(this._GenINFO[27] + "_x1.png")
                this._UIinventory8[17] = addImgInst(this._GenINFO[27] + "_x1.png")
        elif IsXYmouseWithinBounds(this._GenINFO[79] + -8 - getScreenX(), this._GenINFO[79] + 211 - getScreenX(), this._GenINFO[80] + -58 - getScreenY(), this._GenINFO[80] + -3 - getScreenY()) == 1:
            if getMouseX() < this._GenINFO[79] + 34 - getScreenX():
                this._GenINFO[83] = max(0, this._GenINFO[83] - 1)
            elif getMouseX() > this._GenINFO[79] + 164 - getScreenX():
                this._GenINFO[83] = min(this._GenINFO[83]
                  + 1, len(save.GetPlayersUsernames)
                  - 1)
        elif IsXYmouseWithinBounds(this._GenINFO[79] + 29 - getScreenX(), this._GenINFO[79] + 159 - getScreenX(), this._GenINFO[80] + -5 - getScreenY(), this._GenINFO[80] + 40 - getScreenY()) == 1:
            if this._GenINFO[78] != -1:
                save.MenuType2 = 25
        elif IsXYmouseWithinBounds(this._GenINFO[79] + 214 - getScreenX(), this._GenINFO[79] + 349 - getScreenX(), this._GenINFO[80] + -5 - getScreenY(), this._GenINFO[80] + 40 - getScreenY()) == 1:
            save.MenuType2 = 32
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[52] = 0
        elif IsXYmouseWithinBounds(this._GenINFO[79] + 366 - getScreenX(), this._GenINFO[79] + 499 - getScreenX(), this._GenINFO[80] + -5 - getScreenY(), this._GenINFO[80] + 40 - getScreenY()) == 1:
            save.MenuType2 = 32
            runLater(20, this.actor):
                save.PixelHelperActor[8].ActorEvents_481._GenINFO[52] = 1
        elif IsXYmouseWithinBounds(this._GenINFO[79] + -20 - getScreenX(), this._GenINFO[79] + 370 - getScreenX(), this._GenINFO[80] + -15 - getScreenY(), this._GenINFO[80] + 185 - getScreenY()) != 1:
            save.MenuType = 0
            save.MenuType2 = 0
    else:
        if save.MenuType == 0
            and save.MenuType2 == 27
            and this._UIinventoryOn8[34] == 1:
            if IsXYmouseWithinBounds(617, 667, 0, 40) == 1:
                runLater(40, this.actor):
                    save.MenuType = 0
                    save.MenuType2 = 0
            elif IsXYmouseWithinBounds(636, 727, 425, 463) == 1:
                if this._GenINFO[43] != -1
                    and save.PrayersUnlocked[floor(this._GenINFO[43])] >= 1
                    and save.PrayersUnlocked[floor(this._GenINFO[43])] < WorkbenchStuff("PrayerMaxLv", this._GenINFO[43], 0):
                    e = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED
                    this._DummyNumber2 = e[("Soul"
                      + CustomLists.PrayerInfo[floor(this._GenINFO[43])][5])]
                    this._DummyNumber3 = WorshipStuff("PrayerCost", this._GenINFO[43])
                    if this._DummyNumber2 >= this._DummyNumber3:
                        removeitems(
                            "Soul"
                            + CustomLists.PrayerInfo[floor(this._GenINFO[43])][5], this._DummyNumber3, "InventoryStorage"
                        )
                        save.PrayersUnlocked[floor(this._GenINFO[43])] = round(1
                          + save.PrayersUnlocked[floor(this._GenINFO[43])])
                        this._TRIGGEREDtext = "z"
                        this._customEvent_RefineryStuff()
                        this._TRIGGEREDtext = "abcd"
                        this._customEvent_PrayerStuff()
            else:
                e = 0
                while e < 25:
                    t = e++
                    if DistanceEqn(getMouseX(), getMouseY(), round(CustomLists.RANDOlist[8][2 * t]) + 39, round(CustomLists.RANDOlist[8][1 + 2 * t]) + 39) < 38:
                        if this._GenINFO[43] == t:
                            if save.PrayersUnlocked[floor(this._GenINFO[43])] >= 1:
                                t = floor(this._GenINFO[49])
                                for index in range(t):
                                    if this._GenINFO[43] in save.PrayersActive:
                                        if this._GenINFO[43] == 9:
                                            for index2 in range(7):
                                                if "Blank" != save.Printer[5 + 2 * index2 + 14 * save.GetPlayersUsernames.indexOf(save.UserInfo[0])]:
                                                    break
                                                if index2 == 6:
                                                    save.PrayersActive[save.PrayersActive.indexOf(this._GenINFO[43])] = -1
                                        else:
                                            save.PrayersActive[save.PrayersActive.indexOf(this._GenINFO[43])] = -1
                                        break
                                    if save.PrayersActive[index] == -1:
                                        save.PrayersActive[index] = this._GenINFO[43]
                                        break
                            e = cache.DNSM
                            if cache.DNSM.PrayNonEq is set:
                                deletee.PrayNonEq
                            this._GenINFO[43] = -1
                        else:
                            this._GenINFO[43] = t
                        break
                this._TRIGGEREDtext = "d"
                this._customEvent_PrayerStuff()
        if this._UIinventoryOn8[39][0] == 1
            and IsXYmouseWithinBounds(580, 767, 360, 414) == 1:
            this._DummyNumber = 999
            this._DummyNumber2 = -1
            for index3 in range(12): # walks save.PrayersActive[0..11]
                if DistanceEqn(round(594 + 14 * floor(index3 / 6) + 29 * (index3 - 6 * floor(index3 / 6))), round(376 + 23 * floor(index3 / 6)), getMouseX(), getMouseY()) < this._DummyNumber
                    and save.PrayersActive[index3] != -1:
                    this._DummyNumber = DistanceEqn(
                        round(594 + 14 * floor(index3 / 6)
                          + 29 * (index3 - 6 * floor(index3 / 6))), round(376
                          + 23 * floor(index3 / 6)),
                        getMouseX(),
                        getMouseY()
                    )
                    this._DummyNumber2 = index3
            if this._DummyNumber2 != -1
                and save.PrayersActive[floor(this._DummyNumber2)] != -1:
                this._GenINFO[50] = if this._DummyNumber2 == this._GenINFO[50] then -1 else this._DummyNumber2
```

**Uses:** `DistanceEqn`, `IsXYmouseWithinBounds`, `WorkbenchStuff`, `WorshipStuff`, `_customEvent_PrayerStuff`, `_customEvent_RefineryStuff`, `addImgInst`, `indexOf`, `removeitems`  
**Reads:** `CustomLists`, `DNSM`, `GetPlayersUsernames`, `MenuType`, `MenuType2`, `OptionsListAccount`, `PixelHelperActor`, `PrayersActive`, `PrayersUnlocked`, `Printer`, `UserInfo`  

### _event_11

**Inputs:** `graphics`, `t`, `i`

**Tables:** `PrayerInfo[*]`, `PrayerInfo[*][0]`, `PrayerInfo[*][1]`, `PrayerInfo[*][2]`, `PrayerInfo[*][3]`, `PrayerInfo[*][4]`, `PrayerInfo[*][5]`, `PrayerInfo[*][7]`, `PrayerInfo[*][8]`, `RANDOlist[10][*]`, `RANDOlist[9][*]`

```python
PrayersUnlocked_entry = save.PrayersUnlocked[floor(this._GenINFO[43])]
PrayersActive_entry = floor(save.PrayersActive[floor(this._GenINFO[50])])
if this.wrapper.enabled:
    if save.MenuType2 == 41:
        this._DummyNumber = this._GenINFO[79] + -8 - getScreenX()
        this._DummyNumber2 = this._GenINFO[80] + -58 - getScreenY()
        graphics.setFont(getFont(560))
        graphics.drawString(">", round(this._DummyNumber), round(this._DummyNumber2))
        graphics.setFont(getFont(360))
        this._DummyText = "<"
        if this._GenINFO[83] == 0:
            this._DummyText = "{"
        graphics.drawString(this._DummyText, round(this._DummyNumber
          + 13), round(this._DummyNumber2
          + 27))
        this._DummyText = ">"
        if this._GenINFO[83] == len(save.GetPlayersUsernames) - 1:
            this._DummyText = "}"
        graphics.drawString(this._DummyText, round(this._DummyNumber
          + 184), round(this._DummyNumber2
          + 27))
        graphics.setFont(getFont(472))
        this._DummyText2 = str(save.GetPlayersUsernames[floor(this._GenINFO[83])])
        graphics.drawString(
            this._DummyText2,
            round(this._DummyNumber - graphics.font.getTextWidth(this._DummyText2)
              / Engine.SCALE / 2 + 110), round(this._DummyNumber2
              + 30)
        )
        graphics.setFont(getFont(560))
        this._DummyText = if this._GenINFO[78] != -1 then "L" else "N"
        graphics.drawString(
            this._DummyText, this._GenINFO[79] + 29
            - getScreenX(), this._GenINFO[80]
            - getScreenY()
        )
        graphics.drawString(
            "M", this._GenINFO[79] + 214
            - getScreenX(), this._GenINFO[80]
            - getScreenY()
        )
        graphics.drawString(
            "Z", this._GenINFO[79] + 366
            - getScreenX(), this._GenINFO[80]
            - getScreenY()
        )
        if this._GenINFO[78] != -1:
            graphics.drawString(
                "O",
                round(this._GenINFO[79] - 1
                  + 41 * 2inputs("Xspace", this._GenINFO[78], 5)
                  - getScreenX()),
                round(this._GenINFO[80] - -41
                  + 41 * 2inputs("Yspace", this._GenINFO[78], 5)
                  - getScreenY())
            )
    else:
        if save.MenuType == 1 and save.MenuType2 == 0 and this._GenINFO[42] == 1:
            graphics.setFont(getFont(74))
            graphics.drawString(
                "$QUICK-DROP_IS_ON._SHIFT_KEY_TO_TURN_OFF",
                round(789 - graphics.font.getTextWidth("$QUICK-DROP_IS_ON._SHIFT_KEY_TO_TURN_OFF")
                  / Engine.SCALE / 2), 58
            )
            if not isShiftDown():
                this._GenINFO[42] = 0
        elif not (save.MenuType == 1 and this._GenINFO[42] != 1):
            this._GenINFO[42] = 0
        if save.MenuType == 0
            and save.MenuType2 == 27
            and this._UIinventoryOn8[34] == 1:
            if this._GenINFO[43] == -1:
                graphics.setFont(getFont(472))
                for index in range(3):
                    if this._GenINFO[47] == 0:
                        if index == 0:
                            this._DummyText = "You_need_to_create_a_Wizard_before_you_can_use_Prayers!"
                            this._DummyNumber3 = 386
                        elif index == 1:
                            this._DummyText = "Once_you_have_1_Wizard,_all_your_characters_can_use_Prayers!temp"
                            this._DummyNumber3 = 410
                        else:
                            this._DummyText = "Wizards_are_a_subclass_of_the_Mage_class_by_the_way."
                            this._DummyNumber3 = 448
                    elif index == 0:
                        this._DummyText = "Your_best_Wizard_("
                          + this._GenINFO[48] + ")_is_Lv._"
                          + this._GenINFO[47]
                        this._DummyNumber3 = 386
                    elif index == 1:
                        this._DummyNumber2 = 0
                        for index2 in range(len(save.PrayersActive)):
                            if save.PrayersActive[index2] >= 0:
                                this._DummyNumber2 += 1
                        this._DummyText = "You_can_have_"
                          + this._GenINFO[49] + "_active_prayers;temp"
                          + this._DummyNumber2 + "/"
                          + this._GenINFO[49]
                        this._DummyNumber3 = 410
                    else:
                        this._DummyText = "Reach_Lv_"
                          + CustomLists.RANDOlist[9][floor(max(0, min(this._GenINFO[49]
                          - save.GemItemsPurchased[114], 11)))]
                          + "_on_a_Wizard_to_activate_more"
                        this._DummyNumber3 = 448
                    graphics.drawString(
                        this._DummyText,
                        round(464 - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2), this._DummyNumber3
                    )
            else:
                this._DummyList = CustomLists.PrayerInfo[floor(this._GenINFO[43])]
                if PrayersUnlocked_entry == 0:
                    graphics.setFont(getFont(336))
                    this._DummyText = ""
                    for index3 in range(len(str(this._DummyList[0]))):
                        if "temp" == str(this._DummyList[0]).charAt(index3):
                            this._DummyText += "temp"
                        else:
                            this._DummyText += "?"
                    graphics.drawString(this._DummyText, 239, 386)
                    graphics.setFont(getFont(472))
                    this._DummyText = "Reach_Wave_"
                      + this._DummyList[7] + "_at_the_"
                      + CustomLists.RANDOlist[10][floor(this._DummyList[8])]
                      + "_Worship_Totem"
                    if "Reach_Wave_999_at_the_Goblin_Gorefest_Worship_Totem" == this._DummyText:
                        this._DummyText = "This_Prayer_is_not_unlockable_yet."
                        graphics.drawString(this._DummyText, 275, 432)
                    else:
                        graphics.drawString(this._DummyText, 275, 422)
                        this._DummyText = "to_find_this_Prayer!"
                        graphics.drawString(this._DummyText, 275, 442)
                else:
                    graphics.setFont(getFont(336))
                    this._DummyText = str(this._DummyList[0])
                    graphics.drawString(this._DummyText, 239, 386)
                    graphics.setFont(getFont(472))
                    this._DummyText = "(Lv."
                      + PrayersUnlocked_entry
                      + "/" + WorkbenchStuff("PrayerMaxLv", this._GenINFO[43], 0)
                      + ")"
                    graphics.drawString(
                        this._DummyText, 245
                        + getFont(336).getTextWidth(str(this._DummyList[0]))
                          / Engine.SCALE, 393
                    )
                    graphics.drawString("{", 223, 419)
                    this._DummyText = "temp"
                      + StringTools.replace(str(this._DummyList[1]), "{", str(round(this._DummyList[3]
                      * max(1, 1 + (PrayersUnlocked_entry - 1) / 10))))
                    graphics.drawString(this._DummyText, 275, 422)
                    graphics.drawString("}", 223, 442)
                    this._DummyText = "temp"
                      + StringTools.replace(str(this._DummyList[2]), "{", str(round(this._DummyList[4]
                      * max(1, 1 + (PrayersUnlocked_entry - 1) / 10))))
                    graphics.drawString(this._DummyText, 275, 442)
                    t = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED
                    this._DummyNumber2 = t[("Soul"
                      + CustomLists.PrayerInfo[floor(this._GenINFO[43])][5])]
                    this._DummyNumber3 = WorshipStuff("PrayerCost", this._GenINFO[43])
                    graphics.setFont(getFont(474))
                    if PrayersUnlocked_entry < WorkbenchStuff("PrayerMaxLv", this._GenINFO[43], 0):
                        if this._DummyNumber2 < this._DummyNumber3:
                            graphics.drawString("j", 641, 428)
                            graphics.setFont(getFont(473))
                        else:
                            graphics.drawString("k", 641, 428)
                            graphics.setFont(getFont(472))
                        this._DummyText = NotateNumber(this._DummyNumber2, "Big")
                          + ("/" + NotateNumber(this._DummyNumber3, "Big"))
                    else:
                        graphics.drawString("Z", 641, 428)
                        graphics.setFont(getFont(324))
                        this._DummyText = "MAXED_OUT"
                    graphics.drawString(
                        this._DummyText,
                        round(
                            712
                            - (
                                37
                                + getFont(472).getTextWidth(this._DummyText)
                                  / Engine.SCALE
                            ) / 2
                        ), 400
                    )
        if this._UIinventoryOn8[39][0] == 1 and this._GenINFO[50] != -1:
            graphics.setFont(getFont(474))
            graphics.drawString("l", 337, 434)
            graphics.drawString("y", round(581
              + 14 * floor(this._GenINFO[50] / 6)
              + 29 * (this._GenINFO[50] - 6 * floor(this._GenINFO[50] / 6))), round(363
              + 23 * floor(this._GenINFO[50] / 6)))
            this._DummyList = CustomLists.PrayerInfo[PrayersActive_entry]
            graphics.setFont(getFont(472))
            this._DummyText = str(this._DummyList[0])
            graphics.drawString(this._DummyText, 352, 435)
            graphics.setFont(getFont(109))
            this._DummyText = "temp" + StringTools.replace(str(this._DummyList[1]), "{", str(round(this._DummyList[3]
              * max(1, 1 + (save.PrayersUnlocked[PrayersActive_entry] - 1) / 10))))
            graphics.drawString(this._DummyText, 351, 450)
            this._DummyText = "temp" + StringTools.replace(str(this._DummyList[2]), "{", str(round(this._DummyList[4]
              * max(1, 1 + (save.PrayersUnlocked[PrayersActive_entry] - 1) / 10))))
            graphics.drawString(this._DummyText, 351, 463)
```

**Uses:** `2inputs`, `NotateNumber`, `WorkbenchStuff`, `WorshipStuff`, `charAt`, `drawString`, `getTextWidth`, `setFont`  
**Reads:** `CustomLists`, `GemItemsPurchased`, `GetPlayersUsernames`, `MenuType`, `MenuType2`, `PixelHelperActor`, `PrayersActive`, `PrayersUnlocked`  

### _event_1sec

**Inputs:** `e`

**Tables:** `RefineryInfo`, `RefineryInfo[*][*]`, `WorshipBASEinfos[*][0]`, `WorshipInfo[*]`, `WorshipInfo[*][*]`

```python
if this.wrapper.enabled:
    if this._GenINFO[8] != -1 and this._GenINFO[8] != -5:
        this._GenINFO[13] = round(this._GenINFO[13] - 1)
        this._GenINFO[85] = min(14400, this._GenINFO[85] + 1)
        if this._GenINFO[13] < 0:
            this._GenINFO[89] = 0
            this._GenINFO[8] = round(this._GenINFO[8] + 1)
            this._GenINFO[55] = max(this._GenINFO[8], this._GenINFO[55])
            this._GenINFO[13] = WorshipStuff("NextWaveCountdown", this._GenINFO[8])
            this._TRIGGEREDtext = "c" + this._GenINFO[8]
            this._customEvent_WorshipStuff()
            this._DummyList = FirebaseStorage.deepCopyList(CustomLists.WorshipInfo[floor(WorshipStuff("TrialType", save.CurrentMap))][floor(min(max(0, round(WorshipStuff("waveAdjustment", this._GenINFO[8] - 1))), round(len(CustomLists.WorshipInfo[floor(WorshipStuff("TrialType", save.CurrentMap))]) - 1)))])
            if WorshipStuff("waveAdjustmentTIER", this._GenINFO[8] - 1) > 0:
                this._DummyList[0] = ceil(this._DummyList[0]
                  * (1 + WorshipStuff("waveAdjustmentTIER", this._DummyNumber - 1) / 3))
                this._DummyList[1] = round(this._DummyList[1]
                  + 2 * WorshipStuff("waveAdjustmentTIER", this._DummyNumber - 1))
            this._GenINFO[53] = round(this._GenINFO[53]
              + round(this._DummyList[0]
              * ceil(CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][0]
              * 2inputs("WorshipMobHpMulti", this._DummyList[2], this._DummyList[1]))))
            this._DummyList2 = []
            this._DummyList2.push(this._GenINFO[8])
            this._DummyList2.push(this._DummyList[0])
            this._DummyList2.push((7 + 1.3 * floor(this._DummyList[0] / 5))
              * (1 / max(this._DummyList[0], 1)))
            this._DummyList2.push(0)
            this._GenINFO[54].push(this._DummyList2)
        this._TRIGGEREDtext = "i"
        this._customEvent_WorshipStuff()
        if this._GenINFO[8] > 3:
            this._TRIGGEREDtext = "z"
            this._customEvent_WorshipStuff()
    e = 0
    this._DummyRepeatIndex = 0
    while e < round(1 + floor(save.Refinery[0][0] / 3)):
        this._DummyNumber = e++
        if save.Refinery[0][floor(this._DummyNumber + 1)] > Refinery("CycleInitialTime", this._DummyNumber):
            save.PixelHelperActor[8].ActorEvents_481._TRIGGEREDtext = "d"
            save.PixelHelperActor[8].shout("_customEvent_anotherThing")
            this._DummyNumber4 = floor(
                save.Refinery[0][floor(this._DummyNumber + 1)]
                / Refinery("CycleInitialTime", this._DummyNumber)
            )
            save.Refinery[0][floor(this._DummyNumber
              + 1)] = max(save.Refinery[0][floor(this._DummyNumber + 1)]
              - Refinery("CycleInitialTime", this._DummyNumber)
              * this._DummyNumber4, 0)
            i = 0
            while i < 3:
                this._DummyNumber2 = i++
                if save.Refinery[floor(3 + (3 * this._DummyNumber + this._DummyNumber2))][3] == 1:
                    this._DummyList = []
                    this._DummyList.push(0)
                    this._DummyList.push(0)
                    for r in range(6):
                        if "Blank" != CustomLists.RefineryInfo[floor(this._DummyNumber2 + 3 * this._DummyNumber)][r]:
                            if "Refinery" in str(CustomLists.RefineryInfo[floor(this._DummyNumber2 + 3 * this._DummyNumber)][r]):
                                save.DummyText2 = "SaltySpitoon_"
                                  + round(3 * this._DummyNumber + this._DummyNumber2)
                            this._DummyList[1] = floor(save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED[str(CustomLists.RefineryInfo[floor(this._DummyNumber2
                              + 3 * this._DummyNumber)][r])]
                              / max(0, Refinery("CostsMulti", save.Refinery[floor(3 + (this._DummyNumber2 + 3 * this._DummyNumber))][1])
                              * CustomLists.RefineryInfo[floor(this._DummyNumber2
                              + 3 * this._DummyNumber)][r
                              + 6]))
                            save.DummyText2 = "no"
                            if this._DummyList[1] < this._DummyList[0] or r == 0:
                                this._DummyList[0] = this._DummyList[1]
                    this._DummyList[0] = min(this._DummyList[0], round((Refinery("PowerCAP", save.Refinery[floor(3 + (3 * this._DummyNumber + this._DummyNumber2))][1])
                      - save.Refinery[floor(3 + (3 * this._DummyNumber + this._DummyNumber2))][0])
                      / max(Refinery("PowerPerCycle", save.Refinery[floor(3 + (3 * this._DummyNumber + this._DummyNumber2))][1]), 1)))
                    if this._DummyList[0] > 0:
                        for index in range(6):
                            if "Blank" != CustomLists.RefineryInfo[floor(this._DummyNumber2 + 3 * this._DummyNumber)][index]:
                                if "Refinery" in str(CustomLists.RefineryInfo[floor(this._DummyNumber2 + 3 * this._DummyNumber)][index]):
                                    save.DummyText2 = "SaltySpitoon_"
                                      + round(3 * this._DummyNumber
                                      + this._DummyNumber2)
                                removeitems(
                                    str(CustomLists.RefineryInfo[floor(this._DummyNumber2
                                      + 3 * this._DummyNumber)][index]), min(this._DummyList[0], this._DummyNumber4)
                                    * Refinery(
                                        "CostsMulti",
                                        save.Refinery[floor(3
                                          + (this._DummyNumber2
                                          + 3 * this._DummyNumber))][1]
                                    )
                                    * CustomLists.RefineryInfo[floor(this._DummyNumber2
                                      + 3 * this._DummyNumber)][index
                                      + 6], "Storage"
                                )
                                save.DummyText2 = "no"
                            if index == 0:
                                save.Refinery[floor(3
                                  + (3 * this._DummyNumber
                                  + this._DummyNumber2))][0] += min(this._DummyList[0], this._DummyNumber4)
                                    * Refinery(
                                        "PowerPerCycle",
                                        save.Refinery[floor(3
                                          + (3 * this._DummyNumber
                                          + this._DummyNumber2))][1]
                                    )
                                save.Refinery[floor(3
                                  + (3 * this._DummyNumber
                                  + this._DummyNumber2))][0] = min(save.Refinery[floor(3
                                  + (3 * this._DummyNumber
                                  + this._DummyNumber2))][0], Refinery("PowerCAP", save.Refinery[floor(3
                                  + (3 * this._DummyNumber + this._DummyNumber2))][1]))
                                this._TRIGGEREDtext = "e"
                                this._customEvent_PrayerStuff()
                            elif index == 5:
                                this._TRIGGEREDtext = "z"
                                this._customEvent_RefineryStuff()
    if this._DummyRepeatIndex == 1:
        this._TRIGGEREDtext = "z"
        this._customEvent_RefineryStuff()
    this._TRIGGEREDtext = "f"
    this._customEvent_RefineryStuff()
```

**Uses:** `2inputs`, `Refinery`, `WorshipStuff`, `_customEvent_PrayerStuff`, `_customEvent_RefineryStuff`, `_customEvent_WorshipStuff`, `push`, `removeitems`, `shout`  
**Reads:** `CurrentMap`, `CustomLists`, `DummyText2`, `PixelHelperActor`, `Refinery`  

### _event_2

**Inputs:** `graphics`, `t`, `i`

**Tables:** `SSignInfoUI[*][0]`, `SSignInfoUI[*][4]`, `StarSigns[*]`, `StarSigns[*][0]`, `StarSigns[*][1]`, `StarSigns[*][2]`, `StarSigns[*][3]`

```python
SSignInfoUI_entry = CustomLists.SSignInfoUI[floor(this._GenINFO[1])][0]
if this.wrapper.enabled
    and save.MenuType == 0
    and save.MenuType2 == 24
    and this._UIinventoryOn8[0] == 1:
    if this._GenINFO[75] == 0:
        this._DummyNumber = 24
        this._DummyNumber2 = 0
        for index in range(34):
            if str(CustomLists.StarSigns[floor(CustomLists.SSignInfoUI[index][0])][0]) in save.StarSignsUnlocked
                or index == 0:
                this._DummyNumber2 += 1
        if this._DummyNumber2 < this._DummyNumber:
            graphics.setFont(getFont(75))
            graphics.drawString(
                "Unlock_" + (this._DummyNumber - this._DummyNumber2)
                + "_more", round(919 - graphics.font.getTextWidth("Unlock_"
                  + (this._DummyNumber - this._DummyNumber2)
                  + "_more") / Engine.SCALE), 51
            )
            graphics.drawString(
                "star_signs",
                round(919 - graphics.font.getTextWidth("star_signs") / Engine.SCALE), 65
            )
            graphics.setFont(getFont(496))
            graphics.drawString("4", 923, 52)
    elif this._GenINFO[75] == 1:
        this._DummyNumber = 58
        this._DummyNumber2 = 0
        for index2 in range(64):
            if str(CustomLists.StarSigns[floor(CustomLists.SSignInfoUI[index2][0])][0]) in save.StarSignsUnlocked
                or index2 == 0:
                this._DummyNumber2 += 1
        if this._DummyNumber2 < this._DummyNumber:
            graphics.setFont(getFont(75))
            graphics.drawString(
                "Unlock_" + (this._DummyNumber - this._DummyNumber2)
                + "_more", round(919 - graphics.font.getTextWidth("Unlock_"
                  + (this._DummyNumber - this._DummyNumber2)
                  + "_more") / Engine.SCALE), 51
            )
            graphics.drawString(
                "star_signs",
                round(919 - graphics.font.getTextWidth("star_signs") / Engine.SCALE), 65
            )
            graphics.setFont(getFont(496))
            graphics.drawString("`", 923, 52)
    graphics.setFont(getFont(484))
    graphics.drawString("9", 21, 46)
    this._DummyNumber = 0
    if save.StarSignProg[0][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[1][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[2][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[3][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[4][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[5][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[6][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[7][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[8][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[9][1] == 1:
        this._DummyNumber += 1
    graphics.setFont(getFont(75))
    this._DummyText = this._DummyNumber + "/10"
    graphics.drawString(this._DummyText, 73, 58)
    this._DummyNumber = 0
    if save.StarSignProg[12][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[13][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[14][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[15][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[16][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[17][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[18][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[19][1] == 1:
        this._DummyNumber += 1
    graphics.setFont(getFont(75))
    this._DummyText = this._DummyNumber + "/8"
    graphics.drawString(this._DummyText, 170, 58)
    this._DummyNumber = 0
    if save.StarSignProg[23][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[24][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[25][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[26][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[27][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[28][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[29][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[30][1] == 1:
        this._DummyNumber += 1
    graphics.setFont(getFont(75))
    this._DummyText = this._DummyNumber + "/8"
    graphics.drawString(this._DummyText, 267, 58)
    this._DummyNumber = 0
    if save.StarSignProg[34][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[35][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[36][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[37][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[38][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[39][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[40][1] == 1:
        this._DummyNumber += 1
    graphics.setFont(getFont(75))
    this._DummyText = this._DummyNumber + "/7"
    graphics.drawString(this._DummyText, 364, 58)
    this._DummyNumber = 0
    if save.StarSignProg[44][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[45][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[46][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[47][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[48][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[49][1] == 1:
        this._DummyNumber += 1
    if save.StarSignProg[50][1] == 1:
        this._DummyNumber += 1
    graphics.setFont(getFont(75))
    this._DummyText = this._DummyNumber + "/7"
    graphics.drawString(this._DummyText, 463, 58)
    this._DummyNumber = 0
    for i in range(9): # walks save.StarSignProg[54..62]
        if save.StarSignProg[i + 54][1] == 1:
            this._DummyNumber += 1
    graphics.setFont(getFont(75))
    this._DummyText = this._DummyNumber + "/9"
    graphics.drawString(this._DummyText, 558, 58)
    if this._GenINFO[1] != -1:
        this._DummyList = CustomLists.StarSigns[floor(SSignInfoUI_entry)]
        this._DummyText = str(this._DummyList[0])
        graphics.setFont(getFont(75))
        graphics.drawString(
            this._DummyText,
            round(this._GenINFO[3][0] + (84
              - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2)), round(this._GenINFO[3][1]
              + 13)
        )
        this._DummyNumber = round(this._GenINFO[3][0]
          + (84 - graphics.font.getTextWidth(this._DummyText) / Engine.SCALE / 2))
        this._DummyText = "="
        graphics.drawString(this._DummyText, round(this._GenINFO[3][0]
          + 6), round(this._GenINFO[3][1]
          + 13))
        this._DummyText = "="
        graphics.drawString(this._DummyText, round(this._GenINFO[3][0]
          + 160), round(this._GenINFO[3][1]
          + 13))
        for index3 in range(4):
            this._DummyText = "+"
            this._DummyRepeatIndex = index3
            if round(this._GenINFO[3][0] + (10 + 14 * (index3 + 1))) >= this._DummyNumber:
                break
            graphics.drawString(this._DummyText, round(this._GenINFO[3][0]
              + (10 + 14 * this._DummyRepeatIndex)), round(this._GenINFO[3][1]
              + 13))
            graphics.drawString(this._DummyText, round(this._GenINFO[3][0]
              + (-14 * this._DummyRepeatIndex + 134 + 10)), round(this._GenINFO[3][1]
              + 13))
        this._DummyText = StringTools.replace(str(this._DummyList[1]), "+", "{")
        graphics.drawString(
            this._DummyText,
            round(this._GenINFO[3][0] + (83
              - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2)), round(this._GenINFO[3][1]
              + 34)
        )
        this._DummyText = StringTools.replace(str(this._DummyList[2]), "+", "{")
        graphics.drawString(
            this._DummyText,
            round(this._GenINFO[3][0] + (83
              - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2)), round(this._GenINFO[3][1]
              + 49)
        )
        this._DummyText = StringTools.replace(str(this._DummyList[3]), "+", "{")
        graphics.drawString(
            this._DummyText,
            round(this._GenINFO[3][0] + (83
              - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2)), round(this._GenINFO[3][1]
              + 64)
        )
        if this._GenINFO[4][floor(this._GenINFO[1])] == 3:
            this._DummyText = "u"
        elif this._GenINFO[4][floor(this._GenINFO[1])] == 2:
            this._DummyText = if this._GenINFO[75] == 0 then "t" else if this._GenINFO[75] == 1 then "A" else "F"
            if SSignInfoUI_entry == 33
                or SSignInfoUI_entry == 43
                or SSignInfoUI_entry == 79:
                this._DummyText = ""
        else:
            this._DummyText = if this._GenINFO[75] == 0 then "s" else if this._GenINFO[75] == 1 then "B" else "G"
        graphics.setFont(getFont(318))
        graphics.drawString(this._DummyText, round(this._GenINFO[3][0]
          + 18), round(this._GenINFO[3][1]
          + 86))
        if this._GenINFO[4][floor(this._GenINFO[1])] == 1:
            graphics.setFont(getFont(109))
            this._DummyText = save.OptionsListAccount[40]
              + ("/" + CustomLists.SSignInfoUI[floor(this._GenINFO[1])][4])
            graphics.drawString(this._DummyText, round(this._GenINFO[3][0]
              + 79), round(this._GenINFO[3][1]
              + 103))
```

**Uses:** `drawString`, `getTextWidth`, `setFont`  
**Reads:** `CustomLists`, `MenuType`, `MenuType2`, `OptionsListAccount`, `StarSignProg`, `StarSignsUnlocked`  

### _event_3

**Tables:** `WorshipBASEinfos[*][6]`

```python
if this.wrapper.enabled:
    if save.OptionsList[18] == 0:
        if this._GenINFO[8] >= 0:
            runLater(100, this.actor):
                this._TRIGGEREDtext = "i"
                this._customEvent_WorshipStuff()
            if IsXYmouseWithinBounds(749, 868, 0, 57) == 1:
                save.BlockMovement = 1
                if getMouseX() < 807:
                    if this._GenINFO[57] == -1 or this._GenINFO[59] == 1:
                        this._GenINFO[61][0] = -1
                        this._GenINFO[61][1] = -1
                        this._GenINFO[61][2] = -1
                        this._GenINFO[61][3] = -1
                        this._GenINFO[61][4] = -1
                        this._GenINFO[61][5] = -1
                        this._GenINFO[61][6] = -1
                        this._GenINFO[61][7] = -1
                        this._GenINFO[61][8] = -1
                        clearFiltersForImage(this._UIinventory8[43][0])
                        if this._GenINFO[59] == 1:
                            clearFiltersForImage(this._UIinventory8[43][1])
                            this._GenINFO[59] = 0
                        setFilterForImage(
                            this._UIinventory8[43][0],
                            createBrightnessFilter(30)
                        )
                        this._GenINFO[57] = -0.5
                        setYForImage(this._UIinventory8[40], 4)
                        moveImageBy(this._UIinventory8[40], 0, 55, 0.3, Easing.quadOut)
                        for index in range(9):
                            setYForImage(this._UIinventory8[41][index], 6)
                            setYForImage(this._UIinventory8[42][index], 6)
                            moveImageBy(this._UIinventory8[41][index], 0, 55, 0.3, Easing.quadOut)
                            moveImageBy(this._UIinventory8[42][index], 0, 55, 0.3, Easing.quadOut)
                        runLater(310, this.actor):
                            this._GenINFO[57] = 0
                    elif this._GenINFO[57] == 0:
                        clearFiltersForImage(this._UIinventory8[43][0])
                        this._GenINFO[57] = 0.5
                        moveImageBy(this._UIinventory8[40], 0, -55, 0.3, Easing.quadOut)
                        for index2 in range(9):
                            moveImageBy(this._UIinventory8[41][index2], 0, -55, 0.3, Easing.quadOut)
                            moveImageBy(this._UIinventory8[42][index2], 0, -55, 0.3, Easing.quadOut)
                        runLater(310, this.actor):
                            this._GenINFO[57] = -1
                elif this._GenINFO[57] == -1 or this._GenINFO[57] == 0:
                    if this._GenINFO[57] == 0:
                        clearFiltersForImage(this._UIinventory8[43][0])
                        this._GenINFO[57] = 0.5
                        moveImageBy(this._UIinventory8[40], 0, -55, 0.3, Easing.quadOut)
                        for index3 in range(9):
                            moveImageBy(this._UIinventory8[41][index3], 0, -55, 0.3, Easing.quadOut)
                            moveImageBy(this._UIinventory8[42][index3], 0, -55, 0.3, Easing.quadOut)
                        runLater(310, this.actor):
                            this._GenINFO[57] = -1
                    clearFiltersForImage(this._UIinventory8[43][1])
                    if this._GenINFO[59] == 0:
                        setFilterForImage(
                            this._UIinventory8[43][1],
                            createBrightnessFilter(30)
                        )
                        this._GenINFO[59] = 1
                    else:
                        this._GenINFO[59] = 0
            elif IsXYmouseWithinBounds(261, 699, 55, 117) != 1:
                if IsXYmouseWithinBounds(105, 150, 0, 57) == 1:
                    this._GenINFO[84] = if this._GenINFO[84] == 0 then 1 else 0
                elif IsXYmouseWithinBounds(102, 257, 61, 133) == 1
                    and save.OptionsListAccount[327] == 1:
                    if this._GenINFO[55] == 0:
                        if IsXYmouseWithinBounds(102, 257, 61, 110) == 1:
                            this._GenINFO[8] = save.TotemInfo[1][floor(WorshipStuff("TrialType", save.CurrentMap))]
                            this._GenINFO[51] = save.TotemInfo[2][floor(WorshipStuff("TrialType", save.CurrentMap))]
                            this._GenINFO[55] = this._GenINFO[8]
                            this._GenINFO[13] = 180
                            this._GenINFO[89] = 1
                            this._GenINFO[88] = 0
                    elif this._GenINFO[55] % 10 == 0
                        and this._GenINFO[13] < 999
                        and this._GenINFO[23][1] > 0:
                        if this._GenINFO[90] == 0:
                            this._GenINFO[90] = 1
                        else:
                            i = 0
                            this._DummyNumber3 = 0
                            r = getActorsOfType(getActorType(1))
                            while i < len(r):
                                s = r[i]
                                i += 1
                                if null != s
                                    and not s.dead
                                    and not s.recycled
                                    and s.ActorEvents_1._IsWorshipMob == 1
                                    and save.MonsterHP[floor(s.ActorEvents_1._MonsterID)] > 0:
                                    this._DummyNumber3 += 1
                            if this._DummyNumber3 >= 1:
                                save.DummyText3 = "KillDialogueEarly"
                                save.DummyNumber = 5
                                save.DummyText = str(DialogueETC("Lava_Flame2", "No_no,_there's_still_monsters!_Kill_them_before_you_save....", getScreenX()
                                  + 80, getScreenY() + 200))
                                this._GenINFO[90] = 0
                            else:
                                this._GenINFO[90] = 0
                                save.TotemInfo[1][floor(WorshipStuff("TrialType", save.CurrentMap))] = this._GenINFO[55]
                                this._DummyNumber2 = this._GenINFO[51]
                                for index4 in range(len(this._GenINFO[56])):
                                    this._DummyNumber2 += 1.6666666666666667
                                      * this._GenINFO[56][index4][11]
                                save.TotemInfo[2][floor(WorshipStuff("TrialType", save.CurrentMap))] = this._DummyNumber2
                elif IsXYmouseWithinBounds(155, 215, 0, 57) == 1:
                    if this._GenINFO[13] < 999:
                        if this._GenINFO[13] > 2
                            and this._GenINFO[8] > 0
                            and this._GenINFO[8] % 10 != 0:
                            this._GenINFO[51] += min(999, floor(this._GenINFO[13] / 4)
                              + (this._GenINFO[8] + floor((this._GenINFO[8] + 1) / 10)))
                        this._GenINFO[13] = 0
                elif IsXYmouseWithinBounds(890, 945, 0, 57) == 1
                    and this._GenINFO[64] == -1:
                    this._GenINFO[72] = 1
                elif this._GenINFO[72] == 1 and this._GenINFO[64] == -1:
                    if IsXYmouseWithinBounds(890, 945, 57, 87) == 1:
                        this._GenINFO[23][1] = 0
                    this._GenINFO[72] = 0
                else:
                    this._GenINFO[90] = 0
        elif this._GenINFO[6] != -1 and this._GenINFO[11] == 2:
            this._DummyNumber = this._GenINFO[10][0]
            this._DummyNumber2 = this._GenINFO[10][1]
            this._GenINFO[18] = 0
            if IsXYmouseWithinBounds(this._DummyNumber - 10 - getScreenX(), this._DummyNumber + 253 - getScreenX(), this._DummyNumber2 - 10 - getScreenY(), this._DummyNumber2 + 150 - getScreenY()) == 1:
                if floor(save.PlayerStuff[0]) >= CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][6]:
                    if IsXYmouseWithinBounds(this._DummyNumber + 5 - getScreenX(), this._DummyNumber + 71 - getScreenX(), this._DummyNumber2 + 86 - getScreenY(), this._DummyNumber2 + 118 - getScreenY()) == 1:
                        if WorshipStuff("TrialType", save.CurrentMap) == 1:
                            UnlockHint(2, 8)
                        if save.OptionsList[11][1] < 61:
                            save.OptionsList[11][1] = 61
                        if save.QuestComplete.Hoggindaz4 == 0:
                            save.QuestStatus.Hoggindaz4[0] += 1
                        if save.QuestComplete.Royal_Worm5 == 0:
                            save.QuestStatus.Royal_Worm5[1] = 0
                        save.PlayerStuff[0] = max(save.PlayerStuff[0]
                          - CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][6], 0)
                        this._GenINFO[54] = []
                        this._GenINFO[19] = []
                        this._GenINFO[23][1] = this._GenINFO[23][0]
                        this._GenINFO[8] = 0
                        this._GenINFO[55] = 0
                        this._GenINFO[51] = round(cache.DNSM.AlchVials.TDpts
                          + (CardBonus(55 = +{ Starting Pts in Worship)
                          + (5 + ArcadeBonus(15 = +{ Starting TD Pts)
                          + (StampBonus("WorshipPTS") + (cache.DNSM.BoxRewards["18c"] + 200 * Dreamstuff("CloudBonus", 27))))))
                        this._GenINFO[53] = 0
                        this._GenINFO[13] = WorshipStuff("NextWaveCountdown", this._GenINFO[8])
                        this._GenINFO[11] = 5
                        this._TRIGGEREDtext = "c0"
                        this._customEvent_WorshipStuff()
                        this._TRIGGEREDtext = "ed"
                        this._customEvent_WorshipStuff()
                        this._GenINFO[18] = 1
                        this._GenINFO[20] = 0
                        this._TRIGGEREDtext = "g"
                        this._customEvent_WorshipStuff()
                        if not (save.OptionsListAccount[328] < 1):
                            for index5 in range(len(save.TotemInfo[2])):
                                save.TotemInfo[2][index5] *= ((1
                                  + MealBonus("TDpts")
                                  / 100) / save.OptionsListAccount[328])
                        save.OptionsListAccount[328] = 1 + MealBonus("TDpts") / 100
                    elif IsXYmouseWithinBounds(this._DummyNumber + 157 - getScreenX(), this._DummyNumber + 223 - getScreenX(), this._DummyNumber2 + 86 - getScreenY(), this._DummyNumber2 + 118 - getScreenY()) == 1
                        and WorshipStuff("SoulRewards", 0) > 0.5:
                        this._TRIGGEREDtext = "ZZZ"
                        this._customEvent_TrapStuff()
            else:
                this._GenINFO[18] = 1
            if this._GenINFO[18] == 1:
                this._GenINFO[6] = -1
                if this._GenINFO[11] != 5:
                    this._GenINFO[11] = 3
                moveImageBy(this._UIinventory8[4], 0, this._GenINFO[12], 0.3, Easing.quadIn)
                fadeImageTo(this._UIinventory8[4], 0, 0.3, Easing.quadIn)
                moveImageBy(this._UIinventory8[5], 0, this._GenINFO[12], 0.3, Easing.quadIn)
                fadeImageTo(this._UIinventory8[5], 0, 0.3, Easing.quadIn)
                moveImageBy(this._UIinventory8[6], 0, this._GenINFO[12], 0.3, Easing.quadIn)
                fadeImageTo(this._UIinventory8[6], 0, 0.3, Easing.quadIn)
                moveImageBy(this._UIinventory8[7][0], 0, this._GenINFO[12], 0.3, Easing.quadIn)
                fadeImageTo(this._UIinventory8[7][0], 0, 0.3, Easing.quadIn)
                moveImageBy(this._UIinventory8[7][1], 0, this._GenINFO[12], 0.3, Easing.quadIn)
                fadeImageTo(this._UIinventory8[7][1], 0, 0.3, Easing.quadIn)
                runLater(320, this.actor):
                    this._TRIGGEREDtext = "b"
                    this._customEvent_WorshipStuff()
                    if this._GenINFO[11] != 5:
                        this._GenINFO[11] = -1
                    this._GenINFO[6] = -1
                    this._GenINFO[7] = -1
                    if this._GenINFO[8] >= 0:
                        save.ExpType = 9
    if this._GenINFO[64] != -1
        and this._GenINFO[8] != -1
        and len(this._GenINFO[56]) != 0:
        i = 0
        this._DummyNumber4 = 0
        r = getActorsOfType(getActorType(358))
        while i < len(r):
            s = r[i]
            i += 1
            if null != s
                and not s.dead
                and not s.recycled
                and "Tower" == s.getAnimation()
                and IsXYmouseWithinBounds(s.getXCenter() - getScreenX() - 35, s.getXCenter() - getScreenX() + 29, s.getYCenter() - getScreenY() - 83, s.getYCenter() - getScreenY() - 37) == 1:
                this._DummyNumber4 = 1
                break
        if this._GenINFO[64] != -1:
            this._DummyNumber = min(
                768,
                max(
                    5,
                    this._GenINFO[56][floor(this._GenINFO[64])][6].getXCenter()
                    - getScreenX() - 93
                )
            )
            this._DummyNumber2 = min(
                375,
                max(
                    5,
                    this._GenINFO[56][floor(this._GenINFO[64])][6].getYCenter()
                    - getScreenY() - 165
                )
            )
            if IsXYmouseWithinBounds(this._DummyNumber, this._DummyNumber + 195, this._DummyNumber2, this._DummyNumber2 + 90) == 1:
                this._DummyNumber4 = 1
            if this._GenINFO[59] == 0:
                if this._GenINFO[56][floor(this._GenINFO[64])][5] % 5 == 0
                    and len(str(this._GenINFO[56][floor(this._GenINFO[64])][9])) < floor(this._GenINFO[56][floor(this._GenINFO[64])][5] / 5):
                    this._DummyNumber = min(
                        738,
                        max(
                            5,
                            this._GenINFO[56][floor(this._GenINFO[64])][6].getXCenter()
                            - getScreenX() - 106
                        )
                    )
                    for index6 in range(2):
                        if IsXYmouseWithinBounds(this._DummyNumber + 170, this._DummyNumber + 212, this._DummyNumber2 + (8 + 43 * index6), this._DummyNumber2 + (42 + 43 * index6)) == 1:
                            this._GenINFO[56][floor(this._GenINFO[64])][9] += str(save.Number2Letter[27
                              + index6])
                            this._TRIGGEREDtext = "z"
                            this._customEvent_WorshipStuff()
                            break
                elif IsXYmouseWithinBounds(this._DummyNumber + 127, this._DummyNumber + 185, this._DummyNumber2 + 28, this._DummyNumber2 + 86) == 1
                    and this._GenINFO[51] >= TowerStats("cost", this._GenINFO[56][floor(this._GenINFO[64])][0], this._GenINFO[56][floor(this._GenINFO[64])][5]):
                    this._DummyList = this._GenINFO[56][floor(this._GenINFO[64])]
                    this._GenINFO[51] = round(this._GenINFO[51]
                      - TowerStats("cost", this._GenINFO[56][floor(this._GenINFO[64])][0], this._GenINFO[56][floor(this._GenINFO[64])][5]))
                    this._DummyList[11] = round(this._DummyList[11]
                      + 0.6 * TowerStats("cost", this._GenINFO[56][floor(this._GenINFO[64])][0], this._GenINFO[56][floor(this._GenINFO[64])][5]))
                    this._DummyList[5] += 1
                    this._DummyList[8] = TowerStats("atkcd", this._DummyList[0], this._DummyList[5])
            elif IsXYmouseWithinBounds(this._DummyNumber + 9, this._DummyNumber + 58, this._DummyNumber2 + 28, this._DummyNumber2 + 86) == 1:
                this._GenINFO[51] = round(this._GenINFO[51]
                  + this._GenINFO[56][floor(this._GenINFO[64])][11])
                recycleActor(this._GenINFO[56][floor(this._GenINFO[64])][6])
                recycleActor(this._GenINFO[56][floor(this._GenINFO[64])][7])
                for index7 in range(len(this._GenINFO[56])):
                    if this._GenINFO[56][index7][6].ActorEvents_358._PersonalLIST[1] > this._GenINFO[64]:
                        this._GenINFO[56][index7][6].ActorEvents_358._PersonalLIST[1] = round(this._GenINFO[56][index7][6].ActorEvents_358._PersonalLIST[1]
                          - 1)
                        this._GenINFO[56][index7][7].ActorEvents_358._PersonalLIST[1] = round(this._GenINFO[56][index7][7].ActorEvents_358._PersonalLIST[1]
                          - 1)
                this._GenINFO[56].splice(floor(this._GenINFO[64]), 1)
                this._GenINFO[64] = -1
                this._TRIGGEREDtext = "z"
                this._customEvent_WorshipStuff()
                if WorshipStuff("TrialType", save.CurrentMap) == 4:
                    this._GenINFO[74] = 0
        if this._DummyNumber4 == 0:
            this._GenINFO[64] = -1
    this._GenINFO[65] = -1
```

**Uses:** `ArcadeBonus`, `CardBonus`, `DialogueETC`, `Dreamstuff`, `IsXYmouseWithinBounds`, `MealBonus`, `StampBonus`, `TowerStats`, `UnlockHint`, `WorshipStuff`, `_customEvent_TrapStuff`, `_customEvent_WorshipStuff`, `getAnimation`, `getXCenter`, `getYCenter`, `splice`  
**Reads:** `BlockMovement`, `CurrentMap`, `CustomLists`, `DNSM`, `DummyNumber`, `DummyText`, `DummyText3`, `ExpType`, `MonsterHP`, `Number2Letter`, `OptionsList`, `OptionsListAccount`, `PlayerStuff`, `QuestComplete`, `QuestStatus`, `TotemInfo`  

### _event_4

**Inputs:** `graphics`, `i`, `s`

**Tables:** `TowerInfo[*][0]`, `WorshipBASEinfos[*][0]`, `WorshipBASEinfos[*][6]`, `WorshipInfo[*]`, `WorshipInfo[*][*]`

```python
if this.wrapper.enabled:
    if this._GenINFO[11] != -1:
        _UIinventory8_value = this._UIinventory8[4].get_y() / Engine.SCALE
        if _UIinventory8_value > this._GenINFO[10][1]:
            graphics.alpha = round(100 * this._UIinventory8[4].get_alpha()) / 100
        for index in range(4):
            graphics.setFont(getFont(316))
            this._DummyNumber = this._GenINFO[10][0] - getScreenX()
            this._DummyNumber2 = _UIinventory8_value - getScreenY()
            if index == 0:
                this._DummyText = "Best_Wave"
                this._DummyNumber = round(this._DummyNumber
                  + 53 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2)
                this._DummyNumber2 += 46
            elif index == 1:
                this._DummyText = str(CommaNotation(save.TotemInfo[0][floor(WorshipStuff("TrialType", save.CurrentMap))]))
                this._DummyNumber = round(this._DummyNumber
                  + 53 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2)
                this._DummyNumber2 += 62
            elif index == 2:
                this._DummyText = NotateNumber(
                    WorshipStuff("SoulRewards", 0), "Big"
                ) + "_Souls"
                this._DummyNumber = round(this._DummyNumber
                  + 177 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2)
                this._DummyNumber2 += 46
            else:
                this._DummyText = NotateNumber(
                    WorshipStuff("ExpRewards", 0), "Big"
                ) + "_Exp"
                this._DummyNumber = round(this._DummyNumber
                  + 177 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2 - 9)
                this._DummyNumber2 += 62
            graphics.drawString(this._DummyText, round(this._DummyNumber), round(this._DummyNumber2))
            if index == 3:
                this._DummyNumber = round(this._DummyNumber
                  + graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE)
                graphics.setFont(getFont(6))
                graphics.drawString("8", round(this._DummyNumber), round(this._DummyNumber2
                  - 3))
        this._DummyNumber = floor(save.PlayerStuff[0])
        this._DummyNumber2 = CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][6]
        if this._DummyNumber < this._DummyNumber2:
            graphics.setFont(getFont(315))
        else:
            graphics.setFont(getFont(352))
        this._DummyText = str(this._DummyNumber)
        graphics.drawString(
            this._DummyText,
            round(
                this._GenINFO[10][0]
                - getScreenX() + 108
                - graphics.font.getTextWidth(this._DummyText) / Engine.SCALE
            ),
            round(_UIinventory8_value - getScreenY() + 103)
        )
        graphics.setFont(getFont(352))
        this._DummyText = str(this._DummyNumber2)
        graphics.drawString(
            this._DummyText + "%",
            round(this._GenINFO[10][0] - getScreenX() + 117),
            round(_UIinventory8_value - getScreenY() + 103)
        )
        if save.TotemInfo[0][0] < 20:
            graphics.setFont(getFont(101))
            if _UIinventory8_value - getScreenY() > 156:
                graphics.drawString("cd", 103, 14)
            else:
                graphics.drawString("cd", 103, 295)
        graphics.alpha = 1
    if this._GenINFO[8] != -1 and this._UIinventoryOn8[8] == 1 and save.MenuType2 == 0:
        if this._GenINFO[72] != this._GenINFO[73]:
            this._GenINFO[73] = this._GenINFO[72]
            if this._GenINFO[72] == 1:
                moveImageTo(this._UIinventory8[43][4], 890, 57, 0.5, Easing.expoOut)
            else:
                moveImageTo(this._UIinventory8[43][4], 890, 3, 0.5, Easing.expoOut)
        for temp in range(9):
            if this._GenINFO[51] < WorshipStuff("NewTowerCost", temp)
                or WorshipStuff("isTowerUnlocked?", temp) != 1:
                this._GenINFO[60][temp] = 0
            else:
                this._GenINFO[60][temp] = 1
            if this._GenINFO[60][temp] != this._GenINFO[61][temp]:
                this._DummyNumber2 = temp
                this._GenINFO[61][temp] = this._GenINFO[60][temp]
                clearFiltersForImage(this._UIinventory8[41][temp])
                clearFiltersForImage(this._UIinventory8[42][temp])
                if this._GenINFO[60][temp] == 0:
                    setFilterForImage(
                        this._UIinventory8[41][temp],
                        createBrightnessFilter(-30)
                    )
                    setFilterForImage(
                        this._UIinventory8[42][temp],
                        createBrightnessFilter(-30)
                    )
        if save.OptionsListAccount[327] == 1:
            this._DummyNumber4 = this._UIinventory8[43][0].get_y() / Engine.SCALE + 2
            graphics.alpha = round(2 * (50 + this._DummyNumber4)) / 100
            if this._GenINFO[55] == 0:
                graphics.setFont(getFont(475))
                graphics.drawString("`", 102, round(58 + this._DummyNumber4))
                graphics.setFont(getFont(316))
                this._DummyText = "Wave_"
                  + save.TotemInfo[1][floor(WorshipStuff("TrialType", save.CurrentMap))]
                  + "temp-temp" + NotateNumber(save.TotemInfo[2][floor(WorshipStuff("TrialType", save.CurrentMap))], "Big")
                  + "`"
                graphics.drawString(
                    this._DummyText,
                    round(195 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), round(83
                      + this._DummyNumber4)
                )
            elif this._GenINFO[89] == 0
                and this._GenINFO[55] % 10 == 0
                and this._GenINFO[13] < 999
                and this._GenINFO[23][1] > 0:
                graphics.setFont(getFont(475))
                graphics.drawString("腻", 102, round(58 + this._DummyNumber4))
                if this._GenINFO[90] == 1:
                    graphics.drawString("超赶赶赶走", 101, round(57 + this._DummyNumber4))
                graphics.setFont(getFont(109))
                if this._GenINFO[90] == 1:
                    graphics.drawString("Click_again_to_Confirm", 115, round(136
                      + this._DummyNumber4))
                graphics.setFont(getFont(316))
                this._DummyNumber2 = this._GenINFO[51]
                for temp in range(len(this._GenINFO[56])):
                    this._DummyNumber2 += 1.6666666666666667
                      * this._GenINFO[56][temp][11]
                this._DummyText = "Wave_"
                  + this._GenINFO[55] + "temp-temp"
                  + NotateNumber(this._DummyNumber2, "Big")
                  + "`"
                graphics.drawString(
                    this._DummyText,
                    round(195 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), round(81
                      + this._DummyNumber4)
                )
                this._DummyText = "Wave_"
                  + save.TotemInfo[1][floor(WorshipStuff("TrialType", save.CurrentMap))]
                  + "temp-temp" + NotateNumber(save.TotemInfo[2][floor(WorshipStuff("TrialType", save.CurrentMap))], "Big")
                  + "`"
                graphics.drawString(
                    this._DummyText,
                    round(195 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), round(114
                      + this._DummyNumber4)
                )
            graphics.alpha = 1
        if this._GenINFO[57] != -1
            and this._UIinventory8[41][0].get_y() / Engine.SCALE > 32:
            for index2 in range(9):
                if WorshipStuff("isTowerUnlocked?", index2) == 1
                    and (graphics.setFont(getFont(316)), save.MenuType == 0 or save.MenuType == 6):
                    this._DummyNumber2 = WorshipStuff("NewTowerCost", index2)
                    this._DummyText = if this._DummyNumber2 > 9999 then NotateNumber(this._DummyNumber2, "Big")
                      + "`" else this._DummyNumber2
                      + "`"
                    graphics.drawString(
                        this._DummyText,
                        round(285 + 49 * index2
                          - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2),
                        round(this._UIinventory8[41][0].get_y() / Engine.SCALE + 32)
                    )
                    if index2 == this._GenINFO[65]:
                        graphics.setFont(getFont(474))
                        graphics.drawString("g", round(264 + 49 * index2), 62)
        i = 0
        this._DummyNumber = 0
        while i < 8:
            temp = i++
            this._DummyNumber2 = this._UIinventory8[8].get_y() / Engine.SCALE
            if temp == 0:
                graphics.setFont(getFont(352))
                this._DummyText = "Wave:temp" + round(this._GenINFO[55])
                this._DummyNumber = round(306
                  - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2)
                this._DummyNumber2 += 14
            elif temp == 1:
                graphics.setFont(getFont(75))
                if this._GenINFO[13] < 999:
                    if this._GenINFO[13] > 2
                        and this._GenINFO[8] > 0
                        and this._GenINFO[8] % 10 != 0:
                        graphics.setFont(getFont(316))
                        this._DummyText = "+" + min(999, floor(this._GenINFO[13] / 4)
                          + (this._GenINFO[8] + floor((this._GenINFO[8] + 1) / 10)))
                          + "`"
                        graphics.drawString(
                            this._DummyText, 186
                            - graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE / 2, 38
                        )
                        graphics.setFont(getFont(75))
                    this._DummyText = "Next_in_" + round(this._GenINFO[13] + 1)
                else:
                    this._DummyText = "Defeat_Boss"
                this._DummyNumber = round(306
                  - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2)
                this._DummyNumber2 += 33
            elif temp == 2:
                graphics.setFont(getFont(75))
                this._DummyText = "Points:"
                this._DummyNumber = round(455
                  - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2)
                this._DummyNumber2 += 15
            elif temp == 3:
                this._DummyText = "temp"
            elif temp == 4:
                graphics.setFont(getFont(75))
                this._DummyNumber3 = max(this._GenINFO[23][1], 0)
                this._DummyNumber4 = this._GenINFO[23][0]
                AdjustImgInst("height", this._UIinventory8[10], round(100
                  * floor(this._DummyNumber3 / this._DummyNumber4 * -21)))
                this._DummyText = this._DummyNumber3 + ("/" + this._DummyNumber4)
                this._DummyNumber = round(379
                  - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2)
                this._DummyNumber2 += 36
                if this._DummyNumber3 <= 0 and this._GenINFO[8] != -5:
                    temp = len(this._UIinventoryOn8[46])
                    for o in range(temp):
                        if this._UIinventoryOn8[46][o] == 1:
                            removeImage(this._UIinventory8[46][o])
                            this._UIinventoryOn8[46][o] = 0
                    recycleActor(this._GenINFO[14])
                    this._GenINFO[8] = -5
                    this._GenINFO[64] = -1
                    s = 0
                    o = getActorsOfType(getActorType(1))
                    while s < len(o):
                        temp = o[s]
                        s += 1
                        if not (null == temp or temp.dead or temp.recycled):
                            if temp.ActorEvents_1._IsWorshipMob == 1:
                                save.MonsterHP[floor(temp.ActorEvents_1._MonsterID)] = 0
                    runLater(2500, this.actor) given e:
                        if this._UIinventoryOn8[8] == 1:
                            moveImageBy(this._UIinventory8[8], 0, -60, 0.6, Easing.quadOut)
                        if this._UIinventoryOn8[9] == 1:
                            moveImageBy(this._UIinventory8[9], 0, -60, 0.6, Easing.quadOut)
                        if this._UIinventoryOn8[10] == 1:
                            moveImageBy(this._UIinventory8[10], 0, -60, 0.6, Easing.quadOut)
                        moveImageBy(
                            this._UIinventory8[40], 0,
                            -(this._UIinventory8[40].get_y()
                              / Engine.SCALE + 58), 0.6, Easing.quadOut
                        )
                        graphics = 0
                        while graphics < 9:
                            i = e++
                            moveImageBy(
                                this._UIinventory8[41][i], 0,
                                -(this._UIinventory8[41][i].get_y()
                                  / Engine.SCALE + 58), 0.6, Easing.quadOut
                            )
                            moveImageBy(
                                this._UIinventory8[42][i], 0,
                                -(this._UIinventory8[42][i].get_y()
                                  / Engine.SCALE + 58), 0.6, Easing.quadOut
                            )
                        moveImageBy(this._UIinventory8[43][0], 0, -55, 0.6, Easing.quadOut)
                        moveImageBy(this._UIinventory8[43][1], 0, -55, 0.6, Easing.quadOut)
                        moveImageBy(this._UIinventory8[43][2], 0, -55, 0.6, Easing.quadOut)
                        moveImageBy(this._UIinventory8[43][3], 0, -55, 0.6, Easing.quadOut)
                        moveImageBy(this._UIinventory8[43][4], 0, -55, 0.6, Easing.quadOut)
                        moveImageBy(this._UIinventory8[43][5], 0, -55, 0.6, Easing.quadOut)
                        graphics = 0
                        while graphics < len(this._GenINFO[56]):
                            i = e++
                            this._GenINFO[56][i][6].fadeTo(0, 0.6, Easing.linear)
                            this._GenINFO[56][i][7].fadeTo(0, 0.6, Easing.linear)
                    runLater(3200, this.actor) given e:
                        this._TRIGGEREDtext = "e"
                        this._customEvent_WorshipStuff()
                        this._GenINFO[8] = -1
                        this._GenINFO[11] = -1
                        this._GenINFO[64] = -1
                        graphics = 0
                        while graphics < len(this._GenINFO[56]):
                            i = e++
                            recycleActor(this._GenINFO[56][i][6])
                            recycleActor(this._GenINFO[56][i][7])
                        this._GenINFO[56] = []
                        this._TRIGGEREDtext = "h"
                        this._customEvent_WorshipStuff()
                        save.ExpType = getValueForScene(
                            save.SceneEvents_n, "_DefaultExpType"
                        )
                        giveEXP(
                            9,
                            WorshipStuff("ExpRewards", 0)
                        )
                        this._DummyNumber4 = WorshipStuff("SoulRewards", 0)
                        if this._GenINFO[17][round(len(this._GenINFO[17]) - 1)] == 1:
                            graphics = save.NodeX[floor(this._GenINFO[16][round(len(this._GenINFO[16])
                              - 1)])]
                            this._DummyNumber2 = graphics + 15
                        else:
                            graphics = save.NodeLength[floor(this._GenINFO[16][round(len(this._GenINFO[16])
                              - 1)])]
                            this._DummyNumber2 = graphics - 15
                        graphics = 0
                        while graphics < 4:
                            i = graphics
                            graphics += 1
                            if i == 3:
                                DropSomething(
                                    "Soul"
                                    + round(1 + WorshipStuff("TrialType", save.CurrentMap)), floor(this._DummyNumber4 % 4
                                      + this._DummyNumber4
                                      / 4), 0, 5 * this._GenINFO[17][round(len(this._GenINFO[17])
                                      - 1)] + i, 8, this._GenINFO[16][round(len(this._GenINFO[16])
                                      - 1)], 0, this._DummyNumber2, this._GenINFO[16][round(len(this._GenINFO[16])
                                      - 1)]
                                )
                            else:
                                DropSomething(
                                    "Soul"
                                    + round(1 + WorshipStuff("TrialType", save.CurrentMap)), floor(this._DummyNumber4
                                      / 4), 0, 5 * this._GenINFO[17][round(len(this._GenINFO[17])
                                      - 1)] + i, 8, this._GenINFO[16][round(len(this._GenINFO[16])
                                      - 1)], 0, this._DummyNumber2, this._GenINFO[16][round(len(this._GenINFO[16])
                                      - 1)]
                                )
                        if randomFloat() / ArbitraryCode("CardChanceMulti") < 0.07:
                            if WorshipStuff("TrialType", save.CurrentMap) < 2:
                                save.DummyText2 = "CardsD" + (
                                    17
                                    + WorshipStuff(
                                        "TrialType",
                                        save.CurrentMap
                                    )
                                )
                            elif WorshipStuff("TrialType", save.CurrentMap) == 2:
                                save.DummyText2 = "CardsF3"
                            elif WorshipStuff("TrialType", save.CurrentMap) < 5:
                                save.DummyText2 = "CardsF" + (
                                    7
                                    + WorshipStuff(
                                        "TrialType",
                                        save.CurrentMap
                                    )
                                )
                            elif WorshipStuff("TrialType", save.CurrentMap) == 5:
                                save.DummyText2 = "CardsF28"
                            elif WorshipStuff("TrialType", save.CurrentMap) == 6:
                                save.DummyText2 = "CardsF36"
                            else:
                                save.DummyText2 = "CardsF45"
                            DropSomething(
                                save.DummyText2, 1, 0, 9
                                  * this._GenINFO[17][round(len(this._GenINFO[17])
                                  - 1)], 10, this._GenINFO[16][round(len(this._GenINFO[16])
                                  - 1)], 1, this._DummyNumber2, this._GenINFO[16][round(len(this._GenINFO[16])
                                  - 1)]
                            )
            elif temp == 5:
                graphics.setFont(getFont(316))
                this._DummyText = CommaNotation(this._GenINFO[51]) + "`"
                this._DummyNumber = round(452
                  - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2)
                this._DummyNumber2 += 32
            elif temp == 6:
                graphics.setFont(getFont(352))
                this._DummyText = "This_Wave:"
                this._DummyNumber = 499
                this._DummyNumber2 += 13
            elif temp == 7:
                graphics.setFont(getFont(352))
                this._DummyText = "Next_Wave:"
                this._DummyNumber = 499
                this._DummyNumber2 += 36
            graphics.drawString(this._DummyText, round(this._DummyNumber), round(this._DummyNumber2))
        this._DummyNumber2 = this._UIinventory8[8].get_y() / Engine.SCALE
        graphics.setFont(getFont(316))
        i = 0
        this._DummyNumber4 = 0
        this._DummyNumber3 = 0
        s = getActorsOfType(getActorType(1))
        while i < len(s):
            temp = s[i]
            i += 1
            if null != temp
                and not temp.dead
                and not temp.recycled
                and temp.ActorEvents_1._IsWorshipMob == 1
                and save.MonsterHP[floor(temp.ActorEvents_1._MonsterID)] > 0:
                this._DummyNumber3 += 1
                this._DummyNumber4 += max(0, save.MonsterHP[floor(temp.ActorEvents_1._MonsterID)])
        this._DummyNumber = this._DummyNumber3
        this._DummyText = if this._DummyNumber == 1 then this._DummyNumber
          + "_Enemy" else this._DummyNumber
          + "_Enemies"
        graphics.drawString(this._DummyText, 574, round(this._DummyNumber2 + 13))
        if this._DummyNumber <= 0
            and this._GenINFO[53] + this._DummyNumber4 <= 0.5
            and this._GenINFO[8] > 0
            and this._GenINFO[23][1] > 0
            and round(this._GenINFO[55]) > save.TotemInfo[0][floor(WorshipStuff("TrialType", save.CurrentMap))]:
            save.TotemInfo[0][floor(WorshipStuff("TrialType", save.CurrentMap))] = round(this._GenINFO[55])
        this._DummyNumber = this._GenINFO[53] + this._DummyNumber4
        this._DummyText = NotateNumber(this._DummyNumber, "Big") + "{"
        if this._GenINFO[13] > 999 and this._GenINFO[53] + this._DummyNumber4 <= 0:
            this._GenINFO[13] = 20
        graphics.drawString(
            this._DummyText,
            round(697 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE), round(this._DummyNumber2
              + 13)
        )
        this._DummyList = FirebaseStorage.deepCopyList(CustomLists.WorshipInfo[floor(WorshipStuff("TrialType", save.CurrentMap))][floor(min(max(0, round(WorshipStuff("waveAdjustment", this._GenINFO[8]))), round(len(CustomLists.WorshipInfo[floor(WorshipStuff("TrialType", save.CurrentMap))]) - 1)))])
        if WorshipStuff("waveAdjustmentTIER", this._GenINFO[8]) > 0:
            this._DummyList[0] = ceil(this._DummyList[0]
              * (1 + WorshipStuff("waveAdjustmentTIER", this._GenINFO[8]) / 3))
            this._DummyList[1] = round(this._DummyList[1]
              + 2 * WorshipStuff("waveAdjustmentTIER", this._GenINFO[8]))
        graphics.setFont(getFont(316))
        if this._DummyList[3] == 1:
            graphics.setFont(getFont(315))
        elif this._DummyList[3] == 2:
            graphics.setFont(getFont(475))
        elif this._DummyList[3] == 3:
            graphics.setFont(getFont(137))
        elif this._DummyList[3] == 4:
            graphics.setFont(getFont(223))
        this._DummyNumber = this._DummyList[0]
        this._DummyText = str(this._GenINFO[52][floor(this._DummyList[2])])
        this._DummyText = this._DummyNumber + ("temp" + this._DummyText)
        graphics.drawString(this._DummyText, 574, round(this._DummyNumber2 + 36))
        if this._DummyList[1] > 0:
            graphics.setFont(getFont(474))
            graphics.drawString(
                str(min(this._DummyList[1], 6)),
                round(567 + floor(min(this._DummyList[1], 6) / 2)
                  + getFont(316).getTextWidth(this._DummyText)
                  / Engine.SCALE), round(this._DummyNumber2
                  + 29)
            )
        graphics.setFont(getFont(316))
        this._DummyNumber = CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][0]
          * 2inputs("WorshipMobHpMulti", this._DummyList[2], this._DummyList[1])
          * this._DummyList[0]
        this._DummyText = if this._DummyNumber > 100000 then NotateNumber(this._DummyNumber, "Big")
          + "{" else ceil(this._DummyNumber)
          + "{"
        graphics.drawString(
            this._DummyText,
            round(697 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE), round(this._DummyNumber2
              + 36)
        )
        graphics.setFont(getFont(474))
        if this._GenINFO[84] == 1:
            graphics.drawString("!", 136, round(this._DummyNumber2 + 40))
        else:
            graphics.drawString("@", 106, round(this._DummyNumber2 + 40))
    if this._GenINFO[8] != -1 and this._GenINFO[64] != -1:
        if this._GenINFO[59] == 0:
            this._DummyList = this._GenINFO[56][floor(this._GenINFO[64])]
            if not (this._DummyList[5] % 5 == 0
                and len(str(this._DummyList[9])) < floor(this._DummyList[5] / 5)):
                graphics.alpha = 0.5
                temp = 255
                s = 255
                i = 255
                if null == s:
                    s = 0
                if null == i:
                    i = 0
                graphics.strokeColor = i << 16 | s << 8 | temp
                graphics.strokeSize = 2
                graphics.drawCircle(
                    round(
                        this._GenINFO[56][floor(this._GenINFO[64])][6].getXCenter()
                        - getScreenX() - 4
                    ),
                    round(
                        this._GenINFO[56][floor(this._GenINFO[64])][6].getYCenter()
                        - getScreenY() - 17
                    ),
                    TowerStats("range", this._GenINFO[56][floor(this._GenINFO[64])][0], this._GenINFO[56][floor(this._GenINFO[64])][5])
                )
                graphics.alpha = 1
                this._DummyNumber = min(
                    768,
                    max(
                        5,
                        this._GenINFO[56][floor(this._GenINFO[64])][6].getXCenter()
                        - getScreenX() - 93
                    )
                )
                this._DummyNumber2 = min(
                    375,
                    max(
                        5,
                        this._GenINFO[56][floor(this._GenINFO[64])][6].getYCenter()
                        - getScreenY() - 165
                    )
                )
                graphics.setFont(getFont(474))
                graphics.drawString(":", round(this._DummyNumber), round(this._DummyNumber2))
                this._DummyText = "p"
                graphics.drawString(this._DummyText, round(this._DummyNumber
                  + 9), round(this._DummyNumber2
                  + 29))
                this._DummyText = "w"
                graphics.drawString(this._DummyText, round(this._DummyNumber
                  + 9), round(this._DummyNumber2
                  + 48))
                this._DummyText = "v"
                graphics.drawString(this._DummyText, round(this._DummyNumber
                  + 9), round(this._DummyNumber2
                  + 67))
                if this._GenINFO[51] >= TowerStats("cost", this._DummyList[0], this._DummyList[5]):
                    graphics.drawString("s", round(this._DummyNumber
                      + 140), round(this._DummyNumber2
                      + 41))
                graphics.setFont(getFont(316))
                this._DummyText = "Lv" + this._DummyList[5]
                graphics.drawString(
                    this._DummyText,
                    round(this._DummyNumber
                      + 158 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), round(this._DummyNumber2
                      + 29)
                )
                this._DummyText = TowerStats("cost", this._DummyList[0], this._DummyList[5])
                  + "`"
                graphics.drawString(
                    this._DummyText,
                    round(this._DummyNumber
                      + 158 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), round(this._DummyNumber2
                      + 79)
                )
                i = 0
                while i < 3:
                    temp = i
                    i += 1
                    if temp == 0:
                        this._DummyNumber3 = TowerStats("damage", this._DummyList[0], this._DummyList[5])
                        this._DummyText = if this._DummyNumber3 > 9999 then str(NotateNumber(this._DummyNumber3, "Big")) else str(round(this._DummyNumber3))
                        this._DummyNumber3 = TowerStats("damage", this._DummyList[0], round(this._DummyList[5]
                          + 1))
                        this._DummyText2 = if this._DummyNumber3 > 9999 then str(NotateNumber(this._DummyNumber3, "Big")) else str(round(this._DummyNumber3))
                        this._DummyText += "}" + this._DummyText2
                    elif temp == 1:
                        this._DummyNumber3 = TowerStats("atkcd", this._DummyList[0], this._DummyList[5])
                          / (1 + this._DummyList[10][0] / 100)
                        this._DummyText = str(floor(100 * this._DummyNumber3) / 100)
                        if len(this._DummyText) < 2:
                            this._DummyText += ".00"
                        elif len(this._DummyText) < 4:
                            this._DummyText += "0"
                        this._DummyText2 = this._DummyText + "}"
                        this._DummyNumber3 = TowerStats("atkcd", this._DummyList[0], round(this._DummyList[5]
                          + 1)) / (1 + this._DummyList[10][0]
                          / 100)
                        this._DummyText = str(floor(100 * this._DummyNumber3) / 100)
                        if len(this._DummyText) < 2:
                            this._DummyText += ".00"
                        elif len(this._DummyText) < 4:
                            this._DummyText += "0"
                        this._DummyText = this._DummyText2 + this._DummyText
                    else:
                        this._DummyText = if "" == this._DummyList[9] then "none" else str(this._DummyList[9])
                    graphics.drawString(this._DummyText, round(this._DummyNumber
                      + 30), round(this._DummyNumber2
                      + (33 + 19 * temp)))
                graphics.setFont(getFont(472))
                this._DummyText = str(CustomLists.TowerInfo[floor(9
                  + this._DummyList[0])][0])
                graphics.drawString(
                    this._DummyText,
                    round(this._DummyNumber
                      + 93 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), round(this._DummyNumber2
                      + 9)
                )
        else:
            this._DummyNumber = min(
                768,
                max(
                    5,
                    this._GenINFO[56][floor(this._GenINFO[64])][6].getXCenter()
                    - getScreenX() - 93
                )
            )
            this._DummyNumber2 = min(
                375,
                max(
                    5,
                    this._GenINFO[56][floor(this._GenINFO[64])][6].getYCenter()
                    - getScreenY() - 165
                )
            )
            graphics.setFont(getFont(474))
            graphics.drawString("b", round(this._DummyNumber), round(this._DummyNumber2))
            graphics.setFont(getFont(75))
            i = 0
            while i < 3:
                temp = i
                i += 1
                if temp == 0:
                    this._DummyText = "Tap_to_trash_tower_"
                    this._DummyNumber3 = 0
                elif temp == 1:
                    this._DummyText = "in_return_for_points"
                    this._DummyNumber3 = 0
                else:
                    graphics.setFont(getFont(316))
                    this._DummyText = CommaNotation(this._GenINFO[56][floor(this._GenINFO[64])][11])
                      + "`"
                    this._DummyNumber3 = graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2
                graphics.drawString(this._DummyText, round(this._DummyNumber
                  + (60 + 58 * floor(temp / 2)
                  - this._DummyNumber3)), round(this._DummyNumber2
                  + 35 + (15 * temp + 10 * floor(temp / 2))))
            graphics.setFont(getFont(472))
            this._DummyText = str(CustomLists.TowerInfo[floor(9
              + this._GenINFO[56][floor(this._GenINFO[64])][0])][0])
            graphics.drawString(
                this._DummyText,
                round(this._DummyNumber + 93
                  - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), round(this._DummyNumber2
                  + 9)
            )
```

**Uses:** `2inputs`, `AdjustImgInst`, `ArbitraryCode`, `CommaNotation`, `DropSomething`, `NotateNumber`, `TowerStats`, `WorshipStuff`, `_customEvent_WorshipStuff`, `drawCircle`, `drawString`, `fadeTo`, `getTextWidth`, `getXCenter`, `getYCenter`, `get_alpha`, `get_y`, `giveEXP`, `setFont`  
**Reads:** `CurrentMap`, `CustomLists`, `DummyText2`, `ExpType`, `MenuType`, `MenuType2`, `MonsterHP`, `NodeLength`, `NodeX`, `OptionsListAccount`, `PlayerStuff`, `SceneEvents_n`, `TotemInfo`  

### _event_5

**Inputs:** `graphics`, `t`, `i`

**Tables:** `TDtraits[*][*]`

```python
if this.wrapper.enabled
    and this._GenINFO[8] != -1
    and this._GenINFO[64] != -1
    and this._GenINFO[59] == 0:
    this._DummyList = this._GenINFO[56][floor(this._GenINFO[64])]
    if this._DummyList[5] % 5 == 0
        and len(str(this._DummyList[9])) < floor(this._DummyList[5] / 5):
        this._DummyNumber = min(
            738,
            max(
                5,
                this._GenINFO[56][floor(this._GenINFO[64])][6].getXCenter()
                - getScreenX() - 106
            )
        )
        this._DummyNumber2 = min(
            370,
            max(
                5,
                this._GenINFO[56][floor(this._GenINFO[64])][6].getYCenter()
                - getScreenY() - 167
            )
        )
        graphics.setFont(getFont(474))
        graphics.drawString("a", round(this._DummyNumber), round(this._DummyNumber2))
        graphics.setFont(getFont(75))
        for index in range(2):
            this._DummyNumber3 = index
            this._DummyText = StringTools.replace(
                StringTools.replace(
                    str(CustomLists.TDtraits[floor(this._DummyList[0])][3
                      * index]), "{",
                    str(CustomLists.TDtraits[floor(this._DummyList[0])][1 + 3 * index])
                ), "+", "{"
            )
            this._DummyList2 = []
            this._DummyList2.push(159)
            this._DummyList2.push(14)
            this._DummyList2.push("")
            this._fonty = getFont(75)
            this._DummyList2.push(this._fonty)
            this._DummyList3 = linesofText(this._DummyText, this._DummyList2)
            for index2 in range(len(this._DummyList3)):
                graphics.drawString(str(this._DummyList3[index2]), round(this._DummyNumber
                  + 9), round(this._DummyNumber2
                  + 19 + 14 * index2 + 43 * this._DummyNumber3))
```

**Uses:** `drawString`, `getXCenter`, `getYCenter`, `linesofText`, `push`, `setFont`  
**Reads:** `CustomLists`  

### _event_6

**Tables:** `RANDOlist[6][*]`, `TrapBoxInfo[*]`, `TrapBoxInfo[*][*][0]`, `TrappingInfo`, `TrappingInfo[*][0]`, `TrappingInfo[*][1]`

```python
GetPlayersUsernames_entry = str(save.GetPlayersUsernames[floor(this._GenINFO[83])])
if this.wrapper.enabled and save.OptionsList[18] == 0:
    if (save.MenuType == 0 or save.MenuType == 6 and save.AttackSelected == -1)
        and save.MenuType2 == 0
        and this._UIinventoryOn8[15] == 0:
        if this._UIinventoryOn8[18] == 1
            and (IsXYmouseWithinBounds(0, 120, 0, 60) == 1 and FirebaseStorage.getServerVarLoad("0TwitchLive") == 0 or FirebaseStorage.getServerVarLoad("0TwitchLive") != 0 and IsXYmouseWithinBounds(0, 120, 38, 98) == 1):
            save.MenuType = 0
            save.MenuType2 = 25
        elif this._UIinventoryOn8[18] == 1
            and (IsXYmouseWithinBounds(128, 248, 0, 60) == 1 and FirebaseStorage.getServerVarLoad("0TwitchLive") == 0 or FirebaseStorage.getServerVarLoad("0TwitchLive") != 0 and IsXYmouseWithinBounds(128, 248, 38, 98) == 1):
            save.PixelHelperActor[4].ActorEvents_229._GenInfo[0] = 4
            save.MenuType = 7
    if (save.MenuType == 0 or save.MenuType == 6 and save.AttackSelected == -1)
        and save.MenuType2 == 25
        and this._UIinventoryOn8[15] == 1:
        this._GenINFO[67] = 0
        this._DummyNumber = 10
        this._DummyNumber2 = 50
        if IsXYmouseWithinBounds(this._DummyNumber + -30, this._DummyNumber + 445, this._DummyNumber2 + -10, this._DummyNumber2 + 182) == 1:
            if IsXYmouseWithinBounds(this._DummyNumber, this._DummyNumber + 95, this._DummyNumber2 + -8, this._DummyNumber2 + 42) == 1:
                if getMouseX() < this._DummyNumber + 48:
                    this._GenINFO[33] = max(0, this._GenINFO[33] - 1)
                else:
                    e = this._GenINFO
                    t = this._GenINFO[33] + 1
                    i = save.ItemDefinitionsGET
                    e[33] = min(t, max(i[str(save.EquipmentOrder[1][4])].ID - 1, 0))
            else:
                i = 0
                while i < 6:
                    t = i
                    i += 1
                    if t < len(CustomLists.TrapBoxInfo[floor(this._GenINFO[33])])
                        and IsXYmouseWithinBounds(this._DummyNumber + 135 * (t - 3 * floor(t / 3)), this._DummyNumber + (130 + 135 * (t - 3 * floor(t / 3))), this._DummyNumber2 + 57 + 55 * floor(t / 3), this._DummyNumber2 + 57 + (53 + 55 * floor(t / 3))) == 1:
                        if this._GenINFO[25] != t:
                            this._GenINFO[25] = t
                        else:
                            this._DummyNumber2 = 0
                            i = len(CustomLists.TrappingInfo)
                            for s in range(i):
                                if CustomLists.TrappingInfo[s][0] == save.CurrentMap
                                    and Player("actor")[0].ActorEvents_20._PlayerNode == CustomLists.TrappingInfo[s][1]:
                                    this._DummyNumber2 = 1
                                    break
                            if this._GenINFO[78] != -1:
                                this._DummyNumber2 = 1
                            if this._DummyNumber2 == 1:
                                save.DummyNumber3 = 99
                                if save.GetPlayersUsernames[floor(this._GenINFO[83])] != save.UserInfo[0]:
                                    for index in range(8):
                                        i = save.ItemDefinitionsGET
                                        if index < round(i[str(save.PlayerDATABASE[GetPlayersUsernames_entry].EquipmentOrder[1][4])].ID + TrappingStuffs("NumOfTrapsPlaceable", -33)):
                                            i = save.PlayerDATABASE
                                            if i[GetPlayersUsernames_entry].PldTraps[index][0] == -1:
                                                save.DummyNumber3 = index
                                                break
                                else:
                                    t = 0
                                    while t < len(save.PlacedTraps):
                                        s = t
                                        t += 1
                                        if s < TrappingStuffs("NumOfTrapsPlaceable", 0)
                                            and save.PlacedTraps[s][0] == -1:
                                            save.DummyNumber3 = s
                                            break
                                if save.DummyNumber3 < TrappingStuffs("NumOfTrapsPlaceable", 0)
                                    and save.GetPlayersUsernames[floor(this._GenINFO[83])] == save.UserInfo[0]:
                                    e = true
                                else:
                                    t = save.DummyNumber3
                                    i = save.ItemDefinitionsGET
                                    s = save.PlayerDATABASE
                                    e = GetPlayersUsernames_entry
                                    e = t < round(i[str(s[e].EquipmentOrder[1][4])].ID
                                      + TrappingStuffs("NumOfTrapsPlaceable", -33))
                                        and save.GetPlayersUsernames[floor(this._GenINFO[83])] != save.UserInfo[0]
                                if e:
                                    this._DummyNumber2 = 1
                                    for index2 in range(len(save.PlacedTraps)):
                                        if save.PlacedTraps[index2][0] == save.CurrentMap
                                            and abs(Player("actor")[0].getX() + 24 - save.PlacedTraps[index2][1]) < 80:
                                            if this._GenINFO[78] == -1:
                                                this._GenINFO[67] = 1
                                                this._DummyNumber2 = 0
                                            break
                                    if this._DummyNumber2 == 1:
                                        if save.QuestComplete.Hoggindaz2 == 0:
                                            save.QuestStatus.Hoggindaz2[1] = 1
                                        this._DummyList = []
                                        if this._GenINFO[78] == -1:
                                            this._DummyList.push(save.CurrentMap)
                                            this._DummyList.push(
                                                Player("actor")[0].getX() + 24
                                            )
                                        else:
                                            this._DummyList.push(TrappingStuffs("CurrentMapADJ", save.CurrentMap))
                                            this._DummyList.push(0)
                                        this._DummyList.push(0)
                                        this._DummyList.push(this._GenINFO[27])
                                        this._DummyList.push(TrappingStuffs("TotalQTY", 0))
                                        this._DummyList.push(this._GenINFO[33])
                                        this._DummyList.push(CustomLists.TrapBoxInfo[floor(this._GenINFO[33])][floor(this._GenINFO[25])][0])
                                        this._DummyList.push(TrappingStuffs("TotalEXP", 0))
                                        this._DummyList.push(TrappingStuffs("TotalRareChance", 0))
                                        if save.GetPlayersUsernames[floor(this._GenINFO[83])] != save.UserInfo[0]:
                                            t = save.PlayerDATABASE
                                            t[GetPlayersUsernames_entry].PldTraps[floor(save.DummyNumber3)] = this._DummyList
                                        else:
                                            save.PlacedTraps[floor(save.DummyNumber3)] = this._DummyList
                                        save.OptionsListAccount[363] = 0
                                        this._DummyList.push(2)
                                        if this._GenINFO[78] == -1:
                                            save.DummyText3 = "BoxTrap"
                                            t = Engine.engine
                                            save.DummyNumber5 = save.DummyNumber3
                                            createRecycledActor(
                                                getActorType(358),
                                                Player("actor")[0].getX() + 24,
                                                save.NodeY[floor(Player("actor")[0].ActorEvents_20._PlayerNode)]
                                                  - 75, 0
                                            )
                                            getLastCreatedActor().ActorEvents_358._PersonalLIST[1] = 0
                                            getLastCreatedActor().setCurrentFrame(floor(CustomLists.RANDOlist[6][floor(getLastCreatedActor().ActorEvents_358._PersonalLIST[0])]))
                                            save.BlockMovement = 1
                                            save.MenuType = 0
                                            save.MenuType2 = 0
                        break
        else:
            save.MenuType = 0
            save.MenuType2 = 0
    elif this._UIinventoryOn8[11] == 1:
        this._DummyNumber = max(this._GenINFO[31][0] - 95, 5) - getScreenX()
        this._DummyNumber2 = max(this._GenINFO[31][1] - 80, 5) - getScreenY()
        if IsXYmouseWithinBounds(this._DummyNumber + -20, this._DummyNumber + 174, this._DummyNumber2 + -7, this._DummyNumber2 + 84) == 1:
            if IsXYmouseWithinBounds(this._DummyNumber + -15, this._DummyNumber + 38, this._DummyNumber2 + -3, this._DummyNumber2 + 37) == 1:
                i = 0
                t = getActorsOfType(getActorType(358))
                while i < len(t):
                    s = t[i]
                    i += 1
                    if null != s
                        and not s.dead
                        and not s.recycled
                        and "BoxTrap" == s.getAnimation()
                        and s.ActorEvents_358._PersonalNUM == this._GenINFO[28]:
                        save.WeaponType = 4
                        createRecycledActor(
                            getActorType(198),
                            s.getXCenter(),
                            s.getY() + 40, 0
                        )
                        this._DummyList = []
                        this._DummyList.push(-1)
                        this._DummyList.push(0)
                        this._DummyList.push(0)
                        this._DummyList.push(0)
                        this._DummyList.push(0)
                        this._DummyList.push(0)
                        this._DummyList.push(0)
                        this._DummyList.push(0)
                        this._DummyList.push(0)
                        save.PlacedTraps[floor(s.ActorEvents_358._PersonalNUM)] = this._DummyList
                        recycleActor(s)
                        this._GenINFO[28] = -1
                        break
            elif IsXYmouseWithinBounds(this._DummyNumber + -86, this._DummyNumber + 170, this._DummyNumber2, this._DummyNumber2 + 41) == 1:
                i = 0
                t = getActorsOfType(getActorType(358))
                while i < len(t):
                    s = t[i]
                    i += 1
                    if null != s
                        and not s.dead
                        and not s.recycled
                        and "BoxTrap" == s.getAnimation()
                        and s.ActorEvents_358._PersonalNUM == this._GenINFO[28]
                        and save.PlacedTraps[floor(this._GenINFO[28])][2] >= save.PlacedTraps[floor(this._GenINFO[28])][6]:
                        s.ActorEvents_358._PersonalLIST[1] = 1
                        this._GenINFO[28] = -1
                        break
        else:
            this._GenINFO[28] = -1
```

**Uses:** `IsXYmouseWithinBounds`, `Player`, `TrappingStuffs`, `getAnimation`, `getX`, `getXCenter`, `getY`, `push`, `setCurrentFrame`  
**Reads:** `AttackSelected`, `BlockMovement`, `CurrentMap`, `CustomLists`, `DummyNumber3`, `DummyNumber5`, `DummyText3`, `EquipmentOrder`, `GetPlayersUsernames`, `ItemDefinitionsGET`, `MenuType`, `MenuType2`, `NodeY`, `OptionsList`, `OptionsListAccount`, `PixelHelperActor`, `PlacedTraps`, `PlayerDATABASE`, `QuestComplete`, `QuestStatus`, `UserInfo`, `WeaponType`  

### _event_7

**Inputs:** `graphics`, `t`, `i`

**Tables:** `RANDOlist[7][*]`, `TrapBoxInfo[*]`, `TrapBoxInfo[*][*][*]`, `TrapBoxInfo[*][*][0]`, `TrapBoxInfo[*][*][3]`, `TrappingInfo[*][4]`

```python
PlacedTraps_entry3 = save.PlacedTraps[floor(this._GenINFO[28])][6]
PlacedTraps_entry2 = save.PlacedTraps[floor(this._GenINFO[28])][2]
PlacedTraps_entry = save.PlacedTraps[floor(this._GenINFO[28])][4]
if this.wrapper.enabled:
    if save.MenuType == 0 and save.MenuType2 == 25 and this._UIinventoryOn8[15] == 1:
        this._DummyNumber = 10
        this._DummyNumber2 = 50
        graphics.setFont(getFont(316))
        if skillstats2("TrappingEfficiency") >= CustomLists.TrappingInfo[floor(TrappingStuffs("MapNumToListNum", TrappingStuffs("CurrentMapADJ", save.CurrentMap)))][4]:
            this._DummyText = "Bonus_Critters_From_Efficiency:"
            graphics.drawString(
                this._DummyText,
                round(this._DummyNumber + (210
                  - (graphics.font.getTextWidth(this._DummyText) / Engine.SCALE + 40)
                  / 2)), this._DummyNumber2
                  + 172
            )
            graphics.setFont(getFont(33))
            graphics.drawString(
                NotateNumber(
                    TrappingStuffs(
                        "EfficiencyBonusQTY",
                        TrappingStuffs(
                            "CurrentMapADJ",
                            save.CurrentMap
                        )
                    ), "Big"
                )
                + "%", round(
                    this._DummyNumber + 200
                    + getFont(316).getTextWidth(this._DummyText) / Engine.SCALE / 2
                ), this._DummyNumber2 + 170
            )
        else:
            this._DummyText = CustomLists.TrappingInfo[floor(TrappingStuffs("MapNumToListNum", TrappingStuffs("CurrentMapADJ", save.CurrentMap)))][4]
              + "+_Trapping_Efficiency_required_to_get_bonus_Critters"
            graphics.drawString(
                this._DummyText,
                round(this._DummyNumber + (210
                  - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2)), this._DummyNumber2
                  + 172
            )
        graphics.setFont(getFont(360))
        t = this._GenINFO[33]
        i = save.ItemDefinitionsGET
        s = str(save.EquipmentOrder[1][4])
        if t < max(i[s].ID - 1, 0):
            this._DummyText = ">"
        else:
            this._DummyText = "}"
        graphics.drawString(this._DummyText, round(this._DummyNumber
          + 60), this._DummyNumber2 + 10)
        if this._GenINFO[33] > 0:
            this._DummyText = "<"
        else:
            this._DummyText = "{"
        graphics.drawString(this._DummyText, round(this._DummyNumber
          + 20), this._DummyNumber2 + 10)
        this._DummyText = str(CustomLists.RANDOlist[7][floor(this._GenINFO[33])])
        graphics.drawString(
            this._DummyText,
            round(this._DummyNumber + (172
              - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2)), this._DummyNumber2
              + 14
        )
        this._DummyText = "REWARDS"
        graphics.drawString(this._DummyText, round(this._DummyNumber
          + 313), this._DummyNumber2 + 14)
        graphics.setFont(getFont(318))
        this._DummyText = "'"
        graphics.drawString(this._DummyText, round(this._DummyNumber
          + 380), this._DummyNumber2 + 26)
        graphics.setFont(getFont(33))
        save.DummyNumber = 0
        if save.GetPlayersUsernames[floor(this._GenINFO[83])] != save.UserInfo[0]:
            for r in range(8):
                i = save.PlayerDATABASE
                s = str(save.GetPlayersUsernames[floor(this._GenINFO[83])])
                if i[s].PldTraps[r][0] != -1:
                    s = Engine.engine
                    save.DummyNumber += 1
            t = "Traps_Placed;" + save.DummyNumber
            i = save.ItemDefinitionsGET
            r = save.PlayerDATABASE
            this._DummyText = t + "]" + round(i[str(r[str(save.GetPlayersUsernames[floor(this._GenINFO[83])])].EquipmentOrder[1][4])].ID
              + TrappingStuffs("NumOfTrapsPlaceable", -33))
        else:
            for index in range(len(save.PlacedTraps)):
                if save.PlacedTraps[index][0] != -1:
                    save.DummyNumber += 1
            this._DummyText = "Traps_Placed;"
              + save.DummyNumber + "]" + TrappingStuffs("NumOfTrapsPlaceable", 0)
        graphics.drawString(
            this._DummyText,
            round(this._DummyNumber + (127
              - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2)), this._DummyNumber2
              + 35
        )
        if this._GenINFO[67] == 1:
            graphics.setFont(getFont(74))
            this._DummyText = "$@YOURE_TOO_CLOSE_TO_OTHER_PLACED_TRAPS"
            graphics.drawString(
                this._DummyText,
                round(this._DummyNumber + (209
                  - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2)), this._DummyNumber2
                  + 195
            )
        graphics.setFont(getFont(309))
        this._DummyText = if this._GenINFO[25] == -1 then "0"
            else str(NotateNumber(TrappingStuffs("TotalQTY", 0), "Big"))
        graphics.drawString(
            this._DummyText,
            round(this._DummyNumber + (312
              - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2)), this._DummyNumber2
              + 38
        )
        this._DummyText = if this._GenINFO[25] == -1 then "0"
            else str(NotateNumber(TrappingStuffs("TotalEXP", 0), "Big"))
        graphics.drawString(
            this._DummyText,
            round(this._DummyNumber + (378
              - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE)), this._DummyNumber2
              + 31
        )
        this._DummyNumber3 = 10
        this._DummyNumber2 = 50
        for r in range(len(CustomLists.TrapBoxInfo[floor(this._GenINFO[33])])):
            this._DummyRepeatIndex = r
            s = 0
            while s < 3:
                r = s
                s += 1
                if r == 0:
                    graphics.setFont(getFont(33))
                    this._DummyNumber = CustomLists.TrapBoxInfo[floor(this._GenINFO[33])][floor(this._DummyRepeatIndex)][0]
                    this._DummyText = if this._DummyNumber > 259200 then round(this._DummyNumber
                      / 86400) + "_DAYS" else if this._DummyNumber > 3600 then round(this._DummyNumber
                      / 3600) + "_HOURS" else round(this._DummyNumber
                      / 60) + "_MINS"
                else:
                    graphics.setFont(getFont(75))
                    this._DummyNumber = CustomLists.TrapBoxInfo[floor(this._GenINFO[33])][floor(this._DummyRepeatIndex)][r]
                    if r == 1:
                        this._DummyText = "x" + round(10 * this._DummyNumber)
                          / 10 + "_Qty"
                    elif CustomLists.TrapBoxInfo[floor(this._GenINFO[33])][floor(this._DummyRepeatIndex)][3] == 0:
                        this._DummyText = "x" + round(10 * this._DummyNumber)
                          / 10 + "_Exp"
                    elif CustomLists.TrapBoxInfo[floor(this._GenINFO[33])][floor(this._DummyRepeatIndex)][3] == 1:
                        this._DummyText = "x" + round(10 * this._DummyNumber)
                          / 10 + "_Shiny"
                    else:
                        this._DummyText = "x" + round(10 * this._DummyNumber)
                          / 10 + "_ERROR"
                graphics.drawString(
                    this._DummyText,
                    round(96 + this._DummyNumber3
                      + 135 * (this._DummyRepeatIndex
                      - 3 * floor(this._DummyRepeatIndex / 3))
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), round(65
                      + this._DummyNumber2 + (16
                      * r - 4 * floor(r / 2) + 55
                      * floor(this._DummyRepeatIndex / 3)))
                )
    if this._GenINFO[28] != -1:
        this._DummyNumber = max(this._GenINFO[31][0] - 95, 5) - getScreenX()
        this._DummyNumber2 = max(this._GenINFO[31][1] - 80, 5) - getScreenY()
        if PlacedTraps_entry > 999999:
            this._DummyText = str(NotateNumber(PlacedTraps_entry, "Big"))
        else:
            this._DummyText = str(CommaNotation(PlacedTraps_entry))
        graphics.setFont(getFont(33))
        graphics.drawString(
            this._DummyText,
            round(this._DummyNumber + (66
              - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2)), this._DummyNumber2
              + 29
        )
        AdjustImgInst("width", this._UIinventory8[13], 100
          * floor(120 * min(1, PlacedTraps_entry2 / (PlacedTraps_entry3 + 0.01))))
        if PlacedTraps_entry2 >= PlacedTraps_entry3:
            if this._GenINFO[32] == 1:
                clearFiltersForImage(this._UIinventory8[12])
                this._GenINFO[32] = 0
            graphics.setFont(getFont(137))
            this._DummyText = "Ready_To_Collect"
        else:
            graphics.setFont(getFont(75))
            this._DummyText = str(TimerDisplay(round(max(1, PlacedTraps_entry3 - PlacedTraps_entry2))))
        graphics.drawString(
            this._DummyText,
            round(this._DummyNumber + (96
              - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2)), this._DummyNumber2
              + 50
        )
        graphics.setFont(getFont(251))
        this._DummyText = ceil(
            10
            * min(
                save.PlacedTraps[floor(this._GenINFO[28])][8]
                * (1 + TrappingStuffs("RareBonusOnOpen", 0) / 100)
                / round(1 + prayersReal(3, 1)), 100
            )
        ) / 10 + "%*"
        graphics.drawString(
            this._DummyText,
            round(this._DummyNumber + (126
              - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2)), this._DummyNumber2
              + 33
        )
    if this._UIinventoryOn8[19][0] == 1
        and save.MenuType == 1
        and save.MenuType2TabSelected - 2 == 6
        and save.MenuType2 == 0
        and save.PixelHelperActor[0].ActorEvents_29._UIinventoryOn[195] == 1
        and save.MenuType2TabSelected > 0:
        for index2 in range(len(this._UIinventory8[19])): # walks save.PlacedTraps[0..len(this._UIinventory8[19]) - 1]
            if save.PlacedTraps[index2][0] != -1:
                this._DummyNumber2 = save.PlacedTraps[index2][6]
                  - save.PlacedTraps[index2][2]
                graphics.setFont(getFont(75))
                if this._DummyNumber2 > 172800:
                    this._DummyText = ceil(this._DummyNumber2 / 86400) + "_Days"
                elif this._DummyNumber2 > 7200:
                    this._DummyText = ceil(this._DummyNumber2 / 3600) + "_Hr"
                elif this._DummyNumber2 > 120:
                    this._DummyText = ceil(this._DummyNumber2 / 60) + "_Min"
                elif this._DummyNumber2 > 0:
                    this._DummyText = ceil(this._DummyNumber2) + "_Sec"
                else:
                    graphics.setFont(getFont(137))
                    this._DummyText = "Done"
                graphics.drawString(
                    this._DummyText,
                    round(214 + 58 * (index2 - 4 * floor(index2 / 4))
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 392
                      + 50 * floor(index2 / 4)
                )
```

**Uses:** `AdjustImgInst`, `CommaNotation`, `NotateNumber`, `TimerDisplay`, `TrappingStuffs`, `drawString`, `getTextWidth`, `prayersReal`, `setFont`, `skillstats2`  
**Reads:** `CurrentMap`, `CustomLists`, `DummyNumber`, `EquipmentOrder`, `GetPlayersUsernames`, `ItemDefinitionsGET`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `PixelHelperActor`, `PlacedTraps`, `PlayerDATABASE`, `UserInfo`  

### _event_8

**Tables:** `RefineryInfo[*][12]`

```python
if this.wrapper.enabled
    and save.MenuType == 0
    and save.MenuType2 == 26
    and this._UIinventoryOn8[21] == 1:
    if IsXYmouseWithinBounds(581, 663, 52, 88) == 1:
        if this._GenINFO[38] == 0:
            this._GenINFO[38] = 1
            if this._UIinventoryOn8[25] == 1:
                removeImage(this._UIinventory8[25])
                this._UIinventoryOn8[25] = 0
            for index in range(len(this._UIinventory8[31])):
                if this._UIinventoryOn8[31][index] == 1:
                    removeImage(this._UIinventory8[31][index])
                this._UIinventory8[31][index] = addImgInst("RefRankOverlay"
                  + round(1 + (3 * this._GenINFO[35] + index))
                  + ".png")
                attachImageToActor(this._UIinventory8[31][index], this.actor, 542, 112
                  + 125 * index, 1)
                this._UIinventoryOn8[31][index] = 1
        else:
            this._GenINFO[38] = 0
            if this._UIinventoryOn8[25] == 0:
                attachImageToActor(this._UIinventory8[25], this.actor, 109, 59, 1)
                this._UIinventoryOn8[25] = 1
            for index2 in range(len(this._UIinventory8[31])):
                if this._UIinventoryOn8[31][index2] == 1:
                    removeImage(this._UIinventory8[31][index2])
                    this._UIinventoryOn8[31][index2] = 0
    elif IsXYmouseWithinBounds(56, 922, 0, 45) == 1:
        this._DummyNumber = min(floor((getMouseX() - 56) / 105), 7)
        if this._DummyNumber == 7:
            save.MenuType = 0
            save.MenuType2 = 0
            save.BlockMovement = 1
        elif this._DummyNumber < ResearchStuff("RefineryTabsOwned", 0, 0):
            this._GenINFO[35] = this._DummyNumber
            this._TRIGGEREDtext = "bacdefg"
            this._customEvent_RefineryStuff()
            this._GenINFO[37] = this._GenINFO[35]
    elif IsXYmouseWithinBounds(44, 92, 102, 454) == 1:
        for index3 in range(3):
            if IsXYmouseWithinBounds(44, 88, 102 + 125 * index3, 125 * index3 + 208) == 1
                and save.Refinery[0][0] > index3 + 3 * this._GenINFO[35]:
                if index3 == 0 and save.QuestComplete.Hoggindaz1 == 0:
                    save.QuestStatus.Hoggindaz1[0] = 1
                clearFiltersForImage(this._UIinventory8[29][index3])
                clearFiltersForImage(this._UIinventory8[32][index3])
                if save.Refinery[floor(3 + (3 * this._GenINFO[35] + index3))][3] == 1:
                    save.Refinery[floor(3 + (3 * this._GenINFO[35] + index3))][3] = 0
                    moveImageTo(this._UIinventory8[29][index3], 55, round(162
                      + 125 * index3), 0.2, Easing.quadOut)
                else:
                    save.Refinery[floor(3 + (3 * this._GenINFO[35] + index3))][3] = 1
                    setFilterForImage(
                        this._UIinventory8[29][index3],
                        createHueFilter(147)
                    )
                    setFilterForImage(
                        this._UIinventory8[32][index3],
                        createHueFilter(147)
                    )
                    moveImageTo(this._UIinventory8[29][index3], 55, round(116
                      + 125 * index3), 0.2, Easing.quadOut)
                break
    elif IsXYmouseWithinBounds(629, 720, 112, 461) == 1:
        if this._GenINFO[38] == 0:
            e = 0
            while e < 3:
                s = e++
                this._DummyRepeatIndex = s
                if IsXYmouseWithinBounds(629, 705, 112 + 125 * s, 125 * s + 162) == 1:
                    if "Blank" in save.Refinery[1]
                        or CustomLists.RefineryInfo[floor(s + 3 * this._GenINFO[35])][12] in save.Refinery[1]:
                        if not (Refinery("RewardPct", save.Refinery[floor(3 + (3 * this._GenINFO[35] + s))][0]) < 1):
                            if save.Refinery[floor(3 + (3 * this._GenINFO[35] + s))][0] >= Refinery("PowerCAP", save.Refinery[floor(3 + (3 * this._GenINFO[35] + s))][1]):
                                save.Refinery[floor(3
                                  + (3 * this._GenINFO[35]
                                  + s))][1] = round(save.Refinery[floor(3
                                  + (3 * this._GenINFO[35] + s))][1]
                                  + 1)
                            for index4 in range(8):
                                if save.Refinery[1][index4] == CustomLists.RefineryInfo[floor(this._DummyRepeatIndex + 3 * this._GenINFO[35])][12]:
                                    save.Refinery[2][index4] += Refinery("RewardPct", save.Refinery[floor(3
                                      + (3 * this._GenINFO[35] + this._DummyRepeatIndex))][0])
                                    TaskProgress(
                                        2, 0, "add",
                                        Refinery(
                                            "RewardPct",
                                            save.Refinery[floor(3
                                              + (3 * this._GenINFO[35]
                                              + this._DummyRepeatIndex))][0]
                                        )
                                    )
                                    if save.Tasks[5][2] == 13:
                                        TaskProgress(2, 8, "add", 1)
                                    break
                                if index4 == 7:
                                    for index5 in range(8):
                                        if "Blank" == save.Refinery[1][index5]:
                                            save.Refinery[1][index5] = CustomLists.RefineryInfo[floor(3
                                              * this._GenINFO[35]
                                              + this._DummyRepeatIndex)][12]
                                            save.Refinery[2][index5] = Refinery("RewardPct", save.Refinery[floor(3
                                              + (3 * this._GenINFO[35] + this._DummyRepeatIndex))][0])
                                            TaskProgress(
                                                2, 0, "add",
                                                Refinery(
                                                    "RewardPct",
                                                    save.Refinery[floor(3
                                                      + (3 * this._GenINFO[35]
                                                      + this._DummyRepeatIndex))][0]
                                                )
                                            )
                                            if save.Tasks[5][2] == 13:
                                                TaskProgress(2, 8, "add", 1)
                                            this._TRIGGEREDtext = "g"
                                            this._customEvent_RefineryStuff()
                                            break
                            save.Refinery[floor(3 + (3 * this._GenINFO[35] + s))][0] = 0
                            this._TRIGGEREDtext = "z"
                            this._customEvent_RefineryStuff()
                        this._TRIGGEREDtext = "ef"
                        this._customEvent_RefineryStuff()
                        break
                elif s == 2:
                    for index6 in range(3):
                        if IsXYmouseWithinBounds(654, 717, 164 + 125 * index6, 125 * index6 + 259) == 1:
                            if save.Refinery[floor(3 + (3 * this._GenINFO[35] + index6))][4] == 0:
                                save.Refinery[floor(3
                                  + (3 * this._GenINFO[35] + index6))][4] = 0.01
                            else:
                                save.Refinery[floor(3
                                  + (3 * this._GenINFO[35] + index6))][4] = 0
    elif IsXYmouseWithinBounds(764, 882, 404, 449) == 1:
        for index7 in range(8):
            if "Blank" != save.Refinery[1][index7]
                and save.Refinery[2][index7] >= 1
                and (save.Refinery[1][index7] in save.ChestOrder or "Blank" in save.ChestOrder):
                save.DummyText2 = "YESputInChest8910nocap"
                save.DummyText2 = str(GiveItem(str(save.Refinery[1][index7]), save.Refinery[2][index7]))
                save.Refinery[1][index7] = "Blank"
                save.Refinery[2][index7] = 0
        this._TRIGGEREDtext = "z"
        this._customEvent_RefineryStuff()
        this._TRIGGEREDtext = "e"
        this._customEvent_RefineryStuff()
    elif IsXYmouseWithinBounds(342, 442, 120, 435) == 1:
        for index8 in range(3):
            if IsXYmouseWithinBounds(347, 441, 125 + 125 * index8, 44 + 125 * index8 + 125) == 1
                and save.Refinery[0][0] == round(index8 + 3 * this._GenINFO[35]):
                i = save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED
                if i[("Refinery" + round(index8 + 3 * this._GenINFO[35]))] >= this._GenINFO[69][floor(1 + (index8 + 3 * this._GenINFO[35]))]:
                    removeitems("Refinery" + round(index8
                      + 3 * this._GenINFO[35]), this._GenINFO[69][floor(1
                      + (index8 + 3 * this._GenINFO[35]))], "Storage")
                    save.Refinery[0][0] = round(save.Refinery[0][0] + 1)
                    this._TRIGGEREDtext = "bacdefg"
                    this._customEvent_RefineryStuff()
                    this._TRIGGEREDtext = "z"
                    this._customEvent_RefineryStuff()
```

**Uses:** `GiveItem`, `IsXYmouseWithinBounds`, `Refinery`, `ResearchStuff`, `TaskProgress`, `_customEvent_RefineryStuff`, `addImgInst`, `removeitems`  
**Reads:** `BlockMovement`, `ChestOrder`, `CustomLists`, `DummyText2`, `MenuType`, `MenuType2`, `PixelHelperActor`, `QuestComplete`, `QuestStatus`, `Refinery`, `Tasks`  

### _event_9

**Inputs:** `graphics`, `t`, `i`

**Tables:** `RefineryInfo[*]`, `RefineryInfo[*][*]`

```python
if this.wrapper.enabled
    and save.MenuType == 0
    and save.MenuType2 == 26
    and this._UIinventoryOn8[21] == 1:
    for i in range(18):
        if save.Refinery[0][0] > floor(i / 6) + 3 * this._GenINFO[35]
            and "Blank" != CustomLists.RefineryInfo[floor(floor(i / 6) + 3 * this._GenINFO[35])][i - 6 * floor(i / 6)]:
            graphics.setFont(getFont(33))
            s = save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED
            this._DummyNumber = s[str(CustomLists.RefineryInfo[floor(floor(i / 6)
              + 3 * this._GenINFO[35])][i
              - 6 * floor(i / 6)])]
            if "Refinery" in str(CustomLists.RefineryInfo[floor(floor(i / 6) + 3 * this._GenINFO[35])][i - 6 * floor(i / 6)]):
                s = Engine.engine
                save.DummyText2 = "SaltySpitoon_"
                  + round((3 * this._GenINFO[35]) + floor(i / 6))
            this._DummyNumber3 = Refinery(
                "CostsMulti",
                save.Refinery[floor(3 + (3 * this._GenINFO[35] + floor(i / 6)))][1]
            )
                * CustomLists.RefineryInfo[floor(floor(i / 6)
                  + 3 * this._GenINFO[35])][i
                  - 6 * floor(i / 6) + 6]
            save.DummyText2 = "no"
            if this._DummyNumber < this._DummyNumber3:
                graphics.setFont(getFont(74))
            this._DummyText = str(NotateNumber(this._DummyNumber, "Big"))
            this._DummyNumber = round(32
              * (floor(i / 3) - 2 * floor(i / 6))
              + 126 * (i - 3 * floor(i / 3))
              + 162)
            this._DummyNumber2 = round(118
              + 41 * (floor(i / 3) - 2 * floor(i / 6))
              + 125 * floor(i / 6))
            graphics.drawString(this._DummyText, this._DummyNumber, this._DummyNumber2)
            graphics.setFont(getFont(33))
            this._DummyText = str(NotateNumber(this._DummyNumber3, "Big"))
            this._DummyNumber = round(32
              * (floor(i / 3) - 2 * floor(i / 6))
              + 126 * (i - 3 * floor(i / 3))
              + 182)
            this._DummyNumber2 = round(132
              + 41 * (floor(i / 3) - 2 * floor(i / 6))
              + 125 * floor(i / 6))
            graphics.drawString(this._DummyText, this._DummyNumber, this._DummyNumber2)
    graphics.setFont(getFont(220))
    for i in range(3):
        if save.Refinery[0][0] > i + 3 * this._GenINFO[35]:
            if save.Refinery[floor(3 + (3 * this._GenINFO[35] + i))][3] == 1:
                this._DummyText = ";"
            else:
                this._DummyText = "'"
            graphics.drawString(this._DummyText, 51, round(94 + 125 * i))
    if this._GenINFO[38] == 0:
        graphics.setFont(getFont(75))
        graphics.drawString(
            str(TimerDisplay(max(0, Refinery("CycleInitialTime", this._GenINFO[35])
              - save.Refinery[0][floor(this._GenINFO[35] + 1)]))), 377, 64
        )
        graphics.setFont(getFont(80))
        for i in range(3):
            if save.Refinery[0][0] > i + 3 * this._GenINFO[35]:
                if save.Refinery[floor(3 + (3 * this._GenINFO[35] + i))][0] + Refinery("PowerPerCycle", save.Refinery[floor(3 + (3 * this._GenINFO[35] + i))][1]) > Refinery("PowerCAP", save.Refinery[floor(3 + (3 * this._GenINFO[35] + i))][1]):
                    save.Refinery[floor(3 + (3
                      * this._GenINFO[35] + i))][0] = Refinery("PowerCAP", save.Refinery[floor(3
                      + (3 * this._GenINFO[35] + i))][1])
                this._DummyText = NotateNumber(save.Refinery[floor(3 + (3 * this._GenINFO[35] + i))][0], "Whole")
                  + ("/" + NotateNumber(Refinery("PowerCAP", save.Refinery[floor(3 + (3 * this._GenINFO[35] + i))][1]), "Whole"))
                this._DummyNumber = 589
                this._DummyNumber2 = round(135 + 125 * i)
                graphics.setFont(getFont(80))
                graphics.drawString(
                    this._DummyText,
                    round(this._DummyNumber
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), this._DummyNumber2
                )
                if save.Refinery[floor(3 + (3 * this._GenINFO[35] + i))][0] >= Refinery("PowerCAP", save.Refinery[floor(3 + (3 * this._GenINFO[35] + i))][1]):
                    graphics.setFont(getFont(319))
                    graphics.drawString(
                        "RANK@UP",
                        round(666 - graphics.font.getTextWidth("RANK@UP")
                          / Engine.SCALE / 2), this._DummyNumber2
                          + 1
                    )
        graphics.setFont(getFont(319))
        for i in range(3):
            if save.Refinery[0][0] > i + 3 * this._GenINFO[35]:
                this._DummyNumber = Refinery("FuelCalc", 3 * this._GenINFO[35] + i)
                this._DummyText = if this._DummyNumber > 86400 then ceil(this._DummyNumber / 8640)
                  / 10 + "_DAYS" else if this._DummyNumber > 7200 then ceil(this._DummyNumber / 3600)
                  + "_HOURS" else if this._DummyNumber > 0 then ceil(this._DummyNumber / 60)
                  + "_MINS" else "EMPTY"
                if i == 0 and save.QuestComplete.Hoggindaz1 == 0:
                    save.QuestStatus.Hoggindaz1[1] = ceil(this._DummyNumber / 3600)
                this._DummyNumber = 614
                this._DummyNumber2 = round(160 + 125 * i)
                graphics.drawString(this._DummyText, this._DummyNumber, this._DummyNumber2)
        graphics.setFont(getFont(322))
        for i in range(3):
            if save.Refinery[0][0] > i + 3 * this._GenINFO[35]:
                if save.Refinery[floor(3 + (3 * this._GenINFO[35] + i))][4] > 0:
                    this._DummyText = "ON"
                else:
                    this._DummyText = "OFF"
                this._DummyNumber = 648
                this._DummyNumber2 = round(177 + 125 * i)
                graphics.drawString(
                    this._DummyText,
                    round(this._DummyNumber
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), this._DummyNumber2
                )
        for i in range(3):
            if save.Refinery[0][0] > i + 3 * this._GenINFO[35]
                and Refinery("RewardPct", save.Refinery[floor(3 + (3 * this._GenINFO[35] + i))][0]) < 1:
                graphics.setFont(getFont(318))
                graphics.drawString("/", 636, 116 + 125 * i)
    else:
        graphics.setFont(getFont(318))
        graphics.drawString(",", 628, 62)
        graphics.setFont(getFont(75))
        this._DummyText = "Refine_at_max_POWER_to_Rank_Up_a_refinery_slot!"
        graphics.drawString(
            this._DummyText,
            round(313 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 63
        )
        graphics.setFont(getFont(319))
        this._DummyNumber = 295 - getFont(75).getTextWidth(this._DummyText)
          / Engine.SCALE / 2
        graphics.drawString("*", round(this._DummyNumber), 63)
        this._DummyNumber = 314 + getFont(75).getTextWidth(this._DummyText)
          / Engine.SCALE / 2
        graphics.drawString("*", round(this._DummyNumber), 63)
        for index in range(3):
            if save.Refinery[0][0] > index + 3 * this._GenINFO[35]:
                this._DummyRepeatIndex = index
                graphics.setFont(getFont(319))
                this._DummyNumber = save.Refinery[floor(3
                  + (3 * this._GenINFO[35] + index))][1]
                this._DummyText = "RANK_" + this._DummyNumber
                graphics.drawString(this._DummyText, 591, round(119 + 125 * index))
                this._DummyNumber4 = graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE
                for index2 in range(floor(this._DummyNumber - (4 * floor(max(0, this._DummyNumber) / 5) + 19 * floor(max(0, this._DummyNumber) / 100)))):
                    if index2 < floor(this._DummyNumber / 100):
                        graphics.setFont(getFont(564))
                    elif index2 < floor(this._DummyNumber / 5) - 19 * floor(this._DummyNumber / 100):
                        graphics.setFont(getFont(324))
                    else:
                        graphics.setFont(getFont(319))
                    graphics.drawString("*", 590
                      + this._DummyNumber4 + index2
                      * min(10, 32 / max(this._DummyNumber
                      - (4 * floor(this._DummyNumber / 5) + 19 * floor(this._DummyNumber / 100))
                      - 1, 1)), round(119 + 125
                      * this._DummyRepeatIndex))
                graphics.setFont(getFont(75))
                this._DummyText = Refinery("CostsMulti", this._DummyNumber) + "x"
                graphics.drawString(this._DummyText, 664, round(138 + 125 * index))
                if Refinery("CapMulti", this._DummyNumber) < 10000:
                    this._DummyText = Refinery("CapMulti", this._DummyNumber) + "x"
                else:
                    this._DummyText = NotateNumber(
                        Refinery("CapMulti", this._DummyNumber), "Big"
                    ) + "x"
                graphics.drawString(this._DummyText, 632, round(157 + 125 * index))
                this._DummyText = Refinery("PowerPerCycle", this._DummyNumber) + "x"
                graphics.drawString(this._DummyText, 666, round(176 + 125 * index))
    for i in range(8):
        if "Blank" != save.Refinery[1][i] and save.Refinery[2][i] != 0:
            graphics.setFont(getFont(33))
            this._DummyText = str(save.Refinery[2][i])
            graphics.drawString(
                this._DummyText,
                round(813 + 78 * (i - 2 * floor(i / 2))
                  - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE), 157 + 78
                  * floor(i / 2)
            )
    for i in range(3):
        if save.Refinery[0][0] <= i + 3 * this._GenINFO[35]:
            graphics.setFont(getFont(484))
            graphics.drawString("-=", 46, round(82 + 125 * i))
            s = save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED
            this._DummyNumber3 = s[("Refinery" + round(i + 3 * this._GenINFO[35]))]
            this._DummyNumber4 = this._GenINFO[69][floor(1
              + (i + 3 * this._GenINFO[35]))]
            if this._DummyNumber3 >= this._DummyNumber4:
                graphics.setFont(getFont(33))
            else:
                graphics.drawString("\\", 347, round(125 + 125 * i))
                graphics.setFont(getFont(74))
            graphics.drawString(NotateNumber(this._DummyNumber3, "Big")
              + "]" + NotateNumber(this._DummyNumber4, "Big"), 247, round(148
              + 125 * i))
    if save.Tasks[0][2][0] < 6:
        graphics.setFont(getFont(101))
        graphics.drawString("ab", 28, 207)
```

**Uses:** `NotateNumber`, `Refinery`, `TimerDisplay`, `drawString`, `getTextWidth`, `setFont`  
**Reads:** `CustomLists`, `DummyText2`, `MenuType`, `MenuType2`, `PixelHelperActor`, `QuestComplete`, `QuestStatus`, `Refinery`, `Tasks`  

### _event_Trapping

**Inputs:** `e`

**Tables:** `TrappingInfo`, `TrappingInfo[*][0]`, `TrappingInfo[*][1]`, `TrappingInfo[*][2]`

```python
if this.wrapper.enabled:
    if save.MenuType == 0 and save.MenuType2 == 25 and this._UIinventoryOn8[15] == 0:
        this._DummyNumber2 = 0
        for index in range(len(CustomLists.TrappingInfo)):
            if save.OptionsListAccount[47] > index
                and CustomLists.TrappingInfo[index][0] == save.CurrentMap
                and Player("actor")[0].ActorEvents_20._PlayerNode == CustomLists.TrappingInfo[index][1]
                and RunCodeOfTypeXforThingY("KillroyRoom", "0") == 0:
                this._DummyNumber2 = 1
        if this._GenINFO[78] != -1:
            this._DummyNumber2 = 1
        if this._DummyNumber2 == 1:
            this._TRIGGEREDtext = "a"
            this._customEvent_TrapStuff()
        else:
            save.MenuType2 = 0
    if save.MenuType == 0 and save.MenuType2 == 25 and this._UIinventoryOn8[15] == 1:
        if this._GenINFO[25] != this._GenINFO[26]:
            clearFiltersForImage(this._UIinventory8[16][0])
            if this._GenINFO[25] == 0:
                setFilterForImage(
                    this._UIinventory8[16][0],
                    createBrightnessFilter(20)
                )
            clearFiltersForImage(this._UIinventory8[16][1])
            if this._GenINFO[25] == 1:
                setFilterForImage(
                    this._UIinventory8[16][1],
                    createBrightnessFilter(20)
                )
            clearFiltersForImage(this._UIinventory8[16][2])
            if this._GenINFO[25] == 2:
                setFilterForImage(
                    this._UIinventory8[16][2],
                    createBrightnessFilter(20)
                )
            clearFiltersForImage(this._UIinventory8[16][3])
            if this._GenINFO[25] == 3:
                setFilterForImage(
                    this._UIinventory8[16][3],
                    createBrightnessFilter(20)
                )
            clearFiltersForImage(this._UIinventory8[16][4])
            if this._GenINFO[25] == 4:
                setFilterForImage(
                    this._UIinventory8[16][4],
                    createBrightnessFilter(20)
                )
            clearFiltersForImage(this._UIinventory8[16][5])
            if this._GenINFO[25] == 5:
                setFilterForImage(
                    this._UIinventory8[16][5],
                    createBrightnessFilter(20)
                )
            this._GenINFO[26] = this._GenINFO[25]
        if this._GenINFO[33] != this._GenINFO[34]:
            this._GenINFO[34] = this._GenINFO[33]
            this._TRIGGEREDtext = "ba"
            this._customEvent_TrapStuff()
    if save.MenuType2 != 25 and this._UIinventoryOn8[15] == 1:
        this._TRIGGEREDtext = "b"
        this._customEvent_TrapStuff()
    if this._GenINFO[28] != this._GenINFO[29]:
        this._GenINFO[29] = this._GenINFO[28]
        this._DummyRepeatIndex = 11
        if this._UIinventoryOn8[floor(this._DummyRepeatIndex)] == 1:
            removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)])
            this._UIinventoryOn8[floor(this._DummyRepeatIndex)] = 0
        this._DummyRepeatIndex = 12
        if this._UIinventoryOn8[floor(this._DummyRepeatIndex)] == 1:
            removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)])
            this._UIinventoryOn8[floor(this._DummyRepeatIndex)] = 0
        this._DummyRepeatIndex = 13
        if this._UIinventoryOn8[floor(this._DummyRepeatIndex)] == 1:
            removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)])
            this._UIinventoryOn8[floor(this._DummyRepeatIndex)] = 0
        this._DummyRepeatIndex = 14
        if this._UIinventoryOn8[floor(this._DummyRepeatIndex)] == 1:
            removeImage(this._UIinventory8[floor(this._DummyRepeatIndex)])
            this._UIinventoryOn8[floor(this._DummyRepeatIndex)] = 0
        if this._GenINFO[28] != -1:
            this._DummyNumber = max(this._GenINFO[31][0] - 95, 5)
            this._DummyNumber2 = max(this._GenINFO[31][1] - 80, 5)
            attachImageToActor(
                this._UIinventory8[11],
                save.OriginPixelActor[2], floor(this._DummyNumber), floor(this._DummyNumber2), 1
            )
            this._UIinventoryOn8[11] = 1
            attachImageToActor(
                this._UIinventory8[12],
                save.OriginPixelActor[2], floor(this._DummyNumber
                  + 96), floor(this._DummyNumber2
                  + 7), 1
            )
            this._UIinventoryOn8[12] = 1
            attachImageToActor(
                this._UIinventory8[13],
                save.OriginPixelActor[2], floor(this._DummyNumber
                  + 36), floor(this._DummyNumber2
                  + 67), 1
            )
            this._UIinventoryOn8[13] = 1
            attachImageToActor(
                this._UIinventory8[14],
                save.OriginPixelActor[2], floor(this._DummyNumber
                  + 33), floor(this._DummyNumber2
                  + 3), 1
            )
            this._UIinventoryOn8[14] = 1
            this._GenINFO[32] = 0
            if save.PlacedTraps[floor(this._GenINFO[28])][2] > 0:
                setFilterForImage(
                    this._UIinventory8[12],
                    createBrightnessFilter(-40)
                )
                this._GenINFO[32] = 1
    if this._UIinventoryOn8[19][0] == 0
        and save.MenuType == 1
        and save.MenuType2TabSelected - 2 == 6
        and save.MenuType2 == 0
        and save.PixelHelperActor[0].ActorEvents_29._UIinventoryOn[195] == 1
        and save.MenuType2TabSelected > 0:
        for index2 in range(len(this._UIinventory8[19])): # walks save.PlacedTraps[0..len(this._UIinventory8[19]) - 1]
            if save.PlacedTraps[index2][0] == -1:
                if index2 < save.ItemDefinitionsGET[str(save.EquipmentOrder[1][4])].ID:
                    this._UIinventory8[19][index2] = addImgInst("CritterBox1.png")
                else:
                    this._UIinventory8[19][index2] = addImgInst("CritterBox0.png")
            else:
                this._UIinventory8[19][index2] = addImgInst(CustomLists.TrappingInfo[floor(TrappingStuffs("MapNumToListNum", save.PlacedTraps[index2][0]))][2]
                  + "_x1.png")
            attachImageToActor(this._UIinventory8[19][index2], this.actor, 196
              + 58 * (index2 - 4 * floor(index2 / 4)), 359
              + 50 * floor(index2 / 4), 1)
            this._UIinventoryOn8[19][index2] = 1
    if this._UIinventoryOn8[19][0] == 1
        and not (save.MenuType2TabSelected - 2 == 6 and save.MenuType2 == 0 and save.PixelHelperActor[0].ActorEvents_29._UIinventoryOn[195] == 1 and save.MenuType2TabSelected > 0):
        for index3 in range(len(this._UIinventory8[19])):
            if this._UIinventoryOn8[19][index3] == 1:
                removeImage(this._UIinventory8[19][index3])
                this._UIinventoryOn8[19][index3] = 0
```

**Uses:** `Player`, `RunCodeOfTypeXforThingY`, `TrappingStuffs`, `_customEvent_TrapStuff`, `addImgInst`  
**Reads:** `CurrentMap`, `CustomLists`, `EquipmentOrder`, `ItemDefinitionsGET`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `OptionsListAccount`, `OriginPixelActor`, `PixelHelperActor`, `PlacedTraps`  

### init

**Tables:** `RANDOlist[9][*]`, `SSignInfoUI[*][0]`, `StarSigns[*][0]`, `TrappingInfo`, `TrappingInfo[*][0]`, `TrappingInfo[*][1]`, `TrappingInfo[*][2]`, `WorshipNODESnETC[*][0]`, `WorshipNODESnETC[*][0][*]`, `WorshipNODESnETC[*][1]`, `WorshipNODESnETC[*][1][*]`

```python
this.actor.anchorToScreen()
save.PixelHelperActor[7] = this.actor
if "," not in str(save.PersonalValuesMap.StarSign):
    t = save.PersonalValuesMap
    t.StarSign = save.PersonalValuesMap.StarSign + ","
createRecycledActor(
    getActorType(481), 0, 0, 0
)
this._YoffTDsave = -1
this._WorshipRewardMulti = 1
this._GenINFO = []
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._DummyList = []
for n in range(64):
    this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(str(save.PersonalValuesMap.StarSign).split(","))
this._GenINFO[5].splice(round(len(this._GenINFO[5]) - 1), 1)
t = save.StarSignsUnlocked
if "Chronus_Cosmos" in save.StarSignsUnlocked and len(this._GenINFO[5]) == 1:
    this._GenINFO[5].push("temp")
    t = save.PersonalValuesMap
    t.StarSign = save.PersonalValuesMap.StarSign + "temp,"
t = save.StarSignsUnlocked
if "Hydron_Cosmos" in save.StarSignsUnlocked and len(this._GenINFO[5]) == 2:
    this._GenINFO[5].push("temp")
    t = save.PersonalValuesMap
    t.StarSign = save.PersonalValuesMap.StarSign + "temp,"
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(-1)
this._GenINFO.push(30)
this._GenINFO.push(1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DummyList = []
if save.CurrentMap == 100:
    this._DummyList.push(1)
else:
    for index in range(len(CustomLists.WorshipNODESnETC[floor(WorshipStuff("TrialType", save.CurrentMap))][0])):
        this._DummyList.push(CustomLists.WorshipNODESnETC[floor(WorshipStuff("TrialType", save.CurrentMap))][0][index])
this._GenINFO.push(this._DummyList)
this._DummyList = []
if save.CurrentMap == 100:
    this._DummyList.push(1)
else:
    for index2 in range(len(CustomLists.WorshipNODESnETC[floor(WorshipStuff("TrialType", save.CurrentMap))][1])):
        this._DummyList.push(CustomLists.WorshipNODESnETC[floor(WorshipStuff("TrialType", save.CurrentMap))][1][index2])
this._GenINFO.push(this._DummyList)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._DummyList = []
this._DummyList.push(WorshipStuff("TotemHPtotal", 0))
this._DummyList.push(this._DummyList[0])
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push("Blank")
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push("Blank")
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push("None")
t = save.PlayerDATABASE
t = keys(t)
i = len(t)
n = 0
while n < i:
    s = t[n++]
    if (save.PlayerDATABASE[str(s)].CharacterClass == 32 or save.PlayerDATABASE[str(s)].CharacterClass == 34 or save.PlayerDATABASE[str(s)].CharacterClass == 35)
        and this._GenINFO[47] < save.PlayerDATABASE[str(s)].Lv0[0]:
        this._GenINFO[47] = save.PlayerDATABASE[str(s)].Lv0[0]
        this._GenINFO[48] = s
this._GenINFO.push(0)
for n in range(8):
    if this._GenINFO[47] >= CustomLists.RANDOlist[9][n]:
        this._GenINFO[49] = n + 1
this._GenINFO[49] = round(this._GenINFO[49] + save.GemItemsPurchased[114])
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._DummyList = []
this._DummyList.push("Null")
this._DummyList.push("Zoomo")
this._DummyList.push("Normo")
this._DummyList.push("Largo")
this._DummyList.push("Gigao")
this._GenINFO.push(this._DummyList)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[60].push(0)
this._GenINFO[60].push(0)
this._GenINFO[60].push(0)
this._GenINFO[60].push(0)
this._GenINFO[60].push(0)
this._GenINFO[60].push(0)
this._GenINFO[60].push(0)
this._GenINFO[60].push(0)
this._GenINFO[60].push(0)
this._GenINFO.push([])
this._GenINFO[61].push(0)
this._GenINFO[61].push(0)
this._GenINFO[61].push(0)
this._GenINFO[61].push(0)
this._GenINFO[61].push(0)
this._GenINFO[61].push(0)
this._GenINFO[61].push(0)
this._GenINFO[61].push(0)
this._GenINFO[61].push(0)
this._GenINFO.push(30)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
runLater(1000, this.actor) given t:
    t = CustomMaps.WorshipMapType
    if str(save.CurrentMap) in CustomMaps.WorshipMapType:
        this._TRIGGEREDtext = "h"
        this._customEvent_WorshipStuff()
this._DummyList = []
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(40)
this._DummyList.push(150)
this._DummyList.push(300)
this._DummyList.push(500)
this._DummyList.push(750)
this._DummyList.push(10000)
this._DummyList.push(100000)
this._DummyList.push(1000000)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(0)
for n in range(12): # walks save.PrayersActive[0..11]
    if save.PrayersActive[n] != -1:
        this._GenINFO[70] += 1
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(1)
this._DummyNumber2 = 0
for n in range(64):
    t = save.StarSignsUnlocked
    if str(CustomLists.StarSigns[floor(CustomLists.SSignInfoUI[n][0])][0]) in save.StarSignsUnlocked
        or n == 0:
        this._DummyNumber2 += 1
if this._DummyNumber2 > 23:
    this._GenINFO[77] = 2
if this._DummyNumber2 > 57:
    this._GenINFO[77] = 3
this._GenINFO.push(-1)
this._GenINFO.push(754)
this._GenINFO.push(101)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(save.GetPlayersUsernames.indexOf(save.UserInfo[0]))
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(WorshipStuff("TrialType", save.CurrentMap))
this._GenINFO.push(0)
this._GenINFO.push(1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DummyList = []
this._DummyList2 = []
this._UIinventory8 = []
this._UIinventoryOn8 = []
this._UIinventory8.push(addImgInst("SignBG1.png"))
this._UIinventoryOn8.push(0)
this._DummyList = []
this._DummyList2 = []
for n in range(68):
    this._DummyList.push(addImgInst("SignStar0a.png"))
    this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._UIinventory8.push(addImgInst("SignBox1.png"))
this._UIinventoryOn8.push(0)
this._UIinventoryOn8.push(0)
this._UIinventory8.push(addImgInst("StarTitle1.png"))
this._UIinventory8.push(addImgInst("WorshipBG.png"))
this._UIinventoryOn8.push(0)
this._UIinventory8.push(addImgInst("WorshipTop0.png"))
this._UIinventoryOn8.push(0)
this._UIinventory8.push(addImgInst("Soul"
  + round(1 + WorshipStuff("TrialType", save.CurrentMap))
  + "_x1.png"))
this._UIinventoryOn8.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("WorshipButton0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("WorshipButton1.png"))
this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._UIinventory8.push(addImgInst("WorshipBattleBg.png"))
this._UIinventoryOn8.push(0)
this._UIinventory8.push(addImgInst("WorshipBattleHeart.png"))
this._UIinventoryOn8.push(0)
this._UIinventory8.push(addImgInst("WorshipHPbar.png"))
this._UIinventoryOn8.push(0)
this._UIinventory8.push(addImgInst("TrapBG.png"))
this._UIinventoryOn8.push(0)
this._UIinventory8.push(addImgInst("TrapBtn.png"))
this._UIinventoryOn8.push(0)
this._UIinventory8.push(addImgInst("TrapBar.png"))
this._UIinventoryOn8.push(0)
this._UIinventory8.push(addImgInst("Blank.png"))
this._UIinventoryOn8.push(0)
this._UIinventory8.push(addImgInst("TrapSelBG.png"))
this._UIinventoryOn8.push(0)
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
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._UIinventory8.push(addImgInst("Blank.png"))
this._UIinventoryOn8.push(0)
for n in range(len(CustomLists.TrappingInfo)):
    if CustomLists.TrappingInfo[n][0] == save.CurrentMap:
        this._GenINFO[27] = CustomLists.TrappingInfo[n][2]
this._UIinventory8[14] = addImgInst(this._GenINFO[27] + "_x1.png")
this._UIinventory8[17] = addImgInst(this._GenINFO[27] + "_x1.png")
this._UIinventory8.push(addImgInst("TrapPlace.png"))
this._UIinventoryOn8.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("CritterBox0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CritterBox0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CritterBox0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CritterBox0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CritterBox0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CritterBox0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CritterBox0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CritterBox0.png"))
this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._UIinventory8.push(addImgInst("RefBG.png"))
this._UIinventoryOn8.push(0)
this._UIinventory8.push(addImgInst("RefFG.png"))
this._UIinventoryOn8.push(0)
this._DummyList = []
this._DummyList2 = []
for n in range(18):
    this._DummyList.push(addImgInst("RefSlot0.png"))
    this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("RefSlotBG1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("RefSlotBG2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("RefSlotBG3.png"))
this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._UIinventory8.push(addImgInst("RefTitle1.png"))
this._UIinventoryOn8.push(0)
this._DummyList = []
this._DummyList2 = []
i = 0
while i < 8:
    n = i
    i += 1
    if n < 3:
        this._DummyList.push(addImgInst("RefPiping.png"))
    else:
        this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
i = 0
while i < 8:
    n = i
    i += 1
    if n < ResearchStuff("RefineryTabsOwned", 0, 0) or n == 7:
        this._DummyList.push(addImgInst("RefTabs" + round(1 + n) + ".png"))
    else:
        this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for n in range(18):
    this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("UIoptionC.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("UIoptionC.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("UIoptionC.png"))
this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("BlackBar.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("BlackBar.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("BlackBar.png"))
this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("RefRankOverlay1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("RefRankOverlay1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("RefRankOverlay1.png"))
this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("RefOpt.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("RefOpt.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("RefOpt.png"))
this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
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
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._UIinventory8.push(addImgInst("PrayerBG.png"))
this._UIinventoryOn8.push(0)
this._DummyList = []
this._DummyList2 = []
for n in range(25): # walks save.PrayersUnlocked[0..24]
    if save.PrayersUnlocked[n] < 1:
        this._DummyList.push(addImgInst("PrayerNone.png"))
    else:
        this._DummyList.push(addImgInst("Prayer" + round(n) + ".png"))
    this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._UIinventory8.push(addImgInst("PrayerSel.png"))
this._UIinventoryOn8.push(0)
this._UIinventory8.push(addImgInst("Soul1_x1.png"))
this._UIinventoryOn8.push(0)
this._DummyList = []
this._DummyList2 = []
for n in range(25): # walks save.PrayersUnlocked[0..24]
    if save.PrayersUnlocked[n] < 1:
        this._DummyList.push(addImgInst("PrayerNone.png"))
    else:
        this._DummyList.push(addImgInst("Prayer" + round(n) + ".png"))
    this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for n in range(12): # walks save.PrayersActive[0..11]
    if save.PrayersActive[n] == -1:
        this._DummyList.push(addImgInst("PrayerSmolNone.png"))
    else:
        this._DummyList.push(addImgInst("PrayerSmol"
          + round(save.PrayersActive[n])
          + ".png"))
    this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._UIinventory8.push(addImgInst("TowerTypeBG.png"))
this._UIinventoryOn8.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("TowerTypeButton.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TowerTypeButton.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TowerTypeButton.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TowerTypeButton.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TowerTypeButton.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TowerTypeButton.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TowerTypeButton.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TowerTypeButton.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TowerTypeButton.png"))
this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for n in range(9):
    if WorshipStuff("isTowerUnlocked?", n) == 1:
        this._DummyList.push(addImgInst("TowerType" + round(n) + ".png"))
    else:
        this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("TowerButton0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TowerButton1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TowerButton2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TowerButton3.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TowerButton4.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TowerButton5.png"))
this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("RefDeposit.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("refcostBG.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("refcostBG.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("refcostBG.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("refcostBG.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("refcostBG.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("refcostBG.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for n in range(40):
    this._DummyList.push(addImgInst("UpgArrowG.png"))
    this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("StarTab0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("StarTab1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("StarTab2.png"))
this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for n in range(floor(min(len(CustomLists.TrappingInfo), save.OptionsListAccount[47]))):
    this._DummyList.push(addImgInst("CritterSel.png"))
    this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
t = floor(min(len(CustomLists.TrappingInfo), save.OptionsListAccount[47]))
for n in range(t):
    this._DummyList.push(addImgInst("Critter" + (n + 1) + "_x1.png"))
    this._DummyList2.push(0)
this._UIinventory8.push(this._DummyList)
this._UIinventoryOn8.push(this._DummyList2)
runLater(50, this.actor) given t:
    t = CustomLists.TrappingInfo
    this._DummyList = t
    for t in range(len(this._DummyList)):
        this._DummyRepeatIndex = t
        if this._DummyList[floor(this._DummyRepeatIndex)][0] == save.CurrentMap:
            if save.OptionsListAccount[47] > t:
                t = 0
                while t < floor(this._DummyList[floor(this._DummyRepeatIndex)][3]):
                    t += 1
                    save.dummyMonsterNODE = this._DummyList[floor(this._DummyRepeatIndex)][1]
                    save.dummyMonsterTYPE = str(this._GenINFO[27])
                    createRecycledActor(
                        getActorType(356),
                        randomInt(
                            floor(save.NodeX[floor(save.dummyMonsterNODE)]),
                            floor(save.NodeLength[floor(save.dummyMonsterNODE)])
                        ),
                        save.NodeY[floor(save.dummyMonsterNODE)], 0
                    )
            break
    for t in range(len(save.PlacedTraps)):
        this._DummyRepeatIndex = t
        if save.PlacedTraps[t][0] == save.CurrentMap:
            for index3 in range(len(CustomLists.TrappingInfo)):
                if CustomLists.TrappingInfo[index3][0] == save.CurrentMap:
                    save.DummyText3 = "BoxTrap"
                    save.DummyNumber5 = this._DummyRepeatIndex
                    if save.PlacedTraps[floor(this._DummyRepeatIndex)][1] == 0:
                        createRecycledActor(
                            getActorType(358),
                            randomInt(
                                floor(save.NodeX[floor(CustomLists.TrappingInfo[floor(TrappingStuffs("MapNumToListNum", save.CurrentMap))][1])]),
                                floor(
                                    save.NodeLength[floor(CustomLists.TrappingInfo[floor(TrappingStuffs("MapNumToListNum", save.CurrentMap))][1])]
                                      - 100
                                )
                            ),
                            save.NodeY[floor(CustomLists.TrappingInfo[index3][1])]
                              - 75, 0
                        )
                    else:
                        createRecycledActor(
                            getActorType(358),
                            save.PlacedTraps[floor(this._DummyRepeatIndex)][1],
                            save.NodeY[floor(CustomLists.TrappingInfo[index3][1])]
                              - 75, 0
                        )
    for t in range(len(save.ShrineInfo)):
        if save.ShrineInfo[t][3] > 0.7
            and save.CurrentMap == save.ShrineInfo[t][0]
            and (save.CurrentMap != 0 or save.ShrineInfo[t][1] != 0):
            save.DummyNumber5 = t
            save.DummyText3 = "Shrine"
            createRecycledActor(
                getActorType(358),
                save.ShrineInfo[t][2],
                save.NodeY[floor(save.ShrineInfo[t][1])] - 82, 0
            )
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_SPECIALPACKOFFER)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_STARSIGN)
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
    v(this, this._event_Worship)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_press)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_3)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_4)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_5)
)
runPeriodically(
    100,
    v(this, this._event_01sec), this.actor
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Trapping)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_6)
)
this.addListener(
    Script.engine.whenAnyKeyPressed,
    v(this, this._event_AnyKey)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_7)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Refinery)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_8)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_9)
)
runPeriodically(
    1000,
    v(this, this._event_1sec), this.actor
)
runPeriodically(
    10000,
    v(this, this._event_10sec), this.actor
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_PrayersDrone)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_10)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_11)
)
```

**Uses:** `ResearchStuff`, `TrappingStuffs`, `WorshipStuff`, `_customEvent_WorshipStuff`, `addImgInst`, `addListener`, `anchorToScreen`, `indexOf`, `push`, `splice`, `split`, `v`  
**Reads:** `CurrentMap`, `CustomLists`, `CustomMaps`, `DummyNumber5`, `DummyText3`, `GemItemsPurchased`, `GetPlayersUsernames`, `NodeLength`, `NodeX`, `NodeY`, `OptionsListAccount`, `PersonalValuesMap`, `PixelHelperActor`, `PlacedTraps`, `PlayerDATABASE`, `PrayersActive`, `PrayersUnlocked`, `ShrineInfo`, `StarSignsUnlocked`, `UserInfo`, `dummyMonsterNODE`, `dummyMonsterTYPE`  
