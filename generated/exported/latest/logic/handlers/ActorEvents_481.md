# ActorEvents_481

18 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_RiftStuff](#_customevent_riftstuff)
- [_customEvent_WorkbenchStuff](#_customevent_workbenchstuff)
- [_customEvent_WorkbenchStuff2](#_customevent_workbenchstuff2)
- [_customEvent_anotherThing](#_customevent_anotherthing)
- [_event_01sec](#_event_01sec)
- [_event_1secallMobDead](#_event_1secallmobdead)
- [_event_2](#_event_2)
- [_event_3](#_event_3)
- [_event_3dPrinterLib](#_event_3dprinterlib)
- [_event_4](#_event_4)
- [_event_5](#_event_5)
- [_event_6](#_event_6)
- [_event_CONSTRUCTION](#_event_construction)
- [_event_DungHHandRift](#_event_dunghhandrift)
- [_event_RiftETC](#_event_riftetc)
- [_event_killDNQT](#_event_killdnqt)
- [_event_killroy](#_event_killroy)
- [init](#init)

---

### _customEvent_RiftStuff

**Tables:** `AlchemyDescription[4]`, `AlchemyDescription[4][*][5]`, `RANDOlist[88][*]`, `RANDOlist[89][*]`, `RiftStuff[1][*]`, `TowerInfo[*][10]`

```python
if "a" in this._TRIGGEREDtext:
    for t in range(2):
        this._DRI = 64 + t
        if this._DRI == 64:
            if this._UIinventoryOn9[floor(this._DRI)] == 1:
                removeImage(this._UIinventory9[floor(this._DRI)])
                this._UIinventoryOn9[floor(this._DRI)] = 0
        else:
            for index in range(len(this._UIinventoryOn9[floor(this._DRI)])):
                if this._UIinventoryOn9[floor(this._DRI)][index] == 1:
                    removeImage(this._UIinventory9[floor(this._DRI)][index])
                    this._UIinventoryOn9[floor(this._DRI)][index] = 0
            this._UIinventory9[65] = []
            this._UIinventoryOn9[65] = []
    if this._GenINFO[90] != this._GenINFO[91]:
        this._GenINFO[91] = this._GenINFO[90]
        if this._GenINFO[90] != -1:
            this._dummynumber = CustomLists.RiftStuff[1][floor(5 * this._GenINFO[90])]
              - getScreenX()
            this._dummynumber2 = CustomLists.RiftStuff[1][floor(1
              + 5 * this._GenINFO[90])] - getScreenY()
            if CustomLists.RiftStuff[1][floor(1 + 5 * this._GenINFO[90])] > 300:
                this._dummynumber -= 205
                this._dummynumber2 -= 277
            else:
                this._dummynumber += 80
                this._dummynumber2 -= 128
            this._dummynumber = min(501, max(3, this._dummynumber))
            this._dummynumber2 = min(256, max(3, this._dummynumber2))
            if this._GenINFO[90] == 6:
                AdjustImgInst("height", this._UIinventory9[64], 114)
            else:
                AdjustImgInst("height", this._UIinventory9[64], 100)
            attachImageToActor(this._UIinventory9[64], this.actor, round(this._dummynumber), round(this._dummynumber2), 1)
            this._UIinventoryOn9[64] = 1
            if this._GenINFO[90] == 2:
                if this._GenINFO[92] == -1:
                    for index2 in range(24): # walks save.Lv0[1..24]
                        if save.Lv0[index2 + 1] > 0:
                            this._UIinventory9[65].push(addImgInst("ClassIcons"
                              + (42 + index2) + ".png"))
                        else:
                            this._UIinventory9[65].push(addImgInst("FillerMaterial_x1.png"))
                        attachImageToActor(this._UIinventory9[65][index2], this.actor, round(this._dummynumber
                          + (20 + 53 * floor(index2 / 3))), round(this._dummynumber2
                          + (50 + 47 * (index2 - 3 * floor(index2 / 3)))), 1)
                        this._UIinventoryOn9[65].push(1)
                else:
                    this._UIinventory9[65].push(addImgInst("ClassIcons"
                      + (42 + this._GenINFO[92])
                      + ".png"))
                    attachImageToActor(this._UIinventory9[65][0], this.actor, round(this._dummynumber
                      + 31), round(this._dummynumber2
                      + 16), 1)
                    this._UIinventoryOn9[65].push(1)
            if this._GenINFO[90] == 4 and this._GenINFO[92] != 1:
                this._TRIGGEREDtext = "cb"
            if this._GenINFO[90] == 6 and this._GenINFO[92] != 1:
                this._dummynumber = 0
                for t in range((len(CustomLists.AlchemyDescription[4]) - 1)):
                    this._dummynumber = if t < 41 then t else t + 1
                    if save.CauldronInfo[4][floor(this._dummynumber)] < 1:
                        this._UIinventory9[65].push(addImgInst("VialBlank.png"))
                    else:
                        this._UIinventory9[65].push(addImgInst(CustomLists.AlchemyDescription[4][floor(this._dummynumber)][5]
                          + "_x1.png"))
                    this._UIinventoryOn9[65].push(1)
                for t in range((len(CustomLists.AlchemyDescription[4]) - 1)):
                    this._dummynumber = if t < 41 then t else t + 1
                    if save.CauldronInfo[4][floor(this._dummynumber)] < 13:
                        this._UIinventory9[65].push(addImgInst("Blank.png"))
                    else:
                        this._UIinventory9[65].push(addImgInst("VialCrown.png"))
                    this._UIinventoryOn9[65].push(1)
                this._dummynumber3 = 14
                this._dummynumber4 = 5
                this._dummynumber = this._UIinventory9[64].get_x() / Engine.SCALE
                this._dummynumber2 = this._UIinventory9[64].get_y() / Engine.SCALE
                for t in range((len(CustomLists.AlchemyDescription[4]) - 1)):
                    attachImageToActor(this._UIinventory9[65][t], this.actor, round(this._dummynumber
                      + (15 + 392 / (this._dummynumber3 - 1)
                      * (t - floor(t / this._dummynumber3) * this._dummynumber3))), round(this._dummynumber2
                      + (42 + 133 / (this._dummynumber4 - 1)
                      * floor(t / this._dummynumber3))), 1)
                    attachImageToActor(
                        this._UIinventory9[65][round(len(CustomLists.AlchemyDescription[4])
                          - 1 + t)], this.actor,
                        round(this._dummynumber
                          + (CustomLists.RANDOlist[88][t]
                          + 15 + 392 / (this._dummynumber3 - 1)
                          * (t - floor(t / this._dummynumber3) * this._dummynumber3))),
                        round(this._dummynumber2
                          + (CustomLists.RANDOlist[89][t]
                          + 42 + 133 / (this._dummynumber4 - 1)
                          * floor(t / this._dummynumber3))), 1
                    )
            if this._GenINFO[90] == 7 and this._GenINFO[92] != 1:
                this._dummynumber = this._UIinventory9[64].get_x() / Engine.SCALE
                this._dummynumber2 = this._UIinventory9[64].get_y() / Engine.SCALE
                for t in range(27): # walks save.TowerInfo[0..26]
                    this._dummynumber6 = save.TowerInfo[t]
                        / CustomLists.TowerInfo[t][10]
                    if this._dummynumber6 < 0.25:
                        this._UIinventory9[65].push(addImgInst("ConTowBG0.png"))
                    elif this._dummynumber6 < 0.55:
                        this._UIinventory9[65].push(addImgInst("ConTowBG1.png"))
                    elif this._dummynumber6 < 0.85:
                        this._UIinventory9[65].push(addImgInst("ConTowBG2.png"))
                    elif this._dummynumber6 < 0.99:
                        this._UIinventory9[65].push(addImgInst("ConTowBG3.png"))
                    else:
                        this._UIinventory9[65].push(addImgInst("ConTowBG4.png"))
                    attachImageToActor(this._UIinventory9[65][t], this.actor, round(this._dummynumber
                      + (21 + 46 * (t - 9 * floor(t / 9)))), round(this._dummynumber2
                      + (50 + 51 * floor(t / 9))), 1)
                    this._UIinventoryOn9[65].push(1)
                for t in range(27):
                    this._UIinventory9[65].push(addImgInst("ConTowerB" + t + ".png"))
                    GrowImgInstREAL(this._UIinventory9[65][t + 27], 50, 50, 0, "none")
                    attachImageToActor(this._UIinventory9[65][t
                      + 27], this.actor, round(this._dummynumber
                      + (27 + 46 * (t - 9 * floor(t / 9)))), round(this._dummynumber2
                      + (50 + 51 * floor(t / 9))), 1)
                    this._UIinventoryOn9[65].push(1)
if "c" in this._TRIGGEREDtext:
    this._DRI = 65
    for t in range(len(this._UIinventoryOn9[floor(this._DRI)])):
        if this._UIinventoryOn9[floor(this._DRI)][t] == 1:
            removeImage(this._UIinventory9[floor(this._DRI)][t])
            this._UIinventoryOn9[floor(this._DRI)][t] = 0
    this._UIinventory9[65] = []
    this._UIinventoryOn9[65] = []
    this._dummynumber = this._UIinventory9[64].get_x() / Engine.SCALE
    this._dummynumber2 = this._UIinventory9[64].get_y() / Engine.SCALE
    for t in range(60):
        if round(t + 12 * this._GenINFO[103]) < len(this._GenINFO[105]):
            if this._GenINFO[105][round(t + 12 * this._GenINFO[103])][1] < 0.01:
                this._UIinventory9[65].push(addImgInst("Blank.png"))
            else:
                this._UIinventory9[65].push(addImgInst(this._GenINFO[105][round(t
                  + 12 * this._GenINFO[103])][0]
                  + "_x1.png"))
        else:
            this._UIinventory9[65].push(addImgInst("Blank.png"))
        attachImageToActor(this._UIinventory9[65][t], this.actor, round(this._dummynumber
          + (18 + 34 * (t - 12 * floor(t / 12)))), round(this._dummynumber2
          + (52 + 36 * floor(t / 12))), 1)
        this._UIinventoryOn9[65].push(1)
    for t in range(60):
        if round(t + 12 * this._GenINFO[103]) < len(this._GenINFO[105]):
            if this._GenINFO[105][round(t + 12 * this._GenINFO[103])][1] < 0.01:
                this._UIinventory9[65].push(addImgInst("StampBorder0.png"))
            else:
                this._UIinventory9[65].push(addImgInst("StampBorder"
                  + min(4, floor(1 + this._GenINFO[105][round(t + 12 * this._GenINFO[103])][1] / 3))
                  + ".png"))
        else:
            this._UIinventory9[65].push(addImgInst("Blank.png"))
        attachImageToActor(this._UIinventory9[65][t
          + 60], this.actor, round(this._dummynumber
          + (18 + 34 * (t - 12 * floor(t / 12)))), round(this._dummynumber2
          + (50 + 36 * floor(t / 12))), 1)
        this._UIinventoryOn9[65].push(1)
if "b" in this._TRIGGEREDtext:
    this._dummynumber = this._UIinventory9[64].get_y() / Engine.SCALE
    for index3 in range(60):
        this._dummynumber2 = 36 * floor(index3 / 12)
          - (this._GenINFO[99] - 36 * floor(this._GenINFO[99] / 36))
          + 52
        this._UIinventory9[65][index3].set_alpha(1)
        this._UIinventory9[65][index3 + 60].set_alpha(1)
        if this._dummynumber2 < 52:
            this._UIinventory9[65][index3].set_alpha(max(0, round(100
              - (52 - this._dummynumber2)
              / 36 * 200)) / 100)
            this._UIinventory9[65][index3
              + 60].set_alpha(max(0, round(100 - (52 - this._dummynumber2) / 36 * 200))
              / 100)
        if this._dummynumber2 > 160:
            this._UIinventory9[65][index3].set_alpha(max(0, round(100
              - (this._dummynumber2 - 160)
              / 36 * 200)) / 100)
            this._UIinventory9[65][index3
              + 60].set_alpha(max(0, round(100 - (this._dummynumber2 - 160) / 36 * 200))
              / 100)
        this._dummynumber2 = round(this._dummynumber
          + min(160, max(52, this._dummynumber2)))
        setYForImage(this._UIinventory9[65][index3], round(this._dummynumber2 - 4))
        setYForImage(this._UIinventory9[65][index3 + 60], round(this._dummynumber2 - 1))
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `addImgInst`, `get_x`, `get_y`, `push`, `set_alpha`  
**Reads:** `CauldronInfo`, `CustomLists`, `Lv0`, `TowerInfo`  

### _customEvent_WorkbenchStuff

**Tables:** `TowerInfo[*][8]`

```python
CogOrder_entry3 = str(save.CogOrder[floor(this._DRI2)])
CogOrder_entry2 = str(save.CogOrder[floor(this._DRI2 + 96)])
CogOrder_entry = str(save.CogOrder[floor(this._dummynumber)])
if "a" in this._TRIGGEREDtext:
    for index in range(4):
        if index < 2 or "aa" not in this._TRIGGEREDtext:
            this._DRI = 27 + index
            if this._DRI == 99:
                if this._UIinventoryOn9[floor(this._DRI)] == 1:
                    removeImage(this._UIinventory9[floor(this._DRI)])
                    this._UIinventoryOn9[floor(this._DRI)] = 0
            else:
                for index2 in range(len(this._UIinventoryOn9[floor(this._DRI)])):
                    if this._UIinventoryOn9[floor(this._DRI)][index2] == 1:
                        removeImage(this._UIinventory9[floor(this._DRI)][index2])
                        this._UIinventoryOn9[floor(this._DRI)][index2] = 0
if "b" in this._TRIGGEREDtext:
    for t in range(10):
        this._DRI = 2 + t
        if this._DRI in (3, 6, 7, 9, 99):
            if this._UIinventoryOn9[floor(this._DRI)] == 1:
                removeImage(this._UIinventory9[floor(this._DRI)])
                this._UIinventoryOn9[floor(this._DRI)] = 0
        else:
            for index3 in range(len(this._UIinventoryOn9[floor(this._DRI)])):
                if this._UIinventoryOn9[floor(this._DRI)][index3] == 1:
                    removeImage(this._UIinventory9[floor(this._DRI)][index3])
                    this._UIinventoryOn9[floor(this._DRI)][index3] = 0
    this._DRI = 58
    for t in range(len(this._UIinventoryOn9[floor(this._DRI)])):
        if this._UIinventoryOn9[floor(this._DRI)][t] == 1:
            removeImage(this._UIinventory9[floor(this._DRI)][t])
            this._UIinventoryOn9[floor(this._DRI)][t] = 0
            removeImage(this._UIinventory9[floor(1 + this._DRI)][t])
            this._UIinventoryOn9[floor(1 + this._DRI)][t] = 0
if "c" in this._TRIGGEREDtext:
    this._GenINFO[0] = 0
    this._DRI = 3
    if this._UIinventoryOn9[floor(this._DRI)] == 1:
        removeImage(this._UIinventory9[floor(this._DRI)])
        this._UIinventoryOn9[floor(this._DRI)] = 0
    for index4 in range(15):
        this._DRI = 12 + index4
        if this._DRI in (18, 19, 20, 21, 22):
            if this._UIinventoryOn9[floor(this._DRI)] == 1:
                removeImage(this._UIinventory9[floor(this._DRI)])
                this._UIinventoryOn9[floor(this._DRI)] = 0
        else:
            for index5 in range(len(this._UIinventoryOn9[floor(this._DRI)])):
                if this._UIinventoryOn9[floor(this._DRI)][index5] == 1:
                    removeImage(this._UIinventory9[floor(this._DRI)][index5])
                    this._UIinventoryOn9[floor(this._DRI)][index5] = 0
if "d" in this._TRIGGEREDtext:
    for t in range(2):
        this._DRI = 1 - t
        for index6 in range(6):
            if this._GenINFO[5] != -1
                and this._UIinventoryOn9[round(27 + this._DRI)][floor(index6 + 6 * this._GenINFO[5])] == 1:
                removeImage(this._UIinventory9[round(27
                  + this._DRI)][floor(index6
                  + 6 * this._GenINFO[5])])
                this._UIinventoryOn9[round(27
                  + this._DRI)][floor(index6
                  + 6 * this._GenINFO[5])] = 0
            if len(save.GetPlayersUsernames) > index6 + 6 * this._GenINFO[5]:
                if this._DRI == 0:
                    this._UIinventory9[round(27
                      + this._DRI)][floor(index6
                      + 6 * this._GenINFO[5])].set_scaleY(2)
                    this._UIinventory9[round(27
                      + this._DRI)][floor(index6
                      + 6 * this._GenINFO[5])].set_scaleX(2)
                attachImageToActor(this._UIinventory9[round(27
                  + this._DRI)][floor(index6
                  + 6 * this._GenINFO[5])], this.actor, floor(790
                  + 22 * this._DRI), floor(15
                  + 36 * this._DRI + 69 * index6), 1)
                this._UIinventoryOn9[round(27
                  + this._DRI)][floor(index6
                  + 6 * this._GenINFO[5])] = 1
    if "dd" not in this._TRIGGEREDtext:
        for index7 in range(2):
            this._DRI = 1 - index7
            for index8 in range(len(save.GetPlayersUsernames)):
                if this._GenINFO[5] != -1
                    and this._UIinventoryOn9[round(29 + this._DRI)][index8] == 1:
                    removeImage(this._UIinventory9[round(29 + this._DRI)][index8])
                    this._UIinventoryOn9[round(29 + this._DRI)][index8] = 0
                if this._DRI == 0:
                    this._UIinventory9[round(29 + this._DRI)][index8].set_scaleY(2)
                    this._UIinventory9[round(29 + this._DRI)][index8].set_scaleX(2)
                attachImageToActor(this._UIinventory9[round(29
                  + this._DRI)][index8], this.actor, floor(790
                  + 22 * this._DRI), floor(15
                  + 36 * this._DRI), 1)
                this._UIinventory9[round(29 + this._DRI)][index8].set_alpha(0)
                this._UIinventoryOn9[round(29 + this._DRI)][index8] = 1
if "e" in this._TRIGGEREDtext:
    UnlockHint(2, 6)
    this._GenINFO[18] = -1
    this._DRI = 3
    for n in range(len(save.GetPlayersUsernames)):
        this._UIinventory9[round(27 + this._DRI)][n].set_alpha(0)
    this._DRI = 2
    for n in range(len(save.GetPlayersUsernames)):
        this._UIinventory9[round(27 + this._DRI)][n].set_alpha(0)
    this._UIinventory9[3] = addImgInst("ConPg0.png")
    attachImageToActor(this._UIinventory9[3], this.actor, 0, 61, 1)
    this._UIinventoryOn9[3] = 1
    e = 0
    while e < 27:
        t = e
        e += 1
        if t != 0 and save.TowerInfo[t - 1] > 0:
            this._UIinventory9[2][t] = addImgInst("ConShad.png")
        attachImageToActor(this._UIinventory9[2][t], this.actor, round(12
          + 85 * (t - 9 * floor(t / 9))), round(144
          + 103 * floor(t / 9)), 1)
        this._UIinventoryOn9[2][t] = 1
    for t in range(27): # walks save.TowerInfo[0..26], save.TowerInfo[-1..25]
        if save.TowerInfo[t] > 0:
            this._UIinventory9[4][t] = addImgInst("ConTower" + t + ".png")
        elif t - 9 * floor(t / 9) == 0 or save.TowerInfo[t - 1] > 0:
            this._UIinventory9[4][t] = addImgInst("ConTowerA" + floor(t / 9) + ".png")
        else:
            this._UIinventory9[4][t] = addImgInst("Blank.png")
        attachImageToActor(this._UIinventory9[4][t], this.actor, round(9
          + 85 * (t - 9 * floor(t / 9))), round(62
          + 103 * floor(t / 9)), 1)
        this._UIinventoryOn9[4][t] = 1
    if save.OptionsListAccount[58] == 1:
        for index9 in range(27): # walks save.TowerInfo[0..26], save.TowerInfo[27..53], save.TowerInfo[66..92]
            if save.TowerInfo[index9] > 0.5
                and save.TowerInfo[index9] == save.TowerInfo[index9 + 27]
                and save.TowerInfo[index9] < CustomLists.TowerInfo[index9][8] + WorkbenchStuff("ExtraMaxLvAtom", CustomLists.TowerInfo[index9][8], index9)
                and this._UIinventoryOn9[58][index9] == 0:
                attachImageToActor(this._UIinventory9[58][index9], this.actor, round(23
                  + 85 * (index9 - 9 * floor(index9 / 9))), round(74
                  + 103 * floor(index9 / 9)), 1)
                attachImageToActor(this._UIinventory9[59][index9], this.actor, round(24
                  + 85 * (index9 - 9 * floor(index9 / 9))), round(75
                  + 103 * floor(index9 / 9)), 1)
                this._dummynumber3 = save.TowerInfo[66 + index9]
                this._dummynumber4 = WorkbenchStuff("TowerBuildReq", index9, 0)
                GrowImgInstREAL(this._UIinventory9[59][index9], 100
                  * floor(56 * min(1, this._dummynumber3
                  / this._dummynumber4)), 100, 0.5, "none")
                this._UIinventoryOn9[58][index9] = 1
    this._TRIGGEREDtext = "p"
    this._customEvent_WorkbenchStuff2()
if "f" in this._TRIGGEREDtext:
    UnlockHint(2, 7)
    this._GenINFO[0] = 0
    this._UIinventory9[3] = addImgInst("ConPg1.png")
    attachImageToActor(this._UIinventory9[3], this.actor, 0, 61, 1)
    this._UIinventoryOn9[3] = 1
    for t in range(96): # walks save.FlagUnlock[0..95]
        if save.FlagUnlock[t] == -11:
            this._UIinventory9[12][t] = addImgInst("CogSq1.png")
        attachImageToActor(this._UIinventory9[12][t], this.actor, round(188
          + 47 * (t - 12 * floor(t / 12))), round(76
          + 47 * floor(t / 12)), 1)
        this._UIinventoryOn9[12][t] = 1
    if ResearchStuff("SmallCogSlotsUnlocked", 0, 0) == 1:
        for t in range(24):
            this._DRI2 = 96 + t
            this._UIinventory9[12][floor(this._DRI2)] = addImgInst("CogSq_S0.png")
            if save.FlagUnlock[floor(this._DRI2)] == -11:
                this._UIinventory9[12][floor(this._DRI2)] = addImgInst("CogSq_S1.png")
            if ResearchStuff("TinyCogsUnlocked", 0, 0) == 0:
                this._UIinventory9[12][floor(this._DRI2)] = addImgInst("Blank.png")
            attachImageToActor(this._UIinventory9[12][floor(this._DRI2)], this.actor, round(157
              + 592 * floor(t / 12)), round(64
              + 33 * (t - 12 * floor(t / 12))), 1)
            this._UIinventoryOn9[12][floor(this._DRI2)] = 1
        for t in range(24): # walks save.CogOrder[228..251]
            this._DRI2 = 96 + t
            this._UIinventory9[13][floor(this._DRI2)] = addImgInst(save.CogOrder[round(228
              + t)] + ".png")
            attachImageToActor(this._UIinventory9[13][floor(this._DRI2)], this.actor, round(148
              + 592 * floor(t / 12)), round(56
              + 33 * (t - 12 * floor(t / 12))), 1)
            this._UIinventoryOn9[13][floor(this._DRI2)] = 1
        for t in range(24):
            this._DRI2 = 96 + t
            if this._DRI2 in save.FlagsPlaced:
                attachImageToActor(
                    this._UIinventory9[14][save.FlagsPlaced.indexOf(this._DRI2)], this.actor, round(158
                      + 592 * floor(t / 12)), round(93
                      + 33 * (t - 12 * floor(t / 12))), 1
                )
                this._UIinventoryOn9[14][save.FlagsPlaced.indexOf(this._DRI2)] = 1
                AdjustImgInst(
                    "height",
                    this._UIinventory9[14][save.FlagsPlaced.indexOf(this._DRI2)], -100
                    * ceil(min(save.FlagUnlock[floor(this._DRI2)]
                      / max(WorkbenchStuff("FlagReq", this._DRI2, 0), 1)
                      * 28, 28))
                )
                AdjustImgInst(
                    "width",
                    this._UIinventory9[14][save.FlagsPlaced.indexOf(this._DRI2)], 73.68421052631578
                )
                if save.GemItemsPurchased[118] > 0:
                    this._UIinventory9[15][save.FlagsPlaced.indexOf(this._DRI2)] = addImgInst("CogFLflagS2.png")
                else:
                    this._UIinventory9[15][save.FlagsPlaced.indexOf(this._DRI2)] = addImgInst("CogFLflagS1.png")
                attachImageToActor(
                    this._UIinventory9[15][save.FlagsPlaced.indexOf(this._DRI2)], this.actor, round(157
                      + 592 * floor(t / 12)), round(64
                      + 33 * (t - 12 * floor(t / 12))), 1
                )
                this._UIinventoryOn9[15][save.FlagsPlaced.indexOf(this._DRI2)] = 1
    for t in range(96): # walks save.CogOrder[0..95]
        this._DRI2 = t
        if "Player_" in str(save.CogOrder[t]):
            for index10 in range(2):
                this._DRI = 1 - index10
                setXForImage(
                    this._UIinventory9[round(29
                      + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry3.substring(7, len(CogOrder_entry3)))], round(176
                      + 47 * (this._DRI2 - 12 * floor(this._DRI2 / 12)))
                      + 22 * this._DRI
                )
                setYForImage(
                    this._UIinventory9[round(29
                      + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry3.substring(7, len(CogOrder_entry3)))], round(55
                      + 47 * floor(this._DRI2 / 12))
                      + 36 * this._DRI
                )
                this._UIinventory9[round(29
                  + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry3.substring(7, len(CogOrder_entry3)))].set_alpha(1)
                if index10 == 0:
                    setOrderForImage(
                        this._UIinventory9[round(29
                          + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry3.substring(7, len(CogOrder_entry3)))],
                        round(getOrderForImage(this._UIinventory9[12][95]) + 1)
                    )
                else:
                    setOrderForImage(
                        this._UIinventory9[round(29
                          + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry3.substring(7, len(CogOrder_entry3)))],
                        getOrderForImage(this._UIinventory9[30][save.GetPlayersUsernames.indexOf(CogOrder_entry3.substring(7, len(CogOrder_entry3)))])
                    )
        else:
            this._UIinventory9[13][t] = addImgInst(save.CogOrder[t] + ".png")
            attachImageToActor(this._UIinventory9[13][t], this.actor, round(185
              + 47 * (t - 12 * floor(t / 12))), round(74
              + 47 * floor(t / 12)), 1)
            this._UIinventoryOn9[13][t] = 1
    for t in range(96): # walks save.FlagUnlock[0..95]
        if t in save.FlagsPlaced:
            attachImageToActor(
                this._UIinventory9[14][save.FlagsPlaced.indexOf(t)], this.actor, round(190
                  + 47 * (t - 12 * floor(t / 12))), round(116
                  + 47 * floor(t / 12)), 1
            )
            this._UIinventoryOn9[14][save.FlagsPlaced.indexOf(t)] = 1
            AdjustImgInst(
                "height",
                this._UIinventory9[14][save.FlagsPlaced.indexOf(t)], -100
                * ceil(min(save.FlagUnlock[t]
                  / max(WorkbenchStuff("FlagReq", t, 0), 1)
                  * 38, 38))
            )
            attachImageToActor(
                this._UIinventory9[15][save.FlagsPlaced.indexOf(t)], this.actor, round(185
                  + 47 * (t - 12 * floor(t / 12))), round(74
                  + 47 * floor(t / 12)), 1
            )
            this._UIinventoryOn9[15][save.FlagsPlaced.indexOf(t)] = 1
    attachImageToActor(this._UIinventory9[22], this.actor, -32, 61, 1)
    this._UIinventoryOn9[22] = 1
    attachImageToActor(this._UIinventory9[23][0], this.actor, -18, 95, 1)
    this._UIinventoryOn9[23][0] = 1
    attachImageToActor(this._UIinventory9[23][1], this.actor, -18, 190, 1)
    this._UIinventoryOn9[23][1] = 1
    attachImageToActor(this._UIinventory9[23][2], this.actor, -18, 285, 1)
    this._UIinventoryOn9[23][2] = 1
    attachImageToActor(this._UIinventory9[23][3], this.actor, -18, 380, 1)
    this._UIinventoryOn9[23][3] = 1
    attachImageToActor(this._UIinventory9[24][0], this.actor, 83, 92, 1)
    this._UIinventoryOn9[24][0] = 1
    attachImageToActor(this._UIinventory9[24][1], this.actor, 83, 187, 1)
    this._UIinventoryOn9[24][1] = 1
    attachImageToActor(this._UIinventory9[24][2], this.actor, 83, 282, 1)
    this._UIinventoryOn9[24][2] = 1
    attachImageToActor(this._UIinventory9[24][3], this.actor, 83, 377, 1)
    this._UIinventoryOn9[24][3] = 1
    attachImageToActor(this._UIinventory9[25][0], this.actor, -17, 96, 1)
    this._UIinventoryOn9[25][0] = 1
    attachImageToActor(this._UIinventory9[25][1], this.actor, -17, 191, 1)
    this._UIinventoryOn9[25][1] = 1
    attachImageToActor(this._UIinventory9[25][2], this.actor, -17, 286, 1)
    this._UIinventoryOn9[25][2] = 1
    attachImageToActor(this._UIinventory9[25][3], this.actor, -17, 381, 1)
    this._UIinventoryOn9[25][3] = 1
    attachImageToActor(this._UIinventory9[20], this.actor, 0, 61, 1)
    this._UIinventoryOn9[20] = 1
    attachImageToActor(this._UIinventory9[18], this.actor, 400, 15, 1)
    this._UIinventoryOn9[18] = 1
    attachImageToActor(this._UIinventory9[19], this.actor, 554, 36, 1)
    this._UIinventoryOn9[19] = 1
    attachImageToActor(this._UIinventory9[26][0], this.actor, 262, 15, 1)
    this._UIinventoryOn9[26][0] = 1
    attachImageToActor(this._UIinventory9[26][1], this.actor, floor(307
      + 20 * this._GenINFO[4]), 36, 1)
    this._UIinventoryOn9[26][1] = 1
    attachImageToActor(this._UIinventory9[26][2], this.actor, 611, 15, 1)
    this._UIinventoryOn9[26][2] = 1
    this._GenINFO[20] = 0
    attachImageToActor(this._UIinventory9[26][3], this.actor, floor(647
      + 20 * this._GenINFO[20]), 36, 1)
    this._UIinventoryOn9[26][3] = 1
    e = 0
    while e < 15:
        t = e
        e += 1
        if t + 15 * this._GenINFO[6] < WorkbenchStuff("CogSlots", 0, 0):
            this._UIinventory9[16][t] = addImgInst("CogSq1.png")
        else:
            this._UIinventory9[16][t] = addImgInst("CogSq0.png")
        attachImageToActor(this._UIinventory9[16][t], this.actor, round(3
          + 47 * (t - 3 * floor(t / 3))), round(76
          + 47 * floor(t / 3)), 1)
        this._UIinventoryOn9[16][t] = 1
    for t in range(15):
        this._DRI2 = t
        if "Player_" in str(save.CogOrder[floor(t + 108 + 15 * this._GenINFO[6])]):
            for index11 in range(2):
                this._DRI = 1 - index11
                this._dummynumber = save.GetPlayersUsernames.indexOf(str(save.CogOrder[floor(this._DRI2
                  + 108 + 15 * this._GenINFO[6])]).substring(7, len(str(save.CogOrder[floor(this._DRI2 + 108 + 15 * this._GenINFO[6])]))))
                setXForImage(this._UIinventory9[round(29
                  + this._DRI)][floor(this._dummynumber)], round(47
                  * (this._DRI2 - 3 * floor(this._DRI2 / 3))
                  - 9) + 22 * this._DRI)
                setYForImage(this._UIinventory9[round(29
                  + this._DRI)][floor(this._dummynumber)], round(55
                  + 47 * floor(this._DRI2 / 3))
                  + 36 * this._DRI)
                this._UIinventory9[round(29
                  + this._DRI)][floor(this._dummynumber)].set_alpha(1)
                if index11 == 0:
                    setOrderForImage(
                        this._UIinventory9[round(29
                          + this._DRI)][floor(this._dummynumber)],
                        getOrderForImage(this._UIinventory9[16][14])
                    )
                else:
                    setOrderForImage(
                        this._UIinventory9[round(29
                          + this._DRI)][floor(this._dummynumber)],
                        getOrderForImage(this._UIinventory9[30][floor(this._dummynumber)])
                    )
        else:
            this._UIinventory9[17][t] = addImgInst(save.CogOrder[floor(t
              + 108 + 15 * this._GenINFO[6])]
              + ".png")
            attachImageToActor(this._UIinventory9[17][t], this.actor, round(47
              * (t - 3 * floor(t / 3))), round(74
              + 47 * floor(t / 3)), 1)
            this._UIinventoryOn9[17][t] = 1
    for t in range(12): # walks save.CogOrder[96..107]
        this._DRI2 = t
        if "Player_" in str(save.CogOrder[t + 96]):
            for index12 in range(2):
                this._DRI = 1 - index12
                setXForImage(
                    this._UIinventory9[round(29
                      + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry2.substring(7, len(CogOrder_entry2)))], round(159
                      + 47 * (this._DRI2 - 3 * floor(this._DRI2 / 3)))
                      + 22 * this._DRI
                )
                setYForImage(
                    this._UIinventory9[round(29
                      + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry2.substring(7, len(CogOrder_entry2)))], round(94
                      + 95 * floor(this._DRI2 / 3))
                      + 36 * this._DRI
                )
                this._UIinventory9[round(29
                  + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry2.substring(7, len(CogOrder_entry2)))].set_alpha(1)
            setOrderForImage(
                this._UIinventory9[29][save.GetPlayersUsernames.indexOf(CogOrder_entry2.substring(7, len(CogOrder_entry2)))],
                round(getOrderForImage(this._UIinventory9[22]) + 1)
            )
            setOrderForImage(
                this._UIinventory9[30][save.GetPlayersUsernames.indexOf(CogOrder_entry2.substring(7, len(CogOrder_entry2)))],
                round(getOrderForImage(this._UIinventory9[22]) + 1)
            )
    this._TRIGGEREDtext = "l"
    this._customEvent_WorkbenchStuff2()
    this._TRIGGEREDtext = "m"
    this._customEvent_WorkbenchStuff2()
if "g" in this._TRIGGEREDtext:
    this._TRIGGEREDtext = StringTools.replace(this._TRIGGEREDtext, "g", "")
    this._dummynumber = this._TRIGGEREDtext
    if save.FlagUnlock[floor(this._dummynumber)] < 0:
        this._DRI = 12
        if this._UIinventoryOn9[floor(this._DRI)][floor(this._dummynumber)] == 1:
            removeImage(this._UIinventory9[floor(this._DRI)][floor(this._dummynumber)])
            this._UIinventoryOn9[floor(this._DRI)][floor(this._dummynumber)] = 0
        if this._dummynumber >= 96:
            this._UIinventory9[floor(this._DRI)][floor(this._dummynumber)] = addImgInst("CogSq_S1.png")
            attachImageToActor(this._UIinventory9[12][floor(this._dummynumber)], this.actor, round(157
              + 592 * floor((this._dummynumber - 96) / 12)), round(64
              + 33 * (this._dummynumber - 96 - 12 * floor((this._dummynumber - 96) / 12))), 1)
        else:
            this._UIinventory9[floor(this._DRI)][floor(this._dummynumber)] = addImgInst("CogSq1.png")
            attachImageToActor(this._UIinventory9[12][floor(this._dummynumber)], this.actor, round(188
              + 47 * (this._dummynumber - 12 * floor(this._dummynumber / 12))), round(76
              + 47 * floor(this._dummynumber / 12)), 1)
        setOrderForImage(
            this._UIinventory9[12][floor(this._dummynumber)],
            getOrderForImage(this._UIinventory9[22]) + -1
        )
        this._UIinventoryOn9[12][floor(this._dummynumber)] = 1
    elif this._dummynumber in save.FlagsPlaced:
        if this._dummynumber >= 96:
            attachImageToActor(
                this._UIinventory9[14][save.FlagsPlaced.indexOf(this._dummynumber)], this.actor, round(158
                  + 592 * floor(round(this._dummynumber - 96)
                  / 12)), round(93 + 33 * (round(this._dummynumber - 96)
                  - 12 * floor(round(this._dummynumber - 96) / 12))), 1
            )
            setOrderForImage(
                this._UIinventory9[14][save.FlagsPlaced.indexOf(this._dummynumber)],
                getOrderForImage(this._UIinventory9[22]) + -1
            )
            this._UIinventoryOn9[14][save.FlagsPlaced.indexOf(this._dummynumber)] = 1
            AdjustImgInst(
                "height",
                this._UIinventory9[14][save.FlagsPlaced.indexOf(this._dummynumber)], -100
                * ceil(min(save.FlagUnlock[floor(this._dummynumber)]
                  / max(WorkbenchStuff("FlagReq", this._dummynumber, 0), 1)
                  * 28, 28))
            )
            AdjustImgInst(
                "width",
                this._UIinventory9[14][save.FlagsPlaced.indexOf(this._dummynumber)], 73.68421052631578
            )
            if save.GemItemsPurchased[118] > 0:
                this._UIinventory9[15][save.FlagsPlaced.indexOf(this._dummynumber)] = addImgInst("CogFLflagS2.png")
            else:
                this._UIinventory9[15][save.FlagsPlaced.indexOf(this._dummynumber)] = addImgInst("CogFLflagS1.png")
            attachImageToActor(
                this._UIinventory9[15][save.FlagsPlaced.indexOf(this._dummynumber)], this.actor, round(157
                  + 592 * floor(round(this._dummynumber - 96)
                  / 12)), round(64 + 33 * (round(this._dummynumber - 96)
                  - 12 * floor(round(this._dummynumber - 96) / 12))), 1
            )
        else:
            attachImageToActor(
                this._UIinventory9[14][save.FlagsPlaced.indexOf(this._dummynumber)], this.actor, round(190
                  + 47 * (this._dummynumber - 12 * floor(this._dummynumber / 12))), round(116
                  + 47 * floor(this._dummynumber / 12)), 1
            )
            setOrderForImage(
                this._UIinventory9[14][save.FlagsPlaced.indexOf(this._dummynumber)],
                getOrderForImage(this._UIinventory9[22]) + -1
            )
            this._UIinventoryOn9[14][save.FlagsPlaced.indexOf(this._dummynumber)] = 1
            AdjustImgInst(
                "height",
                this._UIinventory9[14][save.FlagsPlaced.indexOf(this._dummynumber)], -100
                * ceil(min(save.FlagUnlock[floor(this._dummynumber)]
                  / max(WorkbenchStuff("FlagReq", this._dummynumber, 0), 1)
                  * 38, 38))
            )
            attachImageToActor(
                this._UIinventory9[15][save.FlagsPlaced.indexOf(this._dummynumber)], this.actor, round(185
                  + 47 * (this._dummynumber - 12 * floor(this._dummynumber / 12))), round(74
                  + 47 * floor(this._dummynumber / 12)), 1
            )
        setOrderForImage(
            this._UIinventory9[15][save.FlagsPlaced.indexOf(this._dummynumber)],
            getOrderForImage(this._UIinventory9[22]) + -1
        )
        this._UIinventoryOn9[15][save.FlagsPlaced.indexOf(this._dummynumber)] = 1
    else:
        this._DRI = 14
        if this._UIinventoryOn9[floor(this._DRI)][floor(this._dummynumber2)] == 1:
            removeImage(this._UIinventory9[floor(this._DRI)][floor(this._dummynumber2)])
            this._UIinventoryOn9[floor(this._DRI)][floor(this._dummynumber2)] = 0
        this._DRI = 15
        if this._UIinventoryOn9[floor(this._DRI)][floor(this._dummynumber2)] == 1:
            removeImage(this._UIinventory9[floor(this._DRI)][floor(this._dummynumber2)])
            this._UIinventoryOn9[floor(this._DRI)][floor(this._dummynumber2)] = 0
if "h" in this._TRIGGEREDtext:
    for index13 in range(len(save.FlagsPlaced)):
        if save.FlagsPlaced[index13] != -1:
            if save.FlagsPlaced[index13] >= 96:
                AdjustImgInst(
                    "height", this._UIinventory9[14][index13], -100
                    * ceil(min(save.FlagUnlock[floor(save.FlagsPlaced[index13])]
                      / max(WorkbenchStuff("FlagReq", save.FlagsPlaced[index13], 0), 1)
                      * 28, 28))
                )
            else:
                AdjustImgInst(
                    "height", this._UIinventory9[14][index13], -100
                    * ceil(min(save.FlagUnlock[floor(save.FlagsPlaced[index13])]
                      / max(WorkbenchStuff("FlagReq", save.FlagsPlaced[index13], 0), 1)
                      * 38, 38))
                )
if "i" in this._TRIGGEREDtext:
    this._TRIGGEREDtext = StringTools.replace(this._TRIGGEREDtext, "i", "")
    this._dummynumber = this._TRIGGEREDtext
    if this._dummynumber < 96:
        if this._UIinventoryOn9[13][floor(this._dummynumber)] == 1:
            removeImage(this._UIinventory9[13][floor(this._dummynumber)])
            this._UIinventoryOn9[13][floor(this._dummynumber)] = 0
        this._DummyText = CogOrder_entry
    elif this._dummynumber < 108:
        this._DummyText = CogOrder_entry
    elif this._dummynumber < 228:
        if this._UIinventoryOn9[17][floor(this._dummynumber - 108)] == 1:
            removeImage(this._UIinventory9[17][floor(this._dummynumber - 108)])
            this._UIinventoryOn9[17][floor(this._dummynumber - 108)] = 0
        this._DummyText = str(save.CogOrder[floor(this._dummynumber
          + 15 * this._GenINFO[6])])
    else:
        if this._UIinventoryOn9[13][floor(this._dummynumber - 132)] == 1:
            removeImage(this._UIinventory9[13][floor(this._dummynumber - 132)])
            this._UIinventoryOn9[13][floor(this._dummynumber - 132)] = 0
        this._DummyText = CogOrder_entry
    if "Player_" in this._DummyText:
        if this._dummynumber < 96:
            for index14 in range(2):
                this._DRI2 = this._dummynumber
                this._DRI = 1 - index14
                setXForImage(
                    this._UIinventory9[round(29
                      + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry3.substring(7, len(CogOrder_entry3)))], round(176
                      + 47 * (this._DRI2 - 12 * floor(this._DRI2 / 12)))
                      + 22 * this._DRI
                )
                setYForImage(
                    this._UIinventory9[round(29
                      + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry3.substring(7, len(CogOrder_entry3)))], round(55
                      + 47 * floor(this._DRI2 / 12))
                      + 36 * this._DRI
                )
                this._UIinventory9[round(29
                  + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry3.substring(7, len(CogOrder_entry3)))].set_alpha(1)
            setOrderForImage(
                this._UIinventory9[29][save.GetPlayersUsernames.indexOf(CogOrder_entry3.substring(7, len(CogOrder_entry3)))],
                round(getOrderForImage(this._UIinventory9[13][95]) + 2)
            )
            setOrderForImage(
                this._UIinventory9[30][save.GetPlayersUsernames.indexOf(CogOrder_entry3.substring(7, len(CogOrder_entry3)))],
                round(getOrderForImage(this._UIinventory9[13][95]))
            )
        elif this._dummynumber < 108:
            this._DRI2 = round(this._dummynumber - 96)
            for index15 in range(2):
                this._DRI = 1 - index15
                setXForImage(
                    this._UIinventory9[round(29
                      + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry2.substring(7, len(CogOrder_entry2)))], round(159
                      + 47 * (this._DRI2 - 3 * floor(this._DRI2 / 3)))
                      + 22 * this._DRI
                )
                setYForImage(
                    this._UIinventory9[round(29
                      + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry2.substring(7, len(CogOrder_entry2)))], round(94
                      + 95 * floor(this._DRI2 / 3))
                      + 36 * this._DRI
                )
                this._UIinventory9[round(29
                  + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry2.substring(7, len(CogOrder_entry2)))].set_alpha(1)
            setOrderForImage(
                this._UIinventory9[29][save.GetPlayersUsernames.indexOf(CogOrder_entry2.substring(7, len(CogOrder_entry2)))],
                round(getOrderForImage(this._UIinventory9[22]) + 1)
            )
            setOrderForImage(
                this._UIinventory9[30][save.GetPlayersUsernames.indexOf(CogOrder_entry2.substring(7, len(CogOrder_entry2)))],
                round(getOrderForImage(this._UIinventory9[22]) + 1)
            )
        else:
            this._UIinventory9[17][floor(this._dummynumber
              - 108)] = addImgInst("Blank.png")
            attachImageToActor(this._UIinventory9[17][floor(this._dummynumber
              - 108)], this.actor, round(47
              * (round(this._dummynumber - 108)
              - 3 * floor(round(this._dummynumber - 108) / 3))), round(74
              + 47 * floor(round(this._dummynumber - 108)
              / 3)), 1)
            this._UIinventoryOn9[17][floor(this._dummynumber - 108)] = 1
            this._DRI2 = round(this._dummynumber - 108)
            for index16 in range(2):
                this._DRI = 1 - index16
                this._dummynumber = save.GetPlayersUsernames.indexOf(str(save.CogOrder[floor(this._DRI2
                  + (108 + 15 * this._GenINFO[6]))]).substring(7, len(str(save.CogOrder[floor(this._DRI2 + (108 + 15 * this._GenINFO[6]))]))))
                setXForImage(this._UIinventory9[round(29
                  + this._DRI)][floor(this._dummynumber)], round(47
                  * (this._DRI2 - 3 * floor(this._DRI2 / 3))
                  - 9) + 22 * this._DRI)
                setYForImage(this._UIinventory9[round(29
                  + this._DRI)][floor(this._dummynumber)], round(55
                  + 47 * floor(this._DRI2 / 3))
                  + 36 * this._DRI)
                this._UIinventory9[round(29
                  + this._DRI)][floor(this._dummynumber)].set_alpha(1)
                if index16 == 0:
                    setOrderForImage(
                        this._UIinventory9[round(29
                          + this._DRI)][floor(this._dummynumber)],
                        getOrderForImage(this._UIinventory9[17][2]) + -1
                    )
                else:
                    setOrderForImage(
                        this._UIinventory9[round(29
                          + this._DRI)][floor(this._dummynumber)],
                        getOrderForImage(this._UIinventory9[17][2])
                    )
    elif this._dummynumber < 96:
        this._UIinventory9[13][floor(this._dummynumber)] = addImgInst(save.CogOrder[floor(this._dummynumber)]
          + ".png")
        attachImageToActor(this._UIinventory9[13][floor(this._dummynumber)], this.actor, round(185
          + 47 * (this._dummynumber - 12 * floor(this._dummynumber / 12))), round(74
          + 47 * floor(this._dummynumber / 12)), 1)
        setOrderForImage(
            this._UIinventory9[13][floor(this._dummynumber)],
            getOrderForImage(this._UIinventory9[12][floor(this._dummynumber)]) + 2
        )
        this._UIinventoryOn9[13][floor(this._dummynumber)] = 1
    elif this._dummynumber > 107 and this._dummynumber < 228:
        this._UIinventory9[17][floor(this._dummynumber
          - 108)] = addImgInst(save.CogOrder[floor(this._dummynumber
          + 15 * this._GenINFO[6])] + ".png")
        attachImageToActor(this._UIinventory9[17][floor(this._dummynumber
          - 108)], this.actor, round(47
          * (round(this._dummynumber - 108)
          - 3 * floor(round(this._dummynumber - 108) / 3))), round(74
          + 47 * floor(round(this._dummynumber - 108)
          / 3)), 1)
        this._UIinventoryOn9[17][floor(this._dummynumber - 108)] = 1
    elif this._dummynumber > 227:
        this._UIinventory9[13][floor(this._dummynumber
          - 132)] = addImgInst(save.CogOrder[floor(this._dummynumber)]
          + ".png")
        attachImageToActor(this._UIinventory9[13][floor(this._dummynumber
          - 132)], this.actor, round(148
          + 592 * floor((this._dummynumber - 228)
          / 12)), round(56 + 33 * (this._dummynumber
          - 228 - 12 * floor((this._dummynumber - 228) / 12))), 1)
        this._UIinventoryOn9[13][floor(this._dummynumber - 132)] = 1
        this._DRI = ResearchStuff("SmallCogBonusTOTAL", -1, 0)
if "j" in this._TRIGGEREDtext:
    for index17 in range(4): # walks save.TowerInfo[62..65]
        AdjustImgInst(
            "width", this._UIinventory9[25][index17], 100
            * ceil(max(0, min((save.TowerInfo[62 + index17] - WorkbenchStuff("CogBuildReq", index17, WorkbenchStuff("CogBuildClaims", index17, 0) - 1))
              / max(WorkbenchStuff("CogBuildReq", index17, WorkbenchStuff("CogBuildClaims", index17, 0)) - WorkbenchStuff("CogBuildReq", index17, WorkbenchStuff("CogBuildClaims", index17, 0) - 1), 1)
              * 95, 95)))
        )
        clearFiltersForImage(this._UIinventory9[24][index17])
        if WorkbenchStuff("CogBuildClaims", index17, 0) < 1:
            setFilterForImage(
                this._UIinventory9[24][index17],
                createBrightnessFilter(-45)
            )
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `ResearchStuff`, `UnlockHint`, `WorkbenchStuff`, `_customEvent_WorkbenchStuff2`, `addImgInst`, `indexOf`, `set_alpha`, `set_scaleX`, `set_scaleY`, `substring`  
**Reads:** `CogOrder`, `CustomLists`, `FlagUnlock`, `FlagsPlaced`, `GemItemsPurchased`, `GetPlayersUsernames`, `OptionsListAccount`, `TowerInfo`  

### _customEvent_WorkbenchStuff2

**Tables:** `CogMatrices[*]`, `CogMatrices[*][*][0]`, `CogMatrices[*][*][1]`, `TowerInfo[*][4]`, `TowerInfo[*][5]`

```python
if "k" in this._TRIGGEREDtext:
    if save.Tasks[5][2] == 8:
        TaskProgress(2, 8, "add", 1)
    this._TRIGGEREDtext = StringTools.replace(this._TRIGGEREDtext, "k", "")
    this._dummynumber = this._TRIGGEREDtext
    this._dummynumber4 = 0
    this._dummynumber2 = randomInt(2
      + floor(min(3, this._TRIGGEREDtext) / 2), 3
      + floor(min(3, this._TRIGGEREDtext) / 2))
    e = 0
    t = floor(this._dummynumber2)
    while e < t:
        e += 1
        this._dummynumber5 = pow(3, min(3.4, this._TRIGGEREDtext))
          + 0.25 * pow(this._GenINFO[21] / 3 + 0.7, 1.4 + 0.05 * this._TRIGGEREDtext)
        this._dummynumber2 = randomInt(1, 100 + 40 * floor(this._TRIGGEREDtext / 4))
        this._dummynumber5 = if this._dummynumber2 < 50 then floor(randomFloatBetween(0.4, 1.5)
          * this._dummynumber5) else if this._dummynumber2 < 75 then floor(randomFloatBetween(0.4, 2)
          * this._dummynumber5) else floor(randomFloatBetween(0.4, 3)
          * this._dummynumber5)
        this._dummynumber4 += this._dummynumber5
          / (pow(3, this._TRIGGEREDtext)
          + 0.25 * pow(this._GenINFO[21] / 3 + 0.7, 1.4 + 0.05 * this._TRIGGEREDtext))
        this._dummynumber2 = randomInt(1, 100)
        if this._dummynumber2 < 69:
            i = save.CogMap[floor(this._dummynumber3)]
            i.a = round(this._dummynumber5 + save.CogMap[floor(this._dummynumber3)].a)
        elif this._dummynumber2 < 89 and this._TRIGGEREDtext != 4:
            i = save.CogMap[floor(this._dummynumber3)]
            i.c = round(pow(this._dummynumber5, 0.8)
              + save.CogMap[floor(this._dummynumber3)].c)
        else:
            n = save.CogMap[floor(this._dummynumber3)]
            n.d = max(floor(pow(this._dummynumber5, 0.4)
              + 10 * getLOG(this._dummynumber5)
              - 5), 2) + save.CogMap[floor(this._dummynumber3)].d
    if this._dummynumber == 0:
        this._dummynumber = this._dummynumber3
        this._DummyText = "none"
        if randomFloat() < 0.1:
            if randomFloat() < 0.5:
                save.CogMap[floor(this._dummynumber3)].h = "adjacent"
                this._DummyText = "ad"
            else:
                save.CogMap[floor(this._dummynumber3)].h = "diagonal"
                this._DummyText = "di"
            i = save.CogMap[floor(this._dummynumber3)]
            i.e = randomInt(5, 10)
        if "none" == this._DummyText:
            if this._dummynumber4 < 3 + this._TRIGGEREDtext
                or this._dummynumber4 / (3 + this._TRIGGEREDtext) == 0:
                this._DummyText = "Cog0A00"
            elif len(save.CogMap[floor(this._dummynumber3)]) == 1:
                this._DummyText = "Cog0A"
                  + min(WorkbenchStuff("CogRewardPsuffix", this._dummynumber4
                  / (3 + this._TRIGGEREDtext), 0), 1)
            else:
                this._DummyText = "Cog0B"
                  + min(WorkbenchStuff("CogRewardPsuffix", this._dummynumber4
                  / (3 + this._TRIGGEREDtext), 0), 1)
        else:
            this._DummyText = "Cog0" + this._DummyText
    elif this._dummynumber == 1:
        this._dummynumber = this._dummynumber3
        this._DummyText = "none"
        if randomFloat() < 0.25:
            if randomFloat() < 0.8:
                if randomFloat() < 0.5:
                    save.CogMap[floor(this._dummynumber3)].h = "adjacent"
                    this._DummyText = "ad"
                else:
                    save.CogMap[floor(this._dummynumber3)].h = "diagonal"
                    this._DummyText = "di"
            elif randomFloat() < 0.25:
                this._DummyText = "up"
                save.CogMap[floor(this._dummynumber3)].h = "up"
            elif randomFloat() < 0.334:
                save.CogMap[floor(this._dummynumber3)].h = "down"
                this._DummyText = "do"
            elif randomFloat() < 0.5:
                save.CogMap[floor(this._dummynumber3)].h = "left"
                this._DummyText = "le"
            else:
                save.CogMap[floor(this._dummynumber3)].h = "right"
                this._DummyText = "ri"
            if randomFloat() < 0.7:
                i = save.CogMap[floor(this._dummynumber3)]
                i.e = randomInt(8, 15)
            else:
                i = save.CogMap[floor(this._dummynumber3)]
                i.g = randomInt(8, 15)
        if "none" == this._DummyText:
            if this._dummynumber4 < 3 + this._TRIGGEREDtext
                or WorkbenchStuff("CogRewardPsuffix", this._dummynumber4 / (3 + this._TRIGGEREDtext), 0) == 0:
                this._DummyText = "Cog1A00"
            elif len(save.CogMap[floor(this._dummynumber3)]) == 1:
                this._DummyText = "Cog1A"
                  + min(WorkbenchStuff("CogRewardPsuffix", this._dummynumber4
                  / (3 + this._TRIGGEREDtext), 0), 2)
            else:
                this._DummyText = "Cog1B"
                  + min(WorkbenchStuff("CogRewardPsuffix", this._dummynumber4
                  / (3 + this._TRIGGEREDtext), 0), 2)
        else:
            this._DummyText = "Cog1" + this._DummyText
    elif this._dummynumber == 2:
        this._dummynumber = this._dummynumber3
        this._DummyText = "none"
        if randomFloat() < 0.1:
            if randomFloat() < 0.6:
                if randomFloat() < 0.5:
                    save.CogMap[floor(this._dummynumber3)].h = "adjacent"
                    this._DummyText = "ad"
                else:
                    save.CogMap[floor(this._dummynumber3)].h = "diagonal"
                    this._DummyText = "di"
            elif randomFloat() < 0.8:
                if randomFloat() < 0.25:
                    this._DummyText = "up"
                    save.CogMap[floor(this._dummynumber3)].h = "up"
                elif randomFloat() < 0.334:
                    save.CogMap[floor(this._dummynumber3)].h = "down"
                    this._DummyText = "do"
                elif randomFloat() < 0.5:
                    save.CogMap[floor(this._dummynumber3)].h = "left"
                    this._DummyText = "le"
                else:
                    save.CogMap[floor(this._dummynumber3)].h = "right"
                    this._DummyText = "ri"
            elif randomFloat() < 0.5:
                save.CogMap[floor(this._dummynumber3)].h = "row"
                this._DummyText = "ro"
            else:
                save.CogMap[floor(this._dummynumber3)].h = "column"
                this._DummyText = "co"
            if randomFloat() < 0.65:
                i = save.CogMap[floor(this._dummynumber3)]
                i.e = randomInt(12, 40)
            elif randomFloat() < 0.4:
                i = save.CogMap[floor(this._dummynumber3)]
                i.g = randomInt(12, 40)
            elif randomFloat() < 0.5:
                i = save.CogMap[floor(this._dummynumber3)]
                i.f = randomInt(12, 40)
            else:
                i = save.CogMap[floor(this._dummynumber3)]
                i.k = randomInt(12, 40)
        if "none" == this._DummyText:
            if this._dummynumber4 < 3 + this._TRIGGEREDtext
                or this._dummynumber4 / (3 + this._TRIGGEREDtext) == 0:
                this._DummyText = "Cog2A00"
            elif len(save.CogMap[floor(this._dummynumber3)]) == 1:
                this._DummyText = "Cog2A"
                  + min(WorkbenchStuff("CogRewardPsuffix", this._dummynumber4
                  / (3 + this._TRIGGEREDtext), 0), 3)
            else:
                this._DummyText = "Cog2B"
                  + min(WorkbenchStuff("CogRewardPsuffix", this._dummynumber4
                  / (3 + this._TRIGGEREDtext), 0), 3)
        else:
            this._DummyText = "Cog2" + this._DummyText
    elif this._dummynumber == 3:
        this._dummynumber = this._dummynumber3
        this._DummyText = "none"
        if randomFloat() < 0.1:
            if randomFloat() < 0.6:
                if randomFloat() < 0.25:
                    this._DummyText = "up"
                    save.CogMap[floor(this._dummynumber3)].h = "up"
                elif randomFloat() < 0.334:
                    save.CogMap[floor(this._dummynumber3)].h = "down"
                    this._DummyText = "do"
                elif randomFloat() < 0.5:
                    save.CogMap[floor(this._dummynumber3)].h = "left"
                    this._DummyText = "le"
                else:
                    save.CogMap[floor(this._dummynumber3)].h = "right"
                    this._DummyText = "ri"
            elif randomFloat() < 0.4:
                save.CogMap[floor(this._dummynumber3)].h = "row"
                this._DummyText = "ro"
            elif randomFloat() < 0.8:
                save.CogMap[floor(this._dummynumber3)].h = "column"
                this._DummyText = "co"
            else:
                save.CogMap[floor(this._dummynumber3)].h = "corners"
                this._DummyText = "cr"
            if randomFloat() < 0.5:
                i = save.CogMap[floor(this._dummynumber3)]
                i.e = randomInt(20, 65)
            elif randomFloat() < 0.3:
                i = save.CogMap[floor(this._dummynumber3)]
                i.g = randomInt(20, 65)
            elif randomFloat() < 0.3:
                i = save.CogMap[floor(this._dummynumber3)]
                i.f = randomInt(20, 65)
            else:
                i = save.CogMap[floor(this._dummynumber3)]
                i.j = randomInt(20, 65)
        if "none" == this._DummyText:
            if this._dummynumber4 < 3 + this._TRIGGEREDtext
                or this._dummynumber4 / (3 + this._TRIGGEREDtext) == 0:
                this._DummyText = "Cog3A00"
            elif len(save.CogMap[floor(this._dummynumber3)]) == 1:
                this._DummyText = "Cog3A"
                  + min(WorkbenchStuff("CogRewardPsuffix", this._dummynumber4
                  / (3 + this._TRIGGEREDtext), 0), 4)
            else:
                this._DummyText = "Cog3B"
                  + min(WorkbenchStuff("CogRewardPsuffix", this._dummynumber4
                  / (3 + this._TRIGGEREDtext), 0), 4)
        else:
            this._DummyText = "Cog3" + this._DummyText
    else:
        this._dummynumber = this._dummynumber3
        this._DummyText = "CogCry0"
        e = 0
        while e < 5:
            s = e++
            if not (randomFloat() < 0.35):
                break
            this._DummyText = "CogCry" + round(s + 1)
            if "e" in save.CogMap[floor(this._dummynumber3)]:
                n = save.CogMap[floor(this._dummynumber3)]
                if "e" in save.CogMap[floor(this._dummynumber3)]:
                    deleten.e
            if "f" in save.CogMap[floor(this._dummynumber3)]:
                t = save.CogMap[floor(this._dummynumber3)]
                if "f" in save.CogMap[floor(this._dummynumber3)]:
                    deletet.f
            if "h" in save.CogMap[floor(this._dummynumber3)]:
                t = save.CogMap[floor(this._dummynumber3)]
                if "h" in save.CogMap[floor(this._dummynumber3)]:
                    deletet.h
            if randomFloat() < 0.25:
                save.CogMap[floor(this._dummynumber3)].h = "row"
            elif randomFloat() < 0.334:
                save.CogMap[floor(this._dummynumber3)].h = "column"
            if "h" in save.CogMap[floor(this._dummynumber3)]:
                if randomFloat() < 0.5:
                    t = save.CogMap[floor(this._dummynumber3)]
                    t.e = round(randomInt(30, 40) + 23 * (s + 1))
                else:
                    t = save.CogMap[floor(this._dummynumber3)]
                    t.f = round(randomInt(30, 40) + 23 * (s + 1))
    save.CogOrder[floor(this._dummynumber)] = this._DummyText
    this._TRIGGEREDtext = "i" + (this._dummynumber
      - 15 * floor((this._dummynumber - 108) / 15))
    this._customEvent_WorkbenchStuff()
this._TRIGGEREDtext.indexOf("l")
if "m" in this._TRIGGEREDtext:
    t = len(save.CogOrder)
    for s in range(t): # walks save.CogOrder[0..t - 1], save.CogMap[0..t - 1]
        if "Player_" in str(save.CogOrder[s]):
            this._DummyMap = new StringMap()
            i = this._DummyMap
            i.a = WorkbenchStuff(
                "PlayerBuildSpd",
                save.GetPlayersUsernames.indexOf(str(save.CogOrder[s]).substring(7, len(str(save.CogOrder[s])))), 0
            )
            i = this._DummyMap
            i.b = WorkbenchStuff(
                "PlayerConExp",
                save.GetPlayersUsernames.indexOf(str(save.CogOrder[s]).substring(7, len(str(save.CogOrder[s])))), 0
            )
            n = this._DummyMap
            n.c = pow(this._DummyMap.a, 0.85)
              / 1.5 * WorkbenchStuff("ExtraFlaggyRatemulti", 0, 0)
            n = this._DummyMap
            n.a = this._DummyMap.a * WorkbenchStuff("ExtraBuildSPDmulti", 0, 0)
            save.CogMap[s] = this._DummyMap
    e = 0
    while e < 96:
        s = e++
        if "CogZA0" in str(save.CogOrder[s]):
            n = save.CogMap[s]
            if "h" in save.CogMap[s]:
                deleten.h
            t = save.CogMap[s]
            if "e" in save.CogMap[s]:
                deletet.e
            i = save.CogMap[s]
            if "f" in save.CogMap[s]:
                t = save.CogMap[s]
                if "f" in save.CogMap[s]:
                    deletet.f
    for s in range(96): # walks save.CogOrder[0..95], save.CogOrder[1..96], save.CogOrder[12..107], save.CogOrder[13..108], save.CogMap[0..95], save.CogMap[1..96], save.CogMap[12..107], save.CogMap[13..108]
        if "CogZA00" == save.CogOrder[s]:
            this._dummynumber3 = s
            this._dummynumber = s - 12 * floor(s / 12)
            this._dummynumber2 = floor(s / 12)
            if this._dummynumber < 11
                and this._dummynumber2 < 7
                and "CogZA01" == save.CogOrder[s + 1]
                and "CogZA02" == save.CogOrder[s + 12]
                and "CogZA03" == save.CogOrder[s + 13]:
                save.CogMap[s].h = "everything"
                save.CogMap[s].e = 1.25
                save.CogMap[s].f = 20
                save.CogMap[s + 1].h = "everything"
                save.CogMap[s + 1].e = 1.25
                save.CogMap[s + 1].f = 20
                save.CogMap[s + 12].h = "everything"
                save.CogMap[s + 12].e = 1.25
                save.CogMap[s + 12].f = 20
                save.CogMap[s + 13].h = "everything"
                save.CogMap[s + 13].e = 1.25
                save.CogMap[s + 13].f = 20
    this._DummyList = []
    t = len(save.CogMap)
    for s in range(t): # walks save.CogMap[0..t - 1]
        this._DummyList.push(FirebaseStorage.deepCopyMap(save.CogMap[s]))
        if s in save.FlagsPlaced:
            this._DummyList[s].i = 1
    this._GenINFO[8] = this._DummyList
    for s in range(96):
        this._DRI = s
        this._dummynumber3 = -1
        if "adjacent" == this._GenINFO[8][s].h:
            this._dummynumber3 = 0
        elif "diagonal" == this._GenINFO[8][s].h:
            this._dummynumber3 = 1
        elif "left" == this._GenINFO[8][s].h:
            this._dummynumber3 = 2
        elif "right" == this._GenINFO[8][s].h:
            this._dummynumber3 = 3
        elif "up" == this._GenINFO[8][s].h:
            this._dummynumber3 = 4
        elif "down" == this._GenINFO[8][s].h:
            this._dummynumber3 = 5
        elif "corners" == this._GenINFO[8][s].h:
            this._dummynumber3 = 8
        elif "around" == this._GenINFO[8][s].h:
            this._dummynumber3 = 10
        elif "row" == this._GenINFO[8][s].h:
            for index in range(12):
                this._dummynumber2 = round(12 * floor(this._DRI / 12) + index)
                if this._dummynumber2 != this._DRI:
                    this._TRIGGEREDtext = "a"
                    this._customEvent_anotherThing()
        elif "column" == this._GenINFO[8][s].h:
            for index2 in range(8):
                this._dummynumber2 = round(this._DRI
                  - 12 * floor(this._DRI / 12)
                  + 12 * index2)
                if this._dummynumber2 != this._DRI:
                    this._TRIGGEREDtext = "a"
                    this._customEvent_anotherThing()
        elif "everything" == this._GenINFO[8][s].h:
            s = 0
            while s < 96:
                this._dummynumber2 = s++
                if this._dummynumber2 != this._DRI:
                    this._TRIGGEREDtext = "a"
                    this._customEvent_anotherThing()
        if this._dummynumber3 != -1:
            for index3 in range(len(CustomLists.CogMatrices[floor(this._dummynumber3)])):
                this._DummyList = []
                this._DummyList.push(round(this._DRI - 12 * floor(this._DRI / 12)))
                this._DummyList.push(floor(this._DRI / 12))
                this._DummyList[0] = round(this._DummyList[0]
                  + CustomLists.CogMatrices[floor(this._dummynumber3)][index3][0])
                this._DummyList[1] = round(this._DummyList[1]
                  + CustomLists.CogMatrices[floor(this._dummynumber3)][index3][1])
                if this._DummyList[0] >= 0
                    and this._DummyList[0] < 12
                    and this._DummyList[1] >= 0
                    and this._DummyList[1] < 8:
                    this._dummynumber2 = round(this._DummyList[0]
                      + 12 * this._DummyList[1])
                    this._TRIGGEREDtext = "a"
                    this._customEvent_anotherThing()
    for s in range(96):
        this._dummynumber2 = s
        this._TRIGGEREDtext = "z"
        this._customEvent_anotherThing()
    this._DummyList2 = []
    this._DummyList2.push(0)
    this._DummyList2.push(0)
    this._DummyList2.push(0)
    for s in range(len(save.CogMap)):
        temp = 0
        while temp < len((i = keys(this._GenINFO[8][s]))):
            o = i[temp++]
            if this._GenINFO[8][s][str(o)] <= 0:
                n = this._GenINFO[8][s]
                o = str(o)
                if o in n:
                    deleten[o]
        if s < 96:
            this._DummyList2[0] += this._GenINFO[8][s].a
            this._DummyList2[1] += this._GenINFO[8][s].d
            this._DummyList2[2] += this._GenINFO[8][s].c
    this._GenINFO[12] = this._DummyList2
    this._GenINFO[12][2] *= (1 + 50 * save.GemItemsPurchased[118] / 100)
    for s in range(len(save.CogMap)):
        if s in save.FlagsPlaced:
            i = this._GenINFO[8][s]
            i.i = this._GenINFO[8][s].i * WorkbenchStuff("FlagSpeed", 0, 0)
    for s in range(len(save.CogOrder)): # walks save.CogMap[0..len(save.CogOrder) - 1]
        if "Player_" in str(save.CogOrder[s]):
            if this._GenINFO[8][s].b * (1 + this._GenINFO[12][1] / 100) < 1000000:
                i = this._GenINFO[8][s]
                i.b = floor(this._GenINFO[8][s].b * (1 + this._GenINFO[12][1] / 100))
            else:
                i = this._GenINFO[8][s]
                i.b = this._GenINFO[8][s].b * (1 + this._GenINFO[12][1] / 100)
            save.CogMap[s].b = this._GenINFO[8][s].b
    this._GenINFO[12][1] *= (1 + ResearchStuff("SmallCogBonusTOTAL", 2, 0) / 100)
if "n" in this._TRIGGEREDtext:
    for index4 in range(4):
        this._DRI = 6 + index4
        if this._DRI == 6 or this._DRI == 7 or this._DRI == 9:
            if this._UIinventoryOn9[floor(this._DRI)] == 1:
                removeImage(this._UIinventory9[floor(this._DRI)])
                this._UIinventoryOn9[floor(this._DRI)] = 0
        else:
            for index5 in range(len(this._UIinventoryOn9[floor(this._DRI)])):
                if this._UIinventoryOn9[floor(this._DRI)][index5] == 1:
                    removeImage(this._UIinventory9[floor(this._DRI)][index5])
                    this._UIinventoryOn9[floor(this._DRI)][index5] = 0
    if this._UIinventoryOn9[11][0] == 1:
        removeImage(this._UIinventory9[11][0])
        this._UIinventoryOn9[11][0] = 0
if "o" in this._TRIGGEREDtext:
    this._dummynumber = round(94 + 85
      * (this._GenINFO[17] - 9 * floor(this._GenINFO[17] / 9)))
    if this._GenINFO[17] - 9 * floor(this._GenINFO[17] / 9) >= 5:
        this._dummynumber = max(9, min(428, this._dummynumber - 443))
    this._dummynumber2 = max(65, min(171, round(13
      + 104 * floor(this._GenINFO[17] / 9))))
    if this._GenINFO[17] == -1:
        this._UIinventory9[7] = addImgInst("Blank.png")
    elif save.TowerInfo[floor(this._GenINFO[17])] == 0:
        this._UIinventory9[7] = addImgInst("ConTowerB"
          + (27 + floor(this._GenINFO[17] / 9))
          + ".png")
    else:
        this._UIinventory9[7] = addImgInst("ConTowerB" + this._GenINFO[17] + ".png")
    attachImageToActor(this._UIinventory9[6], this.actor, round(this._dummynumber), round(this._dummynumber2), 1)
    attachImageToActor(this._UIinventory9[7], this.actor, round(this._dummynumber
      + 17), round(this._dummynumber2
      + 15), 1)
    this._UIinventoryOn9[6] = 1
    this._UIinventoryOn9[7] = 1
    if save.TowerInfo[floor(this._GenINFO[17])] == save.TowerInfo[floor(this._GenINFO[17] + 27)]:
        attachImageToActor(this._UIinventory9[11][0], this.actor, round(this._dummynumber
          + 102), round(this._dummynumber2
          + 51), 1)
        this._UIinventoryOn9[11][0] = 1
        attachImageToActor(this._UIinventory9[9], this.actor, round(this._dummynumber
          + 102), round(this._dummynumber2
          + 52), 1)
        this._UIinventoryOn9[9] = 1
    else:
        this._UIinventory9[8][0] = addImgInst(CustomLists.TowerInfo[floor(this._GenINFO[17])][4]
          + "_x1.png")
        attachImageToActor(this._UIinventory9[8][0], this.actor, round(this._dummynumber
          + 82), round(this._dummynumber2
          + 38), 1)
        this._UIinventoryOn9[8][0] = 1
        this._UIinventory9[8][1] = addImgInst(CustomLists.TowerInfo[floor(this._GenINFO[17])][5]
          + "_x1.png")
        attachImageToActor(this._UIinventory9[8][1], this.actor, round(this._dummynumber
          + 164), round(this._dummynumber2
          + 38), 1)
        this._UIinventoryOn9[8][1] = 1
if "p" in this._TRIGGEREDtext:
    this._DRI = 5
    for n in range(len(this._UIinventoryOn9[floor(this._DRI)])):
        if this._UIinventoryOn9[floor(this._DRI)][n] == 1:
            removeImage(this._UIinventory9[floor(this._DRI)][n])
            this._UIinventoryOn9[floor(this._DRI)][n] = 0
    this._DRI = 10
    for n in range(len(this._UIinventoryOn9[floor(this._DRI)])):
        if this._UIinventoryOn9[floor(this._DRI)][n] == 1:
            removeImage(this._UIinventory9[floor(this._DRI)][n])
            this._UIinventoryOn9[floor(this._DRI)][n] = 0
    e = 0
    while e < 8:
        s = e
        e += 1
        if s < WorkbenchStuff("TowerBuildSlots", 0, 0):
            if s < WorkbenchStuff("TotalGildedSlots", 0, 0):
                this._UIinventory9[5][s] = addImgInst("ConLoadout2.png")
            else:
                this._UIinventory9[5][s] = addImgInst("ConLoadout0.png")
        else:
            this._UIinventory9[5][s] = addImgInst("ConLoadout1.png")
        attachImageToActor(this._UIinventory9[5][s], this.actor, round(166
          + 75 * s), 391, 1)
        this._UIinventoryOn9[5][s] = 1
        if save.TowerInfo[54 + s] == -1:
            this._UIinventory9[10][s] = addImgInst("Blank.png")
        elif save.TowerInfo[floor(save.TowerInfo[54 + s])] == 0:
            this._UIinventory9[10][s] = addImgInst("ConTowerB"
              + (27 + floor(save.TowerInfo[54 + s] / 9))
              + ".png")
        else:
            this._UIinventory9[10][s] = addImgInst("ConTowerB"
              + save.TowerInfo[54 + s] + ".png")
        attachImageToActor(this._UIinventory9[10][s], this.actor, round(166
          + 75 * s), 391, 1)
        this._UIinventoryOn9[10][s] = 1
```

**Uses:** `ResearchStuff`, `TaskProgress`, `WorkbenchStuff`, `_customEvent_WorkbenchStuff`, `_customEvent_anotherThing`, `addImgInst`, `getLOG`, `indexOf`, `push`, `substring`  
**Reads:** `CogMap`, `CogOrder`, `CustomLists`, `FlagsPlaced`, `GemItemsPurchased`, `GetPlayersUsernames`, `Tasks`, `TowerInfo`  

### _customEvent_anotherThing

**Tables:** `MapDetails`, `MapDetails[*][0]`, `MapDetails[*][0][*]`, `TrappingInfo`, `TrappingInfo[*][2]`

```python
GetPlayersUsernames_entry2 = save.GetPlayersUsernames[floor(this._dummynumber / 8)]
entry_entry = str(GetPlayersUsernames_entry2)
if "a" in this._TRIGGEREDtext:
    e = this._GenINFO[8][floor(this._dummynumber2)]
    e.eT = this._GenINFO[8][floor(this._dummynumber2)].eT
      + this._GenINFO[8][floor(this._DRI)].e
    e = this._GenINFO[8][floor(this._dummynumber2)]
    e.fT = this._GenINFO[8][floor(this._dummynumber2)].fT
      + this._GenINFO[8][floor(this._DRI)].f
    e = this._GenINFO[8][floor(this._dummynumber2)]
    e.gT = this._GenINFO[8][floor(this._dummynumber2)].gT
      + this._GenINFO[8][floor(this._DRI)].g
    e = this._GenINFO[8][floor(this._dummynumber2)]
    e.jT = this._GenINFO[8][floor(this._dummynumber2)].jT
      + this._GenINFO[8][floor(this._DRI)].j
if "z" in this._TRIGGEREDtext:
    e = this._GenINFO[8][floor(this._dummynumber2)]
    e.a = this._GenINFO[8][floor(this._dummynumber2)].a
      * (1 + this._GenINFO[8][floor(this._dummynumber2)].eT / 100)
    e = this._GenINFO[8][floor(this._dummynumber2)]
    e.b = this._GenINFO[8][floor(this._dummynumber2)].b
      * (1 + this._GenINFO[8][floor(this._dummynumber2)].fT / 100)
    e = this._GenINFO[8][floor(this._dummynumber2)]
    e.c = this._GenINFO[8][floor(this._dummynumber2)].c
      * (1 + this._GenINFO[8][floor(this._dummynumber2)].gT / 100)
    e = this._GenINFO[8][floor(this._dummynumber2)]
    e.i = this._GenINFO[8][floor(this._dummynumber2)].i
      * (1 + this._GenINFO[8][floor(this._dummynumber2)].jT / 100)
if "b" in this._TRIGGEREDtext:
    for index in range(4):
        this._DRI = 37 + index
        if this._DRI != 37 and this._DRI != 99:
            for index2 in range(len(this._UIinventoryOn9[floor(this._DRI)])):
                if this._UIinventoryOn9[floor(this._DRI)][index2] == 1:
                    removeImage(this._UIinventory9[floor(this._DRI)][index2])
                    this._UIinventoryOn9[floor(this._DRI)][index2] = 0
    this._DRI = 27
    for e in range(len(this._UIinventoryOn9[floor(this._DRI)])):
        if this._UIinventoryOn9[floor(this._DRI)][e] == 1:
            removeImage(this._UIinventory9[floor(this._DRI)][e])
            this._UIinventoryOn9[floor(this._DRI)][e] = 0
    this._DRI = 28
    for e in range(len(this._UIinventoryOn9[floor(this._DRI)])):
        if this._UIinventoryOn9[floor(this._DRI)][e] == 1:
            removeImage(this._UIinventory9[floor(this._DRI)][e])
            this._UIinventoryOn9[floor(this._DRI)][e] = 0
if "c" in this._TRIGGEREDtext:
    this._GenINFO[29] = 1
    for s in range(12):
        if "Blank" != save.Printer[floor(2 * (s + 5 * floor(s / 2)) + 84 * this._GenINFO[27] + 15)]:
            this._GenINFO[29] = 0
            break
    for s in range(30):
        if floor(s / 5) + 6 * this._GenINFO[27] < len(save.GetPlayersUsernames)
            and floor(s / 5) + 6 * this._GenINFO[27] < save.TowerInfo[0]:
            attachImageToActor(this._UIinventory9[38][s], this.actor, 313
              + 43 * (s - 5 * floor(s / 5)), 35
              + 76 * floor(s / 5), 1)
            if s - 5 * floor(s / 5) >= WorkbenchStuff("PrinterSampleSlots", floor(s / 5) + 6 * this._GenINFO[27], 0):
                setFilterForImage(
                    this._UIinventory9[38][s],
                    createBrightnessFilter(-30)
                )
            this._UIinventoryOn9[38][s] = 1
            this._UIinventory9[39][s] = addImgInst(save.Printer[floor(2
              * (s + 2 * floor(s / 5)) + 84
              * this._GenINFO[27] + 5)] + "_x1.png")
            attachImageToActor(this._UIinventory9[39][s], this.actor, 316
              + 43 * (s - 5 * floor(s / 5)), 38
              + 76 * floor(s / 5), 1)
            this._UIinventoryOn9[39][s] = 1
    for s in range(30):
        if floor(s / 5) + 6 * this._GenINFO[27] < len(save.GetPlayersUsernames)
            and floor(s / 5) + 6 * this._GenINFO[27] < save.TowerInfo[0]:
            attachImageToActor(this._UIinventory9[38][30
              + s], this.actor, 727 + 43
              * (s - 5 * floor(s / 5)), 35
              + 76 * floor(s / 5), 1)
            if s - 5 * floor(s / 5) + 5 >= WorkbenchStuff("PrinterSampleSlots", floor(s / 5) + 6 * this._GenINFO[27], 0):
                setFilterForImage(
                    this._UIinventory9[38][30 + s],
                    createBrightnessFilter(-30)
                )
            this._UIinventoryOn9[38][30 + s] = 1
            this._UIinventory9[39][30 + s] = addImgInst(save.PrinterXtra[floor(2
              * s + 60 * this._GenINFO[27])]
              + "_x1.png")
            attachImageToActor(this._UIinventory9[39][30
              + s], this.actor, 730 + 43
              * (s - 5 * floor(s / 5)), 38
              + 76 * floor(s / 5), 1)
            this._UIinventoryOn9[39][30 + s] = 1
    for s in range(12):
        this._UIinventory9[40][s] = addImgInst(save.Printer[floor(2
          * (s + 5 * floor(s / 2)) + 84
          * this._GenINFO[27] + 15)] + ".png")
        attachImageToActor(this._UIinventory9[40][s], this.actor, 550
          + 81 * (s - 2 * floor(s / 2)), 12
          + 76 * floor(s / 2), 1)
        this._UIinventoryOn9[40][s] = 1
    for s in range(2):
        this._DRI = 1 - s
        for index3 in range(6):
            if this._GenINFO[27] != -1
                and this._UIinventoryOn9[round(27 + this._DRI)][floor(index3 + 6 * this._GenINFO[27])] == 1:
                removeImage(this._UIinventory9[round(27
                  + this._DRI)][floor(index3
                  + 6 * this._GenINFO[27])])
                this._UIinventoryOn9[round(27
                  + this._DRI)][floor(index3
                  + 6 * this._GenINFO[27])] = 0
            if save.TowerInfo[0] > index3 + 6 * this._GenINFO[27]
                and len(save.GetPlayersUsernames) > index3 + 6 * this._GenINFO[27]:
                if this._DRI == 0:
                    this._UIinventory9[round(27
                      + this._DRI)][floor(index3
                      + 6 * this._GenINFO[27])].set_scaleY(2)
                    this._UIinventory9[round(27
                      + this._DRI)][floor(index3
                      + 6 * this._GenINFO[27])].set_scaleX(2)
                attachImageToActor(this._UIinventory9[round(27
                  + this._DRI)][floor(index3
                  + 6 * this._GenINFO[27])], this.actor, floor(252
                  + 22 * this._DRI), floor(20
                  + 36 * this._DRI + 76 * index3), 1)
                this._UIinventoryOn9[round(27
                  + this._DRI)][floor(index3
                  + 6 * this._GenINFO[27])] = 1
if "d" in this._TRIGGEREDtext:
    if save.TimeAway.Printer > 100000:
        this._dummynumber = save.TimeAway.GlobalTime - save.TimeAway.Printer
        if this._dummynumber > 3600:
            this._dummynumber = floor(
                (
                    save.TimeAway.GlobalTime
                    - save.TimeAway.Printer
                ) / 3600
            )
            e = save.TimeAway
            e.Printer = save.TimeAway.Printer + 3600 * this._dummynumber
            this._dummynumber2 = min(
                save.TowerInfo[0],
                len(save.GetPlayersUsernames)
            )
            for index4 in range(floor(this._dummynumber2)):
                this._DRI = index4
                for index5 in range(2):
                    Printer_entry2 = save.Printer[round(16
                      + 2 * (index5 + 7 * this._DRI))]
                    Printer_entry = save.Printer[round(15
                      + 2 * (index5 + 7 * this._DRI))]
                    if "Blank" != Printer_entry
                        and Printer_entry2 * this._dummynumber > 0:
                        this._DNprint = 0.1 + WorkbenchStuff("ExtraPrinting", this._DRI, 0)
                          * Printer_entry2 * this._dummynumber
                        if Printer_entry in save.ChestOrder:
                            if save.ChestQuantity[save.ChestOrder.indexOf(Printer_entry)] >= 1050000000:
                                ActionBlock(
                                    "GiveAtoms", "0",
                                    (
                                        save.ChestQuantity[save.ChestOrder.indexOf(Printer_entry)]
                                          - 1050000000
                                    ) / 10000000, 0
                                )
                            if this._DNprint + save.ChestQuantity[save.ChestOrder.indexOf(Printer_entry)] > 1050000000:
                                this._DNprint -= 1050000000
                                  - save.ChestQuantity[save.ChestOrder.indexOf(Printer_entry)]
                                save.ChestQuantity[save.ChestOrder.indexOf(Printer_entry)] = 1050000000
                                ActionBlock("GiveAtoms", "0", this._DNprint
                                  / 10000000, 0)
                                this._DNprint = 0
                        if this._DNprint >= 1050000000:
                            this._DNprint = 1050000000
                        save.DummyText2 = "YESputInChest8910nocap"
                        save.DummyText2 = str(GiveItem(str(Printer_entry), round(this._DNprint)))
                        TaskProgress(2, 3, "add", Printer_entry2 * this._dummynumber)
    else:
        e = save.TimeAway
        e.Printer = save.TimeAway.GlobalTime
if "h" in this._TRIGGEREDtext:
    for index6 in range(1):
        this._DRI = index6
        save.dummyActor = []
        temp = save.dummyActor
        e = save.OtherPlayers
        t = str(save.UserInfo[0])
        temp.push(e[t].ActorEvents_20._HelmetActor)
        e = []
        save.DummyList = e
        save.DummyList.push(save.dummyActor[0].getAnimation())
        save.DummyList.push(save.dummyActor[0].getCurrentFrame())
        save.dummyActor[0].setAnimation("1")
        for e in range(len(save.GetPlayersUsernames)):
            temp = save.PlayerDATABASE
            t = str(save.GetPlayersUsernames[e])
            if "Blank" != temp[t].EquipmentOrder[0][8]:
                t = save.PlayerDATABASE
                u = "EquipmentHats38" != t[str(save.GetPlayersUsernames[e])].EquipmentOrder[0][8]
            else:
                u = false
            if u:
                o = Engine.engine
                temp = save.PlayerDATABASE
                save.DummyText = str(temp[str(save.GetPlayersUsernames[e])].EquipmentOrder[0][8])
            else:
                t = Engine.engine
                temp = save.PlayerDATABASE
                save.DummyText = str(temp[str(save.GetPlayersUsernames[e])].EquipmentOrder[0][0])
            if "Blank" != save.DummyText:
                o = save.dummyActor[0]
                temp = save.ItemDefinitionsGET
                o.setCurrentFrame(floor(temp[save.DummyText].ID + 2))
            else:
                save.dummyActor[0].setCurrentFrame(0)
            if this._UIinventoryOn9[floor(27 + 2 * this._DRI)][e] == 1:
                removeImage(this._UIinventory9[floor(27 + 2 * this._DRI)][e])
                this._UIinventoryOn9[floor(27 + 2 * this._DRI)][e] = 0
            this._UIinventory9[floor(27
              + 2 * this._DRI)][e] = new BitmapWrapper(new Bitmap(getImageForActor(save.dummyActor[0])))
            this._UIinventory9[floor(27 + 2 * this._DRI)][e].set_scaleY(2)
            this._UIinventory9[floor(27 + 2 * this._DRI)][e].set_scaleX(2)
        this.actor.setAnimation(str(save.DummyList[0]))
        this.actor.setCurrentFrame(floor(save.DummyList[1]))
if "e" in this._TRIGGEREDtext:
    this._DRI = 27
    for e in range(len(this._UIinventoryOn9[floor(this._DRI)])):
        if this._UIinventoryOn9[floor(this._DRI)][e] == 1:
            removeImage(this._UIinventory9[floor(this._DRI)][e])
            this._UIinventoryOn9[floor(this._DRI)][e] = 0
    this._DRI = 28
    for e in range(len(this._UIinventoryOn9[floor(this._DRI)])):
        if this._UIinventoryOn9[floor(this._DRI)][e] == 1:
            removeImage(this._UIinventory9[floor(this._DRI)][e])
            this._UIinventoryOn9[floor(this._DRI)][e] = 0
    this._DRI = 44
    if this._UIinventoryOn9[floor(this._DRI)] == 1:
        removeImage(this._UIinventory9[floor(this._DRI)])
        this._UIinventoryOn9[floor(this._DRI)] = 0
    this._DRI = 45
    for index7 in range(len(this._UIinventoryOn9[floor(this._DRI)])):
        if this._UIinventoryOn9[floor(this._DRI)][index7] == 1:
            removeImage(this._UIinventory9[floor(this._DRI)][index7])
            this._UIinventoryOn9[floor(this._DRI)][index7] = 0
if "f" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory9[44], this.actor, 148, 58, 1)
    this._UIinventoryOn9[44] = 1
    for s in range(2):
        this._DRI = 1 - s
        for index8 in range(6):
            if this._GenINFO[40] != -1
                and this._UIinventoryOn9[round(27 + this._DRI)][floor(index8 + 6 * this._GenINFO[40])] == 1:
                removeImage(this._UIinventory9[round(27
                  + this._DRI)][floor(index8
                  + 6 * this._GenINFO[40])])
                this._UIinventoryOn9[round(27
                  + this._DRI)][floor(index8
                  + 6 * this._GenINFO[40])] = 0
            if len(save.GetPlayersUsernames) > index8 + 6 * this._GenINFO[40]:
                if this._DRI == 0:
                    this._UIinventory9[round(27
                      + this._DRI)][floor(index8
                      + 6 * this._GenINFO[40])].set_scaleY(2)
                    this._UIinventory9[round(27
                      + this._DRI)][floor(index8
                      + 6 * this._GenINFO[40])].set_scaleX(2)
                attachImageToActor(this._UIinventory9[round(27
                  + this._DRI)][floor(index8
                  + 6 * this._GenINFO[40])], this.actor, floor(195
                  + 22 * this._DRI), floor(90
                  + 36 * this._DRI + 55 * index8), 1)
                this._UIinventoryOn9[round(27
                  + this._DRI)][floor(index8
                  + 6 * this._GenINFO[40])] = 1
    for s in range(len(this._UIinventory9[45])):
        entry_entry = str(save.GetPlayersUsernames[floor(floor(s / 8)
          + 6 * this._GenINFO[40])])
        if floor(s / 8) + 6 * this._GenINFO[40] < len(save.GetPlayersUsernames):
            if save.GetPlayersUsernames[floor(floor(s / 8) + 6 * this._GenINFO[40])] == save.UserInfo[0]:
                if save.PlacedTraps[s - 8 * floor(s / 8)][0] == -1:
                    temp = s - 8 * floor(s / 8)
                    e = save.ItemDefinitionsGET
                    if temp < round(e[str(save.EquipmentOrder[1][4])].ID + TrappingStuffs("NumOfTrapsPlaceable", -33)):
                        this._UIinventory9[45][s] = addImgInst("CritterBox3.png")
                    else:
                        this._UIinventory9[45][s] = addImgInst("CritterBox2.png")
                else:
                    this._UIinventory9[45][s] = addImgInst(CustomLists.TrappingInfo[floor(TrappingStuffs("MapNumToListNum", save.PlacedTraps[s
                      - 8 * floor(s / 8)][0]))][2]
                      + "_x1.png")
            else:
                temp = save.PlayerDATABASE
                t = entry_entry
                if temp[t].PldTraps[s - 8 * floor(s / 8)][0] == -1:
                    u = s - 8 * floor(s / 8)
                    t = save.ItemDefinitionsGET
                    temp = save.PlayerDATABASE
                    if u < round(t[str(temp[entry_entry].EquipmentOrder[1][4])].ID + TrappingStuffs("NumOfTrapsPlaceable", -33)):
                        this._UIinventory9[45][s] = addImgInst("CritterBox3.png")
                    else:
                        this._UIinventory9[45][s] = addImgInst("CritterBox2.png")
                else:
                    o = this._UIinventory9[45]
                    e = CustomLists.TrappingInfo
                    temp = save.PlayerDATABASE
                    o[s] = addImgInst(e[floor(TrappingStuffs("MapNumToListNum", temp[entry_entry].PldTraps[s
                      - 8 * floor(s / 8)][0]))][2]
                      + "_x1.png")
        else:
            this._UIinventory9[45][s] = addImgInst("Blank.png")
        attachImageToActor(this._UIinventory9[45][s], this.actor, 290
          + 58 * (s - 8 * floor(s / 8)), 102
          + 55 * floor(s / 8), 1)
        this._UIinventoryOn9[45][s] = 1
if "g" in this._TRIGGEREDtext:
    this._dummynumber = StringTools.replace(this._TRIGGEREDtext, "g", "")
    if this._GenINFO[52] == 1:
        this._dummynumber6 = 0
        if floor(this._dummynumber / 8) < len(save.GetPlayersUsernames):
            if GetPlayersUsernames_entry2 != save.UserInfo[0]:
                e = save.PlayerDATABASE
                if e[entry_entry].PldTraps[floor(this._dummynumber - 8 * floor(this._dummynumber / 8))][0] != -1:
                    this._dummynumber6 = 1
                save.DummyList2 = []
                save.DummyList2.push(-1)
                save.DummyList2.push(0)
                save.DummyList2.push(0)
                save.DummyList2.push(0)
                save.DummyList2.push(0)
                save.DummyList2.push(0)
                save.DummyList2.push(0)
                save.DummyList2.push(0)
                save.DummyList2.push(0)
                e = save.PlayerDATABASE
                e[entry_entry].PldTraps[floor(this._dummynumber
                  - 8 * floor(this._dummynumber / 8))] = save.DummyList2
            else:
                if save.PlacedTraps[floor(this._dummynumber - 8 * floor(this._dummynumber / 8))][0] != -1:
                    this._dummynumber6 = 1
                save.DummyList2 = []
                save.DummyList2.push(-1)
                save.DummyList2.push(0)
                save.DummyList2.push(0)
                save.DummyList2.push(0)
                save.DummyList2.push(0)
                save.DummyList2.push(0)
                save.DummyList2.push(0)
                save.DummyList2.push(0)
                save.DummyList2.push(0)
                save.PlacedTraps[floor(this._dummynumber
                  - 8 * floor(this._dummynumber / 8))] = save.DummyList2
            save.DummyList2 = []
            if this._dummynumber6 == 1:
                if this._UIinventoryOn9[45][floor(this._dummynumber - 48 * floor(this._dummynumber / 48))] == 1:
                    removeImage(this._UIinventory9[45][floor(this._dummynumber
                      - 48 * floor(this._dummynumber / 48))])
                this._UIinventory9[45][floor(this._dummynumber
                  - 48 * floor(this._dummynumber / 48))] = addImgInst("CritterBox3.png")
                attachImageToActor(this._UIinventory9[45][floor(this._dummynumber
                  - 48 * floor(this._dummynumber / 48))], this.actor, floor(290
                  + 58 * (this._dummynumber - 8 * floor(this._dummynumber / 8))), 102
                  + 55 * floor((this._dummynumber - 48 * floor(this._dummynumber / 48))
                  / 8), 1)
                this._UIinventoryOn9[45][floor(this._dummynumber
                  - 48 * floor(this._dummynumber / 48))] = 1
    else:
        save.DummyList = []
        if floor(this._dummynumber / 8) < len(save.GetPlayersUsernames):
            if GetPlayersUsernames_entry2 != save.UserInfo[0]:
                e = save.PlayerDATABASE
                save.DummyList = e[entry_entry].PldTraps[floor(this._dummynumber
                  - 8 * floor(this._dummynumber / 8))]
            else:
                save.DummyList = save.PlacedTraps[floor(this._dummynumber
                  - 8 * floor(this._dummynumber / 8))]
            if save.DummyList[2] >= save.DummyList[6] and save.DummyList[6] > 50:
                TaskProgress(2, 5, "add", 1)
                if GetPlayersUsernames_entry2 != save.UserInfo[0]:
                    e = save.PlayerDATABASE
                    temp = e[entry_entry].Exp0
                    e = save.PlayerDATABASE
                    temp[7] = e[entry_entry].Exp0[7] + save.DummyList[7]
                        * (TrappingStuffs("CollectAllPCTexp", 0) / 100)
                else:
                    giveEXP(
                        7,
                        save.DummyList[7]
                        * (
                            (
                                TrappingStuffs("CollectAllPCTexp", 0)
                                + Summoning("VotingBonusz", 30, 0)
                            ) / 100
                        )
                    )
                save.DummyList[2] = 0
                if ceil(save.DummyList[4] * (TrappingStuffs("CollectAllPCT", 0) / 100)) >= 1:
                    DropSomething(
                        str(save.DummyList[3]),
                        ceil(save.DummyList[4]
                          * (TrappingStuffs("CollectAllPCT", 0)
                          / 100)), 0, randomInt(0, 2), 2,
                        Player("node")[0], 0,
                        Player("actor")[0].getXCenter() - 28,
                        Player("node")[0]
                    )
                if save.DummyList[8] * (1 + TrappingStuffs("RareBonusOnOpen", 0) / 100) / round(1 + prayersReal(3, 1)) > 100 * randomFloat():
                    DropSomething(
                        save.DummyList[3] + "A",
                        round((1 + prayersReal(3, 0))
                          * TrappingStuffs("RareBonusOnOpenMULTI", 0)), 0, 5
                          * randomInt(0, 1), 6,
                        Player("node")[0], 0,
                        Player("actor")[0].getXCenter() - 28,
                        Player("node")[0]
                    )
                if pow(save.DummyList[6] / 3600 * 4, 0.62) * ArbitraryCode("CardChanceMulti") > 100 * randomFloat():
                    save.DummyNumber = round(StringTools.replace(str(save.DummyList[3]), "Critter", ""))
                    if save.DummyNumber < 4:
                        save.DummyText2 = "CardsD" + (18 + save.DummyNumber)
                    elif save.DummyNumber < 8:
                        save.DummyText2 = "CardsF" + save.DummyNumber
                    elif save.DummyNumber < 11:
                        save.DummyText2 = "CardsF" + (9 + save.DummyNumber)
                    elif save.DummyNumber == 11:
                        save.DummyText2 = "CardsF47"
                    else:
                        save.DummyText2 = "Blank"
                    if "Blank" != save.DummyText2:
                        DropSomething(
                            save.DummyText2, 1, 0, 0, 0,
                            Player("node")[0], 1,
                            Player("actor")[0].getXCenter() - 28,
                            Player("node")[0]
                        )
                ConsumeFoods(-9)
            save.DummyList = []
if "s" in this._TRIGGEREDtext:
    for s in range((8 * len(save.GetPlayersUsernames))):
        this._dummynumber = s
        if this._GenINFO[52] != 1:
            t = []
            save.DummyList = t
            if floor(this._dummynumber / 8) < len(save.GetPlayersUsernames):
                if GetPlayersUsernames_entry2 != save.UserInfo[0]:
                    s = Engine.engine
                    e = save.PlayerDATABASE
                    save.DummyList = e[entry_entry].PldTraps[floor(this._dummynumber
                      - 8 * floor(this._dummynumber / 8))]
                else:
                    save.DummyList = save.PlacedTraps[floor(this._dummynumber
                      - 8 * floor(this._dummynumber / 8))]
                if save.DummyList[2] >= save.DummyList[6] and save.DummyList[6] > 50:
                    TaskProgress(2, 5, "add", 1)
                    if GetPlayersUsernames_entry2 != save.UserInfo[0]:
                        temp = save.PlayerDATABASE
                        temp = temp[entry_entry].Exp0
                        t = save.PlayerDATABASE
                        temp[7] = t[entry_entry].Exp0[7] + save.DummyList[7]
                            * (TrappingStuffs("CollectAllPCTexp", 0) / 100)
                    else:
                        giveEXP(
                            7,
                            save.DummyList[7]
                            * (TrappingStuffs("CollectAllPCTexp", 0) / 100)
                        )
                    save.DummyList[2] = 0
                    save.DummyText2 = "YESputInChest8910nocap"
                    t = Engine.engine
                    s = str(GiveItem(str(save.DummyList[3]), floor(min(2000000000, save.DummyList[4] * (TrappingStuffs("CollectAllPCT", 0) / 100)))))
                    save.DummyText2 = s
                    if save.DummyList[8] * (1 + TrappingStuffs("RareBonusOnOpen", 0) / 100) / round(1 + prayersReal(3, 1)) > 100 * randomFloat():
                        save.DummyText2 = "YESputInChest8910nocap"
                        s = Engine.engine
                        save.DummyText2 = str(GiveItem(save.DummyList[3]
                          + "A", round((1 + prayersReal(3, 0))
                          * TrappingStuffs("RareBonusOnOpenMULTI", 0))))
                    if pow(save.DummyList[6] / 3600 * 4, 0.62) * ArbitraryCode("CardChanceMulti") > 100 * randomFloat():
                        s = Engine.engine
                        save.DummyNumber = round(StringTools.replace(str(save.DummyList[3]), "Critter", ""))
                        if save.DummyNumber < 4:
                            s = Engine.engine
                            save.DummyText2 = "CardsD" + (18 + save.DummyNumber)
                        elif save.DummyNumber < 8:
                            s = Engine.engine
                            save.DummyText2 = "CardsF" + save.DummyNumber
                        elif save.DummyNumber < 11:
                            s = Engine.engine
                            save.DummyText2 = "CardsF" + (9 + save.DummyNumber)
                        elif save.DummyNumber == 11:
                            save.DummyText2 = "CardsF47"
                        else:
                            save.DummyText2 = "Blank"
                        if "Blank" != save.DummyText2:
                            DropSomething(
                                save.DummyText2, 1, 0, 0, 0,
                                Player("node")[0], 1,
                                Player("actor")[0].getXCenter() - 28,
                                Player("node")[0]
                            )
                save.DummyList = []
if "t" == this._TRIGGEREDtext:
    save.NONdummies[55] = 0
    save.NONdummies[54] = []
    e = CustomLists
    t = CustomLists.MapDetails()
    e.MapDetails = t
    for index9 in range(len(CustomLists.MapDetails)):
        save.DummyNumber3 = index9
        for index10 in range(len(CustomLists.MapDetails[floor(save.DummyNumber3)][0])):
            t = save.PlayerDATABASE
            t = keys(t)
            o = len(t)
            u = 0
            while u < o:
                g = t[u++]
                if save.PlayerDATABASE[str(g)].KillsLeft2Advance[floor(save.DummyNumber3)][index10] <= 0
                    and save.PlayerDATABASE[str(g)].KillsLeft2Advance[floor(save.DummyNumber3)][index10] < save.KillsLeft2Advance[floor(save.DummyNumber3)][index10]:
                    save.KillsLeft2Advance[floor(save.DummyNumber3)][index10] = -1
                    if CustomLists.MapDetails[floor(save.DummyNumber3)][0][index10] - save.KillsLeft2Advance[floor(save.DummyNumber3)][index10] < 2000000:
                        save.KillsLeft2Advance[floor(save.DummyNumber3)][index10] = CustomLists.MapDetails[floor(save.DummyNumber3)][0][index10]
                          - 2000000
```

**Uses:** `ActionBlock`, `ArbitraryCode`, `ConsumeFoods`, `DropSomething`, `GiveItem`, `Player`, `Summoning`, `TaskProgress`, `TrappingStuffs`, `WorkbenchStuff`, `addImgInst`, `getAnimation`, `getCurrentFrame`, `getXCenter`, `giveEXP`, `indexOf`, `prayersReal`, `push`, `setAnimation`, `setCurrentFrame`, `set_scaleX`, `set_scaleY`  
**Reads:** `ChestOrder`, `ChestQuantity`, `CustomLists`, `DummyList`, `DummyList2`, `DummyNumber`, `DummyNumber3`, `DummyText`, `DummyText2`, `EquipmentOrder`, `GetPlayersUsernames`, `ItemDefinitionsGET`, `KillsLeft2Advance`, `NONdummies`, `OtherPlayers`, `PlacedTraps`, `PlayerDATABASE`, `Printer`, `PrinterXtra`, `TimeAway`, `TowerInfo`, `UserInfo`, `dummyActor`  

### _event_01sec

**Inputs:** `e`

**Tables:** `MapAFKtarget[*]`

```python
if this.wrapper.enabled:
    if save.MenuType == 0 and save.MenuType2 == 31 and this._UIinventoryOn9[41] == 1:
        AdjustImgInst(
            "width", this._UIinventory9[42], -100
            * ceil(max(0, min((WorkbenchStuff("BookReqTime", 0, 0) - save.TimeAway.BookLib)
              / max(WorkbenchStuff("BookReqTime", 0, 0), 1)
              * 268, 268)))
        )
    if save.NONdummies[46] == 1:
        e = 0
        i = getActorsOfType(getActorType(358))
        while e < len(i):
            n = i[e]
            e += 1
            if not (null == n or n.dead or n.recycled):
                if "Shrine" == n.getAnimation() or "BoxTrap" == n.getAnimation():
                    recycleActor(n)
        if this._GenINFO[64] == 0 and this._GenINFO[71] >= 1:
            this._GenINFO[71] -= 1
            save.DummyNumber5 = randomInt(
                0,
                floor(
                    getValueForScene(
                        save.SceneEvents_n, "_NumberOfNodes"
                    ) - 1
                )
            )
            CreateMonster(
                str(CustomLists.MapAFKtarget[floor(save.CurrentMap)]),
                save.DummyNumber5,
                randomInt(
                    floor(
                        save.NodeX[floor(save.DummyNumber5)] + 15
                    ),
                    floor(
                        save.NodeLength[floor(save.DummyNumber5)] - 15
                    )
                )
            )
        if this._GenINFO[65] < 0.1 and this._GenINFO[64] == 0:
            this._GenINFO[64] = 1
            runLater(2000, this.actor):
                this._GenINFO[68] = 1
            e = 0
            while e < len(save.MonsterHP):
                n = [e++]
                runLater(1000 * (0.01 + 0.015 * n[0]), this.actor) with e = n:
                    save.MonsterHP[e[0]] = 0
            runLater(4000, this.actor) given e:
                e = 0
                while e < len(save.MonsterHP):
                    n = [e++]
                    runLater(1000 * (0.01 + 0.015 * n[0]), this.actor) with e = n:
                        save.MonsterHP[e[0]] = 0
            AdjustImgInst("width", this._GenINFO[69], 0)
            AdjustImgInst("length", this._GenINFO[69], 0)
            attachImageToActor(this._GenINFO[69], this.actor, 325, 61, 1)
            runLater(20, this.actor):
                GrowImgInstREAL(this._GenINFO[69], 100, 100, 0.4, "Normal Out")
            runLater(300, this.actor):
                this._GenINFO[70] = 1
        else:
            this._GenINFO[65] -= 0.1
```

**Uses:** `AdjustImgInst`, `CreateMonster`, `GrowImgInstREAL`, `WorkbenchStuff`, `getAnimation`  
**Reads:** `CurrentMap`, `CustomLists`, `DummyNumber5`, `MenuType`, `MenuType2`, `MonsterHP`, `NONdummies`, `NodeLength`, `NodeX`, `SceneEvents_n`, `TimeAway`  

### _event_1secallMobDead

**Inputs:** `e`

**Tables:** `MapAFKtarget[*]`, `NonAFKmonsters`, `RANDOlist[104]`, `RANDOlist[104][*]`, `TowerInfo[*][8]`

```python
CogOrder_entry = str(save.CogOrder[floor(this._DRI2)])
if this.wrapper.enabled:
    if this._GenINFO[86] > -1:
        this._GenINFO[86] = round(this._GenINFO[86] - 1)
        if this._GenINFO[86] == 0:
            this._GenINFO[86] = -10
            s = save.OtherPlayers
            e = s[str(save.UserInfo[0])].getX()
            s = save.OtherPlayers
            temp = round(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode)
            s = save.OtherPlayers
            o = round(s[str(save.UserInfo[0])].getXCenter())
            s = save.OtherPlayers
            NetworkMove(
                e, temp, o,
                round(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode)
            )
    if "Tutorial" not in getCurrentSceneName()
        and Dungon() == -1
        and save.OptionsListAccount[525] == 0
        and save.MenuType2 != 54:
        if save.Lv0[0] > 15 and this._GenINFO[60] == 0 and save.NONdummies[41] == 0:
            this._dummynumber4 = save.TimeAway.GlobalTime - 604800
                * floor(save.TimeAway.GlobalTime / 604800)
            this._dummynumber5 = this._GenINFO[61]
            this._dummynumber3 = this._dummynumber5 - this._dummynumber4
            if this._dummynumber3 > 0 and this._dummynumber3 < 3600:
                this._GenINFO[60] = 1
                save.NONdummies[41] = 1
                this._HappyHourXoff = -200
                u = this.attributeTweens._HappyHourXoff
                if null == u:
                    (u = new TweenFloat()).doOnUpdate():
                        this._HappyHourXoff = u.value
                    this.attributeTweens._HappyHourXoff = u
                u.tween(this._HappyHourXoff, 15, Easing.expoOut, 1000)
        if this._HappyHourXoff > 0:
            this._dummynumber4 = save.TimeAway.GlobalTime - 604800
                * floor(save.TimeAway.GlobalTime / 604800)
            this._dummynumber5 = this._GenINFO[61]
            this._dummynumber3 = this._dummynumber5 - this._dummynumber4
            if not (this._dummynumber3 > 0 and this._dummynumber3 < 3600):
                g = this.attributeTweens._HappyHourXoff
                if null == g:
                    (g = new TweenFloat()).doOnUpdate():
                        this._HappyHourXoff = g.value
                    this.attributeTweens._HappyHourXoff = g
                g.tween(this._HappyHourXoff, -250, Easing.expoOut, 1000)
    if save.PixelHelperActor[8].ActorEvents_481._GenINFO[51] > 1:
        save.PixelHelperActor[8].ActorEvents_481._GenINFO[51] = 0.5
    else:
        save.PixelHelperActor[8].ActorEvents_481._GenINFO[51] = 0
    if save.MenuType == 0 and save.MenuType2 == 28 and this._UIinventoryOn9[0] == 1:
        if this._GenINFO[3] == 0 and save.OptionsListAccount[58] == 1:
            for index in range(27): # walks save.TowerInfo[66..92]
                if this._UIinventoryOn9[58][index] == 1:
                    this._dummynumber3 = save.TowerInfo[66 + index]
                    this._dummynumber4 = WorkbenchStuff("TowerBuildReq", index, 0)
                    GrowImgInstREAL(this._UIinventory9[59][index], 100
                      * floor(59 * min(1, this._dummynumber3
                      / this._dummynumber4)), 100, 0.5, "none")
        if IsXYmouseWithinBounds(0, 141, 306, 331) == 1
            and this._GenINFO[3] == 1
            and isMouseDown():
            if getMouseX() < 71:
                if this._GenINFO[6] > 0:
                    for index2 in range(15):
                        removeImage(this._UIinventory9[16][index2])
                        this._UIinventory9[16][index2] = addImgInst("CogSq1.png")
                        attachImageToActor(this._UIinventory9[16][index2], this.actor, round(3
                          + 47 * (index2 - 3 * floor(index2 / 3))), round(76
                          + 47 * floor(index2 / 3)), 1)
                        this._UIinventoryOn9[16][index2] = 1
                        this._DRI2 = round(index2 + 15 * this._GenINFO[6] + 108)
                        if "Player_" in CogOrder_entry:
                            this._DRI = 1
                            this._UIinventory9[round(29
                              + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry.substring(7, len(CogOrder_entry)))].set_alpha(0)
                            this._DRI = 0
                            this._UIinventory9[round(29
                              + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry.substring(7, len(CogOrder_entry)))].set_alpha(0)
                    this._GenINFO[6] -= 1
                    this._TRIGGEREDtext = "i110"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i108"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i109"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i110"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i111"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i112"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i113"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i114"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i115"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i116"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i117"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i118"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i119"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i120"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i121"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i122"
                    this._customEvent_WorkbenchStuff()
            elif this._GenINFO[6] < min(7, floor(WorkbenchStuff("CogSlots", 0, 0) / 15)):
                for index3 in range(15):
                    removeImage(this._UIinventory9[16][index3])
                    if index3 + 15 * (this._GenINFO[6] + 1) < WorkbenchStuff("CogSlots", 0, 0):
                        this._UIinventory9[16][index3] = addImgInst("CogSq1.png")
                    else:
                        this._UIinventory9[16][index3] = addImgInst("CogSq0.png")
                    attachImageToActor(this._UIinventory9[16][index3], this.actor, round(3
                      + 47 * (index3 - 3 * floor(index3 / 3))), round(76
                      + 47 * floor(index3 / 3)), 1)
                    this._UIinventoryOn9[16][index3] = 1
                    this._DRI2 = round(index3 + 15 * this._GenINFO[6] + 108)
                    if "Player_" in CogOrder_entry:
                        this._DRI = 1
                        this._UIinventory9[round(29
                          + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry.substring(7, len(CogOrder_entry)))].set_alpha(0)
                        this._DRI = 0
                        this._UIinventory9[round(29
                          + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry.substring(7, len(CogOrder_entry)))].set_alpha(0)
                this._GenINFO[6] = min(7, this._GenINFO[6] + 1)
                this._TRIGGEREDtext = "i110"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i108"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i109"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i110"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i111"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i112"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i113"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i114"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i115"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i116"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i117"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i118"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i119"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i120"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i121"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i122"
                this._customEvent_WorkbenchStuff()
    this._GenINFO[19] += 1
    if this._GenINFO[19] > 10
        or save.MenuType == 0
        and save.MenuType2 == 28
        and this._GenINFO[19] >= 1:
        for l in range(4): # walks save.TowerInfo[62..65]
            this._dummynumber = l
            this._dummynumber2 = 0
            for index4 in range(3):
                if "Player_" in str(save.CogOrder[floor(index4 + 3 * this._dummynumber + 96)]):
                    this._dummynumber2 += this._GenINFO[19]
                        * WorkbenchStuff("CogBuildSpdBonus", 0, 0)
                        * (
                            WorkbenchStuff(
                                "PlayerBuildSpd",
                                save.GetPlayersUsernames.indexOf(str(save.CogOrder[floor(96
                                  + 3 * this._dummynumber
                                  + index4)]).substring(7, len(str(save.CogOrder[floor(96 + 3 * this._dummynumber + index4)])))), 0
                            ) / 3600
                        )
            save.TowerInfo[62 + l] += this._dummynumber2
        for l in range(len(save.FlagsPlaced)):
            if save.FlagsPlaced[l] != -1 and save.FlagsPlaced[l] > -1:
                save.FlagUnlock[floor(save.FlagsPlaced[l])] = this._GenINFO[19] / 3600
                    * this._GenINFO[8][floor(save.FlagsPlaced[l])].i
                      + save.FlagUnlock[floor(save.FlagsPlaced[l])]
        if save.MenuType2 == 28 and this._GenINFO[3] == 1:
            for index5 in range(len(save.FlagsPlaced)):
                if save.FlagsPlaced[index5] != -1
                    and save.FlagUnlock[floor(save.FlagsPlaced[index5])] >= WorkbenchStuff("FlagReq", save.FlagsPlaced[index5], 0):
                    this._dummynumber2 = index5
                    this._TRIGGEREDtext = "g" + save.FlagsPlaced[index5]
                    save.FlagUnlock[floor(save.FlagsPlaced[index5])] = -11
                    save.FlagsPlaced[index5] = -1
                    this._customEvent_WorkbenchStuff()
        for l in range(len(save.GetPlayersUsernames)):
            this._dummynumber = save.CogOrder.indexOf(
                "Player_"
                + save.GetPlayersUsernames[l]
            )
            if this._dummynumber >= 0 and this._dummynumber < 108:
                if save.UserInfo[0] == save.GetPlayersUsernames[l]:
                    save.Exp0[8] += this._GenINFO[8][floor(this._dummynumber)].b
                      * (this._GenINFO[19] / 3600)
                else:
                    s = save.PlayerDATABASE
                    e = s[str(save.GetPlayersUsernames[l])].Exp0
                    s = save.PlayerDATABASE
                    e[8] = s[str(save.GetPlayersUsernames[l])].Exp0[8]
                      + this._GenINFO[8][floor(this._dummynumber)].b
                      * (this._GenINFO[19] / 3600)
        for l in range(floor(WorkbenchStuff("TowerBuildSlots", 0, 0))): # walks save.TowerInfo[54..53 + floor(WorkbenchStuff("TowerBuildSlots", 0, 0))]
            if save.TowerInfo[54 + l] != -1:
                if l < WorkbenchStuff("TotalGildedSlots", 0, 0):
                    save.TowerInfo[floor(save.TowerInfo[54
                      + l] + 66)] += WorkbenchStuff("TotalGildedBoostio", 0, 0)
                      * (this._GenINFO[19] / 3600)
                      * this._GenINFO[12][0]
                else:
                    save.TowerInfo[floor(save.TowerInfo[54
                      + l] + 66)] += this._GenINFO[19]
                      / 3600 * this._GenINFO[12][0]
                if this._GenINFO[17] == save.TowerInfo[54 + l]
                    and this._UIinventoryOn9[9] == 1:
                    this._dummynumber3 = save.TowerInfo[floor(66 + this._GenINFO[17])]
                    this._dummynumber4 = WorkbenchStuff("TowerBuildReq", this._GenINFO[17], 0)
                    if save.TowerInfo[floor(this._GenINFO[17])] < CustomLists.TowerInfo[floor(this._GenINFO[17])][8] + WorkbenchStuff("ExtraMaxLvAtom", CustomLists.TowerInfo[floor(this._GenINFO[17])][8], this._GenINFO[17]):
                        AdjustImgInst("width", this._UIinventory9[9], 100
                          * min(this._dummynumber3 / this._dummynumber4 * 130, 130))
                    else:
                        AdjustImgInst("width", this._UIinventory9[9], 13000)
        this._GenINFO[19] = 0
    if "Tutorial" not in getCurrentSceneName()
        and Dungon() == -1
        and (GetBuffBonuses(167, 1) > 0 or Summoning("GrimoireWraith", 0, 0) == 1)
        and this._GenINFO[78] == 0
        and save.CurrentMap != 69:
        temp = 0
        while temp < len(save.MapMonstersList):
            l = temp
            temp += 1
            if l > 0:
                if save.MapMonstersList[l].ActorEvents_1._TempMonster == 0:
                    s = save.MonsterDefinitionsGET
                    if "a" not in str(s[save.MapMonstersList[l].ActorEvents_1._MonsterType].SpecialType)
                        and save.MonsterHP[l] > 0
                        and save.MonsterAlive[l] == 1
                        and "Bug" not in save.MapMonstersList[l].ActorEvents_1._MonsterType
                        and "Prehistrium" not in save.MapMonstersList[l].ActorEvents_1._MonsterType
                        and save.MapMonstersList[l].ActorEvents_1._MonsterType not in CustomLists.NonAFKmonsters:
                        break
                if Summoning("GrimoireWraith", 0, 0) == 1
                    and Summoning("GrimoireUpgBonus", 21, 0) >= 0.1
                    and save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[100] > -2
                    and this._GenINFO[131] == 1:
                    this._GenINFO[131] = -1
                if l == round(len(save.MapMonstersList) - 1):
                    if Summoning("GrimoireWraith", 0, 0) == 1
                        and Summoning("GrimoireUpgBonus", 21, 0) >= 0.1:
                        if save.OptionsListAccount[335 = Grimoire elimination target count] < len(CustomLists.RANDOlist[104])
                            and save.MapMonstersList[0].ActorEvents_1._MonsterType == CustomLists.RANDOlist[104][floor(save.OptionsListAccount[335 = Grimoire elimination target count])]
                            and save.CurrentMap % 50 != 0:
                            if this._GenINFO[131] == 1:
                                save.OptionsListAccount[335 = Grimoire elimination target count] = round(save.OptionsListAccount[335 = Grimoire elimination target count]
                                  + 1)
                                save.DummyText = "etcPixelDropLol"
                                save.dummyDamageDealt = 0
                                save.dummyDisplayPopup = "elimination_achieved"
                            else:
                                save.DummyText = "etcPixelDropLol"
                                save.dummyDamageDealt = 0
                                save.dummyDisplayPopup = if this._GenINFO[131] == -1 then "all_targets_must_be_alive_when_entering_the_map" else "that_doesnt_count_you_left_wraith_form"
                            save.dummyDisplayEXPTYPE = "Null"
                            createRecycledActor(
                                getActorType(34), 8, 457, 2
                            )
                            save.dummyDisplayEXPTYPE = "Null"
                    elif GetBuffBonuses(167, 1) > 0:
                        this._GenINFO[78] = 1
                        runLater(2400, this.actor) given e:
                            for index6 in range(len(save.MapMonstersList)):
                                if save.MapMonstersList[index6].ActorEvents_1._TempMonster == 0:
                                    r = save.MonsterDefinitionsGET
                                    if "a" not in str(r[save.MapMonstersList[index6].ActorEvents_1._MonsterType].SpecialType):
                                        save.MonsterRespawnTime[floor(save.MapMonstersList[index6].ActorEvents_1._MonsterID
                                          + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies"))] = 0
                            runLater(500, this.actor):
                                this._GenINFO[78] = 0
                            if Talent(1, 229 = REGAL INTERVENTION) > 0.001:
                                this._GenINFO[85] = CustomLists.MapAFKtarget[floor(save.CurrentMap)]
                                if "Nothing" != this._GenINFO[85]
                                    and "Z" != this._GenINFO[85]
                                    and "a" != save.MonsterDefinitionsGET[str(this._GenINFO[85])].SpecialType
                                    and save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] == -1
                                    and randomFloat() < RoyalG("RI_chance", 0, 0)
                                    and "YES" == str(RunCodeOfType("CanWeSpawnMobs")):
                                    e = 0
                                    while e < floor(RoyalG("RI_mobs", 0, 0)):
                                        r = cache.DNSM
                                        r.WhMobNodeDNn = min(
                                            max(Player("node")[0]
                                              + randomInt(-4, 4), 0),
                                            getValueForScene(
                                                save.SceneEvents_n, "_NumberOfNodes"
                                            ) - 1
                                        )
                                        save.DummyText3 = "GraveyardMobSpawn"
                                        CreateMonster(
                                            str(this._GenINFO[85]),
                                            cache.DNSM.WhMobNodeDNn,
                                            randomInt(
                                                floor(
                                                    save.NodeX[floor(cache.DNSM.WhMobNodeDNn)]
                                                      + 30
                                                ),
                                                floor(
                                                    save.NodeLength[floor(cache.DNSM.WhMobNodeDNn)]
                                                      - 30
                                                )
                                            )
                                        )
                                        AddStatusToMonster(
                                            "StatusRoyal",
                                            getLastCreatedActor(), 300
                                        )
                                        save.DummyText3 = "bruh"
    if this._GenINFO[128] == 1:
        if Summoning("GrimoireWraith", 0, 0) != 1:
            this._GenINFO[128] = 0
            this._GenINFO[131] = 0
        if this._GenINFO[129] <= 0
            and Summoning("GrimoireWraith", 0, 0) == 1
            and Summoning("GrimoireUpgBonus", 31, 0) >= 0.1
            and save.OptionsListAccount[336 = Grimoire annihilation target count] < len(CustomLists.RANDOlist[104])
            and save.MapMonstersList[0].ActorEvents_1._MonsterType == CustomLists.RANDOlist[104][floor(save.OptionsListAccount[336 = Grimoire annihilation target count])]:
            save.OptionsListAccount[336 = Grimoire annihilation target count] = round(save.OptionsListAccount[336 = Grimoire annihilation target count]
              + 1)
            save.DummyText = "etcPixelDropLol"
            save.dummyDamageDealt = 0
            save.dummyDisplayPopup = "annihilation_achieved"
            save.dummyDisplayEXPTYPE = "Null"
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
            save.dummyDisplayEXPTYPE = "Null"
            this._GenINFO[128] = 0
        if this._GenINFO[130] <= 0:
            this._GenINFO[128] = 0
    this._GenINFO[130] -= 1
    save.PixelHelperActor[26].ActorEvents_713._GenINFO[142] = round(save.PixelHelperActor[26].ActorEvents_713._GenINFO[142]
      - 1)
    if save.PixelHelperActor[26].ActorEvents_713._GenINFO[140] == 0
        and Thingies("ReliquariumInPosession", 0, 0) == 1:
        if save.PixelHelperActor[26].ActorEvents_713._GenINFO[142] >= 0
            and save.PixelHelperActor[26].ActorEvents_713._GenINFO[141] <= 0:
            save.PixelHelperActor[26].ActorEvents_713._GenINFO[140] = 1
            save.DummyText = "etcPixelDropLol"
            save.dummyDamageDealt = 0
            save.DummyText2 = "lastlonger$"
            save.dummyDisplayPopup = "60_kills_achieved_in_just_"
              + min(59, round(65 - save.PixelHelperActor[26].ActorEvents_713._GenINFO[142]))
              + "_seconds"
            save.dummyDisplayEXPTYPE = "Null"
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
            save.DummyText = "etcPixelDropLol"
            save.dummyDamageDealt = 0
            save.dummyDisplayPopup = "reliquarium_glows_brighter"
            save.DummyText2 = "lastlonger$"
            save.dummyDisplayEXPTYPE = "Null"
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
            save.dummyDisplayEXPTYPE = "Null"
            temp = 0
            o = getActorsOfType(getActorType(47))
            while temp < len(o):
                e = o[temp]
                temp += 1
                if not (null == e or e.dead or e.recycled):
                    if e.ActorEvents_47._PortalID != -1:
                        e.enableActorDrawing()
        elif save.PixelHelperActor[26].ActorEvents_713._GenINFO[142] <= 0:
            save.PixelHelperActor[26].ActorEvents_713._GenINFO[140] = 2
            save.DummyText = "etcPixelDropLol"
            save.dummyDamageDealt = 0
            save.dummyDisplayPopup = "requirement_missed_by_"
              + round(save.PixelHelperActor[26].ActorEvents_713._GenINFO[141])
              + "_kills"
            save.DummyText2 = "lastlonger$"
            save.dummyDisplayEXPTYPE = "Null"
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
            save.DummyText = "etcPixelDropLol"
            save.dummyDamageDealt = 0
            save.dummyDisplayPopup = "reliquarium_dissolved"
            save.DummyText2 = "lastlonger$"
            save.dummyDisplayEXPTYPE = "Null"
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
            save.dummyDisplayEXPTYPE = "Null"
            for index7 in range(len(save.InventoryOrder)): # walks save.ItemQuantity[0..len(save.InventoryOrder) - 1]
                if "Quest105" == save.InventoryOrder[index7]:
                    save.InventoryOrder[index7] = "Blank"
                    save.ItemQuantity[index7] = 0
                    cache.DNSM.RelqPoz = 0
            temp = 0
            o = getActorsOfType(getActorType(47))
            while temp < len(o):
                e = o[temp]
                temp += 1
                if not (null == e or e.dead or e.recycled):
                    if e.ActorEvents_47._PortalID != -1:
                        e.enableActorDrawing()
```

**Uses:** `AddStatusToMonster`, `AdjustImgInst`, `CreateMonster`, `Dungon`, `GetBuffBonuses`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `NetworkMove`, `Player`, `RoyalG`, `RunCodeOfType`, `Summoning`, `Talent`, `Thingies`, `WorkbenchStuff`, `_customEvent_WorkbenchStuff`, `addImgInst`, `doOnUpdate`, `enableActorDrawing`, `getX`, `getXCenter`, `indexOf`, `set_alpha`, `substring`, `tween`  
**Reads:** `CogOrder`, `CurrentMap`, `CustomLists`, `DNSM`, `DummyText`, `DummyText2`, `DummyText3`, `Exp0`, `FlagUnlock`, `FlagsPlaced`, `GetPlayersUsernames`, `InventoryOrder`, `ItemQuantity`, `Lv0`, `MapMonstersList`, `MenuType`, `MenuType2`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterRespawnTime`, `NONdummies`, `NodeLength`, `NodeX`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `PlayerDATABASE`, `SceneEvents_n`, `TimeAway`, `TowerInfo`, `UserInfo`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  

### _event_2

**Inputs:** `graphics`, `t`, `i`

**Tables:** `CogMatrices[*]`, `CogMatrices[*][*][0]`, `CogMatrices[*][*][1]`, `RANDOlist[14][*]`, `ShrineInfo[*][0]`, `ShrineInfo[*][1]`, `ShrineInfo[*][2]`, `ShrineInfo[*][3]`, `Spelunky[23][*]`, `TowerInfo[*][*]`, `TowerInfo[*][0]`, `TowerInfo[*][1]`, `TowerInfo[*][2]`, `TowerInfo[*][3]`, `TowerInfo[*][4]`, `TowerInfo[*][5]`, `TowerInfo[*][8]`

```python
OptionsListAccount_entry = save.OptionsListAccount[406]
ShrineInfo_entry = save.ShrineInfo[floor(this._GenINFO[30])][3]
TowerInfo_entry = CustomLists.TowerInfo[floor(this._GenINFO[17])][8]
if this.wrapper.enabled:
    if save.MenuType2 == 28 and this._GenINFO[3] == 1 and this._GenINFO[14] != -1:
        _GenINFO_value = this._GenINFO[14] - 12 * floor(this._GenINFO[14] / 12)
        graphics.setFont(getFont(484))
        this._dummynumber3 = -1
        if "adjacent" == this._GenINFO[15]:
            this._dummynumber3 = 0
            this._DummyText = "b"
        elif "diagonal" == this._GenINFO[15]:
            this._dummynumber3 = 1
            this._DummyText = "a"
        elif "left" == this._GenINFO[15]:
            this._dummynumber3 = 2
            this._DummyText = "c"
        elif "right" == this._GenINFO[15]:
            this._dummynumber3 = 3
            this._DummyText = "c"
        elif "up" == this._GenINFO[15]:
            this._dummynumber3 = 4
            this._DummyText = "c"
        elif "down" == this._GenINFO[15]:
            this._dummynumber3 = 5
            this._DummyText = "c"
        elif "corners" == this._GenINFO[15]:
            this._dummynumber3 = 8
            this._DummyText = "e"
        elif "around" == this._GenINFO[15]:
            this._dummynumber3 = 10
            this._DummyText = "h"
        elif "row" == this._GenINFO[15]:
            this._DummyText = "d"
            for index in range(12):
                this._dummynumber2 = round(12 * floor(this._GenINFO[14] / 12) + index)
                if this._dummynumber2 != this._GenINFO[14]:
                    graphics.drawString(this._DummyText, round(187
                      + 47 * index), round(75
                      + 47 * floor(this._GenINFO[14] / 12)))
        elif "column" == this._GenINFO[15]:
            this._DummyText = "d"
            for index2 in range(8):
                this._dummynumber2 = round(_GenINFO_value + 12 * index2)
                if this._dummynumber2 != this._GenINFO[14]:
                    graphics.drawString(this._DummyText, round(187
                      + 47 * _GenINFO_value), round(75
                      + 47 * index2))
        else:
        if this._dummynumber3 != -1:
            for index3 in range(len(CustomLists.CogMatrices[floor(this._dummynumber3)])):
                this._DummyList = []
                this._DummyList.push(round(_GenINFO_value))
                this._DummyList.push(floor(this._GenINFO[14] / 12))
                this._DummyList[0] = round(this._DummyList[0]
                  + CustomLists.CogMatrices[floor(this._dummynumber3)][index3][0])
                this._DummyList[1] = round(this._DummyList[1]
                  + CustomLists.CogMatrices[floor(this._dummynumber3)][index3][1])
                if this._DummyList[0] >= 0
                    and this._DummyList[0] < 12
                    and this._DummyList[1] >= 0
                    and this._DummyList[1] < 8:
                    graphics.drawString(this._DummyText, round(187
                      + 47 * this._DummyList[0]), round(75
                      + 47 * this._DummyList[1]))
    elif save.MenuType2 == 28 and this._GenINFO[3] == 0:
        graphics.setFont(getFont(484))
        if save.OptionsListAccount[58] == 0:
            graphics.drawString("n", 612, 15)
        else:
            graphics.drawString("m", 612, 15)
            for index4 in range(27): # walks save.TowerInfo[0..26], save.TowerInfo[27..53], save.TowerInfo[66..92]
                if save.TowerInfo[index4] > 0.5:
                    graphics.setFont(getFont(484))
                    if save.TowerInfo[index4] != save.TowerInfo[index4 + 27]:
                        if this._GenINFO[17] == -1
                            or WorkbenchStuff("ConstructHUDhideText", this._GenINFO[17], index4) == 0:
                            s = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED
                            if s[str(CustomLists.TowerInfo[index4][4])] >= WorkbenchStuff("TowerSaltCost", index4, 0):
                                s = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED
                                s = s[str(CustomLists.TowerInfo[index4][5])] >= WorkbenchStuff("TowerMatCost", index4, 0)
                            else:
                                s = false
                            if s:
                                graphics.drawString("o", round(62
                                  + 85 * (index4 - 9 * floor(index4 / 9))), round(65
                                  + 103 * floor(index4 / 9)))
                            else:
                                graphics.drawString("p", round(62
                                  + 85 * (index4 - 9 * floor(index4 / 9))), round(65
                                  + 103 * floor(index4 / 9)))
                        if this._UIinventoryOn9[58][index4] == 1:
                            removeImage(this._UIinventory9[58][index4])
                            removeImage(this._UIinventory9[59][index4])
                            this._UIinventoryOn9[58][index4] = 0
                    elif save.TowerInfo[index4] < CustomLists.TowerInfo[index4][8] + WorkbenchStuff("ExtraMaxLvAtom", CustomLists.TowerInfo[index4][8], index4):
                        if this._UIinventoryOn9[3] == 1:
                            if this._UIinventoryOn9[58][index4] == 0:
                                attachImageToActor(this._UIinventory9[58][index4], this.actor, round(23
                                  + 85 * (index4 - 9 * floor(index4 / 9))), round(74
                                  + 103 * floor(index4 / 9)), 1)
                                attachImageToActor(this._UIinventory9[59][index4], this.actor, round(24
                                  + 85 * (index4 - 9 * floor(index4 / 9))), round(75
                                  + 103 * floor(index4 / 9)), 1)
                                this._dummynumber3 = save.TowerInfo[66 + index4]
                                this._dummynumber4 = WorkbenchStuff("TowerBuildReq", index4, 0)
                                GrowImgInstREAL(this._UIinventory9[59][index4], 100
                                  * floor(59 * min(1, this._dummynumber3
                                  / this._dummynumber4)), 100, 0.5, "none")
                                this._UIinventoryOn9[58][index4] = 1
                            graphics.setFont(getFont(107))
                            if not (this._GenINFO[17] != -1
                                and WorkbenchStuff("ConstructHUDhideText", this._GenINFO[17], index4) != 0):
                                graphics.drawString("&", round(10
                                  + 85 * (index4 - 9 * floor(index4 / 9))), round(73
                                  + 103 * floor(index4 / 9)))
                            if save.TowerInfo[66 + index4] >= WorkbenchStuff("TowerBuildReq", index4, 0)
                                and (this._GenINFO[17] == -1 or WorkbenchStuff("ConstructHUDhideText", this._GenINFO[17], index4) == 0):
                                graphics.setFont(getFont(80))
                                graphics.drawString("^", round(38
                                  + 85 * (index4 - 9 * floor(index4 / 9))), round(77
                                  + 103 * floor(index4 / 9)))
                    elif not (this._GenINFO[17] != -1
                        and WorkbenchStuff("ConstructHUDhideText", this._GenINFO[17], index4) != 0):
                        graphics.drawString("C", round(11
                          + 85 * (index4 - 9 * floor(index4 / 9))), round(73
                          + 103 * floor(index4 / 9)))
        graphics.setFont(getFont(474))
        graphics.drawString(")", 36, 397)
        graphics.setFont(getFont(109))
        this._DummyText = NotateNumber(this._GenINFO[12][0], "Big") + "/HR"
        graphics.drawString(
            this._DummyText,
            round(96 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 415
        )
        if this._GenINFO[17] != -1:
            this._dummynumber = round(94
              + 85 * (this._GenINFO[17] - 9 * floor(this._GenINFO[17] / 9)))
            if this._GenINFO[17] - 9 * floor(this._GenINFO[17] / 9) >= 5:
                this._dummynumber = max(9, min(428, this._dummynumber - 443))
            this._dummynumber2 = max(65, min(171, round(13
              + 104 * floor(this._GenINFO[17] / 9))))
            graphics.setFont(getFont(472))
            this._DummyText = CustomLists.TowerInfo[floor(this._GenINFO[17])][0]
              + ("__Lv." + save.TowerInfo[floor(this._GenINFO[17])]
              + "/" + (TowerInfo_entry + WorkbenchStuff("ExtraMaxLvAtom", TowerInfo_entry, this._GenINFO[17])))
            graphics.drawString(this._DummyText, round(this._dummynumber
              + 87), round(this._dummynumber2
              + 20))
            this._Fonty = getFont(472)
            this._DummyList = []
            this._DummyList.push(290)
            this._DummyList.push(1)
            this._DummyList.push("")
            this._DummyList.push(this._Fonty)
            if save.TowerInfo[floor(this._GenINFO[17])] == 0:
                this._DummyText = str(CustomLists.RANDOlist[14][floor(this._GenINFO[17])])
            else:
                this._DummyText = StringTools.replace(
                    StringTools.replace(
                        StringTools.replace(
                            str(CustomLists.TowerInfo[floor(this._GenINFO[17])][1]), "{",
                            str(floor((save.TowerInfo[floor(this._GenINFO[17])] - 1)
                              * CustomLists.TowerInfo[floor(this._GenINFO[17])][2]))
                        ), "}",
                        str(floor((save.TowerInfo[floor(this._GenINFO[17])] - 1)
                          * CustomLists.TowerInfo[floor(this._GenINFO[17])][3]))
                    ), "$",
                    str(floor(save.TowerInfo[floor(this._GenINFO[17])]
                      * CustomLists.TowerInfo[floor(this._GenINFO[17])][2]))
                )
            if this._GenINFO[17] > 17
                and save.Spelunk[4][6] > round(this._GenINFO[17] - 18):
                this._DummyText = StringTools.replace(this._DummyText, "Level_it_up_by_claiming_AFK_Gains_on_the_same_map.", "")
                this._DummyText += "temp@temp"
                  + CustomLists.Spelunky[23][round(this._GenINFO[17] - 18)]
                  + "离"
                this._DummyText = StringTools.replace(this._DummyText, "{", str(floor(10
                  * Thingies("DancingCoralBonus", round(this._GenINFO[17] - 18), 0))
                  / 10))
                this._DummyText = StringTools.replace(
                    this._DummyText, "}",
                    StringTools.replace(
                        str(NotateNumber(1 + Thingies("DancingCoralBonus", round(this._GenINFO[17] - 18), 0)
                          / 100, "MultiplierInfo")), "#", ""
                    )
                )
            this._DummyList = linesofText(this._DummyText, this._DummyList)
            this._dummynumber5 = round(this._dummynumber2 + 89)
            s = len(this._DummyList)
            for i in range(s):
                if "Current_Bonuses:temp" == this._DummyList[i]:
                    this._dummynumber5 = round(this._dummynumber5 + 9)
                if "离" in str(this._DummyList[i]):
                    graphics.setFont(getFont(107))
                else:
                    graphics.setFont(getFont(472))
                graphics.drawString(str(this._DummyList[i]), round(this._dummynumber
                  + 27), round(this._dummynumber5))
                this._dummynumber5 = round(this._dummynumber5 + 16)
            if save.TowerInfo[floor(this._GenINFO[17])] == save.TowerInfo[floor(this._GenINFO[17] + 27)]:
                this._dummynumber3 = save.TowerInfo[floor(66 + this._GenINFO[17])]
                this._dummynumber4 = WorkbenchStuff("TowerBuildReq", this._GenINFO[17], 0)
                this._dummynumber3 = min(this._dummynumber3, this._dummynumber4)
                graphics.setFont(getFont(474))
                graphics.drawString("]", round(this._dummynumber
                  + 83), round(this._dummynumber2
                  + 42))
                if save.TowerInfo[floor(this._GenINFO[17])] < TowerInfo_entry + WorkbenchStuff("ExtraMaxLvAtom", TowerInfo_entry, this._GenINFO[17]):
                    this._dummynumber6 = 0
                    if save.TowerInfo[floor(66 + this._GenINFO[17])] < WorkbenchStuff("TowerBuildReq", this._GenINFO[17], 0):
                        for index5 in range(8):
                            if save.TowerInfo[54 + index5] == this._GenINFO[17]:
                                this._dummynumber6 = 1
                                break
                    if this._dummynumber6 == 0:
                        graphics.drawString("|", round(this._dummynumber
                          + 239), round(this._dummynumber2
                          + 42))
                    else:
                        graphics.drawString("z", round(this._dummynumber
                          + 239), round(this._dummynumber2
                          + 42))
                else:
                    graphics.drawString("-", round(this._dummynumber
                      + 239), round(this._dummynumber2
                      + 42))
                graphics.setFont(getFont(80))
                if save.TowerInfo[floor(this._GenINFO[17])] < TowerInfo_entry + WorkbenchStuff("ExtraMaxLvAtom", TowerInfo_entry, this._GenINFO[17]):
                    this._DummyText = if this._dummynumber3 < 10
                        then NotateNumber(this._dummynumber3, "Small")
                          + ("/" + NotateNumber(this._dummynumber4, "Big"))
                        else NotateNumber(this._dummynumber3, "Big")
                          + ("/" + NotateNumber(this._dummynumber4, "Big"))
                else:
                    this._DummyText = "}"
                graphics.drawString(
                    this._DummyText,
                    round(this._dummynumber
                      + (175 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2)), round(this._dummynumber2
                      + 54)
                )
            else:
                this._dummynumber5 = 0
                for index6 in range(2):
                    if "Blank" != CustomLists.TowerInfo[floor(this._GenINFO[17])][4 + index6]:
                        s = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED
                        this._dummynumber3 = s[str(CustomLists.TowerInfo[floor(this._GenINFO[17])][4
                          + index6])]
                        this._dummynumber4 = if index6 == 0
                            then WorkbenchStuff("TowerSaltCost", this._GenINFO[17], 0)
                            else WorkbenchStuff("TowerMatCost", this._GenINFO[17], 0)
                        if this._dummynumber3 >= this._dummynumber4:
                            graphics.setFont(getFont(33))
                            this._dummynumber5 += 1
                        else:
                            graphics.setFont(getFont(74))
                        if this._GenINFO[17] % 9 == 0
                            or graphics.font.getTextWidth(NotateNumber(this._dummynumber3, "Big") + "]" + NotateNumber(this._dummynumber4, "Big")) / Engine.SCALE < 56 - 3 * index6:
                            this._DummyText = NotateNumber(this._dummynumber3, "Big")
                              + "]" + NotateNumber(this._dummynumber4, "Big")
                            graphics.drawString(this._DummyText, round(this._dummynumber
                              + 113 + 86 * index6), round(this._dummynumber2
                              + 52))
                        else:
                            this._DummyText = NotateNumber(this._dummynumber3, "Big")
                              + "]"
                            graphics.drawString(this._DummyText, round(this._dummynumber
                              + 113 + 86 * index6), round(this._dummynumber2
                              + 47))
                            this._DummyText = str(NotateNumber(this._dummynumber4, "Big"))
                            graphics.drawString(
                                this._DummyText,
                                round(this._dummynumber
                                  + (155 - graphics.font.getTextWidth(this._DummyText)
                                  / Engine.SCALE) + 86
                                  * index6), round(this._dummynumber2
                                  + 60)
                            )
                    else:
                        this._dummynumber5 += 1
                graphics.setFont(getFont(474))
                if this._dummynumber5 == 2:
                    graphics.drawString("\\", round(this._dummynumber
                      + 239), round(this._dummynumber2
                      + 42))
                else:
                    graphics.drawString("(", round(this._dummynumber
                      + 239), round(this._dummynumber2
                      + 42))
    if save.MenuType2 == 28:
        graphics.setFont(getFont(6))
        if (OptionsListAccount_entry == 0 or OptionsListAccount_entry == 9)
            and this._GenINFO[3] == 0:
            if this._GenINFO[17] != 0:
                graphics.drawString(
                    "余",
                    round(90 - 6 * Trigg("sin", 0, 3)), 99
                )
            elif this._GenINFO[17] == 0:
                graphics.drawString(
                    "余",
                    round(439 - 6 * Trigg("sin", 0, 3)), 111
                )
        if OptionsListAccount_entry == 1 and this._GenINFO[3] == 0:
            graphics.drawString(
                "余",
                round(169 - 6 * Trigg("sin", 0, 3)), 23
            )
        if OptionsListAccount_entry == 2 and this._GenINFO[3] == 1:
            graphics.alpha = max(min(300 * Trigg("sin", 0, 1.6), 100), 0) / 100
            graphics.drawString(
                "逊",
                round(370 * abs(Trigg("sin", 0, 0.8))),
                round(97 + 87 * abs(Trigg("sin", 0, 0.8)))
            )
            graphics.alpha = 1
        if OptionsListAccount_entry == 3 and this._GenINFO[3] == 1:
            graphics.drawString(
                "逊",
                round(264 - 6 * Trigg("sin", 0, 3)),
                round(50 - -6 * Trigg("sin", 0, 3))
            )
        if OptionsListAccount_entry == 4 and this._GenINFO[3] == 1:
            graphics.alpha = max(min(300 * Trigg("sin", 0, 1.6), 100), 0) / 100
            graphics.drawString(
                "逊",
                round(42 + 120 * abs(Trigg("sin", 0, 0.8))),
                round(100 + 40 * abs(Trigg("sin", 0, 0.8)))
            )
            graphics.alpha = 1
        save.OptionsListAccount
        if OptionsListAccount_entry == 6 and this._GenINFO[3] == 1:
            graphics.alpha = max(min(300 * Trigg("sin", 0, 1.6), 100), 0) / 100
            graphics.drawString(
                "逊",
                round(420 * abs(Trigg("sin", 0, 0.8))),
                round(97 + 90 * abs(Trigg("sin", 0, 0.8)))
            )
            graphics.alpha = 1
        if OptionsListAccount_entry == 7 and this._GenINFO[3] == 1:
            if this._GenINFO[0] == 0:
                graphics.drawString(
                    "逊",
                    round(514 - 6 * Trigg("sin", 0, 3)),
                    round(50 - -6 * Trigg("sin", 0, 3))
                )
            else:
                t = 0
                while t < 4:
                    i = t
                    t += 1
                    if i == 3:
                        graphics.drawString(
                            "余",
                            round(376 + 235 * (i - 2 * floor(i / 2))
                              - 6 * Trigg("sin", 0.7 * i, 3)), round(227
                              + 42 * floor(i / 2))
                        )
        if OptionsListAccount_entry == 8:
            if this._GenINFO[3] == 1:
                graphics.drawString(
                    "余",
                    round(82 - 6 * Trigg("sin", 0, 3)), 23
                )
            save.TowerInfo[66] = 5
        save.OptionsListAccount
        graphics.setFont(getFont(101))
        if OptionsListAccount_entry < 10:
            graphics.drawString("e", 501, 81)
        graphics.setFont(getFont(109))
        this._DummyText = "nah"
        if OptionsListAccount_entry < 1:
            this._DummyText = "Construction_lets_you_BUILD_new_gameplay_features!_Lets_start_with_the_3d_Printer..."
        elif OptionsListAccount_entry < 2:
            this._DummyText = "Wait,_you_have_NO_build_rate!?!_You_need_build_rate_to_build_things!temp@_Lets_go_to_the_Cogs_Board_and_fix_that_ASAP!"
        elif OptionsListAccount_entry < 3:
            this._DummyText = "You_can_put_players_on_the_board_to_get_build_rate,_go_ahead_and_do_that!"
        elif OptionsListAccount_entry < 4:
            this._DummyText = "..._but_it's_called_the_COG_board_for_a_reason!_Let's_open_up_the_Cog_shelf_and_make_some!"
        elif OptionsListAccount_entry < 5:
            this._DummyText = "Drag_your_players_into_the_Nooby_Cog_section..."
        elif OptionsListAccount_entry < 6:
            this._DummyText = "Let's_speed_this_up..._click_COLLECT_once_the_bar_is_full!temp@___@_You_can_put_the_other_players_in_if_you_want_it_faster!"
        elif OptionsListAccount_entry < 7:
            this._DummyText = "Drag_that_awesome_Cog_onto_the_board!_These_are_your_BEST_source_of_Build_Rate!"
        elif OptionsListAccount_entry < 8:
            this._DummyText = "WAIT_one_more_thing,_you_should_place_some_flags!temp@_These_unlock_new_slots_on_the_board!"
        elif OptionsListAccount_entry < 9:
            this._DummyText = "Nice_cog!_Now_that_you_have_"
              + NotateNumber(this._GenINFO[12][0], "Big")
              + "/HR_build_rate,_lets_go_back_and_build_the_3d_Printer!"
        elif OptionsListAccount_entry < 10:
            if save.TowerInfo[27] == 0:
                this._DummyText = "Look_at_that,_the_building_part_is_done!_Go_on,_BUILD!"
            else:
                this._DummyText = "Oh_right..._you_need_Red_Salts_to_complete_the_build._@_Close_Construction,_and_click_on_the_Refinery_to_the_left!temp@_Come_back_here_once_you_get_3_red_salts!"
        if "nah" != this._DummyText:
            graphics.setFont(getFont(109))
            this._Fonty = getFont(109)
            this._DummyList = []
            this._DummyList.push(255)
            this._DummyList.push(1)
            this._DummyList.push("")
            this._DummyList.push(this._Fonty)
            this._DummyList = linesofText(this._DummyText, this._DummyList)
            for index7 in range(len(this._DummyList)):
                graphics.drawString(
                    str(this._DummyList[index7]),
                    round(641 - graphics.font.getTextWidth(str(this._DummyList[index7]))
                      / Engine.SCALE / 2), round(110
                      + 17 * index7)
                )
    if this._UIinventoryOn9[33] == 1:
        graphics.setFont(getFont(472))
        for i in range(9): # walks save.ShrineInfo[0..8]
            this._dummynumber = save.ShrineInfo[i][3]
            if this._dummynumber > 0:
                graphics.drawString("[", 241 + 80 * i, 448)
                this._DummyText = "Lv." + this._dummynumber
                graphics.drawString(
                    this._DummyText,
                    round(262 + 80 * i - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 451
                )
        graphics.setFont(getFont(109))
        if this._GenINFO[22] == -1:
            this._DummyText = "Tap_a_Shrine_to_see_its_info"
            graphics.drawString(
                this._DummyText,
                round(119 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 406
            )
            this._DummyText = "Drag_a_Shrine_onto_the_map"
            graphics.drawString(
                this._DummyText,
                round(119 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 430
            )
            this._DummyText = "to_place_it_down"
            graphics.drawString(
                this._DummyText,
                round(119 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 446
            )
        else:
            graphics.setFont(getFont(472))
            this._DummyText = str(CustomLists.ShrineInfo[floor(this._GenINFO[22])][0])
            graphics.drawString(
                this._DummyText,
                round(119 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 394
            )
            graphics.setFont(getFont(109))
            this._Fonty = getFont(109)
            this._DummyList = []
            this._DummyList.push(195)
            this._DummyList.push(1)
            this._DummyList.push("")
            this._DummyList.push(this._Fonty)
            this._dummynumber = save.ShrineInfo[floor(this._GenINFO[22])][4]
            this._dummynumber2 = WorkbenchStuff(
                "ShrineHrREQ",
                save.ShrineInfo[floor(this._GenINFO[22])][3], 0
            )
            this._dummynumber3 = save.ShrineInfo[floor(this._GenINFO[22])][3]
            this._DummyText = if this._dummynumber < 1000 then floor(10 * this._dummynumber)
              / 10 + "_Hours" else if this._dummynumber < 1000000 then CommaNotation(round(this._dummynumber))
              + "_Hours" else floor(this._dummynumber / 1000)
              + "K_Hours"
            this._DummyText2 = if this._dummynumber2 < 1000 then floor(10
              * this._dummynumber2) / 10
              + "_Hours" else if this._dummynumber2 < 1000000 then CommaNotation(round(this._dummynumber2))
              + "_Hours" else ceil(this._dummynumber2
              / 1000) + "K_Hours"
            this._DummyText = StringTools.replace(
                StringTools.replace(
                    str(CustomLists.ShrineInfo[floor(this._GenINFO[22])][1]), "{",
                    str(floor((this._dummynumber3 - 1)
                      * CustomLists.ShrineInfo[floor(this._GenINFO[22])][3]
                      + CustomLists.ShrineInfo[floor(this._GenINFO[22])][2]))
                ), "}", this._DummyText + "temp/temp" + this._DummyText2
            )
            this._DummyList = linesofText(this._DummyText, this._DummyList)
            for index8 in range(len(this._DummyList)):
                graphics.drawString(str(this._DummyList[index8]), 24, round(412
                  + 16 * index8 - 2 * floor((index8 + 99) / 100)
                  + (4 * floor((index8 + 98) / 100) - 4 * floor((index8 + 97) / 100))))
    if this._GenINFO[30] != -1:
        this._DummyList2 = []
        this._DummyList2.push(min(960, max(260, save.ShrineInfo[floor(this._GenINFO[30])][2]
          - (getScreenX() + -166))))
        this._DummyList2.push(min(180, max(-184, save.NodeY[floor(save.ShrineInfo[floor(this._GenINFO[30])][1])]
          - (82 + (getScreenY() + 307)))))
        graphics.setFont(getFont(484))
        graphics.drawString("*", round(this._DummyList2[0]
          - 255), round(this._DummyList2[1]
          + 184))
        graphics.setFont(getFont(472))
        this._DummyText = CustomLists.ShrineInfo[floor(this._GenINFO[30])][0]
          + ("temp-_Lv." + ShrineInfo_entry)
        graphics.drawString(
            this._DummyText,
            round(this._DummyList2[0] - 131
              - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), round(this._DummyList2[1]
              + 194)
        )
        graphics.setFont(getFont(109))
        this._Fonty = getFont(109)
        this._DummyList = []
        this._DummyList.push(195)
        this._DummyList.push(1)
        this._DummyList.push("")
        this._DummyList.push(this._Fonty)
        this._dummynumber = save.ShrineInfo[floor(this._GenINFO[30])][4]
        this._dummynumber2 = WorkbenchStuff("ShrineHrREQ", ShrineInfo_entry, 0)
        this._dummynumber3 = ShrineInfo_entry
        this._DummyText = if this._dummynumber < 1000 then floor(10 * this._dummynumber)
          / 10 + "_Hours" else if this._dummynumber < 1000000 then CommaNotation(round(this._dummynumber))
          + "_Hours" else floor(this._dummynumber / 1000)
          + "K_Hours"
        this._DummyText2 = if this._dummynumber2 < 1000 then floor(10 * this._dummynumber2)
          / 10 + "_Hours" else if this._dummynumber2 < 1000000 then CommaNotation(round(this._dummynumber2))
          + "_Hours" else ceil(this._dummynumber2 / 1000)
          + "K_Hours"
        this._DummyText = StringTools.replace(
            StringTools.replace(
                str(CustomLists.ShrineInfo[floor(this._GenINFO[30])][1]), "{",
                str(floor((this._dummynumber3 - 1)
                  * CustomLists.ShrineInfo[floor(this._GenINFO[30])][3]
                  + CustomLists.ShrineInfo[floor(this._GenINFO[30])][2]))
            ), "}", this._DummyText + "temp/temp" + this._DummyText2
        )
        this._DummyList = linesofText(this._DummyText, this._DummyList)
        for index9 in range(len(this._DummyList)):
            graphics.drawString(str(this._DummyList[index9]), round(this._DummyList2[0]
              - 226), round(round(this._DummyList2[1]
              + 219 + 16 * index9 - 2 * floor((index9 + 99) / 100)
              + (4 * floor((index9 + 98) / 100) - 4 * floor((index9 + 97) / 100)))))
```

**Uses:** `CommaNotation`, `GrowImgInstREAL`, `NotateNumber`, `Thingies`, `Trigg`, `WorkbenchStuff`, `drawString`, `getTextWidth`, `linesofText`, `push`, `setFont`  
**Reads:** `CustomLists`, `MenuType2`, `NodeY`, `OptionsListAccount`, `PixelHelperActor`, `ShrineInfo`, `Spelunk`, `TowerInfo`  

### _event_3

**Tables:** `TowerInfo[*][*]`, `TowerInfo[*][8]`

```python
if this.wrapper.enabled:
    this._GenINFO[10] = 0
    if save.MenuType == 0 and save.MenuType2 == 28 and this._UIinventoryOn9[0] == 1:
        if this._GenINFO[3] == 1 and IsXYmouseWithinBounds(396, 607, 8, 70) == 1:
            if this._GenINFO[0] == 0:
                this._GenINFO[0] = 1
                moveImageTo(this._UIinventory9[19], 574, 36, 0.4, Easing.expoOut)
            else:
                this._GenINFO[0] = 0
                moveImageTo(this._UIinventory9[19], 554, 36, 0.4, Easing.expoOut)
        elif this._GenINFO[3] == 1
            and IsXYmouseWithinBounds(6, 133, 329, 371) == 1
            and save.OptionsListAccount[530] == 1
            and this._GenINFO[20] == 1:
            i = 0
            while i < 15:
                s = i++
                if "Blank" != save.CogOrder[round(108 + (s + 15 * this._GenINFO[6]))]
                    and "Player_" not in str(save.CogOrder[round(108 + (s + 15 * this._GenINFO[6]))])
                    and "CogZ" not in str(save.CogOrder[round(108 + (s + 15 * this._GenINFO[6]))])
                    and "CogY" not in str(save.CogOrder[round(108 + (s + 15 * this._GenINFO[6]))]):
                    save.CogOrder[round(108 + (s + 15 * this._GenINFO[6]))] = "Blank"
                    save.CogMap[round(108 + (s
                      + 15 * this._GenINFO[6]))] = new StringMap()
                    TaskProgress(2, 1, "add", 1)
                    save.PixelHelperActor[8].ActorEvents_481._TRIGGEREDtext = "i"
                      + str(round(108 + s))
                    save.PixelHelperActor[8].shout("_customEvent_WorkbenchStuff")
                    save.PixelHelperActor[8].ActorEvents_481._TRIGGEREDtext = "m"
                    save.PixelHelperActor[8].shout("_customEvent_WorkbenchStuff2")
        elif this._GenINFO[3] == 1 and IsXYmouseWithinBounds(346, 397, 10, 54) == 1:
            if this._GenINFO[45] >= 3:
                this._GenINFO[45] = 0
            else:
                this._GenINFO[45] += 1
            save.OptionsListAccount[517] = this._GenINFO[45]
        elif this._GenINFO[3] == 1 and IsXYmouseWithinBounds(262, 365, 15, 56) == 1:
            if this._GenINFO[4] == 0 and this._CogXoff < 1:
                this._TRIGGEREDtext = "j"
                this._customEvent_WorkbenchStuff()
                this._GenINFO[4] = 1
                moveImageTo(this._UIinventory9[26][1], 327, 36, 0.4, Easing.expoOut)
                r = this.attributeTweens._CogXoff
                if null == r:
                    (r = new TweenFloat()).doOnUpdate():
                        this._CogXoff = r.value
                    this.attributeTweens._CogXoff = r
                r.tween(this._CogXoff, 181, Easing.quadOut, 500)
                if save.OptionsListAccount[406] == 3:
                    save.OptionsListAccount[406] = 4
            elif this._GenINFO[4] == 1 and this._CogXoff > 180:
                this._GenINFO[4] = 0
                moveImageTo(this._UIinventory9[26][1], 307, 36, 0.4, Easing.expoOut)
                temp = this.attributeTweens._CogXoff
                if null == temp:
                    (temp = new TweenFloat()).doOnUpdate():
                        this._CogXoff = temp.value
                    this.attributeTweens._CogXoff = temp
                temp.tween(this._CogXoff, 0, Easing.quadOut, 500)
        elif this._GenINFO[3] == 1 and IsXYmouseWithinBounds(611, 688, 15, 56) == 1:
            if this._GenINFO[20] == 0:
                this._GenINFO[20] = 1
                moveImageTo(this._UIinventory9[26][3], 667, 36, 0.4, Easing.expoOut)
            elif this._GenINFO[20] == 1:
                this._GenINFO[20] = 0
                moveImageTo(this._UIinventory9[26][3], 647, 36, 0.4, Easing.expoOut)
        elif IsXYmouseWithinBounds(256, 326, 81, 398) == 1
            and this._GenINFO[3] == 1
            and this._GenINFO[4] == 1:
            i = 0
            while i < 4:
                s = i++
                if IsXYmouseWithinBounds(256, 326, 81 + 95 * s, 113 + 95 * s) == 1:
                    this._dummynumber3 = -1
                    for index in range(floor(WorkbenchStuff("CogSlots", 0, 0))):
                        if "Blank" == save.CogOrder[index + 108]:
                            this._dummynumber3 = index + 108
                            break
                    if this._dummynumber3 != -1
                        and WorkbenchStuff("CogBuildClaims", s, 0) > 0:
                        if save.QuestComplete.Hoggindaz3 == 0:
                            save.QuestStatus.Hoggindaz3[2] += 1
                        save.TowerInfo[62 + s] = WorkbenchStuff("CogBuildReq", s, WorkbenchStuff("CogBuildClaims", s, 0)
                          - 2) + max(WorkbenchStuff("CogBuildReq", s, WorkbenchStuff("CogBuildClaims", s, 0) - 1)
                          - WorkbenchStuff("CogBuildReq", s, WorkbenchStuff("CogBuildClaims", s, 0) - 2), 1)
                            * (
                                (
                                    save.TowerInfo[62 + s]
                                    - WorkbenchStuff(
                                        "CogBuildReq", s,
                                        WorkbenchStuff("CogBuildClaims", s, 0) - 1
                                    )
                                )
                                / max(
                                    WorkbenchStuff(
                                        "CogBuildReq", s,
                                        WorkbenchStuff("CogBuildClaims", s, 0)
                                    )
                                    - WorkbenchStuff(
                                        "CogBuildReq", s,
                                        WorkbenchStuff("CogBuildClaims", s, 0) - 1
                                    ), 1
                                )
                            )
                        this._TRIGGEREDtext = "k" + s
                        if s == 3
                            and GamingStatType("SuperBitType", 33, 0) == 1
                            and WorkbenchStuff("CogBuildClaims", s, 0) > 4
                            and save.OptionsListAccount[414] < round(1 + Thingies("LegendPTS_bonus", 18, 0)):
                            save.OptionsListAccount[414] = round(save.OptionsListAccount[414]
                              + 1)
                            save.TowerInfo[62 + s] = 0
                            this._TRIGGEREDtext = "k4"
                        this._customEvent_WorkbenchStuff2()
                        this._TRIGGEREDtext = "j"
                        this._customEvent_WorkbenchStuff()
                        this._TRIGGEREDtext = "m"
                        this._customEvent_WorkbenchStuff2()
                        if save.OptionsListAccount[406] == 5:
                            save.OptionsListAccount[406] = 6
                    break
        elif IsXYmouseWithinBounds(3, 250, 15, 56) == 1
            or IsXYmouseWithinBounds(680, 780, 15, 56) == 1:
            this._dummynumber = floor((getMouseX() - 2) / 86)
            if this._dummynumber == 0 or this._dummynumber == 1:
                if this._dummynumber != this._GenINFO[3]:
                    this._GenINFO[3] = this._dummynumber
                    if this._dummynumber == 0:
                        this._TRIGGEREDtext = "ce"
                        this._customEvent_WorkbenchStuff()
                        if save.OptionsListAccount[406] == 8:
                            save.OptionsListAccount[406] = 9
                    elif this._dummynumber == 1:
                        if save.OptionsListAccount[406] == 1:
                            save.OptionsListAccount[406] = 2
                        this._TRIGGEREDtext = "bf"
                        this._customEvent_WorkbenchStuff()
                    clearFiltersForImage(this._UIinventory9[1][0])
                    if this._GenINFO[3] != 0:
                        setFilterForImage(
                            this._UIinventory9[1][0],
                            createBrightnessFilter(-30)
                        )
                    clearFiltersForImage(this._UIinventory9[1][1])
                    if this._GenINFO[3] != 1:
                        setFilterForImage(
                            this._UIinventory9[1][1],
                            createBrightnessFilter(-30)
                        )
            elif this._dummynumber == 8:
                save.MenuType = 0
                save.MenuType2 = 0
                save.BlockMovement = 1
        elif IsXYmouseWithinBounds(792, 956, 426, 457) == 1:
            if getMouseX() < 875:
                if this._GenINFO[5] > 0:
                    this._GenINFO[5] -= 1
                    this._TRIGGEREDtext = "aadd"
                    this._customEvent_WorkbenchStuff()
            elif round(this._GenINFO[5] + 1) < ceil(len(save.GetPlayersUsernames) / 6):
                this._GenINFO[5] += 1
                this._TRIGGEREDtext = "aadd"
                this._customEvent_WorkbenchStuff()
        elif IsXYmouseWithinBounds(0, 141, 306, 331) == 1 and this._GenINFO[3] == 1:
            if getMouseX() < 71:
                if this._GenINFO[6] > 0:
                    for index2 in range(15):
                        removeImage(this._UIinventory9[16][index2])
                        this._UIinventory9[16][index2] = addImgInst("CogSq1.png")
                        attachImageToActor(this._UIinventory9[16][index2], this.actor, round(3
                          + 47 * (index2 - 3 * floor(index2 / 3))), round(76
                          + 47 * floor(index2 / 3)), 1)
                        this._UIinventoryOn9[16][index2] = 1
                        this._DRI2 = round(index2 + 15 * this._GenINFO[6] + 108)
                        if "Player_" in str(save.CogOrder[floor(this._DRI2)]):
                            this._DRI = 1
                            this._UIinventory9[round(29
                              + this._DRI)][save.GetPlayersUsernames.indexOf(str(save.CogOrder[floor(this._DRI2)]).substring(7, len(str(save.CogOrder[floor(this._DRI2)]))))].set_alpha(0)
                            this._DRI = 0
                            this._UIinventory9[round(29
                              + this._DRI)][save.GetPlayersUsernames.indexOf(str(save.CogOrder[floor(this._DRI2)]).substring(7, len(str(save.CogOrder[floor(this._DRI2)]))))].set_alpha(0)
                    this._GenINFO[6] -= 1
                    this._TRIGGEREDtext = "i110"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i108"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i109"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i110"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i111"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i112"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i113"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i114"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i115"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i116"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i117"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i118"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i119"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i120"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i121"
                    this._customEvent_WorkbenchStuff()
                    this._TRIGGEREDtext = "i122"
                    this._customEvent_WorkbenchStuff()
            elif this._GenINFO[6] < min(7, ceil(WorkbenchStuff("CogSlots", 0, 0) / 15) - 1):
                for index3 in range(15):
                    removeImage(this._UIinventory9[16][index3])
                    if index3 + 15 * (this._GenINFO[6] + 1) < WorkbenchStuff("CogSlots", 0, 0)
                        and this._GenINFO[6] < 7:
                        this._UIinventory9[16][index3] = addImgInst("CogSq1.png")
                    else:
                        this._UIinventory9[16][index3] = addImgInst("CogSq0.png")
                    attachImageToActor(this._UIinventory9[16][index3], this.actor, round(3
                      + 47 * (index3 - 3 * floor(index3 / 3))), round(76
                      + 47 * floor(index3 / 3)), 1)
                    this._UIinventoryOn9[16][index3] = 1
                    this._DRI2 = round(index3 + 15 * this._GenINFO[6] + 108)
                    if "Player_" in str(save.CogOrder[floor(this._DRI2)]):
                        this._DRI = 1
                        this._UIinventory9[round(29
                          + this._DRI)][save.GetPlayersUsernames.indexOf(str(save.CogOrder[floor(this._DRI2)]).substring(7, len(str(save.CogOrder[floor(this._DRI2)]))))].set_alpha(0)
                        this._DRI = 0
                        this._UIinventory9[round(29
                          + this._DRI)][save.GetPlayersUsernames.indexOf(str(save.CogOrder[floor(this._DRI2)]).substring(7, len(str(save.CogOrder[floor(this._DRI2)]))))].set_alpha(0)
                this._GenINFO[6] = min(7, this._GenINFO[6] + 1)
                this._TRIGGEREDtext = "i110"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i108"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i109"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i110"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i111"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i112"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i113"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i114"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i115"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i116"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i117"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i118"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i119"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i120"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i121"
                this._customEvent_WorkbenchStuff()
                this._TRIGGEREDtext = "i122"
                this._customEvent_WorkbenchStuff()
        elif (IsXYmouseWithinBounds(185, 746, 73, 447) == 1 or IsXYmouseWithinBounds(158, 777, 65, 455) == 1 and ResearchStuff("SmallCogSlotsUnlocked", 0, 0) == 1)
            and this._GenINFO[3] == 1:
            if this._GenINFO[0] == 1:
                if IsXYmouseWithinBounds(185, 746, 73, 447) == 1:
                    this._dummynumber = floor((getMouseX() - 185) / 47) + 12
                        * floor((getMouseY() - 73) / 47)
                else:
                    this._dummynumber = round(
                        96
                        + 12 * floor((getMouseX() - 158) / 400)
                        + floor((getMouseY() - 65) / 33)
                    )
                if save.FlagUnlock[floor(this._dummynumber)] >= 0:
                    if this._dummynumber in save.FlagsPlaced:
                        if this._dummynumber != this._GenINFO[9]:
                            this._GenINFO[9] = this._dummynumber
                            this._GenINFO[10] = 1
                        else:
                            this._GenINFO[9] = -1
                            this._GenINFO[10] = 1
                            this._dummynumber2 = save.FlagsPlaced.indexOf(this._dummynumber)
                            save.FlagsPlaced[save.FlagsPlaced.indexOf(this._dummynumber)] = -1
                            this._TRIGGEREDtext = "g" + this._dummynumber
                            this._customEvent_WorkbenchStuff()
                            this._TRIGGEREDtext = "m"
                            this._customEvent_WorkbenchStuff2()
                    elif save.FlagsPlaced.indexOf(-1) < WorkbenchStuff("TotalFlags", 0, 0):
                        this._GenINFO[9] = this._dummynumber
                        this._GenINFO[10] = 1
                        this._dummynumber2 = save.FlagsPlaced.indexOf(-1)
                        save.FlagsPlaced[save.FlagsPlaced.indexOf(-1)] = this._dummynumber
                        this._TRIGGEREDtext = "g" + this._dummynumber
                        this._customEvent_WorkbenchStuff()
                        this._TRIGGEREDtext = "m"
                        this._customEvent_WorkbenchStuff2()
                        if save.OptionsListAccount[406] == 7:
                            save.OptionsListAccount[406] = 8
                    elif save.FlagUnlock[floor(this._dummynumber)] != -11:
                        this._GenINFO[9] = this._dummynumber
                        this._GenINFO[10] = 1
            else:
                if IsXYmouseWithinBounds(185, 746, 73, 447) == 1:
                    this._dummynumber = floor((getMouseX() - 185) / 47) + 12
                        * floor((getMouseY() - 73) / 47)
                else:
                    this._dummynumber = round(
                        96
                        + 12 * floor((getMouseX() - 158) / 400)
                        + floor((getMouseY() - 65) / 33)
                    )
                if save.FlagUnlock[floor(this._dummynumber)] != -11:
                    this._GenINFO[9] = this._dummynumber
                    this._GenINFO[10] = 1
                else:
                    s = "Blank" != save.CogOrder[floor(this._dummynumber)]
        elif IsXYmouseWithinBounds(600, 675, 0, 55) == 1 and this._GenINFO[3] == 0:
            if save.OptionsListAccount[58] == 0:
                save.OptionsListAccount[58] = 1
            else:
                save.OptionsListAccount[58] = 0
                for index4 in range(27):
                    if this._UIinventoryOn9[58][index4] == 1:
                        removeImage(this._UIinventory9[58][index4])
                        removeImage(this._UIinventory9[59][index4])
                        this._UIinventoryOn9[58][index4] = 0
        elif IsXYmouseWithinBounds(9, 771, 62, 458) == 1 and this._GenINFO[3] == 0:
            this._dummynumber = round(94
              + 85 * (this._GenINFO[17] - 9 * floor(this._GenINFO[17] / 9)))
            if this._GenINFO[17] - 9 * floor(this._GenINFO[17] / 9) >= 5:
                this._dummynumber = max(9, min(428, this._dummynumber - 443))
            this._dummynumber2 = max(65, min(171, round(13
              + 104 * floor(this._GenINFO[17] / 9))))
            if this._GenINFO[17] != -1
                and IsXYmouseWithinBounds(this._dummynumber, this._dummynumber + 358, this._dummynumber2, this._dummynumber2 + 212) == 1:
                if IsXYmouseWithinBounds(this._dummynumber + 239, this._dummynumber + 339, this._dummynumber2 + 42, this._dummynumber2 + 79) == 1
                    and save.TowerInfo[floor(this._GenINFO[17])] < CustomLists.TowerInfo[floor(this._GenINFO[17])][8] + WorkbenchStuff("ExtraMaxLvAtom", CustomLists.TowerInfo[floor(this._GenINFO[17])][8], this._GenINFO[17]):
                    if save.TowerInfo[floor(this._GenINFO[17])] == save.TowerInfo[floor(this._GenINFO[17] + 27)]:
                        if save.TowerInfo[floor(66 + this._GenINFO[17])] < WorkbenchStuff("TowerBuildReq", this._GenINFO[17], 0):
                            if save.OptionsListAccount[406] == 0:
                                save.OptionsListAccount[406] = 1
                            this._dummynumber3 = -1
                            for s in range(8): # walks save.TowerInfo[54..61]
                                if save.TowerInfo[54 + s] == this._GenINFO[17]:
                                    save.TowerInfo[54 + s] = -1
                                    this._dummynumber3 = s
                            if this._dummynumber3 == -1:
                                for index5 in range(floor(WorkbenchStuff("TowerBuildSlots", 0, 0))):
                                    if save.TowerInfo[54 + index5] == -1:
                                        save.TowerInfo[54 + index5] = this._GenINFO[17]
                                        break
                            this._TRIGGEREDtext = "p"
                            this._customEvent_WorkbenchStuff2()
                        elif save.OptionsListAccount[34] == 0:
                            save.TowerInfo[floor(this._GenINFO[17] + 27)] += 1
                            save.TowerInfo[floor(66 + this._GenINFO[17])] = 0
                            for index6 in range(8): # walks save.TowerInfo[54..61]
                                if save.TowerInfo[54 + index6] == this._GenINFO[17]:
                                    save.TowerInfo[54 + index6] = -1
                                    this._dummynumber3 = index6
                            this._TRIGGEREDtext = "nop"
                            this._customEvent_WorkbenchStuff2()
                        else:
                            save.PopupType = 143
                            save.DummyNumber = 0
                            createRecycledActor(
                                getActorType(40),
                                getMouseX(),
                                getMouseY(), 0
                            )
                    elif save.OptionsListAccount[34] == 0:
                        this._dummynumber5 = 0
                        for s in range(2):
                            if "Blank" != CustomLists.TowerInfo[floor(this._GenINFO[17])][4 + s]:
                                o = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED
                                this._dummynumber3 = o[str(CustomLists.TowerInfo[floor(this._GenINFO[17])][4
                                  + s])]
                                this._dummynumber4 = if s == 0
                                    then WorkbenchStuff("TowerSaltCost", this._GenINFO[17], 0)
                                    else WorkbenchStuff("TowerMatCost", this._GenINFO[17], 0)
                                if this._dummynumber3 >= this._dummynumber4:
                                    this._dummynumber5 += 1
                            else:
                                this._dummynumber5 += 1
                        if this._dummynumber5 >= 2:
                            for index7 in range(2):
                                if "Blank" != CustomLists.TowerInfo[floor(this._GenINFO[17])][4 + index7]:
                                    if index7 == 0:
                                        removeitems(
                                            str(CustomLists.TowerInfo[floor(this._GenINFO[17])][4
                                              + index7]),
                                            WorkbenchStuff("TowerSaltCost", this._GenINFO[17], 0), "InventoryStorage"
                                        )
                                    else:
                                        removeitems(
                                            str(CustomLists.TowerInfo[floor(this._GenINFO[17])][4
                                              + index7]),
                                            WorkbenchStuff("TowerMatCost", this._GenINFO[17], 0), "InventoryStorage"
                                        )
                            if this._GenINFO[17] > 17
                                and save.TowerInfo[floor(this._GenINFO[17])] < 1:
                                save.ShrineInfo[round(this._GenINFO[17] - 18)][3] = 1
                            save.TowerInfo[floor(this._GenINFO[17])] += 1
                            save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
                            save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
                            this._TRIGGEREDtext = "be"
                            this._customEvent_WorkbenchStuff()
                            this._TRIGGEREDtext = "nop"
                            this._customEvent_WorkbenchStuff2()
                            if save.OptionsListAccount[406] == 9:
                                save.OptionsListAccount[406] = 10
                    else:
                        save.PopupType = 143
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40),
                            getMouseX(),
                            getMouseY(), 0
                        )
            elif IsXYmouseWithinBounds(9, 771, 62, 369) == 1:
                this._dummynumber3 = floor((getMouseX() - 9) / 85) + 9
                    * floor((getMouseY() - 62) / 104)
                if this._GenINFO[17] == this._dummynumber3:
                    this._GenINFO[17] = -1
                elif floor((getMouseX() - 9) / 85) == 0
                    or save.TowerInfo[floor(floor((getMouseX() - 9) / 85) + 9 * floor((getMouseY() - 62) / 104) - 1)] > 0:
                    this._GenINFO[17] = this._dummynumber3
                else:
                    this._GenINFO[17] = -1
            elif IsXYmouseWithinBounds(161, 756, 393, 452) == 1:
                this._dummynumber3 = floor((getMouseX() - 161) / 75)
                this._dummynumber3 = save.TowerInfo[floor(54 + this._dummynumber3)]
                if this._dummynumber3 == this._GenINFO[17]:
                    save.TowerInfo[54 + floor((getMouseX() - 161) / 75)] = -1
                    this._GenINFO[17] = -1
                    this._TRIGGEREDtext = "p"
                    this._customEvent_WorkbenchStuff2()
                else:
                    this._GenINFO[17] = this._dummynumber3
    if this._GenINFO[9] != -1:
        if this._GenINFO[10] == 0:
            this._GenINFO[9] = -1
            this._GenINFO[13] = -1
        if this._GenINFO[9] != this._GenINFO[13]:
            this._GenINFO[13] = this._GenINFO[9]
        else:
            this._GenINFO[9] = -1
            this._GenINFO[13] = -1
        if not (this._GenINFO[4] == 0 or getMouseX() > 376):
            this._GenINFO[9] = -1
            this._GenINFO[13] = -1
    this._GenINFO[10] = 0
    if not (save.MenuType != 0 and save.MenuType != 6 or save.MenuType2 != 0):
        if this._GenINFO[25] == 1 and this._UIinventoryOn9[33] == 0:
            this._GenINFO[25] = 2
    if this._UIinventoryOn9[33] == 1:
        if IsXYmouseWithinBounds(884, 960, 340, 380) == 1:
            save.MenuType = 0
            save.MenuType2 = 0
        elif getMouseY() > 380:
            for index8 in range(9):
                if IsXYmouseWithinBounds(221 + 80 * index8, 300 + 80 * index8, 388, 473) == 1:
                    this._GenINFO[22] = if this._GenINFO[22] == index8 then -1 else index8
    runLater(50, this.actor):
        if round(this._GenINFO[31]) == -3 or round(this._GenINFO[31]) == -2:
            this._GenINFO[31] = -1
        if this._GenINFO[31] != 1:
            this._GenINFO[30] = -1
        this._GenINFO[31] = -1
```

**Uses:** `GamingStatType`, `IsXYmouseWithinBounds`, `ResearchStuff`, `TaskProgress`, `Thingies`, `WorkbenchStuff`, `_customEvent_WorkbenchStuff`, `_customEvent_WorkbenchStuff2`, `addImgInst`, `doOnUpdate`, `indexOf`, `removeitems`, `set_alpha`, `shout`, `substring`, `tween`  
**Reads:** `BlockMovement`, `CogMap`, `CogOrder`, `CustomLists`, `DummyNumber`, `FlagUnlock`, `FlagsPlaced`, `GetPlayersUsernames`, `MenuType`, `MenuType2`, `OptionsListAccount`, `PixelHelperActor`, `PopupType`, `QuestComplete`, `QuestStatus`, `ShrineInfo`, `TowerInfo`  

### _event_3dPrinterLib

**Inputs:** `e`

**Tables:** `SaltLicks[*][0]`

```python
if this.wrapper.enabled:
    if save.MenuType == 0 and save.MenuType2 == 30 and this._UIinventoryOn9[37] == 0:
        attachImageToActor(this._UIinventory9[37], this.actor, 32, 1, 1)
        this._UIinventoryOn9[37] = 1
        save.dummyActor = []
        i = save.dummyActor
        s = save.OtherPlayers
        i.push(s[str(save.UserInfo[0])].ActorEvents_20._HelmetActor)
        save.DummyList = []
        save.DummyList.push(save.dummyActor[0].getAnimation())
        save.DummyList.push(save.dummyActor[0].getCurrentFrame())
        save.dummyActor[0].setAnimation("1")
        for index in range(len(save.GetPlayersUsernames)):
            s = save.PlayerDATABASE
            if "Blank" != s[str(save.GetPlayersUsernames[index])].EquipmentOrder[0][8]:
                t = save.PlayerDATABASE
                i = str(save.GetPlayersUsernames[index])
                i = "EquipmentHats38" != t[i].EquipmentOrder[0][8]
            else:
                i = false
            if i:
                t = Engine.engine
                i = save.PlayerDATABASE
                save.DummyText = str(i[str(save.GetPlayersUsernames[index])].EquipmentOrder[0][8])
            else:
                t = Engine.engine
                i = save.PlayerDATABASE
                save.DummyText = str(i[str(save.GetPlayersUsernames[index])].EquipmentOrder[0][0])
            if "Blank" != save.DummyText:
                t = save.dummyActor[0]
                i = save.ItemDefinitionsGET
                t.setCurrentFrame(floor(i[save.DummyText].ID + 2))
            else:
                save.dummyActor[0].setCurrentFrame(0)
            this._UIinventory9[27][index] = new BitmapWrapper(new Bitmap(getImageForActor(save.dummyActor[0])))
            this._UIinventory9[27][index].set_scaleY(2)
            this._UIinventory9[27][index].set_scaleX(2)
        this.actor.setAnimation(str(save.DummyList[0]))
        this.actor.setCurrentFrame(floor(save.DummyList[1]))
        this._TRIGGEREDtext = "bc"
        this._customEvent_anotherThing()
        PlaySound("PrinterOn")
    elif save.MenuType != 0 or save.MenuType2 != 30 or this._UIinventoryOn9[37] != 1:
        if save.MenuType2 == 32 and this._UIinventoryOn9[44] == 0:
            this._GenINFO[52] = 0
            this._TRIGGEREDtext = "hef"
            this._customEvent_anotherThing()
        elif save.MenuType2 != 28 and this._UIinventoryOn9[37] == 1:
            removeImage(this._UIinventory9[37])
            this._UIinventoryOn9[37] = 0
            this._TRIGGEREDtext = "b"
            this._customEvent_anotherThing()
            PlaySound("PrinterOff")
            if save.SkillLevelsMAX[635] < 100 and this._GenINFO[134] == 0:
                this._GenINFO[134] = 1
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 20
                save.DummyText = str(DialogueETC("Lava_Flame2", "Here,_take_this_talent_book!_It_unlocks_the_Star_Talent_that_lets_you_take_resource_samples_for_the_3d_printer!!!", getScreenX()
                  + 380, getScreenY() + 120))
                i = "3635100"
                t = randomInt(0, 0)
                s = save.OtherPlayers
                DropSomething(
                    "TalentBook1", i, 1, t, 3, 1, 0,
                    s[str(save.UserInfo[0])].getXCenter() - 16, 2
                )
        elif save.MenuType2 == 31 and this._UIinventoryOn9[41] == 0:
            attachImageToActor(this._UIinventory9[41], this.actor, 23, 1, 1)
            this._UIinventoryOn9[41] = 1
            attachImageToActor(this._UIinventory9[42], this.actor, 359, 257, 1)
            this._UIinventoryOn9[42] = 1
            AdjustImgInst(
                "width", this._UIinventory9[42], -100
                * ceil(max(0, min((WorkbenchStuff("BookReqTime", 0, 0) - save.TimeAway.BookLib)
                  / max(WorkbenchStuff("BookReqTime", 0, 0), 1)
                  * 268, 268)))
            )
            attachImageToActor(this._UIinventory9[43], this.actor, 78, 161, 1)
            this._UIinventoryOn9[43] = 1
            PlaySound("aLibrary")
            if Labb("VIPmembership", "0", 0, 0) > 0.5:
                attachImageToActor(this._UIinventory9[56], this.actor, 23, 288, 1)
                this._UIinventoryOn9[56] = 1
                attachImageToActor(this._UIinventory9[57], this.actor, 78, 335, 1)
                this._UIinventoryOn9[57] = 1
        elif save.MenuType2 != 31 and this._UIinventoryOn9[41] == 1:
            this._DRI = 41
            if this._UIinventoryOn9[floor(this._DRI)] == 1:
                removeImage(this._UIinventory9[floor(this._DRI)])
                this._UIinventoryOn9[floor(this._DRI)] = 0
            this._DRI = 42
            if this._UIinventoryOn9[floor(this._DRI)] == 1:
                removeImage(this._UIinventory9[floor(this._DRI)])
                this._UIinventoryOn9[floor(this._DRI)] = 0
            this._DRI = 43
            if this._UIinventoryOn9[floor(this._DRI)] == 1:
                removeImage(this._UIinventory9[floor(this._DRI)])
                this._UIinventoryOn9[floor(this._DRI)] = 0
            this._DRI = 56
            if this._UIinventoryOn9[floor(this._DRI)] == 1:
                removeImage(this._UIinventory9[floor(this._DRI)])
                this._UIinventoryOn9[floor(this._DRI)] = 0
            this._DRI = 57
            if this._UIinventoryOn9[floor(this._DRI)] == 1:
                removeImage(this._UIinventory9[floor(this._DRI)])
                this._UIinventoryOn9[floor(this._DRI)] = 0
        elif save.MenuType2 == 33 and this._UIinventoryOn9[46] == 0:
            attachImageToActor(this._UIinventory9[46], this.actor, 267, 5, 1)
            this._UIinventoryOn9[46] = 1
            e = 0
            while e < 5:
                o = e
                e += 1
                if o + 5 * this._GenINFO[42] < save.TowerInfo[3]:
                    this._UIinventory9[47][o] = addImgInst(CustomLists.SaltLicks[floor(o
                      + 5 * this._GenINFO[42])][0]
                      + "_x1.png")
                else:
                    this._UIinventory9[47][o] = addImgInst("Blank.png")
                attachImageToActor(this._UIinventory9[47][o], this.actor, 557, 110
                  + 77 * o, 1)
                this._UIinventoryOn9[47][o] = 1
        elif save.MenuType2 != 33 and this._UIinventoryOn9[46] == 1:
            removeImage(this._UIinventory9[46])
            this._UIinventoryOn9[46] = 0
            removeImage(this._UIinventory9[47][0])
            this._UIinventoryOn9[47][0] = 0
            removeImage(this._UIinventory9[47][1])
            this._UIinventoryOn9[47][1] = 0
            removeImage(this._UIinventory9[47][2])
            this._UIinventoryOn9[47][2] = 0
            removeImage(this._UIinventory9[47][3])
            this._UIinventoryOn9[47][3] = 0
            removeImage(this._UIinventory9[47][4])
            this._UIinventoryOn9[47][4] = 0
        elif save.MenuType2 == 34 and this._UIinventoryOn9[48] == 0:
            attachImageToActor(this._UIinventory9[49], this.actor, 673, 37, 1)
            this._UIinventoryOn9[49] = 1
            attachImageToActor(this._UIinventory9[48], this.actor, 324, 7, 1)
            this._UIinventoryOn9[48] = 1
        elif not (save.MenuType2 == 34
            and this._UIinventoryOn9[48] == 1
            or save.MenuType2 == 34
            or this._UIinventoryOn9[48] != 1):
            removeImage(this._UIinventory9[48])
            this._UIinventoryOn9[48] = 0
            removeImage(this._UIinventory9[49])
            this._UIinventoryOn9[49] = 0
```

**Uses:** `AdjustImgInst`, `DialogueETC`, `DropSomething`, `Labb`, `PlaySound`, `WorkbenchStuff`, `_customEvent_anotherThing`, `addImgInst`, `getAnimation`, `getCurrentFrame`, `getXCenter`, `push`, `setAnimation`, `setCurrentFrame`, `set_scaleX`, `set_scaleY`  
**Reads:** `CustomLists`, `DummyList`, `DummyNumber`, `DummyText`, `DummyText3`, `GetPlayersUsernames`, `ItemDefinitionsGET`, `MenuType`, `MenuType2`, `OtherPlayers`, `PlayerDATABASE`, `SkillLevelsMAX`, `TimeAway`, `TowerInfo`, `UserInfo`, `dummyActor`  

### _event_4

**Tables:** `MapName[*]`

```python
CogOrder_entry = save.CogOrder[floor(this._dummynumber)]
if this.wrapper.enabled:
    if not (this._GenINFO[90] == -1
        or this._UIinventoryOn9[64] != 1
        or (this._GenINFO[90] != 4 and this._GenINFO[90] != 9 or this._GenINFO[92] != -1)
        and this._GenINFO[90] != 9999
        or IsXYmouseWithinBounds(this._UIinventory9[64].get_x() / Engine.SCALE + 418, this._UIinventory9[64].get_x() / Engine.SCALE + 451, this._UIinventory9[64].get_y() / Engine.SCALE + 46, this._UIinventory9[64].get_y() / Engine.SCALE + 204) != 1):
        this._GenINFO[101] = 1
    if this._HappyHourXoff > -200 and Dungon() == -1:
        if IsXYmouseWithinBounds(61, 163, 271, 313) == 1 and save.MenuType2 == 0:
            i = GameModel.get().scenes[71].getID()
            n = 0
            s = 0
            r = 0
            if null == r:
                r = 0
            if null == s:
                s = 0
            if null == n:
                n = 0
            temp = createFadeOut(0.5, n << 16 | s << 8 | r)
            r = 0
            s = 0
            n = 0
            if null == s:
                s = 0
            if null == n:
                n = 0
            switchScene(
                i, temp,
                createFadeIn(0.5, n << 16 | s << 8 | r)
            )
            save.BlockMovement = 2
        elif IsXYmouseWithinBounds(22, 61, 271, 313) == 1:
            o = this.attributeTweens._HappyHourXoff
            if null == o:
                (o = new TweenFloat()).doOnUpdate():
                    this._HappyHourXoff = o.value
                this.attributeTweens._HappyHourXoff = o
            o.tween(this._HappyHourXoff, -250, Easing.expoOut, 1000)
            save.BlockMovement = 2
    if this._RandomEventXoff > -200:
        if IsXYmouseWithinBounds(61, 163, 201, 243) == 1
            and save.MenuType2 == 0
            and Windwalker("CompassTempest", 0, 0) == 0
            and ArcaneType("TesseractArcanist", 0, 0) == 0:
            save.BlockMovement = 2
            i = save.FamilyValuesMap
            i.WorldSelected = randomInt(0, floor(max(1, FirebaseStorage.getServerVarLoad("RandEvntWorld"))))
            i = GameModel.get().scenes
            i = i[getIDForScene(str(CustomLists.MapName[floor(this._GenINFO[73])]))].getID()
            r = 0
            s = 0
            n = 0
            if null == s:
                s = 0
            if null == n:
                n = 0
            temp = createFadeOut(0.5, n << 16 | s << 8 | r)
            r = 0
            s = 0
            n = 0
            if null == s:
                s = 0
            if null == n:
                n = 0
            switchScene(
                i, temp,
                createFadeIn(0.5, n << 16 | s << 8 | r)
            )
        elif IsXYmouseWithinBounds(22, 61, 201, 243) == 1:
            g = this.attributeTweens._RandomEventXoff
            if null == g:
                (g = new TweenFloat()).doOnUpdate():
                    this._RandomEventXoff = g.value
                this.attributeTweens._RandomEventXoff = g
            g.tween(this._RandomEventXoff, -250, Easing.expoOut, 1000)
            save.BlockMovement = 2
    if save.MenuType == 0
        and save.MenuType2 == 28
        and this._UIinventoryOn9[0] == 1
        and this._GenINFO[3] == 1:
        if this._GenINFO[11] != this._GenINFO[16]:
            this._GenINFO[16] = -1
        this._GenINFO[11] = -1
        if IsXYmouseWithinBounds(156, 326, 73, 456) == 1 and this._GenINFO[4] == 1:
            this._dummynumber = -1
            if IsXYmouseWithinBounds(170, 307, 114, 158) == 1:
                this._dummynumber = floor((getMouseX() - 170) / 47) + 96
            if IsXYmouseWithinBounds(170, 307, 209, 253) == 1:
                this._dummynumber = floor((getMouseX() - 170) / 47) + 99
            if IsXYmouseWithinBounds(170, 307, 304, 348) == 1:
                this._dummynumber = floor((getMouseX() - 170) / 47) + 102
            if IsXYmouseWithinBounds(170, 307, 399, 443) == 1:
                this._dummynumber = floor((getMouseX() - 170) / 47) + 105
            if this._dummynumber != -1:
                if "Blank" != CogOrder_entry:
                    save.DummyNumber = this._dummynumber
                    save.DummyPixelType = 3
                    createRecycledActor(
                        getActorType(131),
                        getMouseX(),
                        getMouseY(), 0
                    )
                i = save.OptionsListAccount[34] == 0
        elif IsXYmouseWithinBounds(185, 746, 73, 447) == 1:
            if this._GenINFO[0] != 1:
                this._dummynumber = floor((getMouseX() - 185) / 47) + 12
                    * floor((getMouseY() - 73) / 47)
                if "Blank" != CogOrder_entry:
                    if save.OptionsListAccount[34] == 0:
                        save.DummyNumber = this._dummynumber
                        save.DummyPixelType = 3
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
        elif IsXYmouseWithinBounds(158, 777, 65, 455) == 1
            and ResearchStuff("SmallCogSlotsUnlocked", 0, 0) == 1:
            if this._GenINFO[0] != 1:
                this._dummynumber = round(
                    228
                    + 12 * floor((getMouseX() - 158) / 400)
                    + floor((getMouseY() - 65) / 33)
                )
                if "Blank" != CogOrder_entry:
                    save.DummyNumber = this._dummynumber
                    save.DummyPixelType = 3
                    createRecycledActor(
                        getActorType(131),
                        getMouseX(),
                        getMouseY(), 0
                    )
        elif IsXYmouseWithinBounds(2, 139, 75, 306) == 1:
            this._dummynumber = floor((getMouseX() - 2) / 47) + 3
                * floor((getMouseY() - 75) / 47)
            if "Blank" != save.CogOrder[floor(this._dummynumber + (108 + 15 * this._GenINFO[6]))]:
                save.DummyNumber = this._dummynumber + (108 + 15 * this._GenINFO[6])
                save.DummyPixelType = 3
                createRecycledActor(
                    getActorType(131),
                    getMouseX(),
                    getMouseY(), 0
                )
                i = save.OptionsListAccount[34] == 0
    elif save.MenuType == 0
        and save.MenuType2 == 29
        and this._UIinventoryOn9[33] == 1
        and this._GenINFO[23] == -1:
        for index in range(9): # walks save.ShrineInfo[0..8]
            if IsXYmouseWithinBounds(221 + 80 * index, 300 + 80 * index, 388, 473) == 1
                and save.ShrineInfo[index][3] > 0:
                save.DummyPixelType = 4
                save.DummyNumber = index
                createRecycledActor(
                    getActorType(131),
                    getMouseX(),
                    getMouseY(), 0
                )
                this._GenINFO[22] = index
                this._GenINFO[23] = index
```

**Uses:** `ArcaneType`, `Dungon`, `IsXYmouseWithinBounds`, `ResearchStuff`, `Windwalker`, `doOnUpdate`, `getID`, `get_x`, `get_y`, `tween`  
**Reads:** `BlockMovement`, `CogOrder`, `CustomLists`, `DummyNumber`, `DummyPixelType`, `FamilyValuesMap`, `MenuType`, `MenuType2`, `OptionsListAccount`, `PopupType`, `ShrineInfo`  

### _event_5

**Inputs:** `graphics`, `t`, `i`

**Tables:** `ClassNames[*]`, `RANDOlist[16]`, `RANDOlist[57][*]`, `TalentIconNames[*]`, `TalentNamesLANG[*][*]`, `TalentOrder[*]`

```python
AttackLoadout_entry = save.AttackLoadout[floor(save.OptionsList[1])]
if this.wrapper.enabled:
    if save.OptionsListAccount[407] == 0
        and save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == 0
        and save.SkillLevelsMAX[635] > 50:
        setDrawingLayerToActorLayer(save.PixelHelperActor[12])
        graphics.setFont(getFont(721))
        this._dummynumber3 = 0
        if save.CurrentMap % 50 != 0:
            graphics.drawString("a", 4, 0)
            if "Blank" == save.Printer[5]
                and "Blank" == save.Printer[19]
                and "Blank" == save.Printer[33]
                and "Blank" == save.Printer[47]:
                graphics.drawString("b", 9, 125)
            else:
                graphics.drawString("c", 9, 119)
            this._dummynumber3 = 1
        graphics.translateToScreen()
        setDrawingLayerToSceneLayer()
        graphics.setFont(getFont(496))
        if this._dummynumber3 == 1:
            this._dummynumber5 = 0
            for i in range(len(save.AttackLoadout)):
                if 635 in save.AttackLoadout[i]:
                    this._dummynumber5 = 1
            if this._dummynumber5 == 0 and "Blank" == save.Printer[5]:
                if save.MenuType == 6:
                    graphics.drawString(
                        "费", 483,
                        round(410 + 5 * Trigg("sin", 0, 4))
                    )
                elif save.MenuType != 2:
                    graphics.drawString(
                        "费", 623,
                        round(410 + 5 * Trigg("sin", 0, 4))
                    )
                elif save.SkillTabSelected <= 0:
                    if save.SkillTabSelected != -1:
                        graphics.drawString(
                            "费", 870,
                            round(239 + 5 * Trigg("sin", 0, 4))
                        )
                    elif save.PixelHelperActor[0].ActorEvents_29._SkillIconSelected != 635
                        and save.MenuType2 != 7:
                        graphics.drawString(
                            "费", 744,
                            round(166 + 5 * Trigg("sin", 0, 4))
                        )
                    elif save.SkillLevels[635] == 0:
                        graphics.drawString(
                            "费", 880,
                            round(311 + 5 * Trigg("sin", 0, 4))
                        )
                    elif save.MenuType2 != 7:
                        graphics.drawString(
                            "费", 523,
                            round(334 + 5 * Trigg("sin", 0, 4))
                        )
                    elif "Null" in AttackLoadout_entry:
                        graphics.setFont(getFont(6))
                        graphics.alpha = max(min(300 * Trigg("sin", 0, 1.6), 100), 0)
                          / 100
                        graphics.drawString(
                            "逊",
                            round(730 + (61 * AttackLoadout_entry.indexOf("Null") - 182)
                              * abs(Trigg("sin", 0, 0.8))),
                            round(224 + 270 * abs(Trigg("sin", 0, 0.8)))
                        )
                        graphics.alpha = 1
                    else:
                        graphics.drawString(
                            "费", 911,
                            round(417 + 5 * Trigg("sin", 0, 4))
                        )
                else:
                    graphics.drawString(
                        "费", 897,
                        round(17 + 5 * Trigg("sin", 0, 4))
                    )
            elif "Blank" == save.Printer[5]:
                if save.MenuType != 6:
                    graphics.drawString(
                        "费", 483,
                        round(410 + 5 * Trigg("sin", 0, 4))
                    )
                elif 635 in AttackLoadout_entry:
                    graphics.drawString(
                        "费", round(580 + 61 * AttackLoadout_entry.indexOf(635) - 23),
                        round(417 + 5 * Trigg("sin", 0, 4))
                    )
                else:
                    graphics.drawString(
                        "费", 911,
                        round(417 + 5 * Trigg("sin", 0, 4))
                    )
            elif save.MenuType == 6:
                graphics.drawString(
                    "费", 483,
                    round(410 + 5 * Trigg("sin", 0, 4))
                )
            elif save.MenuType == 0 and save.MenuType2 == 0:
                if save.MenuType != 3:
                    graphics.drawString(
                        "费", 691,
                        round(420 + 5 * Trigg("sin", 0, 4))
                    )
            elif save.MenuType == 3 and save.MenuType2 == 0:
                if save.OptionsList[12] != 2:
                    graphics.drawString(
                        "费", 567,
                        round(22 + 5 * Trigg("sin", 0, 4))
                    )
                else:
                    graphics.drawString(
                        "费", 432,
                        round(292 + 5 * Trigg("sin", 0, 4))
                    )
            elif save.MenuType2 == 30:
                for index in range(5):
                    if "Blank" != save.Printer[5 + 2 * index]:
                        graphics.drawString(
                            "费", round(333 + 43 * index - 23),
                            round(5 * Trigg("sin", 0, 4) - 19)
                        )
    if save.MenuType == 0 and save.MenuType2 == 30 and this._UIinventoryOn9[37] == 1:
        graphics.setFont(getFont(484))
        for i in range(6):
            if WorkbenchStuff("PrinterBigSlots", i + 6 * this._GenINFO[27], 0) < 2:
                graphics.drawString("+", 636, round(14 + 76 * i))
        if this._GenINFO[29] == 99567:
            graphics.setFont(getFont(74))
            graphics.drawString("\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", 705, 10)
            graphics.drawString("\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", 705, 68)
            t = 0
            while t < 7:
                i = t
                t += 1
                if i == 0:
                    this._DummyText = "!TAP_A_SAMPLE_TO_MAKE_IT."
                elif i == 1:
                    this._DummyText = "THE_ITEMS_MADE_GO_DIRECTLY"
                elif i == 2:
                    this._DummyText = "TO_YOUR_STORAGE_CHEST."
                elif i == 3:
                    this._DummyText = "temp"
                elif i == 4:
                    this._DummyText = "____NO_SAMPLES?"
                elif i == 5:
                    this._DummyText = "MAKE_SOME_USING_THE"
                elif i == 6:
                    this._DummyText = "STAR_TALENT_ABILITY"
                    graphics.drawString('"', 883, 72)
                graphics.drawString(this._DummyText, 712, round(15 + 16 * i))
        this._dummynumber = 1 + save.OptionsListAccount[125]
            * (2 + Sailing("ArtifactBonus", 4, 1)) / 100
        if Sailing("ArtifactBonus", 4, 0) > 0.5:
            graphics.setFont(getFont(324))
            graphics.drawString("$", 70, 101)
            graphics.drawString(
                "MULTI;"
                + NotateNumber(this._dummynumber, "MultiplierInfo"), 94, 107
            )
        this._dummynumber5 = 0
        this._dummynumber = 1 + getbonus2(1, 178, -1)
            * getLOG(save.OptionsListAccount[138]) / 100
        if this._dummynumber > 1.001:
            graphics.setFont(getFont(322))
            graphics.drawString("$", 32, 202)
            graphics.drawString("&", 64, 205)
            graphics.drawString(
                "MULTI;"
                + NotateNumber(this._dummynumber, "MultiplierInfo"), 103, 214
            )
            this._dummynumber5 = round(1 + this._dummynumber5)
        this._dummynumber = 1 + 2
            * save.OptionsListAccount[323]
            * Summoning("EventShopOwned", 4, 0) / 100
        if Summoning("EventShopOwned", 4, 0) > 0.5:
            graphics.setFont(getFont(322))
            graphics.drawString("$", 32, 202 + 32 * this._dummynumber5)
            graphics.setFont(getFont(564))
            graphics.drawString("$", 65, 205 + 32 * this._dummynumber5)
            graphics.drawString(
                "MULTI;"
                + NotateNumber(this._dummynumber, "MultiplierInfo"), 103, 214
                  + 32 * this._dummynumber5
            )
            this._dummynumber5 = round(1 + this._dummynumber5)
        this._dummynumber = 1 + save.OptionsListAccount[354]
            * Companions(17 = Biggole Mole) / 100
        if Companions(17 = Biggole Mole) > 0.5:
            graphics.setFont(getFont(322))
            graphics.drawString("$", 32, 202 + 32 * this._dummynumber5)
            graphics.setFont(getFont(360))
            graphics.drawString("|", 65, 205 + 32 * this._dummynumber5)
            graphics.drawString(
                "MULTI;"
                + NotateNumber(this._dummynumber, "MultiplierInfo"), 103, 214
                  + 32 * this._dummynumber5
            )
            this._dummynumber5 = round(1 + this._dummynumber5)
        this._dummynumber = 1 + save.OptionsListAccount[364]
            * Windwalker("CompassBonus", 43, 0) / 100
        if Windwalker("CompassBonus", 43, 0) > 0.001:
            graphics.setFont(getFont(322))
            graphics.drawString("$", 32, 202 + 32 * this._dummynumber5)
            graphics.setFont(getFont(151))
            graphics.drawString("由", 65, 205 + 32 * this._dummynumber5)
            graphics.drawString(
                "MULTI;"
                + StringTools.replace(str(NotateNumber(this._dummynumber, "MultiplierInfo")), "#", "千"), 103, 214
                  + 32 * this._dummynumber5
            )
            this._dummynumber5 = round(1 + this._dummynumber5)
        this._dummynumber = 1 + save.OptionsListAccount[479]
            * Thingies("LegendPTS_bonus", 17, 0) / 100
        if Thingies("LegendPTS_bonus", 17, 0) > 0.001:
            graphics.setFont(getFont(322))
            graphics.drawString("$", 32, 202 + 32 * this._dummynumber5)
            graphics.setFont(getFont(323))
            graphics.drawString("锚", 65, 205 + 32 * this._dummynumber5)
            graphics.drawString(
                "MULTI;"
                + StringTools.replace(str(NotateNumber(this._dummynumber, "MultiplierInfo")), "#", "千"), 103, 214
                  + 32 * this._dummynumber5
            )
            this._dummynumber5 = round(1 + this._dummynumber5)
        if this._GenINFO[28] == 1:
            graphics.setFont(getFont(484))
            graphics.drawString("/", 184, 136)
            graphics.setFont(getFont(316))
            this._DummyText = "Tap_samples_to_reset!"
            graphics.drawString(
                this._DummyText,
                round(112 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 157
            )
            graphics.setFont(getFont(472))
            graphics.drawString("ON", 155, 139)
        else:
            graphics.setFont(getFont(316))
            this._DummyText = "Tap_here_to_turn_on!"
            graphics.drawString(
                this._DummyText,
                round(112 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 157
            )
            graphics.setFont(getFont(472))
            graphics.drawString("OFF", 155, 139)
        for i in range(12):
            if "Blank" != save.Printer[floor(2 * (i + 5 * floor(i / 2)) + 84 * this._GenINFO[27] + 15)]:
                graphics.setFont(getFont(484))
                graphics.drawString("{", round(551
                  + 81 * (i - 2 * floor(i / 2))), round(13
                  + 76 * floor(i / 2)))
                this._DummyText = NotateNumber(
                    save.Printer[floor(2 * (i + 5 * floor(i / 2))
                      + 84 * this._GenINFO[27]
                      + 16)], "Big"
                ) + "/hr"
                if WorkbenchStuff("ExtraPrinting", floor(i / 2) + 6 * this._GenINFO[27], 0) / WorkbenchStuff("AdditionExtraPrinting", 0, 0) >= 6:
                    graphics.setFont(getFont(352))
                    this._DummyText = "$" + this._DummyText
                elif WorkbenchStuff("ExtraPrinting", floor(i / 2) + 6 * this._GenINFO[27], 0) / WorkbenchStuff("AdditionExtraPrinting", 0, 0) >= 3:
                    graphics.setFont(getFont(223))
                    this._DummyText = "`" + this._DummyText
                elif WorkbenchStuff("ExtraPrinting", floor(i / 2) + 6 * this._GenINFO[27], 0) / WorkbenchStuff("AdditionExtraPrinting", 0, 0) >= 2:
                    graphics.setFont(getFont(475))
                    this._DummyText = "|" + this._DummyText
                else:
                    graphics.setFont(getFont(316))
                graphics.drawString(
                    this._DummyText,
                    round(586 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2 + 81
                      * (i - 2 * floor(i / 2))), round(15
                      + 76 * floor(i / 2))
                )
            graphics.setFont(getFont(484))
        for i in range(3):
            this._dummynumber2 = 97
            this._dummynumber = 97
            if i == 0:
                if this._GenINFO[27] > 0:
                    this._DummyText = ":"
                else:
                    this._DummyText = '"'
                this._dummynumber = 65
                this._dummynumber2 += 80
            elif i == 1:
                if round(this._GenINFO[27] + 1) < ceil(len(save.GetPlayersUsernames) / 6)
                    and round(this._GenINFO[27] + 1) < ceil(save.TowerInfo[0] / 6):
                    this._DummyText = ";"
                else:
                    this._DummyText = "'"
                this._dummynumber = 183
                this._dummynumber2 += 80
            else:
                graphics.setFont(getFont(472))
                this._DummyText = str(round(this._GenINFO[27] + 1))
                this._dummynumber = 165
                this._dummynumber2 += 82
            graphics.drawString(this._DummyText, round(this._dummynumber), round(this._dummynumber2))
        for i in range(6):
            this._DRI = i
            if i + 6 * this._GenINFO[27] < len(save.GetPlayersUsernames)
                and i + 6 * this._GenINFO[27] < save.TowerInfo[0]:
                this._DummyText = str(save.GetPlayersUsernames[floor(i
                  + 6 * this._GenINFO[27])])
                graphics.setFont(getFont(33))
                this._dummynumber = round(331
                  - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2)
                graphics.drawString(this._DummyText, this._dummynumber, 17
                  + 76 * this._DRI)
                graphics.setFont(getFont(109))
                for i in range(8):
                    this._dummynumber2 = i
                    if 7 * (i + 1) + 266 < this._dummynumber:
                        graphics.drawString("{", 265
                          + 7 * this._dummynumber2
                          + 0 * (125 + -14 * this._dummynumber2), 22
                          + 76 * this._DRI)
                        graphics.drawString("{", 265
                          + 7 * this._dummynumber2
                          + (125 + -14 * this._dummynumber2), 22
                          + 76 * this._DRI)
                graphics.drawString("<", 261, 22 + 76 * this._DRI)
                graphics.drawString("<", 399, 22 + 76 * this._DRI)
            else:
                graphics.setFont(getFont(33))
                this._DummyText = "SLOT_LOCKED"
                this._dummynumber = round(331
                  - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2)
                graphics.drawString(this._DummyText, this._dummynumber, 17
                  + 76 * this._DRI)
    elif save.MenuType == 0 and save.MenuType2 == 31 and this._UIinventoryOn9[41] == 1:
        if save.TowerInfo[7] > 4:
            graphics.setFont(getFont(650))
            graphics.drawString(":", 24, 1)
            if save.Lab[16][3] == 0:
                graphics.drawString("'", 104, 4)
        graphics.setFont(getFont(319))
        this._DummyText = round(this._GenINFO[34] + 1) + "]15"
        graphics.drawString(
            this._DummyText,
            round(106 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 226
        )
        if save.OptionsListAccount[55] > 19 * min(1, max(0, save.Lab[16][3])):
            graphics.setFont(getFont(484))
            graphics.drawString("]", 170, 208)
        graphics.setFont(getFont(360))
        this._DummyText = "temp"
        this._dummynumber = 67
        this._dummynumber2 = 223
        if this._GenINFO[34] > 0:
            this._DummyText = "<"
        graphics.drawString(this._DummyText, this._dummynumber, this._dummynumber2)
        this._DummyText = "temp"
        this._dummynumber = 128
        this._dummynumber2 = 223
        if this._GenINFO[34] < 14:
            this._DummyText = ">"
        graphics.drawString(this._DummyText, this._dummynumber, this._dummynumber2)
        for index2 in range(4):
            this._DummyText = "temp"
            if index2 == 0:
                this._dummynumber = 131
                this._dummynumber2 = 75
                if this._GenINFO[32] > 0:
                    this._DummyText = "<"
            elif index2 == 1:
                this._dummynumber = 300
                this._dummynumber2 = 75
                if this._GenINFO[32] < this._GenINFO[37] - 1:
                    this._DummyText = ">"
            elif index2 == 2:
                this._dummynumber = 103
                this._dummynumber2 = 123
                if this._GenINFO[33] > 0:
                    this._DummyText = "<"
            else:
                this._dummynumber = 331
                this._dummynumber2 = 123
                if this._GenINFO[32] < 3:
                    if this._GenINFO[33] < this._GenINFO[35]:
                        this._DummyText = ">"
                elif this._GenINFO[33] < this._GenINFO[36]:
                    this._DummyText = ">"
            graphics.drawString(this._DummyText, this._dummynumber, this._dummynumber2)
        graphics.setFont(getFont(33))
        this._DummyText = if this._GenINFO[32] == 0 then "WARRIORS" else if this._GenINFO[32] == 1 then "ARCHERS" else if this._GenINFO[32] == 2 then "MAGES" else "PRO_GAMERS"
        graphics.drawString(
            this._DummyText,
            round(224 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 76
        )
        if this._GenINFO[32] < 3:
            this._dummynumber5 = 6 + 12 * this._GenINFO[32] + this._GenINFO[33]
        else:
            this._dummynumber5 = 1 + this._GenINFO[33]
        this._DummyText2 = str(CustomLists.TalentIconNames[floor(CustomLists.TalentOrder[floor(15
          * round(this._dummynumber5 - 1)
          + this._GenINFO[34])])])
        if Language() >= 0:
            this._DummyText2 = str(CustomLists.TalentNamesLANG[floor(Language())][floor(CustomLists.TalentOrder[floor(15
              * round(this._dummynumber5 - 1)
              + this._GenINFO[34])])])
        this._DummyText = str(CustomLists.ClassNames[floor(this._dummynumber5)])
        graphics.drawString(
            this._DummyText,
            round(224 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 125
        )
        this._DummyText = this._DummyText2
        if Language() >= 2:
            graphics.setFont(LANGUAGEfont())
        graphics.drawString(this._DummyText, 149, 162)
        graphics.setFont(getFont(33))
        if str(CustomLists.TalentOrder[floor(15 * round(this._dummynumber5 - 1) + this._GenINFO[34])]) in CustomLists.RANDOlist[16]:
            graphics.setFont(getFont(315))
            this._DummyText = "\\This_Book_is_not_Available"
            graphics.drawString(this._DummyText, 156, 182)
        else:
            graphics.setFont(getFont(109))
            this._DummyText = "*Book_Lv_Range:"
            graphics.drawString(this._DummyText, 156, 182)
            this._dummynumber4 = WorkbenchStuff("minBookLv", 0, 0)
            this._dummynumber5 = WorkbenchStuff("maxBookLv", 0, 0)
            if this._dummynumber4 > 175:
                graphics.setFont(getFont(324))
            elif this._dummynumber4 > 150:
                graphics.setFont(getFont(323))
            else:
                graphics.setFont(getFont(322))
            this._DummyText = this._dummynumber4 + "~"
            graphics.drawString(this._DummyText, 260, 181)
            this._dummynumber = 261 + graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE
            if this._dummynumber5 > 175:
                graphics.setFont(getFont(324))
            elif this._dummynumber5 > 150:
                graphics.setFont(getFont(323))
            else:
                graphics.setFont(getFont(322))
            this._DummyText = str(this._dummynumber5)
            graphics.drawString(this._DummyText, this._dummynumber, 181)
        graphics.setFont(getFont(109))
        this._DummyText = str(save.OptionsListAccount[55])
        graphics.drawString(this._DummyText, 169, 270)
        if save.TimeAway.BookLib > WorkbenchStuff("BookReqTime", 0, 0):
            s = save.TimeAway
            s.BookLib = save.TimeAway.BookLib - WorkbenchStuff(
                "BookReqTime", 0, 0
            )
            save.OptionsListAccount[55] = round(save.OptionsListAccount[55] + 1)
        this._dummynumber5 = max(
            WorkbenchStuff("BookReqTime", 0, 0)
            - save.TimeAway.BookLib, 0
        )
        this._DummyText = if this._dummynumber5 > 86400
            then str(timeDisp2(this._dummynumber5))
            else str(TimerDisplay(this._dummynumber5))
        graphics.drawString(this._DummyText, 254, 270)
        if Labb("VIPmembership", "0", 0, 0) > 0.5:
            graphics.setFont(getFont(316))
            if Labb("VIPlibbooksowned", "0", 0, 0) == 7:
                this._DummyText = "All_books_checked_out!"
            else:
                this._DummyText = "VIP_Membership_needed_for_next_book:"
                  + floor(Labb("VIPmembership", "0", 0, 0))
                  + "/" + ceil(CustomLists.RANDOlist[57 = VIPlibbooksowned][floor(Labb("VIPlibbooksowned", "0", 0, 0))])
                  + "%"
            graphics.drawString(
                this._DummyText,
                round(225 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 313
            )
            graphics.setFont(getFont(319))
            this._DummyText = round(this._GenINFO[59] + 1)
              + "]" + Labb("VIPlibbooksowned", "0", 0, 0)
            graphics.drawString(
                this._DummyText,
                round(106 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 401
            )
            if save.OptionsListAccount[55] > 4:
                graphics.setFont(getFont(484))
                graphics.drawString("]", 170, 383)
            graphics.setFont(getFont(360))
            this._DummyText = "temp"
            this._dummynumber = 67
            this._dummynumber2 = 398
            if this._GenINFO[59] > 0:
                this._DummyText = "<"
            graphics.drawString(this._DummyText, this._dummynumber, this._dummynumber2)
            this._DummyText = "temp"
            this._dummynumber = 128
            this._dummynumber2 = 398
            if this._GenINFO[59] + 1 < Labb("VIPlibbooksowned", "0", 0, 0):
                this._DummyText = ">"
            graphics.drawString(this._DummyText, this._dummynumber, this._dummynumber2)
            graphics.setFont(getFont(324))
            this._DummyText = str(CustomLists.TalentIconNames[floor(CustomLists.TalentOrder[round(641
              + this._GenINFO[59])])])
            if Language() >= 0:
                this._DummyText = str(CustomLists.TalentNamesLANG[floor(Language())][floor(CustomLists.TalentOrder[round(641
                  + this._GenINFO[59])])])
                if Language() >= 2:
                    graphics.setFont(LANGUAGEfont())
            graphics.drawString(this._DummyText, 149, 337)
            graphics.setFont(getFont(109))
            this._DummyText = "*Book_Lv_Range:"
            graphics.drawString(this._DummyText, 156, 357)
            this._dummynumber4 = 1
            this._dummynumber5 = WorkbenchStuff("maxBookLv", 0, 0)
            if this._dummynumber4 > 175:
                graphics.setFont(getFont(324))
            elif this._dummynumber4 > 150:
                graphics.setFont(getFont(323))
            else:
                graphics.setFont(getFont(322))
            this._DummyText = this._dummynumber4 + "~"
            graphics.drawString(this._DummyText, 260, 356)
            this._dummynumber = 261 + graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE
            if this._dummynumber5 > 175:
                graphics.setFont(getFont(324))
            elif this._dummynumber5 > 150:
                graphics.setFont(getFont(323))
            else:
                graphics.setFont(getFont(322))
            this._DummyText = str(this._dummynumber5)
            graphics.drawString(this._DummyText, this._dummynumber, 356)
    elif save.MenuType2 == 32 and this._UIinventoryOn9[44] == 1:
        this._DummyText = if this._GenINFO[52] == 0 then "P" else "Q"
        graphics.setFont(getFont(560))
        graphics.drawString(this._DummyText, 119, 389)
        save.DummyText = "Page_" + round(this._GenINFO[40] + 1)
        graphics.setFont(getFont(472))
        graphics.drawString(
            save.DummyText,
            round(
                228
                - graphics.font.getTextWidth(save.DummyText) / Engine.SCALE / 2
            ), 75
        )
        t = 0
        while t < 6:
            i = t
            t += 1
            if i + 6 * this._GenINFO[40] < len(save.GetPlayersUsernames):
                graphics.setFont(getFont(360))
                save.DummyText = "("
                graphics.drawString(
                    save.DummyText, 183, 100 + 55 * floor(i)
                )
                s = Engine.engine
                save.DummyText = str(save.GetPlayersUsernames[floor(i
                  + 6 * this._GenINFO[40])])
                graphics.setFont(getFont(75))
                graphics.drawString(
                    save.DummyText,
                    round(228 - graphics.font.getTextWidth(save.DummyText)
                      / Engine.SCALE / 2), 103
                      + 55 * floor(i)
                )
        this._dummynumber2 = 0
        for i in range(48):
            if floor(i / 8) + 6 * this._GenINFO[40] < len(save.GetPlayersUsernames):
                if save.GetPlayersUsernames[floor(floor(i / 8) + 6 * this._GenINFO[40])] != save.UserInfo[0]:
                    s = save.PlayerDATABASE
                    this._DummyList2 = s[str(save.GetPlayersUsernames[floor(floor(i / 8)
                      + 6 * this._GenINFO[40])])].PldTraps[i
                      - 8 * floor(i / 8)]
                else:
                    this._DummyList2 = save.PlacedTraps[i - 8 * floor(i / 8)]
                if this._DummyList2[0] != -1:
                    s = Engine.engine
                    save.DummyNumber2 = this._DummyList2[6] - this._DummyList2[2]
                    graphics.setFont(getFont(75))
                    if save.DummyNumber2 > 172800:
                        s = Engine.engine
                        save.DummyText = ceil(save.DummyNumber2 / 86400) + "_Days"
                    elif save.DummyNumber2 > 7200:
                        s = Engine.engine
                        save.DummyText = ceil(save.DummyNumber2 / 3600) + "_Hr"
                    elif save.DummyNumber2 > 120:
                        s = Engine.engine
                        save.DummyText = ceil(save.DummyNumber2 / 60) + "_Min"
                    elif save.DummyNumber2 > 0:
                        s = Engine.engine
                        save.DummyText = ceil(save.DummyNumber2) + "_Sec"
                    else:
                        graphics.setFont(getFont(137))
                        save.DummyText = "Done"
                        this._dummynumber2 = 1
                    graphics.drawString(
                        save.DummyText,
                        round(308 + 58 * (i - 8 * floor(i / 8))
                          - graphics.font.getTextWidth(save.DummyText)
                          / Engine.SCALE / 2), 135
                          + 55 * floor(i / 8)
                    )
        save.DummyText = if this._dummynumber2 == 1 then "f" else "j"
        if this._GenINFO[52] == 1:
            save.DummyText = "F"
        graphics.setFont(getFont(484))
        graphics.drawString(
            save.DummyText, 617, 67
        )
        graphics.setFont(getFont(360))
        if this._GenINFO[40] > 0:
            save.DummyText = "<"
        else:
            save.DummyText = "{"
        graphics.drawString(
            save.DummyText, 181, 73
        )
        if this._GenINFO[40] < floor(len(save.GetPlayersUsernames) / 6):
            save.DummyText = ">"
        else:
            save.DummyText = "}"
        graphics.drawString(
            save.DummyText, 258, 73
        )
        graphics.setFont(getFont(360))
        if this._GenINFO[52] == 0:
            graphics.drawString(
                "COLLECT_TOTAL_RATES;temp"
                + round(TrappingStuffs("CollectAllPCT", 0)) + "%_CRITTERS_AND_"
                + round(TrappingStuffs("CollectAllPCTexp", 0)) + "%_EXP", 320, 432
            )
        else:
            graphics.setFont(getFont(74))
            graphics.drawString("TAP_ABOVE_TRAPS_TO_DELETE", 390, 432)
```

**Uses:** `Companions`, `LANGUAGEfont`, `Labb`, `Language`, `NotateNumber`, `Sailing`, `Summoning`, `Thingies`, `TimerDisplay`, `TrappingStuffs`, `Trigg`, `Windwalker`, `WorkbenchStuff`, `drawString`, `getLOG`, `getTextWidth`, `getbonus2`, `indexOf`, `setFont`, `timeDisp2`, `translateToScreen`  
**Reads:** `AttackLoadout`, `CurrentMap`, `CustomLists`, `DummyNumber2`, `DummyText`, `GetPlayersUsernames`, `Lab`, `MenuType`, `MenuType2`, `OptionsList`, `OptionsListAccount`, `PixelHelperActor`, `PlacedTraps`, `PlayerDATABASE`, `Printer`, `SkillLevels`, `SkillLevelsMAX`, `SkillTabSelected`, `TimeAway`, `TowerInfo`, `UserInfo`  

### _event_6

**Inputs:** `graphics`, `t`, `i`

**Tables:** `WorshipBASEinfos[*][6]`

```python
if this.wrapper.enabled and save.CurrentMap == 100:
    if save.MenuType2 == 42:
        for index in range(4):
            if save.TowerInfo[7] > index + index / 2:
                graphics.setFont(getFont(560))
                if save.Lab[16][index] == 1:
                    this._DummyText = "R"
                else:
                    this._DummyText = "S"
                if index == 0:
                    graphics.drawString(this._DummyText, this._SL1
                      + this._GenINFO[53][index], this._GenINFO[54][index])
                elif index == 1:
                    graphics.drawString(this._DummyText, this._SL2
                      + this._GenINFO[53][index], this._GenINFO[54][index])
                elif index == 2:
                    graphics.drawString(this._DummyText, this._SL3
                      + this._GenINFO[53][index], this._GenINFO[54][index])
                else:
                    graphics.drawString(this._DummyText, this._SL4
                      + this._GenINFO[53][index], this._GenINFO[54][index])
    elif save.MenuType2 == 43:
        if GamingStatType("SuperBitType", 7, 0) == 1:
            PixelHelperActor_value = save.PixelHelperActor[3].ActorEvents_201._GenINFO[58]
              / 6
            for i in range(floor(PixelHelperActor_value + save.PixelHelperActor[3].ActorEvents_201._GenINFO[58] / 7 + 6)):
                this._dummynumber2 = save.TotemInfo[0][i]
                if this._dummynumber2 < 30:
                    graphics.setFont(getFont(319))
                elif this._dummynumber2 < 50:
                    graphics.setFont(getFont(322))
                elif this._dummynumber2 < 100:
                    graphics.setFont(getFont(323))
                elif this._dummynumber2 < 150:
                    graphics.setFont(getFont(324))
                else:
                    graphics.setFont(getFont(564))
                this._DummyText = str(CommaNotation(this._dummynumber2))
                graphics.drawString(
                    this._DummyText,
                    round(this._GenINFO[55]
                      + (276 - 6 * floor(PixelHelperActor_value))
                      + (i * (55 - 7 * floor(PixelHelperActor_value)
                      - 6.9 * floor(save.PixelHelperActor[3].ActorEvents_201._GenINFO[58] / 7))
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2)), round(72
                      + this._GenINFO[56])
                )
            t = 0
            while t < 12:
                i = t
                t += 1
                if i == 0:
                    this._DummyText = "+" + round(GamingStatType("MSA_Bonus", i, 0))
                      + "%_DMG"
                elif i == 1 or i == 2:
                    this._DummyText = "+" + round(GamingStatType("MSA_Bonus", i, 0))
                      + "%_SPD"
                elif i == 3:
                    this._DummyText = "+" + NotateNumber(
                        GamingStatType("MSA_Bonus", i, 0), "Big"
                    ) + "%_Bit"
                elif i == 4:
                    this._DummyText = "+" + round(GamingStatType("MSA_Bonus", i, 0))
                      + "%_Class_XP"
                elif i == 5:
                    this._DummyText = "+" + round(GamingStatType("MSA_Bonus", i, 0))
                      + "%_Skill_XP"
                elif i == 6:
                    if Ninja("EmporiumBonus", 12, 0) == 1:
                        this._DummyText = "+" + round(GamingStatType("MSA_Bonus", i, 0))
                          + "%_EXP"
                    else:
                        this._DummyText = ""
                elif i == 7:
                    if Ninja("EmporiumBonus", 13, 0) == 1:
                        this._DummyText = "+" + round(GamingStatType("MSA_Bonus", i, 0))
                          + "%_Jade"
                    else:
                        this._DummyText = ""
                elif i == 8:
                    if Ninja("EmporiumBonus", 14, 0) == 1:
                        this._DummyText = "+" + round(GamingStatType("MSA_Bonus", i, 0))
                          + "%_Ess"
                    else:
                        this._DummyText = ""
                elif i == 9:
                    if GamingStatType("SuperBitType", 27, 0) == 1:
                        this._DummyText = "+" + round(GamingStatType("MSA_Bonus", i, 0))
                          + "%_POW"
                    else:
                        this._DummyText = ""
                elif i == 10:
                    if GamingStatType("SuperBitType", 44, 0) == 1:
                        this._DummyText = "+" + round(GamingStatType("MSA_Bonus", i, 0))
                          + "%_R.exp"
                    else:
                        this._DummyText = ""
                elif GamingStatType("SuperBitType", 46, 0) == 1:
                    this._DummyText = "+" + round(GamingStatType("MSA_Bonus", i, 0))
                      + "%_Skill3"
                else:
                    this._DummyText = ""
                if not (i != 0
                    or Ninja("EmporiumBonus", 12, 0) != 1
                    and Ninja("EmporiumBonus", 13, 0) != 1
                    and Ninja("EmporiumBonus", 14, 0) != 1):
                    graphics.setFont(getFont(628))
                    graphics.drawString("|", 610, 175)
                if not (i != 0
                    or GamingStatType("SuperBitType", 27, 0) != 1
                    and GamingStatType("SuperBitType", 44, 0) != 1
                    and GamingStatType("SuperBitType", 46, 0) != 1):
                    graphics.setFont(getFont(628))
                    graphics.drawString("닮", 610, 196)
                if i == 6
                    and Ninja("EmporiumBonus", 12, 0) == 0
                    or i == 7
                    and Ninja("EmporiumBonus", 13, 0) == 0
                    or i == 8
                    and Ninja("EmporiumBonus", 14, 0) == 0
                    or i == 9
                    and GamingStatType("SuperBitType", 27, 0) == 0
                    or i == 10
                    and GamingStatType("SuperBitType", 44, 0) == 0
                    or i == 11
                    and GamingStatType("SuperBitType", 46, 0) == 0
                    or i == 1
                    and GamingStatType("SuperBitType", 13, 0) == 0
                    or i == 2
                    and GamingStatType("SuperBitType", 3, 0) == 0
                    or i == 3
                    and GamingStatType("SuperBitType", 20, 0) == 0
                    or i == 4
                    and GamingStatType("SuperBitType", 11, 0) == 0
                    or i == 5
                    and GamingStatType("SuperBitType", 16, 0) == 0:
                    graphics.setFont(getFont(309))
                    if i < 6:
                        graphics.drawString(";", 243
                          + 108 * floor(i / 2) + this._GenINFO[55], round(103
                          + 19 * (i - 2 * floor(i / 2))
                          + this._GenINFO[56]))
                    elif i < 9:
                        if not (Ninja("EmporiumBonus", 12, 0) != 1
                            and Ninja("EmporiumBonus", 13, 0) != 1
                            and Ninja("EmporiumBonus", 14, 0) != 1):
                            graphics.drawString(";", round(243
                              + 108 * (i - 6) + this._GenINFO[55]), round(141
                              + this._GenINFO[56]))
                    elif not (GamingStatType("SuperBitType", 27, 0) != 1
                        and GamingStatType("SuperBitType", 44, 0) != 1
                        and GamingStatType("SuperBitType", 46, 0) != 1):
                        graphics.drawString(";", round(243
                          + 108 * (i - 9) + this._GenINFO[55]), round(160
                          + this._GenINFO[56]))
                else:
                    graphics.setFont(getFont(109))
                    if i < 6:
                        graphics.drawString(this._DummyText, 270
                          + 108 * floor(i / 2) + this._GenINFO[55], round(106
                          + 19 * (i - 2 * floor(i / 2))
                          + this._GenINFO[56]))
                    elif i < 9:
                        graphics.drawString(this._DummyText, round(270
                          + 108 * (i - 6) + this._GenINFO[55]), round(144
                          + this._GenINFO[56]))
                    else:
                        graphics.drawString(this._DummyText, round(270
                          + 108 * (i - 9) + this._GenINFO[55]), round(163
                          + this._GenINFO[56]))
        graphics.setFont(getFont(352))
        if this._GenINFO[57] == -1:
            this._DummyText = "Select_a_Soul"
        else:
            t = save.ItemDefinitionsGET
            this._DummyText = str(t[("Soul"
              + round(this._GenINFO[57] + 1))].displayName)
        graphics.drawString(
            this._DummyText,
            round(117 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2 + this._GenINFO[55]), -7
              + this._GenINFO[56]
        )
        this._DummyText = str(floor(save.PlayerStuff[0]))
        if this._GenINFO[57] != -1
            and floor(save.PlayerStuff[0]) < round(CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][6]):
            graphics.setFont(getFont(315))
        graphics.drawString(
            this._DummyText,
            round(45 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE + this._GenINFO[55]), 110
              + this._GenINFO[56]
        )
        graphics.setFont(getFont(352))
        this._DummyText = if this._GenINFO[57] == -1 then "NA"
            else str(round(CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][6]))
        graphics.drawString(this._DummyText, 56
          + this._GenINFO[55], 110 + this._GenINFO[56])
        graphics.setFont(getFont(560))
        if this._GenINFO[57] != -1:
            graphics.drawString("T", 10
              + 59 * 2inputs("Xspace", this._GenINFO[57], 4)
              + this._GenINFO[55], 10 + 39
              * 2inputs("Yspace", this._GenINFO[57], 4)
              + this._GenINFO[56])
        if ResearchStuff("MSA_BonusRewards", 0, 0) > 1:
            graphics.setFont(getFont(746))
            graphics.drawString("|", 370, 173)
            graphics.setFont(getFont(109))
            this._DummyText = StringTools.replace(
                str(NotateNumber(ResearchStuff("MSA_BonusRewards", 0, 0), "MultiplierInfo")), "#", "x"
            ) + "temp'All_Quick'_bonus_is_active!"
            graphics.drawString(this._DummyText, 399, 184)
```

**Uses:** `2inputs`, `CommaNotation`, `GamingStatType`, `Ninja`, `NotateNumber`, `ResearchStuff`, `WorshipStuff`, `drawString`, `getTextWidth`, `setFont`  
**Reads:** `CurrentMap`, `CustomLists`, `ItemDefinitionsGET`, `Lab`, `MenuType2`, `PixelHelperActor`, `PlayerStuff`, `TotemInfo`, `TowerInfo`  

### _event_CONSTRUCTION

**Inputs:** `e`

**Tables:** `TowerInfo[*][8]`

```python
CogOrder_entry = str(save.CogOrder[floor(this._DRI2 + 96)])
if this.wrapper.enabled:
    if save.MenuType2 != 32 and this._UIinventoryOn9[44] == 1:
        this._TRIGGEREDtext = "e"
        this._customEvent_anotherThing()
    elif save.MenuType == 0 and save.MenuType2 == 28 and this._UIinventoryOn9[0] == 0:
        this._dummynumber5 = 1
        for i in range(len(save.GetPlayersUsernames)):
            s = save.PlayerDATABASE
            r = str(save.GetPlayersUsernames[i])
            if s[r].Lv0[8] >= this._dummynumber5:
                r = save.PlayerDATABASE
                this._dummynumber5 = r[str(save.GetPlayersUsernames[i])].Lv0[8]
        e = 0
        t = len(save.CogMap)
        while e < t:
            i = e++
            if "around" == save.CogMap[i].h:
                s = save.CogMap[i]
                if "e" in save.CogMap[i]:
                    s = save.CogMap[i]
                    if "e" in save.CogMap[i]:
                        deletes.e
                r = save.CogMap[i]
                if "g" in save.CogMap[i]:
                    s = save.CogMap[i]
                    if "g" in save.CogMap[i]:
                        deletes.g
                r = save.CogMap[i]
                if "f" in save.CogMap[i]:
                    r = save.CogMap[i]
                    if "f" in save.CogMap[i]:
                        deleter.f
                save.CogMap[i].e = floor(50
                  + this._dummynumber5 / (this._dummynumber5 + 80)
                  * 120)
                save.CogMap[i].f = floor(50
                  + this._dummynumber5 / (this._dummynumber5 + 80)
                  * 160)
        save.ExpType = 8
        save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
        save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
        this._GenINFO[17] = -1
        attachImageToActor(this._UIinventory9[0], this.actor, 0, 6, 1)
        for i in range(9):
            attachImageToActor(this._UIinventory9[1][i], this.actor, round(6
              + 86 * i), 15, 1)
            this._UIinventoryOn9[1][i] = 1
        clearFiltersForImage(this._UIinventory9[1][0])
        if this._GenINFO[3] != 0:
            setFilterForImage(
                this._UIinventory9[1][0],
                createBrightnessFilter(-30)
            )
        clearFiltersForImage(this._UIinventory9[1][1])
        if this._GenINFO[3] != 1:
            setFilterForImage(
                this._UIinventory9[1][1],
                createBrightnessFilter(-30)
            )
        this._UIinventoryOn9[0] = 1
        for i in range(3):
            this._DRI = i
            save.dummyActor = []
            t = save.dummyActor
            s = save.OtherPlayers
            r = str(save.UserInfo[0])
            t.push(s[r].ActorEvents_20._HelmetActor)
            s = Engine.engine
            save.DummyList = []
            save.DummyList.push(save.dummyActor[0].getAnimation())
            save.DummyList.push(save.dummyActor[0].getCurrentFrame())
            save.dummyActor[0].setAnimation("1")
            for s in range(len(save.GetPlayersUsernames)):
                r = save.PlayerDATABASE
                temp = str(save.GetPlayersUsernames[s])
                if "Blank" != r[temp].EquipmentOrder[0][8]:
                    r = save.PlayerDATABASE
                    r = "EquipmentHats38" != r[str(save.GetPlayersUsernames[s])].EquipmentOrder[0][8]
                else:
                    r = false
                if r:
                    r = Engine.engine
                    temp = save.PlayerDATABASE
                    save.DummyText = str(temp[str(save.GetPlayersUsernames[s])].EquipmentOrder[0][8])
                else:
                    r = Engine.engine
                    temp = save.PlayerDATABASE
                    save.DummyText = str(temp[str(save.GetPlayersUsernames[s])].EquipmentOrder[0][0])
                if "Blank" != save.DummyText:
                    r = save.dummyActor[0]
                    temp = save.ItemDefinitionsGET
                    r.setCurrentFrame(floor(temp[save.DummyText].ID + 2))
                else:
                    save.dummyActor[0].setCurrentFrame(0)
                this._UIinventory9[floor(27
                  + 2 * this._DRI)][s] = new BitmapWrapper(new Bitmap(getImageForActor(save.dummyActor[0])))
                this._UIinventory9[floor(27 + 2 * this._DRI)][s].set_scaleY(2)
                this._UIinventory9[floor(27 + 2 * this._DRI)][s].set_scaleX(2)
            this.actor.setAnimation(str(save.DummyList[0]))
            this.actor.setCurrentFrame(floor(save.DummyList[1]))
        if this._GenINFO[3] == 0:
            this._TRIGGEREDtext = "de"
        elif this._GenINFO[3] == 1:
            this._TRIGGEREDtext = "df"
        PlaySound("DrawerOpen")
        this._customEvent_WorkbenchStuff()
    elif save.MenuType == 0 and save.MenuType2 == 28 and this._UIinventoryOn9[0] == 1:
        if this._UIinventory9[22].get_x() / Engine.SCALE != round(-32 + this._CogXoff):
            setXForImage(this._UIinventory9[22], round(-32 + this._CogXoff))
            setXForImage(this._UIinventory9[23][0], round(-19 + this._CogXoff))
            setXForImage(this._UIinventory9[24][0], round(82 + this._CogXoff))
            setXForImage(this._UIinventory9[25][0], round(-18 + this._CogXoff))
            setXForImage(this._UIinventory9[23][1], round(-19 + this._CogXoff))
            setXForImage(this._UIinventory9[24][1], round(82 + this._CogXoff))
            setXForImage(this._UIinventory9[25][1], round(-18 + this._CogXoff))
            setXForImage(this._UIinventory9[23][2], round(-19 + this._CogXoff))
            setXForImage(this._UIinventory9[24][2], round(82 + this._CogXoff))
            setXForImage(this._UIinventory9[25][2], round(-18 + this._CogXoff))
            setXForImage(this._UIinventory9[23][3], round(-19 + this._CogXoff))
            setXForImage(this._UIinventory9[24][3], round(82 + this._CogXoff))
            setXForImage(this._UIinventory9[25][3], round(-18 + this._CogXoff))
            for index in range(12): # walks save.CogOrder[96..107]
                if "Player_" in str(save.CogOrder[index + 96]):
                    this._DRI2 = index
                    for index2 in range(2):
                        this._DRI = 1 - index2
                        setXForImage(
                            this._UIinventory9[round(29
                              + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry.substring(7, len(CogOrder_entry)))], round(this._CogXoff
                              - 181 + 159 + 47 * (this._DRI2 - 3 * floor(this._DRI2 / 3)))
                              + 22 * this._DRI
                        )
                        setYForImage(
                            this._UIinventory9[round(29
                              + this._DRI)][save.GetPlayersUsernames.indexOf(CogOrder_entry.substring(7, len(CogOrder_entry)))], round(94
                              + 95 * floor(this._DRI2 / 3))
                              + 36 * this._DRI
                        )
        if this._GenINFO[17] != this._GenINFO[18]:
            if this._GenINFO[17] == -1:
                this._TRIGGEREDtext = "n"
                this._customEvent_WorkbenchStuff2()
            else:
                this._TRIGGEREDtext = "no"
                this._customEvent_WorkbenchStuff2()
                this._dummynumber3 = save.TowerInfo[floor(66 + this._GenINFO[17])]
                this._dummynumber4 = WorkbenchStuff("TowerBuildReq", this._GenINFO[17], 0)
                if save.TowerInfo[floor(this._GenINFO[17])] < CustomLists.TowerInfo[floor(this._GenINFO[17])][8] + WorkbenchStuff("ExtraMaxLvAtom", CustomLists.TowerInfo[floor(this._GenINFO[17])][8], this._GenINFO[17]):
                    AdjustImgInst("width", this._UIinventory9[9], 100
                      * min(this._dummynumber3 / this._dummynumber4 * 130, 130))
                else:
                    AdjustImgInst("width", this._UIinventory9[9], 13000)
            this._GenINFO[18] = this._GenINFO[17]
    elif save.MenuType2 != 28 and this._UIinventoryOn9[0] == 1:
        PlaySound("DrawerClose")
        save.ExpType = getValueForScene(
            save.SceneEvents_n, "_DefaultExpType"
        )
        removeImage(this._UIinventory9[0])
        this._UIinventoryOn9[0] = 0
        removeImage(this._UIinventory9[1][0])
        this._UIinventoryOn9[1][0] = 0
        removeImage(this._UIinventory9[1][1])
        this._UIinventoryOn9[1][1] = 0
        removeImage(this._UIinventory9[1][2])
        this._UIinventoryOn9[1][2] = 0
        removeImage(this._UIinventory9[1][3])
        this._UIinventoryOn9[1][3] = 0
        removeImage(this._UIinventory9[1][4])
        this._UIinventoryOn9[1][4] = 0
        removeImage(this._UIinventory9[1][5])
        this._UIinventoryOn9[1][5] = 0
        removeImage(this._UIinventory9[1][6])
        this._UIinventoryOn9[1][6] = 0
        removeImage(this._UIinventory9[1][7])
        this._UIinventoryOn9[1][7] = 0
        removeImage(this._UIinventory9[1][8])
        this._UIinventoryOn9[1][8] = 0
        this._TRIGGEREDtext = "abc"
        this._customEvent_WorkbenchStuff()
    if save.MenuType == 0 and save.MenuType2 == 29 and this._UIinventoryOn9[33] == 0:
        this._GenINFO[23] = -1
        attachImageToActor(this._UIinventory9[33], this.actor, 0, 361, 1)
        this._UIinventoryOn9[33] = 1
        for index3 in range(9): # walks save.ShrineInfo[0..8]
            attachImageToActor(this._UIinventory9[34][index3], this.actor, round(229
              + 80 * index3), 394, 1)
            this._UIinventoryOn9[34][index3] = 1
            clearFiltersForImage(this._UIinventory9[35][index3])
            if save.ShrineInfo[index3][3] < 1:
                setFilterForImage(
                    this._UIinventory9[35][index3],
                    createBrightnessFilter(-100)
                )
            attachImageToActor(this._UIinventory9[35][index3], this.actor, round(229
              + 80 * index3), 394, 1)
            this._UIinventoryOn9[35][index3] = 1
    elif this._GenINFO[25] == 2 and this._UIinventoryOn9[33] == 0:
        this._GenINFO[25] = 0
        save.MenuType = 0
        save.MenuType2 = 29
    elif save.MenuType2 != 29 and this._UIinventoryOn9[33] == 1:
        for index4 in range(4):
            this._DRI = 33 + index4
            if this._DRI == 33 or this._DRI == 99:
                if this._UIinventoryOn9[floor(this._DRI)] == 1:
                    removeImage(this._UIinventory9[floor(this._DRI)])
                    this._UIinventoryOn9[floor(this._DRI)] = 0
            else:
                for index5 in range(len(this._UIinventoryOn9[floor(this._DRI)])):
                    if this._UIinventoryOn9[floor(this._DRI)][index5] == 1:
                        removeImage(this._UIinventory9[floor(this._DRI)][index5])
                        this._UIinventoryOn9[floor(this._DRI)][index5] = 0
```

**Uses:** `AdjustImgInst`, `PlaySound`, `WorkbenchStuff`, `_customEvent_WorkbenchStuff`, `_customEvent_WorkbenchStuff2`, `_customEvent_anotherThing`, `getAnimation`, `getCurrentFrame`, `get_x`, `indexOf`, `push`, `setAnimation`, `setCurrentFrame`, `set_scaleX`, `set_scaleY`, `shout`, `substring`  
**Reads:** `CogMap`, `CogOrder`, `CustomLists`, `DummyList`, `DummyText`, `ExpType`, `GetPlayersUsernames`, `ItemDefinitionsGET`, `MenuType`, `MenuType2`, `OtherPlayers`, `PixelHelperActor`, `PlayerDATABASE`, `SceneEvents_n`, `ShrineInfo`, `TowerInfo`, `UserInfo`, `dummyActor`  

### _event_DungHHandRift

**Inputs:** `graphics`, `i`, `s`

**Tables:** `AlchemyDescription[4]`, `RANDOlist[*]`, `RANDOlist[*][*]`, `RANDOlist[100][*]`, `RANDOlist[101][*]`, `RANDOlist[81]`, `RiftStuff[1][*]`, `RiftStuff[5][*]`, `TowerInfo[*][10]`

```python
if this.wrapper.enabled:
    if save.CurrentMap == 1
        and save.OptionsListAccount[157] == 0
        and Script.engine.EveryScene._GenInfoALL[19] == 1:
        graphics.setFont(getFont(496))
        this._DummyText = "9"
        graphics.drawString(this._DummyText, 314, 306)
        this._DummyText = "temp"
        if Language() == 0:
            this._DummyText = "à"
        elif Language() == 1:
            this._DummyText = "è"
        elif Language() == 2:
            this._DummyText = "ï"
        elif Language() == 3:
            this._DummyText = "ô"
        elif Language() == 4:
            this._DummyText = "ù"
        if "temp" != this._DummyText:
            graphics.drawString(this._DummyText, 322, 396)
    if save.Lv0[0] < 30:
        if save.UserInfo[0] == save.GetPlayersUsernames[0]:
            graphics.setFont(getFont(496))
            this._dummynumber2 = 0
            this._dummynumber = 0
            graphics.translateToScreen()
            if save.QuestComplete.Scripticus2 == -1 and save.CurrentMap == 0:
                this._dummynumber = 784
                this._dummynumber2 = 268
                setDrawingLayerToActorLayer(save.PixelHelperActor[12])
            elif save.QuestComplete.Scripticus2 == 0
                and save.QuestStatus.Scripticus2[0] < 5
                and save.CurrentMap == 0:
                this._dummynumber = 911
                this._dummynumber2 = 291
                setDrawingLayerToActorLayer(save.PixelHelperActor[12])
            elif save.QuestComplete.Scripticus2 == 0
                and save.QuestStatus.Scripticus2[0] >= 5
                and save.CurrentMap == 1:
                this._dummynumber = 18
                this._dummynumber2 = 252
                setDrawingLayerToActorLayer(save.PixelHelperActor[12])
            elif save.QuestComplete.Scripticus3 == -1 and save.CurrentMap == 0:
                this._dummynumber = 784
                this._dummynumber2 = 268
                setDrawingLayerToActorLayer(save.PixelHelperActor[12])
            elif save.QuestComplete.Scripticus3 == 0
                and save.QuestStatus.Scripticus3[1] < 1
                and save.MenuType2 == 0
                and save.CurrentMap == 0:
                this._dummynumber = 485
                this._dummynumber2 = 311
                setDrawingLayerToActorLayer(save.PixelHelperActor[12])
            elif save.QuestComplete.Scripticus3 == 0
                and save.QuestStatus.Scripticus3[1] < 1
                and save.MenuType2 == 4
                and save.CurrentMap == 0:
                this._dummynumber = 308
                this._dummynumber2 = 324
            elif save.QuestComplete.Scripticus3 == 0
                and save.QuestStatus.Scripticus3[0] != 1
                and save.QuestStatus.Scripticus3[1] >= 1
                and save.MenuType2 == 0
                and save.CurrentMap == 0:
                this._dummynumber = 129
                this._dummynumber2 = 309
                setDrawingLayerToActorLayer(save.PixelHelperActor[12])
            elif save.QuestComplete.Scripticus3 == 0
                and save.QuestStatus.Scripticus3[0] != 1
                and save.QuestStatus.Scripticus3[1] >= 1
                and save.PixelHelperActor[0].ActorEvents_29._CanMakeItem < 1
                and save.MenuType2 == 2
                and save.CurrentMap == 0:
                this._dummynumber = 626
                this._dummynumber2 = 96
            elif save.QuestComplete.Scripticus4 == -1 and save.CurrentMap == 0:
                this._dummynumber = 784
                this._dummynumber2 = 268
                setDrawingLayerToActorLayer(save.PixelHelperActor[12])
            elif save.QuestComplete.Scripticus4 == 0
                and save.QuestStatus.Scripticus4[0] < 1:
                if save.CurrentMap == 0:
                    this._dummynumber = 911
                    this._dummynumber2 = 291
                    setDrawingLayerToActorLayer(save.PixelHelperActor[12])
                elif save.CurrentMap == 1:
                    this._dummynumber = 905
                    this._dummynumber2 = 208
                    setDrawingLayerToActorLayer(save.PixelHelperActor[12])
            elif save.QuestComplete.Scripticus4 == 0
                and save.QuestStatus.Scripticus4[2] < 1:
                this._dummynumber = 760
                this._dummynumber2 = 418
                setDrawingLayerToActorLayer(save.PixelHelperActor[12])
            elif save.QuestComplete.Scripticus8 == 0:
                if save.QuestStatus.Scripticus8[0] < 1:
                    if save.CurrentMap == 0:
                        this._dummynumber = 911
                        this._dummynumber2 = 291
                        setDrawingLayerToActorLayer(save.PixelHelperActor[12])
                    elif save.CurrentMap == 1:
                        this._dummynumber = 905
                        this._dummynumber2 = 253
                        setDrawingLayerToActorLayer(save.PixelHelperActor[12])
                    elif save.CurrentMap == 2:
                        this._dummynumber = 890 - getScreenX()
                        this._dummynumber2 = 430 - getScreenY()
                        setDrawingLayerToActorLayer(save.PixelHelperActor[12])
                elif save.QuestStatus.Scripticus8[1] < 1 and save.CurrentMap == 14:
                    this._dummynumber = 111 - getScreenX()
                    this._dummynumber2 = 454 - getScreenY()
                    setDrawingLayerToActorLayer(save.PixelHelperActor[12])
            elif save.QuestComplete.Scripticus5 == 0
                and save.QuestStatus.Scripticus5[0] < 5:
                this._dummynumber = 633
                this._dummynumber2 = 418
                setDrawingLayerToActorLayer(save.PixelHelperActor[12])
            elif save.QuestComplete.Scripticus6 == 0
                and save.CurrentMap == 0
                and save.QuestComplete.Glumlee3 != 1:
                this._dummynumber = 13
                this._dummynumber2 = 168
                setDrawingLayerToActorLayer(save.PixelHelperActor[12])
            elif save.QuestComplete.Glumlee2 == 0
                and save.CurrentMap == 6
                and save.MenuType2 != 1
                and save.QuestStatus.Glumlee2[0] < 1
                or save.QuestComplete.Glumlee3 == 0
                and save.CurrentMap == 6
                and save.MenuType2 != 1
                and save.QuestStatus.Glumlee3[0] < 2:
                this._dummynumber = 480
                this._dummynumber2 = 301
                setDrawingLayerToActorLayer(save.PixelHelperActor[12])
            if this._dummynumber > 0 and this._dummynumber2 > 0:
                graphics.drawString(
                    "\\", this._dummynumber,
                    round(6 * Trigg("sin", 0, 1.6) + (this._dummynumber2 - 6))
                )
    elif save.CurrentMap == 166:
        if this._GenINFO[109] == -40:
            if Player("node")[0] in (0, 2, 4, 6, 7, 9):
                this._dummynumber = 1
            else:
                this._dummynumber = 0
            i = 0
            this._dummynumber2 = 0
            s = getActorsOfType(getActorType(358))
            while i < len(s):
                temp = s[i]
                i += 1
                if not (null == temp
                    or temp.dead
                    or temp.recycled
                    or "RiftPortal" != temp.getAnimation()
                    or temp.ActorEvents_358._PersonalNUM != 0):
                    this._dummynumber2 = 1
            if this._GenINFO[110] == 0
                and this._dummynumber == 1
                and this._dummynumber2 == 1:
                this._DeathNoteXoff = 0
                this._GenINFO[110] = 0.5
                o = this.attributeTweens._DeathNoteXoff
                if null == o:
                    (o = new TweenFloat()).doOnUpdate():
                        this._DeathNoteXoff = o.value
                    this.attributeTweens._DeathNoteXoff = o
                o.tween(this._DeathNoteXoff, 60, Easing.quadOut, 1500)
                runLater(3000, this.actor):
                    this._GenINFO[110] = 1
            elif this._GenINFO[110] == 1 and this._dummynumber == 0:
                this._GenINFO[110] = 1.5
                u = this.attributeTweens._DeathNoteXoff
                if null == u:
                    (u = new TweenFloat()).doOnUpdate():
                        this._DeathNoteXoff = u.value
                    this.attributeTweens._DeathNoteXoff = u
                u.tween(this._DeathNoteXoff, 0, Easing.quadOut, 1200)
                runLater(2000, this.actor):
                    this._GenINFO[110] = 0
            if this._GenINFO[109] + this._DeathNoteXoff > -15:
                graphics.setFont(getFont(472))
                if RiftStuff("RiftCompleted", 0) == 1:
                    this._DummyText2 = "₹Rift_Completed._You_may_proceed..."
                else:
                    this._DummyText2 = "Progress:@"
                      + CommaNotation(save.Rift[1 = Rift task progress])
                      + "/" + CommaNotation(CustomLists.RiftStuff[5 = RiftCompleted][floor(RiftStuff("Task", 0))])
                graphics.drawString(this._DummyText2, 10, this._GenINFO[109]
                  - 10 + this._DeathNoteXoff)
        elif this._GenINFO[109] + this._DeathNoteXoff > -15:
            graphics.setFont(getFont(472))
            if save.Rift[0] < 10:
                graphics.drawString(
                    "WELCOME_TO_RIFT_"
                    + round(save.Rift[0] + 1), 10, this._GenINFO[109]
                      + this._DeathNoteXoff
                )
            elif save.Rift[0] < 20:
                graphics.drawString(
                    "YOU'RE_IN_RIFT_"
                    + round(save.Rift[0] + 1), 10, this._GenINFO[109]
                      + this._DeathNoteXoff
                )
            elif save.Rift[0] < 30:
                graphics.drawString(
                    "ENJOY_YOUR_STAY_IN_RIFT_"
                    + round(save.Rift[0] + 1), 10, this._GenINFO[109]
                      + this._DeathNoteXoff
                )
            else:
                graphics.drawString(
                    "YOU'VE_MADE_IT_TO_RIFT_"
                    + round(save.Rift[0] + 1), 10, this._GenINFO[109]
                      + this._DeathNoteXoff
                )
    if this._GenINFO[90] != -1 and this._UIinventoryOn9[64] == 1:
        _UIinventory9_value = this._UIinventory9[64].get_x() / Engine.SCALE
        _UIinventory9_value2 = this._UIinventory9[64].get_y() / Engine.SCALE
        value = graphics.drawString("~", round(_UIinventory9_value
          + 365), round(_UIinventory9_value2
          + 24))
        graphics.setFont(getFont(336))
        this._DummyText = str(CustomLists.RiftStuff[1][floor(2
          + 5 * this._GenINFO[90])])
        graphics.drawString(
            this._DummyText,
            round(_UIinventory9_value + 228
              - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), round(_UIinventory9_value2
              + 21)
        )
        this._DummyText = ""
        if this._GenINFO[90] == 0:
            this._DummyText = "The_trapper_drone_in_World_3_will_automatically_collect_traps_every_24_hours,_and_will_deposit_the_critters_into_your_Storage_Chest_if_there_is_space._@_The_EXP_from_the_Traps_goes_to_the_owner_of_the_traps."
        elif this._GenINFO[90] == 1:
            graphics.setFont(getFont(564))
            this._DummyText = "YOU_HAVE_"
              + RiftStuff("enabledStarSigns", 0)
              + "_INFINITE_STAR_SIGNS"
            graphics.drawString(
                this._DummyText,
                round(_UIinventory9_value
                  + 228 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), round(_UIinventory9_value2
                  + 183)
            )
            this._DummyText = "Permanently_transforms_Star_Signs_into_Infinite_Star_Signs,_which_always_give_their_bonus_AND_don't_give_the_negatives._Infinite_Star_Signs_are_indicated_by_a_little_infinity_icon,_and_are_transformed_in_a_specific_order,_so_you_don't_get_to_choose._Get_more_from_Shiny_Pets_in_Breeding..."
        elif this._GenINFO[90] == 2:
            this._dummynumber = _UIinventory9_value
            this._dummynumber2 = _UIinventory9_value2
            for index in range(24):
                this._dummynumber4 = cache.DNSM.skillLvTotals[index]
                if this._dummynumber4 < 300:
                    graphics.setFont(getFont(319))
                elif this._dummynumber4 < 400:
                    graphics.setFont(getFont(322))
                elif this._dummynumber4 < 500 or this._dummynumber4 < 600:
                    graphics.setFont(getFont(323))
                elif this._dummynumber4 < 750 or this._dummynumber4 < 1000:
                    graphics.setFont(getFont(324))
                else:
                    graphics.setFont(getFont(564))
                if this._GenINFO[92] == -1:
                    if this._dummynumber4 > 0.5:
                        graphics.drawString(
                            "=",
                            round(this._dummynumber
                              + (39 - graphics.font.getTextWidth("="
                              + this._dummynumber4)
                              / Engine.SCALE / 2 + 53
                              * floor(index / 3))), round(this._dummynumber2
                              + (84 + 47 * (index - 3
                              * floor(index / 3))))
                        )
                        graphics.drawString(
                            "__@@" + this._dummynumber4,
                            round(this._dummynumber
                              + (39 - graphics.font.getTextWidth("="
                              + this._dummynumber4)
                              / Engine.SCALE / 2 + 53
                              * floor(index / 3))), round(this._dummynumber2
                              + (86 + 47 * (index - 3
                              * floor(index / 3))))
                        )
                        graphics.setFont(getFont(472))
                        this._DummyText = "Total_Family_LV"
                        graphics.drawString(
                            this._DummyText,
                            round(this._dummynumber
                              + (76 - graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE / 2)), round(this._dummynumber2
                              + 26)
                        )
                        graphics.setFont(getFont(109))
                        this._DummyText = "Tap_Skill_for_Info"
                        graphics.drawString(
                            this._DummyText,
                            round(this._dummynumber
                              + (374 - graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE / 2)), round(this._dummynumber2
                              + 28)
                        )
                        this._DummyText = ""
                elif index == this._GenINFO[92]:
                    graphics.drawString(
                        "=",
                        round(this._dummynumber
                          + (91 - graphics.font.getTextWidth("=" + this._dummynumber4)
                          / Engine.SCALE / 2)), round(this._dummynumber2
                          + 28)
                    )
                    graphics.drawString(
                        "__@@" + this._dummynumber4,
                        round(this._dummynumber
                          + (91 - graphics.font.getTextWidth("=" + this._dummynumber4)
                          / Engine.SCALE / 2)), round(this._dummynumber2
                          + 30)
                    )
                    for index2 in range(7):
                        this._DummyText = ""
                        if cache.DNSM.skillLvRanks[floor(this._GenINFO[92])] <= index2:
                            graphics.alpha = 0.4
                            this._DummyText = "LV_"
                              + this._GenINFO[97][index2]
                              + ";index2"
                        if this._GenINFO[92] == 18:
                            this._DummyText += str("+25%_SPELUNKING_EXP +30%_SPELUNKING_EFFICIENCY ALL_SPELUNKING_CARDS_ARE_NOW_PASSIVE +15_MAX_STAMINA_FOR_EVERYONE +3_DAILY_PAGE_READS +10%_STAMINA_REGEN_RATE 1.50X_ALL_AMBER_GAIN".split(" ")[index2])
                        elif index2 == 1
                            and "" != this._GenINFO[98][floor(this._GenINFO[92])]:
                            this._DummyText += str(this._GenINFO[98][floor(this._GenINFO[92])])
                        else:
                            this._DummyText = if index2 != 2 or this._GenINFO[92] != 0 and this._GenINFO[92] != 2 and this._GenINFO[92] != 3 and this._GenINFO[92] != 5 and this._GenINFO[92] != 6 and this._GenINFO[92] != 8 then this._DummyText
                              + StringTools.replace(str(this._GenINFO[95][index2]), "{", str(this._GenINFO[96][floor(this._GenINFO[92])])) else this._DummyText
                              + StringTools.replace("ALL_{_CARDS_ARE_NOW_PASSIVE", "{", str(this._GenINFO[96][floor(this._GenINFO[92])]))
                        graphics.drawString(
                            this._DummyText,
                            round(this._dummynumber
                              + (228 - graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE / 2)), round(this._dummynumber2
                              + (56 + 20 * index2))
                        )
                        graphics.alpha = 1
                    graphics.setFont(getFont(109))
                    this._DummyText = "Close_X"
                    graphics.drawString(
                        this._DummyText,
                        round(this._dummynumber
                          + (412 - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2)), round(this._dummynumber2
                          + 26)
                    )
                    this._DummyText = ""
        elif this._GenINFO[90] == 3:
            graphics.setFont(getFont(324))
            this._DummyText = "TOTAL_DAMAGE_BONUS;temp+"
              + RiftStuff("eclipseSkulls", 0)
              + "%"
            graphics.drawString(
                this._DummyText,
                round(_UIinventory9_value
                  + 228 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), round(_UIinventory9_value2
                  + 172)
            )
            this._DummyText = "You_can_now_get_Eclipse_Skulls_in_Deathnote,_unlocked_at_1,000,000,000_kills._Eclipse_Skulls_are_worth_20_points,_and_you_also_get_+5%_Multiplicative_Damage."
        elif this._GenINFO[90] == 4:
            if this._GenINFO[106] < 1000:
                graphics.setFont(getFont(319))
            elif this._GenINFO[106] < 2000:
                graphics.setFont(getFont(322))
            elif this._GenINFO[106] < 3000:
                graphics.setFont(getFont(323))
            elif this._GenINFO[106] < 5000:
                graphics.setFont(getFont(324))
            else:
                graphics.setFont(getFont(564))
            this._DummyText = "TOTAL_LV;"
            graphics.drawString(
                this._DummyText,
                round(_UIinventory9_value
                  + 68 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), round(_UIinventory9_value2
                  + 19)
            )
            this._DummyText = str(CommaNotation(this._GenINFO[106]))
            graphics.drawString(
                this._DummyText,
                round(_UIinventory9_value
                  + 68 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), round(_UIinventory9_value2
                  + 33)
            )
            if this._GenINFO[92] == 1:
                this._DummyText = "DAILY_CHANCE_FOR_A_GILDED_STAMP;temp"
                  + floor(this._GenINFO[106] / 100)
                  + "%"
                graphics.drawString(
                    this._DummyText,
                    round(_UIinventory9_value
                      + 228 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), round(_UIinventory9_value2
                      + 162)
                )
            graphics.setFont(getFont(309))
            value
            this._dummynumber = _UIinventory9_value
            this._dummynumber2 = _UIinventory9_value2
            if this._GenINFO[92] == 1:
                this._DummyText = "Every_100_total_levels_of_all_your_stamps,_you_get_a_1%_chance_to_get_a_'Gilded_Stamp'_95%_Reduction_in_Stamp_Upgrade_costs._This_chance_happens_every_day_you_log_in,_and_they_stack_for_whenever_you_want_to_use_them!"
            else:
                if this._GenINFO[101] == 1:
                    this._GenINFO[99] = max(0, min(1, (getMouseY()
                      - (this._dummynumber2 + 47))
                      / 131)) * this._GenINFO[102]
                if IsXYmouseWithinBounds(_UIinventory9_value + 12, _UIinventory9_value + 435, _UIinventory9_value2 + 19, _UIinventory9_value2 + 201) == 1
                    and save.NONdummies[0] != this._GenINFO[107]:
                    this._GenINFO[99] = max(0, min(this._GenINFO[102], this._GenINFO[99]
                      + this._GenINFO[102] * ((this._GenINFO[107] - save.NONdummies[0])
                      / 7.9)))
                    this._GenINFO[107] = save.NONdummies[0]
                graphics.setFont(getFont(560))
                graphics.drawString("#", this._dummynumber
                  + 429, this._dummynumber2
                  + 45)
                graphics.drawString("$", this._dummynumber
                  + 430, round(this._dummynumber2
                  + (47 + this._GenINFO[99] / this._GenINFO[102] * 131)))
                if this._GenINFO[99] != this._GenINFO[100]:
                    this._GenINFO[103] = floor(this._GenINFO[99] / 36)
                    if this._GenINFO[103] != this._GenINFO[104]:
                        this._GenINFO[104] = this._GenINFO[103]
                        this._TRIGGEREDtext = "c"
                        this._customEvent_RiftStuff()
                    this._GenINFO[100] = this._GenINFO[99]
                    this._TRIGGEREDtext = "b"
                    this._customEvent_RiftStuff()
                this._DummyText = ""
        elif this._GenINFO[90] == 5:
            this._DummyText = "You_can_now_get_Eldritch_Artifacts_from_sailing,_but_only_if_you've_found_the_Ancient_form_first."
        elif this._GenINFO[90] == 6:
            graphics.setFont(getFont(309))
            value
            graphics.drawString("'", round(_UIinventory9_value
              + 26), round(_UIinventory9_value2
              + 17))
            if this._GenINFO[108] < 5:
                graphics.setFont(getFont(319))
            elif this._GenINFO[108] < 10:
                graphics.setFont(getFont(322))
            elif this._GenINFO[108] < 25:
                graphics.setFont(getFont(323))
            elif this._GenINFO[108] < len(CustomLists.AlchemyDescription[4]) - 1:
                graphics.setFont(getFont(324))
            else:
                graphics.setFont(getFont(564))
            graphics.drawString(this._GenINFO[108]
              + ("]" + round(len(CustomLists.AlchemyDescription[4])
              - 1)), round(_UIinventory9_value
              + 53), round(_UIinventory9_value2
              + 23))
            this._DummyText = ""
            if this._GenINFO[92] == 1:
                graphics.setFont(getFont(324))
                this._DummyText = "TOTAL_VIAL_BOOST;temp"
                  + round(100 * (1 + 2 * this._GenINFO[108] / 100))
                  / 100 + "#"
                graphics.drawString(
                    this._DummyText,
                    round(_UIinventory9_value
                      + 228 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), round(_UIinventory9_value2
                      + 172)
                )
                this._DummyText = "Each_Gold_Crown_Vial_you_have,_which_is_the_13th_and_final_vial_you_upgrade_to_for_1_Billion_Resource,_now_gives_you_a_1.02x_boost_to_ALL_Vial_Bonuses!"
        elif this._GenINFO[90] == 7:
            graphics.setFont(getFont(319))
            this._DummyText = "TOT_LV;"
            graphics.drawString(
                this._DummyText,
                round(_UIinventory9_value
                  + 52 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), round(_UIinventory9_value2
                  + 19)
            )
            this._DummyText = str(CommaNotation(this._GenINFO[111]))
            graphics.drawString(
                this._DummyText,
                round(_UIinventory9_value
                  + 52 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), round(_UIinventory9_value2
                  + 33)
            )
            graphics.setFont(getFont(309))
            graphics.drawString("~", round(_UIinventory9_value
              + 379), round(_UIinventory9_value2
              + 24))
            if this._GenINFO[92] == 1:
                graphics.setFont(getFont(319))
                for index3 in range(7):
                    this._DummyText = ""
                    if this._GenINFO[111] <= this._GenINFO[112][index3]:
                        graphics.alpha = 0.4
                        this._DummyText = this._GenINFO[112][index3] + "_Total_Lv;"
                    graphics.drawString(
                        (this._DummyText += str(this._GenINFO[113][index3])),
                        round(_UIinventory9_value
                          + 228 - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2), round(_UIinventory9_value2
                          + (53 + 19 * index3))
                    )
                graphics.alpha = 1
                graphics.setFont(getFont(323))
                this._DummyText = ""
                if this._GenINFO[111] >= this._GenINFO[112][0]:
                    this._DummyText2 = "+" + floor(this._GenINFO[111] / 10) + "%"
                    graphics.drawString(
                        this._DummyText2,
                        round(_UIinventory9_value
                          + 106 - graphics.font.getTextWidth(this._DummyText2)
                          / Engine.SCALE / 2), round(_UIinventory9_value2
                          + 200)
                    )
                    this._DummyText = "{"
                if this._GenINFO[111] >= this._GenINFO[112][2]:
                    this._DummyText2 = "+" + 2
                      * floor((this._GenINFO[111] - this._GenINFO[112][2]) / 10)
                      + "%"
                    graphics.drawString(
                        this._DummyText2,
                        round(_UIinventory9_value
                          + 232 - graphics.font.getTextWidth(this._DummyText2)
                          / Engine.SCALE / 2), round(_UIinventory9_value2
                          + 200)
                    )
                    this._DummyText = "{>"
                if this._GenINFO[111] >= this._GenINFO[112][4]:
                    this._DummyText2 = "+" + 5
                      * floor((this._GenINFO[111] - this._GenINFO[112][4]) / 10)
                      + "%"
                    graphics.drawString(
                        this._DummyText2,
                        round(_UIinventory9_value
                          + 379 - graphics.font.getTextWidth(this._DummyText2)
                          / Engine.SCALE / 2), round(_UIinventory9_value2
                          + 200)
                    )
                    this._DummyText = "{>}"
                graphics.drawString(this._DummyText, round(_UIinventory9_value
                  + 39), round(_UIinventory9_value2
                  + 180))
            else:
                for index4 in range(27): # walks save.TowerInfo[0..26]
                    this._dummynumber6 = save.TowerInfo[index4]
                        / CustomLists.TowerInfo[index4][10]
                    if this._dummynumber6 < 0.25:
                        graphics.setFont(getFont(319))
                        this._DummyText = "^" + save.TowerInfo[index4]
                    elif this._dummynumber6 < 0.55:
                        graphics.setFont(getFont(322))
                        this._DummyText = "^" + save.TowerInfo[index4]
                    elif this._dummynumber6 < 0.85:
                        graphics.setFont(getFont(323))
                        this._DummyText = "^" + save.TowerInfo[index4]
                    elif this._dummynumber6 < 0.99:
                        graphics.setFont(getFont(324))
                        this._DummyText = ">" + save.TowerInfo[index4]
                    else:
                        graphics.setFont(getFont(564))
                        this._DummyText = "^" + save.TowerInfo[index4]
                    graphics.drawString(
                        this._DummyText,
                        round(_UIinventory9_value
                          + 43 + 46 * (index4 - 9 * floor(index4 / 9))
                          - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2), round(_UIinventory9_value2
                          + (85 + 51 * floor(index4 / 9)))
                    )
            this._DummyText = ""
        elif this._GenINFO[90] == 8:
            this._DummyText = "You_can_now_level_up_your_cards_to_Lv_6._Yea,_you'd_think_it_would_be_Lv_5_but_remember,_0_stars_is_actually_Lv_1._So_yea,_Ruby_Cards_are_5_star_cards,_which_means_they_are_technically_lv_6!"
        elif this._GenINFO[90] == 9:
            if this._GenINFO[119] < 10000:
                graphics.setFont(getFont(319))
            elif this._GenINFO[119] < 25000:
                graphics.setFont(getFont(322))
            elif this._GenINFO[119] < 100000:
                graphics.setFont(getFont(323))
            elif this._GenINFO[119] < 1000000:
                graphics.setFont(getFont(324))
            else:
                graphics.setFont(getFont(564))
            this._DummyText = "TOTAL_KILLS;"
            graphics.drawString(
                this._DummyText,
                round(_UIinventory9_value
                  + 78 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), round(_UIinventory9_value2
                  + 21)
            )
            this._DummyText = str(CommaNotation(this._GenINFO[119]))
            graphics.drawString(
                this._DummyText,
                round(_UIinventory9_value
                  + 78 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), round(_UIinventory9_value2
                  + 35)
            )
            if this._GenINFO[92] == 1:
                graphics.setFont(getFont(324))
                this._DummyText = "TOTAL_DAMAGE_MULTIPLIER_BONUS;temp"
                  + round(100 * (1 + RiftStuff("KillroyDMG", 0) / 100))
                  / 100 + "#"
                graphics.drawString(
                    this._DummyText,
                    round(_UIinventory9_value
                      + 228 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), round(_UIinventory9_value2
                      + 162)
                )
            graphics.setFont(getFont(309))
            value
            this._dummynumber = _UIinventory9_value
            this._dummynumber2 = _UIinventory9_value2
            if this._GenINFO[92] == 1:
                this._DummyText = "The_most_kills_you_have_on_each_monster_type_in_Killroy's_Slaughterhouse_is_added_up,_resulting_in_your_TOTAL_KILLS_score._The_higher_this_is,_the_higher_your_Damage_Multiplier_bonus_below_is,_which_applies_to_all_characters_all_the_time!"
            else:
                if this._GenINFO[101] == 1:
                    this._GenINFO[99] = max(0, min(1, (getMouseY()
                      - (this._dummynumber2 + 47))
                      / 131)) * this._GenINFO[102]
                if IsXYmouseWithinBounds(_UIinventory9_value + 12, _UIinventory9_value + 435, _UIinventory9_value2 + 19, _UIinventory9_value2 + 201) == 1
                    and save.NONdummies[0] != this._GenINFO[107]:
                    this._GenINFO[99] = max(0, min(this._GenINFO[102], this._GenINFO[99]
                      + this._GenINFO[102] * ((this._GenINFO[107] - save.NONdummies[0])
                      / 7.9)))
                    this._GenINFO[107] = save.NONdummies[0]
                graphics.setFont(getFont(560))
                graphics.drawString("#", this._dummynumber
                  + 429, this._dummynumber2
                  + 45)
                graphics.drawString("$", this._dummynumber
                  + 430, round(this._dummynumber2
                  + (47 + this._GenINFO[99] / this._GenINFO[102] * 131)))
                for index5 in range(len(this._GenINFO[120])):
                    KRbest_entry = save.KRbest[str(this._GenINFO[120][index5])]
                    this._dummynumber5 = round(55
                      + 15 * index5 - this._GenINFO[99]
                      / this._GenINFO[102] * 15
                      * (len(this._GenINFO[120]) - 9))
                    if this._dummynumber5 > 45 and this._dummynumber5 < 203:
                        graphics.alpha = 1
                        if this._dummynumber5 < 55:
                            graphics.alpha = max(0, 100
                              - 10 * (55 - this._dummynumber5))
                              / 100
                        elif this._dummynumber5 > 193:
                            graphics.alpha = max(0, 10 * (203 - this._dummynumber5))
                              / 100
                        if KRbest_entry < 500:
                            graphics.setFont(getFont(95))
                        elif KRbest_entry < 1000:
                            graphics.setFont(getFont(650))
                        elif KRbest_entry < 2500:
                            graphics.setFont(getFont(651))
                        elif KRbest_entry < 5000:
                            graphics.setFont(getFont(652))
                        else:
                            graphics.setFont(getFont(108))
                        graphics.drawString(
                            save.MonsterDefinitionsGET[str(this._GenINFO[120][index5])].Name
                              + ";index5"
                            + CommaNotation(KRbest_entry), this._dummynumber
                              + 52, round(this._dummynumber2
                              + min(193, max(55, this._dummynumber5)))
                        )
                        graphics.setFont(getFont(492))
                        graphics.drawString(str(this._GenINFO[121][index5]), this._dummynumber
                          + 35, round(4 + (this._dummynumber2
                          + min(193, max(55, this._dummynumber5)))))
                graphics.alpha = 1
                this._DummyText = ""
        elif this._GenINFO[90] == 10:
            graphics.setFont(getFont(309))
            value
            if this._GenINFO[92] == 1:
                this._DummyText = "Once_you_reach_the_top_floor_of_the_Ninja_Castle,_you_can_restart_from_the_bottom_on_a_higher_difficulty_for_increased_Jade_and_Sneaking_EXP_gain,_as_well_as_a_new_Mastery_Bonus_tier!temp@___@_You_can_change_which_Mastery_Difficulty_you're_on_whenever_you_want_with_no_penalty,_don't_worry."
            else:
                graphics.setFont(getFont(652))
                this._DummyText = ""
                if save.OptionsListAccount[231] == 0
                    and save.OptionsListAccount[232] > 0:
                    this._DummyText = "&"
                elif save.OptionsListAccount[231] > 0
                    and save.OptionsListAccount[232] > save.OptionsListAccount[231]:
                    this._DummyText = "$"
                elif save.OptionsListAccount[231] > 0
                    and not (save.OptionsListAccount[232] > save.OptionsListAccount[231]):
                    this._DummyText = "Ê"
                graphics.drawString(this._DummyText, round(_UIinventory9_value
                  + 21), round(_UIinventory9_value2
                  + 16))
                graphics.drawString("#", round(_UIinventory9_value
                  + 42), round(_UIinventory9_value2
                  + 17))
                this._DummyText = str(CustomLists.RANDOlist[100][floor(save.OptionsListAccount[231])])
                graphics.drawString(
                    this._DummyText,
                    round(_UIinventory9_value
                      + 70 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), round(_UIinventory9_value2
                      + 31)
                )
                if save.OptionsListAccount[231] == save.OptionsListAccount[232]:
                    this._DummyText = "{"
                    graphics.drawString(this._DummyText, round(_UIinventory9_value
                      + 139), round(_UIinventory9_value2
                      + 169))
                    if Ninja("FloorsUnlocked", 0, 0) < 12:
                        graphics.drawString("}}", round(_UIinventory9_value
                          + 141), round(_UIinventory9_value2
                          + 171))
                    graphics.setFont(getFont(223))
                    this._DummyText = "Reach_Floor_12"
                    graphics.drawString(this._DummyText, round(_UIinventory9_value
                      + 190 - -39), round(_UIinventory9_value2
                      + 174))
                    graphics.setFont(getFont(109))
                    graphics.alpha = 0.5
                    this._DummyText = "Currently_on_" + Ninja("FloorsUnlocked", 0, 0)
                    graphics.drawString(this._DummyText, round(_UIinventory9_value
                      + 190 - -39), round(_UIinventory9_value2
                      + 187))
                    graphics.alpha = 1
                graphics.setFont(getFont(324))
                i = 0
                while i < 7:
                    temp = i
                    i += 1
                    if temp < save.OptionsListAccount[232]:
                        this._DummyText = str(CustomLists.RANDOlist[101][temp])
                    else:
                        graphics.alpha = 0.5
                        this._DummyText = "MASTERY_" + round(temp + 1) + "_REQUIRED..."
                    graphics.drawString(
                        this._DummyText,
                        round(_UIinventory9_value
                          + (228 - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2)), round(_UIinventory9_value2
                          + (57 + 16 * temp))
                    )
                    graphics.alpha = 1
                this._DummyText = ""
        elif this._GenINFO[90] == 11:
            graphics.setFont(getFont(652))
            this._DummyText = "YOUR_MAX_RIBBON_RANK_IS_"
              + CookingR("RibbonsMaxLV", 0, 0)
            graphics.drawString(
                this._DummyText,
                round(_UIinventory9_value
                  + 228 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), round(_UIinventory9_value2
                  + 172)
            )
            this._DummyText = "The_Meal_Menu_in_W4_now_has_the_MASTERY_shelf!_Gain_Mastery_EXP_to_rank_up,_each_rank_gives_you_Pink_and_Yellow_PTS._Pink_are_spent_boosting_Cooking_in_various_ways,_Yellow_are_spent_boosting_Meals_directly._@_Your_Max_Ribbon_Rank_has_been_raised_by_+5"
        elif this._GenINFO[90] == 12:
            this._DummyText = "Hey,_it's_me,_the_Rift_Guy._I_know_I_know,_I'm_kind_of_a_big_deal..._anyway,_so_like,_there_isn't_anything_else_to_unlock_in_the_Rift_at_the_moment._But_it_won't_be_this_way_forever,_so_don't_forget_about_me._Not_like_you_would,_I_mean_who_could_forget_this_handsome_face."
        if "" != this._DummyText:
            graphics.setFont(getFont(472))
            this._Fonty = getFont(472)
            this._DummyList = []
            this._DummyList.push(398)
            this._DummyList.push(1)
            this._DummyList.push("")
            this._DummyList.push(this._Fonty)
            this._DummyList = linesofText(this._DummyText, this._DummyList)
            for index6 in range(len(this._DummyList)):
                graphics.drawString(
                    str(this._DummyList[index6]),
                    round(_UIinventory9_value
                      + 228 - graphics.font.getTextWidth(str(this._DummyList[index6]))
                      / Engine.SCALE / 2), round(round(_UIinventory9_value2
                      + (54 + 19 * index6)))
                )
    if this._RandomEventXoff > -200:
        graphics.setFont(getFont(474))
        graphics.drawString("<", this._RandomEventXoff, 180)
        if this._GenINFO[72] == 0:
            this._DummyText = '"'
        elif this._GenINFO[72] == 1:
            this._DummyText = "{"
        elif this._GenINFO[72] == 2:
            this._DummyText = "/"
        elif this._GenINFO[72] == 3:
            this._DummyText = "?"
        elif this._GenINFO[72] == 4:
            this._DummyText = ">"
        graphics.drawString(this._DummyText, this._RandomEventXoff + 1, 181)
    if this._UIinventoryOn9[60] == 1 and save.MenuType != 4 and save.MenuType2 == 0:
        graphics.setFont(getFont(319))
        s = len(CustomLists.RANDOlist[round(82 + this._GenINFO[72])])
        for temp in range(s):
            g = CustomMaps.RandoMap
            this._DummyText = "1>" + g[str(CustomLists.RANDOlist[round(82
              + this._GenINFO[72])][temp])]
            if len(CustomLists.RANDOlist[round(82 + this._GenINFO[72])]) == 1:
                graphics.drawString(
                    this._DummyText,
                    round(86 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 80
                )
            else:
                graphics.drawString(
                    this._DummyText,
                    round(48 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2 + 77
                      * temp), 80
                )
        if DungeonStat("PartySize") > this._GenINFO[75]:
            this._GenINFO[75] = DungeonStat("PartySize")
            i = 0
            s = getActorsOfType(getActorType(1))
            while i < len(s):
                temp = s[i]
                i += 1
                if not (null == temp
                    or temp.dead
                    or temp.recycled
                    or temp.ActorEvents_1._MonsterType not in CustomLists.RANDOlist[81]):
                    save.MonsterHP[floor(temp.ActorEvents_1._MonsterID)] = 300
                      * RandomEvent("PtySizeHPBonus", this._GenINFO[75], 0)
                    temp.ActorEvents_1._MonsterHPtot = save.MonsterHP[floor(temp.ActorEvents_1._MonsterID)]
        if this._UIinventoryOn9[62] == 0 and this._GenINFO[75] > 1.5:
            attachImageToActor(
                this._UIinventory9[62],
                save.OriginPixelActor[5], 13, 97, 1
            )
            this._UIinventoryOn9[62] = 1
        if this._UIinventoryOn9[62] == 1 and this._GenINFO[75] > 1.5:
            this._dummynumber2 = this._GenINFO[75]
            graphics.setFont(getFont(319))
            this._DummyText = "PARTY_SIZE;" + round(this._GenINFO[75])
            if "zFishingD" == getCurrentSceneName():
                this._DummyText = "RANDO_ISLAND;"
            graphics.drawString(
                this._DummyText,
                round(88 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 102
            )
            graphics.setFont(getFont(95))
            graphics.drawString("#", 21, 117)
            graphics.drawString("|", 97, 116)
            graphics.setFont(getFont(319))
            graphics.drawString(
                RandomEvent("PtySizeHPBonus", this._GenINFO[75], 0) + "#", 40, 120
            )
            graphics.drawString(
                RandomEvent("PtySizeLootBonus", this._GenINFO[75], 0) + "#", 116, 120
            )
    if this._GenINFO[60] == 1:
        if Dungon() == 0:
            if not (save.MenuType != 0
                and save.MenuType != 6
                or save.PixelHelperActor[9].ActorEvents_498._GenINFO[15] != -1):
                this._dummynumber4 = save.TimeAway.GlobalTime - 604800
                    * floor(save.TimeAway.GlobalTime / 604800)
                this._dummynumber5 = this._GenINFO[61]
                this._dummynumber3 = this._dummynumber5 - this._dummynumber4
                if this._dummynumber3 > 0 and this._dummynumber3 < 3600:
                    graphics.setFont(getFont(474))
                    graphics.drawString("Y", 7, 82)
                    graphics.setFont(getFont(109))
                    if save.OptionsListAccount[93] == 1:
                        this._dummynumber6 = max(1, min(20, save.OptionsListAccount[76]
                          - 1))
                        graphics.drawString("Use_"
                          + this._dummynumber6 + "_passes_at_once_for_"
                          + this._dummynumber6 + "x_rewards!", 13, 106)
                    else:
                        this._dummynumber6 = max(1, min(3, save.OptionsListAccount[76]
                          - 1))
                        graphics.drawString("Only_once_per_week._Now_it's_"
                          + this._dummynumber6 + "x_rewards.", 11, 106)
                    graphics.drawString(str(this._dummynumber6), 151, 91)
                    graphics.drawString(str(this._dummynumber6), 212, 91)
                    graphics.drawString(str(this._dummynumber6), 253, 91)
                    graphics.alpha = 0.75
                    this._dummynumber6 = this._dummynumber3
                    this._DummyText = "Ends_In:temp"
                      + floor(this._dummynumber6
                      / 60) + "min_" + round(this._dummynumber6
                      - 60 * floor(this._dummynumber6 / 60))
                      + "sec"
                    graphics.drawString(
                        this._DummyText, 139
                        - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2, 140
                    )
                    graphics.alpha = 1
                else:
                    graphics.setFont(getFont(474))
                    graphics.drawString("+", 7, 82)
                    graphics.setFont(getFont(319))
                    this._DummyText = if this._dummynumber3 > 0 then str(TimerDisplay(this._dummynumber3)) else "WEDNESDAY"
                    graphics.drawString(this._DummyText, 165, 89)
        elif Dungon() == -1 and this._HappyHourXoff > -200:
            graphics.setFont(getFont(474))
            graphics.drawString("X", this._HappyHourXoff, 250)
    elif not (Dungon() != 0
        or save.MenuType != 0
        and save.MenuType != 6
        or save.PixelHelperActor[9].ActorEvents_498._GenINFO[15] != -1):
        this._dummynumber4 = save.TimeAway.GlobalTime - 604800
            * floor(save.TimeAway.GlobalTime / 604800)
        this._dummynumber5 = this._GenINFO[61]
        this._dummynumber3 = this._dummynumber5 - this._dummynumber4
        graphics.setFont(getFont(474))
        graphics.drawString("+", 7, 82)
        graphics.setFont(getFont(319))
        this._DummyText = if this._dummynumber3 > 3600 then StringTools.replace(StringTools.replace(str(TimerDisplay(this._dummynumber3 - 3600)), "ec", ""), "in", "") else if this._dummynumber3 > 0 then "RE-ENTER_ROOM" else "WEDNESDAY"
        graphics.drawString(this._DummyText, 165, 89)
    if "Tutorial" not in getCurrentSceneName()
        and save.OptionsListAccount[103] >= 0
        and len(save.PixelHelperActor[12].ActorEvents_122._LavaTutStuff) == 7
        and save.PixelHelperActor[12].ActorEvents_122._LavaTutStuff[2] == 0:
        setDrawingLayerToActorLayer(save.PixelHelperActor[12])
        if Language() >= 0:
            graphics.setFont(getFont(593))
            graphics.drawString(
                str(save.Number2Letter[round(8
                  * Language() + save.OptionsListAccount[103])]), 82, 26
            )
        else:
            graphics.setFont(getFont(348))
            graphics.drawString(
                str(save.Number2Letter[round(27
                  + save.OptionsListAccount[103])]), 82, 26
            )
        graphics.setFont(getFont(80))
        this._DummyText = "C:" + round(1000
          * pow(save.OptionsListAccount[103] / 7, 0.9))
          / 10 + "%"
        graphics.drawString(
            this._DummyText,
            round(230 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 117
        )
        graphics.translateToScreen()
    if save.MenuType2 == 3:
        if save.OptionsListAccount[69] >= 3:
            graphics.setFont(getFont(6))
            graphics.drawString("P", 403, 80)
        elif save.OptionsListAccount[69] >= 2:
            graphics.setFont(getFont(6))
            graphics.drawString("S", 428, 80)
        if save.OptionsListAccount[69] >= 1:
            graphics.setFont(getFont(6))
            graphics.drawString("z", 321, 9)
            this._dummynumber6 = 0
            for temp in range(len(save.InventoryOrder)): # walks save.LockedSlots[0..len(save.InventoryOrder) - 1], save.ItemQuantity[0..len(save.InventoryOrder) - 1]
                g = save.ItemDefinitionsGET
                if "dStatue" == str(g[str(save.InventoryOrder[temp])].typeGen).substring(0, 7)
                    and save.LockedSlots[temp] != 1:
                    this._dummynumber6 = save.ItemQuantity[temp]
                      + 0.001 + this._dummynumber6
            for temp in range(len(save.ChestOrder)): # walks save.ChestQuantity[0..len(save.ChestOrder) - 1]
                g = save.ItemDefinitionsGET
                if "dStatue" == str(g[str(save.ChestOrder[temp])].typeGen).substring(0, 7):
                    this._dummynumber6 = save.ChestQuantity[temp]
                      + 0.001 + this._dummynumber6
            if this._dummynumber6 < 1:
                graphics.drawString("y", 534, 20)
            graphics.setFont(getFont(95))
            this._DummyText = "YOU_HAVE_"
              + NotateNumber(this._dummynumber6, "Big")
              + "_STATUES"
            graphics.drawString(
                this._DummyText,
                round(428 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 20
            )
            this._DummyText = "IN_YOUR_INV_AND_STORAGE"
            graphics.drawString(
                this._DummyText,
                round(428 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 37
            )
```

**Uses:** `CommaNotation`, `CookingR`, `DungeonStat`, `Dungon`, `IsXYmouseWithinBounds`, `Language`, `Ninja`, `NotateNumber`, `Player`, `RandomEvent`, `RiftStuff`, `TimerDisplay`, `Trigg`, `_customEvent_RiftStuff`, `doOnUpdate`, `drawString`, `getAnimation`, `getTextWidth`, `get_x`, `get_y`, `linesofText`, `push`, `setFont`, `split`, `substring`, `translateToScreen`, `tween`  
**Reads:** `ChestOrder`, `ChestQuantity`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `GetPlayersUsernames`, `InventoryOrder`, `ItemDefinitionsGET`, `ItemQuantity`, `KRbest`, `LockedSlots`, `Lv0`, `MenuType`, `MenuType2`, `MonsterDefinitionsGET`, `MonsterHP`, `NONdummies`, `Number2Letter`, `OptionsListAccount`, `OriginPixelActor`, `PixelHelperActor`, `QuestComplete`, `QuestStatus`, `Rift`, `TimeAway`, `TowerInfo`, `UserInfo`  

### _event_RiftETC

**Tables:** `NinjaInfo[3]`, `WorshipBASEinfos[*][6]`

```python
WorshipBASEinfos_entry = CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][6]
if this.wrapper.enabled:
    if this._GenINFO[90] != -1 and this._UIinventoryOn9[64] == 1:
        save.BlockMovement = 1
        if this._GenINFO[101] == 0:
            _UIinventory9_value = this._UIinventory9[64].get_y() / Engine.SCALE
            if IsXYmouseWithinBounds(this._UIinventory9[64].get_x() / Engine.SCALE, this._UIinventory9[64].get_x() / Engine.SCALE + 457, _UIinventory9_value, _UIinventory9_value + 219) == 1:
                if this._GenINFO[90] == 2:
                    if this._GenINFO[92] == -1
                        and IsXYmouseWithinBounds(this._UIinventory9[64].get_x() / Engine.SCALE + 23, this._UIinventory9[64].get_x() / Engine.SCALE + 428, _UIinventory9_value + 56, _UIinventory9_value + 186) == 1:
                        this._GenINFO[92] = min(18, max(0, round(3
                          * floor((getMouseX() - (this._UIinventory9[64].get_x() / Engine.SCALE + 20)) / 53)
                          + floor((getMouseY() - (_UIinventory9_value + 46)) / 47))))
                        if save.Lv0[floor(this._GenINFO[92] + 1)] <= 0.5:
                            this._GenINFO[92] = -1
                    else:
                        this._GenINFO[92] = -1
                    this._GenINFO[91] = -1
                    this._TRIGGEREDtext = "a"
                    this._customEvent_RiftStuff()
                elif this._GenINFO[90] == 10
                    and IsXYmouseWithinBounds(this._UIinventory9[64].get_x() / Engine.SCALE + 135, this._UIinventory9[64].get_x() / Engine.SCALE + 225, _UIinventory9_value + 173, _UIinventory9_value + 202) == 1:
                    if save.OptionsListAccount[231] == save.OptionsListAccount[232]
                        and Ninja("FloorsUnlocked", 0, 0) == 12:
                        save.OptionsListAccount[232] = round(save.OptionsListAccount[232]
                          + 1)
                        save.OptionsListAccount[231] = save.OptionsListAccount[232]
                        save.PixelHelperActor[24].ActorEvents_623._GenINFO[87] = 2
                        for r in range(len(save.Ninja[100])):
                            save.Ninja[100][r] = 0
                        save.Ninja[100][0] = 1000
                        save.Ninja[102][0] = 0
                        for r in range(12): # walks save.Ninja[0..11]
                            if Ninja("ActionDisp", r, 0) != 2:
                                save.Ninja[r][0] = 0
                        changemonsterDEF()
                elif this._GenINFO[90] == 10
                    and IsXYmouseWithinBounds(this._UIinventory9[64].get_x() / Engine.SCALE, this._UIinventory9[64].get_x() / Engine.SCALE + 40, _UIinventory9_value, _UIinventory9_value + 50) == 1:
                    save.Spelunk[15][0] = 0
                    save.Spelunk[15][1] = 0
                    save.Spelunk[15][2] = 0
                    save.Spelunk[15][3] = 0
                    save.Spelunk[15][4] = 0
                    save.Spelunk[15][5] = 0
                    save.Spelunk[15][6] = 0
                    save.Spelunk[15][7] = 0
                    save.Spelunk[15][8] = 0
                    save.Spelunk[15][9] = 0
                    save.Spelunk[15][10] = 0
                    save.Spelunk[15][11] = 0
                    if getMouseY() < _UIinventory9_value + 32:
                        if save.OptionsListAccount[231] < save.OptionsListAccount[232]:
                            save.OptionsListAccount[231] = round(save.OptionsListAccount[231]
                              + 1)
                            save.PixelHelperActor[24].ActorEvents_623._GenINFO[87] = 1
                            changemonsterDEF()
                            for r in range(len(CustomLists.NinjaInfo[3 = DoorMaxHP])):
                                if Ninja("DoorMaxHP", r, 0) - save.Ninja[100][r] <= 0:
                                    save.PixelHelperActor[24].ActorEvents_623._GenINFO[87] = min(12, r
                                      + 2)
                            for r in range(12): # walks save.Ninja[0..11]
                                if Ninja("ActionDisp", r, 0) != 2:
                                    save.Ninja[r][0] = min(save.Ninja[r][0], save.PixelHelperActor[24].ActorEvents_623._GenINFO[87]
                                      - 1)
                            save.Ninja[102][0] = 0
                    elif save.OptionsListAccount[231] > 0:
                        save.OptionsListAccount[231] = round(max(0, save.OptionsListAccount[231]
                          + -1))
                        save.PixelHelperActor[24].ActorEvents_623._GenINFO[87] = 12
                        changemonsterDEF()
                elif not (this._GenINFO[90] != 4
                    and this._GenINFO[90] != 6
                    and this._GenINFO[90] != 7
                    and this._GenINFO[90] != 9
                    and this._GenINFO[90] != 10):
                    if this._GenINFO[92] != 1
                        and IsXYmouseWithinBounds(this._UIinventory9[64].get_x() / Engine.SCALE + 354, this._UIinventory9[64].get_x() / Engine.SCALE + 435, _UIinventory9_value + 19, _UIinventory9_value + 46) == 1:
                        this._GenINFO[92] = 1
                    else:
                        this._GenINFO[92] = -1
                    this._GenINFO[91] = -1
                    this._TRIGGEREDtext = "a"
                    this._customEvent_RiftStuff()
            else:
                this._GenINFO[94] = this._GenINFO[90]
                runLater(100, this.actor):
                    this._GenINFO[94] = -1
                this._GenINFO[90] = -1
                this._TRIGGEREDtext = "a"
                this._customEvent_RiftStuff()
        this._GenINFO[101] = 0
    if save.CurrentMap == 100:
        if save.MenuType2 == 42:
            if IsXYmouseWithinBounds(254, 740, 0, 540) != 1:
                save.MenuType2 = 0
            else:
                i = 0
                while i < 4:
                    r = i++
                    if save.TowerInfo[7] > r + r / 2
                        and IsXYmouseWithinBounds(this._GenINFO[53][r] - 30, this._GenINFO[53][r] + 70, this._GenINFO[54][r] - 30, this._GenINFO[54][r] + 30) == 1:
                        if save.Lab[16][r] == 1:
                            if r == 0:
                                i = [this.attributeTweens._SL1]
                                if null == i[0]:
                                    i[0] = new TweenFloat()
                                    i[0].doOnUpdate() with t = i:
                                        this._SL1 = t[0].value
                                    this.attributeTweens._SL1 = i[0]
                                i[0].tween(this._SL1, 0, Easing.expoOut, 600)
                            elif r == 1:
                                i = [this.attributeTweens._SL2]
                                if null == i[0]:
                                    i[0] = new TweenFloat()
                                    i[0].doOnUpdate() with t = i:
                                        this._SL2 = t[0].value
                                    this.attributeTweens._SL2 = i[0]
                                i[0].tween(this._SL2, 0, Easing.expoOut, 600)
                            elif r == 2:
                                i = [this.attributeTweens._SL3]
                                if null == i[0]:
                                    i[0] = new TweenFloat()
                                    i[0].doOnUpdate() with t = i:
                                        this._SL3 = t[0].value
                                    this.attributeTweens._SL3 = i[0]
                                i[0].tween(this._SL3, 0, Easing.expoOut, 600)
                            else:
                                i = [this.attributeTweens._SL4]
                                if null == i[0]:
                                    i[0] = new TweenFloat()
                                    i[0].doOnUpdate() with t = i:
                                        this._SL4 = t[0].value
                                    this.attributeTweens._SL4 = i[0]
                                i[0].tween(this._SL4, 0, Easing.expoOut, 600)
                            save.Lab[16][r] = 0
                        else:
                            if r == 0:
                                i = [this.attributeTweens._SL1]
                                if null == i[0]:
                                    i[0] = new TweenFloat()
                                    i[0].doOnUpdate() with t = i:
                                        this._SL1 = t[0].value
                                    this.attributeTweens._SL1 = i[0]
                                i[0].tween(this._SL1, 30, Easing.expoOut, 600)
                            elif r == 1:
                                i = [this.attributeTweens._SL2]
                                if null == i[0]:
                                    i[0] = new TweenFloat()
                                    i[0].doOnUpdate() with t = i:
                                        this._SL2 = t[0].value
                                    this.attributeTweens._SL2 = i[0]
                                i[0].tween(this._SL2, 30, Easing.expoOut, 600)
                            elif r == 2:
                                i = [this.attributeTweens._SL3]
                                if null == i[0]:
                                    i[0] = new TweenFloat()
                                    i[0].doOnUpdate() with t = i:
                                        this._SL3 = t[0].value
                                    this.attributeTweens._SL3 = i[0]
                                i[0].tween(this._SL3, 30, Easing.expoOut, 600)
                            else:
                                i = [this.attributeTweens._SL4]
                                if null == i[0]:
                                    i[0] = new TweenFloat()
                                    i[0].doOnUpdate() with t = i:
                                        this._SL4 = t[0].value
                                    this.attributeTweens._SL4 = i[0]
                                i[0].tween(this._SL4, 30, Easing.expoOut, 600)
                            save.Lab[16][r] = 1
                        break
        elif save.MenuType2 == 43:
            if IsXYmouseWithinBounds(this._GenINFO[55] + 9, this._GenINFO[55] + 222, this._GenINFO[56] + 13, this._GenINFO[56] + 76) == 1:
                this._dummynumber = floor((getMouseX() - this._GenINFO[55]) / 59) + 4
                    * floor((getMouseY() - (this._GenINFO[56] + 8)) / 40)
                if save.TotemInfo[0][floor(this._dummynumber)] >= 5:
                    this._GenINFO[57] = this._dummynumber
            elif IsXYmouseWithinBounds(this._GenINFO[55] + 93, this._GenINFO[55] + 169, this._GenINFO[56] + 85, this._GenINFO[56] + 123) == 1:
                if this._GenINFO[57] != -1
                    and floor(save.PlayerStuff[0]) >= WorshipBASEinfos_entry
                    and WorshipStuff("SoulRewards", 0) > 0.5:
                    save.PixelHelperActor[7].ActorEvents_340._TRIGGEREDtext = "ZZZ"
                    save.PixelHelperActor[7].shout("_customEvent_TrapStuff")
            elif IsXYmouseWithinBounds(this._GenINFO[55] + 169, this._GenINFO[55] + 229, this._GenINFO[56] + 85, this._GenINFO[56] + 123) == 1:
                if this._GenINFO[57] != -1:
                    for index in range(1000):
                        if floor(save.PlayerStuff[0]) < WorshipBASEinfos_entry:
                            break
                        save.PixelHelperActor[7].ActorEvents_340._WorshipRewardMulti = 1
                        while floor(save.PlayerStuff[0]) > 5 * WorshipBASEinfos_entry * save.PixelHelperActor[7].ActorEvents_340._WorshipRewardMulti:
                            save.PixelHelperActor[7].ActorEvents_340._WorshipRewardMulti = 5
                              * save.PixelHelperActor[7].ActorEvents_340._WorshipRewardMulti
                        if index == 0:
                            save.dummyDamageDealt = WorshipStuff("SoulRewards", 0)
                                * ResearchStuff("MSA_BonusRewards", 0, 0)
                                * floor(save.PlayerStuff[0] / WorshipBASEinfos_entry)
                            save.dummyDisplayPopup = "SOULS_DEPOSITED_TO_STORAGE"
                            createRecycledActor(
                                getActorType(34), 8, 457, 2
                            )
                        if WorshipStuff("SoulRewards", 0) > 0.5:
                            save.PixelHelperActor[7].ActorEvents_340._TRIGGEREDtext = "ZZZb"
                            save.PixelHelperActor[7].shout("_customEvent_TrapStuff")
                    if ResearchStuff("MSA_BonusRewards", 0, 0) > 1:
                        save.OptionsListAccount[501] = 1
            elif IsXYmouseWithinBounds(this._GenINFO[55] + -10, this._GenINFO[55] + 235, this._GenINFO[56] + -10, this._GenINFO[56] + 140) != 1:
                save.MenuType2 = 0
    if save.MenuType2 == 3
        and IsXYmouseWithinBounds(532, 602, 19, 56) == 1
        and save.OptionsListAccount[69] >= 1:
        this._GenINFO[124] = 0
        this._DummyList2 = []
        for r in range(len(save.InventoryOrder)): # walks save.LockedSlots[0..len(save.InventoryOrder) - 1], save.ItemQuantity[0..len(save.InventoryOrder) - 1], save.ItemMap[0..len(save.InventoryOrder) - 1]
            temp = save.ItemDefinitionsGET
            o = str(save.InventoryOrder[r])
            if "dStatue" == str(temp[o].typeGen).substring(0, 7)
                and save.LockedSlots[r] != 1:
                if save.Tasks[5][0] == 22:
                    TaskProgress(0, 8, "total", 1)
                temp = save.ItemDefinitionsGET
                o = str(save.InventoryOrder[r])
                if "dStatueStone" == temp[o].typeGen:
                    temp = Engine.engine
                    save.DummyNumber2 = save.ItemQuantity[r]
                    if randomFloat() < cache.DNSM.AlchVials.StatueDouble / 100:
                        temp = Engine.engine
                        save.DummyNumber2 = 2 * save.DummyNumber2
                    temp = Engine.engine
                    o = save.DummyNumber2
                    u = 1 + max(
                        0, 0.1
                        * ArbitraryCode("StatueOnyxOwned") + 0.15
                        * ArbitraryCode("StatueZenithOwned")
                    )
                    g = save.ItemDefinitionsGET
                    o *= u
                        * RoyalG(
                            "StatueEXPmulti",
                            g[str(save.InventoryOrder[r])].ID, 0
                        )
                    save.DummyNumber2 = o
                temp = save.StatueG
                o = save.ItemDefinitionsGET
                u = str(save.InventoryOrder[r])
                if temp[floor(o[u].ID)] >= 1:
                    temp = save.PlayerDATABASE
                    temp = keys(temp)
                    o = len(temp)
                    u = 0
                    while u < o:
                        g = temp[u++]
                        g = save.PlayerDATABASE[str(g)].StatueLevels
                        d = save.ItemDefinitionsGET
                        g = g[floor(d[str(save.InventoryOrder[r])].ID)]
                        d = save.StatueLevels
                        b = save.ItemDefinitionsGET
                        g[0] = d[floor(b[str(save.InventoryOrder[r])].ID)][0]
                temp = save.StatueLevels
                o = save.ItemDefinitionsGET
                temp = temp[floor(o[str(save.InventoryOrder[r])].ID)]
                o = save.StatueLevels
                u = save.ItemDefinitionsGET
                g = str(save.InventoryOrder[r])
                temp[1] = o[floor(u[g].ID)][1] + save.DummyNumber2
                temp = save.StatueG
                o = save.ItemDefinitionsGET
                u = str(save.InventoryOrder[r])
                if temp[floor(o[u].ID)] >= 1:
                    temp = save.PlayerDATABASE
                    temp = keys(temp)
                    o = len(temp)
                    u = 0
                    while u < o:
                        g = temp[u++]
                        g = save.PlayerDATABASE[str(g)].StatueLevels
                        d = save.ItemDefinitionsGET
                        g = g[floor(d[str(save.InventoryOrder[r])].ID)]
                        d = save.StatueLevels
                        b = save.ItemDefinitionsGET
                        g[1] = d[floor(b[str(save.InventoryOrder[r])].ID)][1]
                save.InventoryOrder[r] = "Blank"
                save.ItemQuantity[r] = 0
                save.ItemMap[r] = new StringMap()
                save.DummyList = save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO
                temp = save.DummyList
                o = save.ItemDefinitionsGET
                temp[1] = o[str(save.InventoryOrder[r])].ID
                save.DummyList[2] = -1
                save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO = save.DummyList
                if this._GenINFO[124] == 0:
                    PlaySound("aStatueUpg")
                    this._GenINFO[124] = 1
        for r in range(len(save.ChestOrder)): # walks save.ChestQuantity[0..len(save.ChestOrder) - 1], save.ChestMap[0..len(save.ChestOrder) - 1]
            temp = save.ItemDefinitionsGET
            o = str(save.ChestOrder[r])
            if "dStatue" == str(temp[o].typeGen).substring(0, 7):
                if save.Tasks[5][0] == 22:
                    TaskProgress(0, 8, "total", 1)
                temp = save.ItemDefinitionsGET
                o = str(save.ChestOrder[r])
                if "dStatueStone" == temp[o].typeGen:
                    temp = Engine.engine
                    save.DummyNumber2 = save.ChestQuantity[r]
                    if randomFloat() < cache.DNSM.AlchVials.StatueDouble / 100:
                        temp = Engine.engine
                        save.DummyNumber2 = 2 * save.DummyNumber2
                    temp = Engine.engine
                    o = save.DummyNumber2
                    u = 1 + max(
                        0, 0.1
                        * ArbitraryCode("StatueOnyxOwned") + 0.15
                        * ArbitraryCode("StatueZenithOwned")
                    )
                    g = save.ItemDefinitionsGET
                    o *= u
                        * RoyalG(
                            "StatueEXPmulti",
                            g[str(save.ChestOrder[r])].ID, 0
                        )
                    save.DummyNumber2 = o
                temp = save.StatueG
                o = save.ItemDefinitionsGET
                u = str(save.ChestOrder[r])
                if temp[floor(o[u].ID)] >= 1:
                    temp = save.PlayerDATABASE
                    temp = keys(temp)
                    o = len(temp)
                    u = 0
                    while u < o:
                        g = temp[u++]
                        g = save.PlayerDATABASE[str(g)].StatueLevels
                        d = save.ItemDefinitionsGET
                        g = g[floor(d[str(save.ChestOrder[r])].ID)]
                        d = save.StatueLevels
                        b = save.ItemDefinitionsGET
                        g[0] = d[floor(b[str(save.ChestOrder[r])].ID)][0]
                temp = save.StatueLevels
                o = save.ItemDefinitionsGET
                temp = temp[floor(o[str(save.ChestOrder[r])].ID)]
                o = save.StatueLevels
                u = save.ItemDefinitionsGET
                g = str(save.ChestOrder[r])
                temp[1] = o[floor(u[g].ID)][1] + save.DummyNumber2
                temp = save.StatueG
                o = save.ItemDefinitionsGET
                u = str(save.ChestOrder[r])
                if temp[floor(o[u].ID)] >= 1:
                    temp = save.PlayerDATABASE
                    temp = keys(temp)
                    o = len(temp)
                    u = 0
                    while u < o:
                        g = temp[u++]
                        g = save.PlayerDATABASE[str(g)].StatueLevels
                        d = save.ItemDefinitionsGET
                        g = g[floor(d[str(save.ChestOrder[r])].ID)]
                        d = save.StatueLevels
                        b = save.ItemDefinitionsGET
                        g[1] = d[floor(b[str(save.ChestOrder[r])].ID)][1]
                save.ChestOrder[r] = "Blank"
                save.ChestQuantity[r] = 0
                save.ChestMap[r] = new StringMap()
                temp = Engine.engine
                save.DummyList = save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO
                save.DummyList[2] = -1
                save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO = save.DummyList
                if this._GenINFO[124] == 0:
                    PlaySound("aStatueUpg")
                    this._GenINFO[124] = 1
```

**Uses:** `ArbitraryCode`, `IsXYmouseWithinBounds`, `Ninja`, `PlaySound`, `ResearchStuff`, `RoyalG`, `TaskProgress`, `WorshipStuff`, `_customEvent_RiftStuff`, `changemonsterDEF`, `doOnUpdate`, `get_x`, `get_y`, `shout`, `substring`, `tween`  
**Reads:** `BlockMovement`, `ChestMap`, `ChestOrder`, `ChestQuantity`, `CurrentMap`, `CustomLists`, `DNSM`, `DummyList`, `DummyNumber2`, `InventoryOrder`, `ItemDefinitionsGET`, `ItemMap`, `ItemQuantity`, `Lab`, `LockedSlots`, `Lv0`, `MenuType2`, `Ninja`, `OptionsListAccount`, `PixelHelperActor`, `PlayerDATABASE`, `PlayerStuff`, `Spelunk`, `StatueG`, `StatueLevels`, `Tasks`, `TotemInfo`, `TowerInfo`, `dummyDamageDealt`, `dummyDisplayPopup`  

### _event_killDNQT

**Inputs:** `graphics`, `i`, `s`

**Tables:** `DeathNoteMobs[*]`, `DeathNoteMobs[*][*]`, `MapAFKtarget`, `MapDetails[*][0][0]`, `NinjaInfo[30]`, `NinjaInfo[30][*]`, `SaltLicks[*][0]`, `SaltLicks[*][1]`, `SaltLicks[*][2]`, `SaltLicks[*][3]`, `SaltLicks[*][4]`, `SaltLicks[*][5]`

```python
if this.wrapper.enabled:
    if save.NONdummies[46] == 1:
        graphics.setFont(getFont(544))
        graphics.drawString("5", 393, 4)
        if this._GenINFO[64] == 1 and this._GenINFO[70] == 1:
            graphics.drawString("6", 336, 66)
            graphics.setFont(getFont(319))
            for temp in range(round(3 - save.Dream[4])):
                graphics.setFont(getFont(544))
                graphics.drawString("7", round(342
                  + 112 * (2 - temp)), round(107
                  + 60 * floor((2 - temp) / 3 + 1)))
            graphics.setFont(getFont(319))
            for temp in range(round(3 + save.Dream[4])): # walks save.OptionsListAccount[106..105 + round(3 + save.Dream[4])]
                if save.OptionsListAccount[112] >= pow(2 * temp, min(temp, 2))
                    or temp == 0:
                    this._DummyText = "LV.@"
                      + save.OptionsListAccount[round(temp + 106)]
                    graphics.drawString(
                        this._DummyText,
                        round(392 - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2 + 112
                          * (temp - 3 * floor(temp / 3))), round(146
                          + 60 * floor(temp / 3))
                    )
                else:
                    graphics.setFont(getFont(544))
                    graphics.drawString("7", round(342
                      + 112 * (temp - 3 * floor(temp / 3))), round(107
                      + 60 * floor(temp / 3)))
                    graphics.setFont(getFont(319))
                    graphics.drawString(
                        "COMPLETE_"
                        + round(pow(2 * temp, min(temp, 2))
                          - save.OptionsListAccount[112])
                          + "temp", round(346 + 112
                          * (temp - 3 * floor(temp / 3))), round(116
                          + 60 * floor(temp / 3))
                    )
                    graphics.drawString("MORE_RUNS_", round(353
                      + 112 * (temp - 3 * floor(temp / 3))), round(129
                      + 60 * floor(temp / 3)))
                    graphics.drawString("TO_UNLOCK_", round(353
                      + 112 * (temp - 3 * floor(temp / 3))), round(142
                      + 60 * floor(temp / 3)))
        graphics.setFont(getFont(336))
        if round(this._GenINFO[63]) != save.NONdummies[47]:
            o = this.attributeTweens._KillroyKills
            if null == o:
                (o = new TweenFloat()).doOnUpdate():
                    this._KillroyKills = o.value
                this.attributeTweens._KillroyKills = o
            o.tween(
                this._KillroyKills,
                save.NONdummies[47], Easing.expoOut, 700
            )
            this._GenINFO[63] = save.NONdummies[47]
            this._dummynumber5 = Dreamstuff(
                "CloudProgressTOTAL,1",
                save.NONdummies[47]
            )
            this._dummynumber5 = Dreamstuff(
                "CloudProgressTOTAL,24",
                save.NONdummies[47]
            )
        if save.CharacterClass > 30:
            if this._KillroyKills > save.OptionsListAccount[206]:
                save.OptionsListAccount[206] = this._KillroyKills
        elif save.CharacterClass > 18:
            if this._KillroyKills > save.OptionsListAccount[205]:
                save.OptionsListAccount[205] = this._KillroyKills
        elif save.CharacterClass > 6
            and this._KillroyKills > save.OptionsListAccount[204]:
            save.OptionsListAccount[204] = this._KillroyKills
        this._DummyText = round(this._KillroyKills) + "@kills"
        graphics.drawString(
            this._DummyText,
            round(497 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 10
        )
        temp = 36
        s = 45
        i = 54
        i = i << 16 | s << 8 | temp
        graphics.fillColor = if i < 0 then i + 16777216 else i
        graphics.fillRect(597, 35, -191
          * min(1, 1 - this._GenINFO[65] / max(1, this._GenINFO[66])), 5)
    if save.MenuType2 == 33 and this._UIinventoryOn9[46] == 1:
        i = 0
        while i < 5:
            temp = i
            i += 1
            if temp + 5 * this._GenINFO[42] < save.TowerInfo[3]:
                SaltLick_entry = save.SaltLick[floor(temp + 5 * this._GenINFO[42])]
                this._DRI = temp
                u = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED
                this._dummynumber2 = u[str(CustomLists.SaltLicks[floor(temp
                  + 5 * this._GenINFO[42])][0])]
                this._dummynumber3 = floor(
                    CustomLists.SaltLicks[floor(temp + 5 * this._GenINFO[42])][2]
                    * pow(CustomLists.SaltLicks[floor(temp
                      + 5 * this._GenINFO[42])][5], SaltLick_entry)
                )
                graphics.setFont(getFont(474))
                if this._dummynumber2 >= this._dummynumber3:
                    this._DummyText = "\\"
                    graphics.drawString(this._DummyText, 558, 82 + 77 * temp)
                    graphics.setFont(getFont(33))
                else:
                    this._DummyText = "("
                    graphics.drawString(this._DummyText, 558, 82 + 77 * temp)
                    graphics.setFont(getFont(74))
                if SaltLick_entry == CustomLists.SaltLicks[floor(temp + 5 * this._GenINFO[42])][4]:
                    graphics.setFont(getFont(251))
                    graphics.drawString("MAXED_OUT", 594, 124 + 77 * temp)
                    graphics.setFont(getFont(474))
                    this._DummyText = "-"
                    graphics.drawString(this._DummyText, 568, 82 + 77 * temp)
                    graphics.setFont(getFont(74))
                else:
                    graphics.drawString(NotateNumber(this._dummynumber2, "Big")
                      + "]" + NotateNumber(this._dummynumber3, "Big"), 594, 124
                      + 77 * temp)
                graphics.setFont(getFont(472))
                this._Fonty = getFont(472)
                this._DummyList = []
                this._DummyList.push(260)
                this._DummyList.push(1)
                this._DummyList.push("")
                this._DummyList.push(this._Fonty)
                this._dummynumber = SaltLick_entry
                this._dummynumber2 = CustomLists.SaltLicks[floor(temp
                  + 5 * this._GenINFO[42])][4]
                this._DummyText = StringTools.replace(
                    StringTools.replace(
                        str(CustomLists.SaltLicks[floor(temp
                          + 5 * this._GenINFO[42])][1]), "{",
                        str(floor(this._dummynumber
                          * CustomLists.SaltLicks[floor(temp
                          + 5 * this._GenINFO[42])][3]
                          * 10) / 10)
                    ), "}", "Lv." + this._dummynumber + "/" + this._dummynumber2
                )
                this._DummyList = linesofText(this._DummyText, this._DummyList)
                for u in range(len(this._DummyList)):
                    graphics.drawString(str(this._DummyList[u]), 298, round(81
                      + 16 * u + 4 * floor((u + 97) / 100)
                      + 77 * this._DRI))
                if this._dummynumber == this._dummynumber2:
                    graphics.setFont(getFont(324))
                    graphics.drawString("MAX_LEVEL", 298, round(133 + 77 * this._DRI))
                else:
                    graphics.drawString("Lv."
                      + this._dummynumber + "/"
                      + this._dummynumber2, 298, round(133 + 77 * this._DRI))
        save.DummyText = "Page_" + round(this._GenINFO[42] + 1)
        graphics.setFont(getFont(472))
        graphics.drawString(
            save.DummyText,
            round(
                328
                - graphics.font.getTextWidth(save.DummyText) / Engine.SCALE / 2
            ), 45
        )
        graphics.setFont(getFont(360))
        if this._GenINFO[42] > 0:
            save.DummyText = "<"
        else:
            save.DummyText = "{"
        graphics.drawString(
            save.DummyText, 281, 43
        )
        if this._GenINFO[42] < floor(save.TowerInfo[3] / 5):
            save.DummyText = ">"
        else:
            save.DummyText = "}"
        graphics.drawString(
            save.DummyText, 358, 43
        )
    elif save.MenuType2 == 34 and this._UIinventoryOn9[48] == 1:
        this._dummynumber5 = 0
        graphics.setFont(getFont(486))
        if this._GenINFO[43] == 0:
            this._DummyText2 = "_____&"
            if Ninja("EmporiumBonus", 7, 0) == 1:
                this._DummyText2 = "(&"
        else:
            this._DummyText2 = if this._GenINFO[43] == 1 then "(^" else if this._GenINFO[43] == 2 then "(#" else if this._GenINFO[43] == 3 then "(\\" else if this._GenINFO[43] == 4 then "(|" else if this._GenINFO[43] == -1 then "_____[" else if this._GenINFO[43] == 5 then "(`" else "(毎"
        if this._GenINFO[43] + 1 < save.PixelHelperActor[3].ActorEvents_201._GenINFO[58]:
            this._DummyText2 += ")"
        else:
            this._DummyText2 += "_____"
        graphics.drawString(
            this._DummyText2,
            round(490 - graphics.font.getTextWidth(this._DummyText2)
              / Engine.SCALE / 2), 406
        )
        for index in range(len(CustomLists.DeathNoteMobs[floor(max(0, this._GenINFO[43]))])):
            graphics.setFont(getFont(486))
            if index < floor(len(CustomLists.NinjaInfo[30 = OverkillQTY]))
                or this._GenINFO[43] != -1:
                if len(CustomLists.DeathNoteMobs[floor(max(0, this._GenINFO[43]))]) > 15:
                    if Trigg("sin", 0, 0.6) > 0:
                        this._DRI2 = 1
                    else:
                        this._DRI2 = 0
                    graphics.alpha = min(100, 400 * abs(Trigg("sin", 0, 0.6))) / 100
                else:
                    this._DRI2 = 0
                    graphics.alpha = 1
                if this._GenINFO[43] == -1:
                    graphics.drawString("}", 707, 122)
                this._DummyText2 = if index % 2 == 1 then '"' else "~"
                if index - 15 * this._DRI2 >= 0 and index - 15 * this._DRI2 < 15:
                    graphics.drawString(this._DummyText2, 371, 86
                      + 17 * (index - 15 * this._DRI2))
                if this._GenINFO[43] == -1:
                    u = save.MonsterDefinitionsGET
                    this._DummyText = str(u[str(CustomLists.NinjaInfo[30 = OverkillQTY][index])].Name)
                    u = Engine.engine
                    save.DummyNumber4 = save.Ninja[105][index]
                else:
                    u = save.MonsterDefinitionsGET
                    this._DummyText = str(u[str(CustomLists.DeathNoteMobs[floor(this._GenINFO[43])][index])].Name)
                    u = Engine.engine
                    g = CustomLists.MapAFKtarget.indexOf(CustomLists.DeathNoteMobs[floor(this._GenINFO[43])][index])
                    save.DummyNumber3 = g
                    save.DummyNumber4 = 0
                    if save.DummyNumber3 >= 0:
                        save.DummyNumber4 = CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                          - save.KillsLeft2Advance[floor(save.DummyNumber3)][0]
                        u = save.PlayerDATABASE
                        u = keys(u)
                        g = len(u)
                        l = 0
                        while l < g:
                            d = u[l++]
                            if save.UserInfo[0] != d:
                                save.DummyNumber4 += (
                                    CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                                    - save.PlayerDATABASE[str(d)].KillsLeft2Advance[floor(save.DummyNumber3)][0]
                                )
                this._dummynumber = save.DummyNumber4
                this._dummynumber = if this._GenINFO[43] == -1
                    then WorkbenchStuff("DeathNoteRank", this._dummynumber, 7842)
                    else WorkbenchStuff("DeathNoteRank", this._dummynumber, 0)
                this._dummynumber5 += this._dummynumber
                if index - 15 * this._DRI2 >= 0 and index - 15 * this._DRI2 < 15:
                    if this._dummynumber < 1:
                        this._DummyText2 = "index"
                    else:
                        this._DummyText2 = str((this._dummynumber
                          - 1 - floor(this._dummynumber / 7)
                          - 2 * floor(this._dummynumber / 10)))
                        if this._dummynumber == 20:
                            this._DummyText2 = "7"
                    graphics.setFont(getFont(474))
                    graphics.drawString(this._DummyText2, 358, 83
                      + 17 * (index - 15 * this._DRI2))
                    this._dummynumber = save.DummyNumber4
                    graphics.setFont(getFont(486))
                    if this._dummynumber == 0:
                        graphics.drawString("???:index", 382, 89
                          + 17 * (index - 15 * this._DRI2))
                        this._DummyText2 = CommaNotation(this._dummynumber) + "_Kills"
                    else:
                        if Language() >= 2:
                            graphics.setFont(LANGUAGEfont())
                            graphics.drawString(this._DummyText
                              + ":index", 382, 86 + 17
                              * (index - 15 * this._DRI2))
                        else:
                            graphics.drawString(this._DummyText
                              + ":index", 382, 89 + 17
                              * (index - 15 * this._DRI2))
                        graphics.setFont(getFont(486))
                        if Language() >= 2:
                            this._DummyText2 = "index$"
                        else:
                            this._DummyText2 = "_Kills"
                        this._DummyText2 = if this._dummynumber < 2000000000
                            then str(CommaNotation(this._dummynumber))
                              + this._DummyText2 else if this._dummynumber < 2000000000000000
                            then CommaNotation(this._dummynumber / 1000000)
                              + "M" + this._DummyText2
                            else CommaNotation(this._dummynumber / 1000000000000)
                              + "T" + this._DummyText2
                    graphics.drawString(
                        this._DummyText2, 611
                        - graphics.font.getTextWidth(this._DummyText2)
                          / Engine.SCALE, 89 + 17
                          * (index - 15 * this._DRI2)
                    )
        graphics.alpha = 1
        graphics.setFont(getFont(472))
        this._DummyText2 = "+" + this._dummynumber5 + "%_Multikill_per_Damage_Tier"
        if this._dummynumber5 >= 129.9 and this._GenINFO[43] == 4:
            Reg_ach_add_status(308, 10)
        elif this._dummynumber5 >= 139.9 and this._GenINFO[43] == 5:
            Reg_ach_add_status(384, 10)
        graphics.drawString(
            this._DummyText2,
            round(490 - graphics.font.getTextWidth(this._DummyText2)
              / Engine.SCALE / 2), 361
        )
        graphics.setFont(getFont(109))
        graphics.alpha = 0.5
        this._DummyText2 = if this._GenINFO[43] == -1 then "Affects_All_Mobs" else "Affects_World_"
          + round(this._GenINFO[43] + 1)
          + "_Mobs_only"
        graphics.drawString(
            this._DummyText2,
            round(490 - graphics.font.getTextWidth(this._DummyText2)
              / Engine.SCALE / 2), 382
        )
        graphics.alpha = 1
    if not (save.MenuType2 != 5
        or save.MenuType2TabSelected != 2
        or isMouseDown()
        and IsXYmouseWithinBounds(558, 603, 237, 275) == 1):
        if this._GenINFO[82] == 1:
            graphics.setFont(getFont(74))
            graphics.drawString("$_TAP_OBOLS_TO_TRASH", 338, 436)
            this._DummyText2 = "'"
        else:
            this._DummyText2 = "?"
        graphics.setFont(getFont(544))
        graphics.drawString(this._DummyText2, 524, 431)
```

**Uses:** `CommaNotation`, `Dreamstuff`, `IsXYmouseWithinBounds`, `LANGUAGEfont`, `Language`, `Ninja`, `NotateNumber`, `Reg_ach_add_status`, `Trigg`, `WorkbenchStuff`, `doOnUpdate`, `drawString`, `fillRect`, `getTextWidth`, `indexOf`, `linesofText`, `push`, `setFont`, `tween`  
**Reads:** `CharacterClass`, `CustomLists`, `Dream`, `DummyNumber3`, `DummyNumber4`, `DummyText`, `KillsLeft2Advance`, `MenuType2`, `MenuType2TabSelected`, `MonsterDefinitionsGET`, `NONdummies`, `Ninja`, `OptionsListAccount`, `PixelHelperActor`, `PlayerDATABASE`, `SaltLick`, `TowerInfo`, `UserInfo`  

### _event_killroy

**Tables:** `ClassNames[*]`, `MapAFKtarget[*]`, `RANDOlist[16]`, `RANDOlist[66]`, `RandostuffLANG[*][2]`, `SaltLicks[*][0]`, `SaltLicks[*][2]`, `SaltLicks[*][4]`, `SaltLicks[*][5]`, `TalentOrder[*]`

```python
if this.wrapper.enabled:
    if this._GenINFO[64] == 1
        and this._GenINFO[67] == 0
        and IsXYmouseWithinBounds(350, 669, 110, 220) == 1:
        this._dummynumber = round(
            floor((getMouseX() - 350) / 112) + 3
            * floor((getMouseY() - 110) / 60)
        )
        if this._GenINFO[68] == 1
            and not isTransitioning()
            and (save.OptionsListAccount[112] >= pow(2 * this._dummynumber, min(this._dummynumber, 2)) or this._dummynumber == 0)
            and this._dummynumber < round(3 + save.Dream[4])
            and this._dummynumber >= 0:
            e = this._KillroyKills
            t = save.KRbest
            if e > t[str(CustomLists.MapAFKtarget[floor(save.CurrentMap)])]:
                t = save.KRbest
                t[str(CustomLists.MapAFKtarget[floor(save.CurrentMap)])] = this._KillroyKills
            save.OptionsListAccount[round(this._dummynumber + 106)] += 1
            save.OptionsListAccount[112] += 1
            this._GenINFO[67] = 1
            e = GameModel.get().scenes[29].getID()
            s = 0
            r = 0
            temp = 0
            if null == temp:
                temp = 0
            if null == r:
                r = 0
            if null == s:
                s = 0
            o = createFadeOut(1.9, s << 16 | r << 8 | temp)
            temp = 0
            r = 0
            s = 0
            if null == r:
                r = 0
            if null == s:
                s = 0
            switchScene(
                e, o,
                createFadeIn(0.7, s << 16 | r << 8 | temp)
            )
            save.PopupType = 5
            save.DummyNumber = 1
            createRecycledActor(
                getActorType(40),
                getMouseX() - 40,
                getMouseY() - 50, 0
            )
    if save.MenuType == 1 and save.MenuType2 != 5:
        if IsXYmouseWithinBounds(621, 670, 427, 473) == 1:
            this._GenINFO[47] = -1
            this._GenINFO[46] = if this._GenINFO[46] == 0 then 1 else 0
        elif IsXYmouseWithinBounds(643, 928, 138, 423) == 1 and this._GenINFO[46] == 1:
            this._dummynumber = round(
                16 * save.InventorySelected
                + floor((getMouseX() - 641) / 74)
                + 4 * floor((getMouseY() - 146) / 74)
            )
            if save.LockedSlots[floor(this._dummynumber)] == 0:
                if this._dummynumber < save.InventorySlotsOwned:
                    save.LockedSlots[floor(this._dummynumber)] = 1
            else:
                save.LockedSlots[floor(this._dummynumber)] = 0
            this._GenINFO[47] = -1
    if save.MenuType == 0 and save.MenuType2 == 30 and this._UIinventoryOn9[37] == 1:
        if IsXYmouseWithinBounds(45, 216, 133, 168) == 1:
            this._GenINFO[28] = if this._GenINFO[28] == 1 then 0 else 1
        elif IsXYmouseWithinBounds(45, 216, 178, 204) == 1:
            this._dummynumber = this._GenINFO[27]
            if getMouseX() < 131:
                if this._GenINFO[27] > 0:
                    this._GenINFO[27] = round(max(this._GenINFO[27] - 1, 0))
            elif round(this._GenINFO[27] + 1) < ceil(len(save.GetPlayersUsernames) / 6)
                and round(this._GenINFO[27] + 1) < ceil(save.TowerInfo[0] / 6):
                this._GenINFO[27] = round(this._GenINFO[27] + 1)
            if this._GenINFO[27] != this._dummynumber:
                this._TRIGGEREDtext = "b"
                this._customEvent_anotherThing()
                save.dummyActor = []
                e = save.dummyActor
                t = save.OtherPlayers
                e.push(t[str(save.UserInfo[0])].ActorEvents_20._HelmetActor)
                s = []
                o = Engine.engine
                save.DummyList = s
                save.DummyList.push(save.dummyActor[0].getAnimation())
                save.DummyList.push(save.dummyActor[0].getCurrentFrame())
                save.dummyActor[0].setAnimation("1")
                for index in range(len(save.GetPlayersUsernames)):
                    t = save.PlayerDATABASE
                    if "Blank" != t[str(save.GetPlayersUsernames[index])].EquipmentOrder[0][8]:
                        o = save.PlayerDATABASE
                        e = str(save.GetPlayersUsernames[index])
                        e = "EquipmentHats38" != o[e].EquipmentOrder[0][8]
                    else:
                        e = false
                    if e:
                        o = Engine.engine
                        e = save.PlayerDATABASE
                        save.DummyText = str(e[str(save.GetPlayersUsernames[index])].EquipmentOrder[0][8])
                    else:
                        o = Engine.engine
                        e = save.PlayerDATABASE
                        save.DummyText = str(e[str(save.GetPlayersUsernames[index])].EquipmentOrder[0][0])
                    if "Blank" != save.DummyText:
                        o = save.dummyActor[0]
                        e = save.ItemDefinitionsGET
                        o.setCurrentFrame(floor(e[save.DummyText].ID + 2))
                    else:
                        save.dummyActor[0].setCurrentFrame(0)
                    this._UIinventory9[27][index] = new BitmapWrapper(new Bitmap(getImageForActor(save.dummyActor[0])))
                    this._UIinventory9[27][index].set_scaleY(2)
                    this._UIinventory9[27][index].set_scaleX(2)
                this.actor.setAnimation(str(save.DummyList[0]))
                this.actor.setCurrentFrame(floor(save.DummyList[1]))
                this._TRIGGEREDtext = "c"
                this._customEvent_anotherThing()
        elif IsXYmouseWithinBounds(313, 526, 35, 456) == 1
            or IsXYmouseWithinBounds(727, 940, 35, 456) == 1:
            r = 0
            while r < 6:
                temp = r++
                if IsXYmouseWithinBounds(313, 526, 35 + 76 * temp, 78 + 76 * temp) == 1:
                    this._dummynumber = temp
                    this._dummynumber2 = round(floor((getMouseX() - 313) / 43)
                      + 5 * temp)
                    this._dummynumber2 = round(2
                      * (this._dummynumber2 + 2 * floor(this._dummynumber2 / 5))
                      + 84 * this._GenINFO[27]
                      + 5)
                    if this._GenINFO[28] == 1:
                        save.Printer[floor(this._dummynumber2)] = "Blank"
                        save.Printer[floor(this._dummynumber2 + 1)] = 0
                        this._TRIGGEREDtext = "bc"
                        this._customEvent_anotherThing()
                    else:
                        for index2 in range(2):
                            this._dummynumber3 = index2 + 2 * this._dummynumber
                            this._dummynumber4 = 2
                              * (this._dummynumber3 + 5 * floor(this._dummynumber3 / 2))
                              + 84 * this._GenINFO[27]
                              + 15
                            if save.Printer[floor(this._dummynumber4)] == save.Printer[floor(this._dummynumber2)]
                                and WorkbenchStuff("PrinterBigSlots", this._dummynumber + 6 * this._GenINFO[27], 0) == 1:
                                save.Printer[floor(this._dummynumber4)] = "Blank"
                                save.Printer[floor(this._dummynumber4 + 1)] = 0
                                break
                            if index2 == 1:
                                for index3 in range(floor(WorkbenchStuff("PrinterBigSlots", this._dummynumber + 6 * this._GenINFO[27], 0))):
                                    this._dummynumber3 = index3 + 2 * this._dummynumber
                                    this._dummynumber4 = 2
                                      * (this._dummynumber3
                                      + 5 * floor(this._dummynumber3 / 2))
                                      + 84 * this._GenINFO[27]
                                      + 15
                                    if "Blank" == save.Printer[floor(this._dummynumber4)]:
                                        save.OptionsListAccount[407] = 1
                                        save.Printer[floor(this._dummynumber4)] = save.Printer[floor(this._dummynumber2)]
                                        save.Printer[floor(this._dummynumber4
                                          + 1)] = save.Printer[floor(this._dummynumber2
                                          + 1)]
                                        break
                    this._TRIGGEREDtext = "bc"
                    this._customEvent_anotherThing()
                    break
            r = 0
            while r < 6:
                temp = r++
                if IsXYmouseWithinBounds(727, 940, 35 + 76 * temp, 78 + 76 * temp) == 1:
                    this._dummynumber = temp
                    this._dummynumber2 = round(floor((getMouseX() - 727) / 43)
                      + 5 * temp)
                    this._dummynumber6 = this._dummynumber2 + 30 * this._GenINFO[27]
                    this._dummynumber2 = round(2
                      * (this._dummynumber2 + 2 * floor(this._dummynumber2 / 5))
                      + 84 * this._GenINFO[27]
                      + 5)
                    if this._GenINFO[28] == 1:
                        save.PrinterXtra[floor(2 * this._dummynumber6)] = "Blank"
                        save.PrinterXtra[floor(2 * this._dummynumber6 + 1)] = 0
                        this._TRIGGEREDtext = "bc"
                        this._customEvent_anotherThing()
                    else:
                        for index4 in range(2):
                            this._dummynumber3 = index4 + 2 * this._dummynumber
                            this._dummynumber4 = 2
                              * (this._dummynumber3 + 5 * floor(this._dummynumber3 / 2))
                              + 84 * this._GenINFO[27]
                              + 15
                            if save.Printer[floor(this._dummynumber4)] == save.PrinterXtra[floor(2 * this._dummynumber6)]
                                and WorkbenchStuff("PrinterBigSlots", this._dummynumber + 6 * this._GenINFO[27], 0) == 1:
                                save.Printer[floor(this._dummynumber4)] = "Blank"
                                save.Printer[floor(this._dummynumber4 + 1)] = 0
                                break
                            if index4 == 1:
                                for index5 in range(floor(WorkbenchStuff("PrinterBigSlots", this._dummynumber + 6 * this._GenINFO[27], 0))):
                                    this._dummynumber3 = index5 + 2 * this._dummynumber
                                    this._dummynumber4 = 2
                                      * (this._dummynumber3
                                      + 5 * floor(this._dummynumber3 / 2))
                                      + 84 * this._GenINFO[27]
                                      + 15
                                    if "Blank" == save.Printer[floor(this._dummynumber4)]:
                                        save.Printer[floor(this._dummynumber4)] = save.PrinterXtra[floor(2
                                          * this._dummynumber6)]
                                        save.Printer[floor(this._dummynumber4
                                          + 1)] = save.PrinterXtra[floor(2
                                          * this._dummynumber6
                                          + 1)]
                                        break
                    this._TRIGGEREDtext = "bc"
                    this._customEvent_anotherThing()
                    break
        elif IsXYmouseWithinBounds(545, 704, 12, 463) == 1:
            this._dummynumber = round(
                floor((getMouseX() - 545) / 81) + 2
                * floor((getMouseY() - 12) / 76)
            )
            this._dummynumber4 = 2 * (this._dummynumber
              + 5 * floor(this._dummynumber / 2))
              + 84 * this._GenINFO[27] + 15
            if "Blank" != save.Printer[floor(this._dummynumber4)]:
                save.Printer[floor(this._dummynumber4)] = "Blank"
                save.Printer[floor(this._dummynumber4 + 1)] = 0
                this._TRIGGEREDtext = "bc"
                this._customEvent_anotherThing()
    elif save.MenuType == 0 and save.MenuType2 == 31 and this._UIinventoryOn9[41] == 1:
        if IsXYmouseWithinBounds(24, 145, 0, 25) == 1 and save.TowerInfo[7] > 4:
            if save.Lab[16][3] == 0:
                save.Lab[16][3] = 1
            else:
                save.Lab[16][3] = 0
        if IsXYmouseWithinBounds(78, 369, 59, 155) == 1:
            for index6 in range(4):
                this._DummyText = "index6"
                if index6 == 0:
                    this._dummynumber = 131
                    this._dummynumber2 = 75
                    if this._GenINFO[32] > 0:
                        this._DummyText = "<"
                elif index6 == 1:
                    this._dummynumber = 299
                    this._dummynumber2 = 75
                    if this._GenINFO[32] < this._GenINFO[37] - 1:
                        this._DummyText = ">"
                elif index6 == 2:
                    this._dummynumber = 103
                    this._dummynumber2 = 123
                    if this._GenINFO[33] > 0:
                        this._DummyText = "<"
                else:
                    this._dummynumber = 331
                    this._dummynumber2 = 123
                    if this._GenINFO[32] < 3:
                        if this._GenINFO[33] < this._GenINFO[35]:
                            this._DummyText = ">"
                    elif this._GenINFO[33] < this._GenINFO[36]:
                        this._DummyText = ">"
                if "index6" != this._DummyText
                    and IsXYmouseWithinBounds(this._dummynumber - 10, this._dummynumber + 26, this._dummynumber2 - 4, this._dummynumber2 + 21) == 1:
                    if index6 == 0:
                        this._GenINFO[33] = 0
                        this._GenINFO[32] = round(this._GenINFO[32] - 1)
                    elif index6 == 1:
                        this._GenINFO[33] = 0
                        this._GenINFO[32] = round(this._GenINFO[32] + 1)
                    elif index6 == 2:
                        this._GenINFO[33] = round(this._GenINFO[33] - 1)
                        if this._GenINFO[32] < 3:
                            s = 0
                            while s < 50
                                and (s++, this._dummynumber5 = 6 + 12 * this._GenINFO[32] + this._GenINFO[33], this._dummynumber5 not in ReturnClasses(save.CharacterClass) or CustomLists.ClassNames[floor(this._dummynumber5)] in CustomLists.RANDOlist[66]):
                                this._GenINFO[33] = round(this._GenINFO[33] - 1)
                    else:
                        this._GenINFO[33] = round(this._GenINFO[33] + 1)
                        if this._GenINFO[32] < 3:
                            for index7 in range(8):
                                this._dummynumber5 = 6
                                  + 12 * this._GenINFO[32]
                                  + this._GenINFO[33]
                                if not (this._dummynumber5 not in ReturnClasses(save.CharacterClass)
                                    or CustomLists.ClassNames[floor(this._dummynumber5)] in CustomLists.RANDOlist[66]):
                                    break
                                this._GenINFO[33] = round(this._GenINFO[33] + 1)
                                if index7 == 7:
                                    this._GenINFO[33] = 0
                    this._GenINFO[34] = 0
                    break
        elif IsXYmouseWithinBounds(51, 154, 212, 248) == 1:
            if getMouseX() < 104:
                if this._GenINFO[34] > 0:
                    this._GenINFO[34] = round(this._GenINFO[34] - 1)
            elif this._GenINFO[34] < 14:
                this._GenINFO[34] = round(this._GenINFO[34] + 1)
            if this._GenINFO[32] < 3:
                this._dummynumber5 = 6 + 12 * this._GenINFO[32] + this._GenINFO[33]
            else:
                this._dummynumber5 = 1 + this._GenINFO[33]
            save.DummyText = "etcPixelDropLol"
            save.dummyDamageDealt = 0
            if Language() >= 0 and Language() < 2:
                s = CustomLists.RandostuffLANG[floor(Language())][2]
                  + str(max(100, save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(15 * round(this._dummynumber5 - 1) + this._GenINFO[34])])]))
            else:
                s = "your_max_lv;temp" + max(
                    100,
                    save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(15
                      * round(this._dummynumber5 - 1)
                      + this._GenINFO[34])])]
                )
            save.dummyDisplayPopup = s
            save.dummyDisplayEXPTYPE = "Null"
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
            save.dummyDisplayEXPTYPE = "Null"
        elif IsXYmouseWithinBounds(170, 278, 208, 249) == 1
            and save.OptionsListAccount[55] > 19 * min(1, max(0, save.Lab[16][3])):
            if this._GenINFO[32] < 3:
                this._dummynumber5 = 6 + 12 * this._GenINFO[32] + this._GenINFO[33]
            else:
                this._dummynumber5 = 1 + this._GenINFO[33]
            this._dummynumber5 = 15 * round(this._dummynumber5 - 1) + this._GenINFO[34]
            if str(CustomLists.TalentOrder[floor(this._dummynumber5)]) not in CustomLists.RANDOlist[16]:
                if CustomLists.TalentOrder[floor(this._dummynumber5)] == 8
                    and save.Tasks[5][2] == 9:
                    TaskProgress(2, 8, "add", 1)
                this._dummynumber = save.TimeAway.BookLib
                    / max(WorkbenchStuff("BookReqTime", 0, 0), 1)
                save.OptionsListAccount[55] = round(save.OptionsListAccount[55]
                  - (1 + 19 * min(1, max(0, save.Lab[16][3]))))
                t = save.TimeAway
                s = WorkbenchStuff("BookReqTime", 0, 0) * this._dummynumber
                t.BookLib = s
                this._DummyText = if this._GenINFO[32] == 0 then "TalentBook3" else if this._GenINFO[32] == 1 then "TalentBook4" else if this._GenINFO[32] == 2 then "TalentBook5" else "TalentBook2"
                if save.Lab[16][3] == 1:
                    e = this._DummyText
                    o = str(len(str(this._dummynumber5)))
                      + this._dummynumber5 + WorkbenchStuff("maxBookLv", 0, 0)
                    s = randomInt(0, 3)
                else:
                    e = this._DummyText
                    o = str(len(str(this._dummynumber5)))
                      + this._dummynumber5 + randomInt(floor(WorkbenchStuff("minBookLv", 0, 0)), floor(WorkbenchStuff("maxBookLv", 0, 0)))
                    s = randomInt(0, 3)
                t = save.OtherPlayers
                DropSomething(
                    e, o, 1, s, 3, 2, 0,
                    t[str(save.UserInfo[0])].getXCenter() - 16, 2
                )
                Reg_ach_add_status(
                    145,
                    round(1 + 19 * min(1, max(0, save.Lab[16][3])))
                )
        if this._GenINFO[32] < 3:
            this._dummynumber5 = 6 + 12 * this._GenINFO[32] + this._GenINFO[33]
        else:
            this._dummynumber5 = 1 + this._GenINFO[33]
        this._dummynumber5 = CustomLists.TalentOrder[floor(15
          * round(this._dummynumber5 - 1)
          + this._GenINFO[34])]
        this._GenINFO[38] = this._dummynumber5
        if this._GenINFO[38] != this._GenINFO[39]:
            if this._UIinventoryOn9[43] == 1:
                removeImage(this._UIinventory9[43])
            this._UIinventory9[43] = addImgInst("UISkillIcon"
              + this._dummynumber5 + ".png")
            attachImageToActor(this._UIinventory9[43], this.actor, 78, 161, 1)
            this._GenINFO[39] = this._GenINFO[38]
        elif IsXYmouseWithinBounds(51, 154, 387, 423) == 1:
            if Labb("VIPmembership", "0", 0, 0) >= 1:
                if getMouseX() < 104:
                    if this._GenINFO[59] > 0:
                        this._GenINFO[59] = round(this._GenINFO[59] - 1)
                elif this._GenINFO[59] + 1 < Labb("VIPlibbooksowned", "0", 0, 0):
                    this._GenINFO[59] = round(this._GenINFO[59] + 1)
                if this._UIinventoryOn9[57] == 1:
                    removeImage(this._UIinventory9[57])
                this._UIinventory9[57] = addImgInst("UISkillIcon"
                  + round(641 + this._GenINFO[59])
                  + ".png")
                attachImageToActor(this._UIinventory9[57], this.actor, 78, 335, 1)
        elif IsXYmouseWithinBounds(170, 278, 383, 423) == 1
            and Labb("VIPmembership", "0", 0, 0) >= 1
            and save.OptionsListAccount[55] > 4:
            this._dummynumber5 = round(641 + this._GenINFO[59])
            if str(CustomLists.TalentOrder[floor(this._dummynumber5)]) not in CustomLists.RANDOlist[16]:
                this._dummynumber = save.TimeAway.BookLib
                    / max(WorkbenchStuff("BookReqTime", 0, 0), 1)
                save.OptionsListAccount[55] = round(save.OptionsListAccount[55] - 5)
                t = save.TimeAway
                t.BookLib = WorkbenchStuff("BookReqTime", 0, 0) * this._dummynumber
                e = "TalentBook1"
                this._DummyText = "TalentBook1"
                o = str(len(str(this._dummynumber5)))
                  + this._dummynumber5 + randomInt(1, floor(WorkbenchStuff("maxBookLv", 0, 0)))
                s = randomInt(0, 3)
                t = save.OtherPlayers
                DropSomething(
                    e, o, 1, s, 3, 2, 0,
                    t[str(save.UserInfo[0])].getXCenter() - 16, 2
                )
                Reg_ach_add_status(145, 1)
        if IsXYmouseWithinBounds(290, 457, 0, 55) == 1:
            save.MenuType = 0
            save.MenuType2 = 0
            save.BlockMovement = 1
    if save.MenuType2 == 32:
        if IsXYmouseWithinBounds(165, 208, 60, 102) == 1:
            if this._GenINFO[40] > 0:
                this._GenINFO[40] = round(this._GenINFO[40] - 1)
        elif IsXYmouseWithinBounds(245, 288, 60, 102) == 1:
            if this._GenINFO[40] < floor(len(save.GetPlayersUsernames) / 6):
                this._GenINFO[40] = round(this._GenINFO[40] + 1)
        elif IsXYmouseWithinBounds(613, 740, 61, 101) == 1:
            for index8 in range(96):
                this._TRIGGEREDtext = "g" + index8
                this._customEvent_anotherThing()
        elif IsXYmouseWithinBounds(119, 181, 389, 463) == 1:
            this._GenINFO[52] = if this._GenINFO[52] == 1 then 0 else 1
        if this._GenINFO[40] != this._GenINFO[41]:
            this._GenINFO[41] = this._GenINFO[40]
            this._TRIGGEREDtext = "hef"
            this._customEvent_anotherThing()
        if IsXYmouseWithinBounds(119, 763, 52, 441) == 1:
            if IsXYmouseWithinBounds(283, 739, 102, 424) == 1:
                this._dummynumber = floor((getMouseX() - 279) / 58) + 8
                    * floor((getMouseY() - 99) / 55) + 48 * this._GenINFO[40]
                this._TRIGGEREDtext = "g" + this._dummynumber
                this._customEvent_anotherThing()
        elif getMouseY() < 440:
            save.MenuType2 = 0
    elif save.MenuType2 == 33:
        if IsXYmouseWithinBounds(271, 675, 28, 459) == 1:
            if IsXYmouseWithinBounds(634, 692, 13, 71) == 1:
                save.MenuType2 = 0
                save.BlockMovement = 1
            elif IsXYmouseWithinBounds(276, 384, 36, 70) == 1:
                if getMouseX() < 328:
                    if this._GenINFO[42] > 0:
                        this._GenINFO[42] = round(this._GenINFO[42] - 1)
                        for index9 in range(5):
                            removeImage(this._UIinventory9[47][index9])
                            if index9 + 5 * this._GenINFO[42] < save.TowerInfo[3]:
                                this._UIinventory9[47][index9] = addImgInst(CustomLists.SaltLicks[floor(index9
                                  + 5 * this._GenINFO[42])][0]
                                  + "_x1.png")
                            else:
                                this._UIinventory9[47][index9] = addImgInst("Blank.png")
                            attachImageToActor(this._UIinventory9[47][index9], this.actor, 557, 110
                              + 77 * index9, 1)
                elif this._GenINFO[42] < floor(save.TowerInfo[3] / 5):
                    this._GenINFO[42] = round(this._GenINFO[42] + 1)
                    for index10 in range(5):
                        removeImage(this._UIinventory9[47][index10])
                        if index10 + 5 * this._GenINFO[42] < save.TowerInfo[3]:
                            this._UIinventory9[47][index10] = addImgInst(CustomLists.SaltLicks[floor(index10
                              + 5 * this._GenINFO[42])][0]
                              + "_x1.png")
                        else:
                            this._UIinventory9[47][index10] = addImgInst("Blank.png")
                        attachImageToActor(this._UIinventory9[47][index10], this.actor, 557, 110
                          + 77 * index10, 1)
            else:
                for index11 in range(5):
                    if IsXYmouseWithinBounds(566, 658, 79 + 77 * index11, 118 + 77 * index11) == 1
                        and save.SaltLick[floor(index11 + 5 * this._GenINFO[42])] < CustomLists.SaltLicks[floor(index11 + 5 * this._GenINFO[42])][4]:
                        t = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED
                        this._dummynumber2 = t[str(CustomLists.SaltLicks[floor(index11
                          + 5 * this._GenINFO[42])][0])]
                        this._dummynumber3 = floor(
                            CustomLists.SaltLicks[floor(index11
                              + 5 * this._GenINFO[42])][2]
                            * pow(
                                CustomLists.SaltLicks[floor(index11
                                  + 5 * this._GenINFO[42])][5],
                                save.SaltLick[floor(index11 + 5 * this._GenINFO[42])]
                            )
                        )
                        if this._dummynumber2 >= this._dummynumber3:
                            removeitems(
                                str(CustomLists.SaltLicks[floor(index11
                                  + 5 * this._GenINFO[42])][0]), this._dummynumber3, "InventoryStorage"
                            )
                            save.SaltLick[floor(index11
                              + 5 * this._GenINFO[42])] = round(save.SaltLick[floor(index11
                              + 5 * this._GenINFO[42])]
                              + 1)
                            save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
                            save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
                        break
        else:
            save.MenuType2 = 0
            save.BlockMovement = 1
    elif save.MenuType2 == 34:
        if IsXYmouseWithinBounds(318, 661, 4, 469) == 1:
            if IsXYmouseWithinBounds(371, 617, 403, 442) == 1:
                if getMouseX() < 488:
                    this._GenINFO[43] = max(this._GenINFO[43]
                      - 1, round(0 - Ninja("EmporiumBonus", 7, 0)))
                else:
                    this._GenINFO[43] = min(this._GenINFO[43]
                      + 1, round(save.PixelHelperActor[3].ActorEvents_201._GenINFO[58]
                      - 1))
        else:
            save.MenuType2 = 0
            save.BlockMovement = 1
    if save.MenuType2 == 5 and save.MenuType2TabSelected == 2:
        if IsXYmouseWithinBounds(514, 597, 423, 463) == 1:
            this._GenINFO[82] = if this._GenINFO[82] == 1 then 0 else 1
    elif this._GenINFO[82] == 1:
        this._GenINFO[82] = 0
```

**Uses:** `DropSomething`, `IsXYmouseWithinBounds`, `Labb`, `Language`, `Ninja`, `Reg_ach_add_status`, `ReturnClasses`, `TaskProgress`, `WorkbenchStuff`, `_customEvent_anotherThing`, `addImgInst`, `getAnimation`, `getCurrentFrame`, `getID`, `getXCenter`, `push`, `removeitems`, `setAnimation`, `setCurrentFrame`, `set_scaleX`, `set_scaleY`, `shout`  
**Reads:** `BlockMovement`, `CharacterClass`, `CurrentMap`, `CustomLists`, `Dream`, `DummyList`, `DummyNumber`, `DummyText`, `GetPlayersUsernames`, `InventorySelected`, `InventorySlotsOwned`, `ItemDefinitionsGET`, `KRbest`, `Lab`, `LockedSlots`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `PlayerDATABASE`, `PopupType`, `Printer`, `PrinterXtra`, `SaltLick`, `SkillLevelsMAX`, `Tasks`, `TimeAway`, `TowerInfo`, `UserInfo`, `dummyActor`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  

### init

**Tables:** `AlchemyDescription[4]`, `ClassNames[*]`, `DeathNoteMobs`, `DeathNoteMobs[*]`, `DeathNoteMobs[*][*]`, `MapAFKtarget[*]`, `RANDOlist[*]`, `RANDOlist[*][*]`, `RANDOlist[66]`, `RANDOlist[67]`, `SaltLicks[0][0]`, `SaltLicks[1][0]`, `SaltLicks[2][0]`, `SaltLicks[3][0]`, `SaltLicks[4][0]`

```python
UserInfo_entry = str(save.UserInfo[0])
NodeX_entry2 = save.NodeX[floor(this._dummynumber6)]
NodeX_entry = save.NodeX[floor(this._dummynumber4)]
NodeLength_entry2 = save.NodeLength[floor(this._dummynumber6)]
NodeLength_entry = save.NodeLength[floor(this._dummynumber4)]
this.actor.anchorToScreen()
save.PixelHelperActor[8] = this.actor
createRecycledActor(
    getActorType(498), 0, 0, 0
)
this._KillroyKills = 0
this._DeathNoteXoff = 0
if "Tutorial" not in getCurrentSceneName():
    if FirebaseStorage.getServerVarLoad("abc") == 2
        and save.Lv0[0] > 25
        and save.CurrentMap % 50 != 0
        and save.NONdummies[53] < 10:
        runLater(5000, this.actor) given t:
            for index in range(8):
                runLater(120 * index, this.actor):
                    save.WeaponType = 15
                    createRecycledActor(
                        getActorType(575), Player("actor")[0].getXCenter()
                        + randomInt(200, 300) * pow(-1, randomInt(1, 2)), Player("actor")[0].getYCenter()
                          + randomInt(150, 170) * pow(-1, randomInt(1, 2)), 1
                    )
                    runLater(4000, this.actor):
                        save.NONdummies[53] = 25
    if save.NONdummies[53] > 48 and save.NONdummies[53] < 70:
        runLater(100, this.actor):
            save.NONdummies[53] = 80
runLater(6000, this.actor) given t:
    if save.OptionsListAccount[132] == 1:
        for index2 in range(len(save.ChestOrder)): # walks save.ChestQuantity[0..len(save.ChestOrder) - 1]
            if "Blank" != save.ChestOrder[index2]
                and save.ChestQuantity[index2] > AtomCollider("AtomThreshold", 0, 0):
                s = save.ChestQuantity[index2]
                this._DNprint = s - AtomCollider("AtomThreshold", 0, 0)
                ActionBlock("GiveAtoms", "0", this._DNprint / 10000000, 0)
                save.ChestQuantity[index2] = round(save.ChestQuantity[index2]
                  - this._DNprint)
runLater(500, this.actor) given e:
    for index3 in range(len(save.ChestOrder)): # walks save.ChestQuantity[0..len(save.ChestOrder) - 1]
        if save.ChestQuantity[index3] > 1050000000:
            ActionBlock(
                "GiveAtoms", "0",
                (save.ChestQuantity[index3] - 1050000000) / 10000000, 0
            )
            save.ChestQuantity[index3] = 1050000000
runPeriodically(6000, this.actor):
    if save.MenuType == 1 and save.MenuType2 == 6:
        ActionBlock("CondenseChest2B", "no", 0, 0)
for r in range(len(save.GetPlayersUsernames)):
    if "Player_" + save.GetPlayersUsernames[r] not in save.CogOrder:
        this._DRI = r
        for index4 in range(floor(min(120, len(save.CogOrder) - 107))):
            if "Blank" == save.CogOrder[index4 + 108]:
                save.CogOrder[index4 + 108] = "Player_"
                  + save.GetPlayersUsernames[floor(this._DRI)]
                this._DummyMap = new StringMap()
                this._DummyMap.a = 10
                save.CogMap[index4 + 108] = this._DummyMap
                break
this._GenINFO = []
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(new StringMap())
this._DummyList = []
this._GenINFO.push(this._DummyList)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push("none")
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._TRIGGEREDtext = "lm"
this._customEvent_WorkbenchStuff2()
this._GenINFO.push(0)
this._GenINFO.push(0)
for r in range(len(save.GetPlayersUsernames)):
    g = this._GenINFO
    d = this._GenINFO[21]
    b = save.PlayerDATABASE
    g[21] = max(d, b[str(save.GetPlayersUsernames[r])].Lv0[8])
this._dummynumber2 = 0
s = len(save.CogMap)
for r in range(s):
    if save.CogMap[r].l == 1:
        if this._GenINFO[21] < 15:
            this._dummynumber2 = 0
        elif this._GenINFO[21] < 40:
            this._dummynumber2 = 1
        elif this._GenINFO[21] < 70:
            this._dummynumber2 = 2
        else:
            this._dummynumber2 = 3
        b = pow(3, this._dummynumber2)
        save.DummyNumber = 2.5 * (b
          + 0.25 * pow((this._GenINFO[21] / 3 + 0.7), 1.4 + 0.05 * this._dummynumber2))
          * (1.5 + 0.5 * this._dummynumber2)
        b = save.CogMap[r]
        b.a = floor(save.DummyNumber)
        b = save.CogMap[r]
        b.c = floor(pow(save.DummyNumber, 0.8))
        r = save.CogMap[r]
        r.d = max(
            floor(
                pow(save.DummyNumber, 0.4) + 10
                * getLOG(save.DummyNumber) - 5
            ), 2
        )
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(save.GemsOwned)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
if save.CharacterClass > 29:
    this._GenINFO[32] = 2
elif save.CharacterClass > 17:
    this._GenINFO[32] = 1
elif save.CharacterClass > 1.5 and save.CharacterClass < 6:
    this._GenINFO[32] = 3
this._GenINFO.push(0)
this._GenINFO.push(0)
CustomLists.RANDOlist[66] = FirebaseStorage.deepCopyList(CustomLists.RANDOlist[67])
if CustomLists.ClassNames[floor(save.CharacterClass)] in CustomLists.RANDOlist[66]:
    HxOverrides.remove(
        CustomLists.RANDOlist[66],
        CustomLists.ClassNames[floor(save.CharacterClass)]
    )
this._GenINFO.push(8)
if save.CharacterClass == 3:
    this._GenINFO.push(2)
elif save.CharacterClass == 4:
    this._GenINFO.push(3)
else:
    this._GenINFO.push(1)
this._GenINFO.push(3)
this._GenINFO[37] = 4
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(save.OptionsListAccount[517])
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(save.Lv0[0])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DummyList = []
this._DummyList.push(335)
this._DummyList.push(558)
this._DummyList.push(607)
this._DummyList.push(477)
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList2 = []
this._DummyList2.push(186)
this._DummyList2.push(224)
this._DummyList2.push(413)
this._DummyList2.push(407)
this._GenINFO.push(this._DummyList2)
this._DummyList2 = []
this._SL4 = 0
this._SL3 = 0
this._SL2 = 0
this._SL1 = 0
if save.Lab[16][0] == 1:
    this._SL1 = 30
if save.Lab[16][1] == 1:
    this._SL2 = 30
if save.Lab[16][2] == 1:
    this._SL3 = 30
if save.Lab[16][3] == 1:
    this._SL4 = 30
this._GenINFO.push(370)
this._GenINFO.push(35)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
if "Tutorial" not in getCurrentSceneName() and Dungon() == 0:
    this._dummynumber4 = save.TimeAway.GlobalTime - 604800
        * floor(save.TimeAway.GlobalTime / 604800)
    this._dummynumber5 = DungeonStat("TimeToEndOfNextHappyHour")
    this._dummynumber3 = this._dummynumber5 - this._dummynumber4
    if this._dummynumber3 > 0 and this._dummynumber3 < 3600:
        this._GenINFO[60] = 1
this._GenINFO.push(DungeonStat("TimeToEndOfNextHappyHour"))
this._HappyHourXoff = -1000
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(100 + save.OptionsListAccount[106])
this._GenINFO.push(this._GenINFO[65])
runLater(50, this.actor) given t:
    if save.NONdummies[46] > 0:
        for index5 in range(300):
            runLater(1000 * (0.05 + 0.15 * pow(index5, 1.3)), this.actor):
                if this._GenINFO[64] == 0:
                    this._GenINFO[71] += 1
                    if save.OptionsListAccount[109] > 0:
                        this._GenINFO[71] += floor(randomFloat()
                          + save.OptionsListAccount[109]
                          / 100)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(addImgInst("KillroyB.png"))
this._GenINFO.push(0)
this._GenINFO.push(0)
this._RandomEventXoff = -1000
runLater(1000, this.actor) given i:
    if this._GenINFO[72] != -1
        and this._GenINFO[74] == 0
        and "Tutorial" not in getCurrentSceneName()
        and Dungon() == -1
        and save.Lv0[0] > 15
        and save.OptionsListAccount[137] == 0
        and save.OptionsListAccount[525] == 0
        and Windwalker("CompassTempest", 0, 0) == 0
        and ArcaneType("TesseractArcanist", 0, 0) == 0
        and save.NONdummies[52] == 0:
        i = save.TimeAway.GlobalTime
        this._dummynumber4 = i - (3600 * floor(save.TimeAway.GlobalTime / 3600))
        this._dummynumber5 = 3600
        this._dummynumber3 = this._dummynumber5 - this._dummynumber4
        if this._dummynumber3 > 0 and this._dummynumber3 < 3600:
            save.NONdummies[52] = 1
            this._RandomEventXoff = -200
            s = this.attributeTweens._RandomEventXoff
            if null == s:
                (s = new TweenFloat()).doOnUpdate():
                    this._RandomEventXoff = s.value
                this.attributeTweens._RandomEventXoff = s
            s.tween(this._RandomEventXoff, 15, Easing.expoOut, 1000)
if "Tutorial" in getCurrentSceneName() or save.Lv0[0] < 14:
    this._GenINFO.push(-1)
    this._GenINFO.push(-1)
    this._GenINFO.push(-1)
    this._GenINFO.push(1)
else:
    this._GenINFO.push(-1)
    this._GenINFO[72] = RandomEvent("EventType", 0, 0)
    this._GenINFO.push(1)
    this._GenINFO[73] = RandomEvent("MapOfEvent", this._GenINFO[72], 0)
    if "zFishingD" == getCurrentSceneName()
        and save.NONdummies[58] == 1
        and save.OptionsListAccount[168] == 0:
        this._GenINFO[73] = 72
        this._GenINFO[72] = randomInt(0, 4)
        save.OptionsListAccount[168] = 1
    runLater(70, this.actor):
        if not (this._GenINFO[73] == 72
            or save.KillsLeft2Advance[floor(min(200, max(0, 50 * floor(this._GenINFO[73] / 50))))][0] <= 0
            or save.CurrentMap == this._GenINFO[73]):
            this._GenINFO[72] = -1
            this._GenINFO[73] = -1
    runLater(120, this.actor) given t:
        if save.CurrentMap == this._GenINFO[73]
            and this._GenINFO[72] >= 0
            and (save.OptionsListAccount[137] == 0 or this._GenINFO[73] == 72):
            this._GenINFO[74] = 1
            if "zFishingD" == getCurrentSceneName():
                this._GenINFO[75] = 5
            this._UIinventory9[60] = addImgInst("RE" + this._GenINFO[72] + ".png")
            attachImageToActor(
                this._UIinventory9[60],
                save.OriginPixelActor[5], 7, 2, 1
            )
            this._UIinventoryOn9[60] = 1
            for s in range(len(CustomLists.RANDOlist[round(82 + this._GenINFO[72])])):
                this._UIinventory9[61][s] = addImgInst(CustomLists.RANDOlist[round(82
                  + this._GenINFO[72])][s] + "_x1.png")
                if CustomLists.RANDOlist[round(82 + this._GenINFO[72])][s] not in save.Cards[1]:
                    setFilterForImage(
                        this._UIinventory9[61][s],
                        createBrightnessFilter(-100)
                    )
                if len(CustomLists.RANDOlist[round(82 + this._GenINFO[72])]) == 1:
                    attachImageToActor(
                        this._UIinventory9[61][s],
                        save.OriginPixelActor[5], 68, 42, 1
                    )
                else:
                    attachImageToActor(
                        this._UIinventory9[61][s],
                        save.OriginPixelActor[5], 30 + 77 * s, 42, 1
                    )
                this._UIinventoryOn9[61][s] = 1
            FirebaseStorage.makeRandom(round(floor(save.TimeAway.GlobalTime / 3600)
              + 2 + FirebaseStorage.getServerVarLoad("RandEvntHr")))
            this._dummynumber4 = floor((FirebaseStorage.getRandom()
              * max(1, len(save.NodeNeighbors) - 3)))
            this._dummynumber6 = 0
            if save.CurrentMap == 14:
                this._dummynumber4 = max(3, this._dummynumber4)
            if save.CurrentMap == 1:
                this._dummynumber4 = 3
            if save.CurrentMap == 2 and this._dummynumber4 == 2:
                this._dummynumber4 = 4
            if save.CurrentMap == 2
                and (this._dummynumber4 == 6 or this._dummynumber4 > 8):
                this._dummynumber4 = 8
            if save.CurrentMap == 17 and this._dummynumber4 == 0:
                this._dummynumber4 = 1
            if not (save.CurrentMap != 27
                or this._dummynumber4 != 2
                and this._dummynumber4 != 1):
                this._dummynumber4 = 4
            if not (save.CurrentMap != 63
                or this._dummynumber4 != 7
                and this._dummynumber4 != 8):
                this._dummynumber4 = 5
            if not (save.CurrentMap != 65
                or this._dummynumber4 != 0
                and this._dummynumber4 != 1):
                this._dummynumber4 = 4
            if not (save.CurrentMap != 62
                or this._dummynumber4 != 7
                and this._dummynumber4 != 8):
                this._dummynumber4 = 0
            if save.CurrentMap == 113 and this._dummynumber4 == 9:
                this._dummynumber4 = 7
            if save.CurrentMap == 163 and this._dummynumber4 == 4:
                this._dummynumber4 = 7
            if save.CurrentMap == 163:
                this._dummynumber4 = 3
            if save.CurrentMap == 72:
                this._dummynumber4 = 0
            if save.NodeY[floor(this._dummynumber4)] < 250:
                for index6 in range((len(save.NodeNeighbors) - 3)):
                    if save.NodeY[index6] > 260:
                        this._dummynumber4 = index6
                        break
            i = NodeX_entry
            t = (NodeLength_entry - NodeX_entry) / 2
            this._dummynumber5 = i + t
            if this._GenINFO[72] == 0:
                t = 0
                while t < 15:
                    t += 1
                    this._dummynumber6 = max(
                        min(
                            this._dummynumber4 + randomInt(-1, 1),
                            getValueForScene(
                                save.SceneEvents_n, "_NumberOfNodes"
                            ) - 2
                        ), 0
                    )
                    CreateMonster("moonman", this._dummynumber6, randomInt(floor(NodeX_entry2
                      + 20), floor(NodeLength_entry2
                      - 20)))
                this._DummyText2 = "Meteor"
            elif this._GenINFO[72] == 1:
                t = 0
                while t < 8:
                    t += 1
                    this._dummynumber6 = max(
                        min(
                            this._dummynumber4 + randomInt(-1, 1),
                            getValueForScene(
                                save.SceneEvents_n, "_NumberOfNodes"
                            ) - 2
                        ), 0
                    )
                    CreateMonster("poopSmall", this._dummynumber6, randomInt(floor(NodeX_entry2
                      + 20), floor(NodeLength_entry2
                      - 20)))
                this._DummyText2 = "rocky"
            elif this._GenINFO[72] == 2:
                t = 0
                while t < 12:
                    t += 1
                    this._dummynumber6 = max(
                        min(
                            this._dummynumber4 + randomInt(-1, 1),
                            getValueForScene(
                                save.SceneEvents_n, "_NumberOfNodes"
                            ) - 2
                        ), 0
                    )
                    CreateMonster("ram", this._dummynumber6, randomInt(floor(NodeX_entry2
                      + 20), floor(NodeLength_entry2
                      - 20)))
                this._DummyText2 = "iceknight"
            elif this._GenINFO[72] == 3:
                t = 0
                while t < 25:
                    t += 1
                    this._dummynumber6 = max(
                        min(
                            this._dummynumber4 + randomInt(-1, 1),
                            getValueForScene(
                                save.SceneEvents_n, "_NumberOfNodes"
                            ) - 2
                        ), 0
                    )
                    CreateMonster("snakeG", this._dummynumber6, randomInt(floor(NodeX_entry2
                      + 20), floor(NodeLength_entry2
                      - 20)))
                this._DummyText2 = "snakeZ"
            elif this._GenINFO[72] == 4:
                t = 0
                while t < 12:
                    t += 1
                    this._dummynumber6 = max(min(this._dummynumber4
                      + randomInt(-1, 1), len(save.NodeNeighbors)
                      - 3), 0)
                    CreateMonster("frogBIG", this._dummynumber6, randomInt(floor(NodeX_entry2
                      + 20), floor(NodeLength_entry2
                      - 20)))
                this._DummyText2 = "frogGR"
            save.DummyText3 = "RandomEventBossSpawn"
            CreateMonster(this._DummyText2, this._dummynumber4, this._dummynumber5)
            AddStatusToMonster(
                "StatusMultiCombat",
                getLastCreatedActor(), 100000
            )
            AddStatusToMonster(
                "StatusBlockFull",
                getLastCreatedActor(), 100000
            )
            if "zFishingD" == getCurrentSceneName()
                and randomFloat() < 3 * save.OptionsListAccount[167] / 100:
                save.DummyText3 = "RandomEventBossSpawn"
                CreateMonster(this._DummyText2, this._dummynumber4, this._dummynumber5
                  + 200)
                AddStatusToMonster(
                    "StatusMultiCombat",
                    getLastCreatedActor(), 100000
                )
                AddStatusToMonster(
                    "StatusBlockFull",
                    getLastCreatedActor(), 100000
                )
                save.DummyText = "Doubler"
                createRecycledActor(
                    getActorType(209), 0, 0, 0
                )
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[107] = 1
    this._GenINFO.push(0)
    this._GenINFO.push(max(1, DungeonStat("PartySize")))
if "Tutorial" not in getCurrentSceneName()
    and save.PixelHelperActor[9].ActorEvents_498._GenINFO[110] == 1:
    runPeriodically(250, this.actor) given t:
        if save.PixelHelperActor[9].ActorEvents_498._GenINFO[111] >= 1:
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[111] = 0
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[112] += 1
            this._GenINFO[123] = new StringMap()
            this._DummyText2 = str(CustomLists.MapAFKtarget[floor(save.CurrentMap)])
            FirebaseStorage.makeRandom(round(floor(save.TimeAway.GlobalTime / 600)
              + 3 + 182 * save.PixelHelperActor[9].ActorEvents_498._GenINFO[112]))
            this._dummynumber4 = floor((FirebaseStorage.getRandom()
              * max(1, len(save.NodeNeighbors) - 3)))
            this._dummynumber6 = 0
            if save.CurrentMap == 14:
                this._dummynumber4 = max(3, this._dummynumber4)
            if save.CurrentMap == 1:
                this._dummynumber4 = 3
            if save.CurrentMap == 2 and this._dummynumber4 == 2:
                this._dummynumber4 = 4
            if save.CurrentMap == 2
                and (this._dummynumber4 == 6 or this._dummynumber4 > 8):
                this._dummynumber4 = 8
            if save.CurrentMap == 17 and this._dummynumber4 == 0:
                this._dummynumber4 = 1
            if not (save.CurrentMap != 27
                or this._dummynumber4 != 2
                and this._dummynumber4 != 1):
                this._dummynumber4 = 4
            if not (save.CurrentMap != 63
                or this._dummynumber4 != 7
                and this._dummynumber4 != 8):
                this._dummynumber4 = 5
            if not (save.CurrentMap != 65
                or this._dummynumber4 != 0
                and this._dummynumber4 != 1):
                this._dummynumber4 = 4
            if not (save.CurrentMap != 62
                or this._dummynumber4 != 7
                and this._dummynumber4 != 8):
                this._dummynumber4 = 0
            if save.CurrentMap == 113 and this._dummynumber4 == 9:
                this._dummynumber4 = 7
            if save.CurrentMap == 163 and this._dummynumber4 == 4:
                this._dummynumber4 = 7
            if save.CurrentMap == 163:
                this._dummynumber4 = 3
            if save.CurrentMap == 72:
                this._dummynumber4 = 0
            t = NodeX_entry + (NodeLength_entry - NodeX_entry) / 2
            this._dummynumber5 = t + ((NodeLength_entry - NodeX_entry)
              / 2.6 * FirebaseStorage.getRandom())
            save.DummyText3 = "PartyOutsideDungMob"
            CreateMonster(this._DummyText2, this._dummynumber4, this._dummynumber5)
            AddStatusToMonster(
                "StatusPtyMob",
                getLastCreatedActor(), 100000
            )
            AddStatusToMonster(
                "StatusMultiCombat",
                getLastCreatedActor(), 100000
            )
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
runLater(250, this.actor) given t:
    t = 0
    i = len(save.BuffsActive)
    while t < i:
        s = t++
        if save.BuffsActive[s][0] == 318 and save.BuffsActive[s][1] > 6:
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[79] = 0
            save.WeaponType = 9
            save.DummyNumber2 = save.BuffsActive[s][1]
            t = getActorType(575)
            i = save.NodeX
            s = save.OtherPlayers
            i = i[floor(s[UserInfo_entry].ActorEvents_20._PlayerNode)] + 10
            s = save.OtherPlayers
            i = max(i, s[UserInfo_entry].getX() + 8)
            s = save.NodeY
            r = save.OtherPlayers
            createRecycledActor(t, i, s[floor(r[UserInfo_entry].ActorEvents_20._PlayerNode)]
              - 45, 1)
            break
        if save.BuffsActive[s][0] == 168 and save.BuffsActive[s][1] > 6:
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[79] = 0
            t = Engine.engine
            i = save.BuffsActive[s][1] - 2
            save.DummyNumber2 = i
            if Talent(1, 228 = ORB OF VERISIMILITUDE) > 0:
                save.WeaponType = 21
                t = getActorType(575)
                i = save.NodeX
                s = save.OtherPlayers
                i = i[floor(s[UserInfo_entry].ActorEvents_20._PlayerNode)] + 10
                s = save.OtherPlayers
                i = max(i, s[UserInfo_entry].getX() + 8)
                s = save.NodeY
                r = save.OtherPlayers
                createRecycledActor(t, i, s[floor(r[UserInfo_entry].ActorEvents_20._PlayerNode)]
                  - 53, 1)
            else:
                save.WeaponType = 8
                t = getActorType(575)
                i = save.NodeX
                s = save.OtherPlayers
                i = i[floor(s[UserInfo_entry].ActorEvents_20._PlayerNode)] + 10
                s = save.OtherPlayers
                i = max(i, s[UserInfo_entry].getX() + 8)
                s = save.NodeY
                r = save.OtherPlayers
                createRecycledActor(t, i, s[floor(r[UserInfo_entry].ActorEvents_20._PlayerNode)]
                  - 38, 1)
            break
        r = save.BuffsActive[s][1]
        this._dummynumber6 = r
        if (save.BuffsActive[s][0] == 198 or save.BuffsActive[s][0] == 423)
            and this._dummynumber6 > 15
            and "SewerD" not in getCurrentSceneName()
            and "uAquaA6" not in getCurrentSceneName()
            and "zDesertCalmD" not in getCurrentSceneName()
            and "GrasslandsG" not in getCurrentSceneName()
            and "ySnowZ1" not in getCurrentSceneName()
            and "Rift" not in getCurrentSceneName()
            and "JungleGAME" not in getCurrentSceneName()
            and "GrasslandsF" not in getCurrentSceneName()
            and "wLavaAhole" not in getCurrentSceneName()
            and "Colosseum" not in getCurrentSceneName()
            and "zDesertMummy" not in getCurrentSceneName()
            and "boss" not in getCurrentSceneName().toLowerCase()
            and "BOSS" not in getCurrentSceneName()
            and "Town" not in getCurrentSceneName()
            and "Dungeon" not in getCurrentSceneName()
            and "Fishing" not in getCurrentSceneName()
            and "ySnowD3" not in getCurrentSceneName()
            and save.NONdummies[46] == 0
            and save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] == -1:
            r = save.MonsterDefinitionsGET
            temp = str(CustomLists.MapAFKtarget[floor(save.CurrentMap)])
            if "Monster" == r[temp].Type:
                if save.BuffsActive[s][0] == 423:
                    if this._dummynumber6 > 15:
                        save.PixelHelperActor[8].ActorEvents_481._GenINFO[132] = 0
                        save.WeaponType = 18
                        save.DummyNumber2 = round(this._dummynumber6 - 15)
                        r = save.OtherPlayers
                        r = r[UserInfo_entry].ActorEvents_20._PlayerNode
                        save.DummyNumber3 = r
                        s = getActorType(575)
                        r = save.NodeX
                        temp = save.OtherPlayers
                        r = r[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)]
                          + 10
                        temp = save.OtherPlayers
                        r = max(r, temp[UserInfo_entry].getX() + 8)
                        temp = save.NodeY
                        o = save.OtherPlayers
                        createRecycledActor(s, r, temp[floor(o[UserInfo_entry].ActorEvents_20._PlayerNode)]
                          - 47, 1)
                elif save.BuffsActive[s][0] == 198
                    and save.PixelHelperActor[8].ActorEvents_481._GenINFO[125] == 0:
                    save.PixelHelperActor[8].ActorEvents_481._GenINFO[125] = 0
                    save.PixelHelperActor[8].ActorEvents_481._GenINFO[126] = -1
                    save.WeaponType = 16
                    save.DummyNumber2 = round(this._dummynumber6 - 15)
                    r = save.OtherPlayers
                    r = r[UserInfo_entry].ActorEvents_20._PlayerNode
                    save.DummyNumber3 = r
                    s = getActorType(575)
                    r = save.NodeX
                    temp = save.OtherPlayers
                    r = r[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)]
                    temp = save.NodeLength
                    o = save.OtherPlayers
                    temp = temp[floor(o[UserInfo_entry].ActorEvents_20._PlayerNode)]
                    o = save.NodeX
                    m = save.OtherPlayers
                    r = round(r + (temp - o[floor(m[UserInfo_entry].ActorEvents_20._PlayerNode)])
                      / 2)
                    temp = save.NodeY
                    o = save.OtherPlayers
                    m = UserInfo_entry
                    createRecycledActor(s, r, temp[floor(o[m].ActorEvents_20._PlayerNode)]
                      - 41, 1)
                    s = 0
                    while s < randomInt(16, 25):
                        s += 1
                        save.WeaponType = 17
                        save.DummyNumber2 = round(this._dummynumber6 - 15)
                        temp = Engine.engine
                        o = getValueForScene(
                            save.SceneEvents_n, "_NumberOfNodes"
                        ) - 1
                        m = save.OtherPlayers
                        o = min(o, max(0, m[UserInfo_entry].ActorEvents_20._PlayerNode
                          + randomInt(-2, 2)))
                        save.DummyNumber3 = o
                        createRecycledActor(
                            getActorType(575),
                            randomInt(
                                floor(
                                    save.NodeX[floor(save.DummyNumber3)] + 15
                                ),
                                floor(max(save.NodeX[floor(save.DummyNumber3)]
                                  + 15, save.NodeLength[floor(save.DummyNumber3)]
                                  - 35))
                            ),
                            save.NodeY[floor(save.DummyNumber3)] - 32, 1
                        )
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push("Z")
this._GenINFO.push(-10)
this._GenINFO.push(0)
this._GenINFO.push(randomInt(1, 5))
this._GenINFO.push(save.Rift[0])
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO[95].push("+25%temp{_EXP_GAIN")
this._GenINFO[95].push("+10%temp{_EFFICIENCY")
this._GenINFO[95].push("+5%_TOTAL_DAMAGE")
this._GenINFO[95].push("+10%_ALL_SKILL_EXP")
this._GenINFO[95].push("+5%_ALL_SKILL_EFFICIENCY")
this._GenINFO[95].push("+1%_PRINTER_OUTPUT")
this._GenINFO[95].push("+25%_ALL_SKILL_EXP")
this._GenINFO.push([])
this._GenINFO[96].push("MINING")
this._GenINFO[96].push("SMITHING")
this._GenINFO[96].push("CHOPPING")
this._GenINFO[96].push("FISHING")
this._GenINFO[96].push("ALCHEMY")
this._GenINFO[96].push("CATCHING")
this._GenINFO[96].push("TRAPPING")
this._GenINFO[96].push("CONSTRUCTION")
this._GenINFO[96].push("WORSHIP")
this._GenINFO[96].push("COOKING")
this._GenINFO[96].push("BREEDING")
this._GenINFO[96].push("LABORATORY")
this._GenINFO[96].push("SAILING")
this._GenINFO[96].push("DIVINITY")
this._GenINFO[96].push("GAMING")
this._GenINFO[96].push("FARMING")
this._GenINFO[96].push("SNEAKING")
this._GenINFO[96].push("SUMMONING")
this._GenINFO[96].push("FILLER")
this._GenINFO[96].push("FILLER")
this._GenINFO[96].push("FILLER")
this._GenINFO[96].push("FILLER")
this._GenINFO[96].push("FILLER")
this._GenINFO[96].push("FILLER")
this._GenINFO.push([])
this._GenINFO[97].push(150)
this._GenINFO[97].push(200)
this._GenINFO[97].push(300)
this._GenINFO[97].push(400)
this._GenINFO[97].push(500)
this._GenINFO[97].push(750)
this._GenINFO[97].push(1000)
this._GenINFO.push([])
this._GenINFO[98].push("")
this._GenINFO[98].push("+25%_FORGE_ORE_CAPACITY")
this._GenINFO[98].push("")
this._GenINFO[98].push("")
this._GenINFO[98].push("+5%_ALL_LIQUID_CAP")
this._GenINFO[98].push("")
this._GenINFO[98].push("")
this._GenINFO[98].push("+15%_SHRINE_LV_UP_RATE")
this._GenINFO[98].push("")
this._GenINFO[98].push("")
this._GenINFO[98].push("+15%_EGG_INCUBATION_SPEED")
this._GenINFO[98].push("")
this._GenINFO[98].push("+15%_BOAT_SAILING_SPEED")
this._GenINFO[98].push("+15%_DIVINITY_PTS_GAINED")
this._GenINFO[98].push("1.15X_GAMING_BITS_GAINED")
this._GenINFO[98].push("1.15X_CROP_EVO_CHANCE")
this._GenINFO[98].push("1.10X_JADE_COIN_GAIN")
this._GenINFO[98].push("1.10X_ESSENCE_GAIN")
this._GenINFO[98].push("")
this._GenINFO[98].push("")
this._GenINFO[98].push("")
this._GenINFO[98].push("")
this._GenINFO[98].push("")
this._GenINFO[98].push("")
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(252)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._dummynumber6 = 0
this._GenINFO.push([])
for r in range(3):
    this._dummynumber5 = r
    for index7 in range(len(save.StampLevel[floor(this._dummynumber5)])):
        this._DummyList = []
        if this._dummynumber5 == 0:
            this._DummyList.push("StampA" + round(index7 + 1))
        elif this._dummynumber5 == 1:
            this._DummyList.push("StampB" + round(index7 + 1))
        else:
            this._DummyList.push("StampC" + round(index7 + 1))
        this._DummyList.push(
            save.StampLevel[floor(this._dummynumber5)][index7]
            / max(1, StampDetails(round(1000 * this._dummynumber5 + index7))[4])
        )
        this._GenINFO[105].push(this._DummyList)
        this._dummynumber6 += save.StampLevel[floor(this._dummynumber5)][index7]
this._GenINFO.push(this._dummynumber6)
this._GenINFO[102] = 36 * (ceil(len(this._GenINFO[105]) / 12) - 3)
this._GenINFO.push(save.NONdummies[0])
this._dummynumber6 = 0
for r in range((len(CustomLists.AlchemyDescription[4]) - 1)):
    this._dummynumber = if r < 41 then r else r + 1
    if save.CauldronInfo[4][floor(this._dummynumber)] >= 13:
        this._dummynumber6 += 1
this._GenINFO.push(round(this._dummynumber6))
this._GenINFO.push(-50)
runLater(250, this.actor) given i:
    if save.CurrentMap == 166:
        n = this.attributeTweens._DeathNoteXoff
        if null == n:
            (n = new TweenFloat()).doOnUpdate():
                this._DeathNoteXoff = n.value
            this.attributeTweens._DeathNoteXoff = n
        n.tween(this._DeathNoteXoff, 60, Easing.quadOut, 2000)
        runLater(5500, this.actor):
            if save.CurrentMap == 166:
                n = this.attributeTweens._DeathNoteXoff
                if null == n:
                    (n = new TweenFloat()).doOnUpdate():
                        this._DeathNoteXoff = n.value
                    this.attributeTweens._DeathNoteXoff = n
                n.tween(this._DeathNoteXoff, 0, Easing.quadOut, 1400)
                runLater(1500, this.actor):
                    this._GenINFO[109] = -40
this._GenINFO.push(0)
this._GenINFO.push(0)
this._dummynumber6 = 0
for r in range(27): # walks save.TowerInfo[0..26]
    this._dummynumber6 += save.TowerInfo[r]
this._GenINFO[111] = this._dummynumber6
this._GenINFO.push([])
this._GenINFO[112].push(250)
this._GenINFO[112].push(500)
this._GenINFO[112].push(750)
this._GenINFO[112].push(1000)
this._GenINFO[112].push(1250)
this._GenINFO[112].push(1500)
this._GenINFO[112].push(2500)
this._GenINFO.push([])
this._GenINFO[113].push("+1%_REFINERY_SPD_PER_10_TOT_LV")
this._GenINFO[113].push("+35_MAX_LV_FOR_TRAPPER_DRONE")
this._GenINFO[113].push("+2%_DMG_PER_10_TOT_LV_OVER_750")
this._GenINFO[113].push("+100_MAX_LV_FOR_TALENT_LIBRARY_IN_CONSTRUCTION")
this._GenINFO[113].push("+5%_BUILD_SPD_PER_10_TOT_LV_OVER_1250")
this._GenINFO[113].push("+100_MAX_LV_FOR_ALL_SHRINES")
this._GenINFO[113].push("+30_MAX_LV_FOR_ALL_WIZARD_TOWERS")
this._GenINFO.push(0)
for r in range(len(save.TotemInfo[0])):
    this._GenINFO[114] += save.TotemInfo[0][r]
this._GenINFO.push(0)
if (save.CharacterClass == 4 or save.CharacterClass == 5) and GetBuffBonuses(45, 1) > 0:
    this._GenINFO.push(1)
    runPeriodically(1000, this.actor):
        if GetBuffBonuses(45, 1) <= 0 and this._GenINFO[116] == 1:
            this._GenINFO[116] = 0
            Teleport(0)
            this._TRIGGEREDtext = "t"
            this._customEvent_anotherThing()
else:
    this._GenINFO.push(0)
if not (save.CharacterClass != 4 and save.CharacterClass != 5):
    if GetBuffBonuses(45, 1) > 0 and save.NONdummies[56] == 0:
        save.NONdummies[56] = 1
    elif GetBuffBonuses(45, 1) <= 0 and save.NONdummies[56] == 1:
        this._TRIGGEREDtext = "t"
        this._customEvent_anotherThing()
        save.NONdummies[56] = 0
this._GenINFO.push(1)
runLater(100, this.actor) given t:
    if save.CurrentMap == 16:
        this._GenINFO[117] = save.KillsLeft2Advance[floor(save.CurrentMap)][1]
        runPeriodically(1000, this.actor) given t:
            if (save.CharacterClass == 4 or save.CharacterClass == 5)
                and GetBuffBonuses(45, 1) > 0
                and this._GenINFO[117] > 0
                and this._GenINFO[117] != save.KillsLeft2Advance[floor(save.CurrentMap)][1]:
                this._GenINFO[117] = save.KillsLeft2Advance[floor(save.CurrentMap)][1]
                if not (this._GenINFO[117] > 0
                    or save.ExpType != 0
                    or save.CurrentMap % 50 == 0
                    or round(1000 * save.CurrentMap + 1) in save.NONdummies[54]):
                    save.NONdummies[54].push(round(1000 * save.CurrentMap + 1))
                    if len(save.NONdummies[54]) > save.OptionsListAccount[158]:
                        save.OptionsListAccount[158] = len(save.NONdummies[54])
                    save.DummyText = "etcPixelDropLol"
                    save.dummyDamageDealt = 0
                    save.dummyDisplayPopup = "PORTALS_UNLOCKED;temp"
                      + round(len(save.NONdummies[54]))
                    save.dummyDisplayEXPTYPE = "Null"
                    createRecycledActor(
                        getActorType(34), 8, 457, 2
                    )
                    save.dummyDisplayEXPTYPE = "Null"
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push('`,",},^,~,>,$')
if save.CurrentMap == 166:
    for index8 in range(floor(min(6, len(CustomLists.DeathNoteMobs)))):
        this._dummynumber = index8
        if (save.KillsLeft2Advance[200][0] <= 0 or this._dummynumber != 4)
            and (save.Summon[3][2] >= 4 or this._dummynumber != 5):
            for index9 in range(len(CustomLists.DeathNoteMobs[floor(this._dummynumber)])):
                this._GenINFO[120].push(CustomLists.DeathNoteMobs[floor(this._dummynumber)][index9])
                this._GenINFO[121].push(str(this._GenINFO[122]).split(",")[floor(this._dummynumber)])
                g = this._GenINFO
                d = this._GenINFO[119]
                b = save.KRbest
                g[119] = d + b[str(CustomLists.DeathNoteMobs[floor(this._dummynumber)][index9])]
this._GenINFO.push(new StringMap())
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(99)
this._GenINFO.push(0)
if Summoning("GrimoireWraith", 0, 0) == 1:
    this._GenINFO[128] = 1
this._GenINFO.push(200)
this._GenINFO.push(60)
this._GenINFO.push(0)
if Summoning("GrimoireWraith", 0, 0) == 1:
    this._GenINFO[131] = 1
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._UIinventory9 = []
this._UIinventoryOn9 = []
this._UIinventory9.push(addImgInst("ConBG.png"))
this._UIinventoryOn9.push(0)
this._DummyList = []
this._DummyList2 = []
i = 0
while i < 9:
    r = i
    i += 1
    if r < 2 or r == 8:
        this._DummyList.push(addImgInst("ConTab" + r + ".png"))
    else:
        this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
i = 0
while i < 27:
    r = i
    i += 1
    if r - 9 * floor(r / 9) == 0 or save.TowerInfo[r - 1] > 0:
        this._DummyList.push(addImgInst("ConShad.png"))
    else:
        this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._UIinventory9.push(addImgInst("ConPg0.png"))
this._UIinventoryOn9.push(0)
this._DummyList = []
this._DummyList2 = []
for r in range(27): # walks save.TowerInfo[0..26], save.TowerInfo[-1..25]
    if save.TowerInfo[r] > 0:
        this._DummyList.push(addImgInst("ConTower" + r + ".png"))
    elif r - 9 * floor(r / 9) == 0 or save.TowerInfo[r - 1] > 0:
        this._DummyList.push(addImgInst("ConTowerA" + floor(r / 9) + ".png"))
    else:
        this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("ConLoadout1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ConLoadout1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ConLoadout1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ConLoadout1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ConLoadout1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ConLoadout1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ConLoadout1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ConLoadout1.png"))
this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._UIinventory9.push(addImgInst("ConTowerSel.png"))
this._UIinventoryOn9.push(0)
this._UIinventory9.push(addImgInst("ConLoadout0.png"))
this._UIinventoryOn9.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._UIinventory9.push(addImgInst("ConEXPbar.png"))
this._UIinventoryOn9.push(0)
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
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("ConEXPbarEmpty.png"))
this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for r in range(96):
    this._DummyList.push(addImgInst("CogSq0.png"))
    this._DummyList2.push(0)
for r in range(24):
    if ResearchStuff("SmallCogSlotsUnlocked", 0, 0) == 1:
        this._DummyList.push(addImgInst("CogSq_S0.png"))
    else:
        this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for r in range(96):
    this._DummyList.push(addImgInst("Cog0A0.png"))
    this._DummyList2.push(0)
for r in range(24):
    if ResearchStuff("SmallCogSlotsUnlocked", 0, 0) == 1:
        this._DummyList.push(addImgInst("Cog0A0.png"))
    else:
        this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for r in range(24):
    if save.GemItemsPurchased[118] > 0:
        this._DummyList.push(addImgInst("CogFLfill2.png"))
    else:
        this._DummyList.push(addImgInst("CogFLfill.png"))
    this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for r in range(24):
    if save.GemItemsPurchased[118] > 0:
        this._DummyList.push(addImgInst("CogFLflag2.png"))
    else:
        this._DummyList.push(addImgInst("CogFLflag.png"))
    this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("CogSq0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogSq0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogSq0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogSq0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogSq0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogSq0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogSq0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogSq0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogSq0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogSq0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogSq0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogSq0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogSq0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogSq0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogSq0.png"))
this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("Cog0A0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Cog0A0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Cog0A0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Cog0A0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Cog0A0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Cog0A0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Cog0A0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Cog0A0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Cog0A0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Cog0A0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Cog0A0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Cog0A0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Cog0A0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Cog0A0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Cog0A0.png"))
this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
if save.GemItemsPurchased[118] > 0:
    this._UIinventory9.push(addImgInst("CogFlagInfo2.png"))
else:
    this._UIinventory9.push(addImgInst("CogFlagInfo.png"))
this._UIinventoryOn9.push(0)
this._UIinventory9.push(addImgInst("CogFlagSlider.png"))
this._UIinventoryOn9.push(0)
this._UIinventory9.push(addImgInst("CogSidebar.png"))
this._UIinventoryOn9.push(0)
this._UIinventory9.push(addImgInst("Blank.png"))
this._UIinventoryOn9.push(0)
this._UIinventory9.push(addImgInst("CogDrawer.png"))
this._UIinventoryOn9.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("CogEmptyBar.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogEmptyBar.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogEmptyBar.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogEmptyBar.png"))
this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("CogCollect.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogCollect.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogCollect.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogCollect.png"))
this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("CogFullBar0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogFullBar1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogFullBar2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogFullBar3.png"))
this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("CogShelfInfo.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogFlagSlider.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogTrash.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("CogFlagSlider.png"))
this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for r in range(24):
    this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for r in range(len(save.GetPlayersUsernames)):
    this._DummyList.push(addImgInst("headBIG.png"))
    b = save.PlayerDATABASE
    b = b[str(save.GetPlayersUsernames[r])].CharacterClass
    save.DummyNumber = b
    if save.DummyNumber < 5:
        setFilterForImage(
            this._DummyList[r],
            createHueFilter(10)
        )
    elif save.DummyNumber < 6:
        setFilterForImage(
            this._DummyList[r],
            createHueFilter(136)
        )
    elif save.DummyNumber < 18:
        setFilterForImage(
            this._DummyList[r],
            createHueFilter(182)
        )
    elif save.DummyNumber < 30:
        setFilterForImage(
            this._DummyList[r],
            createHueFilter(300)
        )
    elif save.DummyNumber < 250:
        setFilterForImage(
            this._DummyList[r],
            createHueFilter(90)
        )
    this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for r in range(24):
    this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for r in range(len(save.GetPlayersUsernames)):
    this._DummyList.push(addImgInst("headBIG.png"))
    b = save.PlayerDATABASE
    b = b[str(save.GetPlayersUsernames[r])].CharacterClass
    save.DummyNumber = b
    if save.DummyNumber < 5:
        setFilterForImage(
            this._DummyList[r],
            createHueFilter(10)
        )
    elif save.DummyNumber < 6:
        setFilterForImage(
            this._DummyList[r],
            createHueFilter(136)
        )
    elif save.DummyNumber < 18:
        setFilterForImage(
            this._DummyList[r],
            createHueFilter(182)
        )
    elif save.DummyNumber < 30:
        setFilterForImage(
            this._DummyList[r],
            createHueFilter(300)
        )
    elif save.DummyNumber < 250:
        setFilterForImage(
            this._DummyList[r],
            createHueFilter(90)
        )
    this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for r in range(24):
    this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for r in range(len(save.GetPlayersUsernames)):
    this._DummyList.push(addImgInst("headBIG.png"))
    b = save.PlayerDATABASE
    b = b[str(save.GetPlayersUsernames[r])].CharacterClass
    save.DummyNumber = b
    if save.DummyNumber < 5:
        setFilterForImage(
            this._DummyList[r],
            createHueFilter(10)
        )
    elif save.DummyNumber < 6:
        setFilterForImage(
            this._DummyList[r],
            createHueFilter(136)
        )
    elif save.DummyNumber < 18:
        setFilterForImage(
            this._DummyList[r],
            createHueFilter(182)
        )
    elif save.DummyNumber < 30:
        setFilterForImage(
            this._DummyList[r],
            createHueFilter(300)
        )
    elif save.DummyNumber < 250:
        setFilterForImage(
            this._DummyList[r],
            createHueFilter(90)
        )
    this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._UIinventory9.push(addImgInst("ShrineBG.png"))
this._UIinventoryOn9.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("ConLoadout0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ConLoadout0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ConLoadout0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ConLoadout0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ConLoadout0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ConLoadout0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ConLoadout0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ConLoadout0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ConLoadout0.png"))
this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for r in range(9):
    this._DummyList.push(addImgInst("ConTowerB" + round(18 + r) + ".png"))
    this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._UIinventory9.push(addImgInst("PrintBG.png"))
this._UIinventoryOn9.push(0)
this._DummyList = []
this._DummyList2 = []
for r in range(60):
    this._DummyList.push(addImgInst("PrintSlot.png"))
    this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for r in range(60):
    this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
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
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._UIinventory9.push(addImgInst("LibBG.png"))
this._UIinventoryOn9.push(0)
this._UIinventory9.push(addImgInst("LibBar.png"))
this._UIinventoryOn9.push(0)
this._UIinventory9.push(addImgInst("UISkillIcon0.png"))
this._UIinventoryOn9.push(0)
this._UIinventory9.push(addImgInst("HunterBG.png"))
this._UIinventoryOn9.push(0)
this._DummyList = []
this._DummyList2 = []
for r in range(48):
    this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._UIinventory9.push(addImgInst("SaltLick.png"))
this._UIinventoryOn9.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst(CustomLists.SaltLicks[0][0] + "_x1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst(CustomLists.SaltLicks[1][0] + "_x1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst(CustomLists.SaltLicks[2][0] + "_x1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst(CustomLists.SaltLicks[3][0] + "_x1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst(CustomLists.SaltLicks[4][0] + "_x1.png"))
this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._UIinventory9.push(addImgInst("NoteBG.png"))
this._UIinventoryOn9.push(0)
this._UIinventory9.push(addImgInst("Note2.png"))
this._UIinventoryOn9.push(0)
this._UIinventory9.push(addImgInst("LockInv1.png"))
this._UIinventoryOn9.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("LockInv2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("LockInv2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("LockInv2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("LockInv2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("LockInv2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("LockInv2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("LockInv2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("LockInv2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("LockInv2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("LockInv2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("LockInv2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("LockInv2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("LockInv2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("LockInv2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("LockInv2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("LockInv2.png"))
this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._UIinventory9.push(addImgInst("AutoBG.png"))
this._UIinventoryOn9.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("AutoSeg0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("AutoSeg1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("AutoSeg2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("AutoSeg3.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("AutoSeg4.png"))
this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._UIinventory9.push(addImgInst("TotMini.png"))
this._UIinventoryOn9.push(0)
this._DummyList = []
this._DummyList2 = []
i = 0
while i < 8:
    r = i
    i += 1
    if r < 8 and save.TotemInfo[0][r] > 0:
        this._DummyList.push(addImgInst("Soul" + round(r + 1) + "_x1.png"))
    else:
        this._DummyList.push(addImgInst("Blank_x1.png"))
    this._DummyList2.push(0)
this._DummyList.push(addImgInst("TotMiniB.png"))
runLater(50, this.actor):
    if save.PixelHelperActor[3].ActorEvents_201._GenINFO[58] > 6:
        this._UIinventory9[55][8] = addImgInst("TotMiniD.png")
    elif save.PixelHelperActor[3].ActorEvents_201._GenINFO[58] > 5:
        this._UIinventory9[55][8] = addImgInst("TotMiniC.png")
this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._UIinventory9.push(addImgInst("libb.png"))
this._UIinventoryOn9.push(0)
this._UIinventory9.push(addImgInst("UISkillIcon641.png"))
this._UIinventoryOn9.push(0)
this._DummyList = []
this._DummyList2 = []
for r in range(27):
    this._DummyList.push(addImgInst("ConEXPbar2.png"))
    this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for r in range(27):
    this._DummyList.push(addImgInst("ConEXPbar.png"))
    this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._UIinventory9.push(addImgInst("Blank.png"))
this._UIinventoryOn9.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._UIinventory9.push(addImgInst("RandoEv.png"))
this._UIinventoryOn9.push(0)
this._DummyList = []
this._DummyList2 = []
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this._UIinventory9.push(addImgInst("RiftUI.png"))
this._UIinventoryOn9.push(0)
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
this._UIinventory9.push(this._DummyList)
this._UIinventoryOn9.push(this._DummyList2)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_CONSTRUCTION)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_2)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_3)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_4)
)
runPeriodically(
    1000,
    v(this, this._event_1secallMobDead), this.actor
)
runPeriodically(
    100,
    v(this, this._event_01sec), this.actor
)
runPeriodically(
    330,
    v(this, this._event_025sec), this.actor
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_3dPrinterLib)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_5)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_killDNQT)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_killroy)
)
runPeriodically(
    5000,
    v(this, this._event_5sec), this.actor
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_InvLocking)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_AutomationArm)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_6)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_RiftETC)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_DungHHandRift)
)
```

**Uses:** `ActionBlock`, `AddStatusToMonster`, `ArcaneType`, `AtomCollider`, `CreateMonster`, `DungeonStat`, `Dungon`, `GetBuffBonuses`, `Player`, `RandomEvent`, `ResearchStuff`, `StampDetails`, `Summoning`, `Talent`, `Teleport`, `Windwalker`, `_customEvent_WorkbenchStuff2`, `_customEvent_anotherThing`, `addImgInst`, `addListener`, `anchorToScreen`, `doOnUpdate`, `getLOG`, `getX`, `getXCenter`, `getYCenter`, `push`, `split`, `toLowerCase`, `tween`, `v`  
**Reads:** `BuffsActive`, `Cards`, `CauldronInfo`, `CharacterClass`, `ChestOrder`, `ChestQuantity`, `CogMap`, `CogOrder`, `CurrentMap`, `CustomLists`, `DummyNumber`, `DummyNumber2`, `DummyNumber3`, `DummyText`, `DummyText3`, `ExpType`, `GemItemsPurchased`, `GemsOwned`, `GetPlayersUsernames`, `KRbest`, `KillsLeft2Advance`, `Lab`, `Lv0`, `MenuType`, `MenuType2`, `MonsterDefinitionsGET`, `NONdummies`, `NodeLength`, `NodeNeighbors`, `NodeX`, `NodeY`, `OptionsListAccount`, `OriginPixelActor`, `OtherPlayers`, `PixelHelperActor`, `PlayerDATABASE`, `Rift`, `SceneEvents_n`, `StampLevel`, `Summon`, `TimeAway`, `TotemInfo`, `TowerInfo`, `UserInfo`, `WeaponType`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  
