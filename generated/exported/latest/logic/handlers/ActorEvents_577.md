# ActorEvents_577

23 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_CompStuff](#_customevent_compstuff)
- [_customEvent_Divinity](#_customevent_divinity)
- [_customEvent_GardenETC](#_customevent_gardenetc)
- [_customEvent_Sailing](#_customevent_sailing)
- [_customEvent_W5stuffzz](#_customevent_w5stuffzz)
- [_event_](#_event_)
- [_event_10](#_event_10)
- [_event_11](#_event_11)
- [_event_2](#_event_2)
- [_event_3](#_event_3)
- [_event_4](#_event_4)
- [_event_5](#_event_5)
- [_event_6](#_event_6)
- [_event_8](#_event_8)
- [_event_9](#_event_9)
- [_event_Companions](#_event_companions)
- [_event_DivinitySlab](#_event_divinityslab)
- [_event_Gaming](#_event_gaming)
- [_event_Sailing](#_event_sailing)
- [_event_press](#_event_press)
- [_event_release](#_event_release)
- [_event_release2](#_event_release2)
- [init](#init)

---

### _customEvent_CompStuff

**Tables:** `CompanionDB[*][0]`, `CompanionDB[*][3]`, `CompanionDB[*][4]`, `CompanionDB[*][5]`

```python
if "z" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory13[85], this.actor, 4, 4, 1)
    this._UIinventory13On[85] = 1
if "e" in this._TRIGGEREDtext:
    if round(save.OptionsListAccount[351]) == 1:
        this._DN1 = max(0, FirebaseStorage.getTotalBoxesOpened())
        if this._DN1 > 37:
            if FirebaseStorage.getCompanionGuarantee(0) >= 200:
                this._GenINFO[158] = 1
                this._GenINFO[159] = 1
            else:
                this._GenINFO[158] = max(0, FirebaseStorage.getCompanionGuarantee(0))
                this._GenINFO[159] = 200
            this._GenINFO[160] = 4
        elif this._DN1 > 22:
            this._GenINFO[158] = round(this._DN1 - 23)
            this._GenINFO[159] = 15
            this._GenINFO[160] = 3
        elif this._DN1 > 12:
            this._GenINFO[158] = round(this._DN1 - 13)
            this._GenINFO[159] = 10
            this._GenINFO[160] = 2
        elif this._DN1 > 4:
            this._GenINFO[158] = round(this._DN1 - 5)
            this._GenINFO[159] = 8
            this._GenINFO[160] = 1
        else:
            this._GenINFO[158] = round(this._DN1)
            this._GenINFO[159] = 5
            this._GenINFO[160] = 0
    elif this._GenINFO[194] == 1:
        this._GenINFO[158] = FirebaseStorage.getCompanionGuarantee(202)
        this._GenINFO[159] = 10
    elif this._GenINFO[194] == 2:
        this._GenINFO[158] = FirebaseStorage.getCompanionGuarantee(203)
        this._GenINFO[159] = 20
    elif this._GenINFO[194] == 3:
        this._GenINFO[158] = FirebaseStorage.getCompanionGuarantee(204)
        this._GenINFO[159] = 30
    else:
        this._GenINFO[158] = 0
        this._GenINFO[159] = 10
    if this._UIinventory13On[88] == 1 and round(save.OptionsListAccount[351]) == 1:
        removeImage(this._UIinventory13[88])
        this._UIinventory13[88].set_rotation(0)
        this._UIinventory13[88] = addImgInst("CompFood" + this._GenINFO[160] + ".png")
        GrowImgInstREAL(this._UIinventory13[88], 1, 1, 1, "OriginCentered")
        attachImageToActor(this._UIinventory13[88], this.actor, 396, 5, 1)
        this._UIinventory13[88].set_rotation(15 * Trigg("sin", 0, 1.05))
    if this._UIinventory13On[89] == 1:
        removeImage(this._UIinventory13[89])
        this._UIinventory13[89] = addImgInst("CompProg" + this._GenINFO[160] + ".png")
        if round(save.OptionsListAccount[351]) == 0:
            this._UIinventory13[89] = addImgInst("CompProg"
              + max(0, round(this._GenINFO[194]))
              + ".png")
        attachImageToActor(this._UIinventory13[89], this.actor, 197, 290, 1)
    if this._UIinventory13On[94] == 1:
        removeImage(this._UIinventory13[94])
        attachImageToActor(this._UIinventory13[94], this.actor, 520, 312, 1)
        AdjustImgInst("width", this._UIinventory13[94], -100
          * round(276 * max(0, min(1, 1 - this._GenINFO[158] / max(1, this._GenINFO[159])))))
    this._GenINFO[198][0] = FirebaseStorage.getCompanionGuarantee(202)
    this._GenINFO[198][1] = FirebaseStorage.getCompanionGuarantee(203)
    this._GenINFO[198][2] = FirebaseStorage.getCompanionGuarantee(204)
if "a" in this._TRIGGEREDtext:
    for s in range(7):
        this._DN1 = s + 86
        if this._UIinventory13On[floor(this._DN1)] == 1:
            removeImage(this._UIinventory13[floor(this._DN1)])
            this._UIinventory13On[floor(this._DN1)] = 0
    this._DN1 = 94
    if this._UIinventory13On[floor(this._DN1)] == 1:
        removeImage(this._UIinventory13[floor(this._DN1)])
        this._UIinventory13On[floor(this._DN1)] = 0
    this._DN1 = 95
    if this._UIinventory13On[floor(this._DN1)] == 1:
        removeImage(this._UIinventory13[floor(this._DN1)])
        this._UIinventory13On[floor(this._DN1)] = 0
    this._DN1 = 93
    for s in range(len(this._UIinventory13[floor(this._DN1)])):
        if this._UIinventory13On[floor(this._DN1)][s] == 1:
            removeImage(this._UIinventory13[floor(this._DN1)][s])
            this._UIinventory13On[floor(this._DN1)][s] = 0
    this._DN1 = 96
    for s in range(len(this._UIinventory13[floor(this._DN1)])):
        if this._UIinventory13On[floor(this._DN1)][s] == 1:
            removeImage(this._UIinventory13[floor(this._DN1)][s])
            this._UIinventory13On[floor(this._DN1)][s] = 0
    for s in range(44):
        this._GenINFO[138][s].disableActorDrawing()
    if this._GenINFO[133] != 4:
        this._GenINFO[174] = []
        this._GenINFO[175] = []
        this._GenINFO[176] = []
        this._GenINFO[174].push("")
        this._GenINFO[175].push("")
        this._GenINFO[174].push("")
        this._GenINFO[175].push("")
        this._GenINFO[174].push("")
        this._GenINFO[175].push("")
        this._GenINFO[176].push(0)
        this._GenINFO[176].push(0)
        this._GenINFO[173] = 0
        this._GenINFO[178] = 0
        this._GenINFO[179] = []
        this._GenINFO[180] = 0
if "b" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory13[86], this.actor, 193, 4, 1)
    this._UIinventory13On[86] = 1
    if this._GenINFO[133] == 0 or this._GenINFO[133] == 1:
        attachImageToActor(this._UIinventory13[87], this.actor, 202, 119, 1)
        this._UIinventory13[88].set_rotation(0)
        this._UIinventory13[88] = addImgInst("CompFood" + this._GenINFO[160] + ".png")
        GrowImgInstREAL(this._UIinventory13[88], 1, 1, 1, "OriginCentered")
        attachImageToActor(this._UIinventory13[88], this.actor, 396, 5, 1)
        this._UIinventory13[88].set_rotation(15 * Trigg("sin", 0, 1.05))
        this._UIinventory13[89] = addImgInst("CompProg" + this._GenINFO[160] + ".png")
        if round(save.OptionsListAccount[351]) == 0:
            this._UIinventory13[89] = addImgInst("CompProg"
              + max(0, round(this._GenINFO[194]))
              + ".png")
        attachImageToActor(this._UIinventory13[89], this.actor, 197, 290, 1)
        attachImageToActor(this._UIinventory13[90], this.actor, 679, 50, 1)
        this._UIinventory13On[87] = 1
        this._UIinventory13On[88] = 1
        this._UIinventory13On[89] = 1
        this._UIinventory13On[90] = 1
        attachImageToActor(this._UIinventory13[94], this.actor, 520, 312, 1)
        AdjustImgInst("width", this._UIinventory13[94], -100
          * round(276 * max(0, min(1, 1 - this._GenINFO[158] / max(1, this._GenINFO[159])))))
        this._UIinventory13On[94] = 1
    elif this._GenINFO[133] == 2:
        attachImageToActor(this._UIinventory13[90], this.actor, 679, 50, 1)
        this._UIinventory13On[90] = 1
        attachImageToActor(this._UIinventory13[92], this.actor, 217, 41, 1)
        this._UIinventory13On[92] = 1
    if round(save.OptionsListAccount[351]) == 0
        and (this._GenINFO[133] == 0 or this._GenINFO[133] == 1):
        if this._GenINFO[135] == 0:
            this._GenINFO[194] = -1
        this._UIinventory13[88].set_alpha(0)
        if this._GenINFO[194] == -1:
            this._UIinventory13[89].set_alpha(0)
            this._UIinventory13[94].set_alpha(0)
        else:
            this._UIinventory13[89].set_alpha(1)
            this._UIinventory13[94].set_alpha(1)
        attachImageToActor(this._UIinventory13[96][0], this.actor, 200, 25, 1)
        this._UIinventory13On[96][0] = 1
        attachImageToActor(this._UIinventory13[96][1], this.actor, 319, 25, 1)
        this._UIinventory13On[96][1] = 1
        attachImageToActor(this._UIinventory13[96][2], this.actor, 438, 25, 1)
        this._UIinventory13On[96][2] = 1
        attachImageToActor(this._UIinventory13[96][3], this.actor, 557, 25, 1)
        this._UIinventory13On[96][3] = 1
        for index in range(4):
            this._UIinventory13[96][round(index
              + 4)] = addImgInst("CompFood"
              + index + ".png")
            GrowImgInstREAL(this._UIinventory13[96][round(index
              + 4)], 1, 1, 1, "OriginCentered")
            attachImageToActor(this._UIinventory13[96][round(index
              + 4)], this.actor, round(197
              + 119 * index), 10, 1)
            AdjustImgInst("height", this._UIinventory13[96][round(index + 4)], 50)
            AdjustImgInst("width", this._UIinventory13[96][round(index + 4)], 50)
            this._UIinventory13On[96][round(index + 4)] = 1
        attachImageToActor(this._UIinventory13[96][8], this.actor, 202, 25, 1)
        if this._GenINFO[135] == 0:
            this._UIinventory13[96][8].set_alpha(0)
        else:
            this._UIinventory13[96][0].set_alpha(0)
            this._UIinventory13[96][1].set_alpha(0)
            this._UIinventory13[96][2].set_alpha(0)
            this._UIinventory13[96][3].set_alpha(0)
            this._UIinventory13[96][4].set_alpha(0)
            this._UIinventory13[96][5].set_alpha(0)
            this._UIinventory13[96][6].set_alpha(0)
            this._UIinventory13[96][7].set_alpha(0)
        this._UIinventory13On[96][8] = 1
    if this._GenINFO[133] == 0:
        for index2 in range(floor(PetSetInfo(999, 7))):
            this._GenINFO[138][index2].setAnimation(str(CustomLists.CompanionDB[floor(index2
              + PetSetInfo(999, 0))][0]))
            this._GenINFO[138][index2].ActorEvents_1._MonsterType = str(CustomLists.CompanionDB[floor(index2
              + PetSetInfo(999, 0))][0])
            temp = save.MonsterDefinitionsGET
            o = this._GenINFO[138][index2].ActorEvents_1._MonsterType
            this._GenINFO[138][index2].ActorEvents_1._DeathFrame = temp[o].DeathFrame
            temp = save.MonsterDefinitionsGET
            g = temp[this._GenINFO[138][index2].ActorEvents_1._MonsterType].MovingFrame
            this._GenINFO[138][index2].ActorEvents_1._MovingFrame = g
            this._GenINFO[138][index2].enableActorDrawing()
            this._GenINFO[138][index2].setX(round(214
              + 77 * (index2 - 6 * floor(index2 / 6))
              + CustomLists.CompanionDB[floor(index2 + PetSetInfo(999, 0))][5]))
            this._GenINFO[138][index2].setY(round(151
              + 66 * floor(index2 / 6) + CustomLists.CompanionDB[floor(index2
              + PetSetInfo(999, 0))][3]))
    this._GenINFO[138][12].setAnimation(str(CustomLists.CompanionDB[floor(this._GenINFO[134]
      + PetSetInfo(999, 0))][0]))
    this._GenINFO[138][12].ActorEvents_1._MonsterType = str(CustomLists.CompanionDB[floor(this._GenINFO[134]
      + PetSetInfo(999, 0))][0])
    temp = save.MonsterDefinitionsGET
    temp = temp[this._GenINFO[138][12].ActorEvents_1._MonsterType].DeathFrame
    this._GenINFO[138][12].ActorEvents_1._DeathFrame = temp
    temp = save.MonsterDefinitionsGET
    temp = temp[this._GenINFO[138][12].ActorEvents_1._MonsterType].MovingFrame
    this._GenINFO[138][12].ActorEvents_1._MovingFrame = temp
    this._GenINFO[138][12].enableActorDrawing()
    this._GenINFO[138][12].setX(776)
    this._GenINFO[138][12].setY(round(152
      + CustomLists.CompanionDB[floor(this._GenINFO[134] + PetSetInfo(999, 0))][4]))
    this._GenINFO[138][12].growTo(3, 3, 0, Easing.linear)
if "c" in this._TRIGGEREDtext:
    if null != FirebaseStorage.getCompanionInfoMe():
        this._GenINFO[143] = max(ceil((len(FirebaseStorage.getCompanionInfoMe()) - 24)
          / 8), 0)
    if this._UIinventory13On[86] == 0:
        attachImageToActor(this._UIinventory13[86], this.actor, 193, 4, 1)
        this._UIinventory13On[86] = 1
        attachImageToActor(this._UIinventory13[91], this.actor, 205, 66, 1)
        this._UIinventory13On[91] = 1
    this._DL2 = FirebaseStorage.getCompanionInfoMe()
    if null == this._DL2:
        this._DL2 = []
    if this._GenINFO[173] == 1 and this._GenINFO[133] == 4:
        this._DL2 = this._GenINFO[179]
    this._DL1 = []
    r = len(this._DL2)
    for s in range(r):
        this._DL1.push(str(this._DL2[s]).split(","))
    i = 0
    while i < 24:
        s = [i++]
        this._DN1 = s[0] + 8 * this._GenINFO[139]
        if this._DN1 < len(this._DL1):
            temp = this._GenINFO[138]
            o = 13 + s[0]
            temp[o].ActorEvents_1._MonsterType = str(CustomLists.CompanionDB[floor(this._DL1[floor(this._DN1)][0])][0])
            r = this._GenINFO[138]
            g = 13 + s[0]
            temp = save.MonsterDefinitionsGET
            temp = temp[this._GenINFO[138][13
              + s[0]].ActorEvents_1._MonsterType].DeathFrame
            r[g].ActorEvents_1._DeathFrame = temp
            r = this._GenINFO[138]
            g = 13 + s[0]
            temp = save.MonsterDefinitionsGET
            temp = temp[this._GenINFO[138][13
              + s[0]].ActorEvents_1._MonsterType].MovingFrame
            r[g].ActorEvents_1._MovingFrame = temp
            if this._GenINFO[144] != 0:
                if this._GenINFO[138][s[0] + 13].getAnimation() == CustomLists.CompanionDB[floor(this._DL1[floor(this._DN1)][0])][0]:
                    this._GenINFO[138][s[0] + 13].enableActorDrawing()
                else:
                    runLater(10, this.actor) with t = s:
                        this._GenINFO[138][t[0] + 13].enableActorDrawing()
            this._GenINFO[138][s[0] + 13].setAnimation(str(CustomLists.CompanionDB[floor(this._DL1[floor(this._DN1)][0])][0]))
            this._GenINFO[138][s[0] + 13].setX(229
              + (89 * (s[0] - 8 * floor(s[0] / 8))
              + CustomLists.CompanionDB[floor(this._DL1[floor(this._DN1)][0])][5]))
            this._GenINFO[138][s[0] + 13].setY(88
              + (84 * floor(s[0] / 8) + CustomLists.CompanionDB[floor(this._DL1[floor(this._DN1)][0])][3]))
    if this._GenINFO[133] == 4:
        this._TRIGGEREDtext += "f"
if "d" in this._TRIGGEREDtext:
    this._DL1 = FirebaseStorage.getCompanionInfoMe()
    if null != this._DL1:
        for index3 in range(len(this._DL1)):
            if this._GenINFO[154] == this._DL1[index3]:
                this._GenINFO[156] = index3
if "f" in this._TRIGGEREDtext:
    if this._UIinventory13On[95] == 0:
        attachImageToActor(this._UIinventory13[95], this.actor, 87, 341, 1)
        this._UIinventory13On[95] = 1
    i = 0
    while i < 6:
        s = [i++]
        this._GenINFO[138][s[0] + 38].disableActorDrawing()
        this._DN7 = -1
        if s[0] < 3:
            if "" != this._GenINFO[174][s[0]]:
                this._DN7 = str(this._GenINFO[174][s[0]]).split(",")[0]
        elif "" != this._GenINFO[175][s[0] - 3]:
            this._DN7 = str(this._GenINFO[175][s[0] - 3]).split(",")[0]
        if this._DN7 != -1:
            temp = this._GenINFO[138]
            o = 38 + s[0]
            temp[o].ActorEvents_1._MonsterType = str(CustomLists.CompanionDB[floor(this._DN7)][0])
            r = this._GenINFO[138]
            g = 38 + s[0]
            temp = save.MonsterDefinitionsGET
            temp = temp[this._GenINFO[138][38
              + s[0]].ActorEvents_1._MonsterType].DeathFrame
            r[g].ActorEvents_1._DeathFrame = temp
            r = this._GenINFO[138]
            g = 38 + s[0]
            temp = save.MonsterDefinitionsGET
            temp = temp[this._GenINFO[138][38
              + s[0]].ActorEvents_1._MonsterType].MovingFrame
            r[g].ActorEvents_1._MovingFrame = temp
            if this._GenINFO[138][s[0] + 38].getAnimation() == CustomLists.CompanionDB[floor(this._DN7)][0]:
                this._GenINFO[138][s[0] + 38].enableActorDrawing()
            else:
                runLater(10, this.actor) with t = s:
                    this._GenINFO[138][t[0] + 38].enableActorDrawing()
            this._GenINFO[138][s[0] + 38].setAnimation(str(CustomLists.CompanionDB[floor(this._DN7)][0]))
            this._GenINFO[138][s[0] + 38].setX(112
              + (470 * floor(s[0] / 3) + 107
              * (s[0] - 3 * floor(s[0] / 3))
              + CustomLists.CompanionDB[floor(this._DN7)][5]))
            this._GenINFO[138][s[0] + 38].setY(403
              + CustomLists.CompanionDB[floor(this._DN7)][3])
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `PetSetInfo`, `Trigg`, `addImgInst`, `disableActorDrawing`, `enableActorDrawing`, `getAnimation`, `growTo`, `push`, `setAnimation`, `setX`, `setY`, `set_alpha`, `set_rotation`, `split`  
**Reads:** `CustomLists`, `MonsterDefinitionsGET`, `OptionsListAccount`  

### _customEvent_Divinity

**Tables:** `GodsInfo[*][10]`, `GodsInfo[*][11]`, `GodsInfo[*][12]`, `GodsInfo[*][8]`, `GodsInfo[*][9]`, `SlabItemSort`

```python
GodsInfo_entry = CustomLists.GodsInfo[floor(max(0, this._GenINFO[82]))][12]
if "a" in this._TRIGGEREDtext:
    for index in range(10):
        this._DN1 = index + 46
        if this._DN1 in (50, 54, 999, 999):
            if this._UIinventory13On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory13[floor(this._DN1)])
                this._UIinventory13On[floor(this._DN1)] = 0
        else:
            for index2 in range(len(this._UIinventory13[floor(this._DN1)])):
                if this._UIinventory13On[floor(this._DN1)][index2] == 1:
                    removeImage(this._UIinventory13[floor(this._DN1)][index2])
                    this._UIinventory13On[floor(this._DN1)][index2] = 0
    clearFiltersForImage(this._UIinventory13[47][0])
    clearFiltersForImage(this._UIinventory13[47][1])
    clearFiltersForImage(this._UIinventory13[47][2])
    clearFiltersForImage(this._UIinventory13[48][0])
    clearFiltersForImage(this._UIinventory13[48][1])
    clearFiltersForImage(this._UIinventory13[48][2])
if "e" in this._TRIGGEREDtext:
    for index3 in range(3):
        attachImageToActor(this._UIinventory13[47][index3], this.actor, round(-77
          * floor((index3 + 1) / 2) + 187
          * floor(index3 / 2) + 80 + this._GenINFO[74]), round(104
          + floor((index3 + 1) / 2) + this._GenINFO[75]), 1)
        this._UIinventory13On[47][index3] = 1
    if not (this._GenINFO[76] != 1 and this._GenINFO[76] != 2):
        setFilterForImage(
            this._UIinventory13[47][0],
            createBrightnessFilter(-40)
        )
    if this._GenINFO[76] != 1:
        setFilterForImage(
            this._UIinventory13[47][1],
            createBrightnessFilter(-40)
        )
    if this._GenINFO[76] != 2:
        setFilterForImage(
            this._UIinventory13[47][2],
            createBrightnessFilter(-40)
        )
    attachImageToActor(this._UIinventory13[54], this.actor, round(32
      + this._GenINFO[74]), round(139
      + this._GenINFO[75]), 1)
    this._UIinventory13On[54] = 1
if "b" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory13[48][0], this.actor, round(-10
      + this._GenINFO[74]), round(-9
      + this._GenINFO[75]), 1)
    this._UIinventory13On[48][0] = 1
    this._UIinventory13[49][0] = addImgInst("DivOff" + save.Divinity[26] + ".png")
    attachImageToActor(this._UIinventory13[49][0], this.actor, round(-2
      + this._GenINFO[74]), round(12
      + this._GenINFO[75]), 1)
    this._UIinventory13On[49][0] = 1
    this._UIinventory13[49][1] = addImgInst("DivOff" + save.Divinity[27] + ".png")
    attachImageToActor(this._UIinventory13[49][1], this.actor, round(87
      + this._GenINFO[74]), round(12
      + this._GenINFO[75]), 1)
    this._UIinventory13On[49][1] = 1
    if save.Divinity[25] < 10:
        this._UIinventory13[50] = addImgInst("DivGod" + save.Divinity[25] + ".png")
    else:
        this._UIinventory13[50] = addImgInst("Blank.png")
    attachImageToActor(this._UIinventory13[50], this.actor, round(169
      + this._GenINFO[74]), round(this._GenINFO[75]), 1)
    setFilterForImage(
        this._UIinventory13[50],
        createBrightnessFilter(-87)
    )
    this._UIinventory13On[50] = 1
if "c" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory13[48][0], this.actor, round(-98
      + this._GenINFO[74]), round(-9
      + this._GenINFO[75]), 1)
    this._UIinventory13On[48][0] = 1
    attachImageToActor(this._UIinventory13[48][1], this.actor, round(194
      + this._GenINFO[74]), round(-9
      + this._GenINFO[75]), 1)
    this._UIinventory13On[48][1] = 1
    runLater(50, this.actor):
        setFilterForImage(
            this._UIinventory13[48][0],
            createHueFilter(-62)
        )
        setFilterForImage(
            this._UIinventory13[48][1],
            createHueFilter(-62)
        )
if "d" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory13[48][0], this.actor, round(-169
      + this._GenINFO[74]), round(-9
      + this._GenINFO[75]), 1)
    this._UIinventory13On[48][0] = 1
    attachImageToActor(this._UIinventory13[48][1], this.actor, round(123
      + this._GenINFO[74]), round(-9
      + this._GenINFO[75]), 1)
    this._UIinventory13On[48][1] = 1
    attachImageToActor(this._UIinventory13[48][2], this.actor, round(298
      + this._GenINFO[74]), round(23
      + this._GenINFO[75]), 1)
    this._UIinventory13On[48][2] = 1
    runLater(50, this.actor):
        setFilterForImage(
            this._UIinventory13[48][0],
            createHueFilter(145)
        )
        setFilterForImage(
            this._UIinventory13[48][1],
            createHueFilter(145)
        )
        setFilterForImage(
            this._UIinventory13[48][2],
            createHueFilter(145)
        )
    this._DRI = 0
    for s in range(len(save.GetPlayersUsernames)):
        attachImageToActor(this._UIinventory13[round(51
          + this._DRI)][s], this.actor, round(-152
          + this._GenINFO[74] + 87 * (s - 3 * floor(s / 3))
          + 11 * (1 - this._DRI)), round(23
          * floor(s / 3) - 1 + this._GenINFO[75]
          + 18 * (1 - this._DRI)), 1)
        this._UIinventory13On[round(51 + this._DRI)][s] = 1
    this._DRI = 1
    for s in range(len(save.GetPlayersUsernames)):
        attachImageToActor(this._UIinventory13[round(51
          + this._DRI)][s], this.actor, round(-152
          + this._GenINFO[74] + 87 * (s - 3 * floor(s / 3))
          + 11 * (1 - this._DRI)), round(23
          * floor(s / 3) - 1 + this._GenINFO[75]
          + 18 * (1 - this._DRI)), 1)
        this._UIinventory13On[round(51 + this._DRI)][s] = 1
    this._DN1 = 0
    this._DN1 = (this._DN1 += Divinity("DivPTSPerHr", 0, 0))
      + Divinity("DivPTSPerHr", 1, 0)
    this._DN1 = (this._DN1 += Divinity("DivPTSPerHr", 2, 0))
      + Divinity("DivPTSPerHr", 3, 0)
    this._DN1 = (this._DN1 += Divinity("DivPTSPerHr", 4, 0))
      + Divinity("DivPTSPerHr", 5, 0)
    this._DN1 = (this._DN1 += Divinity("DivPTSPerHr", 6, 0))
      + Divinity("DivPTSPerHr", 7, 0)
    this._DN1 = (this._DN1 += Divinity("DivPTSPerHr", 8, 0))
      + Divinity("DivPTSPerHr", 9, 0)
    this._DN1 = (this._DN1 += Divinity("DivPTSPerHr", 10, 0))
      + Divinity("DivPTSPerHr", 11, 0)
    this._DT = str(CommaNotation(this._DN1))
    if this._DN1 > 10000000000000000:
        this._DT = CommaNotation(this._DN1 / 1000000000000000) + "Q"
    elif this._DN1 > 9999999999999.9:
        this._DT = CommaNotation(this._DN1 / 1000000000000) + "T"
    elif this._DN1 > 9999999999.9:
        this._DT = CommaNotation(this._DN1 / 1000000000) + "B"
    elif this._DN1 > 9999999.9:
        this._DT = CommaNotation(this._DN1 / 1000000) + "M"
    this._DN1 = 42
    this._DL1 = []
    this._DL2 = []
    for i in range(len(this._DT)):
        if "," == this._DT.charAt(i):
            this._DL1.push(addImgInst("z_c.png"))
            this._DN1 += 8
        elif "M" == this._DT.charAt(i):
            this._DL1.push(addImgInst("z_m.png"))
            this._DN1 += 60
        elif "B" == this._DT.charAt(i):
            this._DL1.push(addImgInst("z_b.png"))
            this._DN1 += 55
        elif "T" == this._DT.charAt(i):
            this._DL1.push(addImgInst("z_t.png"))
            this._DN1 += 60
        elif "Q" == this._DT.charAt(i):
            this._DL1.push(addImgInst("z_q.png"))
            this._DN1 += 60
        else:
            this._DL1.push(addImgInst("z_" + this._DT.charAt(i) + ".png"))
            this._DN1 += 19
        this._DL2.push(0)
    this._UIinventory13[53] = this._DL1
    this._UIinventory13On[53] = this._DL2
    this._DN2 = 0
    for i in range(len(this._UIinventory13[53])):
        attachImageToActor(this._UIinventory13[53][i], this.actor, round(385
          - this._DN1 / 2 + this._DN2
          + this._GenINFO[74]), round(44
          + this._GenINFO[75]), 1)
        this._UIinventory13On[53][i] = 1
        if "," == this._DT.charAt(i):
            this._DN2 += 8
        elif "M" == this._DT.charAt(i)
            or "B" == this._DT.charAt(i)
            or "T" == this._DT.charAt(i)
            or "Q" == this._DT.charAt(i):
            this._DN2 += 60
        else:
            this._DN2 += 19
    this._GenINFO[78] = 387 - this._DN1 / 2 + this._DN2
if "f" in this._TRIGGEREDtext:
    for i in range(len(this._UIinventory13[46])):
        if this._UIinventory13On[46][i] == 1:
            removeImage(this._UIinventory13[46][i])
            this._UIinventory13On[46][i] = 0
    this._DT = str(CommaNotation(this._DivPts))
    if this._DivPts > 100000000000000000000:
        this._DT = CommaNotation(this._DivPts / 1000000000000000) + "Q"
    elif this._DivPts > 100000000000000000:
        this._DT = CommaNotation(this._DivPts / 1000000000000) + "T"
    elif this._DivPts > 99999999999:
        this._DT = CommaNotation(this._DivPts / 1000000000) + "B"
    elif this._DivPts > 99999999:
        this._DT = CommaNotation(this._DivPts / 1000000) + "M"
    this._DN1 = 0
    this._DL1 = []
    this._DL2 = []
    for i in range(len(this._DT)):
        if "," == this._DT.charAt(i):
            this._DL1.push(addImgInst("z_c.png"))
            this._DN1 += 8
        elif "M" == this._DT.charAt(i):
            this._DL1.push(addImgInst("z_m.png"))
            this._DN1 += 60
        elif "B" == this._DT.charAt(i):
            this._DL1.push(addImgInst("z_b.png"))
            this._DN1 += 55
        elif "T" == this._DT.charAt(i):
            this._DL1.push(addImgInst("z_t.png"))
            this._DN1 += 60
        elif "Q" == this._DT.charAt(i):
            this._DL1.push(addImgInst("z_q.png"))
            this._DN1 += 60
        else:
            this._DL1.push(addImgInst("z_" + this._DT.charAt(i) + ".png"))
            this._DN1 += 19
        this._DL2.push(0)
    this._UIinventory13[46] = this._DL1
    this._UIinventory13On[46] = this._DL2
    this._DN2 = 0
    for i in range(len(this._UIinventory13[46])):
        attachImageToActor(this._UIinventory13[46][i], this.actor, round(133
          - this._DN1 / 2 + this._DN2
          + this._GenINFO[74]), round(146
          + this._GenINFO[75]), 1)
        this._UIinventory13On[46][i] = 1
        if "," == this._DT.charAt(i):
            this._DN2 += 8
        else:
            this._DN2 += 19
if "g" in this._TRIGGEREDtext:
    for index4 in range(10):
        if save.Divinity[25] > index4 and this._UIinventory13On[56][index4] == 0:
            GrowImgInstREAL(this._UIinventory13[56][index4], 0, 0, 1, "OriginBotCenter")
            this._UIinventory13On[56][index4] = 1
            attachImageToActor(
                this._UIinventory13[56][index4],
                save.OriginPixelActor[6],
                round(82 + CustomLists.GodsInfo[index4][8]),
                round(400 + CustomLists.GodsInfo[index4][9]), 1
            )
            GrowImgInstREAL(this._UIinventory13[56][index4], 1, 1, 1, "RepositionImgInst_BotCenter")
            AdjustImgInst("width", this._UIinventory13[56][index4], 0)
            AdjustImgInst("height", this._UIinventory13[56][index4], 0)
            GrowImgInstREAL(this._UIinventory13[56][index4], 200, 200, 1, "Bounce Out")
if "h" in this._TRIGGEREDtext:
    this._DN1 = 57
    if this._UIinventory13On[floor(this._DN1)] == 1:
        removeImage(this._UIinventory13[floor(this._DN1)])
        this._UIinventory13On[floor(this._DN1)] = 0
        clearFiltersForImage(this._UIinventory13[floor(this._DN1)])
if "i" in this._TRIGGEREDtext:
    this._GenINFO[85] = 1
    runLater(50, this.actor):
        this._GenINFO[85] = 0
        if this._UIinventory13On[57] == 0 and this._GenINFO[82] >= 0:
            attachImageToActor(
                this._UIinventory13[57], this.actor,
                round(CustomLists.GodsInfo[floor(this._GenINFO[82])][10]),
                round(CustomLists.GodsInfo[floor(this._GenINFO[82])][11]), 1
            )
            if GodsInfo_entry == 999:
                setFilterForImage(
                    this._UIinventory13[57],
                    createGrayscaleFilter()
                )
            elif GodsInfo_entry == 555:
                setFilterForImage(
                    this._UIinventory13[57],
                    createSaturationFilter(0)
                )
            else:
                setFilterForImage(
                    this._UIinventory13[57],
                    createHueFilter(GodsInfo_entry)
                )
            this._UIinventory13On[57] = 1
if "j" in this._TRIGGEREDtext:
    for index5 in range(4):
        this._DN1 = index5 + 58
        if this._DN1 in (999, 999, 999, 999):
            if this._UIinventory13On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory13[floor(this._DN1)])
                this._UIinventory13On[floor(this._DN1)] = 0
        else:
            for index6 in range(len(this._UIinventory13[floor(this._DN1)])):
                if this._UIinventory13On[floor(this._DN1)][index6] == 1:
                    removeImage(this._UIinventory13[floor(this._DN1)][index6])
                    this._UIinventory13On[floor(this._DN1)][index6] = 0
    clearFiltersForImage(this._UIinventory13[47][0])
    clearFiltersForImage(this._UIinventory13[47][1])
    clearFiltersForImage(this._UIinventory13[47][2])
    clearFiltersForImage(this._UIinventory13[48][0])
    clearFiltersForImage(this._UIinventory13[48][1])
    clearFiltersForImage(this._UIinventory13[48][2])
if "k" in this._TRIGGEREDtext:
    if len(this._UIinventory13[61]) < 100:
        this._UIinventory13[61] = []
        for index7 in range(176):
            this._UIinventory13[61].push(addImgInst("ChatPopup9.png"))
            this._UIinventory13On[61].push(0)
    for i in range(176):
        attachImageToActor(this._UIinventory13[61][i], this.actor, round(70
          + 50 * (i - 16 * floor(i / 16))), round(20
          + 40 * floor(i / 16)), 1)
        this._UIinventory13On[61][i] = 1
    this._DRI = 0
    for s in range(len(save.GetPlayersUsernames)):
        attachImageToActor(this._UIinventory13[round(58
          + this._DRI)][s], this.actor, round(123
          + 22 * (1 - this._DRI) + 225
          * (s - 3 * floor(s / 3))), round(41
          + 36 * (1 - this._DRI) + 97
          * floor(s / 3)), 1)
        this._UIinventory13On[round(58 + this._DRI)][s] = 1
    this._DRI = 1
    for s in range(len(save.GetPlayersUsernames)):
        attachImageToActor(this._UIinventory13[round(58
          + this._DRI)][s], this.actor, round(123
          + 22 * (1 - this._DRI) + 225
          * (s - 3 * floor(s / 3))), round(41
          + 36 * (1 - this._DRI) + 97
          * floor(s / 3)), 1)
        this._UIinventory13On[round(58 + this._DRI)][s] = 1
    for i in range(len(save.GetPlayersUsernames)): # walks save.Divinity[12..11 + len(save.GetPlayersUsernames)]
        if save.Divinity[12 + i] > -0.1:
            this._UIinventory13[60][i] = addImgInst("DivGod"
              + save.Divinity[12 + i] + ".png")
            attachImageToActor(this._UIinventory13[60][i], this.actor, round(193
              + 225 * (i - 3 * floor(i / 3))), round(22
              + 97 * floor(i / 3)), 1)
            this._UIinventory13On[60][i] = 1
if "l" in this._TRIGGEREDtext:
    for i in range(4):
        this._DN1 = i + 64
        if this._DN1 in (64, 66, 999, 999):
            if this._UIinventory13On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory13[floor(this._DN1)])
                this._UIinventory13On[floor(this._DN1)] = 0
        else:
            for index8 in range(len(this._UIinventory13[floor(this._DN1)])):
                if this._UIinventory13On[floor(this._DN1)][index8] == 1:
                    removeImage(this._UIinventory13[floor(this._DN1)][index8])
                    this._UIinventory13On[floor(this._DN1)][index8] = 0
    this._DN1 = 98
    for i in range(len(this._UIinventory13[floor(this._DN1)])):
        if this._UIinventory13On[floor(this._DN1)][i] == 1:
            removeImage(this._UIinventory13[floor(this._DN1)][i])
            this._UIinventory13On[floor(this._DN1)][i] = 0
if "m" in this._TRIGGEREDtext:
    if len(this._GenINFO[96]) == 0:
        this._DL1 = []
        this._GenINFO[96] = CustomLists.SlabItemSort
    this._GenINFO[98] = ceil((len(this._GenINFO[96]) - 105) / 15) + 2
    attachImageToActor(this._UIinventory13[64], this.actor, round(this._GenINFO[94]), round(this._GenINFO[95]), 1)
    this._UIinventory13On[64] = 1
    attachImageToActor(this._UIinventory13[66], this.actor, round(this._GenINFO[94]
      + 754), round(this._GenINFO[95]
      + (104 + this._GenINFO[91])), 1)
    this._UIinventory13On[66] = 1
    this._DL1 = []
    this._DL1.push(Sailing("ArtifactBonus", 2, 0))
    this._DL1.push(Sailing("ArtifactBonus", 10, 0))
    this._DL1.push(Sailing("ArtifactBonus", 18, 0))
    this._DL1.push(Sailing("ArtifactBonus", 20, 0))
    this._DL1.push(Sailing("SlabboBonus", 4, 0))
    this._DL1.push(Sailing("SlabboBonus", 5, 0))
    this._DL1.push(Sailing("SlabboBonus", 6, 0))
    this._DL1.push(Sailing("SlabboBonus", 7, 0))
    this._GenINFO[101] = this._DL1
    for index9 in range(6):
        if this._GenINFO[101][index9] > 0:
            attachImageToActor(this._UIinventory13[67][index9], this.actor, round(this._GenINFO[94]
              + 147 + 142 * floor(index9 / 2)), round(this._GenINFO[95]
              + 46 + 27 * (index9 - 2 * floor(index9 / 2))), 1)
            this._UIinventory13On[67][index9] = 1
    this._TRIGGEREDtext += "n"
if "n" in this._TRIGGEREDtext:
    this._DN1 = 65
    for i in range(len(this._UIinventory13On[floor(this._DN1)])):
        if this._UIinventory13On[floor(this._DN1)][i] == 1:
            removeImage(this._UIinventory13[floor(this._DN1)][i])
            this._UIinventory13On[floor(this._DN1)][i] = 0
    this._UIinventory13[65] = []
    this._UIinventory13On[65] = []
    this._DN1 = 98
    for i in range(len(this._UIinventory13On[floor(this._DN1)])):
        if this._UIinventory13On[floor(this._DN1)][i] == 1:
            removeImage(this._UIinventory13[floor(this._DN1)][i])
            this._UIinventory13On[floor(this._DN1)][i] = 0
    this._UIinventory13[98] = []
    this._UIinventory13On[98] = []
    t = 0
    while t < 120:
        i = t
        t += 1
        if i + 15 * floor(this._GenINFO[92]) >= len(this._GenINFO[96]):
            this._UIinventory13[65].push(addImgInst("Blank.png"))
            this._UIinventory13[98].push(addImgInst("Blank.png"))
        elif this._GenINFO[96][i + 15 * floor(this._GenINFO[92])] in save.Cards[1]:
            if "ObolPinkCons" == this._GenINFO[96][i + 15 * floor(this._GenINFO[92])]:
                this._UIinventory13[65].push(addImgInst("ObolPinkCons_x1.png"))
            else:
                this._UIinventory13[65].push(addImgInst(this._GenINFO[96][i
                  + 15 * floor(this._GenINFO[92])]
                  + "_x1.png"))
            if this._GenINFO[96][i + 15 * floor(this._GenINFO[92])] in save.GreenStacks:
                this._UIinventory13[98].push(addImgInst("GreenSymbol.png"))
            else:
                this._UIinventory13[98].push(addImgInst("Blank.png"))
        else:
            this._UIinventory13[65].push(addImgInst("SlabHole.png"))
            this._UIinventory13[98].push(addImgInst("Blank.png"))
        attachImageToActor(this._UIinventory13[65][i], this.actor, round(this._GenINFO[94]
          + 26 + 48 * (i - 15 * floor(i / 15))), round(this._GenINFO[95]
          + 109 + 50 * floor(i / 15)), 1)
        this._UIinventory13On[65].push(1)
        attachImageToActor(this._UIinventory13[98][i], this.actor, round(this._GenINFO[94]
          + 26 + 48 * (i - 15 * floor(i / 15))), round(this._GenINFO[95]
          + 101 + 50 * floor(i / 15)), 1)
        this._UIinventory13On[98].push(1)
    this._TRIGGEREDtext += "o"
if "o" in this._TRIGGEREDtext:
    setYForImage(this._UIinventory13[66], 108 + this._GenINFO[91])
    for index10 in range(120):
        this._DN1 = round(this._GenINFO[95]
          + 109 + (50 * floor(index10 / 15)
          - 50 * (this._GenINFO[92] - floor(this._GenINFO[92]))))
        if this._DN1 < 112:
            this._UIinventory13[65][index10].set_alpha(max(0, 100
              - 3 * (112 - this._DN1)) / 100)
            this._UIinventory13[98][index10].set_alpha(max(0, 100
              - 3 * (112 - this._DN1)) / 100)
        elif this._DN1 > 413:
            this._UIinventory13[65][index10].set_alpha(max(0, 100
              - 3 * (this._DN1 - 413)) / 100)
            this._UIinventory13[98][index10].set_alpha(max(0, 100
              - 3 * (this._DN1 - 413)) / 100)
        else:
            this._UIinventory13[65][index10].set_alpha(1)
            this._UIinventory13[98][index10].set_alpha(1)
        if save.OptionsListAccount[600] == 1:
            this._UIinventory13[98][index10].set_alpha(0)
        setYForImage(this._UIinventory13[65][index10], max(112, min(413, this._DN1)))
        setYForImage(this._UIinventory13[98][index10], max(112, min(413, this._DN1))
          - 8)
if "p" in this._TRIGGEREDtext:
    this._DN1 = 68
    if this._DN1 in (68, 999, 999, 999):
        if this._UIinventory13On[floor(this._DN1)] == 1:
            removeImage(this._UIinventory13[floor(this._DN1)])
            this._UIinventory13On[floor(this._DN1)] = 0
    else:
        for index11 in range(len(this._UIinventory13[floor(this._DN1)])):
            if this._UIinventory13On[floor(this._DN1)][index11] == 1:
                removeImage(this._UIinventory13[floor(this._DN1)][index11])
                this._UIinventory13On[floor(this._DN1)][index11] = 0
    this._DN1 = 69
    if this._DN1 in (68, 999, 999, 999):
        if this._UIinventory13On[floor(this._DN1)] == 1:
            removeImage(this._UIinventory13[floor(this._DN1)])
            this._UIinventory13On[floor(this._DN1)] = 0
    else:
        for index12 in range(len(this._UIinventory13[floor(this._DN1)])):
            if this._UIinventory13On[floor(this._DN1)][index12] == 1:
                removeImage(this._UIinventory13[floor(this._DN1)][index12])
                this._UIinventory13On[floor(this._DN1)][index12] = 0
if "q" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory13[68], this.actor, round(this._GenINFO[103]), round(this._GenINFO[104]), 1)
    this._UIinventory13On[68] = 1
    attachImageToActor(this._UIinventory13[69][1], this.actor, round(this._GenINFO[103]
      + 19), round(this._GenINFO[104]
      + 43), 1)
    this._UIinventory13On[69][0] = 1
    attachImageToActor(this._UIinventory13[69][0], this.actor, round(this._GenINFO[103]
      + 19 + 106), round(this._GenINFO[104]
      + 43), 1)
    this._UIinventory13On[69][1] = 1
```

**Uses:** `AdjustImgInst`, `CommaNotation`, `Divinity`, `GrowImgInstREAL`, `Sailing`, `addImgInst`, `charAt`, `push`, `set_alpha`  
**Reads:** `Cards`, `CustomLists`, `Divinity`, `GetPlayersUsernames`, `GreenStacks`, `OptionsListAccount`, `OriginPixelActor`  

### _customEvent_GardenETC

**Tables:** `ArtifactInfo`, `GamingPalette[*][0]`, `GamingPalette[*][1]`, `GamingPalette[*][2]`

```python
if "z" in this._TRIGGEREDtext:
    TaskProgress(4, 3, "add", 1)
    this._DRI = StringTools.replace(this._TRIGGEREDtext, "z", "")
    if save.GamingSprout[floor(this._DRI)][1] == 3:
        Reg_ach_add_status(299, 1)
    if save.GamingSprout[floor(this._DRI)][1] == 6:
        Reg_ach_add_status(298, 1)
    if save.GamingSprout[floor(this._DRI)][1] == 9:
        Reg_ach_add_status(297, 1)
    this._DN1 = GamingStatType("SproutValueTOTAL", this._DRI, 0)
    save.Gaming[0] += this._DN1
    this._DL1 = []
    this._DL1.push(this._DN1)
    this._DL1.push(0)
    this._DL1.push(save.GamingSprout[floor(this._DRI)][4] + 22)
    this._DL1.push(save.GamingSprout[floor(this._DRI)][5] - 25)
    this._DL1.push(0)
    this._GenINFO[39].push(this._DL1)
    if save.GamingSprout[floor(this._DRI)][1] == 2:
        this._DN1 *= 0
    elif save.GamingSprout[floor(this._DRI)][1] == 5:
        this._DN1 *= 2.5
    elif save.GamingSprout[floor(this._DRI)][1] == 7:
        this._DN1 *= 0.428
    if this._DN1 > 0:
        giveEXP(
            15, (pow(this._DN1, 0.5) + 10 * getLOG(this._DN1))
            * SkillStats("AllSkillxpMULTI")
            * (1 + GamingStatType("GamingExpPCT", 0, 0) / 100)
        )
    if save.Lv0[15] >= GamingStatType("LVreq", 1, 0):
        this._DN1 = 1
        for n in range(4):
            if not (randomFloat() < 0.5 and save.GamingSprout[floor(this._DRI)][3] > n):
                break
            this._DN1 = floor(2 + (1.5 * n + randomInt(0, 1)))
        for n in range(floor(this._DN1)):
            save.Gaming[5] += 1
            if save.Gaming[4] < 8:
                this._DL1 = []
                this._DL1.push(randomInt(-20, 200))
                this._DL1.push(0)
                this._DL1.push(save.GamingSprout[floor(this._DRI)][4])
                this._DL1.push(save.GamingSprout[floor(this._DRI)][5] + 5)
                this._DL1.push(1)
                this._GenINFO[39].push(this._DL1)
    if save.GamingSprout[floor(this._DRI)][1] == 4:
        this._GenINFO[37] = GamingStatType("SproutGrowthTime", 0, 0)
            * (1 / GamingStatType("SproutGrowthCHANCE", -1, 0)) * 2
            * (save.GamingSprout[floor(this._DRI)][3] + 0.5) + this._GenINFO[37]
        for index in range(floor(GamingStatType("SproutCapacity", 0, 0))): # walks save.GamingSprout[0..floor(GamingStatType("SproutCapacity", 0, 0)) - 1]
            if save.GamingSprout[index][3] < 0
                or DistanceEqn(save.GamingSprout[floor(this._DRI)][4], save.GamingSprout[floor(this._DRI)][5], save.GamingSprout[index][4], save.GamingSprout[index][5]) > 230:
                this._GenINFO[47].push(index)
        this._GenINFO[47].push(this._DRI)
        this._DL1 = []
        this._DL1.push(this._DN1)
        this._DL1.push(0)
        this._DL1.push(save.GamingSprout[floor(this._DRI)][4] + 20)
        this._DL1.push(save.GamingSprout[floor(this._DRI)][5] + 20)
        this._DL1.push(3)
        this._GenINFO[39].push(this._DL1)
    if save.GamingSprout[floor(this._DRI)][1] == 6:
        this._DN1 = save.GamingSprout[floor(this._DRI)][3] + 1
        this._GenINFO[50] = 1
        i = 0
        while i < 25:
            n = i
            i += 1
            if n < GamingStatType("SproutCapacity", 0, 0)
                and this._DN1 > 0
                and save.GamingSprout[n][3] == -1:
                save.GamingSprout[n][3] = 0
                this._DN1 -= 1
    if save.GamingSprout[floor(this._DRI)][1] == 9:
        this._GenINFO[37] = 3601 * pow(save.GamingSprout[floor(this._DRI)][3] + 1, 2)
          + this._GenINFO[37]
        this._GenINFO[49] = 1
    if save.GamingSprout[floor(this._DRI)][2] != -1:
        if randomFloat() < GamingStatType("LVupChance", save.GamingSprout[floor(this._DRI)][2], 0) * max(1, GamingStatType("ExtraLuckFromEvo", save.GamingSprout[floor(this._DRI)][3], 0)):
            save.Spelunk[9][floor(save.GamingSprout[floor(this._DRI)][2])] = round(save.Spelunk[9][floor(save.GamingSprout[floor(this._DRI)][2])]
              + 1)
            this._DL1 = []
            this._DL1.push(0)
            this._DL1.push(0)
            this._DL1.push(save.GamingSprout[floor(this._DRI)][4])
            this._DL1.push(save.GamingSprout[floor(this._DRI)][5])
            this._DL1.push(20)
            this._DL1.push(0)
            this._DL1.push(getExternalImage("GamingHexLV.png").clone())
            i = this._DL1[6]
            r = 255
            n = 255
            temp = 255
            if null == temp:
                temp = 0
            if null == r:
                r = 0
            if null == n:
                n = 0
            o = floor(CustomLists.GamingPalette[floor(save.GamingSprout[floor(this._DRI)][2])][0])
            u = floor(CustomLists.GamingPalette[floor(save.GamingSprout[floor(this._DRI)][2])][1])
            g = floor(CustomLists.GamingPalette[floor(save.GamingSprout[floor(this._DRI)][2])][2])
            if null == g:
                g = 0
            if null == u:
                u = 0
            if null == o:
                o = 0
            imageSwapColor(i, n << 16 | r << 8 | temp, o << 16 | u << 8 | g)
            this._DL1[6] = new BitmapWrapper(new Bitmap(this._DL1[6]))
            GrowImgInstREAL(this._DL1[6], 0, 0, 0, "OriginCentered")
            attachImageToActor(this._DL1[6], this.actor, floor(this._DL1[2]), floor(this._DL1[3]), 1)
            this._GenINFO[39].push(this._DL1)
            this._DN1 = GamingStatType("PaletteBonus", -1, 0)
        this._DL1 = str(RunCodeOfType("AdjacentHex"
          + save.GamingSprout[floor(this._DRI)][2])).split(",")
        i = 0
        while i < len(this._DL1):
            n = i++
            if save.Spelunk[9][floor(this._DL1[n])] == 0:
                this._DN1 = this._DL1[n]
                if randomFloat() < GamingStatType("PalUnlockChance", this._DN1, 0) * max(1, GamingStatType("ExtraLuckFromEvo", save.GamingSprout[floor(this._DRI)][3], 0)):
                    save.Spelunk[9][floor(this._DN1)] = 1
                    this._DL1 = []
                    this._DL1.push(0)
                    this._DL1.push(0)
                    this._DL1.push(save.GamingSprout[floor(this._DRI)][4])
                    this._DL1.push(save.GamingSprout[floor(this._DRI)][5])
                    this._DL1.push(20)
                    this._DL1.push(0)
                    this._DL1.push(getExternalImage("GamingHexNEW.png").clone())
                    i = this._DL1[6]
                    temp = 255
                    r = 255
                    n = 255
                    if null == r:
                        r = 0
                    if null == n:
                        n = 0
                    o = floor(CustomLists.GamingPalette[floor(this._DN1)][0])
                    u = floor(CustomLists.GamingPalette[floor(this._DN1)][1])
                    g = floor(CustomLists.GamingPalette[floor(this._DN1)][2])
                    if null == g:
                        g = 0
                    if null == u:
                        u = 0
                    if null == o:
                        o = 0
                    imageSwapColor(i, n << 16 | r << 8 | temp, o << 16 | u << 8 | g)
                    this._DL1[6] = new BitmapWrapper(new Bitmap(this._DL1[6]))
                    GrowImgInstREAL(this._DL1[6], 0, 0, 0, "OriginCentered")
                    attachImageToActor(this._DL1[6], this.actor, floor(this._DL1[2]), floor(this._DL1[3]), 1)
                    this._GenINFO[39].push(this._DL1)
                    this._DN1 = GamingStatType("PaletteBonus", -1, 0)
                    break
    if save.GamingSprout[floor(this._DRI)][1] == 10
        and randomFloat() < GamingStatType("RatCrownOdds", save.GamingSprout[floor(this._DRI)][3], 0):
        this._DN1 = 0
        for n in range(9):
            if randomFloat() >= 0.348:
                break
            this._DN1 = round(n + 1)
        this._DN2 = 0
        for n in range(9):
            if randomFloat() >= 0.9:
                break
            this._DN2 = round(n + 1)
        if this._DN2 < save.Number2Letter.indexOf(str(save.Gaming[11]).charAt(floor(this._DN1))):
            s = str(this._DN1)
            save.DummyText = str(s) + save.Number2Letter[floor(this._DN2)]
            if save.DummyText not in save.Research[11]:
                save.Research[11].push(save.DummyText)
                this._DL1 = []
                this._DL1.push(0)
                this._DL1.push(0)
                this._DL1.push(-120 + save.GamingSprout[floor(this._DRI)][4])
                this._DL1.push(save.GamingSprout[floor(this._DRI)][5])
                this._DL1.push(20)
                this._DL1.push(0)
                this._DL1.push(getExternalImage("GamingCrownGet.png").clone())
                this._DL1[6] = new BitmapWrapper(new Bitmap(this._DL1[6]))
                GrowImgInstREAL(this._DL1[6], 0, 0, 0, "OriginCentered")
                attachImageToActor(this._DL1[6], this.actor, floor(this._DL1[2]), floor(this._DL1[3]), 1)
                this._GenINFO[39].push(this._DL1)
    save.GamingSprout[floor(this._DRI)][1] = 0
    save.GamingSprout[floor(this._DRI)][3] = -1
    this._TRIGGEREDtext = "i"
    this._customEvent_W5stuffzz()
if "y" == this._TRIGGEREDtext:
    this._DRI = 62
    for n in range(30):
        if this._UIinventory13On[floor(this._DRI)][n] == 1:
            removeImage(this._UIinventory13[floor(this._DRI)][n])
            this._UIinventory13On[floor(this._DRI)][n] = 0
    this._DRI = 63
    for n in range(30):
        if this._UIinventory13On[floor(this._DRI)][n] == 1:
            removeImage(this._UIinventory13[floor(this._DRI)][n])
            this._UIinventory13On[floor(this._DRI)][n] = 0
    for n in range(2):
        this._DRI = 62 + n
        for n in range(len(CustomLists.ArtifactInfo)):
            if this._DRI == 62:
                if save.Sailing[3][n] > 5.5:
                    this._UIinventory13[floor(this._DRI)][n] = addImgInst("ArtiStand"
                      + n % 2 + "f.png")
                elif save.Sailing[3][n] > 4.5:
                    this._UIinventory13[floor(this._DRI)][n] = addImgInst("ArtiStand"
                      + n % 2 + "e.png")
                elif save.Sailing[3][n] > 3.5:
                    this._UIinventory13[floor(this._DRI)][n] = addImgInst("ArtiStand"
                      + n % 2 + "d.png")
                elif save.Sailing[3][n] > 2.5:
                    this._UIinventory13[floor(this._DRI)][n] = addImgInst("ArtiStand"
                      + n % 2 + "c.png")
                elif save.Sailing[3][n] > 1.5:
                    this._UIinventory13[floor(this._DRI)][n] = addImgInst("ArtiStand"
                      + n % 2 + "b.png")
                else:
                    this._UIinventory13[floor(this._DRI)][n] = addImgInst("ArtiStand"
                      + n % 2 + "a.png")
            if save.Sailing[3][n] > 0.5:
                if this._DRI == 62:
                    this._DN1 = 1101
                    this._DN2 = 577
                else:
                    this._DN1 = 1100
                    this._DN2 = 558
                attachImageToActor(
                    this._UIinventory13[floor(this._DRI)][n],
                    save.OriginPixelActor[6], round(this._DN1
                      + 17 * n), round(this._DN2
                      + 30 * (n + 1 - 2 * floor((n + 1) / 2))), 1
                )
                this._UIinventory13On[floor(this._DRI)][n] = 1
if "x" == this._TRIGGEREDtext:
    if this._UIinventory13On[36][0] == 1:
        removeImage(this._UIinventory13[36][0])
        this._UIinventory13On[36][0] = 0
    if this._UIinventory13On[36][1] == 1:
        removeImage(this._UIinventory13[36][1])
        this._UIinventory13On[36][1] = 0
    if this._GenINFO[90] > -1.5:
        if this._GenINFO[90] >= 0:
            this._UIinventory13[36][1] = addImgInst("Arti" + this._GenINFO[90] + ".png")
            if save.Sailing[3][floor(this._GenINFO[90])] < 1:
                setFilterForImage(
                    this._UIinventory13[36][1],
                    createBrightnessFilter(-100)
                )
        else:
            this._UIinventory13[36][1] = addImgInst("Blank.png")
        GrowImgInstREAL(this._UIinventory13[36][1], 200, 200, 0, "none")
        attachImageToActor(this._UIinventory13[36][0], this.actor, round(this._GenINFO[89][0]), round(this._GenINFO[89][1]), 1)
        this._UIinventory13On[36][0] = 1
        attachImageToActor(this._UIinventory13[36][1], this.actor, round(this._GenINFO[89][0]
          + 22), round(this._GenINFO[89][1]
          + 26), 1)
        this._UIinventory13On[36][1] = 1
if "b" in this._TRIGGEREDtext:
    i = 0
    while i < len(this._UIinventory13[44]):
        n = [i++]
        fadeImageTo(this._UIinventory13[44][n[0]], 0, 0.5, Easing.linear)
        fadeImageTo(this._UIinventory13[45][n[0]], 0, 0.5, Easing.linear)
        runLater(600, this.actor) with t = n:
            if this._UIinventory13On[44][t[0]] == 1:
                removeImage(this._UIinventory13[44][t[0]])
                this._UIinventory13On[44][t[0]] = 0
            if this._UIinventory13On[45][t[0]] == 1:
                removeImage(this._UIinventory13[45][t[0]])
                this._UIinventory13On[45][t[0]] = 0
    runLater(400, this.actor) given i:
        for index2 in range(len(this._UIinventory13[38])):
            if this._UIinventory13On[38][index2] == 1:
                fadeImageTo(this._UIinventory13[38][index2], 1, 0.2, Easing.linear)
    runLater(1100, this.actor):
        this._GenINFO[71] = 1
if "q" in this._TRIGGEREDtext and 1 in this._GenINFO[29]:
    for index3 in range(2):
        if IsXYmouseWithinBounds(200 + 152 * this._DRI, 256 + 152 * this._DRI, 345 + 54 * index3, 384 + 54 * index3) == 1:
            this._DN6 = save.Sailing[1][floor(Sailing("BoatUpgCostType", this._DRI
              + this._GenINFO[23], index3))]
            this._DN7 = Sailing("BoatUpgCostQty", this._DRI + this._GenINFO[23], index3)
            if this._DN6 >= this._DN7:
                save.Sailing[1][floor(Sailing("BoatUpgCostType", this._DRI
                  + this._GenINFO[23], index3))] = this._DN6
                  - this._DN7
                save.Boats[floor(this._DRI
                  + this._GenINFO[23])][round(3
                  + 2 * index3)] = round(save.Boats[floor(this._DRI
                  + this._GenINFO[23])][round(3
                  + 2 * index3)] + 1)
                this._TRIGGEREDtext = "p"
                this._customEvent_Sailing()
                if save.Boats[floor(this._DRI + this._GenINFO[23])][3] + save.Boats[floor(this._DRI + this._GenINFO[23])][5] > 99:
                    Reg_ach_add_status(290, 11)
                if save.Boats[floor(this._DRI + this._GenINFO[23])][3] + save.Boats[floor(this._DRI + this._GenINFO[23])][5] > 299:
                    Reg_ach_add_status(291, 11)
            break
if "c" in this._TRIGGEREDtext:
    this._DN1 = 0
    this._DL1 = []
    this._DL2 = []
    for n in range(10):
        this._DRI = n
        for n in range(save.Number2Letter.indexOf(str(save.Gaming[11]).charAt(floor(this._DRI)))):
            this._DL1.push(getExternalImage("GamingPlant"
              + save.Number2Letter[floor(this._DRI + 1)]
              + n + ".png").clone())
            if this._DRI + str(save.Number2Letter[n]) in save.Research[11]:
                temp = 255
                r = 255
                n = 255
                if null == r:
                    r = 0
                if null == n:
                    n = 0
                g = 245
                u = 127
                imageSwapColor(this._DL1[round(len(this._DL1)
                  - 1)], n << 16 | r << 8 | temp, 210 << 16 | u << 8 | g)
            this._DL1[round(len(this._DL1)
              - 1)] = new BitmapWrapper(new Bitmap(this._DL1[round(len(this._DL1)
              - 1)]))
            this._DL2.push(0)
    this._UIinventory13[44] = this._DL1
    this._UIinventory13On[44] = this._DL2
    this._DL1 = []
    this._DL2 = []
    for n in range(10):
        this._DRI = n
        for n in range(save.Number2Letter.indexOf(str(save.Gaming[11]).charAt(floor(this._DRI)))):
            if this._DRI + str(save.Number2Letter[n]) in save.Research[11]:
                this._DL1.push(addImgInst("GamingRatCrown.png"))
            else:
                this._DL1.push(addImgInst("Blank.png"))
            this._DL2.push(0)
    this._UIinventory13[45] = this._DL1
    this._UIinventory13On[45] = this._DL2
    for n in range(10):
        if str(save.Gaming[11]).charAt(n) in save.Number2Letter:
            this._DN1 += save.Number2Letter.indexOf(str(save.Gaming[11]).charAt(n))
    i = 0
    while i < len(this._UIinventory13[44]):
        n = [i++]
        GrowImgInstREAL(this._UIinventory13[44][n[0]], 1, 1, 1, "OriginBotMidCenter")
        attachImageToActor(
            this._UIinventory13[44][n[0]], this.actor,
            floor(GamingStatType("LogCoordX", this._DN1, n[0])),
            floor(GamingStatType("LogCoordY", this._DN1, n[0])), 1
        )
        GrowImgInstREAL(this._UIinventory13[44][n[0]], 1, 1, 1, "RepositionImgInst_BotMidCenter")
        this._UIinventory13[44][n[0]].set_alpha(0)
        runLater(1000 * (0.15 + 0.03 * n[0]), this.actor) with i = n:
            fadeImageTo(this._UIinventory13[44][i[0]], 1, 1, Easing.linear)
        AdjustImgInst("width", this._UIinventory13[44][n[0]], 67)
        AdjustImgInst("height", this._UIinventory13[44][n[0]], 67)
        this._UIinventory13On[44][n[0]] = 1
    i = 0
    s = len(this._UIinventory13[45])
    while i < s:
        n = [i++]
        GrowImgInstREAL(this._UIinventory13[45][n[0]], 1, 1, 1, "OriginBotMidCenter")
        attachImageToActor(
            this._UIinventory13[45][n[0]], this.actor,
            floor(GamingStatType("LogCoordX", this._DN1, n[0]) + 30),
            floor(GamingStatType("LogCoordY", this._DN1, n[0]) + 30), 1
        )
        GrowImgInstREAL(this._UIinventory13[45][n[0]], 1, 1, 1, "RepositionImgInst_BotMidCenter")
        this._UIinventory13[45][n[0]].set_alpha(0)
        runLater(1000 * (0.15 + 0.03 * n[0]), this.actor) with i = n:
            fadeImageTo(this._UIinventory13[45][i[0]], 1, 1, Easing.linear)
        AdjustImgInst("width", this._UIinventory13[45][n[0]], 100)
        AdjustImgInst("height", this._UIinventory13[45][n[0]], 100)
        this._UIinventory13On[45][n[0]] = 1
    this._DN1 = 0
    for s in range(40):
        fadeImageTo(this._UIinventory13[38][s], 0, 0.1, Easing.linear)
    runLater(1000 * (1 + 0.03 * len(this._UIinventory13[44])), this.actor):
        this._GenINFO[71] = 1
if "a123" == this._TRIGGEREDtext:
    if len(str(save.Gaming[11])) < 3:
        save.Gaming[11] = "__________"
    if len(str(save.Gaming[11])) < 10:
        save.Gaming[11] += "temp"
    this._DT = ""
    for index4 in range(10):
        if this._DN1 == index4
            and this._DN2 > save.Number2Letter.indexOf(str(save.Gaming[11]).charAt(index4)):
            this._DT += str(save.Number2Letter[floor(this._DN2)])
        else:
            this._DT += str(save.Gaming[11]).charAt(index4)
    save.Gaming[11] = this._DT
```

**Uses:** `AdjustImgInst`, `DistanceEqn`, `GamingStatType`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `Reg_ach_add_status`, `RunCodeOfType`, `Sailing`, `SkillStats`, `TaskProgress`, `_customEvent_Sailing`, `_customEvent_W5stuffzz`, `addImgInst`, `charAt`, `clone`, `getLOG`, `giveEXP`, `indexOf`, `push`, `set_alpha`, `split`  
**Reads:** `Boats`, `CustomLists`, `DummyText`, `Gaming`, `GamingSprout`, `Lv0`, `Number2Letter`, `OriginPixelActor`, `Research`, `Sailing`, `Spelunk`  

### _customEvent_Sailing

**Tables:** `BoatsInHarbor[*][0]`, `BoatsInHarbor[*][1]`, `CloudsMap[*]`, `CloudsMap[*][0]`, `CloudsMap[*][1]`, `CloudsMap[*][2]`, `IslandInfo`, `IslandInfo[*][6]`, `IslandInfo[*][7]`, `IslandInfobox[*]`, `IslandInfobox[*][0]`, `IslandInfobox[*][1]`, `IslandInfobox[*][2]`, `IslandInfobox[*][6]`, `SailingMapPaths[*][*][0]`, `SailingMapPaths[*][*][1]`

```python
Boats_entry4 = save.Boats[floor(this._DN4)][4]
Boats_entry3 = save.Boats[floor(this._DN4)][0]
Boats_entry2 = save.Boats[floor(this._DN4)][1]
entry_entry = floor(Boats_entry2)
IslandInfo_entry = str(CustomLists.IslandInfo[floor(this._DN1)][7])
if "a" in this._TRIGGEREDtext:
    if this._GenINFO[6] == 1:
        recycleActor(this._GenINFO[5])
    this._GenINFO[6] = 0
    for index in range(14):
        this._DN1 = index
        if this._DN1 == 0 or this._DN1 == 999:
            if this._UIinventory13On[index] == 1:
                removeImage(this._UIinventory13[index])
                this._UIinventory13On[index] = 0
        else:
            for index2 in range(len(this._UIinventory13[floor(this._DN1)])):
                if this._UIinventory13On[floor(this._DN1)][index2] == 1:
                    removeImage(this._UIinventory13[floor(this._DN1)][index2])
                    this._UIinventory13On[floor(this._DN1)][index2] = 0
    this._DN1 = 23
    for s in range(len(this._UIinventory13[floor(this._DN1)])):
        if this._UIinventory13On[floor(this._DN1)][s] == 1:
            removeImage(this._UIinventory13[floor(this._DN1)][s])
            this._UIinventory13On[floor(this._DN1)][s] = 0
    this._DN1 = 36
    for s in range(len(this._UIinventory13[floor(this._DN1)])):
        if this._UIinventory13On[floor(this._DN1)][s] == 1:
            removeImage(this._UIinventory13[floor(this._DN1)][s])
            this._UIinventory13On[floor(this._DN1)][s] = 0
    this._GenINFO[90] = -2
if "b" in this._TRIGGEREDtext:
    this._GenINFO[88] = 0
    this._GenINFO[0] = -1
    for i in range(20):
        this._GenINFO[9][i] = "999"
        this._GenINFO[7][i] = -1
    if this._UIinventory13On[23][0] == 0:
        attachImageToActor(this._UIinventory13[23][0], this.actor, 100, 9, 1)
        this._UIinventory13On[23][0] = 1
        attachImageToActor(this._UIinventory13[23][1], this.actor, 204, 2, 1)
        this._UIinventory13On[23][1] = 1
        setFilterForImage(
            this._UIinventory13[23][1],
            createBrightnessFilter(-25)
        )
    if this._GenINFO[18] == 0:
        setYForImage(this._UIinventory13[23][0], 2)
        setYForImage(this._UIinventory13[23][1], 9)
    attachImageToActor(this._UIinventory13[0], this.actor, 9, 8, 1)
    this._UIinventory13On[0] = 1
    this._UIinventory13[36][3] = addImgInst("SailingNewIsle0.png")
    this._UIinventory13[36][4] = addImgInst("SailingNewIsle1.png")
    if save.Sailing[0][15] == -1:
        attachImageToActor(this._UIinventory13[36][3], this.actor, 648, 380, 1)
        this._UIinventory13On[36][3] = 1
    if save.Sailing[0][16] == -1:
        attachImageToActor(this._UIinventory13[36][4], this.actor, 817, 161, 1)
        this._UIinventory13On[36][4] = 1
    for i in range(18):
        this._DL1 = CustomLists.CloudsMap[i]
        if save.Sailing[0][floor(this._DL1[2])] != -1:
            if i == 999:
                attachImageToActor(this._UIinventory13[11][i], this.actor, floor(this._DL1[0]), floor(this._DL1[1]
                  + 54), 1)
            else:
                attachImageToActor(this._UIinventory13[11][i], this.actor, floor(this._DL1[0]), floor(this._DL1[1]), 1)
            this._UIinventory13On[11][i] = 1
    if this._GenINFO[6] == 0:
        save.DummyNumber5 = 0
        save.DummyText3 = "SailingImgInstInvis"
        createRecycledActor(
            getActorType(358), 0, 0, 0
        )
    save.DummyNumber5 = 0
    save.DummyText3 = "SailingImgInst"
    createRecycledActor(
        getActorType(358), 0, 0, 0
    )
    for i in range(20): # walks save.Boats[0..19]
        if save.Boats[i][0] > -0.5:
            attachImageToActor(
                this._UIinventory13[1][floor(save.Boats[i][0])], this.actor, 50
                  * (i + 1), 50, 1
            )
            this._UIinventory13On[1][floor(save.Boats[i][0])] = 1
        attachImageToActor(this._UIinventory13[2][i], this.actor, 50 * (i + 1), 50, 1)
        this._UIinventory13On[2][i] = 1
        if save.Boats[i][3] > 0.5:
            this._TRIGGEREDtext = "c" + i
            this._customEvent_W5stuffzz()
            this._TRIGGEREDtext = "d" + i
            this._customEvent_W5stuffzz()
            this._TRIGGEREDtext = ""
        if Sailing("ArtifactBonus", 9, 0) > 0:
            attachImageToActor(this._UIinventory13[36][2], this.actor, 21, 100, 1)
            this._UIinventory13On[36][2] = 1
if "c" in this._TRIGGEREDtext:
    this._DN4 = StringTools.replace(this._TRIGGEREDtext, "c", "")
    if Boats_entry2 == -1:
        if this._DN4 not in this._GenINFO[7] and save.Boats[floor(this._DN4)][3] > 0.5:
            this._DN7 = this._GenINFO[7].indexOf(-1)
            if Boats_entry3 > -0.5:
                setXForImage(
                    this._UIinventory13[1][floor(Boats_entry3)], 4
                    + CustomLists.BoatsInHarbor[floor(this._DN7)][0]
                )
                setYForImage(
                    this._UIinventory13[1][floor(Boats_entry3)], -19
                    + CustomLists.BoatsInHarbor[floor(this._DN7)][1]
                )
            setXForImage(
                this._UIinventory13[2][floor(this._DN4)], -4
                + CustomLists.BoatsInHarbor[floor(this._DN7)][0]
            )
            setYForImage(
                this._UIinventory13[2][floor(this._DN4)], -15
                + CustomLists.BoatsInHarbor[floor(this._DN7)][1]
            )
            for index3 in range(5):
                if this._UIinventory13On[5 + index3][floor(this._DN4)] == 1:
                    removeImage(this._UIinventory13[5 + index3][floor(this._DN4)])
                    this._UIinventory13On[5 + index3][floor(this._DN4)] = 0
            this._GenINFO[7][floor(this._DN7)] = this._DN4
    elif Boats_entry2 >= 0:
        this._DL1 = this._GenINFO[3][entry_entry]
        this._DL2 = this._GenINFO[4][entry_entry]
        this._DN1 = 0
        this._DN2 = Boats_entry4 / Sailing("IslandDistance", Boats_entry2, 0)
          * this._DL1[len(this._DL1) - 1]
        e = 0
        this._DN3 = 0
        while e < (2 * (len(this._DL1) - 1)):
            i = e
            e += 1
            if i < len(this._DL1) - 1:
                if this._DN2 < this._DN1 + this._DL1[i]:
                    this._DN3 = i
                    break
                this._DN1 += this._DL1[i]
            else:
                if this._DN2 < this._DN1 + this._DL1[2 * len(this._DL1) - 3 - i]:
                    this._DN3 = i
                    break
                this._DN1 += this._DL1[2 * len(this._DL1) - 3 - i]
        if this._DN3 < len(this._DL1) - 1:
            this._DN5 = (this._DN2 - this._DN1) / this._DL1[floor(this._DN3)]
            for index4 in range(2):
                this._DN7 = if index4 == 1 then this._DN4 else Boats_entry3
                setXForImage(
                    this._UIinventory13[1 + index4][floor(this._DN7)], 8
                      * (1 - index4) - 23
                    + CustomLists.SailingMapPaths[entry_entry][floor(this._DN3)][0]
                    + Math.sin(this._DL2[floor(this._DN3)])
                      * this._DL1[floor(this._DN3)]
                      * this._DN5
                )
                setYForImage(
                    this._UIinventory13[1 + index4][floor(this._DN7)], -4
                      * (1 - index4) - 22
                    + CustomLists.SailingMapPaths[entry_entry][floor(this._DN3)][1]
                    + Math.cos(this._DL2[floor(this._DN3)])
                      * this._DL1[floor(this._DN3)]
                      * this._DN5
                )
        else:
            this._DN6 = 2 * len(this._DL1) - 3 - this._DN3
            this._DN5 = 1 - (this._DN2 - this._DN1) / this._DL1[floor(this._DN6)]
            for index5 in range(2):
                this._DN7 = if index5 == 1 then this._DN4 else Boats_entry3
                setXForImage(
                    this._UIinventory13[1 + index5][floor(this._DN7)], 8
                      * (1 - index5) - 23
                    + CustomLists.SailingMapPaths[entry_entry][floor(this._DN6)][0]
                    + Math.sin(this._DL2[floor(this._DN6)])
                      * this._DL1[floor(this._DN6)]
                      * this._DN5
                )
                setYForImage(
                    this._UIinventory13[1 + index5][floor(this._DN7)], -4
                      * (1 - index5) - 22
                    + CustomLists.SailingMapPaths[entry_entry][floor(this._DN6)][1]
                    + Math.cos(this._DL2[floor(this._DN6)])
                      * this._DL1[floor(this._DN6)]
                      * this._DN5
                )
if "d" in this._TRIGGEREDtext:
    this._DN4 = StringTools.replace(this._TRIGGEREDtext, "d", "")
    if Boats_entry2 >= 0:
        this._DN7 = (Sailing("IslandDistance", Boats_entry2, 0) - Boats_entry4)
            / (max(1, Sailing("BoatSpeed", this._DN4, 0)) / 3600)
        if this._DN7 > 172800:
            this._DN7 = min(99, ceil(this._DN7 / 86400))
            this._DT = this._DN7 + "3"
        elif this._DN7 > 3600:
            this._DN7 = ceil(this._DN7 / 3600)
            this._DT = this._DN7 + "2"
        elif this._DN7 > 60:
            this._DN7 = ceil(this._DN7 / 60)
            this._DT = this._DN7 + "1"
        else:
            this._DN7 = ceil(max(0, this._DN7))
            this._DT = this._DN7 + "0"
        if len(this._DT) == 2:
            this._DT = "temp" + this._DT
        this._DN2 = this._UIinventory13[2][floor(this._DN4)].get_x() / Engine.SCALE - 5
        this._DN3 = this._UIinventory13[2][floor(this._DN4)].get_y() / Engine.SCALE - 20
        if this._GenINFO[9][floor(this._DN4)] == this._DT:
            this._GenINFO[9][floor(this._DN4)] = this._DT
            setXForImage(this._UIinventory13[5][floor(this._DN4)], round(this._DN2))
            setYForImage(this._UIinventory13[5][floor(this._DN4)], round(this._DN3))
            this._DN5 = 0
            for index6 in range(3):
                if "temp" != this._DT.charAt(index6):
                    setXForImage(this._UIinventory13[6
                      + index6][floor(this._DN4)], round(this._DN2 + (this._DN5 + 19)))
                    setYForImage(this._UIinventory13[6
                      + index6][floor(this._DN4)], round(this._DN3 + 6))
                    this._DN5 += this._UIinventory13[6
                      + index6][floor(this._DN4)].get_width()
                      / Engine.SCALE
            setXForImage(this._UIinventory13[9][floor(this._DN4)], round(this._DN2
              + 44))
            setYForImage(this._UIinventory13[9][floor(this._DN4)], round(this._DN3
              + 21))
            AdjustImgInst(
                "width", this._UIinventory13[9][floor(this._DN4)], -3400
                * max(0, 1 - Boats_entry4 / Sailing("IslandDistance", Boats_entry2, 0))
            )
        else:
            this._GenINFO[9][floor(this._DN4)] = this._DT
            if this._UIinventory13On[5][floor(this._DN4)] == 0:
                if save.Boats[floor(this._DN4)][2] == 1:
                    this._UIinventory13[5][floor(this._DN4)] = addImgInst("SailProgMap.png")
                else:
                    this._UIinventory13[5][floor(this._DN4)] = addImgInst("SailProg"
                      + Boats_entry2 + ".png")
                attachImageToActor(this._UIinventory13[5][floor(this._DN4)], this.actor, round(this._DN2), round(this._DN3), 1)
                this._UIinventory13On[5][floor(this._DN4)] = 1
            this._DN5 = 0
            for index7 in range(3):
                if this._UIinventory13On[6 + index7][floor(this._DN4)] == 1:
                    removeImage(this._UIinventory13[6 + index7][floor(this._DN4)])
                    this._UIinventory13On[6 + index7][floor(this._DN4)] = 0
                if "temp" != this._DT.charAt(index7):
                    this._UIinventory13[6 + index7][floor(this._DN4)] = if index7 == 2
                        then addImgInst("SailTimer" + this._DT.charAt(index7) + ".png")
                        else addImgInst(this._DT.charAt(index7) + "_w.png")
                    attachImageToActor(this._UIinventory13[6
                      + index7][floor(this._DN4)], this.actor, round(this._DN2
                      + (this._DN5 + 19)), round(this._DN3
                      + 6), 1)
                    this._DN5 += this._UIinventory13[6
                      + index7][floor(this._DN4)].get_width()
                      / Engine.SCALE
                    this._UIinventory13On[6 + index7][floor(this._DN4)] = 1
            if this._UIinventory13On[9][floor(this._DN4)] == 0:
                attachImageToActor(this._UIinventory13[9][floor(this._DN4)], this.actor, round(this._DN2
                  + 44), round(this._DN3 + 21), 1)
                this._UIinventory13On[9][floor(this._DN4)] = 1
            AdjustImgInst(
                "width", this._UIinventory13[9][floor(this._DN4)], -3400
                * max(0, 1 - Boats_entry4 / Sailing("IslandDistance", Boats_entry2, 0))
            )
            setXForImage(this._UIinventory13[5][floor(this._DN4)], round(this._DN2))
            setYForImage(this._UIinventory13[5][floor(this._DN4)], round(this._DN3))
            setXForImage(this._UIinventory13[9][floor(this._DN4)], round(this._DN2
              + 44))
            setYForImage(this._UIinventory13[9][floor(this._DN4)], round(this._DN3
              + 21))
            if this._UIinventory13On[32] == 1:
                if this._UIinventory13On[5][floor(this._DN4)] == 1:
                    setOrderForImage(
                        this._UIinventory13[5][floor(this._DN4)],
                        getOrderForImage(this._UIinventory13[32]) - 1
                    )
                if this._UIinventory13On[9][floor(this._DN4)] == 1:
                    setOrderForImage(
                        this._UIinventory13[9][floor(this._DN4)],
                        getOrderForImage(this._UIinventory13[32]) - 1
                    )
                if this._UIinventory13On[6][floor(this._DN4)] == 1:
                    setOrderForImage(
                        this._UIinventory13[6][floor(this._DN4)],
                        getOrderForImage(this._UIinventory13[32]) - 1
                    )
                if this._UIinventory13On[7][floor(this._DN4)] == 1:
                    setOrderForImage(
                        this._UIinventory13[7][floor(this._DN4)],
                        getOrderForImage(this._UIinventory13[32]) - 1
                    )
                if this._UIinventory13On[8][floor(this._DN4)] == 1:
                    setOrderForImage(
                        this._UIinventory13[8][floor(this._DN4)],
                        getOrderForImage(this._UIinventory13[32]) - 1
                    )
        if this._GenINFO[111] == 1:
            this._DN5 = 5
            if this._UIinventory13On[floor(this._DN5)][floor(this._DN4)] == 1:
                this._UIinventory13[floor(this._DN5)][floor(this._DN4)].set_alpha(0)
            this._DN5 = 6
            if this._UIinventory13On[floor(this._DN5)][floor(this._DN4)] == 1:
                this._UIinventory13[floor(this._DN5)][floor(this._DN4)].set_alpha(0)
            this._DN5 = 7
            if this._UIinventory13On[floor(this._DN5)][floor(this._DN4)] == 1:
                this._UIinventory13[floor(this._DN5)][floor(this._DN4)].set_alpha(0)
            this._DN5 = 8
            if this._UIinventory13On[floor(this._DN5)][floor(this._DN4)] == 1:
                this._UIinventory13[floor(this._DN5)][floor(this._DN4)].set_alpha(0)
            this._DN5 = 9
            if this._UIinventory13On[floor(this._DN5)][floor(this._DN4)] == 1:
                this._UIinventory13[floor(this._DN5)][floor(this._DN4)].set_alpha(0)
if "e" in this._TRIGGEREDtext:
    for index8 in range(len(CustomLists.IslandInfo)):
        if save.Sailing[0][index8] == -1:
            this._DN1 = index8
            this._DL1 = str(CustomLists.IslandInfo[floor(this._DN1)][6]).split(".")
            for index9 in range(len(this._DL1)):
                this._GenINFO[10][floor(this._DL1[index9])] = 1
if "f" in this._TRIGGEREDtext:
    for index10 in range(len(this._GenINFO[10])):
        if this._UIinventory13On[12][index10] == 1:
            removeImage(this._UIinventory13[12][index10])
            removeImage(this._UIinventory13[13][index10])
            this._UIinventory13On[12][index10] = 0
            this._UIinventory13On[13][index10] = 0
        if this._GenINFO[10][index10] == 1
            and save.Sailing[0][index10] >= 0
            and this._GenINFO[11] == 1:
            this._DN1 = index10
            attachImageToActor(this._UIinventory13[12][index10], this.actor, round(-40
              + IslandInfo_entry.split(",")[0]), round(-20
              + IslandInfo_entry.split(",")[1]), 1)
            attachImageToActor(this._UIinventory13[13][index10], this.actor, round(-39
              + IslandInfo_entry.split(",")[0]), round(-19
              + IslandInfo_entry.split(",")[1]), 1)
            this._UIinventory13On[12][index10] = 1
            this._UIinventory13On[13][index10] = 1
if "g" in this._TRIGGEREDtext:
    this._DN1 = 14
    if this._DN1 == 14 or this._DN1 == 999:
        if this._UIinventory13On[floor(this._DN1)] == 1:
            removeImage(this._UIinventory13[floor(this._DN1)])
            this._UIinventory13On[floor(this._DN1)] = 0
    else:
        for index11 in range(len(this._UIinventory13[floor(this._DN1)])):
            if this._UIinventory13On[floor(this._DN1)][index11] == 1:
                clearFiltersForImage(this._UIinventory13[floor(this._DN1)][index11])
                removeImage(this._UIinventory13[floor(this._DN1)][index11])
                this._UIinventory13On[floor(this._DN1)][index11] = 0
    this._DN1 = 15
    if this._DN1 == 14 or this._DN1 == 999:
        if this._UIinventory13On[floor(this._DN1)] == 1:
            removeImage(this._UIinventory13[floor(this._DN1)])
            this._UIinventory13On[floor(this._DN1)] = 0
    else:
        for index12 in range(len(this._UIinventory13[floor(this._DN1)])):
            if this._UIinventory13On[floor(this._DN1)][index12] == 1:
                clearFiltersForImage(this._UIinventory13[floor(this._DN1)][index12])
                removeImage(this._UIinventory13[floor(this._DN1)][index12])
                this._UIinventory13On[floor(this._DN1)][index12] = 0
if "h" in this._TRIGGEREDtext:
    for index13 in range(4):
        this._DN1 = index13 + 16
        if this._DN1 == 16 or this._DN1 == 17:
            if this._UIinventory13On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory13[floor(this._DN1)])
                this._UIinventory13On[floor(this._DN1)] = 0
        else:
            for index14 in range(len(this._UIinventory13[floor(this._DN1)])):
                if this._UIinventory13On[floor(this._DN1)][index14] == 1:
                    removeImage(this._UIinventory13[floor(this._DN1)][index14])
                    this._UIinventory13On[floor(this._DN1)][index14] = 0
if "j" in this._TRIGGEREDtext:
    this._DN6 = this._GenINFO[13][0]
    this._DN7 = this._GenINFO[13][1]
    attachImageToActor(
        this._UIinventory13[16],
        save.OriginPixelActor[5], round(this._DN6), round(this._DN7), 1
    )
    this._UIinventory13On[16] = 1
if "i" in this._TRIGGEREDtext:
    this._DN6 = this._GenINFO[12][0]
    this._DN7 = this._GenINFO[12][1]
    attachImageToActor(this._UIinventory13[14], this.actor, round(this._DN6), round(this._DN7), 1)
    this._UIinventory13On[14] = 1
    attachImageToActor(this._UIinventory13[15][0], this.actor, round(this._DN6
      + 70), round(this._DN7 + 29), 1)
    this._UIinventory13On[15][0] = 1
    for index15 in range(32):
        if save.Sailing[1][index15 + 1] < 0:
            setFilterForImage(
                this._UIinventory13[15][index15 + 1],
                createBrightnessFilter(-100)
            )
        this._DN1 = 54 + 26 * floor(index15 / 2) - this._GenINFO[14]
        attachImageToActor(this._UIinventory13[15][index15
          + 1], this.actor, round(this._DN6
          + 17 + 95 * round(index15 - 2 * floor(index15 / 2))), round(this._DN7
          + max(54, min(184, this._DN1))), 1)
        this._UIinventory13On[15][index15 + 1] = 1
if "k" in this._TRIGGEREDtext:
    this._DN6 = this._GenINFO[13][0]
    this._DN7 = this._GenINFO[13][1]
    if this._UIinventory13On[17] == 1:
        removeImage(this._UIinventory13[17])
        this._UIinventory13On[17] = 0
    if this._UIinventory13On[19][0] == 1:
        removeImage(this._UIinventory13[19][0])
        this._UIinventory13On[19][0] = 0
    if len(save.SailChests) > 0:
        this._DN1 = save.SailChests[0][3]
        if this._DN1 > -0.5:
            this._UIinventory13[19][0] = addImgInst("SailT"
              + (1 + 2 * save.SailChests[0][1])
              + ".png")
            attachImageToActor(
                this._UIinventory13[19][0],
                save.OriginPixelActor[5], round(this._DN6
                  + 27), round(this._DN7 + 104), 1
            )
            this._UIinventory13On[19][0] = 1
            this._UIinventory13[17] = addImgInst("SailChest" + this._DN1 + ".png")
            AdjustImgInst("height", this._UIinventory13[17], 100)
            AdjustImgInst("width", this._UIinventory13[17], 100)
            setOriginForImage(
                this._UIinventory13[17],
                round(this._UIinventory13[17].get_width()
                  / Engine.SCALE / (2 * Engine.SCALE)),
                round(this._UIinventory13[17].get_height()
                  / Engine.SCALE / (1.65 * Engine.SCALE))
            )
            attachImageToActor(
                this._UIinventory13[17],
                save.OriginPixelActor[5], round(this._DN6
                  + 101), round(this._DN7 + 49), 1
            )
            AdjustImgInst("height", this._UIinventory13[17], 300)
            AdjustImgInst("width", this._UIinventory13[17], 300)
            this._UIinventory13On[17] = 1
            setOrderForImage(
                this._UIinventory13[17],
                getOrderForImage(this._UIinventory13[16]) + 1
            )
        for index16 in range(30): # walks save.SailChests[1..30]
            if this._UIinventory13On[18][index16] == 1:
                removeImage(this._UIinventory13[18][index16])
                this._UIinventory13On[18][index16] = 0
            if len(save.SailChests) > index16 + 1:
                this._DN1 = save.SailChests[index16 + 1][3]
                if this._DN1 > -0.5:
                    this._UIinventory13[18][index16] = addImgInst("SailChest"
                      + this._DN1 + ".png")
                    if len(save.SailChests) > 17:
                        attachImageToActor(this._UIinventory13[18][index16], this.actor, round(this._DN6
                          + (3 + 19 * round(index16 - 10 * floor(index16 / 10)))), round(this._DN7
                          + (126 + 26 * floor(index16 / 10))), 1)
                    else:
                        attachImageToActor(this._UIinventory13[18][index16], this.actor, round(this._DN6
                          + (3 + 35 * round(index16 - 6 * floor(index16 / 6)))), round(this._DN7
                          + (126 + 26 * floor(index16 / 6))), 1)
                    this._UIinventory13On[18][index16] = 1
                    setOrderForImage(
                        this._UIinventory13[18][index16],
                        getOrderForImage(this._UIinventory13[16])
                    )
if "l" in this._TRIGGEREDtext:
    if this._UIinventory13On[20] == 1:
        removeImage(this._UIinventory13[20])
        this._UIinventory13On[20] = 0
    if this._UIinventory13On[21][0] == 1:
        removeImage(this._UIinventory13[21][0])
        this._UIinventory13On[21][0] = 0
    if this._UIinventory13On[21][1] == 1:
        removeImage(this._UIinventory13[21][1])
        this._UIinventory13On[21][1] = 0
    if len(save.SailChests) > 0:
        this._UIinventory13[20] = addImgInst("SailChest"
          + save.SailChests[0][3] + ".png")
        attachImageToActor(
            this._UIinventory13[20],
            save.OriginPixelActor[6], 1297, 655, 1
        )
        this._UIinventory13On[20] = 1
        this._DT = str(len(save.SailChests))
        for index17 in range(len(this._DT)):
            if len(save.SailChests) < Sailing("MaxChests", 0, 0):
                this._UIinventory13[21][index17] = addImgInst(this._DT.charAt(index17)
                  + "_w.png")
            else:
                this._UIinventory13[21][index17] = addImgInst(this._DT.charAt(index17)
                  + "_g.png")
            attachImageToActor(
                this._UIinventory13[21][index17],
                save.OriginPixelActor[6], 1335 + 8 * index17, 677, 1
            )
            this._UIinventory13On[21][index17] = 1
if "m" in this._TRIGGEREDtext:
    for index18 in range(6):
        this._DN1 = 22 + index18
        if this._DN1 == 22 or this._DN1 == 999:
            if this._UIinventory13On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory13[floor(this._DN1)])
                this._UIinventory13On[floor(this._DN1)] = 0
        else:
            for index19 in range(len(this._UIinventory13[floor(this._DN1)])):
                if this._UIinventory13On[floor(this._DN1)][index19] == 1:
                    removeImage(this._UIinventory13[floor(this._DN1)][index19])
                    this._UIinventory13On[floor(this._DN1)][index19] = 0
    this._DN1 = 0
    if this._UIinventory13On[floor(this._DN1)] == 1:
        removeImage(this._UIinventory13[floor(this._DN1)])
        this._UIinventory13On[floor(this._DN1)] = 0
if "n" in this._TRIGGEREDtext:
    if this._UIinventory13On[23][0] == 0:
        attachImageToActor(this._UIinventory13[23][0], this.actor, 100, 2, 1)
        this._UIinventory13On[23][0] = 1
        attachImageToActor(this._UIinventory13[23][1], this.actor, 204, 9, 1)
        this._UIinventory13On[23][1] = 1
        setFilterForImage(
            this._UIinventory13[23][0],
            createBrightnessFilter(-25)
        )
    if this._GenINFO[18] == 1:
        setYForImage(this._UIinventory13[23][0], 9)
        setYForImage(this._UIinventory13[23][1], 2)
    attachImageToActor(this._UIinventory13[0], this.actor, 9, 8, 1)
    this._UIinventory13On[0] = 1
    attachImageToActor(this._UIinventory13[22], this.actor, 74, 41, 1)
    this._UIinventory13On[22] = 1
if "p" in this._TRIGGEREDtext:
    this._DN1 = 24
    for s in range(len(this._UIinventory13[floor(this._DN1)])):
        if this._UIinventory13On[floor(this._DN1)][s] == 1:
            removeImage(this._UIinventory13[floor(this._DN1)][s])
            this._UIinventory13On[floor(this._DN1)][s] = 0
    this._DN1 = 25
    for s in range(len(this._UIinventory13[floor(this._DN1)])):
        if this._UIinventory13On[floor(this._DN1)][s] == 1:
            removeImage(this._UIinventory13[floor(this._DN1)][s])
            this._UIinventory13On[floor(this._DN1)][s] = 0
    this._DN1 = 26
    for s in range(len(this._UIinventory13[floor(this._DN1)])):
        if this._UIinventory13On[floor(this._DN1)][s] == 1:
            removeImage(this._UIinventory13[floor(this._DN1)][s])
            this._UIinventory13On[floor(this._DN1)][s] = 0
    e = 0
    while e < 6:
        i = e
        e += 1
        if i + this._GenINFO[19] < Sailing("CaptainSlotsUnlocked", 0, 0):
            if save.Captains[floor(i + this._GenINFO[19])][0] < 0:
                this._UIinventory13[24][i] = addImgInst("Blank.png")
            else:
                this._UIinventory13[24][i] = imginstACTOR(this._IMGinstCaptBoat[0][floor(save.Captains[floor(i
                  + this._GenINFO[19])][0])].clone())
            AdjustImgInst("width", this._UIinventory13[24][i], round(200
              / Engine.SCALE))
            AdjustImgInst("height", this._UIinventory13[24][i], round(200
              / Engine.SCALE))
            attachImageToActor(this._UIinventory13[24][i], this.actor, 120
              + 133 * i, 43, 1)
            this._UIinventory13On[24][i] = 1
            attachImageToActor(this._UIinventory13[25][i], this.actor, 119
              + 133 * i, 139, 1)
            this._UIinventory13On[25][i] = 1
            AdjustImgInst(
                "width", this._UIinventory13[25][i],
                round(
                    7900
                    * min(
                        max(
                            save.Captains[floor(i + this._GenINFO[19])][4]
                            / Sailing("CaptainExpReq", i + this._GenINFO[19], 0), 0
                        ), 1
                    )
                )
            )
    e = 0
    while e < 5:
        i = e
        e += 1
        if i + this._GenINFO[23] < Sailing("BoatSlotsUnlocked", 0, 0):
            if save.Boats[floor(i + this._GenINFO[23])][3] < 0.5:
                this._UIinventory13[26][i] = addImgInst("Blank.png")
            else:
                this._UIinventory13[26][i] = imginstACTOR(this._IMGinstCaptBoat[1][floor(Sailing("BoatFrame", i
                  + this._GenINFO[23], 0))].clone())
            AdjustImgInst("width", this._UIinventory13[26][i], round(200
              / Engine.SCALE))
            AdjustImgInst("height", this._UIinventory13[26][i], round(200
              / Engine.SCALE))
            attachImageToActor(this._UIinventory13[26][i], this.actor, 132
              + 152 * i, 259, 1)
            this._UIinventory13On[26][i] = 1
    for i in range(5):
        this._DN1 = i
        if this._UIinventory13On[27][floor(2 * this._DN1)] == 1:
            removeImage(this._UIinventory13[27][floor(2 * this._DN1)])
            this._UIinventory13On[27][floor(2 * this._DN1)] = 0
        if this._UIinventory13On[27][floor(1 + 2 * this._DN1)] == 1:
            removeImage(this._UIinventory13[27][floor(1 + 2 * this._DN1)])
            this._UIinventory13On[27][floor(1 + 2 * this._DN1)] = 0
        if 1 in this._GenINFO[29]
            and this._DN1 + this._GenINFO[23] < Sailing("BoatSlotsUnlocked", 0, 0):
            this._UIinventory13[27][floor(2
              * this._DN1)] = addImgInst("SailT"
              + Sailing("BoatUpgCostType", this._DN1 + this._GenINFO[23], 0)
              + ".png")
            attachImageToActor(this._UIinventory13[27][floor(2
              * this._DN1)], this.actor, floor(118
              + 152 * this._DN1), 356, 1)
            this._UIinventory13On[27][floor(2 * this._DN1)] = 1
            this._UIinventory13[27][floor(1
              + 2 * this._DN1)] = addImgInst("SailT"
              + Sailing("BoatUpgCostType", this._DN1 + this._GenINFO[23], 1)
              + ".png")
            attachImageToActor(this._UIinventory13[27][floor(1
              + 2 * this._DN1)], this.actor, floor(118
              + 152 * this._DN1), 408, 1)
            this._UIinventory13On[27][floor(1 + 2 * this._DN1)] = 1
if "q" in this._TRIGGEREDtext:
    this._DN1 = 29
    if this._UIinventory13On[floor(this._DN1)] == 1:
        removeImage(this._UIinventory13[floor(this._DN1)])
        this._UIinventory13On[floor(this._DN1)] = 0
    this._DN1 = 30
    if this._UIinventory13On[floor(this._DN1)] == 1:
        removeImage(this._UIinventory13[floor(this._DN1)])
        this._UIinventory13On[floor(this._DN1)] = 0
    this._DN1 = 31
    if this._UIinventory13On[floor(this._DN1)] == 1:
        removeImage(this._UIinventory13[floor(this._DN1)])
        this._UIinventory13On[floor(this._DN1)] = 0
    if this._GenINFO[30] != -1:
        attachImageToActor(
            this._UIinventory13[29],
            save.OriginPixelActor[2], floor(1671 + 53 * this._GenINFO[30]), 565, 1
        )
        this._UIinventory13On[29] = 1
        moveImageTo(this._UIinventory13[29], 1671
          + 53 * this._GenINFO[30], 548, 0.75, Easing.expoOut)
        this._UIinventory13[30] = imginstACTOR(this._IMGinstCaptBoat[0][floor(save.Captains[floor(30
          + this._GenINFO[30])][0])].clone())
        AdjustImgInst("height", this._UIinventory13[30], round(200 / Engine.SCALE))
        AdjustImgInst("width", this._UIinventory13[30], round(200 / Engine.SCALE))
        attachImageToActor(
            this._UIinventory13[30],
            save.OriginPixelActor[2], floor(1708 + 53 * this._GenINFO[30]), 547, 1
        )
        moveImageTo(this._UIinventory13[30], 1708
          + 53 * this._GenINFO[30], 530, 0.75, Easing.expoOut)
        this._UIinventory13On[30] = 1
        this._UIinventory13[31] = addImgInst("SailT"
          + Sailing("BuyCaptainCostType", 0, 0)
          + ".png")
        attachImageToActor(
            this._UIinventory13[31],
            save.OriginPixelActor[2], floor(1685 + 53 * this._GenINFO[30]), 627, 1
        )
        moveImageTo(this._UIinventory13[31], 1685
          + 53 * this._GenINFO[30], 610, 0.75, Easing.expoOut)
        this._UIinventory13On[31] = 1
if "r" in this._TRIGGEREDtext:
    for i in range(4):
        this._DN1 = 32 + i
        if this._DN1 == 32:
            if this._UIinventory13On[floor(this._DN1)] == 1:
                clearFiltersForImage(this._UIinventory13[floor(this._DN1)])
                removeImage(this._UIinventory13[floor(this._DN1)])
                this._UIinventory13On[floor(this._DN1)] = 0
        else:
            for index20 in range(len(this._UIinventory13[floor(this._DN1)])):
                if this._UIinventory13On[floor(this._DN1)][index20] == 1:
                    removeImage(this._UIinventory13[floor(this._DN1)][index20])
                    this._UIinventory13On[floor(this._DN1)][index20] = 0
    if this._GenINFO[32] >= 0:
        this._DL1 = CustomLists.IslandInfobox[floor(this._GenINFO[32])]
        this._DN1 = this._DL1[0]
        this._DN2 = this._DL1[1]
        if this._GenINFO[32] == 13:
            setFilterForImage(
                this._UIinventory13[32],
                createSaturationFilter(32)
            )
        elif this._GenINFO[32] == 12:
            setFilterForImage(
                this._UIinventory13[32],
                createBrightnessFilter(-50)
            )
        elif this._GenINFO[32] == 14:
            setFilterForImage(
                this._UIinventory13[32],
                createSaturationFilter(0)
            )
        elif this._GenINFO[32] == 15:
            setFilterForImage(
                this._UIinventory13[32],
                createGrayscaleFilter()
            )
        else:
            setFilterForImage(
                this._UIinventory13[32],
                createHueFilter(CustomLists.IslandInfobox[floor(this._GenINFO[32])][6])
            )
        attachImageToActor(this._UIinventory13[32], this.actor, floor(this._DN1), floor(this._DN2), 1)
        this._UIinventory13On[32] = 1
        this._UIinventory13[33][0] = addImgInst("SailT"
          + round(1 + 2 * this._GenINFO[32])
          + ".png")
        this._UIinventory13[33][1] = addImgInst("SailT"
          + round(1 + 2 * this._GenINFO[32])
          + ".png")
        AdjustImgInst("width", this._UIinventory13[33][0], -100)
        attachImageToActor(
            this._UIinventory13[33][0], this.actor,
            round(this._DN1 + (102 + getFont(261).getTextWidth(str(save.Number2Letter[floor(this._GenINFO[32] + 1)]))
              / Engine.SCALE / 2 * pow(-1, 1))), floor(this._DN2
              + 3), 1
        )
        this._UIinventory13On[33][0] = 1
        attachImageToActor(
            this._UIinventory13[33][1], this.actor,
            round(this._DN1 + (102 + getFont(261).getTextWidth(str(save.Number2Letter[floor(this._GenINFO[32] + 1)]))
              / Engine.SCALE / 2 * pow(-1, 2))), floor(this._DN2
              + 3), 1
        )
        this._UIinventory13On[33][1] = 1
        this._DN3 = 0
        for i in range(floor(this._GenINFO[32])):
            this._DN3 += CustomLists.IslandInfobox[i][2]
        for i in range(floor(this._DL1[2])):
            Sailing_entry = save.Sailing[3][round(this._DN3 + i)]
            this._UIinventory13[34][i] = addImgInst("Arti"
              + round(this._DN3 + i) + ".png")
            AdjustImgInst("width", this._UIinventory13[34][i], 200)
            AdjustImgInst("height", this._UIinventory13[34][i], 200)
            attachImageToActor(this._UIinventory13[34][i], this.actor, round(this._DN1
              + (76 - 22 * (this._DL1[2] - 1) + 46 * i)), floor(this._DN2
              + 81), 1)
            this._UIinventory13On[34][i] = 1
            if Sailing_entry >= 1:
                attachImageToActor(this._UIinventory13[35][i], this.actor, round(this._DN1
                  + (91 - 22 * (this._DL1[2] - 1) + 46 * i)), floor(this._DN2
                  + 97), 1)
                this._UIinventory13On[35][i] = 1
                if Sailing_entry == 2:
                    setFilterForImage(
                        this._UIinventory13[35][i],
                        createHueFilter(-60)
                    )
                elif Sailing_entry == 3:
                    setFilterForImage(
                        this._UIinventory13[35][i],
                        createHueFilter(-95)
                    )
                elif Sailing_entry == 4:
                    setFilterForImage(
                        this._UIinventory13[35][i],
                        createHueFilter(45)
                    )
                elif Sailing_entry == 5:
                    setFilterForImage(
                        this._UIinventory13[35][i],
                        createHueFilter(90)
                    )
                elif Sailing_entry == 6:
                    setFilterForImage(
                        this._UIinventory13[35][i],
                        createGrayscaleFilter()
                    )
                else:
                    clearFiltersForImage(this._UIinventory13[35][i])
            else:
                setFilterForImage(
                    this._UIinventory13[34][i],
                    createBrightnessFilter(-100)
                )
```

**Uses:** `AdjustImgInst`, `Sailing`, `_customEvent_W5stuffzz`, `addImgInst`, `charAt`, `clone`, `getTextWidth`, `get_height`, `get_width`, `get_x`, `get_y`, `imginstACTOR`, `indexOf`, `set_alpha`, `split`  
**Reads:** `Boats`, `Captains`, `CustomLists`, `DummyNumber5`, `DummyText3`, `Number2Letter`, `OriginPixelActor`, `SailChests`, `Sailing`  

### _customEvent_W5stuffzz

**Tables:** `GamingPalette[*][0]`, `GamingPalette[*][1]`, `GamingPalette[*][2]`, `RandoListo2[6][*]`, `RandoListo2[7][*]`

```python
if "c" in this._TRIGGEREDtext or "d" in this._TRIGGEREDtext:
    this._customEvent_Sailing()
else:
    i = "i" not in this._TRIGGEREDtext
    if "z" in this._TRIGGEREDtext:
        this._DL1 = []
        this._DL1.push(round(StringTools.replace(this._TRIGGEREDtext, "z", "")))
        this._DL1.push(0)
        this._DL1.push(getMouseX() - 14 + randomInt(-25, 25))
        this._DL1.push(getMouseY() - 30)
        this._DL1.push(7)
        this._GenINFO[39].push(this._DL1)
    if "e" in this._TRIGGEREDtext:
        for index in range(9):
            this._DN1 = index + 37
            if this._DN1 in (37, 39, 42, 999):
                if this._UIinventory13On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory13[floor(this._DN1)])
                    this._UIinventory13On[floor(this._DN1)] = 0
            else:
                for index2 in range(len(this._UIinventory13[floor(this._DN1)])):
                    if this._UIinventory13On[floor(this._DN1)][index2] == 1:
                        removeImage(this._UIinventory13[floor(this._DN1)][index2])
                        this._UIinventory13On[floor(this._DN1)][index2] = 0
    if "f" in this._TRIGGEREDtext:
        attachImageToActor(this._UIinventory13[37], this.actor, 18, 4, 1)
        this._UIinventory13On[37] = 1
    if "g" in this._TRIGGEREDtext:
        this._DN1 = 39
        if this._DN1 in (37, 39, 999, 999):
            if this._UIinventory13On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory13[floor(this._DN1)])
                this._UIinventory13On[floor(this._DN1)] = 0
        else:
            for index3 in range(len(this._UIinventory13[floor(this._DN1)])):
                if this._UIinventory13On[floor(this._DN1)][index3] == 1:
                    removeImage(this._UIinventory13[floor(this._DN1)][index3])
                    this._UIinventory13On[floor(this._DN1)][index3] = 0
        this._DN1 = 40
        if this._DN1 in (37, 39, 999, 999):
            if this._UIinventory13On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory13[floor(this._DN1)])
                this._UIinventory13On[floor(this._DN1)] = 0
        else:
            for index4 in range(len(this._UIinventory13[floor(this._DN1)])):
                if this._UIinventory13On[floor(this._DN1)][index4] == 1:
                    removeImage(this._UIinventory13[floor(this._DN1)][index4])
                    this._UIinventory13On[floor(this._DN1)][index4] = 0
    if "h" in this._TRIGGEREDtext:
        if this._GenINFO[36] == 0:
            this._UIinventory13[39] = addImgInst("GamingFert.png")
            attachImageToActor(this._UIinventory13[39], this.actor, 124, 43, 1)
            this._UIinventory13On[39] = 1
        elif this._GenINFO[36] == 1:
            this._UIinventory13[39] = addImgInst("GamingMut.png")
            attachImageToActor(this._UIinventory13[39], this.actor, 40, 58, 1)
            this._UIinventory13On[39] = 1
        elif this._GenINFO[36] == 2:
            this._UIinventory13[39] = addImgInst("GamingBox.png")
            attachImageToActor(this._UIinventory13[39], this.actor, 40, 58, 1)
            this._UIinventory13On[39] = 1
        elif this._GenINFO[36] == 3:
            this._UIinventory13[39] = addImgInst("GamingSpr.png")
            attachImageToActor(this._UIinventory13[39], this.actor, 40, 58, 1)
            this._UIinventory13On[39] = 1
        elif this._GenINFO[36] == 4:
            this._GenINFO[204] = -1
            this._GenINFO[205] = 1
            this._UIinventory13[39] = addImgInst("GamingPal.png")
            attachImageToActor(this._UIinventory13[39], this.actor, 40, 58, 1)
            this._UIinventory13On[39] = 1
            this._UIinventory13[40] = []
            this._UIinventory13On[40] = []
            for s in range(37):
                if save.Spelunk[9][s] == 0:
                    this._UIinventory13[40].push(getExternalImage("GamingHexB.png").clone())
                else:
                    this._UIinventory13[40].push(getExternalImage("GamingHex.png").clone())
                if save.Spelunk[9][s] > 0.5:
                    i = this._UIinventory13[40][s]
                    temp = 255
                    r = 255
                    o = 255
                    if null == o:
                        o = 0
                    if null == temp:
                        temp = 0
                    if null == r:
                        r = 0
                    u = floor(CustomLists.GamingPalette[s][0])
                    g = floor(CustomLists.GamingPalette[s][1])
                    l = floor(CustomLists.GamingPalette[s][2])
                    if null == l:
                        l = 0
                    if null == g:
                        g = 0
                    if null == u:
                        u = 0
                    imageSwapColor(i, r << 16 | temp << 8 | o, u << 16 | g << 8 | l)
                this._UIinventory13[40][s] = new BitmapWrapper(new Bitmap(this._UIinventory13[40][s]))
                attachImageToActor(this._UIinventory13[40][s], this.actor, round(80
                  + floor((s + 0.5) / 7.5) % 2
                  * -33 + 66 * ceil(s - floor(7.5 * floor((s + 0.5) / 7.5)))), round(91
                  + 56 * floor((s + 0.5) / 7.5)), 1)
                this._UIinventory13On[40].push(1)
            this._UIinventory13[40].push(addImgInst("Blank.png"))
            attachImageToActor(
                this._UIinventory13[40][37], this.actor,
                floor(30 * save.OptionsListAccount[411]), 0, 1
            )
            this._UIinventory13On[40].push(1)
            for s in range(13):
                this._UIinventory13[40].push(addImgInst("GamingHexS.png"))
                attachImageToActor(this._UIinventory13[40][38 + s], this.actor, 0, 0, 1)
                this._UIinventory13[40][38 + s].set_alpha(0)
                this._UIinventory13On[40].push(1)
            this._UIinventory13[40].push(addImgInst("GamingHexS.png"))
            attachImageToActor(this._UIinventory13[40][51], this.actor, 608, 254, 1)
            this._UIinventory13[40][51].set_alpha(0)
            this._UIinventory13On[40].push(1)
    if "i" in this._TRIGGEREDtext and this._UIinventory13On[37] == 1:
        if "i0" == this._TRIGGEREDtext:
            if this._GenINFO[70] == 1:
                for s in range(len(this._UIinventory13[44])):
                    if this._UIinventory13On[44][s] == 1:
                        this._UIinventory13[44][s].set_rotation(16
                          * Trigg("sin", 0.77 * s, 0.5))
                for s in range(len(this._UIinventory13[45])):
                    if this._UIinventory13On[45][s] == 1:
                        this._UIinventory13[45][s].set_rotation(16
                          * Trigg("sin", 0.77 * s, 0.5))
            for s in range(25):
                if this._UIinventory13On[38][s] == 1 and this._GenINFO[57] == -1:
                    this._UIinventory13[38][s].set_rotation(16
                      * Trigg("sin", 0.77 * s, 0.5))
            if this._GenINFO[42] != -1:
                this._DN1 = 25 + this._GenINFO[42]
                save.GamingSprout[floor(this._DN1)][4] = max(70, min(655, getMouseX()
                  - 21))
                save.GamingSprout[floor(this._DN1)][5] = max(70, min(383, getMouseY()
                  - 12))
                setXForImage(
                    this._UIinventory13[38][floor(this._DN1)],
                    save.GamingSprout[floor(this._DN1)][4]
                )
                setYForImage(
                    this._UIinventory13[38][floor(this._DN1)],
                    save.GamingSprout[floor(this._DN1)][5]
                )
                GrowImgInstREAL(this._UIinventory13[38][floor(this._DN1)], 1, 1, 1, "RepositionImgInst_BotMidCenter")
        else:
            for s in range(25): # walks save.GamingSprout[0..24]
                if this._UIinventory13On[38][s] == 0
                    or this._GenINFO[38][s] != save.GamingSprout[s][3]:
                    this._GenINFO[38][s] = save.GamingSprout[s][3]
                    if this._UIinventory13On[38][s] == 1:
                        removeImage(this._UIinventory13[38][s])
                        this._UIinventory13On[38][s] = 0
                    if save.GamingSprout[s][1] > 0:
                        this._UIinventory13[38][s] = getExternalImage("GamingPlant"
                          + save.Number2Letter[floor(save.GamingSprout[s][1])]
                          + min(save.GamingSprout[s][3], GamingStatType("SproutMaxEvo", 0, 0))
                          + ".png").clone()
                        if save.GamingSprout[s][2] >= 0:
                            i = this._UIinventory13[38][s]
                            o = 255
                            temp = 255
                            r = 255
                            if null == temp:
                                temp = 0
                            if null == r:
                                r = 0
                            u = floor(CustomLists.GamingPalette[floor(save.GamingSprout[s][2])][0])
                            g = floor(CustomLists.GamingPalette[floor(save.GamingSprout[s][2])][1])
                            l = floor(CustomLists.GamingPalette[floor(save.GamingSprout[s][2])][2])
                            if null == l:
                                l = 0
                            if null == g:
                                g = 0
                            if null == u:
                                u = 0
                            imageSwapColor(i, r << 16 | temp << 8 | o, u << 16 | g << 8 | l)
                        this._UIinventory13[38][s] = new BitmapWrapper(new Bitmap(this._UIinventory13[38][s]))
                        GrowImgInstREAL(this._UIinventory13[38][s], 1, 1, 1, "OriginBotMidCenter")
                        attachImageToActor(
                            this._UIinventory13[38][s], this.actor,
                            floor(save.GamingSprout[s][4]),
                            floor(save.GamingSprout[s][5]), 1
                        )
                        GrowImgInstREAL(this._UIinventory13[38][s], 1, 1, 1, "RepositionImgInst_BotMidCenter")
                        this._UIinventory13[38][s].set_scaleX(0)
                        this._UIinventory13[38][s].set_scaleY(0)
                        if not (this._GenINFO[70] != 1
                            and this._GenINFO[57] == -1
                            and this._GenINFO[53] == -1):
                            this._UIinventory13[38][s].set_alpha(0)
                        GrowImgInstREAL(this._UIinventory13[38][s], 100, 100, 0.8, "Bounce Out")
                        this._UIinventory13On[38][s] = 1
            for s in range(9): # walks save.Number2Letter[0..8]
                if str(save.Number2Letter[s]) in str(save.Gaming[6]):
                    this._DN1 = 25 + s
                    if this._UIinventory13On[38][floor(this._DN1)] == 0:
                        if s == 3:
                            this._UIinventory13[38][floor(this._DN1)] = addImgInst("GamingItem3_"
                              + min(15, min(9, save.GamingSprout[28][2])
                              + floor(max(0, (save.GamingSprout[28][2] - 9) / 5)))
                              + ".png")
                        elif s == 4:
                            if save.GamingSprout[29][1] == 1:
                                this._UIinventory13[38][floor(this._DN1)] = addImgInst("GamingItem4.png")
                            else:
                                this._UIinventory13[38][floor(this._DN1)] = addImgInst("GamingItem4b.png")
                        elif save.GemItemsPurchased[131] > 0.5 and s == 0:
                            this._UIinventory13[38][floor(this._DN1)] = addImgInst("GamingItem0b.png")
                        else:
                            this._UIinventory13[38][floor(this._DN1)] = addImgInst("GamingItem"
                              + s + ".png")
                        GrowImgInstREAL(this._UIinventory13[38][floor(this._DN1)], 1, 1, 1, "OriginBotMidCenter")
                        attachImageToActor(
                            this._UIinventory13[38][floor(this._DN1)], this.actor,
                            floor(save.GamingSprout[floor(this._DN1)][4]),
                            floor(save.GamingSprout[floor(this._DN1)][5]), 1
                        )
                        GrowImgInstREAL(this._UIinventory13[38][floor(this._DN1)], 1, 1, 1, "RepositionImgInst_BotMidCenter")
                        this._UIinventory13[38][floor(this._DN1)].set_scaleX(0)
                        this._UIinventory13[38][floor(this._DN1)].set_scaleY(0)
                        GrowImgInstREAL(this._UIinventory13[38][floor(this._DN1)], 100, 100, 0.8, "Bounce Out")
                        this._UIinventory13On[38][floor(this._DN1)] = 1
            if this._UIinventory13On[39] == 1:
                if this._UIinventory13On[38][27] == 1:
                    setOrderForImage(
                        this._UIinventory13[38][27],
                        getOrderForImage(this._UIinventory13[37]) + 1
                    )
                if this._UIinventory13On[38][32] == 1:
                    setOrderForImage(
                        this._UIinventory13[38][32],
                        getOrderForImage(this._UIinventory13[37]) + 1
                    )
                for index5 in range(35):
                    if this._UIinventory13On[38][index5] == 1:
                        setOrderForImage(
                            this._UIinventory13[38][index5],
                            getOrderForImage(this._UIinventory13[37]) + 1
                        )
    if "k" in this._TRIGGEREDtext:
        if this._UIinventory13On[41][0] == 0:
            this._FadeLog = 100
            for s in range(10):
                if this._UIinventory13On[41][s] == 0:
                    this._UIinventory13[41][s] = addImgInst("LogCard0.png")
                    GrowImgInstREAL(this._UIinventory13[41][s], 1, 1, 1, "OriginBotMidCenter")
                    attachImageToActor(this._UIinventory13[41][s], this.actor, 98
                      + 128 * (s - 5 * floor(s / 5)), 151
                      + 164 * floor(s / 5), 1)
                    GrowImgInstREAL(this._UIinventory13[41][s], 1, 1, 1, "RepositionImgInst_BotMidCenter")
                    this._UIinventory13On[41][s] = 1
            for s in range(40):
                if this._UIinventory13On[38][s] == 1:
                    fadeImageTo(this._UIinventory13[38][s], 0, 0.5, Easing.linear)
        if this._GenINFO[53] == 0.5:
            GrowImgInstREAL(this._UIinventory13[41][floor(this._GenINFO[55])], 0, 100, 0.1, "none")
            this._GenINFO[53] = 1
            runLater(100, this.actor) given i:
                removeImage(this._UIinventory13[41][floor(this._GenINFO[55])])
                this._UIinventory13[41][floor(this._GenINFO[55])] = addImgInst("LogCard"
                  + round(1 + this._GenINFO[54][floor(this._GenINFO[55])])
                  + ".png")
                GrowImgInstREAL(this._UIinventory13[41][floor(this._GenINFO[55])], 1, 1, 1, "OriginBotMidCenter")
                attachImageToActor(this._UIinventory13[41][floor(this._GenINFO[55])], this.actor, floor(98
                  + 128 * (this._GenINFO[55] - 5 * floor(this._GenINFO[55] / 5))), 151
                  + 164 * floor(this._GenINFO[55]
                  / 5), 1)
                GrowImgInstREAL(this._UIinventory13[41][floor(this._GenINFO[55])], 1, 1, 1, "RepositionImgInst_BotMidCenter")
                this._UIinventory13[41][floor(this._GenINFO[55])].set_scaleX(0)
                GrowImgInstREAL(this._UIinventory13[41][floor(this._GenINFO[55])], 100, 100, 0.1, "none")
                runLater(1000 * (1 - 0.5 * this._GenINFO[213]), this.actor) given i:
                    if this._GenINFO[54][floor(this._GenINFO[55])] == 0:
                        this._GenINFO[72] = 1
                        this._GenINFO[37] += 3600
                          * CustomLists.RandoListo2[7][floor(max(0, min(this._GenINFO[52], 12)))]
                        this._GenINFO[52] = round(this._GenINFO[52] + 1)
                        if GamingStatType("SuperBitType", 56, 0) == 1:
                            save.OptionsListAccount[497] = max(round(this._GenINFO[52]), save.OptionsListAccount[497])
                        removeImage(this._UIinventory13[41][floor(this._GenINFO[55])])
                        this._UIinventory13[41][floor(this._GenINFO[55])] = addImgInst("LogCard0.png")
                        GrowImgInstREAL(this._UIinventory13[41][floor(this._GenINFO[55])], 1, 1, 1, "OriginBotMidCenter")
                        attachImageToActor(this._UIinventory13[41][floor(this._GenINFO[55])], this.actor, floor(98
                          + 128 * (this._GenINFO[55] - 5 * floor(this._GenINFO[55] / 5))), 151
                          + 164 * floor(this._GenINFO[55]
                          / 5), 1)
                        GrowImgInstREAL(this._UIinventory13[41][floor(this._GenINFO[55])], 1, 1, 1, "RepositionImgInst_BotMidCenter")
                        this._TRIGGEREDtext = "l"
                        this._customEvent_W5stuffzz()
                        runLater(1000 * (1 - 0.45 * this._GenINFO[213]), this.actor):
                            this._GenINFO[72] = 0
                            this._GenINFO[53] = 0
                        this._DL1 = []
                        for s in range(floor(CustomLists.RandoListo2[6][floor(min(this._GenINFO[52], 9))])):
                            this._DN1 = randomInt(0, 9)
                            while this._DN1 in this._DL1:
                                this._DN1 = randomInt(0, 9)
                            this._DL1.push(this._DN1)
                        this._GenINFO[54][0] = 0
                        this._GenINFO[54][1] = 0
                        this._GenINFO[54][2] = 0
                        this._GenINFO[54][3] = 0
                        this._GenINFO[54][4] = 0
                        this._GenINFO[54][5] = 0
                        this._GenINFO[54][6] = 0
                        this._GenINFO[54][7] = 0
                        this._GenINFO[54][8] = 0
                        this._GenINFO[54][9] = 0
                        for s in range(len(this._DL1)):
                            this._GenINFO[54][floor(this._DL1[s])] = 1
                        this._DL1 = []
                    else:
                        for index6 in range(10):
                            GrowImgInstREAL(this._UIinventory13[41][index6], 0, 0, round(1
                              - 0.35 * this._GenINFO[213]), "Strong Out")
                            n = [this.attributeTweens._FadeLog]
                            if null == n[0]:
                                n[0] = new TweenFloat()
                                n[0].doOnUpdate() with t = n:
                                    this._FadeLog = t[0].value
                                this.attributeTweens._FadeLog = n[0]
                            n[0].tween(this._FadeLog, 0, Easing.expoOut, floor(1000
                              * round(1 - 0.35 * this._GenINFO[213])))
                        runLater(1000 * (1 - 0.35
                          * this._GenINFO[213]), this.actor) given i:
                            this._GenINFO[53] = -1
                            for n in range(10):
                                if this._UIinventory13On[41][n] == 1:
                                    removeImage(this._UIinventory13[41][n])
                                    this._UIinventory13On[41][n] = 0
                            for n in range(40):
                                if this._UIinventory13On[38][n] == 1:
                                    fadeImageTo(this._UIinventory13[38][n], 1, 0.5, Easing.linear)
    if "l" in this._TRIGGEREDtext:
        for s in range(round(4 - 2 * this._GenINFO[213])):
            runLater(200 * s, this.actor):
                GrowImgInstREAL(this._UIinventory13[41][0], 0, 100, 0.1, "none")
                GrowImgInstREAL(this._UIinventory13[41][1], 0, 100, 0.1, "none")
                GrowImgInstREAL(this._UIinventory13[41][2], 0, 100, 0.1, "none")
                GrowImgInstREAL(this._UIinventory13[41][3], 0, 100, 0.1, "none")
                GrowImgInstREAL(this._UIinventory13[41][4], 0, 100, 0.1, "none")
                GrowImgInstREAL(this._UIinventory13[41][5], 0, 100, 0.1, "none")
                GrowImgInstREAL(this._UIinventory13[41][6], 0, 100, 0.1, "none")
                GrowImgInstREAL(this._UIinventory13[41][7], 0, 100, 0.1, "none")
                GrowImgInstREAL(this._UIinventory13[41][8], 0, 100, 0.1, "none")
                GrowImgInstREAL(this._UIinventory13[41][9], 0, 100, 0.1, "none")
        n = 0
        i = round(4 - 2 * this._GenINFO[213])
        while n < i:
            s = [n++]
            runLater(1000 * (0.2 * s[0] + 0.1), this.actor) with t = s given i:
                this._DRI = t[0]
                this._DL1 = []
                i = 0
                n = floor(CustomLists.RandoListo2[6][floor(min(this._GenINFO[52], 9))])
                while i < n:
                    i += 1
                    this._DN1 = randomInt(0, 9)
                    while this._DN1 in this._DL1:
                        this._DN1 = randomInt(0, 9)
                    this._DL1.push(this._DN1)
                for n in range(10):
                    removeImage(this._UIinventory13[41][n])
                    if this._DRI == round(3 - 2 * this._GenINFO[213]):
                        this._UIinventory13[41][n] = addImgInst("LogCard0.png")
                    elif n in this._DL1:
                        this._UIinventory13[41][n] = addImgInst("LogCard2.png")
                    else:
                        this._UIinventory13[41][n] = addImgInst("LogCard"
                          + (this._DRI + 1 - 2 * floor((this._DRI + 1) / 2))
                          + ".png")
                    GrowImgInstREAL(this._UIinventory13[41][n], 1, 1, 1, "OriginBotMidCenter")
                    attachImageToActor(this._UIinventory13[41][n], this.actor, 98
                      + 128 * (n - 5 * floor(n / 5)), 151
                      + 164 * floor(n / 5), 1)
                    GrowImgInstREAL(this._UIinventory13[41][n], 1, 1, 1, "RepositionImgInst_BotMidCenter")
                    this._UIinventory13[41][n].set_scaleX(0)
                    GrowImgInstREAL(this._UIinventory13[41][n], 100, 100, 0.1, "none")
    if "m" in this._TRIGGEREDtext and this._UIinventory13On[42] == 0:
        attachImageToActor(this._UIinventory13[42], this.actor, floor(this._GenINFO[56][0]
          - 11), floor(this._GenINFO[56][1]
          - 11), 1)
        this._UIinventory13On[42] = 1
        this._UIinventory13[42].set_alpha(1)
        if this._UIinventory13On[43][0] == 0:
            attachImageToActor(this._UIinventory13[43][0], this.actor, floor(this._GenINFO[58][0]
              - 57), 420, 1)
            this._UIinventory13On[43][0] = 1
            this._UIinventory13[43][0].set_alpha(1)
        if this._UIinventory13On[43][1] == 0:
            attachImageToActor(this._UIinventory13[43][1], this.actor, floor(this._GenINFO[58][1]
              - 57), 61, 1)
            this._UIinventory13On[43][1] = 1
            this._UIinventory13[43][1].set_alpha(1)
        AdjustImgInst("height", this._UIinventory13[43][1], -100)
        for index7 in range(40):
            if this._UIinventory13On[38][index7] == 1:
                fadeImageTo(this._UIinventory13[38][index7], 0, 0.5, Easing.linear)
    if "j" in this._TRIGGEREDtext:
        if "j0" == this._TRIGGEREDtext:
            if this._GenINFO[43][0] == 0:
                this._GenINFO[43][0] = 1
                this._DN1 = floor(pow(save.GamingSprout[25][1]
                  * (1 + GamingStatType("ImportItemBonus", 0, 0) / 100)
                  / 3600, 0.75))
                n = 0
                while n < 25:
                    s = n
                    n += 1
                    if s < GamingStatType("SproutCapacity", 0, 0)
                        and this._DN1 > 0
                        and save.GamingSprout[s][3] == -1:
                        save.GamingSprout[s][3] = 0
                        this._DN1 -= 1
                this._GenINFO[37] += 1
                if randomFloat() >= min(0.82, GamingStatType("SaveSprinkler", 0, 0) + GamingStatType("PaletteBonus", 16, 0) / 100):
                    save.GamingSprout[25][1] = 0
                spinImageTo(this._UIinventory13[38][25], 16, 0.5, Easing.quadOut)
                runLater(500, this.actor) given i:
                    spinImageTo(this._UIinventory13[38][25], -16, 1, Easing.quadInOut)
                    runLater(1000, this.actor):
                        spinImageTo(this._UIinventory13[38][25], 0, 0.5, Easing.quadIn)
                for s in range(15):
                    runLater(100 * s, this.actor):
                        this._DL1 = []
                        this._DL1.push(randomInt(-15, 15))
                        this._DL1.push(0)
                        this._DL1.push(randomInt(0, 42) + save.GamingSprout[25][4])
                        this._DL1.push(save.GamingSprout[25][5] - 8)
                        this._DL1.push(2)
                        this._DL1.push(0)
                        this._DL1.push(addImgInst("ParticleY.png"))
                        attachImageToActor(this._DL1[6], this.actor, floor(this._DL1[2]), floor(this._DL1[3]), 1)
                        this._GenINFO[39].push(this._DL1)
                runLater(2000, this.actor):
                    this._GenINFO[43][0] = 0
                    this._UIinventory13[38][25].set_rotation(0)
        elif "j1" == this._TRIGGEREDtext:
            if this._GenINFO[43][1] == 0:
                this._GenINFO[43][1] = 1
                this._DN1 = floor(pow(save.GamingSprout[26][1] / 3600, 0.44))
                this._DN1 = round(
                    this._DN1
                    * (
                        1
                        + (
                            25 * RandomEvent("FractalIslandBonus", 4, 999)
                            + GetBribeBonus("37" = Nugget Fabrication)
                            + ArcadeBonus(31 = +{% Nugget Regen)
                        ) / 100
                    )
                    * (1 + Summoning("VotingBonusz", 22, 0) / 100)
                )
                if this._DN1 > 0:
                    n = 0
                    while n < floor(this._DN1):
                        s = [n++]
                        runLater(1600 * s[0], this.actor) with t = s:
                            this._DL1 = []
                            this._DL1.push(300 + 40 * t[0])
                            this._DL1.push(0)
                            this._DL1.push(save.GamingSprout[26][4] + 8)
                            this._DL1.push(save.GamingSprout[26][5] + 8)
                            this._DL1.push(4)
                            this._DL1.push(
                                GamingStatType("ImportItemBonus", 1, 0)
                                  * (1 / pow(randomFloatBetween(0.00001, 1), 0.64))
                                * (
                                    1
                                    + save.Dream[9]
                                    * save.OptionsListAccount[192] / 100
                                )
                            )
                            this._GenINFO[39].push(this._DL1)
                            if save.Dream[9] > 0:
                                save.OptionsListAccount[192] += 1
                n = 0
                save.GamingSprout[26][1] = 0
                while n < 3:
                    s = [n++]
                    runLater(1100 * s[0], this.actor) with i = s given n:
                        GrowImgInstREAL(this._UIinventory13[38][26], 90, 110, 0.4, "Strong Out")
                        spinImageTo(this._UIinventory13[38][26], -10, 0.4, Easing.quadOut)
                        moveImageBy(this._UIinventory13[38][26], 9, -21, 0.4, Easing.quadOut)
                        runLater(500, this.actor) with i = i:
                            if i[0] == 2:
                                GrowImgInstREAL(this._UIinventory13[38][26], 100, 100, 0.4, "Strong Out")
                            else:
                                GrowImgInstREAL(this._UIinventory13[38][26], 110, 90, 0.4, "Strong Out")
                            spinImageTo(this._UIinventory13[38][26], 0, 0.45, Easing.quadInOut)
                            moveImageBy(this._UIinventory13[38][26], -9, 21, 0.4, Easing.quadOut)
                runLater(6000, this.actor):
                    this._GenINFO[43][1] = 0
                    this._UIinventory13[38][26].set_rotation(0)
        elif "j2" == this._TRIGGEREDtext:
            this._GenINFO[51] = if this._GenINFO[51] != 0 then 0 else 1
            if this._GenINFO[43][2] == 0:
                this._GenINFO[43][2] = 1
                runLater(150, this.actor) given t:
                    this._DN1 = floor(pow(save.GamingSprout[27][1]
                      * (1 + GamingStatType("ImportItemBonus", 2, 0) / 100)
                      / 3600, 0.85))
                    if this._DN1 > 0:
                        if this._DN1 > 100:
                            save.Gaming[9] += max(0, this._DN1 - 100)
                        for index8 in range(floor(min(100, this._DN1))):
                            runLater(80 * index8, this.actor):
                                this._DL1 = []
                                this._DL1.push(randomInt(1, 360))
                                this._DL1.push(0)
                                this._DL1.push(save.GamingSprout[27][4] + 8)
                                this._DL1.push(save.GamingSprout[27][5] + 8)
                                if randomFloat() < GamingStatType("PaletteBonus", 31, 0) / 100:
                                    this._DL1.push(12)
                                    save.Gaming[9] += 50
                                else:
                                    this._DL1.push(5)
                                    save.Gaming[9] += 1
                                this._DL1.push(randomInt(19, 30))
                                this._GenINFO[39].push(this._DL1)
                    save.GamingSprout[27][1] = 0
                spinImageTo(this._UIinventory13[38][27], 0, 0.5, Easing.linear)
                GrowImgInstREAL(this._UIinventory13[38][27], 132
                  * round(2 * floor(this._GenINFO[48][0]) + 1), 71, 0.13, "Strong Out")
                runLater(130, this.actor):
                    GrowImgInstREAL(this._UIinventory13[38][27], 100
                      * round(2 * floor(this._GenINFO[48][0])
                      + 1), 100, 1.9, "Bounce Out")
                runLater(5000, this.actor):
                    this._GenINFO[43][2] = 0
                    this._GenINFO[48][3] = -99
        elif "j3" == this._TRIGGEREDtext:
            this._GenINFO[51] = if this._GenINFO[51] != 0 then 0 else 2
        elif "j4" == this._TRIGGEREDtext:
            this._DN1 = 0
            for index9 in range(25): # walks save.GamingSprout[0..24]
                if save.GamingSprout[index9][1] > 0:
                    this._DN1 += 1
            if this._DN1 == 0 and this._GenINFO[43][4] == 0:
                this._GenINFO[43][4] = 1
                if save.GamingSprout[29][1] == 1:
                    save.GamingSprout[29][1] = 0
                else:
                    save.GamingSprout[29][1] = 1
                if this._UIinventory13On[38][29] == 1:
                    removeImage(this._UIinventory13[38][29])
                if save.GamingSprout[29][1] == 1:
                    this._UIinventory13[38][29] = addImgInst("GamingItem4.png")
                else:
                    this._UIinventory13[38][29] = addImgInst("GamingItem4b.png")
                GrowImgInstREAL(this._UIinventory13[38][29], 1, 1, 1, "OriginBotMidCenter")
                attachImageToActor(
                    this._UIinventory13[38][29], this.actor,
                    floor(save.GamingSprout[29][4]),
                    floor(save.GamingSprout[29][5]), 1
                )
                GrowImgInstREAL(this._UIinventory13[38][29], 1, 1, 1, "RepositionImgInst_BotMidCenter")
                this._UIinventory13On[38][29] = 1
                if save.GamingSprout[29][1] == 1:
                    GrowImgInstREAL(this._UIinventory13[38][29], 132, 71, 0.13, "Strong Out")
                    runLater(130, this.actor):
                        GrowImgInstREAL(this._UIinventory13[38][29], 100, 100, 1.9, "Bounce Out")
                else:
                    GrowImgInstREAL(this._UIinventory13[38][29], 132, 71, 1.95, "Normal Out")
                    runLater(2000, this.actor):
                        GrowImgInstREAL(this._UIinventory13[38][29], 100, 100, 1, "none")
                runLater(3000, this.actor):
                    this._GenINFO[43][4] = 0
        elif "j5" == this._TRIGGEREDtext:
            if this._GenINFO[53] == -1 and 80000 - save.GamingSprout[30][1] < 1:
                this._GenINFO[52] = 1
                this._GenINFO[53] = 1
                runLater(1600, this.actor):
                    this._GenINFO[53] = 0
                this._GenINFO[54][0] = 0
                this._GenINFO[54][1] = 0
                this._GenINFO[54][2] = 0
                this._GenINFO[54][3] = 0
                this._GenINFO[54][4] = 0
                this._GenINFO[54][5] = 0
                this._GenINFO[54][6] = 0
                this._GenINFO[54][7] = 0
                this._GenINFO[54][8] = 0
                this._GenINFO[54][9] = 0
                this._GenINFO[54][randomInt(0, 9)] = 1
                this._TRIGGEREDtext = "kl"
                this._customEvent_W5stuffzz()
                if randomFloat() > min(0.8, (GamingStatType("ImportItemBonus", 5, 0) + GamingStatType("PaletteBonus", 9, 0)) / 100):
                    save.GamingSprout[30][1] = 0
        elif "j6" == this._TRIGGEREDtext:
            if this._GenINFO[57] == -1:
                this._DL1 = []
                this._DL1.push(379)
                this._DL1.push(227)
                this._GenINFO[56] = this._DL1
                this._DL1 = []
                this._DL1.push(323)
                this._DL1.push(323)
                this._GenINFO[58] = this._DL1
                this._GenINFO[57] = 0
                this._GenINFO[59] = randomInt(0, 20)
                this._GenINFO[60] = 0
                this._DL1 = []
                this._DL1.push(0)
                this._DL1.push(0)
                this._DL1.push(0)
                this._GenINFO[61] = this._DL1
                this._GenINFO[62] = 0
                this._GenINFO[63][0] = 0
                this._GenINFO[63][1] = 0
                this._GenINFO[64] = 0
                this._GenINFO[65] = 0
                this._GenINFO[66] = 0
                this._GenINFO[67] = 0
                this._DL1 = []
                this._DL1.push(0)
                this._DL1.push(0)
                this._GenINFO[69] = this._DL1
                this._PongScore = 0
                this._TRIGGEREDtext = "m"
                this._customEvent_W5stuffzz()
        elif "j7" == this._TRIGGEREDtext:
            if this._GenINFO[51] != 0:
                this._GenINFO[51] = 0
            else:
                this._GenINFO[51] = 3
                GrowImgInstREAL(this._UIinventory13[38][32], 132, 71, 0.13, "Strong Out")
                runLater(130, this.actor):
                    GrowImgInstREAL(this._UIinventory13[38][32], 100, 100, 1.9, "Bounce Out")
        elif "j8" == this._TRIGGEREDtext:
            if this._GenINFO[51] != 0:
                this._GenINFO[51] = 0
            else:
                this._GenINFO[51] = 4
                GrowImgInstREAL(this._UIinventory13[38][33], 132, 71, 0.13, "Strong Out")
                runLater(130, this.actor):
                    GrowImgInstREAL(this._UIinventory13[38][33], 100, 100, 1.9, "Bounce Out")
```

**Uses:** `AdjustImgInst`, `ArcadeBonus`, `GamingStatType`, `GetBribeBonus`, `GrowImgInstREAL`, `RandomEvent`, `Summoning`, `Trigg`, `_customEvent_Sailing`, `_customEvent_W5stuffzz`, `addImgInst`, `clone`, `doOnUpdate`, `push`, `set_alpha`, `set_rotation`, `set_scaleX`, `set_scaleY`, `tween`  
**Reads:** `CustomLists`, `Dream`, `Gaming`, `GamingSprout`, `GemItemsPurchased`, `Number2Letter`, `OptionsListAccount`, `Spelunk`  

### _event_

**Inputs:** `graphics`, `t`, `i`

**Tables:** `CloudsMap[*][0]`, `CloudsMap[*][2]`, `IslandInfo[*][1]`, `IslandInfo[*][5]`, `IslandInfo[*][7]`, `IslandInfobox[*]`, `IslandInfobox[*][0]`, `IslandInfobox[*][1]`, `IslandInfobox[*][2]`, `IslandInfobox[*][5]`

```python
if this.wrapper.enabled:
    if this._GenINFO[34] > 0:
        save.OptionsListAccount[124] += this._GenINFO[34]
        this._GenINFO[34] = 0
    if this._UIinventory13On[0] == 1 and this._GenINFO[18] == 0:
        if save.OptionsListAccount[403] == 0:
            graphics.setFont(getFont(101))
            graphics.drawString("S", 299, 45)
        if this._GenINFO[111] == 1 and this._GenINFO[32] == -1:
            graphics.setFont(getFont(33))
            for s in range(len(this._UIinventory13[1])): # walks save.Number2Letter[1..len(this._UIinventory13[1])]
                if this._UIinventory13On[1][s] == 1:
                    this._DT = str(save.Number2Letter[s + 1])
                    graphics.drawString(
                        this._DT, this._UIinventory13[1][s].get_x() / Engine.SCALE
                        + 11, this._UIinventory13[1][s].get_y() / Engine.SCALE + 2
                    )
            graphics.setFont(getFont(80))
            for s in range(len(this._UIinventory13[2])): # walks save.Boats[0..len(this._UIinventory13[2]) - 1]
                if this._UIinventory13On[2][s] == 1 and save.Boats[s][3] > 0.5:
                    this._DT = str(round(s + 1))
                    graphics.drawString(
                        this._DT, this._UIinventory13[2][s].get_x() / Engine.SCALE
                        + 36, this._UIinventory13[2][s].get_y() / Engine.SCALE + 29
                    )
        graphics.setFont(getFont(585))
        if this._GenINFO[88] == 0:
            this._DT = "Z"
        else:
            this._DT = "Y"
            graphics.drawString("耐", 76, 47)
        graphics.drawString(this._DT, 27, 39)
        if this._GenINFO[32] != 1:
            this._DT = if this._GenINFO[111] == 0 then "4" else "5"
            graphics.drawString(this._DT, 16, 177)
            if Sailing("ArtifactBonus", 9, 0) > 0:
                graphics.setFont(getFont(496))
                graphics.drawString("|", 17, 137)
        graphics.setFont(getFont(585))
        if this._GenINFO[211] == 1:
            this._DT = "肢"
            graphics.drawString("職", 73, 224)
        else:
            this._DT = "肥"
        graphics.drawString(this._DT, 18, 245)
        if this._GenINFO[212] == 1:
            this._DT = "肋"
            graphics.drawString("肉", 72, 313)
        else:
            this._DT = "肖"
        graphics.drawString(this._DT, 21, 313)
        if save.OptionsListAccount[124] > 10:
            for index in range(20): # walks save.Boats[0..19]
                if save.Boats[index][1] != -1:
                    save.Boats[index][4] += 0.03
                        * save.OptionsListAccount[124]
                        * (Sailing("BoatSpeed", index, 0) / 3600)
            save.OptionsListAccount[124] = 0.97 * save.OptionsListAccount[124]
        else:
            for index2 in range(20): # walks save.Boats[0..19]
                if save.Boats[index2][1] != -1:
                    save.Boats[index2][4] += save.OptionsListAccount[124]
                        * (Sailing("BoatSpeed", index2, 0) / 3600)
            save.OptionsListAccount[124] = 0
        for s in range(20): # walks save.Boats[0..19]
            if save.Boats[s][3] > 0.5 and save.Boats[s][1] != -1:
                this._TRIGGEREDtext = "c" + s
                this._customEvent_Sailing()
                this._TRIGGEREDtext = "d" + s
                this._customEvent_Sailing()
                this._TRIGGEREDtext = ""
        if this._GenINFO[32] >= 0:
            this._DL1 = CustomLists.IslandInfobox[floor(this._GenINFO[32])]
            this._DN1 = this._DL1[0]
            this._DN2 = this._DL1[1]
            graphics.setFont(getFont(261))
            this._DT = str(save.Number2Letter[floor(this._GenINFO[32] + 1)])
            graphics.drawString(
                this._DT,
                round(this._DN1 + (102 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2)), round(this._DN2
                  + 6)
            )
            graphics.setFont(getFont(472))
            this._DT = CommaNotation(CustomLists.IslandInfo[floor(this._GenINFO[32])][1])
              + "m"
            graphics.drawString(
                this._DT,
                round(this._DN1 + (102 - graphics.font.getTextWidth(this._DT + "|")
                  / Engine.SCALE / 2)), round(this._DN2
                  + 31)
            )
            graphics.drawString(
                "|",
                round(this._DN1 + (109 + graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE - graphics.font.getTextWidth(this._DT + "|")
                  / Engine.SCALE / 2)), round(this._DN2
                  + 28)
            )
            graphics.setFont(getFont(109))
            graphics.alpha = 0.6
            this._DT = "Minimum_Time:temp" + Sailing("Minimumtraveltime", 0, 0) + "min"
            graphics.drawString(
                this._DT,
                round(this._DN1 + (102 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2)), round(this._DN2
                  + 47)
            )
            graphics.alpha = 1
            graphics.setFont(getFont(109))
            graphics.drawString("#", round(this._DN1 + 29), round(this._DN2 + 66))
            this._DN3 = 0
            for s in range(floor(this._GenINFO[32])):
                this._DN3 += CustomLists.IslandInfobox[s][2]
            this._DN4 = 0
            for s in range(floor(this._DL1[2])):
                if save.Sailing[3][floor(this._DN3 + s)] >= 1:
                    this._DN4 += 1
            this._DT = this._DN4 + ("/" + this._DL1[2])
            graphics.drawString(this._DT, round(this._DN1 + 148), round(this._DN2 + 70))
    if save.MenuType2 == 44:
        for s in range(18):
            if this._UIinventory13On[11][s] == 1
                and save.Sailing[0][floor(CustomLists.CloudsMap[s][2])] != -1:
                setXForImage(
                    this._UIinventory13[11][s],
                    CustomLists.CloudsMap[s][0] + 6
                    * Trigg("sin", s / 6.3, (40 + s % 3) / 100)
                )
        for s in range(len(this._GenINFO[10])):
            if this._GenINFO[10][s] == 1
                and save.Sailing[0][s] >= 0
                and this._UIinventory13On[12][s] == 1:
                this._DN1 = 1
                if this._GenINFO[32] >= 0
                    and CustomLists.IslandInfobox[floor(this._GenINFO[32])][5] == s:
                    this._DN1 = 0
                if this._DN1 == 1:
                    this._DN2 = str(CustomLists.IslandInfo[s][7]).split(",")[0]
                    this._DN3 = str(CustomLists.IslandInfo[s][7]).split(",")[1]
                    graphics.setFont(getFont(259))
                    this._DN4 = CustomLists.IslandInfo[s][5]
                    this._DT = NotateNumber(min(save.Sailing[0][s], this._DN4), "Big")
                      + ("/" + NotateNumber(this._DN4, "Big"))
                    if not (this._GenINFO[90] != -2
                        and this._DN2 + -40 > this._GenINFO[89][0] + -156
                        and this._DN2 + -40 < this._GenINFO[89][0] + 295
                        and this._DN3 + -32 > this._GenINFO[89][1] + -30
                        and this._DN3 + -32 < this._GenINFO[89][1] + 240):
                        this._DT2 = "CLOUD_" + s
                        graphics.drawString(
                            this._DT2,
                            round(min(this._DN2 + -40, round(this._DN2
                              + 113 - getFont(80).getTextWidth(this._DT)
                              / Engine.SCALE - graphics.font.getTextWidth(this._DT2)
                              / Engine.SCALE))), round(this._DN3
                              + -39)
                        )
                        if save.Sailing[0][s] >= CustomLists.IslandInfo[s][5]:
                            graphics.drawString("]", round(this._DN2
                              + -34), round(this._DN3
                              + -12))
                        graphics.setFont(getFont(80))
                        graphics.drawString(
                            this._DT,
                            round(this._DN2 + 117
                              - graphics.font.getTextWidth(this._DT)
                              / Engine.SCALE), this._DN3
                              + -32
                        )
        for s in range(16):
            if this._UIinventory13On[13][s] == 1:
                AdjustImgInst(
                    "width", this._UIinventory13[13][s], 15500
                    * min(
                        1,
                        save.Sailing[0][s]
                        / CustomLists.IslandInfo[s][5]
                    )
                )
        if this._UIinventory13On[0] == 1 and this._GenINFO[18] == 1:
            if this._GenINFO[21] == 1:
                this._GenINFO[20] = max(min(getMouseX() - 89, 780), 0)
                  / 780 * this._GenINFO[22]
            elif this._GenINFO[25] == 1:
                this._GenINFO[24] = max(min(getMouseX() - 114, 732), 0)
                  / 732 * this._GenINFO[26]
            graphics.setFont(getFont(348))
            graphics.drawString("p", round(81
              + this._GenINFO[20] / this._GenINFO[22]
              * 774), 237)
            graphics.drawString("p", round(106
              + this._GenINFO[24] / this._GenINFO[26]
              * 726), 443)
            graphics.setFont(getFont(6))
            if Sailing("CaptainSlotsUnlocked", 0, 0) == 6 and this._GenINFO[20] == 0:
                graphics.setFont(getFont(101))
                graphics.drawString("R", 1, 202)
                graphics.alpha = max(min(300 * Trigg("sin", 0, 1.6), 100), 0) / 100
                graphics.setFont(getFont(6))
                graphics.drawString(
                    "逊",
                    round(330 * abs(Trigg("sin", 0, 0.8)) - 31 + 87), 233
                )
            if Sailing("BoatSlotsUnlocked", 0, 0) == 5 and this._GenINFO[24] == 0:
                graphics.alpha = 1
                graphics.setFont(getFont(101))
                graphics.drawString("R", 26, 409)
                graphics.alpha = max(min(300 * Trigg("sin", 0, 1.6), 100), 0) / 100
                graphics.setFont(getFont(6))
                graphics.drawString(
                    "逊",
                    round(330 * abs(Trigg("sin", 0, 0.8)) - 31 + 115), 441
                )
            graphics.alpha = 1
            this._GenINFO[19] = floor(this._GenINFO[20]
              / ((this._GenINFO[22] + 5)
              / max(1, min(15, Sailing("CaptainSlotsUnlocked", 0, 0) + -2))))
            this._GenINFO[23] = floor(this._GenINFO[24]
              / ((this._GenINFO[26] + 5)
              / max(1, min(16, Sailing("BoatSlotsUnlocked", 0, 0) + -1))))
            if this._GenINFO[19] != this._GenINFO[27]:
                this._GenINFO[27] = this._GenINFO[19]
                this._TRIGGEREDtext = "p"
                this._customEvent_Sailing()
            if this._GenINFO[23] != this._GenINFO[28]:
                this._GenINFO[28] = this._GenINFO[23]
                this._TRIGGEREDtext = "p"
                this._customEvent_Sailing()
            for s in range(6):
                this._DN4 = s
                if s + this._GenINFO[19] < Sailing("CaptainSlotsUnlocked", 0, 0):
                    if save.Captains[floor(s + this._GenINFO[19])][0] < 0:
                        graphics.setFont(getFont(472))
                        this._DT = "BRUH"
                    elif this._GenINFO[111] == 1:
                        graphics.setFont(getFont(33))
                        this._DT = str(save.Number2Letter[floor(s
                          + this._GenINFO[19] + 1)])
                        graphics.drawString(this._DT, 133 * s + 161, 71)
                    graphics.setFont(getFont(319))
                    this._DN3 = save.Captains[floor(s + this._GenINFO[19])][3]
                    if this._DN3 > 19:
                        graphics.setFont(getFont(564))
                    elif this._DN3 > 14:
                        graphics.setFont(getFont(324))
                    elif this._DN3 > 9:
                        graphics.setFont(getFont(323))
                    elif this._DN3 > 4:
                        graphics.setFont(getFont(322))
                    graphics.drawString("=", round(96 + 133 * this._DN4), 122)
                    if this._DN3 >= 15:
                        Reg_ach_add_status(309, 10)
                    if this._DN3 >= 10:
                        Reg_ach_add_status(310, 10)
                    this._DT = str(round(this._DN3))
                    graphics.drawString(
                        this._DT,
                        round(108 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2 + 133
                          * this._DN4), 136
                    )
                    graphics.setFont(getFont(80))
                    getFont(80).set_letterSpacing(-1)
                    this._DT = NotateNumber(save.Captains[floor(s
                      + this._GenINFO[19])][4], "Big")
                      + ("/" + NotateNumber(Sailing("CaptainExpReq", s
                      + this._GenINFO[19], 0), "Big"))
                    graphics.drawString(
                        this._DT,
                        round(159 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2 + 133
                          * this._DN4), 127
                    )
                    getFont(80).set_letterSpacing(0)
                    graphics.setFont(getFont(348))
                    graphics.drawString("y", round(176 + 133 * this._DN4), 69)
                    graphics.setFont(getFont(348))
                    if save.Captains[floor(this._DN4 + this._GenINFO[19])][1] > -0.5:
                        graphics.drawString(
                            str(save.Number2Letter[floor(35
                              + save.Captains[floor(this._DN4
                              + this._GenINFO[19])][1])]), round(89
                              + 133 * this._DN4), 68
                        )
                    if save.Captains[floor(this._DN4 + this._GenINFO[19])][2] > -0.5:
                        graphics.drawString(
                            str(save.Number2Letter[floor(35
                              + save.Captains[floor(this._DN4
                              + this._GenINFO[19])][2])]), round(89
                              + 133 * this._DN4), 93
                        )
                    if this._GenINFO[35] == s + this._GenINFO[19]:
                        graphics.setFont(getFont(109))
                        for index3 in range(2):
                            this._DN5 = index3
                            if index3 == 0:
                                this._fonto = getFont(109)
                                this._DN1 = 1
                                for temp in range(len(save.Boats)):
                                    if save.Boats[temp][0] == this._GenINFO[35]:
                                        graphics.setFont(getFont(352))
                                        this._DN1 = 0
                                        this._DT = "Remove_from_boat_to_delete!"
                                        break
                                this._DN2 = 0
                                for temp in range(floor(min(30, len(save.Captains)))):
                                    if save.Captains[temp][0] != -1:
                                        this._DN2 += 1
                                if this._DN2 < 1.5:
                                    graphics.setFont(getFont(315))
                                    this._DN1 = 2
                                    this._DT = "Cant_delete_your_only_captain!"
                                if this._DN1 == 1:
                                    this._DT = "This_will_delete_your_captain"
                            else:
                                this._fonto = getFont(348)
                                graphics.setFont(getFont(348))
                                if "to_delete!" in this._DT:
                                    this._DN2 = 0
                                    for temp in range(len(save.Boats)):
                                        if save.Boats[temp][0] == this._GenINFO[35]
                                            and save.Boats[temp][1] > -0.5:
                                            this._DN2 = 1
                                            break
                                    this._DT = if this._DN2 == 1 then "Z_{{{{{{{{{{{{{" else "temp"
                                else:
                                    this._DT = "z_{{{{{{{{{{{{{"
                            this._DL1 = []
                            this._DL1.push(109)
                            this._DL1.push(1)
                            this._DL1.push("")
                            this._DL1.push(this._fonto)
                            this._DL2 = linesofText(this._DT, this._DL1)
                            for temp in range(len(this._DL2)):
                                this._DT = str(this._DL2[temp])
                                graphics.drawString(
                                    this._DT,
                                    round(148 - graphics.font.getTextWidth(this._DT)
                                      / Engine.SCALE / 2
                                      + 133 * this._DN4), round(157
                                      + 7 * (2 - len(this._DL2))
                                      + (14 * temp + 40 * this._DN5))
                                )
                    else:
                        graphics.setFont(getFont(109))
                        this._DN5 = 0
                        this._fonto = getFont(109)
                        this._DL1 = []
                        this._DL1.push(103)
                        this._DL1.push(1)
                        this._DL1.push("")
                        this._DL1.push(this._fonto)
                        this._DT = str(CaptainStatDisplay(this._DN4
                          + this._GenINFO[19], 0))
                        this._DL2 = linesofText(this._DT, this._DL1)
                        for r in range(len(this._DL2)):
                            this._DT = str(this._DL2[r])
                            graphics.drawString(
                                this._DT,
                                round(148 - graphics.font.getTextWidth(this._DT)
                                  / Engine.SCALE / 2 + 133
                                  * this._DN4), round(157
                                  + 7 * (2 - len(this._DL2))
                                  + (14 * r + 40 * this._DN5))
                            )
                        this._DN5 = 1
                        this._fonto = getFont(109)
                        this._DL1 = []
                        this._DL1.push(103)
                        this._DL1.push(1)
                        this._DL1.push("")
                        this._DL1.push(this._fonto)
                        this._DT = str(CaptainStatDisplay(this._DN4
                          + this._GenINFO[19], 1))
                        this._DL2 = linesofText(this._DT, this._DL1)
                        for r in range(len(this._DL2)):
                            this._DT = str(this._DL2[r])
                            graphics.drawString(
                                this._DT,
                                round(148 - graphics.font.getTextWidth(this._DT)
                                  / Engine.SCALE / 2 + 133
                                  * this._DN4), round(157
                                  + 7 * (2 - len(this._DL2))
                                  + (14 * r + 40 * this._DN5))
                            )
                else:
                    graphics.setFont(getFont(106))
                    graphics.drawString("&", round(83 + 133 * this._DN4), 62)
                    if this._DN4 + this._GenINFO[19] < Sailing("CaptainSlotsUnlocked", 0, 0) + 1:
                        graphics.setFont(getFont(484))
                        graphics.drawString("D", round(86 + 133 * this._DN4), 66)
                        graphics.setFont(getFont(33))
                        this._DN6 = save.Sailing[1][0]
                        this._DN7 = Sailing("NewCaptBoatSlot", 0, this._DN4
                          + this._GenINFO[19])
                        if this._DN6 < this._DN7:
                            graphics.setFont(getFont(74))
                        graphics.drawString(
                            str(NotateNumber(this._DN6, "Big")), round(119
                              + 133 * this._DN4), 183
                        )
                        graphics.drawString("]"
                          + NotateNumber(this._DN7, "Big"), round(121
                          + 133 * this._DN4), 197)
                        this._DT = "u"
                        if this._DN6 < this._DN7:
                            this._DT = "v"
                        graphics.setFont(getFont(348))
                        graphics.drawString(this._DT, round(170 + 133 * this._DN4), 184)
            t = 0
            while t < 5:
                s = t++
                this._DN4 = s
                if s + this._GenINFO[23] < Sailing("BoatSlotsUnlocked", 0, 0):
                    if not (save.Boats[floor(s + this._GenINFO[23])][3] < 0.5):
                        if this._GenINFO[111] == 1:
                            graphics.setFont(getFont(80))
                            this._DT = str(round(s + this._GenINFO[23] + 1))
                            graphics.drawString(this._DT, 152 * s + 211, 321)
                        if 1 in this._GenINFO[29]:
                            if isMouseDown():
                                this._GenINFO[185] -= 1
                                if this._GenINFO[185] <= 0:
                                    this._GenINFO[185] = 20
                                    this._DRI = 0
                                    this._TRIGGEREDtext = "q"
                                    this._customEvent_GardenETC()
                                    this._DRI = 1
                                    this._TRIGGEREDtext = "q"
                                    this._customEvent_GardenETC()
                                    this._DRI = 2
                                    this._TRIGGEREDtext = "q"
                                    this._customEvent_GardenETC()
                                    this._DRI = 3
                                    this._TRIGGEREDtext = "q"
                                    this._customEvent_GardenETC()
                                    this._DRI = 4
                                    this._TRIGGEREDtext = "q"
                                    this._customEvent_GardenETC()
                            graphics.setFont(getFont(348))
                            graphics.drawString("q", round(216 + 152 * this._DN4), 275)
                            graphics.drawString("t", round(115 + 152 * this._DN4), 339)
                            graphics.setFont(getFont(109))
                            this._DT = NotateNumber(Sailing("BoatValue", this._DN4
                              + this._GenINFO[23], 0), "Big")
                              + ("\\" + NotateNumber(Sailing("BoatValue", this._DN4
                              + this._GenINFO[23], 6), "Big"))
                            graphics.drawString(this._DT, round(161
                              + 152 * this._DN4), 342)
                            this._DT = NotateNumber(Sailing("BoatSpeed", this._DN4
                              + this._GenINFO[23], 4), "Big")
                              + ("\\" + NotateNumber(Sailing("BoatSpeed", this._DN4
                              + this._GenINFO[23], 6), "Big"))
                            graphics.drawString(this._DT, round(159
                              + 152 * this._DN4), 394)
                            for index4 in range(2):
                                graphics.setFont(getFont(33))
                                this._DN6 = max(
                                    0,
                                    save.Sailing[1][floor(Sailing("BoatUpgCostType", this._DN4
                                      + this._GenINFO[23], index4))]
                                )
                                this._DN7 = Sailing("BoatUpgCostQty", this._DN4
                                  + this._GenINFO[23], index4)
                                if this._DN6 < this._DN7:
                                    graphics.setFont(getFont(74))
                                graphics.drawString(
                                    str(NotateNumber(this._DN6, "Big")), round(142
                                      + 152 * this._DN4), 355
                                      + 52 * index4
                                )
                                graphics.drawString("]"
                                  + NotateNumber(this._DN7, "Big"), round(143
                                  + 152 * this._DN4), 367
                                  + 52 * index4)
                                this._DT = "u"
                                if this._DN6 < this._DN7:
                                    this._DT = "v"
                                graphics.setFont(getFont(348))
                                graphics.drawString(this._DT, round(209
                                  + 152 * this._DN4), 354
                                  + 52 * index4)
                        else:
                            graphics.setFont(getFont(348))
                            graphics.drawString("r", round(216 + 152 * this._DN4), 275)
                            graphics.drawString("s", round(113 + 152 * this._DN4), 340)
                            graphics.setFont(getFont(33))
                            this._DT = str(str(this._GenINFO[186]).split(",")[floor(Sailing("BoatFrame", s
                              + this._GenINFO[23], 0))])
                            graphics.drawString(
                                this._DT,
                                round(176 - graphics.font.getTextWidth(this._DT)
                                  / Engine.SCALE / 2 + 152
                                  * this._DN4), 342
                            )
                            graphics.alpha = 0.7
                            graphics.setFont(getFont(109))
                            this._DT = "(Lv." + round(
                                save.Boats[floor(s + this._GenINFO[23])][3]
                                + save.Boats[floor(s + this._GenINFO[23])][5]
                            ) + ")"
                            graphics.drawString(
                                this._DT,
                                round(176 - graphics.font.getTextWidth(this._DT)
                                  / Engine.SCALE / 2 + 152
                                  * this._DN4), 356
                            )
                            graphics.alpha = 1
                            this._DT = str(NotateNumber(Sailing("BoatValue", s
                              + this._GenINFO[23], 0), "Big"))
                            graphics.drawString(this._DT, round(188
                              + 152 * this._DN4), 376)
                            this._DT = NotateNumber(
                                Sailing("BoatSpeed", s + this._GenINFO[23], 4), "Big"
                            ) + "/hr"
                            graphics.drawString(this._DT, round(162
                              + 152 * this._DN4), 397)
                            if Sailing("BoatArtiMulti", s + this._GenINFO[23], 0) > 99.9:
                                this._DT = NotateNumber(
                                    Sailing("BoatArtiMulti", s
                                      + this._GenINFO[23], 0), "Big"
                                ) + "x"
                            else:
                                this._DT = StringTools.replace(
                                    str(NotateNumber(Sailing("BoatArtiMulti", s
                                      + this._GenINFO[23], 0), "MultiplierInfo")), "#", ""
                                ) + "x"
                            graphics.drawString(this._DT, round(202
                              + 152 * this._DN4), 418)
                else:
                    graphics.setFont(getFont(106))
                    graphics.drawString("&", round(103 + 152 * this._DN4), 268)
                    graphics.drawString("$", round(227 + 152 * this._DN4), 268)
                    if s + this._GenINFO[23] < Sailing("BoatSlotsUnlocked", 0, 0) + 1:
                        graphics.setFont(getFont(484))
                        graphics.drawString("E", round(110 + 152 * this._DN4), 272)
                        graphics.setFont(getFont(33))
                        this._DN6 = save.Sailing[1][0]
                        this._DN7 = Sailing("NewCaptBoatSlot", 1, this._DN4
                          + this._GenINFO[23])
                        if this._DN6 < this._DN7:
                            graphics.setFont(getFont(74))
                        graphics.drawString(
                            str(NotateNumber(this._DN6, "Big")), round(145
                              + 152 * this._DN4), 389
                        )
                        graphics.drawString("]"
                          + NotateNumber(this._DN7, "Big"), round(147
                          + 152 * this._DN4), 403)
                        this._DT = "u"
                        if this._DN6 < this._DN7:
                            this._DT = "v"
                        graphics.setFont(getFont(348))
                        graphics.drawString(this._DT, round(200 + 152 * this._DN4), 390)
    if save.CurrentMap == 200:
        if (save.MenuType == 0 or save.MenuType == 6 and save.AttackSelected == -1)
            and (save.MenuType2 == 0 or save.MenuType2 == 48)
            and this._GenINFO[30] == -1:
            graphics.setFont(getFont(259))
            getFont(259).set_letterSpacing(-1)
            this._DT = "CAPTAIN_RECRUITMENT"
            graphics.drawString(
                this._DT,
                round(
                    1814
                    - getScreenX()
                    - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2
                ),
                round(
                    4
                    * Trigg("sin", 0, 1)
                    + (680 - getScreenY())
                )
            )
            getFont(259).set_letterSpacing(0)
            graphics.setFont(getFont(109))
            this._DT = "Reset_in_" + TimerDisplay(save.TimeAway.ShopRestock)
            graphics.drawString(
                this._DT,
                round(
                    1814
                    - getScreenX()
                    - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2
                ),
                round(
                    4
                    * Trigg("sin", -0.1, 1)
                    + (702 - getScreenY())
                )
            )
            if this._GenINFO[129] == 1:
                graphics.setFont(getFont(74))
                this._DT = "LEAVE_AND_COME_BACK_TO_RESET_SHOP"
                graphics.drawString(
                    this._DT,
                    round(
                        1814
                        - getScreenX()
                        - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2
                    ),
                    round(
                        4
                        * Trigg("sin", -0.1, 1)
                        + (658 - getScreenY())
                    )
                )
            graphics.setFont(getFont(309))
            graphics.alpha = 0.5
            for index5 in range(3):
                if max(0, floor((save.Lv0[13] - 5) / 10)) < index5 + 1:
                    graphics.drawString(
                        "\\",
                        round(1773 - getScreenX() + 53 * index5),
                        round(712 - getScreenY() + 11)
                    )
                    this._DT = ":@" + (15 + 10 * index5)
                    graphics.drawString(
                        this._DT,
                        round(
                            1773 - getScreenX() - graphics.font.getTextWidth(this._DT)
                              / Engine.SCALE / 2 + 17
                              + 53 * index5
                        ),
                        round(738 - getScreenY() + 11)
                    )
                    graphics.drawString(
                        "REQ",
                        round(1773 - getScreenX() + (4 + 53 * index5)),
                        round(749 - getScreenY() + 11)
                    )
            graphics.alpha = 1
        if this._UIinventory13On[20] == 1:
            setYForImage(
                this._UIinventory13[20], 655 + 3
                * Trigg("sin", 0, 1)
            )
        if this._UIinventory13On[21][0] == 1:
            setYForImage(
                this._UIinventory13[21][0], 677 + 3
                * Trigg("sin", 0, 1)
            )
        if this._UIinventory13On[21][1] == 1:
            setYForImage(
                this._UIinventory13[21][1], 677 + 3
                * Trigg("sin", 0, 1)
            )
        if this._GenINFO[30] >= 0:
            graphics.setFont(getFont(348))
            for s in range(2):
                if save.Captains[floor(30 + this._GenINFO[30])][round(1 + s)] >= 0:
                    graphics.drawString(
                        str(save.Number2Letter[floor(35
                          + save.Captains[floor(30
                          + this._GenINFO[30])][round(1
                          + s)])]),
                        round(
                            this._UIinventory13[29].get_x() / Engine.SCALE
                            - getScreenX() + 8
                        ),
                        round(
                            this._UIinventory13[29].get_y()
                              / Engine.SCALE - getScreenY()
                              + 6 + 25 * s
                        )
                    )
            graphics.setFont(getFont(109))
            for s in range(2):
                this._DN5 = s
                this._fonto = getFont(109)
                this._DL1 = []
                this._DL1.push(103)
                this._DL1.push(1)
                this._DL1.push("")
                this._DL1.push(this._fonto)
                this._DT = str(CaptainStatDisplay(30 + this._GenINFO[30], s))
                this._DL2 = linesofText(this._DT, this._DL1)
                for index6 in range(len(this._DL2)):
                    this._DT = str(this._DL2[index6])
                    graphics.drawString(
                        this._DT,
                        round(
                            65
                            - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2
                            + (
                                this._UIinventory13[29].get_x() / Engine.SCALE
                                - getScreenX()
                            )
                        ),
                        round(
                            96 + 40 * this._DN5 + (7
                              * (2 - len(this._DL2))
                              + 14 * index6)
                            + (
                                this._UIinventory13[29].get_y() / Engine.SCALE
                                - getScreenY()
                            )
                        )
                    )
            this._DN6 = save.Sailing[1][floor(Sailing("BuyCaptainCostType", 0, 0))]
            this._DN7 = Sailing("BuyCaptainCost", 0, 0)
            graphics.setFont(getFont(33))
            if this._DN6 < this._DN7:
                graphics.setFont(getFont(74))
            graphics.drawString(
                str(NotateNumber(this._DN6, "Big")),
                round(
                    this._UIinventory13[29].get_x() / Engine.SCALE
                    - getScreenX() + 34
                ),
                round(
                    this._UIinventory13[29].get_y() / Engine.SCALE
                    - getScreenY() + 61
                )
            )
            graphics.drawString("]" + NotateNumber(this._DN7, "Big"), round(this._UIinventory13[29].get_x()
              / Engine.SCALE - getScreenX()
              + 34), round(this._UIinventory13[29].get_y()
              / Engine.SCALE - getScreenY()
              + 75))
            this._DT = "w"
            if this._DN6 < this._DN7:
                this._DT = "x"
            graphics.setFont(getFont(348))
            graphics.drawString(
                this._DT,
                round(
                    this._UIinventory13[29].get_x()
                      / Engine.SCALE - getScreenX()
                      + 32 + 59
                ),
                round(
                    this._UIinventory13[29].get_y() / Engine.SCALE
                    - getScreenY() + 61
                )
            )
    if this._UIinventory13On[16] == 1:
        if this._GenINFO[13][2] == 1:
            this._GenINFO[13][0] = max(5, min(733, getMouseX() + this._GenINFO[12][3]))
            this._GenINFO[13][1] = max(5, min(202, getMouseY() + this._GenINFO[12][4]))
        if len(save.SailChests) > 0:
            if this._UIinventory13On[17] == 1:
                this._UIinventory13[17].set_rotation(10.2 * Trigg("sin", 0, 0.85))
            this._DN6 = this._GenINFO[13][0]
            this._DN7 = this._GenINFO[13][1]
            setXForImage(this._UIinventory13[16], round(this._DN6))
            setYForImage(this._UIinventory13[16], round(this._DN7))
            setDrawingLayerToActorLayer(save.OriginPixelActor[5])
            graphics.setFont(getFont(348))
            graphics.drawString(
                str(save.Number2Letter[round(10
                  + save.SailChests[0][3])]), round(this._DN6
                  + 59), round(this._DN7 + 4)
            )
            graphics.setFont(getFont(472))
            this._DN5 = save.SailChests[0][0]
            this._DT = "Treasure:@" + NotateNumber(this._DN5, "Big")
            graphics.drawString(
                this._DT,
                round(this._DN6 + 111 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), round(this._DN7
                  + 104)
            )
            graphics.setFont(getFont(109))
            graphics.alpha = 0.7
            this._DN5 = Sailing("ArtifactChance", 1, 0)
            if this._DN5 == 0:
                graphics.alpha = 0.45
                this._DT = "No_Artifacts_Left_"
            else:
                this._DT = if this._DN5 > 0.01 then "Artifact:" + round(100 * this._DN5)
                    / 100 + "%" else if this._DN5 > 0.00001
                    then "Arti:1_in_" + CommaNotation(1 / (this._DN5 / 100))
                    else "Arti:1_in_" + CommaNotation(1 / (this._DN5 / 100000000)) + "M"
                graphics.drawString(
                    this._DT,
                    round(this._DN6 + 111 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), round(this._DN7
                      + 118)
                )
            graphics.alpha = 1
            if this._UIinventory13On[17] == 1:
                setXForImage(this._UIinventory13[17], round(this._DN6 + 85))
                setYForImage(this._UIinventory13[17], round(this._DN7 + 42))
            if this._UIinventory13On[19][0] == 1:
                setXForImage(this._UIinventory13[19][0], round(this._DN6 + 27))
                setYForImage(this._UIinventory13[19][0], round(this._DN7 + 104))
            for index7 in range(30):
                if this._UIinventory13On[18][index7] == 1:
                    if len(save.SailChests) > 17:
                        setXForImage(this._UIinventory13[18][index7], round(round(this._DN6
                          + (3 + 19 * round(index7 - 10 * floor(index7 / 10))))))
                        setYForImage(this._UIinventory13[18][index7], round(round(this._DN7
                          + (126 + 26 * floor(index7 / 10)))))
                    else:
                        setXForImage(this._UIinventory13[18][index7], round(round(this._DN6
                          + (3 + 35 * round(index7 - 6 * floor(index7 / 6))))))
                        setYForImage(this._UIinventory13[18][index7], round(round(this._DN7
                          + (126 + 26 * floor(index7 / 6)))))
        else:
            this._DN6 = this._GenINFO[13][0]
            this._DN7 = this._GenINFO[13][1]
            setDrawingLayerToActorLayer(save.OriginPixelActor[5])
            graphics.setFont(getFont(472))
            this._DT = "No_Chests"
            graphics.drawString(
                this._DT,
                round(this._DN6 + 111 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), round(this._DN7
                  + 104)
            )
            graphics.setFont(getFont(109))
            graphics.alpha = 0.7
            this._DT = "Set_sail_and_get_some!"
            graphics.drawString(
                this._DT,
                round(this._DN6 + 111 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), round(this._DN7
                  + 118)
            )
            graphics.alpha = 1
            setXForImage(this._UIinventory13[16], round(this._DN6))
            setYForImage(this._UIinventory13[16], round(this._DN7))
        setDrawingLayerToActorLayer(this.actor)
        if not ((save.MenuType == 0 or save.MenuType == 6 and save.PixelHelperActor[1].ActorEvents_116._AttackQty == 0)
            and save.MenuType2 == 0):
            this._TRIGGEREDtext = "h"
            this._customEvent_Sailing()
    if this._UIinventory13On[14] == 1:
        if this._GenINFO[16] == 1:
            this._GenINFO[14] = max(min(getMouseY()
              - round(this._GenINFO[12][1] + 57), 134), 0)
              / 134 * this._GenINFO[15]
        elif this._GenINFO[12][2] == 1:
            this._GenINFO[12][0] = max(5, min(733, getMouseX() + this._GenINFO[12][3]))
            this._GenINFO[12][1] = max(5, min(255, getMouseY() + this._GenINFO[12][4]))
        graphics.setFont(getFont(348))
        this._DN6 = this._GenINFO[12][0]
        this._DN7 = this._GenINFO[12][1]
        setXForImage(this._UIinventory13[14], round(this._DN6))
        setYForImage(this._UIinventory13[14], round(this._DN7))
        setXForImage(this._UIinventory13[15][0], round(this._DN6 + 70))
        setYForImage(this._UIinventory13[15][0], round(this._DN7 + 29))
        graphics.drawString("i", round(this._DN6
          + 199), round(this._DN7 + (57 + this._GenINFO[14] / this._GenINFO[15] * 134)))
        graphics.setFont(getFont(33))
        graphics.drawString(
            str(NotateNumber(max(0, save.Sailing[1][0]), "Big")), round(this._DN6
              + 93), round(this._DN7 + 35)
        )
        for index8 in range(32):
            this._DN1 = round(54 + 26 * floor(index8 / 2) - this._GenINFO[14])
            if this._DN1 < 54:
                this._DN2 = max(round(100 - (54 - this._DN1) / 13 * 100), 0)
                this._UIinventory13[15][index8 + 1].set_alpha(this._DN2 / 100)
                graphics.alpha = this._DN2 / 100
            elif this._DN1 > 184:
                this._DN2 = max(round(100 - (this._DN1 - 184) / 13 * 100), 0)
                this._UIinventory13[15][index8 + 1].set_alpha(this._DN2 / 100)
                graphics.alpha = this._DN2 / 100
            else:
                this._UIinventory13[15][index8 + 1].set_alpha(1)
            setXForImage(this._UIinventory13[15][index8
              + 1], round(this._DN6 + 17 + 95 * round(index8 - 2 * floor(index8 / 2))))
            setYForImage(this._UIinventory13[15][index8
              + 1], round(this._DN7 + max(54, min(184, this._DN1))))
            graphics.drawString(
                str(NotateNumber(max(0, save.Sailing[1][index8
                  + 1]), "Big")), round(this._DN6
                  + (40 + 95 * (index8 - 2 * floor(index8 / 2)))), round(this._DN7
                  + (5 + max(54, min(184, this._DN1))))
            )
            graphics.alpha = 1
        if save.MenuType != 0
            and (save.MenuType != 6 or save.PixelHelperActor[1].ActorEvents_116._AttackQty != 0)
            or save.MenuType2 != 0
            and save.MenuType2 != 48:
            this._TRIGGEREDtext = "g"
            this._customEvent_Sailing()
```

**Uses:** `AdjustImgInst`, `CaptainStatDisplay`, `CommaNotation`, `NotateNumber`, `Reg_ach_add_status`, `Sailing`, `TimerDisplay`, `Trigg`, `_customEvent_GardenETC`, `_customEvent_Sailing`, `drawString`, `getTextWidth`, `get_x`, `get_y`, `linesofText`, `push`, `setFont`, `set_alpha`, `set_letterSpacing`, `set_rotation`, `split`  
**Reads:** `AttackSelected`, `Boats`, `Captains`, `CurrentMap`, `CustomLists`, `Lv0`, `MenuType`, `MenuType2`, `Number2Letter`, `OptionsListAccount`, `OriginPixelActor`, `PixelHelperActor`, `SailChests`, `Sailing`, `TimeAway`  

### _event_10

**Inputs:** `graphics`, `i`, `s`

**Tables:** `CompanionDB`, `CompanionDB[*][0]`, `CompanionDB[*][10]`, `CompanionDB[*][1]`, `CompanionDB[*][6]`, `CompanionDefLANG[*][*]`, `CompanionSetsInfo[0][0]`, `CompanionSetsInfo[1]`, `CompanionSetsInfo[1][*]`, `CompanionSetsInfo[2]`, `CompanionSetsInfo[2][*]`

```python
CompanionLVz_entry = cache.DNSM.CompanionLVz[str(this._DRI)]
if this.wrapper.enabled and save.CurrentMap == 41:
    if this._UIinventory13On[85] == 1:
        graphics.setFont(getFont(598))
        if this._GenINFO[133] == 0
            or this._GenINFO[133] == 1
            or this._GenINFO[133] == 2:
            graphics.drawString("m", 11, 26)
        elif this._GenINFO[133] == 3:
            graphics.drawString("n", 88, 26)
        graphics.setFont(getFont(220))
        this._DN1 = round(FirebaseStorage.getMyStars())
        if this._DN1 <= 0:
            this._DN1 = 0
        if save.MenuType != 4
            and save.MenuType2 != 23
            and save.MenuType2 != 30
            and save.MenuType2 != 45
            and save.MenuType2 != 35
            and save.MenuType2 != 98:
            graphics.drawString(
                str(CommaNotation(this._DN1)), 36, 63
            )
            graphics.setFont(getFont(598))
            this._DT = if this._GenINFO[168] == 0 then "E" else "F"
            this._DN2 = 1000 * save.TimeAway.GlobalTime
            if this._GenINFO[169] == 0:
                this._DN2 = -1
            this._DN1 = -1
            if this._DN2 != -1:
                this._DN1 = FirebaseStorage.getFreeCompanionRemainingTime(this._DN2)
                if this._DN1 < 1 and Trigg("sin", 0, 3.4) > 0:
                    this._DT = "F"
            graphics.drawString(this._DT, 15, 91)
            this._DT = if this._GenINFO[187] == 0 then "S" else "T"
            graphics.drawString(this._DT, 15, 119)
    if FirebaseStorage.getServerVarLoad("Comp_Raffle") == 4 and this._GenINFO[201] == 1:
        if this._GenINFO[133] == -1:
            graphics.setFont(getFont(558))
            graphics.drawString("S", 173, 4)
            graphics.setFont(getFont(109))
            if FirebaseStorage.getCompanionRaffleTickets(2) > 99.9:
                this._DT = FirebaseStorage.getCompanionRaffleTickets(2) + "_Raffle_Tix!"
            elif FirebaseStorage.getCompanionRaffleTickets(2) > 0.9:
                this._DT = FirebaseStorage.getCompanionRaffleTickets(2)
                  + "_Raffle_Tickets!"
            else:
                this._DT = "no_raffle_tickets"
            graphics.drawString(
                this._DT,
                round(274 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 25
            )
            if this._GenINFO[187] == 0 and this._GenINFO[200] == 1:
                if this._UIinventory13On[97] == 0:
                    attachImageToActor(this._UIinventory13[97], this.actor, 173, 68, 1)
                    this._UIinventory13On[97] = 1
                    this._GenINFO[138][58].setAnimation("w7d1")
                    this._GenINFO[138][58].ActorEvents_1._MonsterType = "w7d1"
                    i = save.MonsterDefinitionsGET[this._GenINFO[138][58].ActorEvents_1._MonsterType].DeathFrame
                    this._GenINFO[138][58].ActorEvents_1._DeathFrame = i
                    i = save.MonsterDefinitionsGET[this._GenINFO[138][58].ActorEvents_1._MonsterType].MovingFrame
                    this._GenINFO[138][58].ActorEvents_1._MovingFrame = i
                    this._GenINFO[138][58].setX(540)
                    this._GenINFO[138][58].setY(26)
                    this._GenINFO[138][58].growTo(1, 1, 0.25, Easing.expoOut)
                    runLater(20, this.actor):
                        this._GenINFO[138][58].enableActorDrawing()
                this._DL1 = FirebaseStorage.getServerVarLoadString("Comp_RaffleWinners").split(",")
                if len(this._DL1) > 63:
                    this._GenINFO[202] -= 0.2
                for index in range(len(this._DL1)):
                    this._DN7 = 218 + this._GenINFO[202] + 14 * floor(index / 4)
                    if this._DN7 < 210:
                        this._DN7 += 14 * floor(2.5 + len(this._DL1) / 4)
                    if this._DN7 < 213:
                        graphics.alpha = round(100 * (1 - (213 - this._DN7) / 4)) / 100
                    elif this._DN7 > 431:
                        graphics.alpha = round(100 * (1 - (this._DN7 - 431) / 4)) / 100
                    graphics.drawString("*"
                      + this._DL1[index], round(190
                      + 124 * (index - 4 * floor(index / 4))), round(max(213, min(431, this._DN7))))
                    graphics.alpha = 1
            elif this._UIinventory13On[97] == 1:
                removeImage(this._UIinventory13[97])
                this._UIinventory13On[97] = 0
                this._GenINFO[138][58].disableActorDrawing()
        elif this._UIinventory13On[97] == 1:
            removeImage(this._UIinventory13[97])
            this._UIinventory13On[97] = 0
            this._GenINFO[138][58].disableActorDrawing()
            this._GenINFO[200] = 0
    if this._GenINFO[187] == 1:
        if save.MenuType != 0 and save.MenuType != 6 or save.MenuType2 != 0:
            this._GenINFO[187] = 0
        graphics.setFont(getFont(558))
        if save.OptionsList[23] == 0:
            graphics.drawString("IJ", 185, 35)
        graphics.drawString("F", 4, 151)
        this._DL1 = []
        i = 0
        s = FirebaseStorage.getOutboundTrades()
        while i < len(s):
            g = s[i]
            i += 1
            this._DL1.push(g)
        i = 0
        s = FirebaseStorage.getInboundTrades()
        while i < len(s):
            g = s[i]
            i += 1
            this._DL1.push(g)
        if len(this._DL1) == 0:
            graphics.drawString("H", 13, 185)
        if len(this._DL1) > 3:
            this._DT = if this._GenINFO[199] == 0 then "q" else if this._GenINFO[199] == 1 then "Q" else "R"
            graphics.drawString(this._DT, 8, 154)
        elif this._GenINFO[199] != 0:
            this._GenINFO[199] = 0
        for g in range(floor(min(3, len(this._DL1)))):
            this._DRI = g
            graphics.setFont(getFont(558))
            graphics.drawString("A", 10, round(173 + 92 * g))
            if this._GenINFO[191] == this._DL1[floor(this._DRI)][0]:
                graphics.setFont(getFont(223))
                this._DT = "Please_wait"
                for index2 in range(floor(3.5 * abs(Trigg("sin", 0, 2)))):
                    this._DT += "."
                graphics.drawString(
                    this._DT,
                    round(168 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), round(213
                      + 92 * g)
                )
                graphics.setFont(getFont(558))
                graphics.drawString("K", 131, round(181 + 92 * g))
            else:
                graphics.drawString("D", 141, round(189 + 92 * g))
            if this._DL1[floor(this._DRI)][3] in save.GetPlayersUsernames:
                graphics.drawString("E", 134, round(230 + 92 * g))
                this._DT = str(this._DL1[floor(this._DRI)][4])
                this._DT2 = str(this._DL1[floor(this._DRI)][5])
                this._DT3 = str(this._DL1[floor(this._DRI)][6])
            else:
                if this._GenINFO[189] == this._DL1[floor(this._DRI)][0]
                    and "save.MonsterDefinitionsGET" == this._GenINFO[191]
                    and this._GenINFO[192] == 0:
                    graphics.drawString("L", 88, round(230 + 92 * g))
                else:
                    graphics.drawString("B", 88, round(230 + 92 * g))
                if str(this._DL1[floor(this._DRI)][0]) in this._GenINFO[188]:
                    if this._GenINFO[188][str(this._DL1[floor(this._DRI)][0])] < 0:
                        graphics.drawString("G", 181, round(230 + 92 * g))
                    else:
                        graphics.drawString("C", 181, round(230 + 92 * g))
                elif this._GenINFO[189] == this._DL1[floor(this._DRI)][0]
                    and "save.MonsterDefinitionsGET" == this._GenINFO[191]
                    and this._GenINFO[192] == 1:
                    graphics.drawString("L", 181, round(230 + 92 * g))
                else:
                    graphics.drawString("C", 181, round(230 + 92 * g))
                this._DT = str(this._DL1[floor(this._DRI)][3])
                this._DT2 = str(this._DL1[floor(this._DRI)][6])
                this._DT3 = str(this._DL1[floor(this._DRI)][5])
            if "BlankComp" == this._DT2:
                this._DT2 = "Nothing"
            else:
                this._DN8 = this._DT2.split(",")[4]
                this._DT2 = str(save.MonsterDefinitionsGET[str(CustomLists.CompanionDB[floor(this._DT2.split(",")[0])][0])].Name)
                if this._DN8 == 1:
                    this._DT2 += "{"
            if "BlankComp" == this._DT3:
                this._DT3 = "Nothing"
            else:
                this._DN8 = this._DT3.split(",")[4]
                this._DT3 = str(save.MonsterDefinitionsGET[str(CustomLists.CompanionDB[floor(this._DT3.split(",")[0])][0])].Name)
                if this._DN8 == 1:
                    this._DT3 += "{"
            graphics.setFont(getFont(472))
            graphics.drawString(
                "YOU",
                round(76 - graphics.font.getTextWidth("YOU")
                  / Engine.SCALE / 2), round(187
                  + 92 * g)
            )
            graphics.drawString(
                this._DT,
                round(261 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), round(187
                  + 92 * g)
            )
            graphics.setFont(getFont(109))
            if "{" in this._DT2:
                graphics.setFont(getFont(475))
            graphics.drawString(
                this._DT2,
                round(76 - graphics.font.getTextWidth(this._DT2)
                  / Engine.SCALE / 2), round(204
                  + 92 * g)
            )
            graphics.setFont(getFont(109))
            if "{" in this._DT3:
                graphics.setFont(getFont(475))
            graphics.drawString(
                this._DT3,
                round(261 - graphics.font.getTextWidth(this._DT3)
                  / Engine.SCALE / 2), round(204
                  + 92 * g)
            )
    if this._UIinventory13On[86] == 1
        and (this._GenINFO[133] == 3 or this._GenINFO[133] == 4):
        if this._GenINFO[147] == 1:
            graphics.setFont(getFont(109))
            this._DT = "Swapping"
            this._DN1 = 2 * save.PixelHelperActor[4].ActorEvents_229._GenInfo[16][0]
            for index3 in range(floor((this._DN1 - 360 * floor(this._DN1 / 360)) / 90)):
                this._DT += "."
            graphics.drawString(this._DT, 209, 70)
        if this._GenINFO[144] == 1:
            graphics.setFont(getFont(352))
            if this._GenINFO[163] == -1:
                if Language() >= 2:
                    graphics.setFont(LANGUAGEfont())
                    if Language() == 2:
                        this._DT = "당신을_따라갈_애완_동물을_선택하십시오!"
                    elif Language() == 3:
                        this._DT = "あなたをフォローするペットを選択してください!"
                    else:
                        this._DT = "选择一只宠物来跟随你!"
                    graphics.drawString(
                        this._DT,
                        round(574 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2), 13
                    )
                elif Language() >= 0:
                    if Language() == 0:
                        this._DT = "Sélectionnez_un_animal_de_compagnie_pour_vous_suivre!"
                    else:
                        this._DT = "Wählen_Sie_ein_Haustier_aus,_das_Ihnen_folgen_soll!"
                    graphics.drawString(
                        this._DT,
                        round(574 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2), 38
                    )
                else:
                    graphics.setFont(getFont(109))
                    this._DT = "Select_a_pet_to_follow_you..."
                    graphics.drawString(
                        this._DT,
                        round(574 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2), 13
                    )
        if this._GenINFO[156] == -1:
            this._DN1 = 0
            if null != FirebaseStorage.getCompanionInfoMe():
                this._DN1 = len(FirebaseStorage.getCompanionInfoMe())
            if this._DN1 > 0
                and this._GenINFO[155] != 1
                and this._GenINFO[164] != 1
                and this._GenINFO[144] == -1:
                graphics.setFont(getFont(109))
                this._DT = "Let's_get_a_pet_to_follow_you_around_\\"
                graphics.drawString(
                    this._DT,
                    round(
                        805
                        - graphics.font.getTextWidth(this._DT) / Engine.SCALE + 6
                        * Trigg("sin", 0, 1.9)
                    ), 45
                )
        if this._GenINFO[156] >= 8 * this._GenINFO[139]
            and this._GenINFO[156] <= 23 + 8 * this._GenINFO[139]
            and this._GenINFO[144] != 0
            and this._GenINFO[173] != 1:
            this._DN3 = this._GenINFO[156] - 8 * this._GenINFO[139]
            graphics.setFont(getFont(598))
            graphics.drawString("o", 259
              + 89 * (this._DN3 - 8 * floor(this._DN3 / 8)), 78
              + 84 * floor(this._DN3 / 8))
        for g in range(24):
            if this._GenINFO[144] != 0:
                this._DL1 = FirebaseStorage.getCompanionInfoMe()
                if this._GenINFO[173] == 1:
                    this._DL1 = this._GenINFO[179]
                if null != this._DL1:
                    this._DN1 = g + 8 * this._GenINFO[139]
                    if this._DN1 < len(this._DL1):
                        graphics.setFont(getFont(598))
                        if str(this._DL1[floor(this._DN1)]).split(",")[4] == 1:
                            if str(this._DL1[floor(this._DN1)]).split(",")[1] == 1:
                                this._DT = "超"
                            else:
                                this._DT = "起"
                            graphics.drawString(this._DT, 217
                              + 89 * (g - 8 * floor(g / 8)), 130
                              + 84 * floor(g / 8))
                        elif str(this._DL1[floor(this._DN1)]).split(",")[1] == 0:
                            graphics.drawString("D", 214
                              + 89 * (g - 8 * floor(g / 8)), 128
                              + 84 * floor(g / 8))
        if this._GenINFO[163] != -1
            and this._GenINFO[163] >= 8 * this._GenINFO[139]
            and this._GenINFO[163] <= 23 + 8 * this._GenINFO[139]:
            graphics.setFont(getFont(598))
            this._DN3 = this._GenINFO[163] - 8 * this._GenINFO[139]
            graphics.drawString("C", 220
              + 89 * (this._DN3 - 8 * floor(this._DN3 / 8)), 78
              + 84 * floor(this._DN3 / 8))
        if this._GenINFO[144] == 0:
            graphics.setFont(getFont(109))
            this._DT = "PET_BONUSES"
            graphics.drawString(
                this._DT,
                round(574 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 13
            )
            graphics.alpha = 0.75
            this._DT = "(You_get_bonuses_from_all_your_pets)"
            graphics.drawString(
                this._DT,
                round(574 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 28
            )
            graphics.alpha = 1
            graphics.setFont(getFont(558))
            graphics.drawString("贼费", 193, 322)
            graphics.drawString("贼费", 193, 345)
            graphics.drawString("贼费", 193, 368)
            graphics.drawString("贼费", 193, 391)
            graphics.drawString("贼费", 193, 414)
            graphics.drawString("贺贷", 193, 437)
            this._DL1 = []
            this._DL2 = FirebaseStorage.getCompanionInfoMe()
            if null == this._DL2:
                this._DL2 = []
            this._DL3 = []
            for g in range(len(this._DL2)):
                this._DL1.push(str(this._DL2[g]).split(",")[0])
                if str(this._DL2[g]).split(",")[0] not in this._DL3:
                    this._DL3.push(str(this._DL2[g]).split(",")[0])
            if "" != save.OptionsListAccount[606]:
                for index4 in range(len(str(save.OptionsListAccount[606]).split(","))):
                    this._DL1.push(str(save.OptionsListAccount[606]).split(",")[index4])
                    if str(save.OptionsListAccount[606]).split(",")[index4] not in this._DL3:
                        this._DL3.push(str(save.OptionsListAccount[606]).split(",")[index4])
            this._DN3 = 0
            this._DN3 = -36 - 0.0625 * this._GenINFO[141]
              * (max(40, len(this._DL3)) + 6)
            if "reset" == this._GenINFO[193]:
                this._GenINFO[193] = CustomLists.CompanionSetsInfo[0][0]
            this._DL3 = []
            for g in range(len(str(this._GenINFO[193]).split("|"))):
                this._DL3.push(str(str(this._GenINFO[193]).split("|")[g]).split(","))
            s = round(len(str(this._GenINFO[193]).split("|"))
              + len(CustomLists.CompanionSetsInfo[2]))
            for g in range(s):
                this._DN2 = g
                if this._DN2 < len(str(this._GenINFO[193]).split("|")):
                    this._DN8 = this._DL3[floor(this._DN2)][7]
                else:
                    this._DN8 = 12
                for index5 in range(floor(this._DN8)):
                    if this._DN2 < len(str(this._GenINFO[193]).split("|")):
                        this._DRI = round(this._DL3[floor(this._DN2)][0] + index5)
                    else:
                        this._DRI = round(str(CustomLists.CompanionSetsInfo[2][floor(this._DN2
                          - len(str(this._GenINFO[193]).split("|")))]).split(",")[index5])
                    if this._DN2 < len(str(this._GenINFO[193]).split("|")):
                        if this._DRI <= this._DL3[floor(this._DN2)][2]:
                            graphics.setFont(getFont(475))
                        elif this._DRI <= this._DL3[floor(this._DN2)][3]:
                            graphics.setFont(getFont(223))
                        elif this._DRI <= this._DL3[floor(this._DN2)][4]:
                            graphics.setFont(getFont(352))
                        elif this._DRI <= this._DL3[floor(this._DN2)][5]:
                            graphics.setFont(getFont(137))
                        else:
                            graphics.setFont(getFont(109))
                        if Language() >= 2:
                            graphics.setFont(LANGUAGEfont())
                    else:
                        graphics.setFont(fontorealz("PetRarityFonty", index5))
                    this._DT = str(save.MonsterDefinitionsGET[str(CustomLists.CompanionDB[floor(this._DRI)][0])].Name)
                    if CompanionLVz_entry == 1:
                        graphics.setFont(getFont(475))
                        this._DT += "+"
                    else:
                        graphics.setFont(getFont(109))
                    if Language() >= 0
                        and this._DN2 < len(str(this._GenINFO[193]).split("|")):
                        this._DT += ":save.MonsterDefinitionsGET"
                          + CustomLists.CompanionDefLANG[floor(Language()
                          + 1)][floor(this._DRI)]
                    elif CompanionLVz_entry == 1:
                        this._DT += ":save.MonsterDefinitionsGET"
                          + CustomLists.CompanionDB[floor(this._DRI)][10]
                    else:
                        this._DT += ":save.MonsterDefinitionsGET"
                          + CustomLists.CompanionDB[floor(this._DRI)][1]
                    if CompanionLVz_entry == 1:
                        this._DT = StringTools.replace(this._DT, "+", "{")
                    else:
                        this._DT = StringTools.replace(this._DT, "{", "+")
                    this._DN4 = floor(139 + this._DN3)
                    if this._DRI in str(save.OptionsListAccount[606]).split(",")
                        and "" != save.OptionsListAccount[606]
                        or this._DRI in this._DL1:
                        this._DN7 = 1
                    else:
                        this._DN7 = 0.65
                    if this._DN4 > 67 and this._DN4 < 435:
                        graphics.alpha = if this._DN4 < 77 then 10
                          * (this._DN4 - 67) * this._DN7
                          / 100 else if this._DN4 > 425 then 10
                          * (435 - this._DN4) * this._DN7
                          / 100 else 100 * this._DN7
                          / 100
                        graphics.drawString(this._DT, 229, max(77, min(425, this._DN4)))
                    if this._DRI in str(save.OptionsListAccount[606]).split(",")
                        and "" != save.OptionsListAccount[606]:
                        this._DT = "萨"
                    elif this._DRI in this._DL1:
                        if CompanionLVz_entry == 1:
                            this._DT = "脚"
                        else:
                            this._DT = "t"
                    else:
                        this._DT = "s"
                    this._DN4 = floor(137 + this._DN3)
                    graphics.setFont(getFont(598))
                    if this._DN4 > 67 and this._DN4 < 435:
                        if this._DN4 < 77:
                            graphics.alpha = 10 * (this._DN4 - 67) / 100
                        elif this._DN4 > 425:
                            graphics.alpha = 10 * (435 - this._DN4) / 100
                        graphics.drawString(this._DT, 210, max(77, min(425, this._DN4)))
                    graphics.setFont(getFont(472))
                    if index5 == 0:
                        this._DT = "申|留|瓷|얼|얻"
                        this._DT = str(this._DT.split("|")[floor(this._DN2)])
                        this._DN4 = floor(118 + this._DN3)
                        graphics.alpha = 1
                        if this._DN4 > 67 and this._DN4 < 435:
                            if this._DN4 < 77:
                                graphics.alpha = 10 * (this._DN4 - 67) / 100
                            elif this._DN4 > 425:
                                graphics.alpha = 10 * (435 - this._DN4) / 100
                            graphics.drawString(this._DT, 215, max(77, min(425, this._DN4)))
                    this._DN3 += 16
                    if this._DN2 < len(str(this._GenINFO[193]).split("|")):
                        if index5 == round(this._DL3[floor(this._DN2)][7] - 1):
                            this._DN3 += 35
                    elif index5 == round(12 - 1):
                        this._DN3 += 35
                    graphics.alpha = 1
            for g in range(len(CustomLists.CompanionSetsInfo[1])):
                this._DRI = g
                this._DN7 = 0
                this._DT3 = str(CustomLists.CompanionSetsInfo[1][round(this._DRI)])
                this._DL3 = this._DT3.split(",")
                for index6 in range(len(this._DL3)):
                    if this._DL3[index6] in this._DL1:
                        if this._DN7 == 0:
                            this._DN7 = 1
                            this._DN4 = floor(100 + 19 * (this._DRI + 1) + this._DN3)
                            graphics.setFont(getFont(472))
                            if this._DN4 > 67 and this._DN4 < 435:
                                if this._DN4 < 77:
                                    graphics.alpha = 10 * (this._DN4 - 67) / 100
                                elif this._DN4 > 425:
                                    graphics.alpha = 10 * (435 - this._DN4) / 100
                                graphics.drawString(str(["握", "誉"][floor(this._DRI)]), 215, max(77, min(425, this._DN4)))
                            this._DN3 += 3
                        graphics.alpha = 1
                        if this._DRI == 0:
                            graphics.setFont(getFont(315))
                        else:
                            graphics.setFont(getFont(223))
                        this._DN4 = floor(100 + 38 * (this._DRI + 1) + this._DN3)
                        this._DT = "锻" + save.MonsterDefinitionsGET[str(CustomLists.CompanionDB[floor(this._DL3[index6])][0])].Name
                          + ":save.MonsterDefinitionsGET"
                          + CustomLists.CompanionDB[floor(this._DL3[index6])][1]
                        if cache.DNSM.CompanionLVz[str(this._DL3[index6])] == 1:
                            graphics.setFont(getFont(475))
                            this._DT = "脚" + save.MonsterDefinitionsGET[str(CustomLists.CompanionDB[floor(this._DL3[index6])][0])].Name
                              + ":save.MonsterDefinitionsGET"
                              + StringTools.replace(str(CustomLists.CompanionDB[floor(this._DL3[index6])][10]), "+", "{")
                        if "" != save.OptionsListAccount[606]
                            and this._DL3[index6] in str(save.OptionsListAccount[606]).split(","):
                            this._DT = StringTools.replace(this._DT, "锻", "萨")
                        if this._DN4 > 67 and this._DN4 < 435:
                            if this._DN4 < 77:
                                graphics.alpha = 10 * (this._DN4 - 67) / 100
                            elif this._DN4 > 425:
                                graphics.alpha = 10 * (435 - this._DN4) / 100
                            graphics.drawString(this._DT, 210, max(77, min(425, this._DN4)))
                        this._DN3 += 16
            graphics.alpha = 1
        if this._GenINFO[144] == 2:
            graphics.setFont(getFont(109))
            if this._GenINFO[163] == -1:
                this._DT = "Select_a_pet_for_more_info"
                graphics.drawString(
                    this._DT,
                    round(574 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), 11
                )
            elif null == FirebaseStorage.getCompanionInfoMe():
                this._GenINFO[144] = -1
                this._GenINFO[163] = -1
                this._GenINFO[164] = -1
                this._TRIGGEREDtext = "ac"
                this._customEvent_CompStuff()
            else:
                this._DT = "Recycle_this_pet_to_get_crystals:"
                if Language() == 0:
                    this._DT = "Supprimer_définitivement_le_compagnon"
                elif Language() == 1:
                    this._DT = "Begleiter_dauerhaft_löschen"
                if Language() >= 2:
                    graphics.setFont(LANGUAGEfont())
                    if Language() == 2:
                        this._DT = "동반자_영구_삭제"
                    if Language() == 3:
                        this._DT = "コンパニオンを完全に削除する"
                    if Language() == 4:
                        this._DT = "永久删除同伴"
                graphics.drawString(
                    this._DT,
                    round(574 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), 10
                )
                graphics.setFont(getFont(472))
                if Language() >= 2:
                    graphics.setFont(LANGUAGEfont())
                this._DT = str(save.MonsterDefinitionsGET[str(CustomLists.CompanionDB[floor(str(FirebaseStorage.getCompanionInfoMe()[floor(this._GenINFO[163])]).split(",")[0])][0])].Name)
                graphics.drawString(
                    this._DT,
                    round(528 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), 25
                )
                this._DN2 = CustomLists.CompanionDB[floor(str(FirebaseStorage.getCompanionInfoMe()[floor(this._GenINFO[163])]).split(",")[0])][6]
                if str(FirebaseStorage.getCompanionInfoMe()[floor(this._GenINFO[163])]).split(",")[1] == 0:
                    this._DN2 = 0
                graphics.setFont(getFont(220))
                this._DT = str(CommaNotation(this._DN2))
                graphics.drawString(
                    this._DT,
                    round(514 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), 43
                )
                graphics.drawString(
                    "*",
                    round(516 + graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), 40
                )
                graphics.setFont(getFont(598))
                graphics.drawString("x", 590, 29)
                this._DL2 = FirebaseStorage.getCompanionInfoMe()
                this._DN7 = 0
                for index7 in range(len(this._DL2)):
                    if str(this._DL2[index7]).split(",")[0] == str(FirebaseStorage.getCompanionInfoMe()[floor(this._GenINFO[163])]).split(",")[0]:
                        this._DN7 = round(this._DN7 + 1)
                if this._DN7 == 1:
                    graphics.setFont(getFont(558))
                    graphics.drawString("WX", 223, 69)
                    graphics.setFont(getFont(109))
                    this._DT = "This_is_your_only_"
                      + save.MonsterDefinitionsGET[str(CustomLists.CompanionDB[floor(str(FirebaseStorage.getCompanionInfoMe()[floor(this._GenINFO[163])]).split(",")[0])][0])].Name
                      + "_pet!_If_you_trash_it,_you'll_lose_its_bonus!"
                    graphics.drawString(
                        this._DT,
                        round(568 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2), 97
                    )
        if this._GenINFO[155] == 1 or this._GenINFO[164] == 1:
            graphics.setFont(getFont(109))
            this._DT = "Waiting_for_server"
            this._DN1 = 2 * save.PixelHelperActor[4].ActorEvents_229._GenInfo[16][0]
            for index8 in range(floor((this._DN1 - 360 * floor(this._DN1 / 360)) / 90)):
                this._DT += "."
            graphics.drawString(this._DT, 209, 70)
        if this._GenINFO[142] == 1:
            this._GenINFO[141] = max(0, min(233, getMouseY() - 73))
        if this._GenINFO[143] > 0:
            this._GenINFO[139] = floor(this._GenINFO[141]
              / (234 / (this._GenINFO[143] + 1)))
            if this._GenINFO[139] != this._GenINFO[140]:
                this._GenINFO[140] = this._GenINFO[139]
                this._TRIGGEREDtext = "ac"
                this._customEvent_CompStuff()
        else:
            this._GenINFO[139] = 0
            if this._GenINFO[139] != this._GenINFO[140]:
                this._GenINFO[141] = 0
                this._GenINFO[140] = this._GenINFO[139]
                this._TRIGGEREDtext = "ac"
                this._customEvent_CompStuff()
        graphics.setFont(getFont(598))
        graphics.drawString("p", 926, round(73 + this._GenINFO[141]))
        if this._GenINFO[133] != 4:
            graphics.drawString("u", 207, 13)
            graphics.setFont(getFont(598))
            this._DT = if this._GenINFO[144] == 0 then "f" else "e"
            graphics.drawString(this._DT, 815, 11)
            this._DT = if this._GenINFO[144] == 1 then "h" else "g"
            graphics.drawString(this._DT, 815, 39)
            this._DT = if this._GenINFO[144] == 2 then "w" else "v"
            graphics.drawString(this._DT, 732, 11)
            graphics.setFont(getFont(472))
            this._DN1 = 0
            if null != FirebaseStorage.getCompanionInfoMe():
                this._DN1 = len(FirebaseStorage.getCompanionInfoMe())
            this._DN2 = max(120, FirebaseStorage.getStorage())
            if this._DN2 < 0:
                graphics.drawString(this._DN1 + "/40", 345, 48)
            else:
                graphics.drawString(this._DN1 + ("/" + this._DN2), 345, 48)
```

**Uses:** `CommaNotation`, `LANGUAGEfont`, `Language`, `Trigg`, `_customEvent_CompStuff`, `disableActorDrawing`, `drawString`, `enableActorDrawing`, `fontorealz`, `getTextWidth`, `growTo`, `push`, `setAnimation`, `setFont`, `setX`, `setY`, `split`  
**Reads:** `CurrentMap`, `CustomLists`, `DNSM`, `GetPlayersUsernames`, `MenuType`, `MenuType2`, `MonsterDefinitionsGET`, `OptionsList`, `OptionsListAccount`, `PixelHelperActor`, `TimeAway`  

### _event_11

**Inputs:** `graphics`, `i`, `s`

**Tables:** `CompanionDB[*][0]`, `CompanionDB[*][1]`, `CompanionDefLANG[*][*]`, `HolesInfo[44][0]`, `HolesInfo[51][*]`

```python
OptionsListAccount_entry = round(save.OptionsListAccount[351])
if this.wrapper.enabled
    and save.CurrentMap == 41
    and this._UIinventory13On[86] == 1
    and this._GenINFO[133] != 3
    and this._GenINFO[133] != 4
    and this._GenINFO[133] != 5:
    if this._GenINFO[135] == 0:
        this._UIinventory13[88].set_rotation(15 * Trigg("sin", 0, 1.05))
    else:
        this._UIinventory13[88].set_rotation(0)
    graphics.setFont(getFont(598))
    graphics.drawString("l", 673, 13)
    if floor(this._GenINFO[134]) == 0:
        this._DT = "r"
    else:
        this._DT = "q"
    graphics.drawString(this._DT, 758, 316)
    if floor(this._GenINFO[134]) == 1:
        this._DT = "r"
    else:
        this._DT = "q"
    graphics.drawString(this._DT, 785, 316)
    if floor(this._GenINFO[134]) == 2:
        this._DT = "r"
    else:
        this._DT = "q"
    graphics.drawString(this._DT, 812, 316)
    if floor(this._GenINFO[134]) == 3:
        this._DT = "r"
    else:
        this._DT = "q"
    graphics.drawString(this._DT, 839, 316)
    if OptionsListAccount_entry == 1:
        this._DT = "a"
        if this._GenINFO[133] == 2:
            this._DT = "b"
        if this._GenINFO[135] == 0:
            graphics.drawString(this._DT, 203, 9)
            if this._GenINFO[133] != 2:
                graphics.drawString("W", 539, 12)
    else:
        if this._GenINFO[135] == 0 and this._GenINFO[133] != 2:
            graphics.drawString("X", 202, 8)
            for index in range(4):
                graphics.alpha = 0.6
                if not (this._GenINFO[194] != -1 and this._GenINFO[194] != index):
                    graphics.alpha = 1
                graphics.drawString(
                    str(CustomLists.HolesInfo[44][0]).charAt(index), round(202
                      + 119 * index), 29
                )
            graphics.alpha = 1
        if this._GenINFO[194] >= 0 and this._GenINFO[133] != 2:
            if this._GenINFO[194] >= 0:
                graphics.drawString(
                    str(CustomLists.HolesInfo[51][floor(this._GenINFO[194])]), 369, 289
                )
            graphics.drawString(
                str(CustomLists.HolesInfo[51][round(4 + this._GenINFO[194])]), 240, 295
            )
            if isMouseDown() and IsXYmouseWithinBounds(360, 521, 284, 312) == 1:
                graphics.setFont(getFont(707))
                graphics.drawString(str(["temp", "o", "p", "q"][floor(this._GenINFO[194])]), 193, 341)
        graphics.setFont(getFont(472))
        this._DT = "瓷"
        graphics.drawString(
            this._DT,
            round(437 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 10
        )
    this._GenINFO[134] += 0.0017
    if this._GenINFO[134] > 3.999:
        this._GenINFO[134] = 0
    graphics.setFont(getFont(336))
    temp = str(CustomLists.CompanionDB[floor(this._GenINFO[134]
      + PetSetInfo(999, 0))][0])
    this._DT = str(save.MonsterDefinitionsGET[temp].Name)
    if Language() >= 2:
        graphics.setFont(LANGUAGEfont())
    graphics.drawString(
        this._DT,
        round(805 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 238
    )
    if floor(this._GenINFO[134] + PetSetInfo(999, 0)) <= PetSetInfo(999, 2):
        graphics.setFont(getFont(475))
    elif floor(this._GenINFO[134] + PetSetInfo(999, 0)) <= PetSetInfo(999, 3):
        graphics.setFont(getFont(223))
    else:
        graphics.setFont(getFont(352))
    if Language() >= 2:
        graphics.setFont(LANGUAGEfont())
    this._DL1 = []
    this._DL1.push(176)
    this._DL1.push(17)
    this._DL1.push("")
    this._fonto = getFont(109)
    if Language() >= 2:
        this._fonto = LANGUAGEfont()
        this._DL1[0] = 241
    this._DL1.push(this._fonto)
    this._DT = str(CustomLists.CompanionDB[floor(this._GenINFO[134]
      + PetSetInfo(999, 0))][1])
    if Language() >= 0:
        this._DT = str(CustomLists.CompanionDefLANG[floor(Language()
          + 1)][round(this._GenINFO[134]
          + PetSetInfo(999, 0))])
    this._DL2 = linesofText(this._DT, this._DL1)
    if this._GenINFO[134] - floor(this._GenINFO[134]) < 0.07:
        graphics.alpha = round((this._GenINFO[134] - floor(this._GenINFO[134]))
          / 0.07 * 100) / 100
    elif this._GenINFO[134] - floor(this._GenINFO[134]) > 0.93:
        graphics.alpha = round((1 - (this._GenINFO[134] - floor(this._GenINFO[134])))
          / 0.07 * 100) / 100
    for s in range(len(this._DL2)):
        graphics.drawString(
            str(this._DL2[s]),
            round(805 - graphics.font.getTextWidth(str(this._DL2[s]))
              / Engine.SCALE / 2), round(270
              + 18 * s)
        )
    graphics.alpha = 1
    if this._GenINFO[133] != 2:
        if this._GenINFO[135] >= 100:
            if OptionsListAccount_entry == 1:
                this._DN7 = 0
            else:
                this._DN7 = 1
            graphics.setFont(getFont(109))
            graphics.drawString("You_found_a:", 525, 25 + 10 * this._DN7)
            graphics.setFont(getFont(472))
            if Language() >= 2:
                graphics.setFont(LANGUAGEfont())
            this._DT3 = str(save.MonsterDefinitionsGET[str(CustomLists.CompanionDB[floor(this._GenINFO[150][0])][0])].Name)
            graphics.drawString(
                this._DT3,
                round(565 - graphics.font.getTextWidth(this._DT3)
                  / Engine.SCALE / 2), 45 + 12
                  * this._DN7
            )
            if this._GenINFO[135] >= 101:
                graphics.setFont(getFont(109))
                this._DT3 = "(Click_anywhere_to_Claim)"
                graphics.drawString(
                    this._DT3,
                    round(565 - graphics.font.getTextWidth(this._DT3)
                      / Engine.SCALE / 2), 103
                      - 12 * this._DN7
                )
            this._GenINFO[153] += 1
            if this._GenINFO[153] > 70:
                this._GenINFO[153] = randomInt(0, 20)
                this._UIinventory13[93].push(addImgInst("Gicon"
                  + this._GenINFO[157] + ".png"))
                GrowImgInstREAL(this._UIinventory13[93][round(len(this._UIinventory13[93])
                  - 1)], 1, 1, 1, "OriginCentered")
                this._UIinventory13On[93].push(1)
                this._UIinventory13[93][round(len(this._UIinventory13[93])
                  - 1)].set_scaleX(0)
                this._UIinventory13[93][round(len(this._UIinventory13[93])
                  - 1)].set_scaleY(0)
                GrowImgInstREAL(this._UIinventory13[93][round(len(this._UIinventory13[93])
                  - 1)], 100, 100, 1, "Bounce Out")
                attachImageToActor(
                    this._UIinventory13[93][round(len(this._UIinventory13[93]) - 1)],
                    save.PixelHelperActor[0], 367 + randomInt(-20, 20), 50, 1
                )
                moveImageBy(this._UIinventory13[93][round(len(this._UIinventory13[93])
                  - 1)], 0, randomInt(-40, -20), 0.9, Easing.quadOut)
                fadeImageTo(this._UIinventory13[93][round(len(this._UIinventory13[93])
                  - 1)], 0, 1.25, Easing.expoIn)
        if this._GenINFO[135] == 0.01:
            graphics.setFont(getFont(109))
            this._DT = "Waiting_for_server"
            this._DN1 = 2 * save.PixelHelperActor[4].ActorEvents_229._GenInfo[16][0]
            i = 0
            while i < floor((this._DN1 - 360 * floor(this._DN1 / 360)) / 90):
                i += 1
                this._DT += "."
            graphics.drawString(this._DT, 210, round(30
              - 15 * OptionsListAccount_entry))
        if OptionsListAccount_entry == 1
            or this._GenINFO[168] == 1
            or this._GenINFO[194] >= 0:
            graphics.setFont(getFont(598))
            graphics.drawString("k", 530, 285)
            graphics.setFont(getFont(220))
            if this._GenINFO[168] == 1:
                graphics.drawString("&", 627, 298)
            else:
                graphics.drawString(
                    str(round(str(RunCodeOfType("COMP_foodCost")))), 627, 298
                )
        if OptionsListAccount_entry == 1:
            graphics.setFont(getFont(95))
            this._DT = "TIER_" + round(this._GenINFO[160] + 1) + "_TREAT"
            graphics.drawString(this._DT, 247, 291)
            if this._GenINFO[160] == 4:
                if FirebaseStorage.getCompanionGuarantee(0) >= 200:
                    this._DT = if this._GenINFO[168] == 1 then "FREE_IS_NOT_ELIGIBLE" else "GUARANTEED_MYTHIC_PET"
                else:
                    this._DT = this._GenINFO[170]
                      + (this._GenINFO[158] + "]" + this._GenINFO[159])
            else:
                this._DT = this._GenINFO[158] + "]" + this._GenINFO[159]
            graphics.drawString(
                this._DT,
                round(382 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), 312
            )
            this._DT = "$" + RunCodeOfType("COMP_foodtypeOdds") + "_ODDS"
            graphics.drawString(
                this._DT,
                round(518 - graphics.font.getTextWidth(this._DT) / Engine.SCALE), 291
            )
            graphics.setFont(getFont(598))
            this._DT = "c"
            if this._GenINFO[133] == 1:
                this._DT = "d"
            if this._GenINFO[135] == 0:
                graphics.drawString(this._DT, 535, 96)
        else:
            graphics.setFont(getFont(598))
            this._DT = "U"
            if this._GenINFO[133] == 1:
                this._DT = "V"
            if this._GenINFO[135] == 0:
                graphics.drawString(this._DT, 553, 123)
            graphics.setFont(getFont(95))
            if this._GenINFO[194] >= 0:
                this._DT = "NO|RARE_GUARANTEE;temp|UNIQUE_GUARANTEE;temp|MYTHIC_GUARANTEE;temp"
                this._DT2 = "NO|GUARANTEED_RARE|GUARANTEED_UNIQUE|GUARANTEED_MYTHIC"
                if this._GenINFO[194] >= 1:
                    this._DT = this._DT.split("|")[floor(this._GenINFO[194])]
                      + (this._GenINFO[158] + "]" + this._GenINFO[159])
                    if this._GenINFO[158] >= this._GenINFO[159]:
                        this._DT = str(this._DT2.split("|")[floor(this._GenINFO[194])])
                else:
                    this._DT = "NO_GUARANTEE"
                graphics.drawString(
                    this._DT,
                    round(382 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), 312
                )
        graphics.setFont(getFont(598))
        this._DN2 = 1000 * save.TimeAway.GlobalTime
        if this._GenINFO[169] == 0:
            this._DN2 = -1
        this._DN1 = -1
        if this._DN2 != -1:
            this._DN1 = FirebaseStorage.getFreeCompanionRemainingTime(this._DN2)
        if OptionsListAccount_entry == 1
            or this._GenINFO[168] == 1
            or this._GenINFO[194] != -1
            and this._GenINFO[135] == 0:
            if FirebaseStorage.getMyStars() >= round(str(RunCodeOfType("COMP_foodCost")))
                or this._GenINFO[168] != 0:
                if this._DN1 != 0 and this._GenINFO[168] == 1:
                    graphics.drawString("z", 531, 286)
                else:
                    this._DL1 = FirebaseStorage.getCompanionInfoMe()
                    if null == this._DL1:
                        this._DL1 = []
                    if len(this._DL1) >= max(120, FirebaseStorage.getStorage()):
                        graphics.drawString("A", 531, 286)
            else:
                graphics.drawString("z", 531, 286)
        if this._GenINFO[133] == 0:
            if this._GenINFO[135] == 0:
                if this._GenINFO[168] == 1:
                    this._DN2 = 1000 * save.TimeAway.GlobalTime
                    if this._GenINFO[169] == 0:
                        this._DN2 = -1
                    this._DN1 = -1
                    if this._DN2 != -1:
                        this._DN1 = FirebaseStorage.getFreeCompanionRemainingTime(this._DN2)
                    if this._DN1 == 0:
                        if Language() >= 0:
                            this._DT = str(round(2 * Language()))
                        else:
                            this._DT = "G"
                    elif Language() >= 0:
                        this._DT = str(round(1 + 2 * Language()))
                    else:
                        this._DT = "H"
                    if OptionsListAccount_entry == 1:
                        graphics.drawString(this._DT, 203, 41)
                        if "H" == this._DT:
                            graphics.setFont(getFont(472))
                            this._DT = if this._DN1 == -1 then "Loading_Time..." else str(TimerDisplay(this._DN1
                              / 1000 + 30))
                            graphics.drawString(
                                this._DT,
                                round(295 - graphics.font.getTextWidth(this._DT)
                                  / Engine.SCALE / 2), 82
                            )
                    elif this._DN1 == 0:
                        graphics.drawString("兜", 203, 282)
                    else:
                        graphics.drawString("公", 203, 282)
                        graphics.setFont(getFont(472))
                        this._DT = if this._DN1 == -1 then "Loading_Time..." else str(TimerDisplay(this._DN1
                          / 1000 + 30))
                        graphics.drawString(
                            this._DT,
                            round(295 - graphics.font.getTextWidth(this._DT)
                              / Engine.SCALE / 2), 318
                        )
                elif OptionsListAccount_entry == 1:
                    if Language() >= 0:
                        this._DT = str(save.Number2Letter[floor(35 + 2 * Language())])
                    else:
                        this._DT = "i"
                    graphics.drawString(this._DT, 203, 41)
                elif this._GenINFO[194] == -1:
                    graphics.drawString("兴", 203, 282)
                    graphics.drawString(
                        "<", 416,
                        round(287.5 + 4.5 * Trigg("sin", 0, 2))
                    )
                    if FirebaseStorage.getMyStars() < 70:
                        graphics.drawString("党", 477, 287)
                    else:
                        graphics.drawString(">", 490, 281)
            graphics.setFont(getFont(109))
            if Language() >= 2:
                graphics.setFont(LANGUAGEfont())
            for index2 in range(floor(PetSetInfo(999, 7))):
                this._DT = str(save.MonsterDefinitionsGET[str(CustomLists.CompanionDB[floor(index2
                  + PetSetInfo(999, 0))][0])].Name)
                if "Mr_Blueberry" == this._DT:
                    this._DT = "Mr_B.Berry"
                elif "Crystal_Carrot" == this._DT:
                    this._DT = "C._Carrot"
                elif "Crystal_Custard" == this._DT
                    or "Kristall-Kameruner" == this._DT
                    or "Donut_Cristalisé" == this._DT:
                    this._DT = "C._Custard"
                elif "Mashed_Potato" == this._DT:
                    this._DT = "M._Potato"
                elif "Dedotated_Ram" == this._DT or "Dedota_RAMmer" == this._DT:
                    this._DT = "Ram"
                elif "Samurai_Guardian" == this._DT:
                    this._DT = "Samurai"
                elif "Biggole_Mole" == this._DT:
                    this._DT = "Big_Mole"
                elif "Crystal_Capybara" == this._DT:
                    this._DT = "Capybara"
                elif "Poisonic_Frog" == this._DT:
                    this._DT = "Poison_Frog"
                elif "Green_Mushroom" == this._DT:
                    this._DT = "Mushroom"
                elif "Flying_Worm" == this._DT:
                    this._DT = "Worm"
                elif "Purp_Mushroom" == this._DT:
                    this._DT = "Purp_Mush"
                elif "Crystal_Cuttlefish" == this._DT:
                    this._DT = "Cuttlefish"
                elif "Equinox_Broadbass" == this._DT:
                    this._DT = "Broadbass"
                elif "b" == this._DT:
                    this._DT = "b"
                elif "c" == this._DT:
                    this._DT = "c"
                if Language() >= 2 and len(this._DT) > 5:
                    this._DT = this._DT.substring(0, 4) + "…"
                graphics.drawString(
                    this._DT,
                    round(77 * (index2 - 6 * floor(index2 / 6))
                      - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2 + 237), floor(197
                      + 66 * floor(index2 / 6))
                )
        if this._GenINFO[133] == 1:
            if this._GenINFO[135] == 0:
                if OptionsListAccount_entry == 1:
                    if Language() >= 0:
                        this._DT = str(save.Number2Letter[floor(36 + 2 * Language())])
                    else:
                        this._DT = "j"
                    graphics.drawString(this._DT, 203, 41)
                else:
                    graphics.drawString("}", 202, 272)
            this._DL1 = []
            this._DL2 = FirebaseStorage.getCompanionInfoMe()
            if null == this._DL2:
                this._DL2 = []
            for s in range(len(this._DL2)):
                this._DL1.push(str(this._DL2[s]).split(",")[0])
            this._DL2 = []
            for s in range(floor(PetSetInfo(999, 7))):
                if s + PetSetInfo(999, 0) in this._DL1:
                    this._DT = "t"
                else:
                    this._DT = "s"
                graphics.drawString(this._DT, 207, floor(137 + 12.5 * s))
            for s in range(floor(PetSetInfo(999, 7))):
                if round(s + PetSetInfo(999, 0)) <= PetSetInfo(999, 2):
                    graphics.setFont(getFont(475))
                elif round(s + PetSetInfo(999, 0)) <= PetSetInfo(999, 3):
                    graphics.setFont(getFont(223))
                elif round(s + PetSetInfo(999, 0)) <= PetSetInfo(999, 4):
                    graphics.setFont(getFont(352))
                elif round(s + PetSetInfo(999, 0)) <= PetSetInfo(999, 5):
                    graphics.setFont(getFont(137))
                else:
                    graphics.setFont(getFont(109))
                if Language() >= 2:
                    graphics.setFont(LANGUAGEfont())
                temp = str(CustomLists.CompanionDB[floor(s + PetSetInfo(999, 0))][0])
                this._DT = str(save.MonsterDefinitionsGET[temp].Name)
                this._DT2 = str(floor(1 / this._GenINFO[137][s] * 10000) / 100)
                this._DN3 = str(RunCodeOfType("COMP_foodtypeOdds"))
                if OptionsListAccount_entry == 1:
                    if this._DN3 > 2.9:
                        this._DT2 = if s < 4 then str(floor(this._DN3
                          / this._GenINFO[137][s]
                          * 10000) / 100) else if s < 7 then str(floor((1
                          - this._DN3 * (1 / this._GenINFO[137][0] + (1 / this._GenINFO[137][1] + (1 / this._GenINFO[137][2] + 1 / this._GenINFO[137][3]))))
                          / 3 * 10000) / 100) else "0"
                    elif this._DN3 > 1:
                        this._DT2 = if s < 7 then str(floor(this._DN3
                          / this._GenINFO[137][s]
                          * 10000) / 100) else str(floor((1
                          - this._DN3 * (1 / this._GenINFO[137][0] + (1 / this._GenINFO[137][1] + (1 / this._GenINFO[137][2] + (1 / this._GenINFO[137][3] + (1 / this._GenINFO[137][4] + (1 / this._GenINFO[137][5] + 1 / this._GenINFO[137][6])))))))
                          / 4 * 10000) / 100)
                else:
                    this._DT2 = if this._GenINFO[194] == -1 then "Select_Treat" else str(str(RunCodeOfType("COMP_foodtypeOdds")).split(",")[s])
                if len(this._DT2) < 4:
                    this._DT2 = if len(this._DT2) == 1 then this._DT2
                      + "." else this._DT2 + "0"
                if len(this._DT2) < 4:
                    this._DT2 = if len(this._DT2) == 1 then this._DT2
                      + "." else this._DT2 + "0"
                if len(this._DT2) < 4:
                    this._DT2 = if len(this._DT2) == 1 then this._DT2
                      + "." else this._DT2 + "0"
                if len(this._DT2) < 4:
                    this._DT2 = if len(this._DT2) == 1 then this._DT2
                      + "." else this._DT2 + "0"
                if len(this._DT2) < 4:
                    this._DT2 = if len(this._DT2) == 1 then this._DT2
                      + "." else this._DT2 + "0"
                if "Select_Treat" != this._DT2:
                    this._DT2 += "%"
                if Language() >= 0:
                    this._DT += "temp(" + this._DT2
                      + "):" + CustomLists.CompanionDefLANG[floor(Language()
                      + 1)][floor(s + PetSetInfo(999, 0))]
                else:
                    this._DT = if "Select_Treat" == this._DT2
                        then this._DT + ":" + CustomLists.CompanionDB[floor(s
                          + PetSetInfo(999, 0))][1]
                        else this._DT + "temp(" + this._DT2 + "):"
                          + CustomLists.CompanionDB[floor(s + PetSetInfo(999, 0))][1]
                graphics.drawString(this._DT, 221, floor(139 + 12.5 * s))
    elif this._GenINFO[133] == 2:
        if this._GenINFO[165] == 1:
            graphics.setFont(getFont(336))
            graphics.drawString(">", 634, 11)
            this._DT = "Verifying_Purchase"
            this._DN1 = 2 * save.PixelHelperActor[4].ActorEvents_229._GenInfo[16][0]
            i = 0
            while i < floor((this._DN1 - 360 * floor(this._DN1 / 360)) / 90):
                i += 1
                this._DT += "."
            graphics.drawString(
                this._DT,
                round(469 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 12
            )
        elif this._GenINFO[165] == 2:
            graphics.setFont(getFont(472))
            graphics.drawString("Purchase_Unavailable_for_iOS.", 350, 9)
            graphics.drawString("Try_Steam_or_LegendsOfIdleon.com", 328, 26)
```

**Uses:** `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `LANGUAGEfont`, `Language`, `PetSetInfo`, `RunCodeOfType`, `TimerDisplay`, `Trigg`, `addImgInst`, `charAt`, `drawString`, `getTextWidth`, `linesofText`, `push`, `setFont`, `set_rotation`, `set_scaleX`, `set_scaleY`, `split`, `substring`  
**Reads:** `CurrentMap`, `CustomLists`, `MonsterDefinitionsGET`, `Number2Letter`, `OptionsListAccount`, `PixelHelperActor`, `TimeAway`  

### _event_2

**Inputs:** `graphics`, `i`, `s`

**Tables:** `GamingBoxes[*][0]`, `GamingBoxes[*][10]`, `GamingBoxes[*][11]`, `GamingBoxes[*][12]`, `GamingBoxes[*][13]`, `GamingBoxes[*][3]`, `GamingBoxes[*][4]`, `GamingBoxes[*][7]`, `GamingBoxes[*][8]`, `GamingBoxes[*][9]`, `GamingBoxes[2][10]`, `GamingBoxes[2][11]`, `GamingBoxes[2][3]`, `GamingBoxes[2][4]`, `GamingUpgrades[*][5]`, `RANDOlist[78][*]`, `RandoListo2[0][*]`, `RandoListo2[1][*]`, `RandoListo2[2][*]`, `RandoListo2[3][*]`, `RandoListo2[4][*]`, `RandoListo2[5][*]`, `RandoListo2[7][*]`

```python
Gaming_entry = str(save.Gaming[6])
if this.wrapper.enabled and save.MenuType2 == 45:
    graphics.setFont(getFont(348))
    if save.PixelHelperActor[21].ActorEvents_510._GenINFO[1] == -1:
        graphics.drawString(":", 936, 17)
        graphics.setFont(getFont(336))
        this._DT = str(NotateNumber(save.Gaming[0], "Bits"))
        graphics.drawString(
            this._DT,
            round(832 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 24
        )
    for s in range(4):
        if save.Lv0[15] < GamingStatType("LVreq", s + 1, 0):
            graphics.setFont(getFont(585))
            graphics.drawString("a", 744, round(138 + 76 * s))
            graphics.setFont(getFont(33))
            graphics.drawString(
                str(round(GamingStatType("LVreq", s + 1, 0))), 878, 167 + 76 * s
            )
    if this._GenINFO[70] == 1:
        graphics.setFont(getFont(336))
        this._DN2 = 0
        if str(save.Number2Letter[8]) in Gaming_entry:
            this._DN2 = 13
        this._DN1 = 0
        for index in range(10):
            if str(save.Gaming[11]).charAt(index) in save.Number2Letter:
                this._DN1 += save.Number2Letter.indexOf(str(save.Gaming[11]).charAt(index))
        if str(save.Number2Letter[8]) in Gaming_entry:
            this._DT = "Log_Book_(" + this._DN1 + "/" + 10
                * round(1 + GamingStatType("SproutMaxEvo", 0, 0)) + ")"
        else:
            this._DT = "Log_Book_(" + this._DN1 + "/" + 9
                * round(1 + GamingStatType("SproutMaxEvo", 0, 0)) + ")"
        graphics.drawString(
            this._DT,
            round(378 - graphics.font.getTextWidth(this._DT)
              / Engine.SCALE / 2), round(30
              - this._DN2)
        )
        graphics.drawString(">", 692, 22)
        graphics.setFont(getFont(109))
        graphics.alpha = 0.75
        this._GenINFO[73] = max(1, GamingStatType("LogBookBitBonus", this._DN1, 0))
        this._DT = "You_have_discovered_"
          + this._DN1 + "_sprout_species,_which_gives_you_a_x"
          + NotateNumber(this._GenINFO[73], "Small")
          + "₣_multiplier"
        graphics.drawString(
            this._DT,
            round(378 - graphics.font.getTextWidth(this._DT)
              / Engine.SCALE / 2), round(58
              - this._DN2)
        )
        if str(save.Number2Letter[8]) in Gaming_entry:
            graphics.alpha = (87 + 8 * Trigg("sin", 0, 1.1)) / 100
            graphics.setFont(getFont(352))
            if GamingStatType("RatBitMulti", 0, 0) > 999:
                this._DT = "You've_reclaimed_"
                  + len(save.Research[11]) + "_of_the_Rat_King's_crowns,_which_gives_you_a_x"
                  + CommaNotation(GamingStatType("RatBitMulti", 0, 0))
                  + "₣_multiplier"
            else:
                this._DT = "You've_reclaimed_"
                  + len(save.Research[11]) + "_of_the_Rat_King's_crowns,_which_gives_you_a_x"
                  + NotateNumber(GamingStatType("RatBitMulti", 0, 0), "Small")
                  + "₣_multiplier"
            graphics.drawString(
                this._DT,
                round(378 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), round(75
                  - this._DN2)
            )
        graphics.alpha = 1
    elif this._GenINFO[57] != -1:
        if this._GenINFO[57] > 0:
            if this._GenINFO[66] != this._GenINFO[67]:
                temp = this.attributeTweens._PongScore
                if null == temp:
                    (temp = new TweenFloat()).doOnUpdate():
                        this._PongScore = temp.value
                    this.attributeTweens._PongScore = temp
                temp.tween(this._PongScore, this._GenINFO[66], Easing.quadOut, 200)
                this._GenINFO[67] = this._GenINFO[66]
            graphics.alpha = 0.5
            graphics.setFont(getFont(336))
            this._DT = "Score:temp" + CommaNotation(this._PongScore)
            graphics.drawString(
                this._DT,
                round(378 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 21
            )
            graphics.alpha = 1
    else:
        graphics.setFont(getFont(585))
        if this._GenINFO[36] > -0.5:
            graphics.drawString('"', 741, round(60 + 76 * this._GenINFO[36]))
        if this._GenINFO[51] == 1:
            this._DN1 = min(
                394 - 166
                * GamingStatType("SuperBitType", 37, 0),
                max(
                    40,
                    round(
                        save.GamingSprout[27][4] - 144 - 83
                        * GamingStatType("SuperBitType", 37, 0)
                    )
                )
            )
            if save.GamingSprout[27][5] < 225:
                this._DN2 = round(save.GamingSprout[27][5] + 56)
            else:
                this._DN2 = round(save.GamingSprout[27][5] - 89)
            this._DT = ";"
            if GamingStatType("SuperBitType", 37, 0) == 1:
                this._DT += "업"
            graphics.drawString(this._DT, this._DN1, this._DN2)
            for index2 in range(round(2 + GamingStatType("SuperBitType", 37, 0))):
                this._DT = if index2 == 0 then "x"
                  + floor(100 * GamingStatType("AcornShopBonus", index2, 0))
                    / 100 + "₣" else if index2 == 1 then "+"
                      + floor(10 * GamingStatType("AcornShopBonus", index2, 0))
                    / 10 + "%_faster" else "Luck_by_+"
                      + floor(10 * GamingStatType("AcornShopBonus", index2, 0))
                      / 10 + "%"
                graphics.setFont(getFont(109))
                graphics.drawString(
                    this._DT,
                    round(this._DN1 + (60 + 166 * index2)
                      - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), this._DN2
                      + 31
                )
                graphics.setFont(getFont(585))
                if save.Gaming[9] < GamingStatType("AcornShopCost", index2, 0):
                    graphics.drawString(">", round(this._DN1
                      + (122 + 166 * index2)), this._DN2
                      + 23)
                this._DT = str(ceil(GamingStatType("AcornShopCost", index2, 0)))
                graphics.drawString("]", round(this._DN1
                  + (133 + 166 * index2) - (getFont(472).getTextWidth(this._DT)
                  / Engine.SCALE + 18) / 2), this._DN2
                  + 3)
                graphics.setFont(getFont(472))
                graphics.drawString(
                    this._DT,
                    round(this._DN1 + (151 + 166 * index2)
                      - (graphics.font.getTextWidth(this._DT) / Engine.SCALE + 18)
                      / 2), this._DN2 + 7
                )
        if this._GenINFO[51] == 2:
            if save.GamingSprout[28][1] >= GamingStatType("ShellRankREQ", save.GamingSprout[28][2] + 1, 0):
                save.GamingSprout[28][2] += 1
                if this._UIinventory13On[38][28] == 1:
                    removeImage(this._UIinventory13[38][28])
                    this._UIinventory13On[38][28] = 0
                this._TRIGGEREDtext = "i"
                this._customEvent_W5stuffzz()
            this._DN1 = min(490, max(40, round(save.GamingSprout[28][4] - 96)))
            if save.GamingSprout[28][5] < 225:
                this._DN2 = round(save.GamingSprout[28][5] + 56)
            else:
                this._DN2 = round(save.GamingSprout[28][5] - 176)
            graphics.setFont(getFont(585))
            graphics.drawString("{", this._DN1, this._DN2)
            graphics.setFont(getFont(336))
            this._DT = "Rank_" + (save.GamingSprout[28][2] + 1)
            graphics.drawString(
                this._DT,
                round(this._DN1 + 117 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), this._DN2
                  + 12
            )
            graphics.setFont(getFont(109))
            graphics.alpha = 0.55
            this._DN7 = GamingStatType("ShellRankREQ", save.GamingSprout[28][2] + 1, 0)
              - save.GamingSprout[28][1]
            if this._DN1 < 1000:
                this._DN7 = ceil(this._DN7)
            this._DT = "Next_Rank_in_" + CommaNotation(this._DN7) + "_Evolutions"
            graphics.drawString(
                this._DT,
                round(this._DN1 + 117 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), this._DN2
                  + 49
            )
            graphics.alpha = 1
            this._DT = "+" + (save.GamingSprout[28][2] + 1)
                * GamingStatType("ImportItemBonus", 3, 0) + "%temp₣_gain"
            graphics.drawString(
                this._DT,
                round(this._DN1 + 117 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), this._DN2
                  + 82
            )
            graphics.setFont(getFont(472))
            this._DT = str(CommaNotation(save.GamingSprout[28][1]))
            graphics.drawString(
                this._DT,
                round(this._DN1 + 117 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), this._DN2
                  + 122
            )
            graphics.strokeSize = 0
            o = 245
            s = 236
            i = 139
            i = i << 16 | s << 8 | o
            graphics.fillColor = if i < 0 then i + 16777216 else i
            graphics.fillRect(
                round(this._DN1 + 14), this._DN2 + 37, 197
                * max(
                    0,
                    min(
                        1,
                        (
                            save.GamingSprout[28][1]
                            - GamingStatType(
                                "ShellRankREQ",
                                save.GamingSprout[28][2], 0
                            )
                        )
                        / (
                            GamingStatType(
                                "ShellRankREQ",
                                save.GamingSprout[28][2] + 1, 0
                            )
                            - GamingStatType(
                                "ShellRankREQ",
                                save.GamingSprout[28][2], 0
                            )
                        )
                    )
                ), 5
            )
        if this._GenINFO[51] == 3:
            this._DN1 = min(430, max(40, round(save.GamingSprout[32][4] - 96)))
            if save.GamingSprout[32][5] < 225:
                this._DN2 = round(save.GamingSprout[32][5] + 56)
            else:
                this._DN2 = round(max(36, save.GamingSprout[32][5] - 210))
            graphics.setFont(getFont(585))
            if GamingStatType("MaxSnailLV", 0, 0) >= 26
                and save.GamingSprout[32][1] >= 25:
                graphics.drawString("었", this._DN1, this._DN2 + -29)
                graphics.drawString("엉", this._DN1, this._DN2 + -19)
            else:
                graphics.drawString("었", this._DN1, this._DN2)
            graphics.drawString("6", this._DN1, this._DN2 + 10)
            for s in range(2):
                graphics.setFont(getFont(585))
                if save.GamingSprout[32][1] < 25
                    or GamingStatType("MaxSnailLV", 0, 0) == 25:
                    if save.Gaming[13] < round(3 - 2 * s):
                        graphics.drawString(">", round(this._DN1 + 243), this._DN2
                          + (63 + 53 * s))
                    graphics.setFont(getFont(109))
                    graphics.drawString(str(round(3 - 2 * s)), round(this._DN1
                      + 263), this._DN2 + (48
                      + 53 * s))
                    if s == 0:
                        this._DT = "Level_up_snail,temp"
                          + round(1000 * GamingStatType("SnailStuff", 0, 0))
                          / 10 + "%_success"
                        this._DT2 = "chance._If_it_fails,temp"
                          + round(1000 * GamingStatType("SnailStuff", 1, 0))
                          / 10 + "%_chance"
                        this._DT3 = "to_be_reset_back_to_Lv." + min(
                            5
                            * floor(save.GamingSprout[32][1] / 5),
                            AtomCollider("AtomBonuses", 10, 0)
                        )
                    else:
                        this._DT = "Encourage_snail,_increasing_the__"
                        this._DT2 = "chance_of_successful_level_up,"
                        this._DT3 = "and_decreasing_chance_of_reset."
                else:
                    if save.Gaming[13] < GamingStatType("SnailStuff", 3, s):
                        graphics.drawString(">", round(this._DN1 + 243), this._DN2
                          + (63 + 53 * s))
                    graphics.setFont(getFont(109))
                    graphics.drawString(
                        str(round(GamingStatType("SnailStuff", 3, s))), round(this._DN1
                          + 263), this._DN2 + 48
                          + 53 * s
                    )
                    if s == 0:
                        this._DT = "Level_up_snail,temp"
                          + round(1000 * GamingStatType("SnailStuff", 0, 0))
                          / 10 + "%_success"
                        this._DT2 = "chance._If_it_fails,temp"
                          + round(1000 * GamingStatType("SnailStuff", 1, 0))
                          / 10 + "%_chance"
                        this._DT3 = "to_be_reset_back_to_Lv." + min(
                            5
                            * floor(save.GamingSprout[32][1] / 5),
                            AtomCollider("AtomBonuses", 10, 0)
                        )
                    else:
                        this._DT = "Consecrate_snail,_boosting_level__"
                        save.GamingSprout
                        this._DT2 = "up_chance,_and_granting_a_layer"
                        this._DT3 = "of_protection_from_failure_("
                          + floor(save.GamingSprout[32][2])
                          + ")"
                graphics.drawString(this._DT, round(this._DN1 + 22), this._DN2
                  + (46 + 53 * s))
                graphics.drawString(this._DT2, round(this._DN1 + 22), this._DN2
                  + (61 + 53 * s))
                graphics.drawString(this._DT3, round(this._DN1 + 22), this._DN2
                  + (76 + 53 * s))
            graphics.setFont(getFont(585))
            for s in range(floor(min(25, save.GamingSprout[32][1]))):
                graphics.drawString("8", round(this._DN1
                  + (10 * s + 6 * floor(s / 5) + 11)), this._DN2
                  + 10)
            if save.GamingSprout[32][1] > 24:
                for index3 in range(floor(min(25, round(GamingStatType("MaxSnailLV", 0, 0) - 25)))):
                    if save.GamingSprout[32][1] - 25 > index3:
                        graphics.drawString("9", round(this._DN1
                          + (9 * index3 + 9 * floor(index3 / 5) + 13)), round(this._DN2
                          + -7 + index3 % 2 * -11))
                    else:
                        graphics.drawString("엇", round(this._DN1
                          + (9 * index3 + 9 * floor(index3 / 5) + 13)), round(this._DN2
                          + -7 + index3 % 2 * -11))
            graphics.setFont(getFont(472))
            this._DT = str(this._GenINFO[132]).split(",")[round(save.GamingSprout[32][1])]
              + ("_Snail_-_Lv." + round(save.GamingSprout[32][1]))
            graphics.drawString(
                this._DT,
                round(this._DN1 + (147 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2)), this._DN2
                  + 26
            )
            graphics.setFont(getFont(109))
            this._DT = "All_sprouts_give_x" + NotateNumber(
                GamingStatType("SnailStuff", 2, 0), "Big"
            ) + "₣"
            graphics.drawString(
                this._DT,
                round(this._DN1 + (104 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2)), this._DN2
                  + 162
            )
            graphics.drawString(
                str(round(save.Gaming[13])), round(this._DN1 + 245), this._DN2 + 162
            )
        if this._GenINFO[51] == 4:
            graphics.setFont(getFont(585))
            this._DN1 = min(285, max(32, round(save.GamingSprout[33][4] - 196)))
            if save.GamingSprout[33][5] < 245:
                this._DN2 = round(save.GamingSprout[33][5] + 31)
            else:
                this._DN2 = round(max(37, save.GamingSprout[33][5] - 246))
            graphics.drawString("얄", this._DN1, this._DN2)
            graphics.setFont(getFont(472))
            this._DT = str(CommaNotation(GamingStatType("RatCurrencyGain", 0, 0)))
            if GamingStatType("RatCurrencyGain", 0, 0) > 9999999:
                this._DT = str(NotateNumber(GamingStatType("RatCurrencyGain", 0, 0), "Big"))
            if GamingStatType("RatCurrencyGain", 0, 0) >= 0.01:
                this._DT += "/hr"
            else:
                this._DT = "Reclaim_1_Crown_first..."
            graphics.drawString(this._DT, round(this._DN1 + 207), this._DN2 + 125)
            graphics.setFont(getFont(109))
            this._DN3 = 1
                / GamingStatType("RatCrownOdds", 0, 0)
                * pow(1.111, len(save.Research[11]))
            this._DT = if this._DN3 < 10000 then str(round(this._DN3)) else str(NotateNumber(this._DN3, "Big"))
            graphics.drawString(this._DT, round(this._DN1 + 340), this._DN2 + 69)
            this._DT2 = "+{%_extra,King_Tokens/hr|}x_Palette,Luck_Multi|}x_chance,to_find_Crowns"
            this._DL1 = this._DT2.split("|")
            for index4 in range(3):
                graphics.setFont(getFont(585))
                if save.Gaming[14] < GamingStatType("RatShopCost", index4, 0):
                    graphics.drawString(">", round(this._DN1
                      + (122 + 140 * index4)), this._DN2
                      + 173)
                this._DT = str(ceil(GamingStatType("RatShopCost", index4, 0)))
                graphics.drawString(
                    "앰",
                    round(
                        this._DN1 + (147 + 140 * index4)
                        - (
                            getFont(472).getTextWidth(this._DT) / Engine.SCALE + 21
                        )
                    ), this._DN2 + 153
                )
                graphics.setFont(getFont(472))
                graphics.drawString(
                    this._DT,
                    round(this._DN1 + (146 + 140 * index4)
                      - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE), this._DN2
                      + 156
                )
                graphics.setFont(getFont(80))
                this._DT = "|temp" + save.GamingSprout[33][round(index4 + 1)]
                graphics.drawString(
                    this._DT,
                    round(this._DN1 + (68 + 140 * index4)
                      - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), this._DN2
                      + 153
                )
                graphics.setFont(getFont(109))
                this._DT = str(str(this._DL1[index4]).split(",")[0])
                this._DT = StringTools.replace(
                    this._DT, "{",
                    str(CommaNotation(GamingStatType("RatShopBonuses", index4, 0)))
                )
                this._DT = StringTools.replace(
                    this._DT, "}",
                    StringTools.replace(
                        str(NotateNumber(1 + GamingStatType("RatShopBonuses", index4, 0)
                          / 100, "MultiplierInfo")), "#", ""
                    )
                )
                graphics.drawString(
                    this._DT,
                    round(this._DN1 + (66 + 140 * index4)
                      - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), this._DN2
                      + 170
                )
                this._DT = str(str(this._DL1[index4]).split(",")[1])
                graphics.drawString(
                    this._DT,
                    round(this._DN1 + (66 + 140 * index4)
                      - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), this._DN2
                      + 186
                )
        graphics.setFont(getFont(472))
        this._DN1 = 0
        for s in range(25): # walks save.GamingSprout[0..24]
            if save.GamingSprout[s][1] > 0:
                this._DN1 += 1
        this._DT = this._DN1 + ("/" + GamingStatType("SproutCapacity", 0, 0))
        graphics.drawString(this._DT, 58, 19)
        if this._DN1 > 3:
            graphics.setFont(getFont(585))
            graphics.drawString(",", 647, 14)
        this._DN7 = getFont(472).getTextWidth(this._DT) / Engine.SCALE + 68
        this._DN1 = save.GamingSprout[25][0]
        if this._DN1 > 0.5:
            graphics.setFont(getFont(585))
            graphics.drawString("?", this._DN7, 17)
            graphics.setFont(getFont(472))
            if floor(pow(save.GamingSprout[25][1] * (1 + GamingStatType("ImportItemBonus", 0, 0) / 100) / 3600, 0.75)) >= GamingStatType("SproutCapacity", 0, 0):
                this._DT = "Max"
            else:
                this._DT = floor(pow(save.GamingSprout[25][1]
                  * (1 + GamingStatType("ImportItemBonus", 0, 0) / 100)
                  / 3600, 0.75)) + ("/" + GamingStatType("SproutCapacity", 0, 0))
            graphics.drawString(this._DT, this._DN7 + 17, 19)
            this._DN7 += graphics.font.getTextWidth(this._DT) / Engine.SCALE + 27
        this._DN1 = save.Gaming[8]
        if this._DN1 > 1.005:
            graphics.setFont(getFont(585))
            graphics.drawString("'", this._DN7, 17)
            graphics.setFont(getFont(472))
            this._DT = if this._DN1 < 10 then "x"
              + round(100 * this._DN1) / 100 else if this._DN1 < 100 then "x"
              + round(10 * this._DN1) / 10 else "x"
              + CommaNotation(this._DN1)
            graphics.drawString(this._DT, this._DN7 + 23, 19)
            this._DN7 += graphics.font.getTextWidth(this._DT) / Engine.SCALE + 33
        this._DN1 = save.Gaming[9]
        if this._DN1 > 0.05:
            graphics.setFont(getFont(585))
            graphics.drawString("]", this._DN7, 16)
            graphics.setFont(getFont(472))
            this._DT = str(CommaNotation(floor(this._DN1)))
            graphics.drawString(this._DT, this._DN7 + 18, 19)
            this._DN7 += graphics.font.getTextWidth(this._DT) / Engine.SCALE + 28
        if str(save.Number2Letter[5]) in Gaming_entry:
            graphics.setFont(getFont(585))
            graphics.drawString("(", this._DN7, 16)
            this._DN1 = 80000 - save.GamingSprout[30][1]
            this._DT = if this._DN1 < 1 then "Ready" else if this._DN1 < 3600 then floor(this._DN1
              / 60) + "m@" + round(this._DN1
              - 60 * floor(this._DN1 / 60))
              + "s" else if this._DN1 < 36000 then floor(this._DN1
              / 3600) + "hr@" + round(floor(this._DN1 / 60)
              - 60 * floor(this._DN1 / 3600))
              + "m" else floor(this._DN1
              / 3600) + "hr"
            graphics.setFont(getFont(472))
            graphics.drawString(this._DT, this._DN7 + 27, 19)
            this._DN7 += graphics.font.getTextWidth(this._DT) / Engine.SCALE + 37
        this._DN1 = save.Gaming[13]
        if this._DN1 > 0.05:
            graphics.setFont(getFont(585))
            graphics.drawString("7", this._DN7, 16)
            graphics.setFont(getFont(472))
            this._DT = str(CommaNotation(floor(this._DN1)))
            graphics.drawString(this._DT, this._DN7 + 24, 19)
            this._DN7 += graphics.font.getTextWidth(this._DT) / Engine.SCALE + 29
        this._DN1 = save.Gaming[14]
        if this._DN1 > 0.05:
            graphics.setFont(getFont(585))
            graphics.drawString("앰", this._DN7, 16)
            graphics.setFont(getFont(472))
            this._DT = str(CommaNotation(floor(this._DN1)))
            graphics.drawString(this._DT, this._DN7 + 24, 19)
            this._DN7 += graphics.font.getTextWidth(this._DT) / Engine.SCALE + 28
        if this._GenINFO[53] != -1:
            graphics.alpha = round(this._FadeLog) / 100
            graphics.setFont(getFont(585))
            graphics.drawString("<", 235, 62)
            graphics.drawString(")", 580, 61)
            if GamingStatType("SuperBitType", 56, 0) == 1:
                graphics.setFont(getFont(75))
                this._DT = "佳_Best_Round:" + round(save.OptionsListAccount[497])
                graphics.drawString(
                    this._DT,
                    round(636 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), 413
                )
                graphics.alpha = (70 + 20 * Trigg("sin", 0, 1.2)) / 100
                this._DT = "x" + NotateNumber(
                    max(1, GamingStatType("LogGameMulti", 0, 0)), "Small"
                ) + "₣"
                graphics.drawString(
                    this._DT,
                    round(636 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), 427
                )
                graphics.alpha = 1
            graphics.setFont(getFont(319))
            graphics.drawString("ROUND_" + max(1, this._GenINFO[52]), 610, 68)
            this._DN1 = 3600 * CustomLists.RandoListo2[7][floor(max(0, min(this._GenINFO[52], 12)))]
            if this._DN1 < 86400:
                graphics.setFont(getFont(323))
                this._DT = "PICK_THE_*_AND_WIN_"
                  + floor(this._DN1 / 3600)
                  + "@HR_PROGRESS"
            else:
                graphics.setFont(getFont(324))
                this._DT = "PICK_THE_*_AND_WIN_"
                  + floor(this._DN1 / 8640)
                  / 10 + "@DAYS_PROGRESS"
            graphics.drawString(
                this._DT,
                round(380 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), 419
            )
            graphics.alpha = 1
    if this._GenINFO[36] == 0:
        for index5 in range(3): # walks save.Gaming[1..3]
            this._DN2 = 197 * index5
            if save.Gaming[index5 + 1] >= 500:
                graphics.setFont(getFont(564))
            elif save.Gaming[index5 + 1] >= 200:
                graphics.setFont(getFont(324))
            elif save.Gaming[index5 + 1] >= 100:
                graphics.setFont(getFont(323))
            elif save.Gaming[index5 + 1] >= 50:
                graphics.setFont(getFont(322))
            else:
                graphics.setFont(getFont(319))
            this._DT = "LV.@" + round(save.Gaming[index5 + 1])
            graphics.drawString(
                this._DT,
                round(226 + this._DN2 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), 166
            )
            graphics.setFont(getFont(109))
            this._DT = str(CustomLists.GamingUpgrades[index5][5])
            if index5 == 0:
                this._DT = StringTools.replace(
                    this._DT, "{",
                    str(NotateNumber(GamingStatType("SproutValueBase", 0, 0), "Bits"))
                )
            elif index5 == 1:
                this._DN1 = GamingStatType("SproutGrowthTime", 0, 0)
                    * (1 / GamingStatType("SproutGrowthCHANCE", -1, 0)) / 60
                this._DT = if this._DN1 > 60 then StringTools.replace(this._DT, "{", floor(100 * this._DN1 / 60)
                  / 100 + "@Hr") else if this._DN1 > 1 then StringTools.replace(this._DT, "{", floor(10 * this._DN1)
                  / 10 + "@Min") else StringTools.replace(this._DT, "{", floor(600 * this._DN1)
                  / 10 + "@Sec")
            elif index5 == 2:
                this._DT = StringTools.replace(this._DT, "{", str(GamingStatType("SproutCapacity", 0, 0)))
            this._DL1 = []
            this._DL1.push(176)
            this._DL1.push(17)
            this._DL1.push("")
            this._fonto = getFont(109)
            this._DL1.push(this._fonto)
            this._DL2 = linesofText(this._DT, this._DL1)
            for index6 in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[index6]),
                    round(226 + this._DN2 - graphics.font.getTextWidth(str(this._DL2[index6]))
                      / Engine.SCALE / 2), round(187
                      + 17 * index6)
                )
            graphics.setFont(getFont(472))
            this._DT = "Cost:temp" + NotateNumber(
                GamingStatType("FertilizerUpgCosts", index5, 0), "Bits"
            )
            graphics.drawString(this._DT, round(137 + this._DN2), 250)
            graphics.setFont(getFont(585))
            if save.Gaming[0] >= GamingStatType("FertilizerUpgCosts", index5, 0):
                this._DT = "b"
            else:
                this._DT = "c"
            graphics.drawString(this._DT, round(244 + this._DN2), 242)
    elif this._GenINFO[36] == 1:
        graphics.setFont(getFont(585))
        for s in range(9): # walks save.Number2Letter[4..12], save.OptionsListAccount[583..591]
            if save.Gaming[4] > s
                or s == 8
                and ResearchStuff("KingRatUnlocked", 0, 0) == 1:
                if this._GenINFO[41] == s:
                    graphics.drawString(
                        "|",
                        CustomLists.RandoListo2[3][2 * s],
                        CustomLists.RandoListo2[3][2 * s + 1]
                    )
                if s < 8:
                    graphics.drawString(
                        str(save.Number2Letter[4 + s]),
                        CustomLists.RANDOlist[78][2 * s],
                        CustomLists.RANDOlist[78][2 * s + 1]
                    )
                    if save.OptionsListAccount[533] == 1
                        and save.OptionsListAccount[round(583 + s)] == 1:
                        graphics.drawString(
                            "菖", CustomLists.RandoListo2[3][2 * s] + 33, 2
                            + CustomLists.RandoListo2[3][2 * s + 1]
                        )
        if str(save.Number2Letter[8]) in Gaming_entry:
            graphics.drawString("펌", 372, 194)
            if save.OptionsListAccount[591] == 1 and save.OptionsListAccount[533] == 1:
                graphics.drawString("菖", 417, 203)
        graphics.setFont(getFont(472))
        this._DT = str(NotateNumber(save.Gaming[5], "Big"))
        graphics.drawString(
            this._DT,
            round(500 - graphics.font.getTextWidth(this._DT) / Engine.SCALE), 126
        )
        graphics.setFont(getFont(585))
        graphics.drawString(
            ":",
            round(
                475
                - getFont(472).getTextWidth(this._DT) / Engine.SCALE
            ), 119
        )
        graphics.setFont(getFont(109))
        this._DT = floor(1000 * GamingStatType("NewMutantChanceDEC", 0, 0)) / 10 + "%"
        graphics.drawString(
            this._DT,
            round(554 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 122
        )
        if save.Gaming[4] > 0:
            graphics.setFont(getFont(585))
            graphics.drawString("脾}}}}}}}}}}脸", 40, 398)
            graphics.setFont(getFont(109))
            this._DL1 = if this._GenINFO[41] == -1 then ["Click_on_any_unlocked_mutation_to_see_more_info", "Mutations_offer_boosted_rewards_compared_to_sprouts!"] else str(CustomLists.RandoListo2[0][floor(this._GenINFO[41])]).split("|")
            for index7 in range(len(this._DL1)):
                graphics.drawString(str(this._DL1[index7]), 48, 412
                  + 16 * index7 - 7 * floor(len(this._DL1) / 2))
        graphics.setFont(getFont(585))
        if save.Gaming[5] < 1:
            graphics.drawString("[", 626, 120)
        if save.Gaming[0] < GamingStatType("MutateUpgCosts", 0, 0):
            graphics.drawString("c", 605, 354)
        graphics.setFont(getFont(319))
        this._DT = "LV.@" + round(save.Gaming[7])
        graphics.drawString(
            this._DT,
            round(569 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 264
        )
        graphics.setFont(getFont(472))
        this._DT = "Cost:temp" + NotateNumber(
            GamingStatType("MutateUpgCosts", 0, 0), "Bits"
        )
        graphics.drawString(this._DT, 485, 362)
        graphics.setFont(getFont(109))
        i = 0
        while i < 4:
            s = i
            i += 1
            if s == 0:
                this._DT = "Sprouts_have_a_"
                  + floor(10000 * GamingStatType("SproutGrowthCHANCEperMUT", 0, 0))
                  / 100 + "%_chance_to_evolve"
            elif s == 1:
                this._DT = "each_growth_cycle,_and_give_more_₣"
            elif s == 2:
                this._DT = "Sprouts_can_evolve_up_to_"
                  + (GamingStatType("SproutMaxEvo", 0, 0) + 1)
                  + "_times"
                graphics.alpha = 0.6
            elif s == 3:
                this._DT = "temp"
            graphics.drawString(
                this._DT,
                round(570 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), round(294
                  + 16 * s + 4 * floor(s / 2))
            )
        graphics.alpha = 1
    elif this._GenINFO[36] == 2:
        graphics.setFont(getFont(585))
        i = 0
        while i < 10:
            s = i
            i += 1
            if s != 2:
                if str(save.Number2Letter[s]) not in Gaming_entry:
                    this._DT = str(save.Number2Letter[15 + s])
                    this._DN1 = CustomLists.GamingBoxes[s][3]
                    this._DN2 = CustomLists.GamingBoxes[s][4]
                else:
                    this._DT = str(save.Number2Letter[27 + s])
                    this._DN1 = CustomLists.GamingBoxes[s][10]
                    this._DN2 = CustomLists.GamingBoxes[s][11]
                    if "I" == this._DT:
                        this._DT = "¥"
                    elif "J" == this._DT:
                        this._DT = "£"
                graphics.drawString(this._DT, this._DN1, this._DN2)
        if str(save.Number2Letter[2]) not in Gaming_entry:
            graphics.drawString(
                str(save.Number2Letter[17]),
                CustomLists.GamingBoxes[2][3],
                CustomLists.GamingBoxes[2][4]
            )
        else:
            graphics.drawString(
                str(save.Number2Letter[29]),
                CustomLists.GamingBoxes[2][10],
                CustomLists.GamingBoxes[2][11]
            )
        if this._GenINFO[40] != -1:
            if str(save.Number2Letter[floor(this._GenINFO[40])]) not in Gaming_entry:
                this._DN1 = CustomLists.GamingBoxes[floor(this._GenINFO[40])][7]
                this._DN2 = CustomLists.GamingBoxes[floor(this._GenINFO[40])][8]
                graphics.setFont(getFont(585))
                graphics.drawString("@", this._DN1, this._DN2)
                if save.Gaming[0] < GamingStatType("BoxCost", this._GenINFO[40], 0):
                    graphics.drawString("[", this._DN1 + 194, this._DN2 + 102)
                graphics.setFont(getFont(472))
                this._DT = str(CustomLists.GamingBoxes[floor(this._GenINFO[40])][0])
                graphics.drawString(
                    this._DT,
                    round(this._DN1 + 146 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), this._DN2
                      + 33
                )
                graphics.setFont(getFont(336))
                this._DT = str(NotateNumber(GamingStatType("BoxCost", this._GenINFO[40], 0), "Bits"))
                graphics.drawString(this._DT, round(this._DN1 + 90), this._DN2 + 105)
                graphics.setFont(getFont(109))
                this._DT = str(CustomLists.GamingBoxes[floor(this._GenINFO[40])][9])
                this._DL1 = []
                this._DL1.push(232)
                this._DL1.push(17)
                this._DL1.push("")
                this._fonto = getFont(109)
                this._DL1.push(this._fonto)
                this._DL2 = linesofText(this._DT, this._DL1)
                for index8 in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[index8]),
                        round(this._DN1 + 146 - graphics.font.getTextWidth(str(this._DL2[index8]))
                          / Engine.SCALE / 2), round(this._DN2
                          + 58 + 17 * index8)
                    )
            else:
                this._DN1 = CustomLists.GamingBoxes[floor(this._GenINFO[40])][12]
                this._DN2 = CustomLists.GamingBoxes[floor(this._GenINFO[40])][13]
                graphics.setFont(getFont(585))
                graphics.drawString("!", this._DN1, this._DN2)
                graphics.setFont(getFont(472))
                this._DT = str(CustomLists.RandoListo2[1][floor(this._GenINFO[40])])
                graphics.drawString(
                    this._DT,
                    round(this._DN1 + (179 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2)), round(this._DN2
                      + 30)
                )
                graphics.setFont(getFont(109))
                this._DT = str(CustomLists.RandoListo2[2][floor(this._GenINFO[40])])
                this._DL1 = []
                this._DL1.push(315)
                this._DL1.push(17)
                this._DL1.push("")
                this._fonto = getFont(109)
                this._DL1.push(this._fonto)
                this._DL2 = linesofText(this._DT, this._DL1)
                graphics.alpha = 0.6
                for s in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[s]),
                        round(this._DN1 + 179 - graphics.font.getTextWidth(str(this._DL2[s]))
                          / Engine.SCALE / 2), round(this._DN2
                          + 50 + 15 * s)
                    )
                graphics.alpha = 1
                this._DL2 = str(CustomLists.RandoListo2[4][floor(this._GenINFO[40])]).split("|")
                for s in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[s]),
                        round(this._DN1 + 179 - graphics.font.getTextWidth(str(this._DL2[s]))
                          / Engine.SCALE / 2), round(this._DN2
                          + 106 + 17 * s)
                    )
                graphics.setFont(getFont(319))
                this._DT = "LV.@" + round(save.GamingSprout[floor(25
                  + this._GenINFO[40])][0])
                graphics.drawString(
                    this._DT,
                    round(this._DN1 + 125 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), round(this._DN2
                      + 156)
                )
                graphics.setFont(getFont(109))
                this._DT = StringTools.replace(
                    str(CustomLists.RandoListo2[5][floor(this._GenINFO[40])]), "{",
                    str(GamingStatType("ImportItemBonus", this._GenINFO[40], 0))
                )
                graphics.drawString(
                    this._DT,
                    round(this._DN1 + 125 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), round(this._DN2
                      + 173)
                )
                graphics.setFont(getFont(472))
                this._DT = "Cost:temp" + NotateNumber(
                    GamingStatType("ImportItemCOST", this._GenINFO[40], 0), "Bits"
                )
                graphics.drawString(
                    this._DT,
                    round(this._DN1 + 287 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), round(this._DN2
                      + 152)
                )
                graphics.setFont(getFont(585))
                if save.Gaming[0] >= GamingStatType("ImportItemCOST", this._GenINFO[40], 0):
                    graphics.drawString("b", round(this._DN1
                      + 251), round(this._DN2
                      + 167))
```

**Uses:** `AtomCollider`, `CommaNotation`, `GamingStatType`, `NotateNumber`, `ResearchStuff`, `Trigg`, `_customEvent_W5stuffzz`, `charAt`, `doOnUpdate`, `drawString`, `fillRect`, `getTextWidth`, `indexOf`, `linesofText`, `push`, `setFont`, `split`, `tween`  
**Reads:** `CustomLists`, `Gaming`, `GamingSprout`, `Lv0`, `MenuType2`, `Number2Letter`, `OptionsListAccount`, `PixelHelperActor`, `Research`  

### _event_3

**Inputs:** `graphics`, `i`, `s`

**Tables:** `ArtifactInfo[*]`, `ArtifactInfo[*][0]`, `ArtifactInfo[*][11]`, `ArtifactInfo[*][13]`, `ArtifactInfo[*][3]`, `ArtifactInfo[*][4]`, `ArtifactInfo[*][5]`, `ArtifactInfo[*][7]`, `ArtifactInfo[*][9]`, `GamingPalette[*][0]`, `GamingPalette[*][10]`, `GamingPalette[*][1]`, `GamingPalette[*][2]`, `GamingPalette[*][3]`, `GamingUpg[*][0]`, `GamingUpg[*][3]`, `Spelunky[15][*]`

```python
Sailing_entry = save.Sailing[3][floor(this._GenINFO[90])]
GamingUpg_entry = str(CustomLists.GamingUpg[floor(this._GenINFO[130])][0])
if this.wrapper.enabled:
    if save.MenuType2 == 45:
        if this._GenINFO[36] == 3:
            graphics.setFont(getFont(472))
            if this._GenINFO[130] == -1:
                graphics.drawString("Select_an_available_bonus_to_see_what_it_does!", 171, 71)
            elif this._GenINFO[130] == 0:
                graphics.drawString(
                    StringTools.replace(StringTools.replace(GamingUpg_entry, "{", str(NotateNumber(pow(1.03, this._GenINFO[131]), "Big"))), "}", str(this._GenINFO[131])), 171, 71
                )
            elif this._GenINFO[130] == 12:
                graphics.drawString(
                    StringTools.replace(GamingUpg_entry, "{", str(round(save.Lv0[15]))), 171, 71
                )
            elif this._GenINFO[130] == 24:
                graphics.drawString(
                    StringTools.replace(
                        GamingUpg_entry, "{",
                        str(NotateNumber(pow(1.01, len(save.Spelunk[6])), "Smaller"))
                    ), 171, 71
                )
            elif this._GenINFO[130] == 26:
                graphics.drawString(
                    StringTools.replace(
                        GamingUpg_entry, "{",
                        str(NotateNumber(pow(1.02, len(save.Spelunk[6])), "Smaller"))
                    ), 171, 71
                )
            elif this._GenINFO[130] == 28:
                graphics.drawString(
                    StringTools.replace(GamingUpg_entry, "{", str(round(20
                      * max(0, save.GamingSprout[32][1] - 25)))), 171, 71
                )
            elif this._GenINFO[130] == 32:
                graphics.drawString(
                    StringTools.replace(
                        GamingUpg_entry, "{",
                        str(NotateNumber(pow(1.05, len(save.Spelunk[6])), "Smaller"))
                    ), 171, 71
                )
            elif this._GenINFO[130] == 38:
                graphics.drawString(
                    StringTools.replace(
                        GamingUpg_entry, "{",
                        str(CommaNotation(GamingStatType("PaletteBonus", 37, 0)))
                    ), 171, 71
                )
            elif this._GenINFO[130] == 42:
                graphics.drawString(
                    StringTools.replace(GamingUpg_entry, "{", str(round(save.Lv0[17]))), 171, 71
                )
            elif this._GenINFO[130] == 45:
                graphics.drawString(
                    StringTools.replace(GamingUpg_entry, "{", str(round(max(0, 3 * (save.Lv0[15] - 200))))), 171, 71
                )
            elif this._GenINFO[130] == 47:
                graphics.drawString(
                    StringTools.replace(GamingUpg_entry, "{", str(floor(max(0, 0.01 * (save.Lv0[0] - 500))))), 171, 71
                )
            elif this._GenINFO[130] == 55:
                graphics.drawString(
                    StringTools.replace(
                        GamingUpg_entry, "{",
                        str(NotateNumber(1 + 0.02
                          * max(0, save.Lv0[16] - 300), "Smaller"))
                    ), 171, 71
                )
            else:
                graphics.drawString(GamingUpg_entry, 171, 71)
            for index in range(24):
                this._DN1 = 0
                if index - 6 >= 0
                    and str(save.Number2Letter[floor(index - 6 + 24 * this._GenINFO[203])]) in str(save.Gaming[12]):
                    this._DN1 = 1
                if index - 1 >= 0
                    and index - 6 * floor(index / 6) != 0
                    and str(save.Number2Letter[floor(index - 1 + 24 * this._GenINFO[203])]) in str(save.Gaming[12]):
                    this._DN1 = 1
                if index + 1 >= 0
                    and index - 6 * floor(index / 6) != 5
                    and str(save.Number2Letter[floor(index + 1 + 24 * this._GenINFO[203])]) in str(save.Gaming[12]):
                    this._DN1 = 1
                if index == 0:
                    this._DN1 = 1
                this._DN2 = 27 + 112 * (index - 6 * floor(index / 6))
                this._DN3 = 96 + 75 * floor(index / 6)
                this._DN7 = 0
                graphics.setFont(getFont(6))
                if str(save.Number2Letter[floor(index + 24 * this._GenINFO[203])]) in str(save.Gaming[12]):
                    if this._GenINFO[203] == 1:
                        graphics.drawString("텅", this._DN2 + 21, this._DN3 + 42)
                    elif this._GenINFO[203] == 2:
                        graphics.drawString("游", this._DN2 + 21, this._DN3 + 42)
                    else:
                        graphics.drawString("U", this._DN2 + 21, this._DN3 + 42)
                    this._DN7 = 1
                elif this._DN1 == 1:
                    if save.Gaming[0] < GamingStatType("SuperbitCost", round(index + 24 * this._GenINFO[203]), 0):
                        graphics.drawString("V", this._DN2 + 26, this._DN3 + 40)
                    else:
                        graphics.drawString("W", this._DN2 + 26, this._DN3 + 40)
                    graphics.setFont(getFont(472))
                    this._DT = str(NotateNumber(GamingStatType("SuperbitCost", round(index + 24 * this._GenINFO[203]), 0), "Bits"))
                    graphics.drawString(
                        this._DT,
                        round(this._DN2 + 59 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2), round(this._DN3
                          + 50)
                    )
                    this._DN7 = 1
                else:
                    graphics.drawString("X", this._DN2 + 36, this._DN3 + 11)
                if this._DN7 == 1:
                    if str(save.Number2Letter[floor(index + 24 * this._GenINFO[203])]) in str(save.Gaming[12]):
                        if this._GenINFO[203] == 1:
                            graphics.setFont(getFont(108))
                        elif this._GenINFO[203] == 2:
                            graphics.setFont(getFont(74))
                        else:
                            graphics.setFont(getFont(151))
                    else:
                        graphics.setFont(getFont(33))
                    this._DL2 = str(CustomLists.GamingUpg[floor(index
                      + 24 * this._GenINFO[203])][3]).toUpperCase().split("|")
                    for index2 in range(len(this._DL2)):
                        graphics.drawString(
                            str(this._DL2[index2]),
                            round(this._DN2 + 73.5
                              - graphics.font.getTextWidth(str(this._DL2[index2]))
                              / Engine.SCALE / 2), round(this._DN3
                              + 5 + 16 * index2)
                        )
            if this._GenINFO[130] >= 0:
                graphics.setFont(getFont(222))
                graphics.drawString("}", round(43
                  + 112 * (this._GenINFO[130]
                  - 6 * floor(this._GenINFO[130] / 6))), round(87
                  + 75 * floor((this._GenINFO[130] - 24 * this._GenINFO[203])
                  / 6)))
            if Spelunk("DuperBits", 0, 0) == 1:
                graphics.setFont(getFont(222))
                this._DT = ":"
                if ResearchStuff("ZuperBitsUnlocked", 0, 0) == 1:
                    this._DT += "@"
                this._DT += "$"
                graphics.drawString(this._DT, 40, 399)
                if this._GenINFO[203] == 1:
                    graphics.drawString(";", 46, 62)
                    graphics.drawString(">", 134, 402)
                elif this._GenINFO[203] == 2:
                    graphics.drawString("!", 46, 62)
                    graphics.drawString("#", 220, 402)
                else:
                    graphics.drawString("<", 50, 403)
        if this._GenINFO[36] == 4:
            graphics.setFont(getFont(222))
            graphics.drawString("I", 594, 94)
            graphics.drawString("F", 615, 155)
            if save.OptionsListAccount[411] == 0:
                this._DT = "D"
            else:
                graphics.drawString("H", 586, 190)
                this._DT = "E"
            graphics.drawString(
                this._DT,
                round(618 + this._UIinventory13[40][37].get_x() / Engine.SCALE), 157
            )
            graphics.setFont(getFont(585))
            graphics.drawString("脾}}}}}}}}}}}}}脸", 40, 401)
            graphics.setFont(getFont(109))
            graphics.alpha = 1
            this._DN1 = this._GenINFO[206] - floor(this._GenINFO[206])
            if this._DN1 < 0.1:
                graphics.alpha = 1000 * this._DN1 / 100
            elif this._DN1 > 0.9:
                graphics.alpha = 1000 * (1 - this._DN1) / 100
            this._DL2 = str(CustomLists.Spelunky[15][floor(this._GenINFO[206])]).split("|")
            for r in range(len(this._DL2)):
                this._DT = str(this._DL2[r])
                graphics.drawString(
                    this._DT,
                    round(319 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), round(415
                      - 7.5 * (len(this._DL2) - 1)
                      + 15 * r)
                )
            graphics.alpha = 1
            graphics.setFont(getFont(222))
            if this._GenINFO[204] == -1:
                graphics.drawString("G", 593, 343)
                graphics.setFont(getFont(109))
                this._DT = StringTools.replace(
                    str(NotateNumber(GamingStatType("PaletteLuck", 0, 0), "MultiplierInfo")), "#", "x"
                )
                graphics.drawString(
                    this._DT,
                    round(648 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), 356
                )
                this._DT = "Select_a_colour"
                graphics.drawString(
                    this._DT,
                    round(648 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), 272
                )
                this._DT = "to_see_info"
                graphics.drawString(
                    this._DT,
                    round(648 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), 287
                )
            else:
                graphics.setFont(getFont(109))
                this._DT = str(CustomLists.GamingPalette[floor(this._GenINFO[204])][3])
                graphics.drawString(
                    this._DT,
                    round(675 - (graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE + 27) / 2), 255
                )
                graphics.setFont(getFont(80))
                this._DT2 = "|" + save.Spelunk[9][floor(this._GenINFO[204])]
                graphics.drawString(
                    this._DT2,
                    round(661.5 - graphics.font.getTextWidth(this._DT2)
                      / Engine.SCALE / 2), 269
                )
                graphics.setFont(getFont(109))
                this._fonto = getFont(109)
                this._DL1 = []
                this._DL1.push(119)
                this._DL1.push(1)
                this._DL1.push("")
                this._DL1.push(this._fonto)
                this._DT = str(CustomLists.GamingPalette[floor(this._GenINFO[204])][10])
                this._DT = StringTools.replace(
                    this._DT, "{",
                    str(CommaNotation(GamingStatType("PaletteBonus", this._GenINFO[204], 0)))
                )
                this._DT = StringTools.replace(this._DT, "#", str(floor(100
                  * GamingStatType("PaletteBonus", this._GenINFO[204], 0))
                  / 100))
                this._DT = StringTools.replace(
                    this._DT, "}",
                    StringTools.replace(
                        str(NotateNumber(1 + GamingStatType("PaletteBonus", this._GenINFO[204], 0)
                          / 100, "MultiplierInfo")), "#", ""
                    )
                )
                this._DL2 = linesofText(this._DT, this._DL1)
                for index3 in range(len(this._DL2)):
                    this._DT = str(this._DL2[index3])
                    graphics.drawString(
                        this._DT,
                        round(650 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2), round(306
                          - 7.5 * (len(this._DL2) - 1)
                          + 15 * index3)
                    )
                graphics.setFont(getFont(222))
                if this._GenINFO[204] in save.Spelunk[10]:
                    this._DT = "M"
                else:
                    this._DT = "N"
                graphics.drawString(this._DT, 614, 345)
            for r in range(len(save.Spelunk[10])):
                this._DRI = save.Spelunk[10][r]
                if this._DRI >= 0:
                    graphics.setFont(getFont(222))
                    graphics.drawString("L", round(79
                      + floor((this._DRI + 0.5)
                      / 7.5) % 2 * -33 + 66 * ceil(this._DRI
                      - 7.5 * floor((this._DRI + 0.5) / 7.5))), round(90
                      + 56 * floor((this._DRI + 0.5)
                      / 7.5)))
            for r in range(floor(GamingStatType("TotalSelectorSlots", 0, 0))):
                graphics.setFont(getFont(222))
                if save.Spelunk[10][r] == -1:
                    this._DT = "K"
                else:
                    this._DT = "J"
                graphics.drawString(
                    this._DT,
                    round(25 * r - 25 * floor(GamingStatType("TotalSelectorSlots", 0, 0)
                      / 2) + 299),
                    round(63 + round(ceil((GamingStatType("TotalSelectorSlots", 0, 0) + 1)
                      / 2) + 1 + r) % 2 * 4)
                )
            if save.OptionsListAccount[412] == 0:
                this._DT = "Q"
            elif save.OptionsListAccount[412] == 1:
                this._DT = "P"
            else:
                this._DT = "O"
            graphics.drawString(this._DT, 482, 63)
            if save.OptionsListAccount[412] == 1:
                for index4 in range(37):
                    if save.Spelunk[9][index4] > 0:
                        this._DRI = index4
                        if save.Spelunk[9][index4] > 24:
                            graphics.setFont(getFont(259))
                            this._DT = "#" + round(save.Spelunk[9][index4])
                            this._DN1 = 25
                            this._DN2 = 28
                        elif save.Spelunk[9][index4] > 9:
                            graphics.setFont(getFont(309))
                            this._DT = "遅" + round(save.Spelunk[9][index4])
                            this._DN1 = 28
                            this._DN2 = 30
                        else:
                            graphics.setFont(getFont(80))
                            this._DT = "|" + round(save.Spelunk[9][index4])
                            this._DN1 = 29
                            this._DN2 = 31
                        graphics.drawString(
                            "負",
                            round(112 - graphics.font.getTextWidth("負")
                              / Engine.SCALE / 2 + floor((this._DRI + 0.5)
                              / 7.5) % 2 * -33 + 66
                              * ceil(this._DRI - 7.5
                              * floor((this._DRI + 0.5) / 7.5))), round(90
                              + this._DN1 + 56 * floor((this._DRI + 0.5)
                              / 7.5))
                        )
                        graphics.drawString(
                            this._DT,
                            round(112 - graphics.font.getTextWidth(this._DT)
                              / Engine.SCALE / 2 + floor((this._DRI + 0.5)
                              / 7.5) % 2 * -33 + 66
                              * ceil(this._DRI - 7.5
                              * floor((this._DRI + 0.5) / 7.5))), round(90
                              + this._DN2 + 56 * floor((this._DRI + 0.5)
                              / 7.5))
                        )
            elif save.OptionsListAccount[412] == 2:
                this._DL1 = []
                for r in range(37):
                    if save.Spelunk[9][r] > 0:
                        this._DL2 = str(RunCodeOfType("AdjacentHex" + r)).split(",")
                        for index5 in range(len(this._DL2)):
                            if this._DL2[index5] not in this._DL1:
                                this._DL1.push(this._DL2[index5])
                for r in range(37):
                    this._DRI = r
                    if save.Spelunk[9][floor(this._DRI)] >= 1:
                        this._DN1 = 1 / GamingStatType("LVupChance", this._DRI, 0)
                    else:
                        this._DN1 = 1 / GamingStatType("PalUnlockChance", this._DRI, 0)
                        if this._DRI not in this._DL1:
                            this._DN1 = -1
                    if this._DN1 != -1:
                        this._DT = if this._DN1 > 999999
                            then str(NotateNumber(this._DN1, "Big"))
                            else str(CommaNotation(this._DN1))
                        graphics.setFont(getFont(309))
                        graphics.drawString(
                            "過",
                            round(112 - graphics.font.getTextWidth("過")
                              / Engine.SCALE / 2 + floor((this._DRI + 0.5)
                              / 7.5) % 2 * -33 + 66
                              * ceil(this._DRI - 7.5
                              * floor((this._DRI + 0.5) / 7.5))), round(111
                              + 56 * floor((this._DRI + 0.5)
                              / 7.5))
                        )
                        graphics.drawString(
                            this._DT,
                            round(112 - graphics.font.getTextWidth(this._DT)
                              / Engine.SCALE / 2 + floor((this._DRI + 0.5)
                              / 7.5) % 2 * -33 + 66
                              * ceil(this._DRI - 7.5
                              * floor((this._DRI + 0.5) / 7.5))), round(126
                              + 56 * floor((this._DRI + 0.5)
                              / 7.5))
                        )
            if this._GenINFO[205] == 1:
                this._GenINFO[205] = 0
                for index6 in range(floor(GamingStatType("TotalSelectorSlots", 0, 0))):
                    if this._UIinventory13On[40][38 + index6] == 1:
                        removeImage(this._UIinventory13[40][38 + index6])
                        this._UIinventory13On[40][38 + index6] = 0
                    if save.Spelunk[10][index6] >= 0:
                        this._UIinventory13[40][38
                          + index6] = getExternalImage("GamingHexS.png").clone()
                        temp = this._UIinventory13[40][38 + index6]
                        o = 255
                        g = 255
                        l = 255
                        if null == l:
                            l = 0
                        if null == g:
                            g = 0
                        if null == o:
                            o = 0
                        d = floor(CustomLists.GamingPalette[floor(save.Spelunk[10][index6])][0])
                        b = floor(CustomLists.GamingPalette[floor(save.Spelunk[10][index6])][1])
                        N = floor(CustomLists.GamingPalette[floor(save.Spelunk[10][index6])][2])
                        if null == N:
                            N = 0
                        if null == b:
                            b = 0
                        if null == d:
                            d = 0
                        imageSwapColor(temp, o << 16 | g << 8 | l, d << 16 | b << 8 | N)
                        this._UIinventory13[40][38
                          + index6] = new BitmapWrapper(new Bitmap(this._UIinventory13[40][38
                          + index6]))
                        attachImageToActor(
                            this._UIinventory13[40][38 + index6], this.actor,
                            round(25 * index6 - 25
                              * floor(GamingStatType("TotalSelectorSlots", 0, 0) / 2)
                              + 298),
                            round(64 + round(ceil((GamingStatType("TotalSelectorSlots", 0, 0) + 1)
                              / 2) + 1 + index6) % 2
                              * 4), 1
                        )
                        this._UIinventory13On[40][38 + index6] = 1
    if this._GenINFO[120] == 1 and Script.engine.EveryScene._GenInfoALL[14] == 0:
        if this._UIinventory13On[75] == 0:
            attachImageToActor(
                this._UIinventory13[75],
                save.OriginPixelActor[5], 326, 5, 1
            )
            this._UIinventory13On[75] = 1
        this._DT = FirebaseStorage.getServerVarLoadString("1LavaChat")
        this._DL1 = []
        this._DL1.push(247)
        this._DL1.push(17)
        this._DL1.push("")
        this._fonto = getFont(109)
        this._DL1.push(this._fonto)
        this._DL2 = linesofText(this._DT, this._DL1)
        setDrawingLayerToActorLayer(save.OriginPixelActor[5])
        graphics.setFont(getFont(734))
        for r in range(floor(max(0, len(this._DL2) - 3))):
            graphics.drawString("\\", 326, round(79 + 17 * r))
        graphics.setFont(getFont(109))
        i = 0
        while i < len(this._DL2):
            r = i
            i += 1
            if r < 2:
                graphics.drawString(str(this._DL2[r]), 366, 35 + 17 * r)
            else:
                graphics.drawString(str(this._DL2[r]), 342, 35 + 17 * r)
        setDrawingLayerToActorLayer(this.actor)
    if this._GenINFO[90] >= -1:
        if this._GenINFO[90] < 0:
            graphics.setFont(getFont(472))
            this._DT = "SELECT_AN_ARTIFACT"
            graphics.drawString(
                this._DT,
                round(this._GenINFO[89][0]
                  + 163 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), round(29
                  + this._GenINFO[89][1])
            )
            graphics.setFont(getFont(109))
            this._DT2 = "You_can_even_select_an_artifact_that"
            graphics.drawString(
                this._DT2,
                round(this._GenINFO[89][0]
                  + 146 - graphics.font.getTextWidth(this._DT2)
                  / Engine.SCALE / 2), round(76
                  + this._GenINFO[89][1])
            )
            this._DT2 = "you_haven't_found_yet!"
            graphics.drawString(
                this._DT2,
                round(this._GenINFO[89][0]
                  + 146 - graphics.font.getTextWidth(this._DT2)
                  / Engine.SCALE / 2), round(93
                  + this._GenINFO[89][1])
            )
        else:
            this._DL4 = CustomLists.ArtifactInfo[floor(this._GenINFO[90])]
            this._DT = str(this._DL4[0])
            graphics.setFont(getFont(472))
            graphics.drawString(
                this._DT,
                round(this._GenINFO[89][0]
                  + 163 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), round(29
                  + this._GenINFO[89][1])
            )
            graphics.setFont(getFont(324))
            if Sailing_entry < 1.5:
                graphics.alpha = 0.3
                graphics.drawString("ANCIENT_FORM_NOT_FOUND", round(this._GenINFO[89][0]
                  + 80), round(50 + this._GenINFO[89][1]))
            elif Sailing_entry > 5.5:
                graphics.drawString("帽", round(this._GenINFO[89][0]
                  + 74), round(44 + this._GenINFO[89][1]))
            elif ResearchStuff("TranscendentArtifactsUnlocked", 0, 0) == 1
                and Sailing_entry > 4.5:
                graphics.alpha = 0.3
                graphics.drawString("常", round(this._GenINFO[89][0]
                  + 80), round(50 + this._GenINFO[89][1]))
            elif Sailing_entry > 4.5:
                graphics.drawString("紫", round(this._GenINFO[89][0]
                  + 77), round(44 + this._GenINFO[89][1]))
            elif Spelunk("OmnipotentArtifactsUnlocked", 0, 0) == 1
                and Sailing_entry > 3.5:
                graphics.alpha = 0.3
                graphics.drawString("糟", round(this._GenINFO[89][0]
                  + 80), round(50 + this._GenINFO[89][1]))
            elif Sailing_entry > 3.5:
                graphics.drawString("€", round(this._GenINFO[89][0]
                  + 78), round(44 + this._GenINFO[89][1]))
            elif Ninja("EmporiumBonus", 35, 0) == 1 and Sailing_entry > 2.5:
                graphics.alpha = 0.3
                graphics.drawString("¥", round(this._GenINFO[89][0]
                  + 83), round(50 + this._GenINFO[89][1]))
            elif Sailing_entry > 2.5:
                graphics.drawString("`", round(this._GenINFO[89][0]
                  + 78), round(44 + this._GenINFO[89][1]))
            elif save.Rift[0] > 29:
                graphics.alpha = 0.3
                graphics.drawString("/", round(this._GenINFO[89][0]
                  + 83), round(50 + this._GenINFO[89][1]))
            else:
                graphics.drawString("^", round(this._GenINFO[89][0]
                  + 78), round(44 + this._GenINFO[89][1]))
                graphics.drawString("ANCIENT_FORM_FOUND", round(this._GenINFO[89][0]
                  + 104), round(50 + this._GenINFO[89][1]))
            graphics.alpha = 1
            graphics.setFont(getFont(109))
            this._DT = StringTools.replace(str(this._DL4[4]), "{", str(this._DL4[3]))
            this._DT = StringTools.replace(
                this._DT, "}",
                str(NotateNumber(Sailing("ArtifactBonus", this._GenINFO[90], 0), "Big"))
            )
            if this._GenINFO[90] == 33:
                this._DT = StringTools.replace(this._DT, "$", str("Gives_+1_Gallery_Slots_for_Trophies_in_World_7! Gives_+1_Gallery_Slots_for_Trophies_in_World_7! Gives_+2_Gallery_Slots_for_Trophies! Gives_+2_Gallery_Slots_and_makes_1_of_them_Featured_grade! Gives_+2_Gallery_Slots_and_makes_both_of_them_Featured_grade! Gives_+2_Gallery_Slots_and_makes_1_of_them_Featured_grade_and_1_of_them_Masterpiece! Gives_+2_Gallery_Slots_and_makes_1_of_them_Featured_grade_and_1_of_them_World_Class!".split(" ")[round(save.Sailing[3][33])]))
            this._DL1 = []
            this._DL1.push(253)
            this._DL1.push(17)
            this._DL1.push("")
            this._fonto = getFont(109)
            this._DL1.push(this._fonto)
            this._DL2 = linesofText(this._DT, this._DL1)
            if Sailing_entry < 1:
                graphics.alpha = 0.3
            for r in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[r]),
                    round(this._GenINFO[89][0]
                      + 146 - graphics.font.getTextWidth(str(this._DL2[r]))
                      / Engine.SCALE / 2), round(this._GenINFO[89][1]
                      + 76 + 17 * r)
                )
            if save.Rift[0] > 29 and Sailing_entry > 1.5:
                if ResearchStuff("TranscendentArtifactsUnlocked", 0, 0) == 1
                    and Sailing_entry > 4.5:
                    graphics.setFont(getFont(324))
                    graphics.drawString("席", round(this._GenINFO[89][0]
                      + 15), round(this._GenINFO[89][1]
                      + 134))
                    this._DT = str(this._DL4[13])
                    this._DL1 = []
                    this._DL1.push(243)
                    this._DL1.push(17)
                    this._DL1.push("")
                    this._fonto = getFont(109)
                    this._DL1.push(this._fonto)
                    this._DL2 = linesofText(this._DT, this._DL1)
                    if Sailing_entry < 5.5:
                        graphics.alpha = 0.3
                elif Spelunk("OmnipotentArtifactsUnlocked", 0, 0) == 1
                    and Sailing_entry > 3.5:
                    graphics.setFont(getFont(324))
                    graphics.drawString("糖", round(this._GenINFO[89][0]
                      + 15), round(this._GenINFO[89][1]
                      + 134))
                    this._DT = str(this._DL4[11])
                    this._DL1 = []
                    this._DL1.push(243)
                    this._DL1.push(17)
                    this._DL1.push("")
                    this._fonto = getFont(109)
                    this._DL1.push(this._fonto)
                    this._DL2 = linesofText(this._DT, this._DL1)
                    if Sailing_entry < 4.5:
                        graphics.alpha = 0.3
                elif Ninja("EmporiumBonus", 35, 0) == 1 and Sailing_entry > 2.5:
                    graphics.setFont(getFont(324))
                    graphics.drawString("£", round(this._GenINFO[89][0]
                      + 15), round(this._GenINFO[89][1]
                      + 134))
                    this._DT = str(this._DL4[9])
                    this._DL1 = []
                    this._DL1.push(243)
                    this._DL1.push(17)
                    this._DL1.push("")
                    this._fonto = getFont(109)
                    this._DL1.push(this._fonto)
                    this._DL2 = linesofText(this._DT, this._DL1)
                    if Sailing_entry < 3.5:
                        graphics.alpha = 0.3
                else:
                    graphics.setFont(getFont(324))
                    graphics.drawString("|", round(this._GenINFO[89][0]
                      + 15), round(this._GenINFO[89][1]
                      + 134))
                    this._DT = str(this._DL4[7])
                    this._DL1 = []
                    this._DL1.push(243)
                    this._DL1.push(17)
                    this._DL1.push("")
                    this._fonto = getFont(109)
                    this._DL1.push(this._fonto)
                    this._DL2 = linesofText(this._DT, this._DL1)
                    if Sailing_entry < 2.5:
                        graphics.alpha = 0.3
                graphics.setFont(getFont(109))
            else:
                this._DT = str(this._DL4[5])
                this._DL1 = []
                this._DL1.push(243)
                this._DL1.push(17)
                this._DL1.push("")
                this._fonto = getFont(109)
                this._DL1.push(this._fonto)
                this._DL2 = linesofText(this._DT, this._DL1)
                if Sailing_entry < 1.5:
                    graphics.alpha = 0.3
            for r in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[r]),
                    round(this._GenINFO[89][0]
                      + 146 - graphics.font.getTextWidth(str(this._DL2[r]))
                      / Engine.SCALE / 2), round(this._GenINFO[89][1]
                      + 148 + (18 * r + 7 * (2 - len(this._DL2))))
                )
            graphics.alpha = 1
    if save.MenuType2 == 45:
        for r in range(len(this._GenINFO[39])):
            this._DL1 = this._GenINFO[39][r]
            if this._GenINFO[36] == -1 or this._DL1[4] == 7:
                if this._DL1[4] == 0:
                    graphics.setFont(getFont(472))
                    this._DT = str(NotateNumber(this._DL1[0], "Bits"))
                    this._DT2 = StringTools.replace(this._DT, ".", "")
                    if len(this._DT2) >= 3
                        and "7" == this._DT2.charAt(0)
                        and "7" == this._DT2.charAt(1)
                        and "7" == this._DT2.charAt(2):
                        Reg_ach_add_status(296, 10)
                    graphics.alpha = max(0, 100 - 3.3 * max(this._DL1[1] - 80, 0)) / 100
                    graphics.drawString(
                        this._DT,
                        round(this._DL1[2] - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2), round(this._DL1[3]
                          - pow(2 * this._DL1[1], 0.6))
                    )
                    graphics.alpha = 1
                elif this._DL1[4] == 1:
                    graphics.setFont(getFont(585))
                    graphics.drawString(
                        ":",
                        round(this._DL1[2] - pow(2 * this._DL1[1], 0.6)
                          * Math.sin(0.01745329251994278 * this._DL1[0])),
                        round(this._DL1[3] - pow(2 * this._DL1[1], 0.6)
                          * Math.cos(0.01745329251994278 * this._DL1[0]))
                    )
                elif this._DL1[4] == 2:
                    if this._DL1[1] == 0:
                        setFilterForImage(
                            this._DL1[6],
                            createHueFilter(131)
                        )
                        this._DN1 = randomInt(300, 400)
                        AdjustImgInst("width", this._DL1[6], this._DN1)
                        AdjustImgInst("height", this._DL1[6], this._DN1)
                        fadeImageTo(this._DL1[6], 0, 1, Easing.expoIn)
                    setXForImage(this._DL1[6], this._DL1[2]
                      + this._DL1[0] * (this._DL1[1] / 15))
                    setYForImage(
                        this._DL1[6], this._DL1[3] + -40
                        * Math.sin(0.01745329251994278 * (25 + 1.9 * this._DL1[1]))
                    )
                elif this._DL1[4] == 3:
                    graphics.alpha = max(0, 5
                      * round((100 - 2.6 * max(this._DL1[1] - 30, 0)) / 5))
                      / 100
                    l = 206
                    g = 226
                    graphics.strokeColor = 220 << 16 | g << 8 | l
                    graphics.strokeSize = 3
                    graphics.drawCircle(this._DL1[2], this._DL1[3], 230)
                    graphics.alpha = 1
                elif this._DL1[4] == 4:
                    this._DL1[1] += -0.62
                    graphics.alpha = max(0, 100 - 5.5 * max(this._DL1[1] - 100, 0))
                      / 100
                    graphics.setFont(getFont(585))
                    this._DN7 = 24 * min(50, this._DL1[1])
                    graphics.drawString(
                        "'",
                        round(this._DL1[2] + pow(this._DN7, 0.6)
                          * Math.sin(0.01745329251994278 * this._DL1[0])),
                        round(this._DL1[3] + pow(this._DN7, 0.6)
                          * Math.cos(0.01745329251994278 * this._DL1[0]))
                    )
                    graphics.setFont(getFont(472))
                    this._DN1 = pow(min(65, this._DL1[1]) / 65, 0.08) * this._DL1[5]
                    this._DT = if this._DN1 < 100 then str(round(10 * this._DN1)
                      / 10) else str(CommaNotation(this._DN1))
                    graphics.drawString(
                        this._DT,
                        round(
                            this._DL1[2]
                            + 8.5 - graphics.font.getTextWidth(this._DT)
                              / Engine.SCALE / 2
                            + pow(this._DN7, 0.6)
                              * Math.sin(0.01745329251994278 * this._DL1[0])
                        ),
                        round(this._DL1[3] - 14
                          + pow(this._DN7, 0.6) * Math.cos(0.01745329251994278
                          * this._DL1[0]))
                    )
                    graphics.alpha = 1
                elif this._DL1[4] == 5:
                    graphics.alpha = max(0, 100 - 3 * max(this._DL1[1] - 80, 0)) / 100
                    graphics.setFont(getFont(585))
                    this._DN7 = min(50, this._DL1[1]) * this._DL1[5]
                    graphics.drawString("]", round(this._DL1[2]
                      + pow(this._DN7, 0.6) * Math.sin(0.01745329251994278
                      * this._DL1[0])), round(this._DL1[3]
                      + pow(this._DN7, 0.6) * Math.cos(0.01745329251994278
                      * this._DL1[0])))
                    graphics.alpha = 1
                elif this._DL1[4] == 6:
                    this._DL1[1] += -0.5
                    graphics.alpha = max(0, 100 - 3 * max(this._DL1[1] - 80, 0)) / 100
                    if this._DL1[0] < 3600:
                        graphics.setFont(getFont(322))
                        this._DT = "+" + floor(this._DL1[0] / 60) + "@MIN_PROGRESS"
                    elif this._DL1[0] < 86400:
                        graphics.setFont(getFont(323))
                        this._DT = "+" + floor(this._DL1[0] / 3600) + "@HR_PROGRESS"
                    else:
                        graphics.setFont(getFont(324))
                        this._DT = "+" + floor(this._DL1[0] / 8640)
                          / 10 + "@DAYS_PROGRESS"
                    graphics.drawString(this._DT, round(this._DL1[2]), round(this._DL1[3]
                      + 2 * pow(3 * this._DL1[1], 0.5)))
                    graphics.alpha = 1
                elif this._DL1[4] == 7:
                    graphics.setFont(getFont(585))
                    graphics.alpha = max(0, 100 - 3 * max(this._DL1[1] - 80, 0)) / 100
                    graphics.drawString(str(min(3, max(1, round(this._DL1[0])))), round(this._DL1[2]), round(this._DL1[3]
                      + -2 * pow(3 * this._DL1[1], 0.4)))
                    graphics.alpha = 1
                elif this._DL1[4] == 8:
                    if this._DL1[1] == 0:
                        GrowImgInstREAL(this._DL1[6], 400, 400, 1.9, "Bounce Out")
                        fadeImageTo(this._DL1[6], 0, 1.8, Easing.expoIn)
                    this._DL1[1] += -0.6
                    setXForImage(this._DL1[6], this._DL1[2] + 6)
                    setYForImage(this._DL1[6], this._DL1[3]
                      + (2.3 * pow(3 * this._DL1[1], 0.5) + 15))
                elif this._DL1[4] == 9:
                    if this._DL1[1] == 0:
                        this._DN1 = randomInt(1, 4)
                        AdjustImgInst("width", this._DL1[6], 20 * this._DN1)
                        AdjustImgInst("height", this._DL1[6], 20 * this._DN1)
                        GrowImgInstREAL(this._DL1[6], 10
                          * this._DN1, 10 * this._DN1, 0.5, "none")
                        fadeImageTo(this._DL1[6], 0, randomFloatBetween(0.6, 1.2), Easing.quadIn)
                    setXForImage(
                        this._DL1[6], this._DL1[2] + 1.3
                        * Math.sin(0.01745329251994278 * this._DL1[5])
                          * this._DL1[0] * pow(3 * this._DL1[1], 0.5)
                    )
                    setYForImage(
                        this._DL1[6], this._DL1[3] + 15
                        + 1.3 * Math.cos(0.01745329251994278 * this._DL1[5])
                          * this._DL1[0] * pow(3 * this._DL1[1], 0.5)
                    )
                elif this._DL1[4] == 10:
                    if this._DL1[1] == 0:
                        this._DN1 = randomInt(4, 6)
                        AdjustImgInst("width", this._DL1[6], 5 * this._DN1)
                        AdjustImgInst("height", this._DL1[6], 5 * this._DN1)
                        GrowImgInstREAL(this._DL1[6], 0
                          * this._DN1, 0 * this._DN1, 0.7, "none")
                        fadeImageTo(this._DL1[6], 0, randomFloatBetween(0.6, 1.2), Easing.quadIn)
                    setXForImage(
                        this._DL1[6], this._DL1[2] + 1.7
                        * Math.sin(0.01745329251994278 * this._DL1[5])
                          * this._DL1[0] * pow(3 * this._DL1[1], 0.5)
                    )
                    setYForImage(
                        this._DL1[6], this._DL1[3] + 15
                        + 1.7 * Math.cos(0.01745329251994278 * this._DL1[5])
                          * this._DL1[0] * pow(3 * this._DL1[1], 0.5)
                    )
                elif this._DL1[4] == 11:
                    if this._DL1[1] == 0:
                        this._DN1 = randomInt(6, 8)
                        AdjustImgInst("width", this._DL1[6], 10 * this._DN1)
                        AdjustImgInst("height", this._DL1[6], 10 * this._DN1)
                        GrowImgInstREAL(this._DL1[6], 0
                          * this._DN1, 0 * this._DN1, 2, "none")
                        fadeImageTo(this._DL1[6], 0, randomFloatBetween(0.6, 1.2), Easing.quadIn)
                    setXForImage(this._DL1[6], this._DL1[2])
                    setYForImage(this._DL1[6], this._DL1[3]
                      + -0.588 * pow(3 * this._DL1[1], 0.7))
                elif this._DL1[4] == 12:
                    graphics.alpha = max(0, 100 - 3 * max(this._DL1[1] - 80, 0)) / 100
                    graphics.setFont(getFont(585))
                    this._DN7 = min(50, this._DL1[1]) * this._DL1[5]
                    graphics.drawString(
                        "胎",
                        round(this._DL1[2] + pow(this._DN7, 0.6)
                          * Math.sin(0.01745329251994278 * this._DL1[0])),
                        round(this._DL1[3] + pow(this._DN7, 0.6)
                          * Math.cos(0.01745329251994278 * this._DL1[0]))
                    )
                    graphics.alpha = 1
                elif this._DL1[4] == 20:
                    if this._DL1[1] == 0:
                        AdjustImgInst("width", this._DL1[6], 0)
                        AdjustImgInst("height", this._DL1[6], 0)
                        GrowImgInstREAL(this._DL1[6], 100, 100, 2.2, "Bounce Out")
                        fadeImageTo(this._DL1[6], 0, 3, Easing.expoIn)
                    setXForImage(this._DL1[6], this._DL1[2])
                    setYForImage(this._DL1[6], this._DL1[3]
                      + -0.588 * pow(3 * this._DL1[1], 0.7))
                    this._DL1[1] += -0.6
        this._DN1 = 0
        for r in range(len(this._GenINFO[39])):
            this._DL1 = this._GenINFO[39][floor(r - this._DN1)]
            this._DL1[1] += 0.8
            if this._DL1[1] > 120:
                if len(this._DL1) > 6:
                    removeImage(this._DL1[6])
                if this._DL1[4] == 4 and this._DL1[5] > save.Gaming[8]:
                    save.Gaming[8] = this._DL1[5]
                    if Thingies("LegendPTS_bonus", 35, 0) < 1:
                        save.OptionsListAccount[192] = 0
                this._GenINFO[39].splice(floor(r - this._DN1), 1)
                this._DN1 += 1
        this._DL1 = []
        if not (this._GenINFO[57] != 0
            and this._GenINFO[57] != 1
            or this._GenINFO[62] != 0):
            graphics.alpha = max(0, min(100, 2 * (300 - this._GenINFO[56][1]))) / 100
            graphics.setFont(getFont(585))
            graphics.drawString("G", 265, 84)
            graphics.drawString("#", 353, 99)
            graphics.drawString("$", 311, 278)
            graphics.setFont(getFont(319))
            this._DT = "HIGHSCORE;@" + CommaNotation(save.Gaming[10])
            graphics.drawString(
                this._DT,
                round(379 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), 167
            )
            this._DT = 'MULTIPLIER;@"'
              + round(100 * GamingStatType("GamingPOINGmulti", 0, 0))
              / 100 + "{"
            graphics.drawString(
                this._DT,
                round(379 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), 186
            )
            this._DT = "CONTROLS"
            graphics.drawString(
                this._DT,
                round(379 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), 258
            )
            graphics.alpha = 1
```

**Uses:** `AdjustImgInst`, `CommaNotation`, `GamingStatType`, `GrowImgInstREAL`, `Ninja`, `NotateNumber`, `Reg_ach_add_status`, `ResearchStuff`, `RunCodeOfType`, `Sailing`, `Spelunk`, `Thingies`, `charAt`, `clone`, `drawCircle`, `drawString`, `getTextWidth`, `get_x`, `linesofText`, `push`, `setFont`, `splice`, `split`, `toUpperCase`  
**Reads:** `CustomLists`, `Gaming`, `GamingSprout`, `Lv0`, `MenuType2`, `Number2Letter`, `OptionsListAccount`, `OriginPixelActor`, `Rift`, `Sailing`, `Spelunk`  

### _event_4

**Tables:** `GodsInfo[*]`, `GodsInfo[*][10]`, `GodsInfo[*][11]`, `GodsInfo[*][13]`, `GodsInfo[*][4]`, `GodsInfo[*][5]`, `GodsInfo[*][8]`, `GodsInfo[*][9]`

```python
GodsInfo_entry2 = CustomLists.GodsInfo[floor(this._GenINFO[82])][11]
GodsInfo_entry = CustomLists.GodsInfo[floor(this._GenINFO[82])][10]
if this.wrapper.enabled:
    if IsXYmouseWithinBounds(576, 652, 0, 50) == 1 and this._GenINFO[120] == 1:
        save.OptionsListAccount[136] = FirebaseStorage.getServerVarLoadString("1LavaChat")
        this._GenINFO[120] = 0
        if this._UIinventory13On[75] == 1:
            removeImage(this._UIinventory13[75])
            this._UIinventory13On[75] = 0
    this._DN7 = 0
    if save.MenuType2 == 47:
        if this._GenINFO[93] == 0:
            if IsXYmouseWithinBounds(107, 806, 118, 445) == 1:
                if getMouseX() < 811:
                    this._DN1 = round(
                        floor((getMouseX() - (this._GenINFO[94] + 26)) / 48) + 15
                        * (floor(this._GenINFO[92])
                          + floor((getMouseY() - (this._GenINFO[95] + 109)
                          + 50 * (this._GenINFO[92] - floor(this._GenINFO[92])))
                          / 50))
                    )
                    this._GenINFO[99] = if this._GenINFO[99] == this._DN1 or this._DN1 >= len(this._GenINFO[96]) then -1 else this._DN1
            elif IsXYmouseWithinBounds(0, 83, 100, 170) == 1:
                if save.OptionsListAccount[600] == 0:
                    save.OptionsListAccount[600] = 1
                else:
                    save.OptionsListAccount[600] = 0
            elif this._GenINFO[184] == 0:
                save.MenuType2 = 0
                this._TRIGGEREDtext = "l"
                this._customEvent_Divinity()
        this._GenINFO[93] = 0
    elif save.MenuType2 == 48:
        save.BlockMovement = 1
        if this._GenINFO[109] == 0:
            if IsXYmouseWithinBounds(this._GenINFO[103], this._GenINFO[103] + 172, this._GenINFO[104], this._GenINFO[104] + 120) == 1:
                if IsXYmouseWithinBounds(this._GenINFO[103] + 8, this._GenINFO[103] + 41, this._GenINFO[104] + 79, this._GenINFO[104] + 113) == 1:
                    save.MenuType2 = 0
                    this._TRIGGEREDtext = "g"
                    this._customEvent_Sailing()
                    this._TRIGGEREDtext = "p"
                    this._customEvent_Divinity()
                elif IsXYmouseWithinBounds(this._GenINFO[103] + 127, this._GenINFO[103] + 164, this._GenINFO[104] + 79, this._GenINFO[104] + 113) == 1
                    and save.Sailing[1][floor(this._GenINFO[105])] >= this._GenINFO[106]:
                    save.Sailing[1][0] += this._GenINFO[107]
                    this._DN7 = floor(this._GenINFO[107]
                      / max(1, pow(10, floor(getLOG(this._GenINFO[107]))))
                      * 100)
                    if this._DN7 >= 774 and this._DN7 <= 779:
                        Reg_ach_add_status(300, 10)
                    save.Sailing[1][floor(this._GenINFO[105])] -= this._GenINFO[106]
                    while 0 < 4:
                        save.DummyPixelType = 0
                        n = Engine.engine
                        save.DummyNumber = randomInt(-110, -70)
                        save.DummyNumber2 = 0
                        save.DummyText = "RandomsizeBigParabola"
                        save.DummyText2 = "ParticleY"
                        save.DummyText3 = "slow"
                        createRecycledActor(
                            getActorType(119), getMouseX()
                            + getScreenX(), getMouseY()
                            + getScreenY(), 0
                        )
                        save.DummyText3 = "none"
            else:
                save.MenuType2 = 0
                this._TRIGGEREDtext = "g"
                this._customEvent_Sailing()
                this._TRIGGEREDtext = "p"
                this._customEvent_Divinity()
    this._GenINFO[109] = 0
    if save.OptionsList[18] == 0:
        if save.MenuType2 == 46:
            if this._GenINFO[79] == 0:
                if this._GenINFO[76] == 4:
                    if IsXYmouseWithinBounds(82, 866, 24, 462) != 1
                        or IsXYmouseWithinBounds(802, 881, 14, 70) == 1:
                        save.MenuType2 = 0
                        this._TRIGGEREDtext = "j"
                        this._customEvent_Divinity()
                        this._GenINFO[76] = 0
                    elif IsXYmouseWithinBounds(100, 757, 40, 408) == 1:
                        this._DN1 = min(
                            11,
                            max(
                                0,
                                round(
                                    floor((getMouseX() - 95) / 225) + 3
                                    * floor((getMouseY() - 35) / 97)
                                )
                            )
                        )
                        if this._DN1 < len(save.GetPlayersUsernames)
                            and save.Divinity[floor(12 + this._DN1)] != -1:
                            this._GenINFO[83][floor(this._DN1)] = if this._GenINFO[83][floor(this._DN1)] == 1 then 0 else 1
                    elif IsXYmouseWithinBounds(752, 860, 412, 457) == 1
                        and 1 in this._GenINFO[83]
                        and save.Divinity[38] > 0:
                        for n in range(12): # walks save.Divinity[12..23 = The god each character is linked to]
                            if this._GenINFO[83][n] == 1:
                                save.Divinity[12 + n] = -1
                            this._GenINFO[83][n] = 0
                        this._TRIGGEREDtext = "jk"
                        this._customEvent_Divinity()
                        save.Divinity[38] = max(0, round(save.Divinity[38] - 1))
                        this._GenINFO[87] = 0
                        this._GenINFO[207] = 0
                        for n in range(12): # walks save.Divinity[12..23 = The god each character is linked to]
                            if save.Divinity[12 + n] >= 0:
                                if CustomLists.GodsInfo[floor(save.Divinity[12 + n])][13] == 6:
                                    this._GenINFO[87] = 1
                                if CustomLists.GodsInfo[floor(save.Divinity[12 + n])][13] == 8:
                                    this._GenINFO[207] = 1
                elif this._GenINFO[76] != 3
                    and IsXYmouseWithinBounds(this._GenINFO[74], this._GenINFO[74] + 80, this._GenINFO[75] + 99, this._GenINFO[75] + 138) == 1:
                    this._GenINFO[76] = 1
                    this._TRIGGEREDtext = "aecf"
                    this._customEvent_Divinity()
                elif this._GenINFO[76] != 3
                    and IsXYmouseWithinBounds(this._GenINFO[74] + 80, this._GenINFO[74] + 189, this._GenINFO[75] + 99, this._GenINFO[75] + 138) == 1:
                    this._GenINFO[76] = 0
                    this._TRIGGEREDtext = "aebf"
                    this._customEvent_Divinity()
                elif this._GenINFO[76] != 3
                    and IsXYmouseWithinBounds(this._GenINFO[74] + 189, this._GenINFO[74] + 268, this._GenINFO[75] + 99, this._GenINFO[75] + 138) == 1:
                    this._GenINFO[76] = 2
                    this._TRIGGEREDtext = "aedf"
                    this._customEvent_Divinity()
                else:
                    this._DN7 = 0
                    if this._GenINFO[76] == 0:
                        for index in range(2):
                            if IsXYmouseWithinBounds(this._GenINFO[74] + (89 * index - 3), this._GenINFO[74] + (87 + 89 * index), this._GenINFO[75] + 12, this._GenINFO[75] + 95) == 1:
                                this._DN7 = 1
                                if save.Divinity[24] >= Divinity("OfferingCost", index, 0):
                                    if randomFloat() >= min(0.35, cache.DNSM.AlchBubbles.Y4 / 100):
                                        save.Divinity[24] -= Divinity("OfferingCost", index, 0)
                                    if randomFloat() < Divinity("OfferingOdds", index, 0):
                                        this._GenINFO[79] = 1
                                        this._TRIGGEREDtext = "a"
                                        this._customEvent_Divinity()
                                        for index2 in range(40):
                                            runLater(70 * index2, this.actor):
                                                if save.MenuType2 == 46:
                                                    this._DL1 = []
                                                    this._DL1.push(randomInt(0, 360))
                                                    this._DL1.push(0)
                                                    this._DL1.push(564
                                                      + 60 * Math.cos(0.01745329251994278
                                                      * this._DL1[0]))
                                                    this._DL1.push(61
                                                      + 60 * Math.sin(0.01745329251994278
                                                      * this._DL1[0]))
                                                    this._DL1.push(1)
                                                    this._DL1.push(randomInt(3, 18))
                                                    this._DL1.push(addImgInst("PongBall.png"))
                                                    attachImageToActor(this._DL1[6], this.actor, floor(this._DL1[2]), floor(this._DL1[3]), 1)
                                                    this._GenINFO[80].push(this._DL1)
                                        runLater(3500, this.actor):
                                            save.Divinity[38] = 2
                                            save.Divinity[25] += 1
                                            this._GenINFO[79] = 0
                                            if save.Divinity[25] < 10.5:
                                                this._GenINFO[76] = 0
                                                save.MenuType2 = 0
                                                this._TRIGGEREDtext = "ag"
                                                this._customEvent_Divinity()
                                                shoutToScene("_customEvent_Volcanos")
                                    else:
                                        save.PopupType = 11
                                        save.DummyNumber = 0
                                        save.DummyText2 = "SF2"
                                        save.DummyNumber4 = 1
                                        createRecycledActor(
                                            getActorType(40), 590, 43, 0
                                        )
                                        getLastCreatedActor().moveBy(
                                            0, -30, 1.2, Easing.quadOut
                                        )
                                    if Divinity("OfferingOdds", index, 0) > 0.9
                                        or randomFloat() < 0.3:
                                        SaveGamee()
                                    save.Divinity[26] = 0
                                    if randomFloat() < 0.24:
                                        save.Divinity[26] = 1
                                    if randomFloat() < 0.06:
                                        save.Divinity[26] = 2
                                    save.Divinity[27] = 3
                                    if randomFloat() < 0.17:
                                        save.Divinity[27] = 4
                                    if randomFloat() < 0.035:
                                        save.Divinity[27] = 5
                                    if this._GenINFO[79] == 0:
                                        this._TRIGGEREDtext = "aebf"
                                        this._customEvent_Divinity()
                                break
                    elif this._GenINFO[76] == 1:
                        for index3 in range(8):
                            this._DN1 = this._GenINFO[74]
                              + -81 + 66 * (index3 - 4 * floor(index3 / 4))
                            this._DN2 = this._GenINFO[75] + 17 + 42 * floor(index3 / 4)
                            if IsXYmouseWithinBounds(this._DN1 - 4, this._DN1 - 4 + 66, this._DN2 - 2, this._DN2 - 2 + 42) == 1:
                                if save.Lv0[14] >= Divinity("StyleLvReq", index3, 0):
                                    save.Divinity[save.GetPlayersUsernames.indexOf(save.UserInfo[0])] = index3
                                this._DN7 = 1
                                break
                    if this._GenINFO[82] >= 0
                        and this._GenINFO[76] == 3
                        and IsXYmouseWithinBounds(GodsInfo_entry, GodsInfo_entry + 260, GodsInfo_entry2, GodsInfo_entry2 + 392) == 1:
                        this._DN7 = 2
                        if IsXYmouseWithinBounds(GodsInfo_entry + 77, GodsInfo_entry + 185, GodsInfo_entry2 + 192, GodsInfo_entry2 + 240) == 1:
                            if save.Divinity[12 + save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == -1:
                                if not (CustomLists.GodsInfo[floor(this._GenINFO[82])][13] == 6
                                    and this._GenINFO[87] == 1
                                    or CustomLists.GodsInfo[floor(this._GenINFO[82])][13] == 8
                                    and this._GenINFO[207] == 1):
                                    save.Divinity[12 + save.GetPlayersUsernames.indexOf(save.UserInfo[0])] = this._GenINFO[82]
                                    for n in range(15):
                                        runLater(20, this.actor):
                                            this._DL1 = []
                                            this._DL1.push(randomInt(0, 360))
                                            this._DL1.push(0)
                                            this._DL1.push(getMouseX())
                                            if this._DL1[0] > 180:
                                                this._DL1.push(getMouseY() + -15)
                                            else:
                                                this._DL1.push(getMouseY() + 15)
                                            this._DL1.push(2)
                                            this._DL1.push(randomInt(3, 18))
                                            this._DL1.push(addImgInst("PongBall.png"))
                                            attachImageToActor(this._DL1[6], this.actor, floor(this._DL1[2]), floor(this._DL1[3]), 1)
                                            this._GenINFO[80].push(this._DL1)
                                    this._GenINFO[87] = 0
                                    this._GenINFO[207] = 0
                                    for n in range(12): # walks save.Divinity[12..23 = The god each character is linked to]
                                        if save.Divinity[12 + n] >= 0:
                                            if CustomLists.GodsInfo[floor(save.Divinity[12 + n])][13] == 6:
                                                this._GenINFO[87] = 1
                                            if CustomLists.GodsInfo[floor(save.Divinity[12 + n])][13] == 8:
                                                this._GenINFO[207] = 1
                            else:
                                this._GenINFO[76] = 4
                                this._TRIGGEREDtext = "hk"
                                this._customEvent_Divinity()
                        elif IsXYmouseWithinBounds(GodsInfo_entry + 185, GodsInfo_entry + 242, GodsInfo_entry2 + 348, GodsInfo_entry2 + 392) == 1:
                            this._DL3 = CustomLists.GodsInfo[floor(this._GenINFO[82])]
                            this._DN1 = this._DL3[4]
                              * pow(this._DL3[5], save.Divinity[floor(28
                              + this._GenINFO[82])])
                            if save.Divinity[floor(28 + this._GenINFO[82])] < Divinity("BlessingMaxLV", 0, 0):
                                if this._GenINFO[82] in (0, 8, 4, 2):
                                    this._DN2 = save.Gaming[0]
                                    if this._DN2 >= this._DN1:
                                        save.Gaming[0] = this._DN2 - this._DN1
                                        save.Divinity[floor(28
                                          + this._GenINFO[82])] += 1
                                elif this._GenINFO[82] == 1:
                                    this._DN2 = save.Sailing[1][0]
                                    if this._DN2 >= this._DN1:
                                        save.Sailing[1][0] = this._DN2 - this._DN1
                                        save.Divinity[floor(28
                                          + this._GenINFO[82])] += 1
                                elif this._GenINFO[82] == 3 or this._GenINFO[82] == 6:
                                    this._DN2 = save.Money
                                    if this._DN2 >= this._DN1:
                                        save.Money = this._DN2 - this._DN1
                                        save.Divinity[floor(28
                                          + this._GenINFO[82])] += 1
                                else:
                                    this._DN2 = save.Divinity[39]
                                    if this._DN2 >= this._DN1:
                                        save.Divinity[39] = this._DN2 - this._DN1
                                        save.Divinity[floor(28
                                          + this._GenINFO[82])] += 1
                    if this._DN7 == 0:
                        this._DN6 = 999
                        this._DN5 = -1
                        for index4 in range(10):
                            this._DN4 = DistanceEqn(
                                getMouseX(), getMouseY(), CustomLists.GodsInfo[index4][8]
                                + 105, CustomLists.GodsInfo[index4][9] + 96
                            )
                            if this._DN4 < 88
                                and save.Divinity[25] > index4
                                and this._DN4 < this._DN6:
                                this._DN7 = 1
                                this._DN5 = index4
                                this._DN6 = this._DN4
                                this._GenINFO[76] = 3
                                this._TRIGGEREDtext = "ahi"
                                this._customEvent_Divinity()
                        if this._GenINFO[82] == this._DN5:
                            this._GenINFO[82] = -1
                            this._TRIGGEREDtext = "h"
                            this._customEvent_Divinity()
                        else:
                            this._GenINFO[82] = this._DN5
                        if this._DN7 == 0:
                            this._TRIGGEREDtext = "ahj"
                            this._customEvent_Divinity()
                            this._GenINFO[76] = 0
                            save.MenuType2 = 0
                            ClickNode(4)
        elif "9" == save.Player[0].getAnimation()
            and this._DN7 == 0
            and (save.MenuType == 0 or save.MenuType == 6 and save.AttackSelected == -1)
            and save.MenuType2 == 0:
            this._DN6 = 999
            this._DN5 = -1
            for index5 in range(10):
                this._DN4 = DistanceEqn(
                    getMouseX(), getMouseY(), CustomLists.GodsInfo[index5][8]
                    + 105, CustomLists.GodsInfo[index5][9] + 96
                )
                if this._DN4 < 88
                    and save.Divinity[25] > index5
                    and this._DN4 < this._DN6:
                    save.MenuType2 = 46
                    this._DN5 = index5
                    this._DN6 = this._DN4
                    this._GenINFO[76] = 3
            if this._GenINFO[82] == this._DN5:
                this._GenINFO[82] = -1
                this._TRIGGEREDtext = "h"
            else:
                this._GenINFO[82] = this._DN5
                this._TRIGGEREDtext = "hi"
            this._customEvent_Divinity()
```

**Uses:** `ClickNode`, `DistanceEqn`, `Divinity`, `IsXYmouseWithinBounds`, `Reg_ach_add_status`, `SaveGamee`, `_customEvent_Divinity`, `_customEvent_Sailing`, `addImgInst`, `getAnimation`, `getLOG`, `indexOf`, `moveBy`, `push`  
**Reads:** `AttackSelected`, `BlockMovement`, `CustomLists`, `DNSM`, `Divinity`, `DummyNumber`, `DummyNumber2`, `DummyNumber4`, `DummyPixelType`, `DummyText`, `DummyText2`, `DummyText3`, `Gaming`, `GetPlayersUsernames`, `Lv0`, `MenuType`, `MenuType2`, `Money`, `OptionsList`, `OptionsListAccount`, `Player`, `PopupType`, `Sailing`, `UserInfo`  

### _event_5

**Inputs:** `graphics`, `t`, `i`

**Tables:** `DivStyle[*][0]`, `DivStyle[*][1]`, `GodsInfo[*]`, `GodsInfo[*][0]`, `GodsInfo[*][10]`, `GodsInfo[*][11]`, `GodsInfo[*][13]`, `GodsInfo[*][1]`, `GodsInfo[*][2]`, `GodsInfo[*][4]`, `GodsInfo[*][5]`, `GodsInfo[*][6]`, `GodsInfo[*][7]`

```python
Divinity_entry2 = save.Divinity[25]
Divinity_entry = save.Divinity[floor(28 + this._GenINFO[82])]
if this.wrapper.enabled:
    if save.MenuType2 == 47:
        this._DN1 = len(save.Cards[1])
        if this._DN1 < 500:
            graphics.setFont(getFont(322))
        elif this._DN1 < 1000:
            graphics.setFont(getFont(323))
        elif this._DN1 < 1500:
            graphics.setFont(getFont(324))
        else:
            graphics.setFont(getFont(564))
        this._DT = "_Items_Found;"
        this._DT2 = CommaNotation(this._DN1)
          + "]" + CommaNotation(len(this._GenINFO[96]))
        graphics.drawString(
            this._DT,
            round(this._GenINFO[94] + 82
              - graphics.font.getTextWidth(this._DT)
              / Engine.SCALE / 2), round(this._GenINFO[95]
              + 57)
        )
        graphics.drawString(
            this._DT2,
            round(this._GenINFO[94] + 82
              - graphics.font.getTextWidth(this._DT2)
              / Engine.SCALE / 2), round(this._GenINFO[95]
              + 73)
        )
        graphics.setFont(getFont(472))
        if this._GenINFO[99] == -1:
            this._DT = "Tap_any_item_or"
            graphics.drawString(
                this._DT,
                round(this._GenINFO[94] + 663
                  - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), round(this._GenINFO[95]
                  + 55)
            )
            this._DT = "Empty_Slot_for_name"
            graphics.drawString(
                this._DT,
                round(this._GenINFO[94] + 663
                  - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), round(this._GenINFO[95]
                  + 75)
            )
        else:
            t = save.ItemDefinitionsGET
            this._DT = str(t[str(this._GenINFO[96][floor(this._GenINFO[99])])].displayName)
            this._DL1 = this._DT.split("|")
            for index in range(len(this._DL1)):
                graphics.drawString(
                    str(this._DL1[index]),
                    round(this._GenINFO[94]
                      + 663 - graphics.font.getTextWidth(str(this._DL1[index]))
                      / Engine.SCALE / 2), round(this._GenINFO[95]
                      + (10 * (2 - len(this._DL1)) + 20 * index + 55))
                )
        graphics.setFont(getFont(109))
        for n in range(6):
            if this._GenINFO[101][n] > 0:
                this._DT = StringTools.replace(str(this._GenINFO[102][n]), "{", str(round(this._GenINFO[101][n])))
                graphics.drawString(this._DT, round(this._GenINFO[94]
                  + 169 + 142 * floor(n / 2)), round(this._GenINFO[95]
                  + (51 + 27 * (n - 2 * floor(n / 2)))))
        graphics.setFont(getFont(6))
        if not (GamingStatType("SuperBitType", 25, 0) != 1
            and GamingStatType("SuperBitType", 34, 0) != 1):
            graphics.drawString("에", 79, 14)
            if GamingStatType("SuperBitType", 25, 0) == 1:
                graphics.setFont(getFont(6))
                graphics.drawString("엊", 92, 22)
                graphics.setFont(getFont(109))
                graphics.drawString(StringTools.replace(str(this._GenINFO[102][6]), "{", str(round(this._GenINFO[101][6]))), 118, 28)
            if GamingStatType("SuperBitType", 34, 0) == 1:
                graphics.setFont(getFont(6))
                graphics.drawString("까", 226, 22)
                graphics.setFont(getFont(109))
                graphics.drawString(StringTools.replace(str(this._GenINFO[102][7]), "{", str(round(this._GenINFO[101][7]))), 249, 28)
        graphics.setFont(getFont(734))
        graphics.drawString("秀", 1, 76)
        graphics.setFont(getFont(151))
        if save.OptionsListAccount[600] == 1:
            graphics.drawString("秀", 7, 138)
        else:
            graphics.drawString("离", 7, 138)
        graphics.setFont(getFont(318))
        this._DT = str(round(len(save.GreenStacks)))
        graphics.drawString(
            ">", 25
            - round(
                getFont(33).getTextWidth(this._DT) / Engine.SCALE / 2
            ), 99
        )
        graphics.setFont(getFont(33))
        graphics.drawString(
            this._DT, 52
            - round(graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 117
        )
    elif save.MenuType2 == 48:
        graphics.setFont(getFont(585))
        graphics.drawString("-", round(this._GenINFO[103]
          + 21), round(this._GenINFO[104]
          + 6))
        graphics.drawString("*", round(this._GenINFO[103]
          + 47), round(this._GenINFO[104]
          + 68))
        graphics.setFont(getFont(109))
        graphics.drawString("i_receive", round(this._GenINFO[103]
          + 6), round(this._GenINFO[104]
          + 32))
        graphics.drawString("you_receive", round(this._GenINFO[103]
          + 96), round(this._GenINFO[104]
          + 32))
        graphics.setFont(getFont(472))
        this._DT = str(NotateNumber(this._GenINFO[106], "Big"))
        graphics.drawString(
            this._DT,
            round(this._GenINFO[103] + 29
              - graphics.font.getTextWidth(this._DT)
              / Engine.SCALE / 2), round(this._GenINFO[104]
              + 66)
        )
        this._DT = str(NotateNumber(this._GenINFO[107], "Big"))
        graphics.drawString(
            this._DT,
            round(this._GenINFO[103] + 137
              - graphics.font.getTextWidth(this._DT)
              / Engine.SCALE / 2), round(this._GenINFO[104]
              + 66)
        )
        graphics.setFont(getFont(496))
        graphics.drawString("}", round(this._GenINFO[103]
          + 16), round(this._GenINFO[104]
          + 82))
        if save.Sailing[1][floor(this._GenINFO[105])] < this._GenINFO[106]:
            graphics.alpha = 0.4
        graphics.drawString("temp", round(this._GenINFO[103]
          + 132), round(this._GenINFO[104]
          + 82))
        graphics.alpha = 1
    elif save.MenuType2 == 46:
        Divinity_value = save.Divinity[
            12
            + save.GetPlayersUsernames.indexOf(save.UserInfo[0])
        ]
        if this._GenINFO[76] == 0:
            if Divinity_entry2 == 0:
                graphics.setFont(getFont(101))
                graphics.drawString("U", 3, 6)
            graphics.setFont(getFont(472))
            if Divinity("OfferingCost", 0, 0) < 100000000:
                this._DT = str(CommaNotation(Divinity("OfferingCost", 0, 0)))
            else:
                this._DT = str(NotateNumber(Divinity("OfferingCost", 0, 0), "Big"))
            graphics.drawString(
                this._DT,
                round(this._GenINFO[74] + 39
                  - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), round(this._GenINFO[75]
                  + 80)
            )
            if Divinity("OfferingCost", 1, 0) < 100000000:
                this._DT = str(CommaNotation(Divinity("OfferingCost", 1, 0)))
            else:
                this._DT = str(NotateNumber(Divinity("OfferingCost", 1, 0), "Big"))
            graphics.drawString(
                this._DT,
                round(this._GenINFO[74] + 128
                  - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), round(this._GenINFO[75]
                  + 80)
            )
            if Divinity_entry2 == 0:
                graphics.setFont(getFont(137))
            elif Divinity_entry2 == 1:
                graphics.setFont(getFont(475))
            elif Divinity_entry2 == 2:
                graphics.setFont(getFont(223))
            elif Divinity_entry2 == 3:
                graphics.setFont(getFont(315))
            elif Divinity_entry2 == 4:
                graphics.setFont(getFont(352))
            elif Divinity_entry2 == 5:
                graphics.setFont(getFont(109))
            elif Divinity_entry2 == 6:
                graphics.setFont(getFont(107))
            elif Divinity_entry2 == 7:
                graphics.setFont(getFont(137))
            elif Divinity_entry2 == 8:
                graphics.setFont(getFont(109))
            elif Divinity_entry2 == 9:
                graphics.setFont(getFont(323))
            else:
                graphics.setFont(getFont(223))
            if Divinity_entry2 < 10:
                this._DT = str(CustomLists.GodsInfo[floor(Divinity_entry2)][7])
            else:
                this._DT = "____________You_have_pleased_all_known_divinities!"
            graphics.drawString(
                this._DT,
                round(this._GenINFO[74] + 104
                  - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), round(this._GenINFO[75]
                  + -3)
            )
            if Divinity_entry2 >= 10:
                if Thingies("CoralKidUpgBonus", 2, 0) > 0:
                    graphics.setFont(getFont(109))
                    this._DT = "+" + round(10 * (Divinity_entry2 - 10)) + "%_Div_EXP"
                    graphics.drawString(
                        this._DT,
                        round(this._GenINFO[74]
                          + 224 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2), round(this._GenINFO[75]
                          + 45)
                    )
                    this._DT = StringTools.replace(
                        str(NotateNumber(pow(1
                          + Thingies("CoralKidUpgBonus", 2, 0)
                          / 100, max(0, Divinity_entry2 - 10)), "MultiplierInfo")), "#", ""
                    ) + "x_Class_EXP"
                    graphics.drawString(
                        this._DT,
                        round(this._GenINFO[74]
                          + 224 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2), round(this._GenINFO[75]
                          + 65)
                    )
                    this._DN7 = 5
                else:
                    graphics.setFont(getFont(109))
                    this._DT = "+" + round(10 * (Divinity_entry2 - 10)) + "%_Divinity"
                    graphics.drawString(
                        this._DT,
                        round(this._GenINFO[74]
                          + 224 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2), round(this._GenINFO[75]
                          + 55)
                    )
                    this._DT = "EXP_Gain"
                    graphics.drawString(
                        this._DT,
                        round(this._GenINFO[74]
                          + 224 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2), round(this._GenINFO[75]
                          + 72)
                    )
                    this._DN7 = 0
                graphics.setFont(getFont(324))
                this._DT = "GOD_RANK;" + (Divinity_entry2 - 10)
                graphics.drawString(
                    this._DT,
                    round(this._GenINFO[74]
                      + 224 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), round(this._GenINFO[75]
                      + (30 - this._DN7))
                )
        elif this._GenINFO[76] == 1:
            graphics.setFont(getFont(322))
            this._DT = "STYLE_CHOICES"
            graphics.drawString(
                this._DT,
                round(this._GenINFO[74] + 46
                  - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), round(this._GenINFO[75]
                  + -3)
            )
            for n in range(8): # walks save.Number2Letter[35..42]
                if save.Lv0[14] >= Divinity("StyleLvReq", n, 0):
                    this._DT = str(save.Number2Letter[35 + n])
                else:
                    this._DT = "Q"
                graphics.setFont(getFont(585))
                graphics.drawString(this._DT, round(this._GenINFO[74]
                  + -81 + 66 * (n - 4 * floor(n / 4))), round(this._GenINFO[75]
                  + 17 + 42 * floor(n / 4)))
                if save.Divinity[save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == n:
                    graphics.drawString("R", round(this._GenINFO[74]
                      + -83 + 66 * (n - 4 * floor(n / 4))), round(this._GenINFO[75]
                      + 15 + 42 * floor(n / 4)))
                if save.Lv0[14] < Divinity("StyleLvReq", n, 0):
                    graphics.setFont(getFont(319))
                    this._DT = "&" + Divinity("StyleLvReq", n, 0)
                    graphics.drawString(
                        this._DT,
                        round(this._GenINFO[74]
                          + (-53 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2) + 66
                          * (n - 4 * floor(n / 4))), round(this._GenINFO[75]
                          + 22 + 42 * floor(n / 4))
                    )
                    this._DT = "REQ"
                    graphics.drawString(
                        this._DT,
                        round(this._GenINFO[74]
                          + (-53 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2) + 66
                          * (n - 4 * floor(n / 4))), round(this._GenINFO[75]
                          + 39 + 42 * floor(n / 4))
                    )
            graphics.setFont(getFont(336))
            this._DT = str(CustomLists.DivStyle[floor(save.Divinity[save.GetPlayersUsernames.indexOf(save.UserInfo[0])])][0])
            graphics.drawString(
                this._DT,
                round(this._GenINFO[74] + 279
                  - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), round(this._GenINFO[75]
                  + -3)
            )
            graphics.setFont(getFont(109))
            this._DT = str(CustomLists.DivStyle[floor(save.Divinity[save.GetPlayersUsernames.indexOf(save.UserInfo[0])])][1])
            this._DL1 = []
            this._DL1.push(163)
            this._DL1.push(17)
            this._DL1.push("")
            this._fonto = getFont(109)
            this._DL1.push(this._fonto)
            this._DL2 = linesofText(this._DT, this._DL1)
            for n in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[n]),
                    round(this._GenINFO[74]
                      + 281 - graphics.font.getTextWidth(str(this._DL2[n]))
                      / Engine.SCALE / 2), round(this._GenINFO[75]
                      + 26 + (18 * n + (-3 * floor((n + 4) / 5)
                      + (3 * floor((n + 3) / 5) + -3 * floor((n + 2) / 5)))))
                )
        elif this._GenINFO[76] == 2:
            graphics.setFont(getFont(323))
            this._DT = "DIVINITY_PER_CHARACTER"
            graphics.drawString(
                this._DT,
                round(this._GenINFO[74] + -24
                  - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), round(this._GenINFO[75]
                  + -3)
            )
            for n in range(len(save.GetPlayersUsernames)):
                graphics.setFont(getFont(109))
                this._DN1 = Divinity("DivPTSPerHr", n, 0)
                if this._DN1 <= 0:
                    graphics.setFont(getFont(315))
                this._DT = if this._DN1 > 100000000000000
                    then CommaNotation(this._DN1 / 1000000000000)
                      + "T/hr" else if this._DN1 > 100000000000
                    then CommaNotation(this._DN1 / 1000000000)
                      + "B/hr" else if this._DN1 > 100000000
                    then CommaNotation(this._DN1 / 1000000)
                      + "M/hr" else if this._DN1 > 1000000
                    then CommaNotation(this._DN1 / 1000) + "K/hr"
                    else CommaNotation(this._DN1) + "/hr"
                graphics.drawString(this._DT, round(this._GenINFO[74]
                  + -127 + 87 * (n - 3 * floor(n / 3))), round(this._GenINFO[75]
                  + 18 + 23 * floor(n / 3)))
            graphics.setFont(getFont(323))
            this._DT = "MULTIPLIERS"
            graphics.drawString(
                this._DT,
                round(this._GenINFO[74] + 210
                  - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), round(this._GenINFO[75]
                  + -3)
            )
            for n in range(6): # walks save.Number2Letter[45..50]
                graphics.setFont(getFont(472))
                this._DN1 = Divinity("DivMulti", n, 0)
                if this._DN1 > 1.001:
                    this._DT = StringTools.replace(str(NotateNumber(this._DN1, "MultiplierInfo")), "#", "x")
                    graphics.drawString(this._DT, round(this._GenINFO[74]
                      + 159 + 75 * (n - 2 * floor(n / 2))), round(this._GenINFO[75]
                      + 21 + 29 * floor(n / 2)))
                    graphics.setFont(getFont(585))
                    this._DT = str(save.Number2Letter[45 + n])
                    graphics.drawString(this._DT, round(this._GenINFO[74]
                      + 127 + 74 * (n - 2 * floor(n / 2))), round(this._GenINFO[75]
                      + 13 + 29 * floor(n / 2)))
            graphics.setFont(getFont(336))
            graphics.drawString("/hr", round(this._GenINFO[74]
              + this._GenINFO[78]), round(this._GenINFO[75]
              + 48))
        elif this._GenINFO[76] == 3 and this._GenINFO[82] >= 0:
            if this._GenINFO[85] == 0:
                this._DL3 = CustomLists.GodsInfo[floor(this._GenINFO[82])]
                this._DL4 = CustomLists.GodsInfo[floor(CustomLists.GodsInfo[floor(this._GenINFO[82])][13])]
                graphics.setFont(getFont(336))
                this._DT = str(this._DL3[0])
                graphics.drawString(
                    this._DT,
                    round(this._DL3[10] + (131
                      - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2)), round(this._DL3[11]
                      + 17)
                )
                graphics.setFont(getFont(109))
                if this._GenINFO[82] == 2:
                    this._DT = this._DL4[1]
                      + ("temp@temp@_貴Minor_Link_Bonus貯_@temp"
                      + StringTools.replace(str(this._DL4[2]), "{", str(ceil(Divinity("DivMinorBonus", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), this._GenINFO[82])))))
                elif this._GenINFO[82] == 8:
                    this._DT2 = "脏"
                    if Thingies("ZenithMarketBonus", 1, 0) >= 1:
                        this._DT2 += "작"
                    if Thingies("ZenithMarketBonus", 1, 0) >= 2:
                        this._DT2 += "脸"
                    if Thingies("ZenithMarketBonus", 1, 0) >= 3:
                        this._DT2 += "脱"
                    if Thingies("ZenithMarketBonus", 1, 0) >= 4:
                        this._DT2 += "脚"
                    if Thingies("ZenithMarketBonus", 1, 0) >= 5:
                        this._DT2 += "脑"
                    this._DT = StringTools.replace(StringTools.replace(str(this._DL4[1]), "$", str(Thingies("KrukBubblesDaily", 0, 0))), "#", this._DT2)
                      + "temp@_貴Minor_Link_Bonus貯_@temp"
                      + StringTools.replace(str(this._DL4[2]), "{", str(floor(10
                      * Divinity("DivMinorBonus", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), this._GenINFO[82]))
                      / 10))
                else:
                    this._DT = this._DL4[1]
                      + ("temp@temp@_貴Minor_Link_Bonus貯_@temp"
                      + StringTools.replace(str(this._DL4[2]), "{", str(floor(10 * Divinity("DivMinorBonus", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), this._GenINFO[82]))
                      / 10)))
                this._DL1 = []
                this._DL1.push(220)
                this._DL1.push(17)
                this._DL1.push("")
                this._fonto = getFont(109)
                this._DL1.push(this._fonto)
                this._DL2 = linesofText(this._DT, this._DL1)
                for n in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[n]),
                        round(this._DL3[10] + (131
                          - graphics.font.getTextWidth(str(this._DL2[n]))
                          / Engine.SCALE / 2)), round(this._DL3[11]
                          + (67 + 16 * n))
                    )
                if Divinity_value == this._GenINFO[82]:
                    graphics.setFont(getFont(585))
                    graphics.drawString("^", round(this._DL3[10]
                      + 86), round(this._DL3[11]
                      + 198))
                graphics.setFont(getFont(319))
                this._DT = "&." + Divinity_entry
                  + "]" + round(Divinity("BlessingMaxLV", 0, 0))
                graphics.drawString(
                    this._DT,
                    round(this._DL3[10] + (131
                      - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2)), round(this._DL3[11]
                      + 301)
                )
                graphics.setFont(getFont(109))
                this._DT = StringTools.replace(str(this._DL3[6]), "{", str(round(Divinity("BlesssBonus", this._GenINFO[82], 0))))
                this._DL1 = []
                this._DL1.push(220)
                this._DL1.push(17)
                this._DL1.push("")
                this._fonto = getFont(109)
                this._DL1.push(this._fonto)
                this._DL2 = linesofText(this._DT, this._DL1)
                for n in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[n]),
                        round(this._DL3[10] + (131
                          - graphics.font.getTextWidth(str(this._DL2[n]))
                          / Engine.SCALE / 2)), round(this._DL3[11]
                          + (318 + 16 * n))
                    )
                this._DN1 = this._DL3[4] * pow(this._DL3[5], Divinity_entry)
                if Divinity_entry < Divinity("BlessingMaxLV", 0, 0):
                    if this._GenINFO[82] in (0, 8, 4, 2):
                        this._DN2 = save.Gaming[0]
                        graphics.setFont(getFont(472))
                        this._DT = NotateNumber(this._DN2, "Bits")
                          + ("/" + NotateNumber(this._DN1, "Bits"))
                        graphics.drawString(
                            this._DT,
                            round(this._DL3[10] + (113
                              - graphics.font.getTextWidth(this._DT)
                              / Engine.SCALE / 2)), round(this._DL3[11]
                              + 363)
                        )
                    elif this._GenINFO[82] == 1:
                        this._DN2 = save.Sailing[1][0]
                        graphics.setFont(getFont(472))
                        this._DT = NotateNumber(this._DN2, "Big")
                          + ("/" + NotateNumber(this._DN1, "Big") + "`")
                        graphics.drawString(
                            this._DT,
                            round(this._DL3[10] + (113
                              - graphics.font.getTextWidth(this._DT)
                              / Engine.SCALE / 2)), round(this._DL3[11]
                              + 363)
                        )
                    elif this._GenINFO[82] == 3 or this._GenINFO[82] == 6:
                        this._DN2 = save.Money
                        save.DummyList = organizeCoinTXT(this._DN1)
                        for index2 in range(len(save.DummyList[0])):
                            graphics.setFont(getFont(33))
                            graphics.drawString(
                                str(save.DummyList[0][index2]),
                                round(this._DL3[10]
                                  + 114 + (30 - 4 * floor(len(save.DummyList[0]) / 5))
                                  * (len(save.DummyList[0])
                                  / 2 - (index2 + 1))), round(this._DL3[11]
                                  + 354)
                            )
                            if this._DN2 < this._DN1:
                                graphics.setFont(getFont(74))
                            graphics.drawString(
                                str(save.DummyList[1][index2]),
                                round(this._DL3[10]
                                  + 96 + 28 + (30 - 4
                                  * floor(len(save.DummyList[0]) / 5))
                                  * (len(save.DummyList[0])
                                  / 2 - (index2 + 1))), round(this._DL3[11]
                                  + 371)
                            )
                    else:
                        this._DN2 = save.Divinity[39]
                        graphics.setFont(getFont(472))
                        this._DT = NotateNumber(this._DN2, "Big")
                          + ("/" + NotateNumber(this._DN1, "Big") + "\\")
                        graphics.drawString(
                            this._DT,
                            round(this._DL3[10] + (113
                              - graphics.font.getTextWidth(this._DT)
                              / Engine.SCALE / 2)), round(this._DL3[11]
                              + 363)
                        )
                    if this._DN1 > this._DN2:
                        graphics.setFont(getFont(585))
                        graphics.drawString("\\", round(this._DL3[10]
                          + 200), round(this._DL3[11]
                          + 354))
                else:
                    graphics.setFont(getFont(324))
                    this._DT = "MAX_LEVEL"
                    graphics.drawString(
                        this._DT,
                        round(this._DL3[10] + (113
                          - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2)), round(this._DL3[11]
                          + 363)
                    )
        elif this._GenINFO[76] == 4:
            if Divinity_value != -1:
                graphics.setFont(getFont(324))
                this._DT = "YOU_ARE_CURRENTLY_LINKED_TO_"
                  + CustomLists.GodsInfo[floor(Divinity_value)][0]
                graphics.drawString(
                    this._DT,
                    round(411 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), 30
                )
            graphics.setFont(getFont(336))
            graphics.drawString(">", 828, 30)
            if save.Divinity[38] == 0:
                graphics.setFont(getFont(74))
                graphics.drawString("You_already_used_your_unlink_for_this_week.", 206, 420)
                this._DT = "You_can_unlink_your_characters_again_in;temp"
                  + str(timeDisp2(round(save.TimeAway.ShopRestock
                  + 86400 * save.OptionsListAccount[39]))).toUpperCase()
                graphics.drawString(
                    this._DT,
                    round(411 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), 440
                )
                graphics.alpha = 0.3
            else:
                graphics.setFont(getFont(564))
                graphics.drawString("Select_all_characters_who_you_want_to_unlink.", 204, 420)
                graphics.setFont(getFont(75))
                if save.Divinity[38] == 1:
                    this._DT = "You_can_unlink_characters_1_more_time_this_week,_or_when_you_unlock_a_new_divinity."
                else:
                    this._DT = "You_can_unlink_characters_"
                      + round(save.Divinity[38])
                      + "_more_times_this_week,_or_when_you_unlock_a_new_divinity."
                graphics.drawString(this._DT, 136, 438)
                if 1 not in this._GenINFO[83]:
                    graphics.alpha = 0.6
            graphics.setFont(getFont(585))
            graphics.drawString("^", 758, 418)
            graphics.alpha = 1
            for n in range(len(save.GetPlayersUsernames)):
                graphics.setFont(getFont(109))
                if n == save.GetPlayersUsernames.indexOf(save.UserInfo[0]):
                    graphics.setFont(getFont(223))
                this._DT = str(save.GetPlayersUsernames[n])
                graphics.drawString(
                    this._DT,
                    round(225 * (n - 3 * floor(n / 3))
                      - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2 + 155), round(104
                      + 97 * floor(n / 3))
                )
            graphics.setFont(getFont(585))
            for n in range(12): # walks save.Divinity[12..23 = The god each character is linked to]
                if save.Divinity[12 + n] >= 0:
                    graphics.drawString("=", round(173
                      + 225 * (n - 3 * floor(n / 3))), round(80
                      + 97 * floor(n / 3)))
                if this._GenINFO[83][n] == 1:
                    graphics.drawString("+", round(106
                      + 225 * (n - 3 * floor(n / 3))), round(46
                      + 97 * floor(n / 3)))
```

**Uses:** `CommaNotation`, `Divinity`, `GamingStatType`, `NotateNumber`, `Thingies`, `drawString`, `getTextWidth`, `indexOf`, `linesofText`, `organizeCoinTXT`, `push`, `setFont`, `split`, `timeDisp2`, `toUpperCase`  
**Reads:** `Cards`, `CustomLists`, `Divinity`, `DummyList`, `Gaming`, `GetPlayersUsernames`, `GreenStacks`, `ItemDefinitionsGET`, `Lv0`, `MenuType2`, `Money`, `Number2Letter`, `OptionsListAccount`, `Sailing`, `TimeAway`, `UserInfo`  

### _event_6

**Inputs:** `graphics`, `t`, `i`

**Tables:** `AtomInfo[*][0]`, `AtomInfo[*][4]`, `AtomInfo[*][5]`

```python
if this.wrapper.enabled:
    if save.MenuType == 0.2:
        if this._GenINFO[121] == 1 and this._UIinventory13On[76] == 1:
            graphics.setFont(getFont(259))
            this._DT = "ALL_PERSONAL_OBOLS"
            graphics.drawString(
                this._DT,
                round(312 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 17
            )
            graphics.setFont(getFont(109))
            this._DT = if this._GenINFO[129] == 1 then "(Try_dragging_to_arrows)" else "(Drag_obols_to_move)"
            graphics.drawString(
                this._DT,
                round(535 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 19
            )
            t = 0
            while t < 6:
                i = t
                t += 1
                if i + 6 * this._GenINFO[122] < len(save.GetPlayersUsernames):
                    this._DT = str(save.GetPlayersUsernames[floor(i
                      + 6 * this._GenINFO[122])])
                    graphics.drawString(
                        this._DT,
                        round(62 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2 + 100
                          * i), 87
                    )
            graphics.setFont(getFont(106))
            this._DT = if this._GenINFO[122] == 0 then "f" else "d"
            graphics.drawString(this._DT, 14, 13)
            this._DT = if this._GenINFO[122] == 0 then "e" else "g"
            graphics.drawString(this._DT, 62, 13)
            graphics.setFont(getFont(651))
            graphics.drawString("#", 710, 2)
            graphics.setFont(getFont(109))
            if this._GenINFO[181] < 0:
                this._DT = ""
            else:
                this._DT = str(save.GetPlayersUsernames[floor(this._GenINFO[181])])
            graphics.drawString(
                this._DT,
                round(763 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 47
            )
            if this._GenINFO[182] < 0:
                this._DT = ""
            else:
                this._DT = str(save.GetPlayersUsernames[floor(this._GenINFO[182])])
            graphics.drawString(
                this._DT,
                round(763 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2 + 133), 47
            )
            if this._GenINFO[181] == -1 or this._GenINFO[182] == -1:
                graphics.setFont(getFont(109))
                this._DT = "Click_on_heads_to_select_players..."
            else:
                graphics.setFont(getFont(151))
                this._DT = "TAP_HERE_TO_CONFIRM"
            graphics.drawString(
                this._DT,
                round(829 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 28
            )
    elif save.MenuType2 == 49:
        graphics.setFont(getFont(336))
        graphics.drawString(
            str(NotateNumber(save.Divinity[39], "Big")), 675, 30
        )
        graphics.setFont(getFont(472))
        this._DT = str(NotateNumber(AtomCollider("AtomThreshold", 0, 0), "Big"))
        graphics.drawString(
            this._DT,
            round(62 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 236
        )
        graphics.setFont(getFont(585))
        graphics.drawString("&", 803, 75 + this._GenINFO[115])
        if save.OptionsListAccount[132] == 1:
            this._DT = "."
        else:
            this._DT = "~"
        graphics.drawString(this._DT, 204 + this._XOnOffAC, 29)
        for i in range(4):
            Atoms_entry = save.Atoms[floor(i + this._GenINFO[113])]
            if Atoms_entry > 0.5:
                if Atoms_entry < 5:
                    graphics.setFont(getFont(319))
                elif Atoms_entry < 10:
                    graphics.setFont(getFont(322))
                elif Atoms_entry < 20:
                    graphics.setFont(getFont(323))
                elif Atoms_entry < 30:
                    graphics.setFont(getFont(324))
                else:
                    graphics.setFont(getFont(564))
                this._DN1 = Atoms_entry
                this._DN2 = AtomCollider("AtomMaxLv", 0, 0)
                this._DT = "Lv." + round(this._DN1) + "]" + this._DN2
                graphics.drawString(
                    this._DT,
                    round(713 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), 81
                      + 93 * i
                )
            if Atoms_entry < AtomCollider("AtomMaxLv", 0, 0):
                this._DN1 = save.Divinity[39]
                this._DN2 = AtomCollider("AtomCost", i + this._GenINFO[113], 0)
                graphics.setFont(getFont(472))
                if this._DN1 < this._DN2:
                    graphics.setFont(getFont(473))
                this._DT = NotateNumber(this._DN1, "Big")
                  + ("/" + NotateNumber(this._DN2, "Big") + "\\")
                graphics.drawString(
                    this._DT,
                    round(715 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), 138
                      + 93 * i
                )
        for i in range(4):
            Atoms_entry = save.Atoms[floor(i + this._GenINFO[113])]
            this._DRI = i
            if Atoms_entry > 0.5:
                if Atoms_entry < 5:
                    graphics.setFont(getFont(319))
                elif Atoms_entry < 10:
                    graphics.setFont(getFont(322))
                elif Atoms_entry < 20:
                    graphics.setFont(getFont(323))
                elif Atoms_entry < 30:
                    graphics.setFont(getFont(324))
                else:
                    graphics.setFont(getFont(564))
                this._DT = str(CustomLists.AtomInfo[floor(i + this._GenINFO[113])][0])
                graphics.drawString(
                    this._DT,
                    round(449 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), round(82
                      + 93 * this._DRI)
                )
                graphics.setFont(getFont(109))
                this._DT = StringTools.replace(
                    str(CustomLists.AtomInfo[floor(i + this._GenINFO[113])][5]), "{",
                    str(round(CustomLists.AtomInfo[floor(i + this._GenINFO[113])][4]
                      * Atoms_entry))
                )
                this._DT = StringTools.replace(
                    this._DT, "}",
                    str(NotateNumber(AtomCollider("AtomBonuses", i
                      + this._GenINFO[113], 0), "Big"))
                )
                this._DT = StringTools.replace(
                    this._DT, ">",
                    str(NotateNumber(max(0, 100
                      * (AtomCollider("AtomBonuses", i + this._GenINFO[113], 0) - 1)), "Big"))
                )
                this._DT = StringTools.replace(this._DT, "<", str(NotateNumber(max(0, Atoms_entry), "Big")))
                if round(i + this._GenINFO[113]) == 11:
                    this._DT = StringTools.replace(this._DT, "60_days", round(60
                      + Minehead("BonusQTY", 16, 0))
                      + "_days")
                this._DL1 = []
                this._DL1.push(386)
                this._DL1.push(17)
                this._DL1.push("")
                this._fonto = getFont(109)
                this._DL1.push(this._fonto)
                this._DL2 = linesofText(this._DT, this._DL1)
                for index in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[index]),
                        round(449 - graphics.font.getTextWidth(str(this._DL2[index]))
                          / Engine.SCALE / 2), round(101
                          + 93 * this._DRI + 17 * index)
                    )
            else:
                graphics.setFont(getFont(472))
                this._DT = "You_have_not_discovered_this_atom_yet._@_Collide_enough_particles_together_to_form_this_atom_and_@_get_one_step_closer_to_understanding_the_universe."
                this._DL1 = []
                this._DL1.push(400)
                this._DL1.push(17)
                this._DL1.push("")
                this._fonto = getFont(109)
                this._DL1.push(this._fonto)
                this._DL2 = linesofText(this._DT, this._DL1)
                for index2 in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[index2]),
                        round(410 - graphics.font.getTextWidth(str(this._DL2[index2]))
                          / Engine.SCALE / 2), round(91
                          + 93 * this._DRI + 18 * index2)
                    )
```

**Uses:** `AtomCollider`, `Minehead`, `NotateNumber`, `drawString`, `getTextWidth`, `linesofText`, `push`, `setFont`  
**Reads:** `Atoms`, `CustomLists`, `Divinity`, `GetPlayersUsernames`, `MenuType`, `MenuType2`, `OptionsListAccount`  

### _event_8

**Tables:** `CompanionDB[*][0]`, `CompanionDB[*][3]`, `CompanionDB[*][5]`

```python
if this.wrapper.enabled:
    if save.CurrentMap == 41:
        if this._GenINFO[187] == 1:
            save.BlockMovement = 2
        if this._UIinventory13On[86] == 1
            and (this._GenINFO[133] == 3 or this._GenINFO[133] == 4):
            save.BlockMovement = 2
            if this._GenINFO[133] == 4:
                if IsXYmouseWithinBounds(346, 411, 339, 376) == 1:
                    if getMouseX() < 377:
                        this._GenINFO[176][0] -= 5
                        this._GenINFO[177][1] = 1
                    else:
                        this._GenINFO[176][0] += 5
                        this._GenINFO[177][1] = 2
                    this._GenINFO[176][1] = 0
                    this._GenINFO[177][0] = 1
                    this._GenINFO[177][2] = 1
                if IsXYmouseWithinBounds(816, 881, 339, 376) == 1:
                    if getMouseX() < 848:
                        this._GenINFO[176][1] -= 5
                        this._GenINFO[177][1] = 3
                    else:
                        this._GenINFO[176][1] += 5
                        this._GenINFO[177][1] = 4
                    this._GenINFO[176][0] = 0
                    this._GenINFO[177][0] = 1
                    this._GenINFO[177][2] = 1
            if IsXYmouseWithinBounds(914, 958, 66, 333) == 1:
                this._GenINFO[142] = 1
            elif IsXYmouseWithinBounds(223, 896, 79, 307) == 1
                and this._GenINFO[145] == -1
                and this._GenINFO[147] == 0
                and null != FirebaseStorage.getCompanionInfoMe()
                and this._GenINFO[144] == -1:
                this._DN1 = round(
                    floor((getMouseX() - 223) / 89)
                    + 8 * floor((getMouseY() - 67) / 84) + 8 * this._GenINFO[139]
                )
                this._DL2 = FirebaseStorage.getCompanionInfoMe()
                if this._GenINFO[173] == 1:
                    this._DL2 = this._GenINFO[179]
                this._DL1 = []
                s = len(this._DL2)
                for index in range(s):
                    this._DL1.push(str(this._DL2[index]).split(","))
                if this._DN1 < len(this._DL1):
                    this._GenINFO[145] = this._DN1
                    this._GenINFO[138][37].ActorEvents_1._MonsterType = str(CustomLists.CompanionDB[floor(this._DL1[floor(this._DN1)][0])][0])
                    s = save.MonsterDefinitionsGET
                    i = s[this._GenINFO[138][37].ActorEvents_1._MonsterType].DeathFrame
                    this._GenINFO[138][37].ActorEvents_1._DeathFrame = i
                    s = save.MonsterDefinitionsGET
                    i = s[this._GenINFO[138][37].ActorEvents_1._MonsterType].MovingFrame
                    this._GenINFO[138][37].ActorEvents_1._MovingFrame = i
                    this._GenINFO[138][37].setAnimation(str(CustomLists.CompanionDB[floor(this._DL1[floor(this._DN1)][0])][0]))
                    this._GenINFO[138][37].ActorEvents_1._LeashSize = randomInt(0, 1)
                    this._GenINFO[146] = this._DL1[floor(this._DN1)][0]
                    this._GenINFO[138][37].setX(-24
                      + (getMouseX() + CustomLists.CompanionDB[floor(this._DL1[floor(this._DN1)][0])][5]))
                    this._GenINFO[138][37].setY(-24
                      + (getMouseY() + CustomLists.CompanionDB[floor(this._DL1[floor(this._DN1)][0])][3]))
                    this._GenINFO[138][37].growTo(1, 1, 0, Easing.linear)
                    runLater(10, this.actor):
                        this._GenINFO[138][37].enableActorDrawing()
                        this._GenINFO[138][37].set_alpha(0.5)
    if save.MenuType == 0.2 and this._UIinventory13On[76] == 1:
        if IsXYmouseWithinBounds(280, 378, 32, 70) == 1
            and save.MenuType2TabSelected == 0
            and this._GenINFO[121] != 1:
            this._GenINFO[121] = 1
            attachImageToActor(
                this._UIinventory13[77],
                save.PixelHelperActor[0], 2, 2, 1
            )
            this._UIinventory13On[77] = 1
            attachImageToActor(
                this._UIinventory13[84],
                save.PixelHelperActor[0], 630, 29, 1
            )
            this._UIinventory13On[84] = 1
            for r in range(2):
                this._DRI = r
                s = 0
                while s < 6:
                    r = s
                    s += 1
                    if r + 6 * this._GenINFO[122] < len(save.GetPlayersUsernames):
                        attachImageToActor(
                            this._UIinventory13[round(58
                              + this._DRI)][floor(r
                              + 6 * this._GenINFO[122])],
                            save.PixelHelperActor[0], round(30
                              + 22 * (1 - this._DRI)
                              + 100 * r), round(25 + 36
                              * (1 - this._DRI)), 1
                        )
                        this._UIinventory13On[round(58
                          + this._DRI)][floor(r + 6
                          * this._GenINFO[122])] = 1
            this._TRIGGEREDtext = "e"
            this._customEvent_AtomCollider()
        elif IsXYmouseWithinBounds(9, 94, 10, 44) == 1 and this._GenINFO[121] == 1:
            if getMouseX() < 49:
                if this._GenINFO[122] == 1:
                    this._GenINFO[122] = 0
                    this._TRIGGEREDtext = "e"
                    this._customEvent_AtomCollider()
            elif this._GenINFO[122] == 0:
                this._GenINFO[122] = 1
                this._TRIGGEREDtext = "e"
                this._customEvent_AtomCollider()
        elif IsXYmouseWithinBounds(25, 594, 40, 85) == 1 and this._GenINFO[121] == 1:
            this._DN1 = round(floor((getMouseX() - 17) / 100) + 6 * this._GenINFO[122])
            if this._DN1 >= 0 and this._DN1 < len(save.GetPlayersUsernames):
                if this._GenINFO[181] == this._DN1:
                    this._GenINFO[181] = -1
                elif this._GenINFO[182] == this._DN1:
                    this._GenINFO[182] = -1
                elif this._GenINFO[181] == -1:
                    this._GenINFO[181] = this._DN1
                elif this._GenINFO[182] == -1:
                    this._GenINFO[182] = this._DN1
        elif IsXYmouseWithinBounds(714, 944, 7, 64) == 1
            and this._GenINFO[121] == 1
            and this._GenINFO[181] >= 0
            and this._GenINFO[182] >= 0
            and this._GenINFO[181] != this._GenINFO[182]:
            for index2 in range(21):
                save.DummyNumber3 = this._GenINFO[181]
                save.DummyNumber4 = index2
                this._DN7 = 0
                if save.GetPlayersUsernames[floor(save.DummyNumber3)] == save.UserInfo[0]:
                    if "ObolLocked" != str(save.ObolEquippedOrder[0][floor(save.PixelHelperActor[23].ActorEvents_577._GenINFO[124][floor(save.DummyNumber4)])]).substring(0, 10):
                        this._DN7 = 1
                else:
                    s = save.PlayerDATABASE
                    if "ObolLocked" != str(s[str(save.GetPlayersUsernames[floor(save.DummyNumber3)])].ObolEquippedOrder[floor(save.PixelHelperActor[23].ActorEvents_577._GenINFO[124][floor(save.DummyNumber4)])]).substring(0, 10):
                        this._DN7 = 1
                if this._DN7 == 1:
                    save.DummyText3 = "ObolPlayerALLswap"
                    save.DummyPixelType = 2.24
                    save.DummyNumber5 = this._GenINFO[182]
                    save.DummyNumber = save.PixelHelperActor[23].ActorEvents_577._GenINFO[124][floor(save.DummyNumber4)]
                    s = Engine.engine
                    save.DummyNumber2 = save.DummyNumber3
                    createRecycledActor(
                        getActorType(38), 0, 0, 0
                    )
                    save.DummyText3 = "non"
            save.DummyText3 = "non"
            this._GenINFO[181] = -1
            this._GenINFO[182] = -1
        elif IsXYmouseWithinBounds(630, 703, 30, 70) == 1 and this._GenINFO[121] == 1:
            this._GenINFO[121] = 0
            for index3 in range(10):
                this._DN1 = index3 + 77
                if index3 == 8:
                    this._DN1 = 58
                elif index3 == 9:
                    this._DN1 = 59
                if this._DN1 in (76, 77, 84, 999):
                    if this._UIinventory13On[floor(this._DN1)] == 1:
                        removeImage(this._UIinventory13[floor(this._DN1)])
                        this._UIinventory13On[floor(this._DN1)] = 0
                else:
                    for index4 in range(len(this._UIinventory13[floor(this._DN1)])):
                        if this._UIinventory13On[floor(this._DN1)][index4] == 1:
                            removeImage(this._UIinventory13[floor(this._DN1)][index4])
                            this._UIinventory13On[floor(this._DN1)][index4] = 0
        elif this._GenINFO[121] == 1:
            save.DummyNumber3 = -1
            for index5 in range(6):
                if IsXYmouseWithinBounds(26 + 100 * index5, 99 + 100 * index5, 100, 448) == 1:
                    if index5 + 6 * save.PixelHelperActor[23].ActorEvents_577._GenINFO[122] < len(save.GetPlayersUsernames):
                        save.DummyNumber3 = index5
                          + 6 * save.PixelHelperActor[23].ActorEvents_577._GenINFO[122]
                    break
            if save.DummyNumber3 >= 0:
                save.DummyNumber4 = round(max(0, min(20, floor((getMouseX() - (26 + 100 * round(save.DummyNumber3 - 6 * floor(save.DummyNumber3 / 6)))) / 38)
                  + 2 * floor((getMouseY() - 99) / 31))))
                this._DN7 = 0
                if save.GetPlayersUsernames[floor(save.DummyNumber3)] == save.UserInfo[0]:
                    if "ObolLocked" != str(save.ObolEquippedOrder[0][floor(save.PixelHelperActor[23].ActorEvents_577._GenINFO[124][floor(save.DummyNumber4)])]).substring(0, 10):
                        this._DN7 = 1
                else:
                    s = save.PlayerDATABASE
                    if "ObolLocked" != str(s[str(save.GetPlayersUsernames[floor(save.DummyNumber3)])].ObolEquippedOrder[floor(save.PixelHelperActor[23].ActorEvents_577._GenINFO[124][floor(save.DummyNumber4)])]).substring(0, 10):
                        this._DN7 = 1
                if this._DN7 == 1:
                    save.DummyPixelType = 2.24
                    save.DummyNumber = save.PixelHelperActor[23].ActorEvents_577._GenINFO[124][floor(save.DummyNumber4)]
                    save.DummyNumber2 = save.DummyNumber3
                    createRecycledActor(
                        getActorType(38),
                        getMouseX(),
                        getMouseY(), 0
                    )
                    this._GenINFO[129] = 1
```

**Uses:** `IsXYmouseWithinBounds`, `_customEvent_AtomCollider`, `enableActorDrawing`, `growTo`, `push`, `setAnimation`, `setX`, `setY`, `set_alpha`, `split`, `substring`  
**Reads:** `BlockMovement`, `CurrentMap`, `CustomLists`, `DummyNumber`, `DummyNumber2`, `DummyNumber3`, `DummyNumber4`, `DummyNumber5`, `DummyPixelType`, `DummyText3`, `GetPlayersUsernames`, `MenuType`, `MenuType2TabSelected`, `MonsterDefinitionsGET`, `ObolEquippedOrder`, `PixelHelperActor`, `PlayerDATABASE`, `UserInfo`  

### _event_9

**Tables:** `CompanionDB[*][0]`

```python
if this.wrapper.enabled and save.CurrentMap == 41:
    if this._GenINFO[135] == 0 and this._GenINFO[165] == 0:
        if this._GenINFO[187] == 1:
            if getMouseX() > 350:
                this._GenINFO[187] = 0
            else:
                this._DL1 = []
                e = 0
                i = FirebaseStorage.getOutboundTrades()
                while e < len(i):
                    s = i[e]
                    e += 1
                    this._DL1.push(s)
                e = 0
                i = FirebaseStorage.getInboundTrades()
                while e < len(i):
                    s = i[e]
                    e += 1
                    this._DL1.push(s)
                for s in range(floor(min(3, len(this._DL1)))):
                    this._DRI = s
                    if "temp" == this._GenINFO[191]
                        or this._GenINFO[191] == this._DL1[floor(this._DRI)][0]:
                        if this._DL1[floor(this._DRI)][3] in save.GetPlayersUsernames:
                            if IsXYmouseWithinBounds(132, 206, round(227 + 92 * s), round(258 + 92 * s)) == 1:
                                FirebaseStorage.revokeTradeOffer(str(this._DL1[floor(this._DRI)][0]))
                                this._GenINFO[191] = this._DL1[floor(this._DRI)][0]
                        elif IsXYmouseWithinBounds(86, 157, round(227 + 92 * s), round(258 + 92 * s)) == 1:
                            if this._GenINFO[189] == this._DL1[floor(this._DRI)][0]:
                                if this._GenINFO[190] <= 0 and this._GenINFO[192] == 0:
                                    FirebaseStorage.declineTradeOffer(str(this._DL1[floor(this._DRI)][0]))
                                    this._GenINFO[191] = this._DL1[floor(this._DRI)][0]
                                else:
                                    this._GenINFO[192] = 0
                            else:
                                this._GenINFO[189] = this._DL1[floor(this._DRI)][0]
                                this._GenINFO[192] = 0
                        elif IsXYmouseWithinBounds(183, 254, round(227 + 92 * s), round(258 + 92 * s)) == 1:
                            if this._GenINFO[189] == this._DL1[floor(this._DRI)][0]:
                                if this._GenINFO[190] <= 0 and this._GenINFO[192] == 1:
                                    FirebaseStorage.acceptTradeOffer(str(this._DL1[floor(this._DRI)][0]))
                                    this._GenINFO[191] = this._DL1[floor(this._DRI)][0]
                                    if str(this._DL1[floor(this._DRI)][0]) in this._GenINFO[188]:
                                        if str(this._DL1[floor(this._DRI)][0]) in this._GenINFO[188]
                                            and this._GenINFO[188][str(this._DL1[floor(this._DRI)][0])] < 0:
                                            this._GenINFO[188][str(this._DL1[floor(this._DRI)][0])] = 12
                                    else:
                                        this._GenINFO[188][str(this._DL1[floor(this._DRI)][0])] = 8
                                else:
                                    this._GenINFO[190] = 2
                                    this._GenINFO[192] = 1
                            else:
                                this._GenINFO[189] = this._DL1[floor(this._DRI)][0]
                                this._GenINFO[190] = 2
                                this._GenINFO[192] = 1
                if len(this._DL1) > 3 and IsXYmouseWithinBounds(0, 90, 148, 181) == 1:
                    if this._GenINFO[199] == 0:
                        this._GenINFO[199] = 1
                    elif this._GenINFO[199] == 1:
                        this._GenINFO[199] = 2
                        for index in range(len(this._DL1)):
                            this._DRI = index
                            FirebaseStorage.declineTradeOffer(str(this._DL1[floor(this._DRI)][0]))
        elif IsXYmouseWithinBounds(0, 191, 151, 277) == 1:
            if this._GenINFO[133] in (0, 1, 2, 3):
                this._TRIGGEREDtext = "a"
                this._GenINFO[133] = -1
                this._customEvent_CompStuff()
            this._GenINFO[168] = 0
        if IsXYmouseWithinBounds(180, 355, 40, 64) == 1
            and this._GenINFO[133] == -1
            and this._GenINFO[187] == 0
            and this._GenINFO[201] == 1:
            this._GenINFO[200] = if this._GenINFO[200] == 0 then 1 else 0
        if IsXYmouseWithinBounds(9, 168, 19, 57) == 1:
            this._GenINFO[144] = -1
            if getMouseX() < 89:
                this._TRIGGEREDtext = ""
                if this._GenINFO[133] == 0
                    or this._GenINFO[133] == 1
                    or this._GenINFO[133] == 2:
                    this._TRIGGEREDtext = "a"
                    this._GenINFO[133] = -1
                else:
                    this._TRIGGEREDtext = "aeb"
                    this._GenINFO[133] = 0
            elif this._GenINFO[133] == 3:
                this._TRIGGEREDtext = "a"
                this._GenINFO[133] = -1
            else:
                this._TRIGGEREDtext = "ac"
                this._GenINFO[133] = 3
            this._GenINFO[168] = 0
            this._GenINFO[187] = 0
            this._customEvent_CompStuff()
        elif IsXYmouseWithinBounds(9, 168, 87, 115) == 1:
            if this._GenINFO[168] == 1:
                this._GenINFO[168] = 0
            else:
                this._TRIGGEREDtext = "aeb"
                this._GenINFO[133] = 0
                this._GenINFO[168] = 1
                this._GenINFO[187] = 0
                this._customEvent_CompStuff()
        elif IsXYmouseWithinBounds(9, 168, 117, 140) == 1:
            this._GenINFO[189] = "temp"
            this._GenINFO[191] = "temp"
            if this._GenINFO[187] == 1:
                this._GenINFO[187] = 0
            else:
                this._TRIGGEREDtext = "a"
                this._GenINFO[133] = -1
                this._GenINFO[168] = 0
                this._GenINFO[187] = 1
                this._customEvent_CompStuff()
        elif IsXYmouseWithinBounds(134, 168, 57, 92) == 1:
            this._GenINFO[144] = -1
            this._GenINFO[187] = 0
            if this._GenINFO[133] == 2:
                this._TRIGGEREDtext = "a"
                this._GenINFO[133] = -1
            else:
                this._TRIGGEREDtext = "ab"
                this._GenINFO[133] = 2
            this._customEvent_CompStuff()
        elif this._GenINFO[133] == 3 or this._GenINFO[133] == 4:
            if this._GenINFO[133] == 4:
                if IsXYmouseWithinBounds(763, 939, 11, 51) == 1:
                    this._GenINFO[173] = if this._GenINFO[173] == 0 then 1 else 0
                    this._TRIGGEREDtext = "ac"
                    this._customEvent_CompStuff()
                if IsXYmouseWithinBounds(411, 481, 412, 452) == 1:
                    if "" == this._GenINFO[174][2]:
                        this._GenINFO[174].splice(2, 1)
                    if "" == this._GenINFO[174][1]:
                        this._GenINFO[174].splice(1, 1)
                    if "" == this._GenINFO[174][0]:
                        this._GenINFO[174].splice(0, 1)
                    if "" == this._GenINFO[175][2]:
                        this._GenINFO[175].splice(2, 1)
                    if "" == this._GenINFO[175][1]:
                        this._GenINFO[175].splice(1, 1)
                    if "" == this._GenINFO[175][0]:
                        this._GenINFO[175].splice(0, 1)
                    if not (len(this._GenINFO[174]) != 0
                        or len(this._GenINFO[175]) != 0):
                        this._GenINFO[176][0]
                        this._GenINFO[176][1]
                    this._GenINFO[133] = -1
                    this._TRIGGEREDtext = "a"
                    this._customEvent_CompStuff()
                elif IsXYmouseWithinBounds(488, 558, 412, 452) == 1:
                    this._GenINFO[133] = -1
                    this._TRIGGEREDtext = "a"
                    this._customEvent_CompStuff()
            if this._GenINFO[133] == 3
                and this._GenINFO[147] != 1
                and this._GenINFO[155] != 1
                and this._GenINFO[164] != 1
                and this._GenINFO[145] == -1:
                if IsXYmouseWithinBounds(810, 943, 5, 35) == 1:
                    if this._GenINFO[142] == 0:
                        if this._GenINFO[144] == 0:
                            this._GenINFO[144] = -1
                            this._TRIGGEREDtext = "ac"
                            this._customEvent_CompStuff()
                        else:
                            this._GenINFO[144] = 0
                            this._GenINFO[141] = 0
                            for index2 in range(24):
                                this._GenINFO[138][index2 + 13].disableActorDrawing()
                elif IsXYmouseWithinBounds(810, 943, 35, 65) == 1:
                    if this._GenINFO[142] == 0:
                        this._GenINFO[144] = if this._GenINFO[144] == 1 then -1 else 1
                        this._TRIGGEREDtext = "ac"
                        this._customEvent_CompStuff()
                elif IsXYmouseWithinBounds(727, 810, 5, 35) == 1
                    and this._GenINFO[142] == 0:
                    this._GenINFO[144] = if this._GenINFO[144] == 2 then -1 else 2
                    this._GenINFO[163] = -1
                    this._TRIGGEREDtext = "ac"
                    this._customEvent_CompStuff()
            if this._GenINFO[145] != -1:
                if this._GenINFO[133] == 3
                    and IsXYmouseWithinBounds(214, 887, 79, 307) == 1:
                    this._DN1 = round(
                        floor((getMouseX() - 214) / 89)
                        + 8 * floor((getMouseY() - 67) / 84) + 8 * this._GenINFO[139]
                    )
                    if round(this._GenINFO[145]) != round(this._DN1):
                        this._GenINFO[148] = FirebaseStorage.getCompanionInfoMe()
                        if this._DN1 < len(this._GenINFO[148]):
                            FirebaseStorage.swapCompanionOrder(round(this._GenINFO[145]), round(this._DN1))
                            this._GenINFO[147] = 1
                elif this._GenINFO[133] == 4
                    and this._GenINFO[173] == 0
                    and IsXYmouseWithinBounds(100, 395, 380, 472) == 1:
                    this._DL2 = FirebaseStorage.getCompanionInfoMe()
                    if str(this._DL2[floor(this._GenINFO[145])]).split(",")[1] == 1:
                        for index3 in range(3):
                            if "" == this._GenINFO[174][index3]:
                                this._GenINFO[174][index3] = this._DL2[floor(this._GenINFO[145])]
                                break
                            if this._GenINFO[174][index3] == this._DL2[floor(this._GenINFO[145])]:
                                this._GenINFO[174][index3] = ""
                                break
                        this._TRIGGEREDtext = "c"
                        this._customEvent_CompStuff()
                elif this._GenINFO[133] == 4
                    and this._GenINFO[173] == 1
                    and IsXYmouseWithinBounds(568, 869, 380, 472) == 1:
                    this._DL2 = this._GenINFO[179]
                    if str(this._DL2[floor(this._GenINFO[145])]).split(",")[1] == 1:
                        for index4 in range(3):
                            if "" == this._GenINFO[175][index4]:
                                this._GenINFO[175][index4] = this._DL2[floor(this._GenINFO[145])]
                                break
                            if this._GenINFO[175][index4] == this._DL2[floor(this._GenINFO[145])]:
                                this._GenINFO[175][index4] = ""
                                break
                        this._TRIGGEREDtext = "c"
                        this._customEvent_CompStuff()
            elif this._GenINFO[133] == 3
                and IsXYmouseWithinBounds(215, 881, 79, 307) == 1
                and this._GenINFO[144] == 1:
                this._DN1 = round(
                    max(0, min(23, floor((getMouseX() - 209) / 89)
                      + 8 * floor((getMouseY() - 67) / 84)))
                      + 8 * this._GenINFO[139]
                )
                this._DL1 = FirebaseStorage.getCompanionInfoMe()
                if null != this._DL1
                    and this._DN1 < len(this._DL1)
                    and this._DL1[floor(this._DN1)] != this._GenINFO[154]:
                    this._GenINFO[155] = 1
                    FirebaseStorage.setCompanionFollower(round(this._DN1))
                    this._GenINFO[154] = FirebaseStorage.getCurrentCompanion()
                    this._GenINFO[156] = -1
            elif this._GenINFO[133] == 3
                and IsXYmouseWithinBounds(215, 881, 79, 307) == 1
                and this._GenINFO[144] == 2:
                if this._GenINFO[164] == 0:
                    this._DN1 = round(
                        max(0, min(23, floor((getMouseX() - 209) / 89)
                          + 8 * floor((getMouseY() - 67) / 84)))
                          + 8 * this._GenINFO[139]
                    )
                    this._DL1 = FirebaseStorage.getCompanionInfoMe()
                    if null != this._DL1 and this._DN1 < len(this._DL1):
                        this._GenINFO[163] = if this._GenINFO[163] == this._DN1 then -1 else this._DN1
            elif this._GenINFO[133] == 3
                and this._GenINFO[144] == 2
                and this._GenINFO[163] != -1
                and IsXYmouseWithinBounds(575, 656, 22, 60) == 1
                and this._GenINFO[163] >= 0
                and this._GenINFO[164] == 0
                and this._GenINFO[163] - 8 * this._GenINFO[139] >= 0
                and this._GenINFO[163] - 8 * this._GenINFO[139] < 24
                and CustomLists.CompanionDB[floor(str(FirebaseStorage.getCompanionInfoMe()[floor(this._GenINFO[163])]).split(",")[0])][0] == str(this._GenINFO[138][round(this._GenINFO[163] - 8 * this._GenINFO[139] + 13)].getAnimation()):
                FirebaseStorage.deleteCompanion(
                    round(this._GenINFO[163]),
                    str(FirebaseStorage.getCompanionInfoMe()[floor(this._GenINFO[163])])
                )
                this._GenINFO[164] = 1
        elif this._GenINFO[168] != 1
            and this._GenINFO[194] == -1
            and FirebaseStorage.getMyStars() < 70
            and IsXYmouseWithinBounds(529, 671, 284, 335) == 1
            and round(save.OptionsListAccount[351]) == 0
            and this._GenINFO[133] >= 0
            and this._GenINFO[133] <= 1
            or this._GenINFO[133] >= 0
            and this._GenINFO[133] <= 2
            and round(save.OptionsListAccount[351]) == 1
            and IsXYmouseWithinBounds(196, 291, 4, 39) == 1:
            if this._GenINFO[133] == 2:
                this._GenINFO[133] = 0
            else:
                this._GenINFO[133] = 2
                this._GenINFO[197] = 1
            this._GenINFO[168] = 0
            this._TRIGGEREDtext = "ab"
            this._customEvent_CompStuff()
        elif not isTransitioning()
            and this._GenINFO[133] >= 0
            and this._GenINFO[133] <= 1
            and round(save.OptionsListAccount[351]) == 1
            and IsXYmouseWithinBounds(530, 673, 4, 35) == 1:
            r = 0
            s = 0
            i = 0
            save.OptionsListAccount[350] = 0
            if null == r:
                r = 0
            if null == s:
                s = 0
            if null == i:
                i = 0
            e = createFadeOut(1, i << 16 | s << 8 | r)
            r = 0
            s = 0
            i = 0
            if null == s:
                s = 0
            if null == i:
                i = 0
            reloadCurrentScene(
                e,
                createFadeIn(1, i << 16 | s << 8 | r)
            )
        elif not isTransitioning()
            and this._GenINFO[133] >= 0
            and this._GenINFO[133] <= 1
            and round(save.OptionsListAccount[351]) == 0
            and IsXYmouseWithinBounds(194, 303, 4, 25) == 1:
            save.OptionsListAccount[350] = 1
            r = 0
            s = 0
            i = 0
            if null == s:
                s = 0
            if null == i:
                i = 0
            e = createFadeOut(1, i << 16 | s << 8 | r)
            r = 0
            s = 0
            i = 0
            if null == s:
                s = 0
            if null == i:
                i = 0
            reloadCurrentScene(
                e,
                createFadeIn(1, i << 16 | s << 8 | r)
            )
        elif this._GenINFO[133] >= 0
            and this._GenINFO[133] <= 1
            and IsXYmouseWithinBounds(529, 671, 284, 332) == 1:
            this._DL1 = FirebaseStorage.getCompanionInfoMe()
            if null == this._DL1:
                this._DL1 = []
            if len(this._DL1) < max(120, FirebaseStorage.getStorage()):
                if this._GenINFO[168] == 1:
                    if this._GenINFO[169] == 1:
                        this._DN1 = 1000 * save.TimeAway.GlobalTime
                        if FirebaseStorage.getFreeCompanionRemainingTime(this._DN1) == 0:
                            this._GenINFO[149] = FirebaseStorage.getCompanionInfoMe()
                            if round(save.OptionsListAccount[351]) == 1:
                                FirebaseStorage.freeCompanionBox(0)
                            else:
                                FirebaseStorage.freeCompanionBox(4)
                                this._GenINFO[198][0] = FirebaseStorage.getCompanionGuarantee(202)
                                this._GenINFO[198][1] = FirebaseStorage.getCompanionGuarantee(203)
                                this._GenINFO[198][2] = FirebaseStorage.getCompanionGuarantee(204)
                            this._GenINFO[135] = 0.01
                            this._GenINFO[133] = 0
                            this._TRIGGEREDtext = "ab"
                            this._customEvent_CompStuff()
                elif (round(save.OptionsListAccount[351]) == 1 or this._GenINFO[194] >= 0)
                    and FirebaseStorage.getMyStars() >= round(str(RunCodeOfType("COMP_foodCost"))):
                    this._GenINFO[149] = FirebaseStorage.getCompanionInfoMe()
                    if round(save.OptionsListAccount[351]) == 1:
                        FirebaseStorage.buyCompanionBox(1)
                    else:
                        FirebaseStorage.buyCompanionBox(round(401 + this._GenINFO[194]))
                    this._GenINFO[135] = 0.01
                    this._GenINFO[133] = 0
                    this._TRIGGEREDtext = "ab"
                    this._customEvent_CompStuff()
        if this._GenINFO[133] >= 0
            and this._GenINFO[133] <= 1
            and (IsXYmouseWithinBounds(539, 675, 92, 119) == 1 and round(save.OptionsListAccount[351]) == 1 or IsXYmouseWithinBounds(549, 675, 120, 146) == 1 and round(save.OptionsListAccount[351]) == 0):
            this._GenINFO[133] = if this._GenINFO[133] == 1 then 0 else 1
            this._TRIGGEREDtext = "ab"
            this._customEvent_CompStuff()
        if round(save.OptionsListAccount[351]) == 0
            and this._GenINFO[133] >= 0
            and this._GenINFO[133] < 2
            and this._GenINFO[168] == 0
            and IsXYmouseWithinBounds(201, 673, 25, 116) == 1:
            this._DN1 = min(3, floor((getMouseX() - 201) / 119))
            if this._GenINFO[194] == this._DN1:
                this._GenINFO[194] = -1
                this._UIinventory13[89].set_alpha(0)
                this._UIinventory13[94].set_alpha(0)
            else:
                this._GenINFO[194] = this._DN1
                AdjustImgInst("height", this._UIinventory13[96][round(this._DN1
                  + 4)], 20)
                AdjustImgInst("width", this._UIinventory13[96][round(this._DN1
                  + 4)], 20)
                GrowImgInstREAL(this._UIinventory13[96][round(this._DN1
                  + 4)], 50, 50, 1.2, "Bounce Out")
                if this._UIinventory13On[89] == 1:
                    removeImage(this._UIinventory13[89])
                this._UIinventory13[89] = addImgInst("CompProg"
                  + max(0, round(this._GenINFO[194]))
                  + ".png")
                attachImageToActor(this._UIinventory13[89], this.actor, 197, 290, 1)
                this._UIinventory13On[89] = 1
                if this._UIinventory13On[94] == 1:
                    removeImage(this._UIinventory13[94])
                attachImageToActor(this._UIinventory13[94], this.actor, 520, 312, 1)
                this._UIinventory13[94].set_alpha(1)
                AdjustImgInst("width", this._UIinventory13[94], -100
                  * round(276 * max(0, min(1, 1 - this._GenINFO[158] / max(1, this._GenINFO[159])))))
                this._UIinventory13On[94] = 1
                this._TRIGGEREDtext = "e"
                this._customEvent_CompStuff()
        if this._GenINFO[133] >= 0
            and this._GenINFO[133] <= 1
            and IsXYmouseWithinBounds(751, 858, 312, 336) == 1:
            this._GenINFO[134] = min(max(floor((getMouseX() - 751) / 27), 0), 3)
        if this._GenINFO[133] == 2
            and IsXYmouseWithinBounds(310, 657, 120, 319) == 1
            and this._GenINFO[197] == 0
            and this._GenINFO[165] == 0:
            value = FirebaseStorage.getServerVarLoad("PCpurchases") == 1
            if IsXYmouseWithinBounds(310, 427, 120, 177) == 1:
                if value:
                    FirebaseStorage.startBuy("pet_a")
                this._GenINFO[166] = round(FirebaseStorage.getMyStars())
                this._GenINFO[165] = 1
            elif IsXYmouseWithinBounds(540, 657, 120, 177) == 1:
                if value:
                    FirebaseStorage.startBuy("pet_b")
                this._GenINFO[166] = round(FirebaseStorage.getMyStars())
                this._GenINFO[165] = 1
            elif IsXYmouseWithinBounds(310, 427, 262, 319) == 1:
                if value:
                    FirebaseStorage.startBuy("pet_c")
                this._GenINFO[166] = round(FirebaseStorage.getMyStars())
                this._GenINFO[165] = 1
            elif IsXYmouseWithinBounds(540, 657, 262, 319) == 1:
                if value:
                    FirebaseStorage.startBuy("pet_d")
                this._GenINFO[166] = round(FirebaseStorage.getMyStars())
                this._GenINFO[165] = 1
        this._GenINFO[197] = 0
        if this._GenINFO[145] != -1:
            this._GenINFO[145] = -1
            this._GenINFO[138][37].disableActorDrawing()
        this._GenINFO[142] = 0
        this._GenINFO[177][1] = 0
    elif this._GenINFO[135] >= 100:
        if this._GenINFO[168] != 0:
            this._GenINFO[194] = -1
        this._GenINFO[168] = 0
        this._TRIGGEREDtext = "e"
        this._customEvent_CompStuff()
        AdjustImgInst("width", this._UIinventory13[88], 0)
        AdjustImgInst("height", this._UIinventory13[88], 0)
        this._GenINFO[135] = 0
        if round(save.OptionsListAccount[351]) == 1:
            this._GenINFO[138][37].disableActorDrawing()
            fadeImageTo(this._UIinventory13[88], 1, 1, Easing.linear)
            GrowImgInstREAL(this._UIinventory13[88], 100, 100, 1, "none")
        else:
            this._GenINFO[138][54].disableActorDrawing()
            this._UIinventory13[96][8].set_alpha(0)
            this._UIinventory13[96][0].set_alpha(1)
            this._UIinventory13[96][1].set_alpha(1)
            this._UIinventory13[96][2].set_alpha(1)
            this._UIinventory13[96][3].set_alpha(1)
            this._UIinventory13[96][4].set_alpha(1)
            this._UIinventory13[96][5].set_alpha(1)
            this._UIinventory13[96][6].set_alpha(1)
            this._UIinventory13[96][7].set_alpha(1)
        for index5 in range(len(this._UIinventory13[93])):
            if this._UIinventory13On[93][index5] == 1:
                removeImage(this._UIinventory13[93][index5])
                this._UIinventory13On[93][index5] = 0
        this._UIinventory13[93] = []
        this._UIinventory13On[93] = []
        if this._GenINFO[168] == 1:
            this._GenINFO[194] = -1
            this._TRIGGEREDtext = "ab"
            this._customEvent_CompStuff()
    if this._GenINFO[133] == 2
        and this._GenINFO[165] == 1
        and IsXYmouseWithinBounds(631, 661, 9, 38) == 1:
        this._GenINFO[165] = 0
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `RunCodeOfType`, `_customEvent_CompStuff`, `addImgInst`, `disableActorDrawing`, `getAnimation`, `push`, `set_alpha`, `splice`, `split`  
**Reads:** `CurrentMap`, `CustomLists`, `GetPlayersUsernames`, `OptionsListAccount`, `TimeAway`  

### _event_Companions

**Inputs:** `e`

**Tables:** `CompanionDB[*][0]`, `CompanionDB[*][3]`, `CompanionDB[*][4]`, `CompanionDB[*][5]`

```python
if this.wrapper.enabled and save.CurrentMap == 41:
    if this._GenINFO[169] == 0:
        save.DummyNumber3 = FirebaseStorage.getTime()
        if save.DummyNumber3 != -1:
            save.NONdummies[10] = save.DummyNumber
            this._GenINFO[169] = 1
            r = save.TimeAway
            r.GlobalTime = save.DummyNumber3 / 1000
    r = this._GenINFO[169] == 1
    if this._UIinventory13On[86] == 1:
        if this._GenINFO[135] == 0 and round(save.OptionsListAccount[351]) == 0:
            for index in range(4):
                if this._UIinventory13On[96][round(index + 4)] == 1:
                    if this._GenINFO[194] == -1 or this._GenINFO[194] == index:
                        this._UIinventory13[96][round(index
                          + 4)].set_rotation(15 * Trigg("sin", -0.15 * index, 1.05))
                        this._UIinventory13[96][round(index + 4)].set_alpha(1)
                    else:
                        this._UIinventory13[96][round(index + 4)].set_rotation(0)
                        this._UIinventory13[96][round(index + 4)].set_alpha(0.5)
        if this._GenINFO[135] > 0:
            if this._GenINFO[135] == 0.01:
                this._DL2 = FirebaseStorage.getCompanionInfoMe()
                if null == this._DL2:
                    this._DL2 = []
                if null == this._GenINFO[149]:
                    this._GenINFO[149] = []
                if len(this._GenINFO[149]) != len(this._DL2):
                    PlaySound("Comp_Beep1")
                    this._GenINFO[164] = 1
                    this._GenINFO[150] = []
                    this._GenINFO[150] = str(this._DL2[round(len(this._DL2)
                      - 1)]).split(",")
                    this._GenINFO[135] = 0.98
                    this._GenINFO[152] = 11
                    this._GenINFO[209] = randomFloatBetween(-19, 19)
                    if round(save.OptionsListAccount[351]) == 0:
                        this._GenINFO[152] = this._GenINFO[150][0]
                    if this._GenINFO[160] == 4:
                        this._GenINFO[152] = 7
                    if this._GenINFO[150][3] < 666:
                        this._GenINFO[157] = 38
                    elif this._GenINFO[150][3] < 900:
                        this._GenINFO[157] = 84
                    elif this._GenINFO[150][3] < 980:
                        this._GenINFO[157] = 33
                    else:
                        this._GenINFO[157] = 42
                    if this._GenINFO[168] == 1:
                        this._GenINFO[194] = 0
                        if this._GenINFO[198][0] != FirebaseStorage.getCompanionGuarantee(202):
                            this._GenINFO[194] = 1
                        if this._GenINFO[198][1] != FirebaseStorage.getCompanionGuarantee(203):
                            this._GenINFO[194] = 2
                        if this._GenINFO[198][2] != FirebaseStorage.getCompanionGuarantee(204):
                            this._GenINFO[194] = 3
                        this._TRIGGEREDtext = "abe"
                        this._customEvent_CompStuff()
            elif this._GenINFO[135] < 99:
                if round(save.OptionsListAccount[351]) == 0:
                    if this._GenINFO[135] == 0.98:
                        this._UIinventory13[96][0].set_alpha(0)
                        this._UIinventory13[96][1].set_alpha(0)
                        this._UIinventory13[96][2].set_alpha(0)
                        this._UIinventory13[96][3].set_alpha(0)
                        this._UIinventory13[96][4].set_alpha(0)
                        this._UIinventory13[96][5].set_alpha(0)
                        this._UIinventory13[96][6].set_alpha(0)
                        this._UIinventory13[96][7].set_alpha(0)
                        this._UIinventory13[96][8].set_alpha(1)
                        for index2 in range(14):
                            this._GenINFO[195][index2] = 400
                              + 51 * index2 + this._GenINFO[209]
                    for s in range(14):
                        this._GenINFO[195][s] -= min(50, 50
                          * pow(1 - (this._GenINFO[135] - 50) / 50, 3))
                          / 4.5
                        if this._GenINFO[195][s] < 87 or this._GenINFO[135] == 0.98:
                            if this._GenINFO[195][s] < 87:
                                this._GenINFO[195][s] += 714
                                PlaySound("aTick")
                            if s == 10 and this._GenINFO[135] > 67.5:
                                this._DN1 = this._GenINFO[152]
                            else:
                                this._DN1 = max(37, min(48, RunCodeOfTypeXforThingY("WhatPetComingFromBoxVisual", str(this._GenINFO[194]))))
                            this._GenINFO[196][s] = this._DN1
                            this._GenINFO[138][round(44
                              + s)].setAnimation(str(CustomLists.CompanionDB[floor(this._DN1)][0]))
                            r = this._GenINFO[138]
                            temp = round(44 + s)
                            r[temp].ActorEvents_1._MonsterType = str(CustomLists.CompanionDB[floor(this._DN1)][0])
                            temp = this._GenINFO[138]
                            o = round(44 + s)
                            r = save.MonsterDefinitionsGET
                            r = r[this._GenINFO[138][round(44
                              + s)].ActorEvents_1._MonsterType].DeathFrame
                            temp[o].ActorEvents_1._DeathFrame = r
                            r = this._GenINFO[138]
                            temp = round(44 + s)
                            o = save.MonsterDefinitionsGET
                            o = o[this._GenINFO[138][round(44
                              + s)].ActorEvents_1._MonsterType].MovingFrame
                            r[temp].ActorEvents_1._MovingFrame = o
                            this._GenINFO[138][round(44
                              + s)].ActorEvents_1._LeashSize = 3
                            this._GenINFO[138][round(44
                              + s)].setY(52 + CustomLists.CompanionDB[floor(this._DN1)][3])
                            if this._GenINFO[135] == 0.98:
                                this._GenINFO[138][round(44
                                  + s)].growTo(1, 1, 0.5, Easing.expoOut)
                                this._GenINFO[138][round(44 + s)].enableActorDrawing()
                        this._GenINFO[138][round(44
                          + s)].setX(max(207, min(622, this._GenINFO[195][s]))
                          + CustomLists.CompanionDB[floor(this._GenINFO[196][s])][5])
                        if this._GenINFO[195][s] < 207:
                            this._GenINFO[138][round(44
                              + s)].set_alpha(min(100, max(0, round(this._GenINFO[195][s] - 107)))
                              / 100)
                        elif this._GenINFO[195][s] > 622:
                            this._GenINFO[138][round(44
                              + s)].set_alpha(min(100, max(0, round(722 - this._GenINFO[195][s])))
                              / 100)
                        else:
                            this._GenINFO[138][round(44 + s)].set_alpha(1)
                    if this._GenINFO[135] < 50:
                        this._GenINFO[135] += 0.18
                    elif this._GenINFO[135] < 65:
                        this._GenINFO[135] += 0.045
                    elif this._GenINFO[135] < 77:
                        this._GenINFO[135] += 0.04
                    else:
                        this._GenINFO[135] += 0.036
                    if this._GenINFO[135] >= 99:
                        if floor(this._GenINFO[152]) <= PetSetInfo(999, 3):
                            PlaySound("Comp_PetWin3")
                        elif floor(this._GenINFO[152]) <= PetSetInfo(999, 4):
                            PlaySound("Comp_PetWin2")
                        elif floor(this._GenINFO[152]) <= PetSetInfo(999, 5):
                            PlaySound("Comp_PetWin1b")
                        else:
                            PlaySound("Comp_PetWin1")
                        this._GenINFO[135] = 100
                        e = 0
                        while e < 14:
                            s = e
                            e += 1
                            if s != 10:
                                this._GenINFO[138][round(44
                                  + s)].growTo(0, 0, 0.5, Easing.linear)
                            else:
                                this._GenINFO[138][round(44
                                  + s)].moveBy(-68, 20, 0.6, Easing.expoOut)
                                this._GenINFO[138][round(44
                                  + s)].growTo(2, 2, 1.2, Easing.elasticOut)
                        runLater(2000, this.actor) given e:
                            if this._GenINFO[135] == 100:
                                runLater(2000, this.actor):
                                    if this._GenINFO[135] == 100:
                                        this._GenINFO[135] = 101
                else:
                    if this._GenINFO[135] - floor(this._GenINFO[135]) < 1:
                        this._GenINFO[135] += 0.0025
                        if this._GenINFO[135] - floor(this._GenINFO[135]) < 0.0049:
                            this._GenINFO[135] = floor(this._GenINFO[135])
                    if this._GenINFO[135] - floor(this._GenINFO[135]) == 0:
                        if this._GenINFO[152] == this._GenINFO[150][0]:
                            if this._GenINFO[152] < 2:
                                PlaySound("Comp_PetWin3")
                            elif this._GenINFO[152] < 4:
                                PlaySound("Comp_PetWin2")
                            elif this._GenINFO[152] < 7:
                                PlaySound("Comp_PetWin1b")
                            else:
                                PlaySound("Comp_PetWin1")
                            this._GenINFO[135] = 100
                            GrowImgInstREAL(this._UIinventory13[88], 0, 0, 0.7, "Bounce_Out")
                            this._GenINFO[138][37].setX(348
                              + CustomLists.CompanionDB[floor(this._GenINFO[152])][5])
                            runLater(2000, this.actor) given e:
                                if this._GenINFO[135] == 100:
                                    runLater(2000, this.actor):
                                        if this._GenINFO[135] == 100:
                                            this._GenINFO[135] = 101
                        else:
                            this._GenINFO[135] += 0.005
                            this._GenINFO[152] = round(this._GenINFO[152] - 1)
                            this._GenINFO[138][37].setAnimation(str(CustomLists.CompanionDB[floor(this._GenINFO[152])][0]))
                            this._GenINFO[138][37].ActorEvents_1._MonsterType = str(CustomLists.CompanionDB[floor(this._GenINFO[152])][0])
                            r = save.MonsterDefinitionsGET
                            r = r[this._GenINFO[138][37].ActorEvents_1._MonsterType].DeathFrame
                            this._GenINFO[138][37].ActorEvents_1._DeathFrame = r
                            r = save.MonsterDefinitionsGET
                            r = r[this._GenINFO[138][37].ActorEvents_1._MonsterType].MovingFrame
                            this._GenINFO[138][37].ActorEvents_1._MovingFrame = r
                            this._GenINFO[138][37].ActorEvents_1._LeashSize = 3
                            this._GenINFO[138][37].setX(282
                              + CustomLists.CompanionDB[floor(this._GenINFO[152])][5])
                            this._GenINFO[138][37].setY(70
                              + CustomLists.CompanionDB[floor(this._GenINFO[152])][3])
                            this._GenINFO[138][37].moveBy(66, 0, 1.1, Easing.linear)
                            runLater(1100, this.actor):
                                this._GenINFO[138][37].ActorEvents_1._LeashSize = 2
                            runLater(1250, this.actor) given e:
                                e = 0
                                while e < 5:
                                    n = e++
                                    runLater(500 * n, this.actor) given e:
                                        PlaySound("Comp_Eat" + randomInt(1, 2))
                                        e = 0
                                        while e < randomInt(3, 5):
                                            e += 1
                                            this._DL1 = []
                                            this._DL1.push(getExternalImage("PongBall.png").clone())
                                            if randomInt(0, 1) == 1:
                                                if this._GenINFO[160] == 4:
                                                    a = 252
                                                    s = 239
                                                    r = 246
                                                    if null == r:
                                                        r = 0
                                                    if null == s:
                                                        s = 0
                                                    if null == a:
                                                        a = 0
                                                    temp = 197
                                                    o = 218
                                                    m = 218
                                                    if null == m:
                                                        m = 0
                                                    if null == o:
                                                        o = 0
                                                    if null == temp:
                                                        temp = 0
                                                    imageSwapColor(this._DL1[0], a << 16 | s << 8 | r, temp << 16 | o << 8 | m)
                                                elif this._GenINFO[160] == 3:
                                                    r = 246
                                                    s = 239
                                                    a = 252
                                                    m = 203
                                                    o = 233
                                                    temp = 233
                                                    if null == temp:
                                                        temp = 0
                                                    imageSwapColor(this._DL1[0], a << 16 | s << 8 | r, temp << 16 | o << 8 | m)
                                                elif this._GenINFO[160] == 2:
                                                    r = 246
                                                    s = 239
                                                    a = 252
                                                    m = 87
                                                    o = 133
                                                    imageSwapColor(this._DL1[0], a << 16 | s << 8 | r, 172 << 16 | o << 8 | m)
                                                elif this._GenINFO[160] == 1:
                                                    r = 246
                                                    s = 239
                                                    a = 252
                                                    m = 212
                                                    o = 212
                                                    temp = 212
                                                    if null == o:
                                                        o = 0
                                                    if null == temp:
                                                        temp = 0
                                                    imageSwapColor(this._DL1[0], a << 16 | s << 8 | r, temp << 16 | o << 8 | m)
                                                else:
                                                    r = 246
                                                    s = 239
                                                    a = 252
                                                    m = 68
                                                    o = 184
                                                    imageSwapColor(this._DL1[0], a << 16 | s << 8 | r, 156 << 16 | o << 8 | m)
                                            elif this._GenINFO[160] == 4:
                                                r = 246
                                                s = 239
                                                a = 252
                                                m = 202
                                                o = 240
                                                imageSwapColor(this._DL1[0], a << 16 | s << 8 | r, 252 << 16 | o << 8 | m)
                                            elif this._GenINFO[160] == 3:
                                                r = 246
                                                s = 239
                                                a = 252
                                                m = 111
                                                o = 100
                                                imageSwapColor(this._DL1[0], a << 16 | s << 8 | r, 225 << 16 | o << 8 | m)
                                            elif this._GenINFO[160] == 2:
                                                r = 246
                                                s = 239
                                                a = 252
                                                m = 110
                                                o = 227
                                                imageSwapColor(this._DL1[0], a << 16 | s << 8 | r, 243 << 16 | o << 8 | m)
                                            elif this._GenINFO[160] == 1:
                                                r = 246
                                                s = 239
                                                a = 252
                                                m = 217
                                                o = 198
                                                imageSwapColor(this._DL1[0], a << 16 | s << 8 | r, 97 << 16 | o << 8 | m)
                                            else:
                                                r = 246
                                                s = 239
                                                a = 252
                                                m = 97
                                                o = 215
                                                imageSwapColor(this._DL1[0], a << 16 | s << 8 | r, 217 << 16 | o << 8 | m)
                                            this._UIinventory13[93].push(new BitmapWrapper(new Bitmap(this._DL1[0])))
                                            this._UIinventory13On[93].push(1)
                                            this._DN1 = randomInt(1, 3)
                                            AdjustImgInst("width", this._UIinventory13[93][round(len(this._UIinventory13[93])
                                              - 1)], 20 * this._DN1)
                                            AdjustImgInst("heght", this._UIinventory13[93][round(len(this._UIinventory13[93])
                                              - 1)], 20 * this._DN1)
                                            attachImageToActor(this._UIinventory13[93][round(len(this._UIinventory13[93])
                                              - 1)], this.actor, 454, 50
                                              + randomInt(0, 20), 1)
                                            moveImageBy(this._UIinventory13[93][round(len(this._UIinventory13[93])
                                              - 1)], randomInt(10, 40)
                                              * pow(-1, randomInt(1, 2)), randomInt(10, 40)
                                              * pow(-1, randomInt(1, 2)), randomFloatBetween(0.35, 0.55), Easing.quadOut)
                                            fadeImageTo(this._UIinventory13[93][round(len(this._UIinventory13[93])
                                              - 1)], 0, 0.5, Easing.expoIn)
                                        GrowImgInstREAL(this._UIinventory13[88], 85, 85, 0.13, "none")
                                        runLater(170, this.actor):
                                            GrowImgInstREAL(this._UIinventory13[88], 100, 100, 0.33, "none")
                            runLater(3700, this.actor):
                                if this._GenINFO[152] != this._GenINFO[150][0]:
                                    this._GenINFO[138][37].growTo(0, 0, 0.22, Easing.quadOut)
                                    PlaySound("Comp_NewPet"
                                      + max(1, min(6, ceil((12 - this._GenINFO[152]) / 2))))
                            this._GenINFO[138][37].set_alpha(1)
                            this._GenINFO[138][37].growTo(0, 0, 0, Easing.linear)
                            this._GenINFO[138][37].growTo(2, 2, 0.25, Easing.expoOut)
                            this._GenINFO[138][37].enableActorDrawing()
        elif save.MenuType != 0 and save.MenuType != 6 or save.MenuType2 != 0:
            this._GenINFO[133] = -1
            this._GenINFO[187] = 0
            this._TRIGGEREDtext = "a"
            this._customEvent_CompStuff()
        if this._GenINFO[164] == 1:
            this._DL2 = FirebaseStorage.getCompanionInfoMe()
            if null != this._DL2 and len(this._GenINFO[162]) != len(this._DL2):
                this._GenINFO[163] = -1
                this._DN1 = 0
                this._GenINFO[164] = 0
                this._DL3 = []
                for s in range(len(this._GenINFO[161])):
                    if this._GenINFO[161][floor(s + this._DN1)][1] in this._DL2:
                        this._DL3.push(this._GenINFO[161][floor(s + this._DN1)][1])
                    else:
                        PlaySound("aCoinPickup2")
                        recycleActor(this._GenINFO[161][floor(s + this._DN1)][0])
                        this._GenINFO[161].splice(floor(s + this._DN1), 1)
                        this._DN1 = round(this._DN1 + -1)
                for s in range(len(this._DL2)):
                    if this._DL2[s] not in this._DL3:
                        save.DummyText3 = "PetInFenceYard"
                        CreateMonster(
                            str(CustomLists.CompanionDB[floor(str(this._DL2[s]).split(",")[0])][0]), 1,
                            randomInt(
                                floor(save.NodeX[1]),
                                floor(save.NodeLength[1])
                            )
                        )
                        this._DL1 = []
                        this._DL1.push(getLastCreatedActor())
                        this._DL1.push(this._DL2[s])
                        this._GenINFO[161].push(this._DL1)
                if this._GenINFO[133] == 3:
                    this._TRIGGEREDtext = "ac"
                    this._customEvent_CompStuff()
                this._DL1 = FirebaseStorage.getCompanionInfoMe()
                if null != this._DL1:
                    if this._GenINFO[154] in this._DL1:
                        this._GenINFO[156] = this._DL1.indexOf(this._GenINFO[154])
                    else:
                        this._GenINFO[156] = -1
                this._GenINFO[162] = FirebaseStorage.getCompanionInfoMe()
        if this._GenINFO[165] == 1
            and round(FirebaseStorage.getMyStars()) != this._GenINFO[166]:
            this._GenINFO[165] = 0
            this._GenINFO[166] = round(FirebaseStorage.getMyStars())
        r = this._GenINFO[164] == 1
        if this._GenINFO[155] == 1
            and this._GenINFO[154] != FirebaseStorage.getCurrentCompanion():
            this._GenINFO[154] = FirebaseStorage.getCurrentCompanion()
            this._GenINFO[155] = 0
            this._GenINFO[156] = FirebaseStorage.getCompanionInfoMe().indexOf(this._GenINFO[154])
            this._GenINFO[144] = -1
        if this._GenINFO[145] != -1:
            this._GenINFO[138][37].setX(-24
              + (getMouseX() + CustomLists.CompanionDB[floor(this._GenINFO[146])][5]))
            this._GenINFO[138][37].setY(-24
              + (getMouseY() + CustomLists.CompanionDB[floor(this._GenINFO[146])][3]))
        if this._UIinventory13On[91] == 1
            and this._GenINFO[147] == 1
            and null != FirebaseStorage.getCompanionInfoMe():
            this._DT3 = ""
            this._DT2 = ""
            for s in range(len(this._GenINFO[148])):
                this._DT2 += str(this._GenINFO[148][s])
            for s in range(len(FirebaseStorage.getCompanionInfoMe())):
                this._DT3 += str(FirebaseStorage.getCompanionInfoMe()[s])
            if this._DT2 != this._DT3:
                this._GenINFO[148] = FirebaseStorage.getCompanionInfoMe()
                this._GenINFO[147] = 0
                this._TRIGGEREDtext = "ac"
                this._customEvent_CompStuff()
                this._DL1 = FirebaseStorage.getCompanionInfoMe()
                if null != this._DL1 and this._GenINFO[154] in this._DL1:
                    this._GenINFO[156] = this._DL1.indexOf(this._GenINFO[154])
        if floor(this._GenINFO[134]) != floor(this._GenINFO[136]):
            this._GenINFO[136] = this._GenINFO[134]
            this._GenINFO[138][12].setAnimation(str(CustomLists.CompanionDB[floor(this._GenINFO[134]
              + PetSetInfo(999, 0))][0]))
            this._GenINFO[138][12].ActorEvents_1._MonsterType = str(CustomLists.CompanionDB[floor(this._GenINFO[134]
              + PetSetInfo(999, 0))][0])
            r = save.MonsterDefinitionsGET
            r = r[this._GenINFO[138][12].ActorEvents_1._MonsterType].DeathFrame
            this._GenINFO[138][12].ActorEvents_1._DeathFrame = r
            r = save.MonsterDefinitionsGET
            r = r[this._GenINFO[138][12].ActorEvents_1._MonsterType].MovingFrame
            this._GenINFO[138][12].ActorEvents_1._MovingFrame = r
            this._GenINFO[138][12].growTo(2.1, 2.1, 0, Easing.linear)
            this._GenINFO[138][12].growTo(3, 3, 0.25, Easing.expoOut)
            this._GenINFO[138][12].setX(764)
            this._GenINFO[138][12].setY(152
              + CustomLists.CompanionDB[floor(this._GenINFO[134]
              + PetSetInfo(999, 0))][4])
```

**Uses:** `AdjustImgInst`, `CreateMonster`, `GrowImgInstREAL`, `PetSetInfo`, `PlaySound`, `RunCodeOfTypeXforThingY`, `Trigg`, `_customEvent_CompStuff`, `clone`, `enableActorDrawing`, `growTo`, `indexOf`, `moveBy`, `push`, `setAnimation`, `setX`, `setY`, `set_alpha`, `set_rotation`, `splice`, `split`  
**Reads:** `CurrentMap`, `CustomLists`, `DummyNumber`, `DummyNumber3`, `DummyText3`, `MenuType`, `MenuType2`, `MonsterDefinitionsGET`, `NONdummies`, `NodeLength`, `NodeX`, `OptionsListAccount`, `TimeAway`  

### _event_DivinitySlab

**Inputs:** `e`

**Tables:** `GodsInfo[*][9]`

```python
if this.wrapper.enabled:
    if save.CurrentMap == 200:
        for index in range(10):
            if this._UIinventory13On[56][index] == 1:
                setYForImage(
                    this._UIinventory13[56][index], 8
                      * Trigg("sin", 0.12 * index + 1, 0.4)
                      + 370
                    + CustomLists.GodsInfo[index][9]
                )
                this._UIinventory13[56][index].set_alpha((82
                  + 18 * Trigg("sin", 0.84 * index + 4.72, 0.2))
                  / 100)
    if save.MenuType2 == 47:
        if this._UIinventory13On[64] == 0:
            this._TRIGGEREDtext = "lm"
            this._customEvent_Divinity()
            this._GenINFO[184] = 1
            runLater(700, this.actor):
                this._GenINFO[184] = 0
        elif this._UIinventory13On[64] == 1:
            if this._GenINFO[93] == 1:
                this._GenINFO[91] = max(0, min(327, getMouseY() - 114))
                this._GenINFO[92] = min(this._GenINFO[98], this._GenINFO[91]
                  / (329 / (1 + this._GenINFO[98])))
            if floor(this._GenINFO[92]) != this._GenINFO[97]:
                this._GenINFO[97] = floor(this._GenINFO[92])
                this._TRIGGEREDtext = "n"
                this._customEvent_Divinity()
            this._TRIGGEREDtext = "o"
            this._customEvent_Divinity()
    elif save.MenuType2 != 47 and this._UIinventory13On[64] == 1:
        this._TRIGGEREDtext = "l"
        this._customEvent_Divinity()
    elif save.MenuType2 == 48:
        if this._UIinventory13On[68] == 0:
            this._GenINFO[103] = max(5, min(780, getMouseX() - 86))
            this._GenINFO[104] = max(5, min(327, getMouseY() - 140))
            this._TRIGGEREDtext = "pq"
            this._customEvent_Divinity()
    elif save.MenuType2 != 48 and this._UIinventory13On[68] == 1:
        this._TRIGGEREDtext = "g"
        this._customEvent_Sailing()
        this._TRIGGEREDtext = "p"
        this._customEvent_Divinity()
    if save.MenuType2 == 46
        and this._UIinventory13On[54] == 0
        and this._UIinventory13On[57] == 0:
        this._TRIGGEREDtext = "aefhj"
        if this._GenINFO[76] == -1:
            this._GenINFO[76] = 0
        if this._GenINFO[76] == 0:
            this._TRIGGEREDtext += "b"
        elif this._GenINFO[76] == 1:
            this._TRIGGEREDtext += "c"
        elif this._GenINFO[76] == 2:
            this._TRIGGEREDtext += "d"
        elif this._GenINFO[76] == 3 or this._GenINFO[76] == 4:
            this._TRIGGEREDtext = "temp"
        this._customEvent_Divinity()
    elif save.MenuType2 != 46
        or this._UIinventory13On[54] != 1
        and this._UIinventory13On[57] != 1:
        if save.MenuType2 != 46
            and (this._UIinventory13On[54] == 1 or this._UIinventory13On[57] == 1 or this._GenINFO[76] == 4):
            this._TRIGGEREDtext = "ahj"
            this._customEvent_Divinity()
            for index2 in range(len(this._GenINFO[80])):
                this._DL1 = this._GenINFO[80][index2]
                if len(this._DL1) > 6:
                    removeImage(this._DL1[6])
            this._GenINFO[80] = []
    else:
        if this._UIinventory13On[54] == 1:
            if this._GenINFO[77] != save.Divinity[24] and this._GenINFO[76] <= 2:
                s = this.attributeTweens._DivPts
                if null == s:
                    (s = new TweenFloat()).doOnUpdate():
                        this._DivPts = s.value
                    this.attributeTweens._DivPts = s
                s.tween(
                    this._DivPts,
                    save.Divinity[24], Easing.expoOut, 1000
                )
                this._GenINFO[77] = save.Divinity[24]
            if this._DivPts != this._GenINFO[81]:
                this._GenINFO[81] = this._DivPts
                this._TRIGGEREDtext = "f"
                this._customEvent_Divinity()
            elif save.ExpType != 14:
                save.MenuType2 = 0
            if this._UIinventory13On[50] == 1:
                this._UIinventory13[50].set_alpha((83 + 17 * Trigg("sin", 0, 0.7))
                  / 100)
                setYForImage(
                    this._UIinventory13[50],
                    round(5 * Trigg("sin", 0, 0.7) + (this._GenINFO[75] - 3))
                )
        for n in range(len(this._GenINFO[80])):
            this._DL1 = this._GenINFO[80][n]
            if this._DL1[4] == 1:
                if this._DL1[1] == 0:
                    this._DN1 = 5 * this._DL1[5]
                    AdjustImgInst("width", this._DL1[6], this._DN1)
                    AdjustImgInst("height", this._DL1[6], this._DN1)
                    fadeImageTo(this._DL1[6], 0, 1.1, Easing.quadOut)
                    moveImageTo(this._DL1[6], 564, 61, 1, Easing.expoInOut)
            elif this._DL1[4] == 2 and this._DL1[1] == 0:
                this._DN1 = 5 * this._DL1[5]
                AdjustImgInst("width", this._DL1[6], this._DN1)
                AdjustImgInst("height", this._DL1[6], this._DN1)
                fadeImageTo(this._DL1[6], 0, 1.1, Easing.linear)
                moveImageTo(
                    this._DL1[6], this._DL1[2]
                    + 60 * Math.cos(0.01745329251994278 * this._DL1[0]), this._DL1[3]
                    + 60 * Math.sin(0.01745329251994278
                      * this._DL1[0]), 1, Easing.expoOut
                )
        this._DN1 = 0
        for n in range(len(this._GenINFO[80])):
            this._DL1 = this._GenINFO[80][floor(n - this._DN1)]
            this._DL1[1] += 0.4
            if this._DL1[1] > 120:
                if len(this._DL1) > 6:
                    removeImage(this._DL1[6])
                if this._DL1[4] == 4 and this._DL1[5] > save.Gaming[8]:
                    save.Gaming[8] = this._DL1[5]
                    if Thingies("LegendPTS_bonus", 35, 0) < 1:
                        save.OptionsListAccount[192] = 0
                this._GenINFO[80].splice(floor(n - this._DN1), 1)
                this._DN1 += 1
        this._DL1 = []
```

**Uses:** `AdjustImgInst`, `Thingies`, `Trigg`, `_customEvent_Divinity`, `_customEvent_Sailing`, `doOnUpdate`, `set_alpha`, `splice`, `tween`  
**Reads:** `CurrentMap`, `CustomLists`, `Divinity`, `ExpType`, `Gaming`, `MenuType2`, `OptionsListAccount`  

### _event_Gaming

**Inputs:** `e`

**Tables:** `Spelunky[15]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 45 and this._UIinventory13On[37] == 0:
        save.ExpType = 15
        this._GenINFO[213] = save.OptionsListAccount[534]
        this._GenINFO[52] = 0
        this._GenINFO[53] = -1
        this._GenINFO[55] = -1
        this._GenINFO[36] = -1
        this._TRIGGEREDtext = "fi"
        this._customEvent_W5stuffzz()
    elif save.MenuType2 == 45 and this._UIinventory13On[37] == 1:
        if this._GenINFO[46] != -1
            and DistanceEqn(this._GenINFO[44], this._GenINFO[45], getMouseX(), getMouseY()) > 5:
            this._GenINFO[42] = this._GenINFO[46]
        this._GenINFO[206] += 0.0017
        this._DN1 = 1
        if this._GenINFO[36] == 4:
            this._DN1 = 0
            for index in range(floor(GamingStatType("TotalSelectorSlots", 0, 0))):
                if save.Spelunk[10][index] >= 0:
                    this._DN1 = 1
                    break
        if this._GenINFO[206] >= 0.4
            and this._DN1 == 0
            and save.OptionsListAccount[411] == 1:
            this._GenINFO[206] = 0
        if this._GenINFO[206] >= len(CustomLists.Spelunky[15]):
            this._GenINFO[206] = 1
        this._TRIGGEREDtext = "i0"
        this._customEvent_W5stuffzz()
        if this._GenINFO[57] != -1 and this._GenINFO[57] != 3:
            e = 0
            while e < 2:
                s = e
                e += 1
                if s == 0:
                    this._GenINFO[63][0] = max(-8, min(8, this._GenINFO[63][0]
                      + this._GenINFO[61][2] / 18))
                    this._DN7 = this._GenINFO[63][0]
                    this._DN1 = 5 * this._DN7
                    if this._GenINFO[63][0] > 0 and this._GenINFO[57] == 0:
                        this._GenINFO[57] = 1
                        this._GenINFO[60] = 2.25
                else:
                    if this._GenINFO[56][1] < 370:
                        if this._GenINFO[64] == 1
                            and (this._GenINFO[59] < 123 or this._GenINFO[59] > 237)
                            and this._GenINFO[56][1] < 250:
                            this._DN1 = 2 * floor((this._GenINFO[68]
                              - this._GenINFO[58][1])
                              / 1000) + 1
                            this._GenINFO[63][1] = max(-3, min(3, this._GenINFO[63][1]
                              + this._DN1 / 30))
                        else:
                            this._DN1 = if this._GenINFO[57] == 2 then 2
                              * floor((380 - this._GenINFO[58][1])
                              / 1000) + 1 else 2 * floor((this._GenINFO[56][0]
                              - this._GenINFO[58][1])
                              / 1000) + 1
                            this._GenINFO[63][1] = max(-3, min(3, this._GenINFO[63][1]
                              + this._DN1 / 24))
                    this._DN7 = this._DN1 * (0.03
                      + 0.1 * this._GenINFO[65]
                      / (this._GenINFO[65] + 12))
                      + this._GenINFO[63][1]
                    if this._GenINFO[59] < 124 or this._GenINFO[59] > 236:
                        this._DN2 = 0.9 - 0.8 * this._GenINFO[65]
                          / (this._GenINFO[65] + 6)
                        this._DN3 = 1.05 + 0.4
                          * this._GenINFO[65] / (this._GenINFO[65] + 6)
                        this._DN7 *= this._DN3
                          + (this._DN2 - this._DN3)
                          * max(0, min(1, (this._GenINFO[56][1] - 20) / 340))
                    if this._GenINFO[64] == 0:
                        this._DN7 *= 0.92
                    this._DN1 = this._DN7 * (1.4
                      + 7 * this._GenINFO[65]
                      / (this._GenINFO[65] + 8))
                if this._GenINFO[58][s] + this._DN1 < 93
                    or this._GenINFO[58][s] + this._DN1 > 667:
                    this._GenINFO[63][s] = -1 * this._GenINFO[63][s]
                this._GenINFO[58][s] = max(93, min(667, this._GenINFO[58][s]
                  + this._DN1))
                setXForImage(this._UIinventory13[43][s], this._GenINFO[58][s] - 61)
                this._GenINFO[63][s] = 0.958 * this._GenINFO[63][s]
                if s == 0 and this._GenINFO[61][1] == 0 and this._GenINFO[61][0] == 0:
                    this._GenINFO[63][0] = 0.75 * this._GenINFO[63][0]
                if abs(this._GenINFO[63][s]) < 0.05
                    and s == 0
                    and this._GenINFO[61][2] == 0:
                    this._GenINFO[63][s] = 0
            this._GenINFO[56][0] += this._GenINFO[60]
              * Math.sin(0.01745329251994278 * this._GenINFO[59])
            this._GenINFO[56][1] += this._GenINFO[60]
              * Math.cos(0.01745329251994278 * this._GenINFO[59])
            if this._GenINFO[56][0] < 43 or this._GenINFO[56][0] > 717:
                if this._GenINFO[56][0] < 43:
                    this._GenINFO[56][0] = 44
                else:
                    this._GenINFO[56][0] = 716
                this._GenINFO[59] = round(360 - this._GenINFO[59])
                this._GenINFO[66] += GamingStatType("PongScore", 1, 0)
            if this._GenINFO[57] != 2 and this._GenINFO[57] != 3:
                if this._GenINFO[56][1] < 75:
                    if this._GenINFO[56][1] < 54:
                        this._GenINFO[66] += GamingStatType("PongScore", 2, 0)
                        this._GenINFO[65] += 1
                        this._GenINFO[57] = 2
                        this._GenINFO[60] = 0
                        this._GenINFO[64] = 0
                        this._GenINFO[62] = max(1, this._GenINFO[62]
                          - (10 - min(7, this._GenINFO[66])))
                        fadeImageTo(this._UIinventory13[42], 0, 0.5, Easing.linear)
                        runLater(800, this.actor):
                            this._GenINFO[57] = 1
                            this._UIinventory13[42].set_alpha(1)
                            this._DL1 = []
                            this._DL1.push(379)
                            this._DL1.push(227)
                            this._GenINFO[56] = this._DL1
                            if randomInt(1, 2) == 2:
                                this._GenINFO[59] = randomInt(330, 359)
                            else:
                                this._GenINFO[59] = randomInt(0, 30)
                            this._GenINFO[60] = 2.25
                        this._DL1 = []
                        this._DL1.push(0)
                        this._DL1.push(0)
                        this._DL1.push(max(68, min(700, this._GenINFO[56][0])))
                        this._DL1.push(this._GenINFO[56][1])
                        this._DL1.push(8)
                        this._DL1.push(0)
                        this._DL1.push(addImgInst("goal.png"))
                        GrowImgInstREAL(this._DL1[6], 0, 0, 0.5, "OriginBotMidCenter")
                        GrowImgInstREAL(this._DL1[6], 1, 1, 1, "RepositionImgInst_BotMidCenter")
                        attachImageToActor(this._DL1[6], this.actor, floor(this._DL1[2]), floor(this._DL1[3]), 1)
                        this._GenINFO[39].push(this._DL1)
                        for index2 in range(7):
                            this._DL1 = []
                            this._DL1.push(3.3 + 0.31 * index2)
                            this._DL1.push(0)
                            this._DL1.push(max(68, min(700, this._GenINFO[56][0])))
                            this._DL1.push(this._GenINFO[56][1])
                            this._DL1.push(9)
                            this._DL1.push(randomInt(-18, 18))
                            this._DL1.push(addImgInst("PongBall.png"))
                            attachImageToActor(this._DL1[6], this.actor, floor(this._DL1[2]), floor(this._DL1[3]), 1)
                            this._GenINFO[39].push(this._DL1)
                    elif this._GenINFO[64] == 1
                        and abs(this._GenINFO[56][0] - this._GenINFO[58][1]) < 74:
                        this._DN1 = this._GenINFO[59]
                        this._DN2 = 57.29577951308402
                          * Math.atan2(4 - this._GenINFO[56][1], this._GenINFO[58][1]
                          - this._GenINFO[56][0])
                        this._DN2 = 270 - this._DN2
                        this._DN2 -= 360 * floor(this._DN2 / 360)
                        this._DN3 = 2 * this._DN2 - this._DN1 - 180
                        this._DN3 -= 360 * floor(this._DN3 / 360)
                        this._DN3 = if this._DN3 < 180 then min(72, this._DN3) else max(288, this._DN3)
                        this._GenINFO[59] = this._DN3
                        this._GenINFO[62] += 1
                        this._GenINFO[60] = 2.3
                          + min(15, 9 + 0.5 * this._GenINFO[65])
                          * (20 + this._GenINFO[62])
                          / (this._GenINFO[62] + 100)
                        this._GenINFO[64] = 0
                        if this._DN3 < 50:
                            this._GenINFO[60] *= (1 - 0.007 * (50 - this._DN3))
                        if this._DN3 > 310:
                            this._GenINFO[60] *= (1 - 0.007 * (this._DN3 - 310))
                elif this._GenINFO[56][1] > 406:
                    if this._GenINFO[56][1] > 429:
                        this._GenINFO[57] = 3
                        if this._GenINFO[66] >= 25000:
                            Reg_ach_add_status(295, 11)
                        elif this._GenINFO[66] == 0:
                            Reg_ach_add_status(307, 11)
                        if this._GenINFO[66] > save.Gaming[10]:
                            save.Gaming[10] = this._GenINFO[66]
                        runLater(2000, this.actor):
                            fadeImageTo(this._UIinventory13[42], 0, 1, Easing.expoIn)
                            fadeImageTo(this._UIinventory13[43][0], 0, 1, Easing.expoIn)
                            fadeImageTo(this._UIinventory13[43][1], 0, 1, Easing.expoIn)
                        runLater(3000, this.actor) given e:
                            this._GenINFO[57] = -1
                            if this._UIinventory13On[42] == 1:
                                removeImage(this._UIinventory13[42])
                                this._UIinventory13On[42] = 0
                                if this._UIinventory13On[43][0] == 1:
                                    removeImage(this._UIinventory13[43][0])
                                    this._UIinventory13On[43][0] = 0
                                if this._UIinventory13On[43][1] == 1:
                                    removeImage(this._UIinventory13[43][1])
                                    this._UIinventory13On[43][1] = 0
                            for index3 in range(40):
                                fadeImageTo(this._UIinventory13[38][index3], 1, 1, Easing.expoIn)
                    elif this._GenINFO[64] == 0
                        and abs(this._GenINFO[56][0] - this._GenINFO[58][0]) < 76:
                        this._DN1 = this._GenINFO[59]
                        this._DN2 = 57.29577951308402
                          * Math.atan2(477 - this._GenINFO[56][1], this._GenINFO[58][0]
                          - this._GenINFO[56][0])
                        this._DN2 = 270 - this._DN2
                        this._DN2 -= 360 * floor(this._DN2 / 360)
                        this._DN3 = 2 * this._DN2 - this._DN1 - 180
                        this._DN3 -= 360 * floor(this._DN3 / 360)
                        this._GenINFO[59] = min(252, max(108, this._DN3))
                        this._GenINFO[62] += 1
                        this._GenINFO[60] = 1.9
                          + min(15, 9 + 0.5 * this._GenINFO[65])
                          * (20 + this._GenINFO[62])
                          / (this._GenINFO[62] + 100)
                        this._GenINFO[64] = 1
                        this._GenINFO[66] += GamingStatType("PongScore", 0, 0)
                        if this._GenINFO[59] < 180:
                            this._DN3 = 721 - (Math.tan(0.01745329251994278
                              * (180 - this._GenINFO[59]))
                              * (this._GenINFO[56][1]
                              - 53) - (718 - this._GenINFO[56][0]))
                        else:
                            this._DN3 = -1 * (Math.tan(0.01745329251994278
                              * (this._GenINFO[59] - 180))
                              * (this._GenINFO[56][1]
                              - 53) - (this._GenINFO[56][0]
                              - 42))
                        if this._DN3 < 0:
                            this._DN3 *= -1
                        if this._DN3 > 718:
                            this._DN3 = 718 - (this._DN3 - 718)
                        this._GenINFO[68] = this._DN3
                        if abs(180 - this._GenINFO[59]) < 7.5:
                            for index4 in range(5):
                                this._DL1 = []
                                this._DL1.push(randomFloatBetween(2.5, 3.8))
                                this._DL1.push(0)
                                this._DL1.push(this._GenINFO[56][0])
                                this._DL1.push(this._GenINFO[56][1])
                                this._DL1.push(10)
                                this._DL1.push(180 + randomInt(60, 75)
                                  * pow(-1, index4))
                                this._DL1.push(addImgInst("PongBall.png"))
                                attachImageToActor(this._DL1[6], this.actor, floor(this._DL1[2]), floor(this._DL1[3]), 1)
                                this._GenINFO[39].push(this._DL1)
            if isKeyPressed("left") or isMousePressed() and getMouseX() < 378:
                if this._GenINFO[61][0] == 0:
                    this._GenINFO[61][0] = 1
                    this._GenINFO[61][2] = -1
                    this._GenINFO[63][0] -= 0.15
            elif (isKeyReleased("left") or isMouseReleased() and getMouseX() < 378)
                and this._GenINFO[61][0] == 1:
                this._GenINFO[61][0] = 0
                this._GenINFO[61][2] = if this._GenINFO[61][1] == 0 then 0 else 1
            if isKeyPressed("right") or isMousePressed() and getMouseX() >= 378:
                if this._GenINFO[61][1] == 0:
                    this._GenINFO[61][1] = 1
                    this._GenINFO[61][2] = 1
                    this._GenINFO[63][0] += 0.15
            elif (isKeyReleased("right") or isMouseReleased() and getMouseX() >= 378)
                and this._GenINFO[61][1] == 1:
                this._GenINFO[61][1] = 0
                this._GenINFO[61][2] = if this._GenINFO[61][0] == 0 then 0 else -1
            setXForImage(this._UIinventory13[42], this._GenINFO[56][0] - 11)
            setYForImage(this._UIinventory13[42], max(52, min(431, this._GenINFO[56][1]))
              - 11)
        if this._GenINFO[36] == -1
            and this._GenINFO[53] == -1
            and this._GenINFO[57] == -1
            and this._GenINFO[70] == 0:
            this._GenINFO[171] += 1
            if this._GenINFO[171] > 95:
                this._GenINFO[171] = 0
                this._DN1 = floor(pow(save.GamingSprout[26][1] / 3600, 0.44))
                if this._DN1 > 0:
                    e = 0
                    while e < floor(min(10, this._DN1)):
                        s = [e++]
                        runLater(100 * s[0], this.actor) with e = s:
                            if save.MenuType2 == 45
                                and this._UIinventory13On[37] == 1
                                and this._GenINFO[36] == -1
                                and this._GenINFO[53] == -1
                                and this._GenINFO[57] == -1
                                and this._GenINFO[70] == 0:
                                this._DL1 = []
                                this._DL1.push(2.5 + 0.31 * e[0])
                                this._DL1.push(0)
                                this._DL1.push(save.GamingSprout[26][4]
                                  + randomInt(-15, 25))
                                this._DL1.push(save.GamingSprout[26][5]
                                  + randomInt(-20, -5))
                                this._DL1.push(11)
                                this._DL1.push(randomInt(-18, 18))
                                this._DL1.push(addImgInst("Gicon93.png"))
                                attachImageToActor(this._DL1[6], this.actor, floor(this._DL1[2]), floor(this._DL1[3]), 1)
                                this._GenINFO[39].push(this._DL1)
        if this._UIinventory13On[38][27] == 1 and this._GenINFO[43][2] == 0:
            this._GenINFO[48][2] -= 1
            this._GenINFO[48][3] -= 1
            if save.GamingSprout[27][4] < 70 or save.GamingSprout[27][4] > 660:
                this._GenINFO[48][0] = -1 * this._GenINFO[48][0]
                GrowImgInstREAL(this._UIinventory13[38][27], 100
                  * round(2 * floor(this._GenINFO[48][0]) + 1), 100, 0.1, "none")
                save.GamingSprout[27][4] = min(658, max(72, save.GamingSprout[27][4]))
            if save.GamingSprout[27][5] < 60 or save.GamingSprout[27][5] > 390:
                this._GenINFO[48][1] = -1 * this._GenINFO[48][1]
                save.GamingSprout[27][5] = min(388, max(62, save.GamingSprout[27][5]))
            save.GamingSprout[27][4] += this._GenINFO[48][0] / 10
            save.GamingSprout[27][5] += this._GenINFO[48][1] / 10
            setXForImage(
                this._UIinventory13[38][27],
                save.GamingSprout[27][4] - 23
            )
            setYForImage(
                this._UIinventory13[38][27],
                save.GamingSprout[27][5] - 28
            )
            if this._GenINFO[48][2] < 0:
                this._GenINFO[48][2] = randomInt(500, 1300)
                if randomInt(1, 3) == 3:
                    this._GenINFO[48][0] = 0
                    this._GenINFO[48][1] = 0
                else:
                    if this._GenINFO[48][0] == 0:
                        this._GenINFO[48][0] = randomFloatBetween(0.6, 1)
                        this._GenINFO[48][1] = randomFloatBetween(-0.3, 0.3)
                    if randomInt(1, 2) == 2:
                        this._GenINFO[48][0] = -1 * this._GenINFO[48][0]
                    GrowImgInstREAL(this._UIinventory13[38][27], 100
                      * round(2 * floor(this._GenINFO[48][0]) + 1), 100, 0.1, "none")
                this._GenINFO[48][3] = -99
            if this._GenINFO[48][3] < 0
                and this._GenINFO[57] == -1
                and this._GenINFO[43][2] == 0:
                if this._GenINFO[48][0] == 0:
                    spinImageTo(this._UIinventory13[38][27], 0, 0.5, Easing.linear)
                    GrowImgInstREAL(this._UIinventory13[38][27], 108, 92, 1, "Normal Out")
                    runLater(1000, this.actor):
                        if this._GenINFO[48][0] == 0 and this._GenINFO[43][2] == 0:
                            GrowImgInstREAL(this._UIinventory13[38][27], 92, 108, 1, "Normal Out")
                else:
                    AdjustImgInst("width", this._UIinventory13[38][27], 100
                      * round(2 * floor(this._GenINFO[48][0]) + 1))
                    AdjustImgInst("height", this._UIinventory13[38][27], 100)
                    if this._GenINFO[48][0] != 0 and this._GenINFO[43][2] == 0:
                        spinImageTo(this._UIinventory13[38][27], 14, 0.5, Easing.linear)
                        runLater(500, this.actor) given e:
                            if this._GenINFO[48][0] != 0 and this._GenINFO[43][2] == 0:
                                spinImageTo(this._UIinventory13[38][27], -14, 0.5, Easing.linear)
                                runLater(500, this.actor) given e:
                                    if this._GenINFO[48][0] != 0
                                        and this._GenINFO[43][2] == 0:
                                        spinImageTo(this._UIinventory13[38][27], 14, 0.5, Easing.linear)
                                        runLater(500, this.actor):
                                            if this._GenINFO[48][0] != 0
                                                and this._GenINFO[43][2] == 0:
                                                spinImageTo(this._UIinventory13[38][27], -14, 0.5, Easing.linear)
                this._GenINFO[48][3] = 185
    elif save.MenuType2 != 45 and this._UIinventory13On[37] == 1:
        save.ExpType = getValueForScene(
            save.SceneEvents_n, "_DefaultExpType"
        )
        this._TRIGGEREDtext = "e"
        this._customEvent_W5stuffzz()
    if this._GenINFO[37] > 0:
        if str(save.Number2Letter[8]) in str(save.Gaming[6]):
            save.Gaming[14] += GamingStatType("RatCurrencyGain", 0, 0)
              * (this._GenINFO[37] / 3600)
        if len(this._GenINFO[47]) == 0:
            e = 0
            while e < 10:
                s = e
                e += 1
                if not (s in (3, 4, 7, 8, 9) or s == 5 and this._GenINFO[72] == 1):
                    save.GamingSprout[25 + s][1] = this._GenINFO[37]
                      + save.GamingSprout[25 + s][1]
            if len(this._GenINFO[47]) == 0
                and this._GenINFO[50] == 0
                and this._GenINFO[37] > 60:
                this._DL1 = []
                this._DL1.push(this._GenINFO[37])
                this._DL1.push(0)
                this._DL1.push(40)
                this._DL1.push(40)
                this._DL1.push(6)
                this._GenINFO[39].push(this._DL1)
        for s in range(floor(GamingStatType("SproutCapacity", 0, 0))): # walks save.GamingSprout[0..floor(GamingStatType("SproutCapacity", 0, 0)) - 1]
            if s not in this._GenINFO[47]:
                this._DN1 = this._GenINFO[37]
                this._DN2 = 0
                this._DRI = s
                if save.GamingSprout[s][0] == 1:
                    if save.GamingSprout[s][1] == 0:
                        this._DN3 = 1
                        r = 0
                        while r < 250 and (r++, this._DN3 == 1):
                            this._DN3 = 0
                            save.GamingSprout[floor(this._DRI)][4] = randomInt(65, 640)
                            save.GamingSprout[floor(this._DRI)][5] = randomInt(70, 390)
                            for o in range(25):
                                if save.GamingSprout[o][1] > 0
                                    and o != this._DRI
                                    and DistanceEqn(save.GamingSprout[floor(this._DRI)][4], save.GamingSprout[floor(this._DRI)][5], save.GamingSprout[o][4], save.GamingSprout[o][5]) < 70:
                                    this._DN3 = 1
                                    break
                            for o in range(9):
                                if save.GamingSprout[o + 25][0] > 0
                                    and DistanceEqn(save.GamingSprout[floor(this._DRI)][4], save.GamingSprout[floor(this._DRI)][5], save.GamingSprout[o + 25][4], save.GamingSprout[o + 25][5]) < 70:
                                    this._DN3 = 1
                                    break
                    while this._DN1 > 0:
                        if save.GamingSprout[floor(this._DRI)][3] >= GamingStatType("SproutMaxEvo", 0, 0):
                            this._DN1 = -1
                        elif this._DN1 > GamingStatType("SproutGrowthTime", 0, 0) * (1 / GamingStatType("SproutGrowthCHANCE", this._DRI, 0)) * 2:
                            this._DN1 -= GamingStatType("SproutGrowthTime", 0, 0)
                                * (1 / GamingStatType("SproutGrowthCHANCE", this._DRI, 0))
                                  * randomFloatBetween(0.6, 1.4)
                            save.GamingSprout[floor(this._DRI)][3] += 1
                            save.GamingSprout[28][1] += 1
                        else:
                            this._DN2 = GamingStatType("SproutGrowthTime", 0, 0)
                                * (1 / GamingStatType("SproutGrowthCHANCE", this._DRI, 0))
                                  * randomFloatBetween(0.4, 1.5)
                            if GamingStatType("SproutGrowthCHANCE", this._DRI, 0) >= 0.999
                                and save.GamingSprout[floor(this._DRI)][3] == -1:
                                if randomFloat() < this._DN1 / (GamingStatType("SproutGrowthTime", 0, 0) * (1 / GamingStatType("SproutGrowthCHANCE", -1, 0))):
                                    save.GamingSprout[floor(this._DRI)][3] = 0
                            elif GamingStatType("SproutGrowthCHANCE", this._DRI, 0) == 1:
                                if randomFloat() < this._DN1 / GamingStatType("SproutGrowthTime", 0, 0):
                                    save.GamingSprout[floor(this._DRI)][3] += 1
                                    if str(save.Number2Letter[3]) in str(save.Gaming[6]):
                                        save.GamingSprout[28][1] += 1
                            elif randomFloat() > pow(max(0, 1 - GamingStatType("SproutGrowthCHANCE", this._DRI, 0)), this._DN1 / GamingStatType("SproutGrowthTime", 0, 0)):
                                save.GamingSprout[floor(this._DRI)][3] += 1
                                if str(save.Number2Letter[3]) in str(save.Gaming[6]):
                                    save.GamingSprout[28][1] += 1
                            this._DN1 -= this._DN2
                        if save.GamingSprout[s][1] == 0
                            and save.GamingSprout[s][3] > -0.5:
                            save.GamingSprout[floor(this._DRI)][1] = 1
                            r = 0
                            while r < floor(save.Gaming[4]):
                                o = r
                                r += 1
                                if o != 7 or this._GenINFO[49] != 1:
                                    if not (o >= 4 and this._GenINFO[50] == 1):
                                        if randomFloat() < 0.32 * pow(0.61, o) * (1 + floor(o / 7) * Minehead("BonusQTY", 17, 0) / 100):
                                            save.GamingSprout[floor(this._DRI)][1] = 2
                                              + o
                            if str(save.Number2Letter[8]) in str(save.Gaming[6])
                                and save.GamingSprout[floor(this._DRI)][1] > 2
                                and randomFloat() < 0.04:
                                save.GamingSprout[floor(this._DRI)][1] = 10
                            save.GamingSprout[floor(this._DRI)][2] = -1
                            if save.OptionsListAccount[411] == 1:
                                this._DN1 = 0
                                for index5 in range(floor(GamingStatType("TotalSelectorSlots", 0, 0))):
                                    if save.Spelunk[10][index5] != -1:
                                        this._DN1 = 1
                                if this._DN1 == 1:
                                    while save.GamingSprout[floor(this._DRI)][2] == -1:
                                        save.GamingSprout[floor(this._DRI)][2] = save.Spelunk[10][randomInt(0, round(GamingStatType("TotalSelectorSlots", 0, 0)
                                          - 1))]
        len(this._GenINFO[47]) = 0
        this._GenINFO[49] = 0
        this._GenINFO[50] = 0
        this._GenINFO[37] = 0
        if this._UIinventory13On[37] == 1:
            this._TRIGGEREDtext = "i"
            this._customEvent_W5stuffzz()
```

**Uses:** `AdjustImgInst`, `DistanceEqn`, `GamingStatType`, `GrowImgInstREAL`, `Minehead`, `Reg_ach_add_status`, `_customEvent_W5stuffzz`, `addImgInst`, `push`, `set_alpha`  
**Reads:** `CustomLists`, `ExpType`, `Gaming`, `GamingSprout`, `MenuType2`, `Number2Letter`, `OptionsListAccount`, `SceneEvents_n`, `Spelunk`  

### _event_Sailing

**Inputs:** `e`

**Tables:** `IslandInfo[*][1]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 44 and this._UIinventory13On[0] == 0:
        this._TRIGGEREDtext = "gh"
        this._customEvent_Sailing()
        if this._GenINFO[18] == 1:
            this._TRIGGEREDtext = "np"
        else:
            this._TRIGGEREDtext = "b"
            this._customEvent_Sailing()
            this._TRIGGEREDtext = "f"
        this._customEvent_Sailing()
    elif save.MenuType2 != 44 and this._UIinventory13On[0] == 1:
        this._TRIGGEREDtext = if this._GenINFO[18] == 1 then "m" else "a"
        this._customEvent_Sailing()
        this._GenINFO[32] = -1
        this._TRIGGEREDtext = "r"
        this._customEvent_Sailing()
    if this._GenINFO[1] > -1:
        if this._UIinventory13On[3][0] == 1:
            setXForImage(
                this._UIinventory13[3][0], -15
                + getMouseX()
            )
            setYForImage(
                this._UIinventory13[3][0], -37
                + getMouseY()
            )
            setXForImage(
                this._UIinventory13[3][1], -23
                + getMouseX()
            )
            setYForImage(
                this._UIinventory13[3][1], -33
                + getMouseY()
            )
        if this._UIinventory13On[3][1] == 1:
            setXForImage(
                this._UIinventory13[3][0], -15
                + getMouseX()
            )
            setYForImage(
                this._UIinventory13[3][0], -37
                + getMouseY()
            )
            setXForImage(
                this._UIinventory13[3][1], -23
                + getMouseX()
            )
            setYForImage(
                this._UIinventory13[3][1], -33
                + getMouseY()
            )
    if len(this._GenINFO[17]) > 0:
        this._DN3 = 0
        for index in range(len(this._GenINFO[17])):
            this._DN4 = index - this._DN3
            if this._GenINFO[17][floor(this._DN4)][1] == 0:
                this._GenINFO[17][floor(this._DN4)][1] = 1
                this._DN6 = this._GenINFO[13][0]
                this._DN7 = this._GenINFO[13][1]
                if this._GenINFO[17][floor(this._DN4)][2] == 1:
                    attachImageToActor(this._GenINFO[17][floor(this._DN4)][0], this.actor, floor(this._DN6
                      + 75), floor(this._DN7 + 31), 1)
                    GrowImgInstREAL(this._GenINFO[17][floor(this._DN4)][0], 300, 300, 0.02, "non")
                else:
                    attachImageToActor(this._GenINFO[17][floor(this._DN4)][0], this.actor, floor(this._DN6
                      + 98), floor(this._DN7 + 47), 1)
                    GrowImgInstREAL(this._GenINFO[17][floor(this._DN4)][0], 200, 200, 0.18, "non")
                this._DN5 = randomInt(0, 360)
                if this._GenINFO[17][floor(this._DN4)][2] != 1:
                    moveImageBy(
                        this._GenINFO[17][floor(this._DN4)][0],
                        Math.sin(0.01745329251994278 * this._DN5)
                          * (40 + this._DN5 / 40),
                        Math.cos(0.01745329251994278 * this._DN5)
                          * (40 + this._DN5 / 40), 0.9, Easing.expoOut
                    )
            elif this._GenINFO[17][floor(this._DN4)][1] < 132
                and this._GenINFO[17][floor(this._DN4)][2] == -1
                or this._GenINFO[17][floor(this._DN4)][1] < 342
                and this._GenINFO[17][floor(this._DN4)][2] == 1:
                this._GenINFO[17][floor(this._DN4)][1] += 1
            elif this._GenINFO[17][floor(this._DN4)][1] < 999:
                this._GenINFO[17][floor(this._DN4)][1] = 1000
                if this._GenINFO[17][floor(this._DN4)][2] == 1:
                    fadeImageTo(this._GenINFO[17][floor(this._DN4)][0], 0, 2.7, Easing.linear)
                else:
                    fadeImageTo(this._GenINFO[17][floor(this._DN4)][0], 0, 0.5, Easing.linear)
            elif this._GenINFO[17][floor(this._DN4)][1] < 1250:
                this._GenINFO[17][floor(this._DN4)][1] += 1
            else:
                removeImage(this._GenINFO[17][floor(this._DN4)][0])
                this._GenINFO[17].splice(floor(this._DN4), 1)
                this._DN3 += 1
    if save.NONdummies[0] != this._GenINFO[31]:
        this._customEvent_MouseScroll13()
    if save.CurrentMap == 200:
        if this._UIinventory13On[70] == 1:
            setYForImage(
                this._UIinventory13[70], 655 + 4
                * SinTime(0.5)
            )
        for n in range(len(save.Captains)):
            if save.Captains[n][4] >= Sailing("CaptainExpReq", n, 0):
                save.Captains[n][4] -= Sailing("CaptainExpReq", n, 0)
                save.Captains[n][3] = round(save.Captains[n][3] + 1)
        for n in range(20): # walks save.Boats[0..19]
            if save.Boats[n][1] != -1
                and save.Boats[n][4] > Sailing("IslandDistance", save.Boats[n][1], 0):
                if save.Boats[n][2] == 1:
                    if save.Sailing[0][floor(save.Boats[n][1])] >= 0
                        and Sailing("IslandDistance", save.Boats[n][1], 0) + save.Sailing[0][floor(save.Boats[n][1])] >= 0:
                        save.Sailing[0][floor(save.Boats[n][1])] = Sailing("CloudDiscoverBonus", n, 0)
                            * Sailing("IslandDistance", save.Boats[n][1], 0)
                              + save.Sailing[0][floor(save.Boats[n][1])]
                else:
                    TaskProgress(
                        4, 0, "add",
                        CustomLists.IslandInfo[floor(save.Boats[n][1])][1]
                    )
                    this._DN1 = save.Boats[n][0]
                    save.Captains[floor(this._DN1)][4] += Sailing("CaptainEXPgain", save.Boats[n][1], 0)
                    giveEXP(
                        13,
                        Sailing(
                            "CaptainEXPgain",
                            save.Boats[n][1], 0
                        )
                        * min(1, Sailing("SailingExpMulti", 0, 0))
                    )
                    if len(save.SailChests) < Sailing("MaxChests", 0, 0):
                        AddChest(n, 1, 0)
                    else:
                        save.Boats[n][2] = round(200 + save.Boats[n][1]) / 100
                        save.Boats[n][1] = -1
                save.Boats[n][4] = 0
                if this._UIinventory13On[0] == 1:
                    this._TRIGGEREDtext = "c" + n
                    this._customEvent_Sailing()
```

**Uses:** `AddChest`, `GrowImgInstREAL`, `Sailing`, `SinTime`, `TaskProgress`, `_customEvent_MouseScroll13`, `_customEvent_Sailing`, `giveEXP`, `splice`  
**Reads:** `Boats`, `Captains`, `CurrentMap`, `CustomLists`, `MenuType2`, `NONdummies`, `SailChests`, `Sailing`  

### _event_press

**Tables:** `IslandInfo[*][5]`, `IslandInfo[*][7]`, `IslandInfobox[*]`, `IslandInfobox[*][0]`, `IslandInfobox[*][1]`, `SailingMapPaths[*]`, `SailingMapPaths[*][*][0]`, `SailingMapPaths[*][*][1]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 47:
        if IsXYmouseWithinBounds(this._GenINFO[94] + 735, this._GenINFO[94] + 786, this._GenINFO[95] + 97, this._GenINFO[95] + 460) == 1:
            this._GenINFO[93] = 1
    elif save.MenuType2 == 49:
        if IsXYmouseWithinBounds(797, 820, 72, 442) == 1:
            this._GenINFO[119] = 1
    elif save.MenuType2 == 45:
        if this._GenINFO[36] == -1
            and this._UIinventory13On[37] == 1
            and this._GenINFO[53] == -1
            and this._GenINFO[57] == -1:
            for index in range(10): # walks save.Number2Letter[0..9], save.GamingSprout[25..34]
                if str(save.Number2Letter[index]) in str(save.Gaming[6])
                    and IsXYmouseWithinBounds(save.GamingSprout[25 + index][4] - 18, save.GamingSprout[25 + index][4] + 61, save.GamingSprout[25 + index][5] + -18, save.GamingSprout[25 + index][5] + 45) == 1
                    and this._GenINFO[43][index] == 0
                    and index != 2
                    and index != 999:
                    this._GenINFO[44] = getMouseX()
                    this._GenINFO[45] = getMouseY()
                    this._GenINFO[46] = index
    else:
        if this._UIinventory13On[0] == 1 and this._GenINFO[32] == -1:
            this._DN1 = 999
            this._DN3 = -1
            if this._GenINFO[88] == 1:
                for index2 in range(len(this._UIinventory13On[2])): # walks save.Boats[0..len(this._UIinventory13On[2]) - 1]
                    if save.Boats[index2][1] > -0.5
                        and this._UIinventory13On[2][index2] == 1:
                        this._DN2 = DistanceEqn(
                            getMouseX(), getMouseY(), this._UIinventory13[2][index2].get_x()
                              / Engine.SCALE
                            + 15, this._UIinventory13[2][index2].get_y()
                              / Engine.SCALE + 27
                        )
                        if this._DN2 < this._DN1 and this._DN2 < 29:
                            this._DN1 = this._DN2
                            this._DN3 = index2
                if this._DN3 > -0.5:
                    save.Boats[floor(this._DN3)][1] = -1
                    save.Boats[floor(this._DN3)][2] = -1
                    save.Boats[floor(this._DN3)][4] = 0
                    this._GenINFO[9][floor(this._DN3)] = "999"
                    this._TRIGGEREDtext = "c" + this._DN3
                    this._customEvent_Sailing()
            else:
                for t in range(len(this._UIinventory13On[2])): # walks save.Boats[0..len(this._UIinventory13On[2]) - 1]
                    if save.Boats[t][0] > -0.5
                        and save.Boats[t][1] == -1
                        and this._UIinventory13On[2][t] == 1:
                        this._DN2 = DistanceEqn(
                            getMouseX(), getMouseY(), this._UIinventory13[2][t].get_x()
                              / Engine.SCALE
                            + 15, this._UIinventory13[2][t].get_y() / Engine.SCALE + 27
                        )
                        if this._DN2 < this._DN1 and this._DN2 < 26:
                            this._DN1 = this._DN2
                            this._DN3 = t
                            if save.Boats[t][2] >= 2 and save.Boats[t][2] <= 2.25:
                                this._DN3 = -13.5
                if this._DN3 == -13.5:
                    save.PopupType = 156
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40),
                        getMouseX(),
                        getMouseY(), 0
                    )
                elif this._DN3 > -0.5:
                    this._GenINFO[1] = this._DN3
                    this._DummyActor = this._GenINFO[5]
                    this._DummyActor.setAnimation("Captain")
                    this._DummyActor.setCurrentFrame(floor(18
                      * save.Captains[floor(save.Boats[floor(this._DN3)][0])][0]))
                    this._UIinventory13[3][0] = imginstACTOR(getImageForActor(this._DummyActor).clone())
                    AdjustImgInst("width", this._UIinventory13[3][0], round(100
                      / Engine.SCALE))
                    AdjustImgInst("height", this._UIinventory13[3][0], round(100
                      / Engine.SCALE))
                    this._DummyActor.setAnimation("CaptBoat")
                    this._DummyActor.setCurrentFrame(floor(Sailing("BoatFrame", this._DN3, 0)))
                    this._UIinventory13[3][1] = imginstACTOR(getImageForActor(this._DummyActor).clone())
                    AdjustImgInst("width", this._UIinventory13[3][1], round(100
                      / Engine.SCALE))
                    AdjustImgInst("height", this._UIinventory13[3][1], round(100
                      / Engine.SCALE))
                    this._DummyActor.setAnimation("Nothing")
                    this._DN1 = getMouseX() - 23
                    this._DN2 = getMouseY() - 33
                    if this._UIinventory13On[3][0] == 0
                        and this._UIinventory13On[3][1] == 0:
                        attachImageToActor(this._UIinventory13[3][0], this.actor, floor(this._DN1
                          + 8), floor(this._DN2 - 4), 1)
                        attachImageToActor(this._UIinventory13[3][1], this.actor, floor(this._DN1), floor(this._DN2), 1)
                        this._UIinventory13[3][0].set_alpha(0.5)
                        this._UIinventory13[3][1].set_alpha(0.5)
                        this._UIinventory13On[3][0] = 1
                        this._UIinventory13On[3][1] = 1
                    for t in range(len(save.Sailing[0])):
                        if save.Sailing[0][t] == -1
                            and this._UIinventory13On[4][t] == 0:
                            this._DN1 = len(CustomLists.SailingMapPaths[t]) - 1
                            attachImageToActor(
                                this._UIinventory13[4][t], this.actor,
                                round(-20 + CustomLists.SailingMapPaths[t][floor(this._DN1)][0]),
                                round(-15 + CustomLists.SailingMapPaths[t][floor(this._DN1)][1]), 1
                            )
                            this._UIinventory13On[4][t] = 1
                    for t in range(len(this._GenINFO[10])):
                        if this._GenINFO[10][t] == 1
                            and save.Sailing[0][t] >= 0
                            and not (save.Sailing[0][t] >= CustomLists.IslandInfo[t][5])
                            and this._UIinventory13On[10][t] == 0:
                            this._DN1 = t
                            attachImageToActor(
                                this._UIinventory13[10][t], this.actor,
                                round(18 + str(CustomLists.IslandInfo[floor(this._DN1)][7]).split(",")[0]),
                                round(str(CustomLists.IslandInfo[floor(this._DN1)][7]).split(",")[1]
                                  - 8), 1
                            )
                            this._UIinventory13On[10][t] = 1
        if this._UIinventory13On[14] == 1:
            if IsXYmouseWithinBounds(this._GenINFO[12][0] + 185, this._GenINFO[12][0] + 220, this._GenINFO[12][1] + 41, this._GenINFO[12][1] + 220) == 1:
                this._GenINFO[16] = 1
                this._GenINFO[109] = 1
            elif IsXYmouseWithinBounds(this._GenINFO[12][0] + -15, this._GenINFO[12][0] + 182, this._GenINFO[12][1] + -15, this._GenINFO[12][1] + 23) == 1:
                this._GenINFO[12][2] = 1
                this._GenINFO[12][3] = this._GenINFO[12][0] - getMouseX()
                this._GenINFO[12][4] = this._GenINFO[12][1] - getMouseY()
                this._GenINFO[109] = 1
        if this._UIinventory13On[16] == 1:
            if IsXYmouseWithinBounds(this._GenINFO[13][0] + -15, this._GenINFO[13][0] + 182, this._GenINFO[13][1] + -15, this._GenINFO[13][1] + 23) == 1:
                if this._GenINFO[12][2] == 0:
                    this._GenINFO[13][2] = 1
                    this._GenINFO[12][3] = this._GenINFO[13][0] - getMouseX()
                    this._GenINFO[12][4] = this._GenINFO[13][1] - getMouseY()
            elif IsXYmouseWithinBounds(this._GenINFO[13][0] + 62, this._GenINFO[13][0] + 158, this._GenINFO[13][1] + 24, this._GenINFO[13][1] + 95) == 1:
                this._GenINFO[183] = 1
        if this._UIinventory13On[0] == 1 and this._GenINFO[18] == 1:
            if IsXYmouseWithinBounds(73, 882, 229, 255) == 1:
                this._GenINFO[21] = 1
            elif IsXYmouseWithinBounds(100, 859, 435, 460) == 1:
                this._GenINFO[25] = 1
        elif this._UIinventory13On[0] == 1
            and this._GenINFO[18] == 0
            and this._GenINFO[32] >= 0:
            this._DL1 = CustomLists.IslandInfobox[floor(this._GenINFO[32])]
            this._DN1 = this._DL1[0]
            this._DN2 = this._DL1[1]
            if IsXYmouseWithinBounds(this._DN1, this._DN1 + 205, this._DN2, this._DN2 + 165) == 0:
                this._GenINFO[32] = -1
                this._TRIGGEREDtext = "r"
                this._customEvent_Sailing()
```

**Uses:** `AdjustImgInst`, `DistanceEqn`, `IsXYmouseWithinBounds`, `Sailing`, `_customEvent_Sailing`, `clone`, `get_x`, `get_y`, `imginstACTOR`, `setAnimation`, `setCurrentFrame`, `set_alpha`, `split`  
**Reads:** `Boats`, `Captains`, `CustomLists`, `DummyNumber`, `Gaming`, `GamingSprout`, `MenuType2`, `Number2Letter`, `PopupType`, `Sailing`  

### _event_release

**Tables:** `ArtifactInfo`, `CloudsMap`, `CloudsMap[*][2]`, `IslandInfo`, `IslandInfo[*][5]`, `IslandInfo[*][7]`, `IslandInfobox[*]`, `IslandInfobox[*][0]`, `IslandInfobox[*][1]`, `IslandInfobox[*][2]`, `IslandInfobox[*][3]`, `IslandInfobox[*][4]`, `SailingMapPaths`, `SailingMapPaths[*]`, `SailingMapPaths[*][*][0]`, `SailingMapPaths[*][*][1]`

```python
if this.wrapper.enabled:
    if this._UIinventory13On[36][0] == 1:
        this._GenINFO[90] = -2
        this._TRIGGEREDtext = "x"
        this._customEvent_GardenETC()
    if this._UIinventory13On[0] == 1:
        if IsXYmouseWithinBounds(98, 203, 0, 42) == 1:
            if this._GenINFO[18] == 1:
                this._TRIGGEREDtext = "m"
                this._customEvent_Sailing()
                this._TRIGGEREDtext = "b"
                this._customEvent_Sailing()
                this._TRIGGEREDtext = "f"
                this._customEvent_Sailing()
                moveImageTo(this._UIinventory13[23][0], 100, 2, 0.5, Easing.expoOut)
                moveImageTo(this._UIinventory13[23][1], 204, 9, 0.5, Easing.expoOut)
                clearFiltersForImage(this._UIinventory13[23][0])
                setFilterForImage(
                    this._UIinventory13[23][1],
                    createBrightnessFilter(-25)
                )
                this._GenINFO[18] = 0
                this._GenINFO[88] = 0
        elif IsXYmouseWithinBounds(201, 305, 0, 42) == 1:
            if save.OptionsListAccount[124] < 100 and this._GenINFO[18] == 0:
                this._TRIGGEREDtext = "anp"
                this._customEvent_Sailing()
                moveImageTo(this._UIinventory13[23][0], 100, 9, 0.3, Easing.expoOut)
                moveImageTo(this._UIinventory13[23][1], 204, 2, 0.3, Easing.expoOut)
                clearFiltersForImage(this._UIinventory13[23][1])
                setFilterForImage(
                    this._UIinventory13[23][0],
                    createBrightnessFilter(-25)
                )
                this._GenINFO[18] = 1
                if this._GenINFO[32] >= 0:
                    this._DL1 = CustomLists.IslandInfobox[floor(this._GenINFO[32])]
                    this._DN1 = this._DL1[0]
                    this._DN2 = this._DL1[1]
                    if IsXYmouseWithinBounds(this._DN1, this._DN1 + 204, this._DN2, this._DN2 + 165) == 0:
                        this._GenINFO[32] = -1
                        this._TRIGGEREDtext = "r"
                        this._customEvent_Sailing()
        elif IsXYmouseWithinBounds(0, 960, 0, 39) == 1:
            if save.OptionsListAccount[124] < 100:
                save.MenuType2 = 0
        else:
            this._GenINFO[33] = 0
            if this._GenINFO[18] == 0:
                if save.OptionsListAccount[403] == 0
                    and IsXYmouseWithinBounds(652, 692, 43, 77) == 1:
                    save.OptionsListAccount[403] = 1
                if this._GenINFO[1] > -1:
                    this._GenINFO[33] = 1
                    if this._UIinventory13On[3][0] == 1:
                        removeImage(this._UIinventory13[3][0])
                        this._UIinventory13On[3][0] = 0
                    if this._UIinventory13On[3][1] == 1:
                        removeImage(this._UIinventory13[3][1])
                        this._UIinventory13On[3][1] = 0
                    for s in range(len(CustomLists.SailingMapPaths)):
                        this._DN1 = len(CustomLists.SailingMapPaths[s]) - 1
                        if DistanceEqn(CustomLists.SailingMapPaths[s][floor(this._DN1)][0], CustomLists.SailingMapPaths[s][floor(this._DN1)][1], getMouseX(), getMouseY()) < 30
                            and save.Sailing[0][s] == -1:
                            save.Boats[floor(this._GenINFO[1])][1] = s
                            save.Boats[floor(this._GenINFO[1])][2] = 0
                            this._GenINFO[7][this._GenINFO[7].indexOf(this._GenINFO[1])] = -1
                            this._TRIGGEREDtext = "c" + this._GenINFO[1]
                            this._customEvent_Sailing()
                            if this._GenINFO[211] == 1:
                                this._GenINFO[211] = 0
                                this._DN8 = s
                                for index in range(len(this._UIinventory13On[2])): # walks save.Boats[0..len(this._UIinventory13On[2]) - 1]
                                    if save.Boats[index][0] > -0.5
                                        and save.Boats[index][1] == -1
                                        and this._UIinventory13On[2][index] == 1:
                                        save.Boats[index][1] = this._DN8
                                        save.Boats[index][2] = 0
                                        this._GenINFO[7][this._GenINFO[7].indexOf(index)] = -1
                                        this._TRIGGEREDtext = "c" + index
                                        this._customEvent_Sailing()
                            this._GenINFO[33] = 1
                            break
                    for s in range(len(CustomLists.IslandInfo)):
                        this._DN1 = s
                        if DistanceEqn(36 + str(CustomLists.IslandInfo[floor(this._DN1)][7]).split(",")[0], 21 + str(CustomLists.IslandInfo[floor(this._DN1)][7]).split(",")[1], getMouseX(), getMouseY()) < 35
                            and save.Sailing[0][s] >= 0
                            and this._GenINFO[10][s] == 1:
                            save.Boats[floor(this._GenINFO[1])][1] = s
                            save.Boats[floor(this._GenINFO[1])][2] = 1
                            this._GenINFO[7][this._GenINFO[7].indexOf(this._GenINFO[1])] = -1
                            this._TRIGGEREDtext = "c" + this._GenINFO[1]
                            this._GenINFO[33] = 1
                            this._customEvent_Sailing()
                            if this._GenINFO[211] == 1:
                                this._GenINFO[211] = 0
                                this._DN8 = s
                                for index2 in range(len(this._UIinventory13On[2])): # walks save.Boats[0..len(this._UIinventory13On[2]) - 1]
                                    if save.Boats[index2][0] > -0.5
                                        and save.Boats[index2][1] == -1
                                        and this._UIinventory13On[2][index2] == 1:
                                        save.Boats[index2][1] = this._DN8
                                        save.Boats[index2][2] = 1
                                        this._GenINFO[7][this._GenINFO[7].indexOf(index2)] = -1
                                        this._TRIGGEREDtext = "c" + index2
                                        this._customEvent_Sailing()
                            break
                    for s in range(len(save.Sailing[0])):
                        if this._UIinventory13On[4][s] == 1:
                            removeImage(this._UIinventory13[4][s])
                            this._UIinventory13On[4][s] = 0
                    for s in range(len(this._UIinventory13On[10])):
                        if this._UIinventory13On[10][s] == 1:
                            removeImage(this._UIinventory13[10][s])
                            this._UIinventory13On[10][s] = 0
                    this._GenINFO[1] = -1
                for s in range(len(CustomLists.IslandInfo)):
                    if save.Sailing[0][s] >= CustomLists.IslandInfo[s][5]:
                        this._DN1 = s
                        this._DN2 = str(CustomLists.IslandInfo[s][7]).split(",")[0]
                        this._DN3 = str(CustomLists.IslandInfo[s][7]).split(",")[1]
                        if IsXYmouseWithinBounds(round(this._DN2 + -34), round(this._DN2 + 150), round(this._DN3 + -50), round(this._DN3 + 30)) == 1:
                            for temp in range(len(CustomLists.CloudsMap)):
                                if CustomLists.CloudsMap[temp][2] == this._DN1:
                                    moveImageBy(this._UIinventory13[11][temp], 50, 0, 2, Easing.quadOut)
                                    fadeImageTo(this._UIinventory13[11][temp], 0, 2, Easing.linear)
                                    save.Sailing[0][floor(this._DN1)] = -1
                            for temp in range(len(save.Boats)):
                                if save.Boats[temp][1] == this._DN1:
                                    save.Boats[temp][1] = -1
                                    save.Boats[temp][2] = -1
                                    save.Boats[temp][4] = 0
                            for index3 in range(20): # walks save.Boats[0..19]
                                if this._UIinventory13On[0] == 1
                                    and save.Boats[index3][3] > 0.5:
                                    this._TRIGGEREDtext = "c" + index3
                                    this._customEvent_Sailing()
                            this._TRIGGEREDtext = "ef"
                            this._customEvent_Sailing()
                            this._GenINFO[33] = 1
                            break
                if this._GenINFO[33] == 0 and getMouseX() >= 90:
                    if this._GenINFO[32] >= 0:
                        this._DL1 = CustomLists.IslandInfobox[floor(this._GenINFO[32])]
                        this._DN1 = this._DL1[0]
                        this._DN2 = this._DL1[1]
                        if IsXYmouseWithinBounds(this._DN1, this._DN1 + 204, this._DN2, this._DN2 + 160) == 1
                            and getMouseY() < 467:
                            if IsXYmouseWithinBounds(this._DN1 + 46, this._DN1 + 168, this._DN2 + 125, this._DN2 + 154) == 1:
                                this._GenINFO[90] = -1
                            this._DN3 = 0
                            for s in range(floor(this._GenINFO[32])):
                                this._DN3 += CustomLists.IslandInfobox[s][2]
                            for s in range(4):
                                if this._UIinventory13On[34][s] == 1
                                    and DistanceEqn(this._UIinventory13[34][s].get_x() / Engine.SCALE + 22, this._UIinventory13[34][s].get_y() / Engine.SCALE + 10, getMouseX(), getMouseY()) < 24:
                                    this._GenINFO[90] = round(this._DN3 + s)
                            if this._DL1[0] + 204 < 566:
                                this._GenINFO[89][0] = this._DL1[0] + 204
                            else:
                                this._GenINFO[89][0] = this._DL1[0] - 292
                            this._GenINFO[89][1] = max(45, min(251, this._DL1[1] - 29))
                            this._TRIGGEREDtext = "x"
                            this._customEvent_GardenETC()
                        else:
                            this._GenINFO[32] = -1
                    else:
                        for index4 in range(len(save.Sailing[0])):
                            if save.Sailing[0][index4] == -1:
                                this._DL1 = CustomLists.IslandInfobox[index4]
                                if DistanceEqn(getMouseX(), getMouseY(), this._DL1[3], this._DL1[4]) < 51:
                                    this._GenINFO[32] = index4
                                    break
                    this._TRIGGEREDtext = "r"
                    this._customEvent_Sailing()
                if IsXYmouseWithinBounds(24, 75, 38, 91) == 1:
                    if this._GenINFO[88] == 0:
                        this._GenINFO[88] = 1
                        this._GenINFO[211] = 0
                        this._GenINFO[212] = 0
                    else:
                        this._GenINFO[88] = 0
                elif IsXYmouseWithinBounds(11, 71, 175, 234) == 1:
                    if this._GenINFO[111] == 0:
                        this._GenINFO[111] = 1
                        for index5 in range(5):
                            this._DN4 = 5 + index5
                            for index6 in range(len(this._UIinventory13[floor(this._DN4)])):
                                if this._UIinventory13On[floor(this._DN4)][index6] == 1:
                                    this._UIinventory13[floor(this._DN4)][index6].set_alpha(0)
                    else:
                        this._GenINFO[111] = 0
                        for index7 in range(5):
                            this._DN4 = 5 + index7
                            for index8 in range(len(this._UIinventory13[floor(this._DN4)])):
                                if this._UIinventory13On[floor(this._DN4)][index8] == 1:
                                    this._UIinventory13[floor(this._DN4)][index8].set_alpha(1)
                elif IsXYmouseWithinBounds(17, 69, 246, 297) == 1:
                    if this._GenINFO[211] == 0:
                        this._GenINFO[211] = 1
                        this._GenINFO[212] = 0
                        this._GenINFO[88] = 0
                    else:
                        this._GenINFO[211] = 0
                if IsXYmouseWithinBounds(20, 75, 314, 365) == 1:
                    if this._GenINFO[212] == 0:
                        this._GenINFO[212] = 1
                        this._GenINFO[211] = 0
                        this._GenINFO[88] = 0
                    else:
                        this._GenINFO[212] = 0
                        for index9 in range(len(this._UIinventory13On[2])): # walks save.Boats[0..len(this._UIinventory13On[2]) - 1]
                            if save.Boats[index9][1] > -0.5
                                and this._UIinventory13On[2][index9] == 1:
                                this._DN3 = index9
                                if this._DN3 > -0.5:
                                    save.Boats[floor(this._DN3)][1] = -1
                                    save.Boats[floor(this._DN3)][2] = -1
                                    save.Boats[floor(this._DN3)][4] = 0
                                    this._GenINFO[9][floor(this._DN3)] = "999"
                                    this._TRIGGEREDtext = "c" + this._DN3
                                    this._customEvent_Sailing()
                else:
                    this._GenINFO[212] = 0
                if IsXYmouseWithinBounds(15, 69, 104, 158) == 1
                    and Sailing("ArtifactBonus", 9, 0) > 0:
                    save.OptionsListAccount[127] += 1
                    if save.OptionsListAccount[127] >= 4.1:
                        save.OptionsListAccount[127] = 0
                    if this._UIinventory13On[36][2] == 1:
                        removeImage(this._UIinventory13[36][2])
                    this._UIinventory13[36][2] = addImgInst("SailChest"
                      + save.OptionsListAccount[127]
                      + ".png")
                    attachImageToActor(this._UIinventory13[36][2], this.actor, 21, 100, 1)
                    this._UIinventory13On[36][2] = 1
            elif this._GenINFO[18] == 1:
                for s in range(5):
                    this._DRI = s
                    if this._DRI + this._GenINFO[23] < Sailing("BoatSlotsUnlocked", 0, 0):
                        if IsXYmouseWithinBounds(203 + 152 * s, 256 + 152 * s, 265, 315) == 1:
                            this._DN1 = round(s + this._GenINFO[23])
                            if 1 in this._GenINFO[29]:
                                HxOverrides.remove(this._GenINFO[29], 1)
                            else:
                                this._GenINFO[29].push(1)
                            this._TRIGGEREDtext = "p"
                            this._customEvent_Sailing()
                            break
                        this._TRIGGEREDtext = "q"
                        this._customEvent_GardenETC()
                        this._GenINFO[185] = 100
                    elif IsXYmouseWithinBounds(189 + 152 * s, 233 + 152 * s, 379, 423) == 1
                        and this._DRI + this._GenINFO[23] == round(save.Sailing[2][1 = Highest boat slot unlocked] + 1):
                        this._DN6 = save.Sailing[1][0]
                        this._DN7 = Sailing("NewCaptBoatSlot", 1, this._DRI
                          + this._GenINFO[23])
                        if this._DN6 >= this._DN7:
                            this._GenINFO[24] = max(0, this._GenINFO[24]
                              - (this._GenINFO[26] + 5)
                              / max(1, min(16, Sailing("BoatSlotsUnlocked", 0, 0))))
                            save.Sailing[1][0] -= Sailing("NewCaptBoatSlot", 1, this._DRI
                              + this._GenINFO[23])
                            save.Boats[floor(this._DRI + this._GenINFO[23])][3] = 1
                            save.Sailing[2][1 = Highest boat slot unlocked] = round(save.Sailing[2][1 = Highest boat slot unlocked]
                              + 1)
                            this._TRIGGEREDtext = "p"
                            this._customEvent_Sailing()
                for s in range(6):
                    this._DRI = s
                    if IsXYmouseWithinBounds(159 + 133 * s, 203 + 133 * s, 173, 217) == 1
                        and this._DRI + this._GenINFO[19] == round(save.Sailing[2][0 = Highest captain slot unlocked] + 1):
                        this._DN6 = save.Sailing[1][0]
                        this._DN7 = Sailing("NewCaptBoatSlot", 0, this._DRI
                          + this._GenINFO[19])
                        if this._DN6 >= this._DN7:
                            this._GenINFO[20] = max(0, this._GenINFO[20]
                              - (this._GenINFO[22] + 5)
                              / max(1, min(15, Sailing("CaptainSlotsUnlocked", 0, 0)
                              + -1)))
                            save.Sailing[1][0] -= Sailing("NewCaptBoatSlot", 0, this._DRI
                              + this._GenINFO[19])
                            save.Sailing[2][0 = Highest captain slot unlocked] = round(save.Sailing[2][0 = Highest captain slot unlocked]
                              + 1)
                            this._TRIGGEREDtext = "p"
                            this._customEvent_Sailing()
                    elif IsXYmouseWithinBounds(172 + 133 * s, 212 + 133 * s, 64, 106) == 1:
                        if this._DRI + this._GenINFO[19] < round(save.Sailing[2][0 = Highest captain slot unlocked] + 1):
                            if this._GenINFO[35] == this._DRI + this._GenINFO[19]:
                                this._GenINFO[35] = -1
                            else:
                                this._GenINFO[35] = this._DRI + this._GenINFO[19]
                    elif IsXYmouseWithinBounds(99 + 133 * s, 194 + 133 * s, 194, 222) == 1
                        and this._GenINFO[35] == this._DRI + this._GenINFO[19]:
                        this._DN1 = 1
                        for temp in range(len(save.Boats)):
                            if save.Boats[temp][0] == this._GenINFO[35]:
                                this._DN1 = 0
                        this._DN2 = 0
                        r = floor(min(len(save.Captains), 30))
                        for temp in range(r): # walks save.Captains[0..r - 1]
                            if save.Captains[temp][0] != -1:
                                this._DN2 += 1
                        if this._DN2 < 1.5:
                            this._DN1 = 2
                        if this._DN1 == 1:
                            if save.Captains[floor(s + this._GenINFO[19])][3] == 1
                                and save.Captains[floor(s + this._GenINFO[19])][4] == 0:
                                Reg_ach_add_status(305, 10)
                            recycleActor(getValueForScene(save.SceneEvents_n, "_ActorsBnC")[1][str(this._GenINFO[35])])
                            save.Captains[floor(this._GenINFO[35])][0] = -1
                            save.Captains[floor(this._GenINFO[35])][3] = 1
                            save.Captains[floor(this._GenINFO[35])][4] = 0
                            this._GenINFO[35] = -1
                            this._TRIGGEREDtext = "p"
                            this._customEvent_Sailing()
                        else:
                            this._DN1 = -1
                            for index10 in range(len(save.Boats)):
                                if save.Boats[index10][0] == this._GenINFO[35]
                                    and save.Boats[index10][1] > -0.5:
                                    this._DN1 = index10
                                    break
                            if this._DN1 >= 0:
                                save.Boats[floor(this._DN1)][1] = -1
                                save.Boats[floor(this._DN1)][2] = -1
                                save.Boats[floor(this._DN1)][4] = 0
                                this._GenINFO[9][floor(this._DN1)] = "999"
                                this._TRIGGEREDtext = "c" + this._DN1
                                this._customEvent_Sailing()
    if this._UIinventory13On[14] == 1:
        this._GenINFO[108] = 1
        if this._GenINFO[16] != 1
            and IsXYmouseWithinBounds(this._GenINFO[12][0] + 189, this._GenINFO[12][0] + 222, this._GenINFO[12][1] + -5, this._GenINFO[12][1] + 27) == 1:
            runLater(20, this.actor):
                this._TRIGGEREDtext = "gh"
                this._customEvent_Sailing()
        this._GenINFO[16] = 0
        this._GenINFO[12][2] = 0
    if this._UIinventory13On[16] == 1:
        this._GenINFO[108] = 1
        if IsXYmouseWithinBounds(this._GenINFO[13][0] + 189, this._GenINFO[13][0] + 222, this._GenINFO[13][1] + -5, this._GenINFO[13][1] + 27) == 1:
            runLater(20, this.actor):
                this._TRIGGEREDtext = "gh"
                this._customEvent_Sailing()
        elif IsXYmouseWithinBounds(this._GenINFO[13][0] + 62, this._GenINFO[13][0] + 158, this._GenINFO[13][1] + 24, this._GenINFO[13][1] + 95) == 1
            and len(save.SailChests) > 0:
            this._TRIGGEREDtext = "z"
            this._customEvent_AtomCollider()
        this._GenINFO[13][2] = 0
    this._GenINFO[21] = 0
    this._GenINFO[25] = 0
    if save.CurrentMap == 200
        and getMouseY() < 470
        and (save.MenuType == 0 or save.MenuType == 6 and save.AttackSelected == -1)
        and save.MenuType2 == 0
        and this._GenINFO[108] == 0:
        for index11 in range(len(CustomLists.ArtifactInfo)):
            if this._UIinventory13On[63][index11] == 1
                and DistanceEqn(this._UIinventory13[63][index11].get_x() / Engine.SCALE + (11 - getScreenX()), this._UIinventory13[63][index11].get_y() / Engine.SCALE + (5 - getScreenY()), getMouseX(), getMouseY()) < 23:
                this._GenINFO[89][0] = round(max(10, min(660, 1100
                  - getScreenX() + (18 * index11 - 145))))
                this._GenINFO[89][1] = 12
                this._GenINFO[90] = index11
                this._TRIGGEREDtext = "x"
                this._customEvent_GardenETC()
    this._GenINFO[108] = 0
    this._GenINFO[183] = 0
```

**Uses:** `DistanceEqn`, `IsXYmouseWithinBounds`, `Reg_ach_add_status`, `Sailing`, `_customEvent_AtomCollider`, `_customEvent_GardenETC`, `_customEvent_Sailing`, `addImgInst`, `get_x`, `get_y`, `indexOf`, `push`, `set_alpha`, `split`  
**Reads:** `AttackSelected`, `Boats`, `Captains`, `CurrentMap`, `CustomLists`, `MenuType`, `MenuType2`, `OptionsListAccount`, `SailChests`, `Sailing`, `SceneEvents_n`  

### _event_release2

**Tables:** `GamingBoxes[*][12]`, `GamingBoxes[*][13]`, `GamingBoxes[*][3]`, `GamingBoxes[*][4]`, `GamingBoxes[*][5]`, `GamingBoxes[*][6]`, `GamingBoxes[*][7]`, `GamingBoxes[*][8]`, `GamingPalette[*][0]`, `GamingPalette[*][1]`, `GamingPalette[*][2]`, `GamingPalette[*][3]`, `RANDOlist[78][*]`

```python
if this.wrapper.enabled and this._UIinventory13On[37] == 1:
    n = floor(GamingStatType("SproutCapacity", 0, 0))
    for s in range(n):
        this._DRI = s
        if save.GamingSprout[floor(this._DRI)][1] > 0.5:
            this._DN1 = max(0, save.GamingSprout[floor(this._DRI)][1] - 1)
            this._DN2 = max(1, save.GamingSprout[floor(this._DRI)][3] + 1)
            this._TRIGGEREDtext = "a123"
            this._customEvent_GardenETC()
    for s in range(5):
        if this._GenINFO[53] == -1
            and this._GenINFO[57] == -1
            and this._GenINFO[70] == 0
            and IsXYmouseWithinBounds(738, 925, 54 + 76 * s, 54 + 76 * (s + 1)) == 1
            and getMouseY() > 60
            and save.Lv0[15] >= GamingStatType("LVreq", s, 0):
            this._GenINFO[36] = if s == this._GenINFO[36] then -1 else s
            this._GenINFO[51] = 0
            this._TRIGGEREDtext = "gh"
            this._customEvent_W5stuffzz()
    if IsXYmouseWithinBounds(878, 928, 8, 59) == 1
        and this._GenINFO[53] == -1
        and this._GenINFO[57] == -1
        and this._GenINFO[71] == 1:
        this._TRIGGEREDtext = "g"
        this._customEvent_W5stuffzz()
        this._GenINFO[71] = 0
        this._GenINFO[36] = -1
        if this._GenINFO[70] == 0:
            this._GenINFO[70] = 1
            this._TRIGGEREDtext = "c"
        else:
            this._GenINFO[70] = 0
            this._TRIGGEREDtext = "b"
        this._customEvent_GardenETC()
    if this._GenINFO[36] == -1:
        if this._GenINFO[70] == 1:
            if not (IsXYmouseWithinBounds(878, 928, 8, 59) != 1
                and IsXYmouseWithinBounds(680, 726, 10, 57) != 1
                or this._GenINFO[71] != 1):
                this._GenINFO[71] = 0
                this._GenINFO[70] = 0
                this._GenINFO[172] = 1
                runLater(1000, this.actor):
                    this._GenINFO[172] = 0
                this._TRIGGEREDtext = "b"
                this._customEvent_GardenETC()
        elif IsXYmouseWithinBounds(31, 726, 13, 441) == 1:
            if this._GenINFO[53] != -1:
                if IsXYmouseWithinBounds(78, 682, 100, 398) == 1:
                    this._DN1 = max(
                        0,
                        min(
                            9,
                            floor((getMouseX() - 60) / 128) + 5
                            * floor((getMouseY() - 78) / 164)
                        )
                    )
                    if this._GenINFO[53] == 0:
                        this._GenINFO[55] = this._DN1
                        this._GenINFO[53] = 0.5
                    this._TRIGGEREDtext = "k"
                    this._customEvent_W5stuffzz()
            elif this._GenINFO[57] == -1:
                if this._GenINFO[51] == 1:
                    this._DN1 = min(
                        394 - 166
                        * GamingStatType("SuperBitType", 37, 0),
                        max(
                            40,
                            round(
                                save.GamingSprout[27][4] - 144 - 83
                                * GamingStatType("SuperBitType", 37, 0)
                            )
                        )
                    )
                    if save.GamingSprout[27][5] < 225:
                        this._DN2 = round(save.GamingSprout[27][5] + 56)
                    else:
                        this._DN2 = round(save.GamingSprout[27][5] - 89)
                    if IsXYmouseWithinBounds(this._DN1, this._DN1 + 329 + 166 * GamingStatType("SuperBitType", 37, 0), this._DN2, this._DN2 + 61) == 1:
                        for index in range(round(2 + GamingStatType("SuperBitType", 37, 0))):
                            if IsXYmouseWithinBounds(this._DN1 + 106 + 166 * index, this._DN1 + 158 + 166 * index, this._DN2 + 13, this._DN2 + 60) == 1
                                and save.Gaming[9] >= GamingStatType("AcornShopCost", index, 0):
                                save.Gaming[9] = max(0.1, save.Gaming[9]
                                  - GamingStatType("AcornShopCost", index, 0))
                                if index == 2:
                                    save.OptionsListAccount[415] = round(save.OptionsListAccount[415]
                                      + 1)
                                else:
                                    save.GamingSprout[27][2 + index] += 1
                                this._TRIGGEREDtext = "z1"
                                this._customEvent_W5stuffzz()
                    else:
                        this._GenINFO[51] = 0
                elif this._GenINFO[51] == 3:
                    this._DN1 = min(430, max(40, round(save.GamingSprout[32][4] - 96)))
                    if save.GamingSprout[32][5] < 225:
                        this._DN2 = round(save.GamingSprout[32][5] + 56)
                    else:
                        this._DN2 = round(max(36, save.GamingSprout[32][5] - 210))
                    if IsXYmouseWithinBounds(this._DN1 + 200, this._DN1 + 292, this._DN2 + 10, this._DN2 + 170) == 1:
                        for index2 in range(2):
                            if IsXYmouseWithinBounds(this._DN1 + 233, this._DN1 + 280, this._DN2 + (53 + 53 * index2), this._DN2 + (100 + 53 * index2)) == 1
                                and save.Gaming[13] >= GamingStatType("SnailStuff", 3, index2)
                                and save.GamingSprout[32][1] < GamingStatType("MaxSnailLV", 0, 0):
                                save.Gaming[13] = max(save.Gaming[13]
                                  - round(GamingStatType("SnailStuff", 3, index2)), 0.05)
                                if index2 == 0:
                                    if randomFloat() < GamingStatType("SnailStuff", 0, 0):
                                        save.GamingSprout[32][1] += 1
                                        save.GamingSprout[32][2] = 0
                                    elif randomFloat() < GamingStatType("SnailStuff", 1, 0):
                                        if GamingStatType("MaxSnailLV", 0, 0) >= 26
                                            and save.GamingSprout[32][1] >= 25
                                            and save.GamingSprout[32][2] > 0:
                                            save.GamingSprout[32][2] = round(save.GamingSprout[32][2]
                                              - 1)
                                        elif AtomCollider("AtomBonuses", 10, 0) >= 1:
                                            save.GamingSprout[32][1] = min(5
                                              * floor(save.GamingSprout[32][1]
                                              / 5), AtomCollider("AtomBonuses", 10, 0))
                                        else:
                                            save.GamingSprout[32][1] = 0
                                else:
                                    save.GamingSprout[32][2] += 1
                                if save.GamingSprout[32][1] > save.OptionsListAccount[210]:
                                    save.OptionsListAccount[210] = save.GamingSprout[32][1]
                                SaveGamee()
                    else:
                        this._GenINFO[51] = 0
                elif this._GenINFO[51] == 4:
                    this._DN1 = min(285, max(32, round(save.GamingSprout[33][4] - 196)))
                    if save.GamingSprout[33][5] < 245:
                        this._DN2 = round(save.GamingSprout[33][5] + 31)
                    else:
                        this._DN2 = round(max(37, save.GamingSprout[33][5] - 246))
                    if IsXYmouseWithinBounds(this._DN1, this._DN1 + 440, this._DN2, this._DN2 + 214) == 1:
                        for index3 in range(3):
                            if IsXYmouseWithinBounds(this._DN1 + (140 * index3 + 110), this._DN1 + (140 * index3 + 160), this._DN2 + 160, this._DN2 + 205) == 1
                                and save.Gaming[14] >= GamingStatType("RatShopCost", index3, 0):
                                save.Gaming[14] = max(0.1, save.Gaming[14]
                                  - GamingStatType("RatShopCost", index3, 0))
                                save.GamingSprout[33][1 + index3] += 1
                                this._TRIGGEREDtext = "z1"
                                this._customEvent_W5stuffzz()
                    else:
                        this._GenINFO[51] = 0
                elif IsXYmouseWithinBounds(632, 739, 0, 42) == 1
                    and this._GenINFO[172] == 0:
                    this._DN1 = 0
                    for s in range(25):
                        if not (not (save.GamingSprout[s][1] > 0 and (this._DN1 += 1, this._DN1 > 4))):
                            break
                    if this._DN1 > 3:
                        i = 0
                        while i < 25:
                            s = [i++]
                            runLater(80 * s[0], this.actor) with t = s:
                                if save.GamingSprout[t[0]][1] > 0
                                    and save.OptionsListAccount[floor(583 + max(0, save.GamingSprout[t[0]][1] - 2))] == 0:
                                    this._TRIGGEREDtext = "z" + t[0]
                                    this._customEvent_GardenETC()
                else:
                    this._GenINFO[51] = 0
                    this._DN6 = -1
                    for s in range(9): # walks save.Number2Letter[0..8], save.GamingSprout[25..33]
                        if str(save.Number2Letter[s]) in str(save.Gaming[6])
                            and IsXYmouseWithinBounds(save.GamingSprout[25 + s][4] - 13, save.GamingSprout[25 + s][4] + 56, save.GamingSprout[25 + s][5] + -15, save.GamingSprout[25 + s][5] + 42) == 1
                            and s != 999
                            and this._GenINFO[42] == -1:
                            this._DN6 = s
                            this._TRIGGEREDtext = "j" + s
                            this._customEvent_W5stuffzz()
                    if this._DN6 == -1:
                        for index4 in range(25):
                            if save.GamingSprout[index4][1] > 0
                                and DistanceEqn(getMouseX(), getMouseY(), save.GamingSprout[index4][4] + 20, save.GamingSprout[index4][5] + 4) < 42:
                                this._TRIGGEREDtext = "z" + index4
                                this._customEvent_GardenETC()
                                break
    elif this._GenINFO[36] == 0:
        for index5 in range(3):
            if IsXYmouseWithinBounds(236 + 197 * index5, 325 + 197 * index5, 235, 275) == 1:
                if save.Gaming[0] >= GamingStatType("FertilizerUpgCosts", index5, 0):
                    save.Gaming[0] -= GamingStatType("FertilizerUpgCosts", index5, 0)
                    save.Gaming[index5 + 1] += 1
                    this._TRIGGEREDtext = "z1"
                    this._customEvent_W5stuffzz()
                break
        if IsXYmouseWithinBounds(694, 725, 37, 68) == 1:
            this._GenINFO[36] = -1
            this._TRIGGEREDtext = "gh"
            this._customEvent_W5stuffzz()
    elif this._GenINFO[36] == 1:
        if IsXYmouseWithinBounds(621, 702, 114, 150) == 1:
            if save.Gaming[5] > 0.5 and save.Gaming[4] < 8:
                if randomFloat() < GamingStatType("NewMutantChanceDEC", 0, 0):
                    save.Gaming[4] = min(8, save.Gaming[4] + 1)
                    save.OptionsListAccount[342] = 0
                else:
                    save.OptionsListAccount[342] += save.Gaming[5]
                save.Gaming[5] = 0
        elif IsXYmouseWithinBounds(598, 682, 348, 384) == 1:
            if save.Gaming[0] >= GamingStatType("MutateUpgCosts", 0, 0):
                save.Gaming[0] -= GamingStatType("MutateUpgCosts", 0, 0)
                save.Gaming[7] += 1
                this._TRIGGEREDtext = "z1"
                this._customEvent_W5stuffzz()
        else:
            this._DN1 = -1
            for index6 in range(9):
                if (save.Gaming[4] > index6 or index6 == 8 and ResearchStuff("KingRatUnlocked", 0, 0) == 1)
                    and IsXYmouseWithinBounds(CustomLists.RANDOlist[78][2 * index6], CustomLists.RANDOlist[78][2 * index6] + 50, CustomLists.RANDOlist[78][2 * index6 + 1], CustomLists.RANDOlist[78][2 * index6 + 1] + 60) == 1:
                    if save.OptionsListAccount[533] == 1:
                        if save.OptionsListAccount[round(583 + index6)] == 0:
                            save.OptionsListAccount[round(583 + index6)] = 1
                        else:
                            save.OptionsListAccount[round(583 + index6)] = 0
                    else:
                        this._DN1 = index6
                    break
            this._GenINFO[41] = if this._DN1 == this._GenINFO[41] then -1 else this._DN1
    elif this._GenINFO[36] == 2:
        this._DN7 = -1
        if this._GenINFO[40] != -1:
            if str(save.Number2Letter[floor(this._GenINFO[40])]) not in str(save.Gaming[6]):
                this._DN1 = CustomLists.GamingBoxes[floor(this._GenINFO[40])][7]
                this._DN2 = CustomLists.GamingBoxes[floor(this._GenINFO[40])][8]
                if IsXYmouseWithinBounds(this._DN1, this._DN1 + 300, this._DN2, this._DN2 + 150) == 1:
                    this._DN7 = -9
                    if IsXYmouseWithinBounds(this._DN1 + 181, this._DN1 + 278, this._DN2 + 89, this._DN2 + 140) == 1
                        and save.Gaming[0] >= GamingStatType("BoxCost", this._GenINFO[40], 0):
                        save.Gaming[0] -= GamingStatType("BoxCost", this._GenINFO[40], 0)
                        save.Gaming[6] += str(save.Number2Letter[floor(this._GenINFO[40])])
                        save.GamingSprout[floor(25
                          + this._GenINFO[40])][4] = randomInt(100, 600)
                        save.GamingSprout[floor(25
                          + this._GenINFO[40])][5] = randomInt(110, 340)
                        this._GenINFO[40] = -1
                        this._TRIGGEREDtext = "i"
                        this._customEvent_W5stuffzz()
            else:
                this._DN1 = CustomLists.GamingBoxes[floor(this._GenINFO[40])][12]
                this._DN2 = CustomLists.GamingBoxes[floor(this._GenINFO[40])][13]
                if IsXYmouseWithinBounds(this._DN1, this._DN1 + 358, this._DN2, this._DN2 + 210) == 1:
                    this._DN7 = -9
                    if IsXYmouseWithinBounds(this._DN1 + 242, this._DN1 + 331, this._DN2 + 158, this._DN2 + 200) == 1
                        and save.Gaming[0] >= GamingStatType("ImportItemCOST", this._GenINFO[40], 0):
                        save.Gaming[0] -= GamingStatType("ImportItemCOST", this._GenINFO[40], 0)
                        save.GamingSprout[floor(25 + this._GenINFO[40])][0] += 1
                        this._TRIGGEREDtext = "z1"
                        this._customEvent_W5stuffzz()
        if this._DN7 == -1:
            for index7 in range(10):
                this._DN1 = CustomLists.GamingBoxes[index7][3]
                this._DN2 = CustomLists.GamingBoxes[index7][4]
                this._DN3 = CustomLists.GamingBoxes[index7][5]
                this._DN4 = CustomLists.GamingBoxes[index7][6]
                if IsXYmouseWithinBounds(this._DN1, this._DN1 + this._DN3, this._DN2, this._DN2 + this._DN4) == 1:
                    if index7 == 5:
                        if IsXYmouseWithinBounds(this._DN1 + 18, this._DN1 + this._DN3, this._DN2, this._DN2 + this._DN4) == 1:
                            this._DN7 = index7
                    else:
                        this._DN7 = index7
            this._GenINFO[40] = if this._DN7 == this._GenINFO[40] then -1 else this._DN7
    elif this._GenINFO[36] == 3:
        this._DN1 = -1
        if IsXYmouseWithinBounds(48, 711, 92, 385) == 1:
            this._DN1 = floor((getMouseX() - 47) / 112) + 6
                * floor((getMouseY() - 91) / 75)
        if this._DN1 != -1:
            this._DN2 = 0
            if this._DN1 - 6 >= 0
                and str(save.Number2Letter[floor(this._DN1 + 24 * this._GenINFO[203] - 6)]) in str(save.Gaming[12]):
                this._DN2 = 1
            if this._DN1 - 1 >= 0
                and this._DN1 - 6 * floor(this._DN1 / 6) != 0
                and str(save.Number2Letter[floor(this._DN1 - 1 + 24 * this._GenINFO[203])]) in str(save.Gaming[12]):
                this._DN2 = 1
            if this._DN1 + 1 < 24
                and this._DN1 - 6 * floor(this._DN1 / 6) != 5
                and str(save.Number2Letter[floor(this._DN1 + 1 + 24 * this._GenINFO[203])]) in str(save.Gaming[12]):
                this._DN2 = 1
            if this._DN1 == 0:
                this._DN2 = 1
            if this._DN1 + 24 * this._GenINFO[203] == this._GenINFO[130]:
                this._GenINFO[130] = -1
            elif this._DN2 == 1:
                this._GenINFO[130] = this._DN1 + 24 * this._GenINFO[203]
            this._DN3 = 112 * (this._DN1 - 6 * floor(this._DN1 / 6)) + 117
            this._DN4 = 75 * floor(this._DN1 / 6) + 128
            if this._DN2 == 1
                and IsXYmouseWithinBounds(this._DN3, this._DN3 + 37, this._DN4, this._DN4 + 37) == 1
                and str(save.Number2Letter[round(this._DN1 + 24 * this._GenINFO[203])]) not in str(save.Gaming[12])
                and save.Gaming[0] >= GamingStatType("SuperbitCost", round(this._DN1 + 24 * this._GenINFO[203]), 0):
                save.Gaming[12] += str(save.Number2Letter[round(this._DN1
                  + 24 * this._GenINFO[203])])
                save.Gaming[0] -= GamingStatType("SuperbitCost", round(this._DN1
                  + 24 * this._GenINFO[203]), 0)
                this._DN5 = GamingStatType("PaletteBonus", -1, 0)
        if Spelunk("DuperBits", 0, 0) == 1:
            if IsXYmouseWithinBounds(43, 123, 397, 438) == 1:
                this._GenINFO[203] = 0
                save.OptionsListAccount[413] = 0
                this._GenINFO[130] = -1
            elif IsXYmouseWithinBounds(127, 207, 397, 438) == 1:
                this._GenINFO[203] = 1
                save.OptionsListAccount[413] = 1
                this._GenINFO[130] = -1
            if ResearchStuff("ZuperBitsUnlocked", 0, 0) == 1
                and IsXYmouseWithinBounds(211, 291, 397, 438) == 1:
                this._GenINFO[203] = 2
                save.OptionsListAccount[413] = 2
                this._GenINFO[130] = -1
    elif this._GenINFO[36] == 4:
        if IsXYmouseWithinBounds(600, 700, 150, 190) == 1:
            if save.OptionsListAccount[411] == 1:
                for index8 in range(25): # walks save.GamingSprout[0..24]
                    if save.GamingSprout[index8][1] > 0:
                        this._TRIGGEREDtext = "z" + index8
                        this._customEvent_GardenETC()
                save.OptionsListAccount[411] = 0
                moveImageTo(this._UIinventory13[40][37], 0, 0, 0.4, Easing.expoOut)
            else:
                for index9 in range(25): # walks save.GamingSprout[0..24]
                    if save.GamingSprout[index9][1] > 0:
                        this._TRIGGEREDtext = "z" + index9
                        this._customEvent_GardenETC()
                save.OptionsListAccount[411] = 1
                moveImageTo(this._UIinventory13[40][37], 30, 0, 0.4, Easing.expoOut)
        if IsXYmouseWithinBounds(480, 577, 61, 84) == 1:
            save.OptionsListAccount[412] = round(save.OptionsListAccount[412] + 1)
            if save.OptionsListAccount[412] >= 3:
                save.OptionsListAccount[412] = 0
        if IsXYmouseWithinBounds(600, 700, 338, 378) == 1:
            if this._GenINFO[204] >= 0:
                for index10 in range(floor(GamingStatType("TotalSelectorSlots", 0, 0))):
                    if this._GenINFO[204] in save.Spelunk[10]:
                        if save.Spelunk[10][index10] == this._GenINFO[204]:
                            save.Spelunk[10][index10] = -1
                            break
                    elif save.Spelunk[10][index10] == -1
                        or index10 == round(GamingStatType("TotalSelectorSlots", 0, 0) - 1):
                        save.Spelunk[10][index10] = this._GenINFO[204]
                        break
            this._GenINFO[205] = 1
        if IsXYmouseWithinBounds(52, 567, 100, 377) == 1:
            i = 0
            while i < 37:
                s = i++
                if DistanceEqn(this._UIinventory13[40][s].get_x() / Engine.SCALE + 32, this._UIinventory13[40][s].get_y() / Engine.SCALE + 36, getMouseX(), getMouseY()) < 32:
                    if save.Spelunk[9][s] >= 1:
                        if this._GenINFO[204] != s:
                            if this._UIinventory13On[40][51] == 1:
                                removeImage(this._UIinventory13[40][51])
                            this._GenINFO[204] = s
                            this._UIinventory13[40][51] = getExternalImage("GamingHexS.png").clone()
                            i = this._UIinventory13[40][51]
                            u = 255
                            s = 255
                            n = 255
                            if null == s:
                                s = 0
                            if null == n:
                                n = 0
                            r = floor(CustomLists.GamingPalette[floor(this._GenINFO[204])][0])
                            temp = floor(CustomLists.GamingPalette[floor(this._GenINFO[204])][1])
                            o = floor(CustomLists.GamingPalette[floor(this._GenINFO[204])][2])
                            if null == o:
                                o = 0
                            if null == temp:
                                temp = 0
                            if null == r:
                                r = 0
                            imageSwapColor(i, n << 16 | s << 8 | u, r << 16 | temp << 8 | o)
                            this._UIinventory13[40][51] = new BitmapWrapper(new Bitmap(this._UIinventory13[40][51]))
                            attachImageToActor(
                                this._UIinventory13[40][51], this.actor,
                                round(
                                    648
                                    - (
                                        getFont(109).getTextWidth(str(CustomLists.GamingPalette[floor(this._GenINFO[204])][3]))
                                          / Engine.SCALE + 27
                                    ) / 2
                                ), 254, 1
                            )
                            this._UIinventory13On[40][51] = 1
                            this._UIinventory13[40][51].set_alpha(1)
                            break
                        for u in range(floor(GamingStatType("TotalSelectorSlots", 0, 0))):
                            if this._GenINFO[204] in save.Spelunk[10]:
                                if save.Spelunk[10][u] == this._GenINFO[204]:
                                    save.Spelunk[10][u] = -1
                                    break
                            elif save.Spelunk[10][u] == -1:
                                save.Spelunk[10][u] = this._GenINFO[204]
                                break
                        this._GenINFO[204] = -1
                        this._UIinventory13[40][51].set_alpha(0)
                        this._GenINFO[205] = 1
                elif s == 36:
                    this._GenINFO[204] = -1
                    this._UIinventory13[40][51].set_alpha(0)
    this._GenINFO[42] = -1
    this._GenINFO[46] = -1
```

**Uses:** `AtomCollider`, `DistanceEqn`, `GamingStatType`, `IsXYmouseWithinBounds`, `ResearchStuff`, `SaveGamee`, `Spelunk`, `_customEvent_GardenETC`, `_customEvent_W5stuffzz`, `clone`, `getTextWidth`, `get_x`, `get_y`, `set_alpha`  
**Reads:** `CustomLists`, `Gaming`, `GamingSprout`, `Lv0`, `Number2Letter`, `OptionsListAccount`, `Spelunk`  

### init

**Tables:** `ArtifactInfo`, `CompanionDB`, `CompanionDB[*][0]`, `CompanionDB[*][11]`, `CompanionDB[*][2]`, `GamingBoxes[8][3]`, `GamingBoxes[9][3]`, `GodsInfo[*][13]`, `PlayerCapacities[1]`, `PlayerCapacities[1][*][0]`, `PlayerCapacities[1][*][2]`, `RANDOlist[103]`, `RANDOlist[17]`, `SailingMapPaths`, `SailingMapPaths[*]`, `SailingMapPaths[*][*][0]`, `SailingMapPaths[*][*][1]`

```python
Cards_entry2 = save.Cards[1]
RANDOlist_entry = CustomLists.RANDOlist[103]
entry_entry = str(Cards_entry2[floor(this._DRI)])
this.actor.anchorToScreen()
save.PixelHelperActor[23] = this.actor
save.OptionsListAccount[351] = round(save.OptionsListAccount[350])
createRecycledActor(
    getActorType(623), 0, 0, 0
)
this._PongScore = 0
this._FadeLog = 0
this._IMGinstCaptBoat = []
this._IMGinstCaptBoat.push([])
this._IMGinstCaptBoat.push([])
this._DivPts = 0
this._GenINFO = []
if save.GamingSprout[32][1] > 50.1:
    save.GamingSprout[32][1] = 0
if Spelunk("DoWeHaveLoreN1", 0, 0) >= 1:
    save.Sailing[0][15] = -1
if ResearchStuff("TheMawIslandUnlocked", 0, 0) == 1:
    save.Sailing[0][16] = -1
if ResearchStuff("KingRatUnlocked", 0, 0) == 1:
    CustomLists.GamingBoxes[8][3] = "409"
else:
    CustomLists.GamingBoxes[8][3] = "1409"
CustomLists.GamingBoxes[9][3] = "1421"
this._GenINFO.push(-1)
if "Tutorial" not in getCurrentSceneName():
    runLater(50, this.actor):
        if save.Lv0[0] > 24
            and FirebaseStorage.getServerVarLoadString("1LavaChat") != str(save.OptionsListAccount[136]):
            this._GenINFO[120] = 1
    runLater(180000, this.actor) given t:
        FirebaseStorage.startServerVarLoad()
        runLater(2000, this.actor):
            if save.Lv0[0] > 24
                and FirebaseStorage.getServerVarLoadString("1LavaChat") != str(save.OptionsListAccount[136]):
                this._GenINFO[120] = 1
runLater(20, this.actor) given t:
    if save.CurrentMap == 200:
        save.DummyNumber5 = 0
        save.DummyText3 = "SailingImgInst"
        createRecycledActor(
            getActorType(358), 0, 0, 0
        )
        this._TRIGGEREDtext = "l"
        this._customEvent_Sailing()
        if save.OptionsListAccount[128] != 7:
            save.OptionsListAccount[128] = 7
            this._DL1 = []
            t = 0
            i = Cards_entry2
            while t < len(i):
                s = i[t]
                t += 1
                this._DN1 = 0
                if not (s in CustomLists.RANDOlist[17]
                    or str(s).startswith("Gem")
                    or "Cards" in str(s)
                    or "SailTr" in str(s)
                    or "Bits" == s
                    or "Spice" in str(s)
                    or "Replica" in str(s)):
                    this._DN1 = 1
                if this._DN1 == 0:
                    this._DL1.push(s)
            t = 0
            i = this._DL1
            while t < len(i):
                s = i[t]
                t += 1
                HxOverrides.remove(Cards_entry2, s)
            this._DL1 = []
        for r in range(3):
            this._DRI = r
            for s in range(len(save.StampLevel[floor(this._DRI)])):
                if save.StampLevel[floor(this._DRI)][s] > 0.5:
                    r = save.Number2Letter
                    this._DT = "Stamp" + r[floor(27 + this._DRI)] + round(s + 1)
                    if this._DT in Cards_entry2:
                        s = false
                    else:
                        r = save.ItemDefinitionsGET
                        s = this._DT in save.ItemDefinitionsGET
                    if s:
                        Cards_entry2.push(this._DT)
        for r in range(len(save.GetPlayersUsernames)):
            this._DRI = r
            r = save.PlayerDATABASE
            o = save.GetPlayersUsernames
            for index in range(len(r[str(o[floor(this._DRI)])].ObolEquippedOrder)):
                r = save.PlayerDATABASE
                this._DT = str(r[str(save.GetPlayersUsernames[floor(this._DRI)])].ObolEquippedOrder[index])
                if this._DT in Cards_entry2:
                    r = false
                else:
                    r = this._DT in save.ItemDefinitionsGET
                if r:
                    if this._DT not in RANDOlist_entry:
                        Cards_entry2.push(this._DT)
        for r in range(len(save.ObolEquippedOrder[1])):
            r = save.ObolEquippedOrder[1][r]
            this._DT = str(r)
            if this._DT in Cards_entry2:
                s = false
            else:
                r = save.ItemDefinitionsGET
                s = this._DT in save.ItemDefinitionsGET
            if s:
                if this._DT not in RANDOlist_entry:
                    Cards_entry2.push(this._DT)
        for r in range(4):
            this._DRI = r
            for s in range(len(save.ObolInventoryOrder[floor(this._DRI)])):
                r = save.ObolInventoryOrder
                this._DT = str(r[floor(this._DRI)][s])
                if this._DT in Cards_entry2:
                    s = false
                else:
                    r = save.ItemDefinitionsGET
                    s = this._DT in save.ItemDefinitionsGET
                if s:
                    if this._DT not in RANDOlist_entry:
                        Cards_entry2.push(this._DT)
        for r in range(len(Cards_entry2)):
            this._DRI = r
            if entry_entry.startswith("DungWeapon"):
                r = entry_entry
                s = Cards_entry2
                this._DT2 = r.substring(0, len(str(s[floor(this._DRI)])) - 1)
                temp = entry_entry
                r = Cards_entry2
                this._DN1 = temp.charAt(len(str(r[floor(this._DRI)])) - 1)
                o = floor(this._DN1)
                for s in range(o):
                    this._DT = str(this._DT2) + round(s + 1)
                    if this._DT in Cards_entry2:
                        r = false
                    else:
                        r = this._DT in save.ItemDefinitionsGET
                    if r:
                        Cards_entry2.push(this._DT)
                if save.Number2Letter.indexOf(entry_entry.charAt(len(entry_entry) - 2)) > 27:
                    for r in range(5):
                        o = entry_entry.substring(0, len(entry_entry) - 2)
                        this._DT = o + str(str(save.Number2Letter[floor(max(27, save.Number2Letter.indexOf(entry_entry.charAt(len(entry_entry) - 2)) - 1))]))
                          + round(r + 1)
                        if this._DT not in Cards_entry2:
                            r = save.ItemDefinitionsGET
                            if this._DT in save.ItemDefinitionsGET:
                                Cards_entry2.push(this._DT)
        for r in range(len(save.InventoryOrder)):
            r = save.InventoryOrder[r]
            this._DT = str(r)
            if this._DT not in Cards_entry2:
                r = save.ItemDefinitionsGET
                if this._DT in save.ItemDefinitionsGET:
                    if not (this._DT in RANDOlist_entry or "Replica" in this._DT):
                        Cards_entry2.push(this._DT)
        for r in range(len(save.EquipmentOrder)):
            r = save.EquipmentOrder[r]
            this._DT = str(r)
            if this._DT not in Cards_entry2:
                r = save.ItemDefinitionsGET
                if this._DT in save.ItemDefinitionsGET:
                    if not (this._DT in RANDOlist_entry or "Replica" in this._DT):
                        Cards_entry2.push(this._DT)
        for r in range(len(save.ChestOrder)):
            r = save.ChestOrder[r]
            this._DT = str(r)
            if this._DT not in Cards_entry2:
                r = save.ItemDefinitionsGET
                if this._DT in save.ItemDefinitionsGET:
                    if not (this._DT in RANDOlist_entry or "Replica" in this._DT):
                        Cards_entry2.push(this._DT)
        t = 0
        while t < 9:
            r = t
            t += 1
            if r == 0:
                this._DT = "Quest1"
            elif r == 1:
                this._DT = "Quest5"
            elif r == 2:
                this._DT = "Quest6"
            elif r == 3:
                this._DT = "Quest20"
            elif r == 4:
                this._DT = "Quest26"
            elif r == 5:
                this._DT = "EquipmentHats7"
            elif r == 6:
                this._DT = "Quest70"
            elif r == 7:
                this._DT = "MaxCapBagM1"
            elif r == 8:
                this._DT = "MaxCapBag10"
            if this._DT not in Cards_entry2:
                Cards_entry2.push(this._DT)
        if save.CharacterClass > 1 and save.CharacterClass < 6:
            if "Quest47" not in Cards_entry2:
                Cards_entry2.push("Quest47")
            if "Quest48" not in Cards_entry2:
                Cards_entry2.push("Quest48")
            if "Trophy3" not in Cards_entry2:
                Cards_entry2.push("Trophy3")
        i = keys(save.InvBagsUsed)
        temp = len(i)
        o = 0
        while o < temp:
            s = i[o++]
            if s >= 100:
                this._DT = "InvBag" + str(round(s))
            else:
                this._DT = "InvBag" + str(round(s + 1))
            if this._DT not in Cards_entry2:
                r = save.ItemDefinitionsGET
                if this._DT in save.ItemDefinitionsGET:
                    if this._DT not in RANDOlist_entry:
                        Cards_entry2.push(this._DT)
        t = save.InvStorageUsed
        i = keys(t)
        temp = len(i)
        o = 0
        while o < temp:
            s = i[o++]
            if s >= 100:
                this._DT = "InvStorage" + s
                t = 0
                while t < 50 and 40 + (r = t++) < len(CustomLists.PlayerCapacities[1]):
                    if CustomLists.PlayerCapacities[1][40 + r][0] == s:
                        this._DT = str(CustomLists.PlayerCapacities[1][40 + r][2])
            else:
                this._DT = "InvStorage" + str(round(s + 1))
            if this._DT not in Cards_entry2:
                r = save.ItemDefinitionsGET
                if this._DT in save.ItemDefinitionsGET:
                    if this._DT not in RANDOlist_entry:
                        Cards_entry2.push(this._DT)
        for r in range(15):
            if str(round(r + 1)) in save.FamilyValuesMap.FishingToolkitOwned[0]:
                this._DT = "Weight" + round(r + 1)
                if this._DT not in Cards_entry2:
                    r = save.ItemDefinitionsGET
                    if this._DT in save.ItemDefinitionsGET:
                        Cards_entry2.push(this._DT)
        for r in range(15):
            if str(round(r + 1)) in save.FamilyValuesMap.FishingToolkitOwned[1]:
                this._DT = "Line" + round(r + 1)
                if this._DT not in Cards_entry2:
                    r = save.ItemDefinitionsGET
                    if this._DT in save.ItemDefinitionsGET:
                        Cards_entry2.push(this._DT)
        for r in range(len(save.Spelunk[46])):
            r = save.Spelunk[46][r]
            this._DT = str(r)
            if this._DT not in Cards_entry2:
                r = save.ItemDefinitionsGET
                if this._DT in save.ItemDefinitionsGET:
                    Cards_entry2.push(this._DT)
        for r in range(len(save.Spelunk[16])):
            if save.Spelunk[16][r] >= 0:
                r = str(save.Spelunk[16][r])
                this._DT = "Trophy" + r
                if this._DT not in Cards_entry2:
                    r = save.ItemDefinitionsGET
                    if this._DT in save.ItemDefinitionsGET:
                        Cards_entry2.push(this._DT)
        for r in range(len(save.Spelunk[17])):
            if save.Spelunk[17][r] >= 1:
                this._DT = if r == 6 then "EquipmentNametag6b" else "EquipmentNametag"
                  + r
                if this._DT not in Cards_entry2:
                    r = save.ItemDefinitionsGET
                    if this._DT in save.ItemDefinitionsGET:
                        Cards_entry2.push(this._DT)
        save.NONdummies[60] = 0
        for r in range(floor(min(30, len(save.Captains)))):
            if save.Captains[r][0] == 6:
                save.NONdummies[60] += 1
    runPeriodically(500, this.actor) given t:
        if isTransitioning() == 1:
            for index2 in range(len(this._GenINFO[39])):
                this._DL1 = this._GenINFO[39][index2]
                if this._DL1[4] == 4 and this._DL1[5] > save.Gaming[8]:
                    save.Gaming[8] = this._DL1[5]
                    if Thingies("LegendPTS_bonus", 35, 0) < 1:
                        save.OptionsListAccount[192] = 0
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push([])
for s in range(len(CustomLists.SailingMapPaths)):
    this._DN1 = s
    this._DL1 = []
    this._DN2 = 0
    for index3 in range((len(CustomLists.SailingMapPaths[floor(this._DN1)]) - 1)):
        this._DN3 = sqrt(
            pow(
                CustomLists.SailingMapPaths[floor(this._DN1)][index3][0]
                - CustomLists.SailingMapPaths[floor(this._DN1)][index3 + 1][0], 2
            )
            + pow(
                CustomLists.SailingMapPaths[floor(this._DN1)][index3][1]
                - CustomLists.SailingMapPaths[floor(this._DN1)][index3 + 1][1], 2
            )
        )
        this._DL1.push(this._DN3)
        this._DN2 += this._DN3
    this._DL1.push(2 * this._DN2)
    this._GenINFO[3].push(this._DL1)
this._GenINFO.push([])
i = len(CustomLists.SailingMapPaths)
for s in range(i):
    this._DN1 = s
    this._DL1 = []
    for index4 in range((len(CustomLists.SailingMapPaths[floor(this._DN1)]) - 1)):
        this._DN2 = CustomLists.SailingMapPaths[floor(this._DN1)][index4
          + 1][0] - CustomLists.SailingMapPaths[floor(this._DN1)][index4][0]
        this._DN3 = CustomLists.SailingMapPaths[floor(this._DN1)][index4
          + 1][1] - CustomLists.SailingMapPaths[floor(this._DN1)][index4][1]
        this._DL1.push(Math.atan2(this._DN2, this._DN3))
    this._GenINFO[4].push(this._DL1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[7].push(-1)
this._GenINFO[7].push(-1)
this._GenINFO[7].push(-1)
this._GenINFO[7].push(-1)
this._GenINFO[7].push(-1)
this._GenINFO[7].push(-1)
this._GenINFO[7].push(-1)
this._GenINFO[7].push(-1)
this._GenINFO[7].push(-1)
this._GenINFO[7].push(-1)
this._GenINFO[7].push(-1)
this._GenINFO[7].push(-1)
this._GenINFO[7].push(-1)
this._GenINFO[7].push(-1)
this._GenINFO[7].push(-1)
this._GenINFO[7].push(-1)
this._GenINFO[7].push(-1)
this._GenINFO[7].push(-1)
this._GenINFO[7].push(-1)
this._GenINFO[7].push(-1)
this._GenINFO.push(0)
this._GenINFO.push([])
for s in range(20):
    this._GenINFO[9].push("999")
this._GenINFO.push([])
this._GenINFO[10].push(0)
this._GenINFO[10].push(0)
this._GenINFO[10].push(0)
this._GenINFO[10].push(0)
this._GenINFO[10].push(0)
this._GenINFO[10].push(0)
this._GenINFO[10].push(0)
this._GenINFO[10].push(0)
this._GenINFO[10].push(0)
this._GenINFO[10].push(0)
this._GenINFO[10].push(0)
this._GenINFO[10].push(0)
this._GenINFO[10].push(0)
this._GenINFO[10].push(0)
this._GenINFO[10].push(0)
this._GenINFO[10].push(0)
this._TRIGGEREDtext = "e"
this._customEvent_Sailing()
this._GenINFO.push(1)
this._GenINFO.push([])
this._GenINFO[12].push(213)
this._GenINFO[12].push(4)
this._GenINFO[12].push(0)
this._GenINFO[12].push(0)
this._GenINFO[12].push(0)
this._GenINFO.push([])
this._GenINFO[13].push(447)
this._GenINFO[13].push(4)
this._GenINFO[13].push(0)
this._GenINFO.push(0)
this._GenINFO.push(266)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(780)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(732)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(-1)
this._GenINFO.push(save.NONdummies[0])
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
if save.CurrentMap == 200:
    runPeriodically(20, this.actor):
        this._GenINFO[34] += 0.02
    runLater(50, this.actor):
        this._TRIGGEREDtext = "g"
        this._customEvent_Divinity()
    runPeriodically(5000, this.actor):
        if save.CurrentMap != 120:
            save.Dream[0] = min(Dreamstuff("BarFillReq", 0), save.Dream[0]
              + 0.001388888888888889 * Dreamstuff("BarFillRate", 0))
else:
    runPeriodically(5000, this.actor):
        this._GenINFO[34] += 5
        if save.CurrentMap != 120:
            save.Dream[0] = min(Dreamstuff("BarFillReq", 0), save.Dream[0]
              + 0.001388888888888889 * Dreamstuff("BarFillRate", 0))
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
if save.CurrentMap == 200:
    runPeriodically(1000, this.actor):
        this._GenINFO[37] += 1
    runLater(50, this.actor):
        this._TRIGGEREDtext = "y"
        this._customEvent_GardenETC()
else:
    runPeriodically(5000, this.actor):
        this._GenINFO[37] += 5
this._DL1 = []
for s in range(25): # walks save.GamingSprout[0..24]
    this._DL1.push(save.GamingSprout[s][3])
this._GenINFO.push(this._DL1)
this._DL1 = []
this._GenINFO.push(this._DL1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._DL1 = []
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._DL1 = []
this._GenINFO.push(this._DL1)
this._DL1 = []
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._DL1 = []
this._DL1.push(1)
this._DL1.push(1)
this._DL1.push(1)
this._DL1.push(1)
this._DL1.push(1)
this._DL1.push(1)
this._DL1.push(1)
this._DL1.push(1)
this._DL1.push(1)
this._DL1.push(1)
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
this._DL1 = []
this._DL1.push(379)
this._DL1.push(227)
this._GenINFO.push(this._DL1)
this._GenINFO.push(-1)
this._DL1 = []
this._DL1.push(323)
this._DL1.push(323)
this._GenINFO.push(this._DL1)
this._GenINFO.push(randomInt(0, 20))
this._GenINFO.push(0)
this._DL1 = []
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
this._DL1 = []
this._DL1.push(0)
this._DL1.push(0)
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DL1 = []
this._DL1.push(0)
this._DL1.push(0)
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
this._GenINFO.push(1)
this._GenINFO.push(0)
this._GenINFO.push(1)
this._DN1 = 0
for s in range(10):
    this._DN1 += save.Number2Letter.indexOf(str(save.Gaming[11]).charAt(s))
this._GenINFO[73] = GamingStatType("LogBookBitBonus", this._DN1, 0)
runLater(250, this.actor) given t:
    this._DN1 = 0
    for index5 in range(10):
        n = this._DN1
        this._DN1 = n + save.Number2Letter.indexOf(str(save.Gaming[11]).charAt(index5))
    this._GenINFO[73] = GamingStatType("LogBookBitBonus", this._DN1, 0)
this._GenINFO.push(342)
this._GenINFO.push(14)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DL1 = []
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._DL1 = []
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
for s in range(12): # walks save.Divinity[12..23 = The god each character is linked to]
    if save.Divinity[12 + s] >= 0
        and CustomLists.GodsInfo[floor(save.Divinity[12 + s])][13] == 6:
        this._GenINFO[87] = 1
this._GenINFO.push(0)
this._DL1 = []
this._DL1.push(0)
this._DL1.push(0)
this._GenINFO.push(this._DL1)
this._GenINFO.push(-2)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(79)
this._GenINFO.push(4)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._DL1 = []
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._GenINFO.push(this._DL1)
this._DL1 = []
this._DL1.push("Tot._Dmg:+{%")
this._DL1.push("Sail_Spd:+{%")
this._DL1.push("Divinity:+{%")
this._DL1.push("Bits:+{%")
this._DL1.push("Jade:+{%")
this._DL1.push("Essence:+{%")
this._DL1.push("POW:+{%")
this._DL1.push("R._Exp:+{%")
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DN1 = 0
if (save.CurrentMap < 20 or save.CurrentMap > 23)
    and "Tutorial" not in getCurrentSceneName():
    for index6 in range(15):
        if save.Sailing[0][index6] == -1:
            this._DN1 += 1
    FirebaseStorage.makeRandom(floor(save.TimeAway.GlobalTime / 21600))
    this._GenINFO.push(max(1, min(30, ceil(2 * FirebaseStorage.getRandom() * this._DN1))))
else:
    this._GenINFO.push(0)
this._GenINFO.push(max(0.2 * save.Sailing[1][floor(this._GenINFO[105])], Sailing("BoatValue", 0, 0)))
this._GenINFO.push(this._GenINFO[106]
  * Sailing("TreasureGoldBarConvert", this._GenINFO[105], 0))
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DN1 = 0
for s in range(len(save.Atoms)):
    if save.Atoms[s] > 0.5:
        this._DN1 = s + 1
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(340)
this._GenINFO.push(AtomCollider("AtomsAvailableAtAll", 0, 0) - 4)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._XOnOffAC = 0
if save.OptionsListAccount[132] == 1:
    this._XOnOffAC = 55
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DL1 = []
this._DL1.push("ObolBronze0")
this._DL1.push("ObolBronze0")
this._DL1.push("ObolBronze0")
this._DL1.push("ObolBronze0")
this._DL1.push("ObolBronze0")
this._DL1.push("ObolBronze0")
this._DL1.push("ObolBronze0")
this._DL1.push("ObolBronze0")
this._DL1.push("ObolBronze0")
this._DL1.push("ObolBronze0")
this._DL1.push("ObolBronze0")
this._DL1.push("ObolBronze0")
this._DL1.push("ObolFrog")
this._DL1.push("ObolFrog")
this._DL1.push("ObolFrog")
this._DL1.push("ObolFrog")
this._DL1.push("ObolFrog")
this._DL1.push("ObolFrog")
this._DL1.push("ObolPlatinumCatching")
this._DL1.push("ObolPlatinumCatching")
this._DL1.push("ObolTroll")
this._GenINFO.push(this._DL1)
this._DL1 = []
this._DL1.push(1)
this._DL1.push(3)
this._DL1.push(5)
this._DL1.push(6)
this._DL1.push(7)
this._DL1.push(8)
this._DL1.push(12)
this._DL1.push(13)
this._DL1.push(14)
this._DL1.push(15)
this._DL1.push(16)
this._DL1.push(17)
this._DL1.push(0)
this._DL1.push(4)
this._DL1.push(9)
this._DL1.push(11)
this._DL1.push(18)
this._DL1.push(20)
this._DL1.push(2)
this._DL1.push(19)
this._DL1.push(10)
this._GenINFO.push(this._DL1)
this._DL1 = []
for s in range(12):
    this._DL1.push(round(27 + 36 * (s - 2 * floor(s / 2))))
this._DL1.push(27)
this._DL1.push(63)
this._DL1.push(27)
this._DL1.push(63)
this._DL1.push(27)
this._DL1.push(63)
this._DL1.push(27)
this._DL1.push(63)
this._DL1.push(45)
this._GenINFO.push(this._DL1)
this._DL1 = []
this._DL1.push(98)
this._DL1.push(98)
this._DL1.push(128)
this._DL1.push(128)
this._DL1.push(158)
this._DL1.push(158)
this._DL1.push(188)
this._DL1.push(188)
this._DL1.push(218)
this._DL1.push(218)
this._DL1.push(248)
this._DL1.push(248)
this._DL1.push(279)
this._DL1.push(279)
this._DL1.push(311)
this._DL1.push(311)
this._DL1.push(343)
this._DL1.push(343)
this._DL1.push(377)
this._DL1.push(377)
this._DL1.push(412)
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
this._DL1 = []
this._DL1.push("aObolCircle")
this._DL1.push("aObolCircle")
this._DL1.push("aObolCircle")
this._DL1.push("aObolCircle")
this._DL1.push("aObolCircle")
this._DL1.push("aObolCircle")
this._DL1.push("aObolCircle")
this._DL1.push("aObolCircle")
this._DL1.push("aObolCircle")
this._DL1.push("aObolCircle")
this._DL1.push("aObolCircle")
this._DL1.push("aObolCircle")
this._DL1.push("aObolSquare")
this._DL1.push("aObolSquare")
this._DL1.push("aObolSquare")
this._DL1.push("aObolSquare")
this._DL1.push("aObolSquare")
this._DL1.push("aObolSquare")
this._DL1.push("aObolHexagon")
this._DL1.push("aObolHexagon")
this._DL1.push("aObolSparkle")
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
i = len(save.AchieveReg)
for s in range(i): # walks save.AchieveReg[0..i - 1]
    if save.AchieveReg[s] == -1:
        this._GenINFO[131] += 1
this._GenINFO.push("Buckie_Dumbo,Newbie,Beginner,30th_Percentile,Average,Apprentice,Sorta_Decent,Journeyman,Stylish,Mercenary,Platoon_Leader,Slime_Master,Top_Grill_Chef,Prom_King,Spiral_Ruler,15_Star_General,Presidential,Champion,Demigodly,Super_Champion,Mr_Worldwide,God,Universal_Overlord,Questionable_Ruler_of_All,Final_Destination,The_Singularity,Quantum_Architect,Galaxy_Breaker,Infinite_Jester,Time_Lord_Supreme,Spicy_Flavortown,Legendary_Bigshot,Turbo_Wizard,Mythic_Overdrive,Dimension_Bender,Cosmic_Tyrant,The_Grand_Unifier,Oblivion_Sovereign,Reality_Shaper,Eternal_Monarch,Starlight_Titan,Chaos_Incarnate,Alpha_and_Omega,Prism_Dominator,Hypernova_Kingpin,Paradox_Commander,Dream_Eater_Prime,Supreme_Existential,Beyond_Imagination,Origin_of_All,The_Absolute_Unit,uhh,huh,wow,no_way,beter_griffin")
if "Tutorial" not in getCurrentSceneName():
    this._GenINFO.push(-1)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push([])
    this._GenINFO[137].push(350)
    this._GenINFO[137].push(100)
    this._GenINFO[137].push(40)
    this._GenINFO[137].push(40)
    this._GenINFO[137].push(9)
    this._GenINFO[137].push(9)
    this._GenINFO[137].push(9)
    this._GenINFO[137].push(6.62)
    this._GenINFO[137].push(6.62)
    this._GenINFO[137].push(6.62)
    this._GenINFO[137].push(6.62)
    this._GenINFO.push([])
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    if null == FirebaseStorage.getCompanionInfoMe():
        this._GenINFO.push(0)
    else:
        this._GenINFO.push(max(ceil((len(FirebaseStorage.getCompanionInfoMe()) - 24)
          / 8), 0))
    this._GenINFO.push(-1)
    this._GenINFO.push(-1)
    this._GenINFO.push("none")
    this._GenINFO.push(0)
    this._GenINFO.push([])
    this._GenINFO.push([])
    this._GenINFO.push([])
    this._GenINFO.push(0)
    this._GenINFO.push(10)
    this._GenINFO.push(0)
    this._GenINFO.push(FirebaseStorage.getCurrentCompanion())
    this._GenINFO.push(0)
    this._GenINFO.push(-1)
    this._DL1 = FirebaseStorage.getCompanionInfoMe()
    if null != this._DL1 and this._GenINFO[154] in this._DL1:
        this._GenINFO[156] = this._DL1.indexOf(this._GenINFO[154])
    this._GenINFO.push(38)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push([])
    this._GenINFO.push([])
    this._GenINFO.push(-1)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push([])
    r = cache.DNSM
    r.CompanionLVz = new StringMap()
    this._DL1 = []
    this._DL2 = FirebaseStorage.getCompanionInfoMe()
    if null == this._DL2:
        this._DL2 = []
    for s in range(len(this._DL2)):
        this._DL1.push(str(this._DL2[s]).split(",")[0])
        r = cache.DNSM.CompanionLVz
        o = str(str(this._DL2[s]).split(",")[0])
        r[o] = max(cache.DNSM.CompanionLVz[str(str(this._DL2[s]).split(",")[0])], str(this._DL2[s]).split(",")[4])
    this._GenINFO[167] = this._DL1
    this._DL1 = []
    r = cache.DNSM
    temp = new StringMap()
    r.CompanionBon = temp
    for s in range(len(CustomLists.CompanionDB)):
        if s in this._GenINFO[167]:
            if cache.DNSM.CompanionLVz[str(s)] == 1:
                r = cache.DNSM.CompanionBon
                r[str(s)] = CustomLists.CompanionDB[s][11]
            else:
                r = cache.DNSM.CompanionBon
                r[str(s)] = CustomLists.CompanionDB[s][2]
    if save.CurrentMap == 41:
        this._DL3 = str(save.OptionsListAccount[606]).split(",")
        this._DN7 = len(this._DL3)
        for s in range(floor(this._DN7)):
            if this._DL3[round(this._DN7 - (s + 1))] in this._GenINFO[167]
                or str(this._DL3[round(this._DN7 - (s + 1))]) in "11 150 151 152 164 165 166".split(" "):
                this._DL3.splice(round(this._DN7 - (s + 1)), 1)
        save.OptionsListAccount[606] = ""
        for s in range(len(this._DL3)):
            save.OptionsListAccount[606] = if s == 0 then str(this._DL3[s]) else save.OptionsListAccount[606]
              + ("," + this._DL3[s])
    i = len(str(save.OptionsListAccount[606]).split(","))
    for s in range(i):
        r = cache.DNSM.CompanionBon
        o = str(str(save.OptionsListAccount[606]).split(",")[s])
        r[o] = CustomLists.CompanionDB[floor(str(save.OptionsListAccount[606]).split(",")[s])][2]
    runLater(8000, this.actor) given t:
        if FirebaseStorage.getServerVarLoad("abc") == 143:
            this._DL1 = []
            this._DL2 = FirebaseStorage.getCompanionInfoMe()
            if null == this._DL2:
                this._DL2 = []
            i = len(this._DL2)
            for n in range(i):
                this._DL1.push(str(this._DL2[n]).split(",")[0])
            if Companions(0 = King Doot) == 1 and 0 not in this._DL1:
                FirebaseStorage.requestLoot("yes")
                t = GameModel.get().scenes[10].getID()
                a = 0
                n = 0
                i = 0
                if null == a:
                    a = 0
                if null == n:
                    n = 0
                if null == i:
                    i = 0
                s = createFadeOut(0.5, i << 16 | n << 8 | a)
                a = 0
                n = 0
                i = 0
                if null == n:
                    n = 0
                if null == i:
                    i = 0
                switchScene(
                    t, s,
                    createFadeIn(0.5, i << 16 | n << 8 | a)
                )
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push("DOOT_GUARANTEE;temp")
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push([])
    this._GenINFO[174].push("")
    this._GenINFO[174].push("")
    this._GenINFO[174].push("")
    this._GenINFO.push([])
    this._GenINFO[175].push("")
    this._GenINFO[175].push("")
    this._GenINFO[175].push("")
    this._GenINFO.push([])
    this._GenINFO[176].push(0)
    this._GenINFO[176].push(0)
    this._GenINFO.push([])
    this._GenINFO[177].push(1)
    this._GenINFO[177].push(0)
    this._GenINFO[177].push(1)
    this._GenINFO.push(0)
    this._GenINFO.push([])
    this._GenINFO.push(0)
    this._GenINFO.push(-1)
    this._GenINFO.push(-1)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(100)
    this._GenINFO.push("LIL_BOAT,BOATY_BOAT,IRON_SHIP,GILDED_CRUISER,TITAN_VESSEL,LORDS_WARSHIP,_UNDEAD_BATTALION")
    this._GenINFO.push(0)
    this._GenINFO.push(new StringMap())
    this._GenINFO.push("temp")
    this._GenINFO.push(0)
    this._GenINFO.push("temp")
    this._GenINFO.push(0)
    this._GenINFO.push("reset")
    this._GenINFO.push(-1)
    this._GenINFO.push([])
    this._GenINFO[195].push(400)
    this._GenINFO[195].push(451)
    this._GenINFO[195].push(502)
    this._GenINFO[195].push(553)
    this._GenINFO[195].push(604)
    this._GenINFO[195].push(655)
    this._GenINFO[195].push(706)
    this._GenINFO[195].push(757)
    this._GenINFO[195].push(808)
    this._GenINFO[195].push(859)
    this._GenINFO[195].push(910)
    this._GenINFO[195].push(961)
    this._GenINFO[195].push(1012)
    this._GenINFO[195].push(1063)
    this._GenINFO.push([])
    this._GenINFO[196].push(0)
    this._GenINFO[196].push(0)
    this._GenINFO[196].push(0)
    this._GenINFO[196].push(0)
    this._GenINFO[196].push(0)
    this._GenINFO[196].push(0)
    this._GenINFO[196].push(0)
    this._GenINFO[196].push(0)
    this._GenINFO[196].push(0)
    this._GenINFO[196].push(0)
    this._GenINFO[196].push(0)
    this._GenINFO[196].push(0)
    this._GenINFO[196].push(0)
    this._GenINFO[196].push(0)
    this._GenINFO.push(0)
    this._GenINFO.push([])
    this._GenINFO[198].push(FirebaseStorage.getCompanionGuarantee(202))
    this._GenINFO[198].push(FirebaseStorage.getCompanionGuarantee(203))
    this._GenINFO[198].push(FirebaseStorage.getCompanionGuarantee(204))
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(1)
    this._GenINFO.push(0)
    this._GenINFO.push(round(save.OptionsListAccount[413]))
    this._GenINFO.push(-1)
    this._GenINFO.push(0)
    this._GenINFO.push(1)
    this._GenINFO.push(0)
    for s in range(12): # walks save.Divinity[12..23 = The god each character is linked to]
        if save.Divinity[12 + s] >= 0
            and CustomLists.GodsInfo[floor(save.Divinity[12 + s])][13] == 8:
            this._GenINFO[207] = 1
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
for s in range(12): # walks save.Divinity[12..23 = The god each character is linked to]
    if save.Divinity[12 + s] >= 0
        and CustomLists.GodsInfo[floor(save.Divinity[12 + s])][13] == 8:
        this._GenINFO[210] = 1
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._UIinventory13 = []
this._UIinventory13On = []
this._UIinventory13.push(addImgInst("Map_ui.png"))
this._UIinventory13On.push(0)
this._DL1 = []
this._DL2 = []
for s in range(30):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for s in range(20):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for s in range(20):
    this._DL1.push(addImgInst("MapPoint.png"))
    this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for s in range(20):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for s in range(20):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for s in range(20):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for s in range(20):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for s in range(20):
    this._DL1.push(addImgInst("SailBlk.png"))
    this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for s in range(16):
    this._DL1.push(addImgInst("MapPointB.png"))
    this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
t = 0
while t < 18:
    s = t
    t += 1
    if s == 999:
        this._DL1.push(new BitmapWrapper(new Bitmap(getSubImage(getExternalImage("MapCloud.png"), floor(0 / Engine.SCALE), floor(54 / Engine.SCALE), floor(275 / Engine.SCALE), floor(84 / Engine.SCALE)))))
        AdjustImgInst("width", this._DL1[0], 100)
        AdjustImgInst("height", this._DL1[0], 100)
    elif s < 15:
        this._DL1.push(addImgInst("MapCloud.png"))
    else:
        this._DL1.push(addImgInst("MapCloudB.png"))
    this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for s in range(16):
    this._DL1.push(addImgInst("MapCloudbar.png"))
    this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for s in range(16):
    this._DL1.push(addImgInst("PetTerritoryBar11.png"))
    this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._UIinventory13.push(addImgInst("SailLootPile.png"))
this._UIinventory13On.push(0)
this._DL1 = []
this._DL2 = []
for s in range(33):
    this._DL1.push(addImgInst("SailT" + s + ".png"))
    this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._UIinventory13.push(addImgInst("SailChestBG.png"))
this._UIinventory13On.push(0)
this._UIinventory13.push(addImgInst("Blank.png"))
this._UIinventory13On.push(0)
this._DL1 = []
this._DL2 = []
for s in range(30):
    this._DL1.push(addImgInst("SailChest0.png"))
    this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._UIinventory13.push(addImgInst("Blank.png"))
this._UIinventory13On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._UIinventory13.push(addImgInst("MapCover.png"))
this._UIinventory13On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("MapTabz0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("MapTabz1.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("ServerB2.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("ServerB2.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("ServerB2.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("ServerB2.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("ServerB2.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("ServerB2.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._UIinventory13.push(addImgInst("CaptainCard.png"))
this._UIinventory13On.push(0)
this._UIinventory13.push(addImgInst("Blank.png"))
this._UIinventory13On.push(0)
this._UIinventory13.push(addImgInst("SailT0.png"))
this._UIinventory13On.push(0)
this._UIinventory13.push(addImgInst("IslandInfoBox.png"))
this._UIinventory13On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("TaskCheck1.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("TaskCheck1.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("TaskCheck1.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("TaskCheck1.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("ArtiDisp.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
if "Tutorial" in getCurrentSceneName():
    this._DL1.push(addImgInst("Blank.png"))
else:
    this._DL1.push(addImgInst("SailChest" + save.OptionsListAccount[127] + ".png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._UIinventory13.push(addImgInst("GamingBG.png"))
this._UIinventory13On.push(0)
this._DL1 = []
this._DL2 = []
for s in range(40):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._UIinventory13.push(addImgInst("Blank.png"))
this._UIinventory13On.push(0)
this._DL1 = []
this._DL2 = []
for s in range(20):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("LogCard0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("LogCard0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("LogCard0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("LogCard0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("LogCard0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("LogCard0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("LogCard0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("LogCard0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("LogCard0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("LogCard0.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._UIinventory13.push(addImgInst("PongBall.png"))
this._UIinventory13On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("PongPaddle.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PongPaddle.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("DivBut0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("DivBut1.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("DivBut2.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("DivBox" + save.Number2Letter[27] + ".png"))
this._DL2.push(0)
this._DL1.push(addImgInst("DivBox" + save.Number2Letter[28] + ".png"))
this._DL2.push(0)
this._DL1.push(addImgInst("DivBox" + save.Number2Letter[29] + ".png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._UIinventory13.push(addImgInst("Blank.png"))
this._UIinventory13On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
i = len(save.GetPlayersUsernames)
for s in range(i): # walks save.GetPlayersUsernames[0..i - 1]
    this._UIinventory13[51][s] = addImgInst("headBIG.png")
    r = save.PlayerDATABASE
    temp = r[str(save.GetPlayersUsernames[s])].CharacterClass
    save.DummyNumber = temp
    if save.DummyNumber < 5:
        setFilterForImage(
            this._UIinventory13[51][s],
            createHueFilter(10)
        )
    elif save.DummyNumber < 6:
        setFilterForImage(
            this._UIinventory13[51][s],
            createHueFilter(136)
        )
    elif save.DummyNumber < 18:
        setFilterForImage(
            this._UIinventory13[51][s],
            createHueFilter(182)
        )
    elif save.DummyNumber < 30:
        setFilterForImage(
            this._UIinventory13[51][s],
            createHueFilter(300)
        )
    elif save.DummyNumber < 250:
        setFilterForImage(
            this._UIinventory13[51][s],
            createHueFilter(90)
        )
    AdjustImgInst("width", this._UIinventory13[51][s], 50)
    AdjustImgInst("height", this._UIinventory13[51][s], 50)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
runLater(100, this.actor) given t:
    if (save.CurrentMap < 20 or save.CurrentMap > 23)
        and "Tutorial" not in getCurrentSceneName():
        save.dummyActor = []
        i = save.dummyActor
        s = save.OtherPlayers
        i.push(s[str(save.UserInfo[0])].ActorEvents_20._HelmetActor)
        t = []
        i = Engine.engine
        save.DummyList = t
        save.DummyList.push(save.dummyActor[0].getAnimation())
        save.DummyList.push(save.dummyActor[0].getCurrentFrame())
        save.dummyActor[0].setAnimation("1")
        for index7 in range(len(save.GetPlayersUsernames)):
            s = save.PlayerDATABASE
            if "Blank" != s[str(save.GetPlayersUsernames[index7])].EquipmentOrder[0][8]:
                i = save.PlayerDATABASE
                i = "EquipmentHats38" != i[str(save.GetPlayersUsernames[index7])].EquipmentOrder[0][8]
            else:
                i = false
            if i:
                i = Engine.engine
                s = save.PlayerDATABASE
                save.DummyText = str(s[str(save.GetPlayersUsernames[index7])].EquipmentOrder[0][8])
            else:
                i = Engine.engine
                s = save.PlayerDATABASE
                save.DummyText = str(s[str(save.GetPlayersUsernames[index7])].EquipmentOrder[0][0])
            if "Blank" != save.DummyText:
                i = save.dummyActor[0]
                s = save.ItemDefinitionsGET
                i.setCurrentFrame(floor(s[save.DummyText].ID + 2))
            else:
                save.dummyActor[0].setCurrentFrame(0)
            this._UIinventory13[52][index7] = new BitmapWrapper(new Bitmap(getImageForActor(save.dummyActor[0])))
            this._UIinventory13[59][index7] = new BitmapWrapper(new Bitmap(getImageForActor(save.dummyActor[0])))
            this._UIinventory13[52][index7].set_scaleY(1)
            this._UIinventory13[52][index7].set_scaleX(1)
            this._UIinventory13[59][index7].set_scaleY(2)
            this._UIinventory13[59][index7].set_scaleX(2)
        save.dummyActor[0].setAnimation(str(save.DummyList[0]))
        save.dummyActor[0].setCurrentFrame(floor(save.DummyList[1]))
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._UIinventory13.push(addImgInst("DivBoxD.png"))
this._UIinventory13On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for s in range(10):
    this._DL1.push(addImgInst("DivGod" + s + ".png"))
    this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._UIinventory13.push(addImgInst("DivLinkBG.png"))
this._UIinventory13On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
for s in range(len(save.GetPlayersUsernames)):
    this._UIinventory13[58][s] = addImgInst("headBIG.png")
    r = save.PlayerDATABASE
    temp = r[str(save.GetPlayersUsernames[s])].CharacterClass
    save.DummyNumber = temp
    if save.DummyNumber < 5:
        setFilterForImage(
            this._UIinventory13[58][s],
            createHueFilter(10)
        )
    elif save.DummyNumber < 6:
        setFilterForImage(
            this._UIinventory13[58][s],
            createHueFilter(136)
        )
    elif save.DummyNumber < 18:
        setFilterForImage(
            this._UIinventory13[58][s],
            createHueFilter(182)
        )
    elif save.DummyNumber < 30:
        setFilterForImage(
            this._UIinventory13[58][s],
            createHueFilter(300)
        )
    elif save.DummyNumber < 250:
        setFilterForImage(
            this._UIinventory13[58][s],
            createHueFilter(90)
        )
    AdjustImgInst("width", this._UIinventory13[58][s], 100)
    AdjustImgInst("height", this._UIinventory13[58][s], 100)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("ChatPopup9.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for s in range(len(CustomLists.ArtifactInfo)):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for s in range(len(CustomLists.ArtifactInfo)):
    this._DL1.push(addImgInst("Arti" + s + ".png"))
    this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._UIinventory13.push(addImgInst("SlabBG.png"))
this._UIinventory13On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._UIinventory13.push(addImgInst("PetScroll.png"))
this._UIinventory13On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Arti2.png"))
this._DL1.push(addImgInst("Arti10.png"))
this._DL1.push(addImgInst("Arti18.png"))
this._DL1.push(addImgInst("Arti20.png"))
this._DL1.push(addImgInst("Slab4.png"))
this._DL1.push(addImgInst("Slab5.png"))
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._UIinventory13.push(addImgInst("DivBoxB.png"))
this._UIinventory13On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("SailT0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("SailT" + this._GenINFO[105] + ".png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._UIinventory13.push(addImgInst("SailT" + this._GenINFO[105] + ".png"))
this._UIinventory13On.push(0)
if save.CurrentMap == 200 and save.Sailing[3][7] >= 1:
    AdjustImgInst("width", this._UIinventory13[70], 200)
    AdjustImgInst("height", this._UIinventory13[70], 200)
    attachImageToActor(
        this._UIinventory13[70],
        save.OriginPixelActor[6], 1407, 655, 1
    )
    this._UIinventory13On[70] = 1
this._UIinventory13.push(addImgInst("AtomBG.png"))
this._UIinventory13On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("AtomUpg.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("AtomUpg.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("AtomUpg.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("AtomUpg.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._UIinventory13.push(addImgInst("LavaSays.png"))
this._UIinventory13On.push(0)
this._UIinventory13.push(addImgInst("UIObolGlob.png"))
this._UIinventory13On.push(0)
this._UIinventory13.push(addImgInst("UIObolGlobBG.png"))
this._UIinventory13On.push(0)
this._DL1 = []
this._DL2 = []
for s in range(21):
    this._DL1.push(addImgInst(this._GenINFO[123][s] + ".png"))
    this._DL2.push(0)
    setFilterForImage(
        this._DL1[s],
        createBrightnessFilter(0)
    )
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for s in range(21):
    this._DL1.push(addImgInst(this._GenINFO[123][s] + ".png"))
    this._DL2.push(0)
    setFilterForImage(
        this._DL1[s],
        createBrightnessFilter(0)
    )
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for s in range(21):
    this._DL1.push(addImgInst(this._GenINFO[123][s] + ".png"))
    this._DL2.push(0)
    setFilterForImage(
        this._DL1[s],
        createBrightnessFilter(0)
    )
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for s in range(21):
    this._DL1.push(addImgInst(this._GenINFO[123][s] + ".png"))
    this._DL2.push(0)
    setFilterForImage(
        this._DL1[s],
        createBrightnessFilter(0)
    )
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for s in range(21):
    this._DL1.push(addImgInst(this._GenINFO[123][s] + ".png"))
    this._DL2.push(0)
    setFilterForImage(
        this._DL1[s],
        createBrightnessFilter(0)
    )
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for s in range(21):
    this._DL1.push(addImgInst(this._GenINFO[123][s] + ".png"))
    this._DL2.push(0)
    setFilterForImage(
        this._DL1[s],
        createBrightnessFilter(0)
    )
this._UIinventory13.push(this._DL1)
this._UIinventory13On.push(this._DL2)
this._UIinventory13.push(addImgInst("aTabExit.png"))
this._UIinventory13On.push(0)
if save.CurrentMap == 41:
    FirebaseStorage.requestTime()
    this._UIinventory13.push(addImgInst("CompA.png"))
    this._UIinventory13On.push(0)
    this._UIinventory13.push(addImgInst("CompB.png"))
    this._UIinventory13On.push(0)
    this._UIinventory13.push(addImgInst("CompC.png"))
    this._UIinventory13On.push(0)
    this._UIinventory13.push(addImgInst("CompFood0.png"))
    this._UIinventory13On.push(0)
    if round(save.OptionsListAccount[351]) == 0:
        this._UIinventory13.push(addImgInst("Blank.png"))
    else:
        this._UIinventory13.push(addImgInst("CompProg0.png"))
    this._UIinventory13On.push(0)
    this._UIinventory13.push(addImgInst("CompD.png"))
    this._UIinventory13On.push(0)
    this._UIinventory13.push(addImgInst("CompE.png"))
    this._UIinventory13On.push(0)
    this._UIinventory13.push(addImgInst("CompBuy.png"))
    this._UIinventory13On.push(0)
    this._DL1 = []
    this._DL2 = []
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
    this._UIinventory13.push(this._DL1)
    this._UIinventory13On.push(this._DL2)
    this._UIinventory13.push(addImgInst("CompBar.png"))
    this._UIinventory13On.push(0)
    this._UIinventory13.push(addImgInst("CompT.png"))
    this._UIinventory13On.push(0)
    this._DL1 = []
    this._DL2 = []
    this._DL1.push(addImgInst("CompSel.png"))
    this._DL1.push(addImgInst("CompSel.png"))
    this._DL1.push(addImgInst("CompSel.png"))
    this._DL1.push(addImgInst("CompSel.png"))
    this._DL1.push(addImgInst("CompFood0.png"))
    this._DL1.push(addImgInst("CompFood1.png"))
    this._DL1.push(addImgInst("CompFood2.png"))
    this._DL1.push(addImgInst("CompFood3.png"))
    this._DL1.push(addImgInst("CompGetBG.png"))
    this._DL2.push(0)
    this._DL2.push(0)
    this._DL2.push(0)
    this._DL2.push(0)
    this._DL2.push(0)
    this._DL2.push(0)
    this._DL2.push(0)
    this._DL2.push(0)
    this._DL2.push(0)
    this._UIinventory13.push(this._DL1)
    this._UIinventory13On.push(this._DL2)
    this._UIinventory13.push(addImgInst("CompRaffle.png"))
    this._UIinventory13On.push(0)
    this._DL1 = []
    this._DL2 = []
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
    this._UIinventory13.push(this._DL1)
    this._UIinventory13On.push(this._DL2)
    this._TRIGGEREDtext = "z"
    this._customEvent_CompStuff()
    for index8 in range(59):
        save.DummyText = "a"
        save.DummyText3 = "PetInTerritoryBattle"
        createRecycledActor(
            getActorType(1), 0, 0, 0
        )
        getLastCreatedActor().disableActorDrawing()
        this._GenINFO[138].push(getLastCreatedActor())
    if null != FirebaseStorage.getCompanionInfoMe():
        runLater(50, this.actor) given t:
            this._DL1 = FirebaseStorage.getCompanionInfoMe()
            for index9 in range(len(this._DL1)):
                save.DummyText3 = "PetInFenceYard"
                CreateMonster(
                    str(CustomLists.CompanionDB[floor(str(this._DL1[index9]).split(",")[0])][0]), 1,
                    randomInt(
                        floor(save.NodeX[1]),
                        floor(save.NodeLength[1])
                    )
                )
                this._DL3 = []
                this._DL3.push(getLastCreatedActor())
                this._DL3.push(this._DL1[index9])
                this._GenINFO[161].push(this._DL3)
                this._GenINFO[162] = this._DL1
else:
    this._UIinventory13.push(addImgInst("Blank.png"))
    this._UIinventory13On.push(0)
    this._UIinventory13.push(addImgInst("Blank.png"))
    this._UIinventory13On.push(0)
    this._UIinventory13.push(addImgInst("Blank.png"))
    this._UIinventory13On.push(0)
    this._UIinventory13.push(addImgInst("Blank.png"))
    this._UIinventory13On.push(0)
    this._UIinventory13.push(addImgInst("Blank.png"))
    this._UIinventory13On.push(0)
    this._UIinventory13.push(addImgInst("Blank.png"))
    this._UIinventory13On.push(0)
    this._UIinventory13.push(addImgInst("Blank.png"))
    this._UIinventory13On.push(0)
    this._UIinventory13.push(addImgInst("Blank.png"))
    this._UIinventory13On.push(0)
    this._UIinventory13.push(addImgInst("Blank.png"))
    this._UIinventory13On.push(0)
    this._UIinventory13.push(addImgInst("Blank.png"))
    this._UIinventory13On.push(0)
    this._UIinventory13.push(addImgInst("Blank.png"))
    this._UIinventory13On.push(0)
    this._UIinventory13.push(addImgInst("Blank.png"))
    this._UIinventory13On.push(0)
    this._UIinventory13.push(addImgInst("Blank.png"))
    this._UIinventory13On.push(0)
    this._DL1 = []
    this._DL2 = []
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
    this._UIinventory13.push(this._DL1)
    this._UIinventory13On.push(this._DL2)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Sailing)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_press)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_release)
)
runPeriodically(
    200,
    v(this, this._event_02sec), this.actor
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Gaming)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_release2)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_2)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_3)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_DivinitySlab)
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
    this.actor.whenUpdated,
    v(this, this._event_AtomCollider)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_6)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_7)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_GlobalObols)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_8)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Companions)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_9)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_10)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_11)
)
```

**Uses:** `AdjustImgInst`, `AtomCollider`, `Companions`, `CreateMonster`, `Dreamstuff`, `GamingStatType`, `ResearchStuff`, `Sailing`, `Spelunk`, `Thingies`, `_customEvent_CompStuff`, `_customEvent_Divinity`, `_customEvent_GardenETC`, `_customEvent_Sailing`, `addImgInst`, `addListener`, `anchorToScreen`, `charAt`, `disableActorDrawing`, `getAnimation`, `getCurrentFrame`, `getID`, `indexOf`, `push`, `setAnimation`, `setCurrentFrame`, `set_scaleX`, `set_scaleY`, `splice`, `split`, `substring`, `v`  
**Reads:** `AchieveReg`, `Atoms`, `Captains`, `Cards`, `CharacterClass`, `ChestOrder`, `CurrentMap`, `CustomLists`, `DNSM`, `Divinity`, `Dream`, `DummyList`, `DummyNumber`, `DummyNumber5`, `DummyText`, `DummyText3`, `EquipmentOrder`, `FamilyValuesMap`, `Gaming`, `GamingSprout`, `GetPlayersUsernames`, `InvBagsUsed`, `InvStorageUsed`, `InventoryOrder`, `ItemDefinitionsGET`, `Lv0`, `NONdummies`, `NodeLength`, `NodeX`, `Number2Letter`, `ObolEquippedOrder`, `ObolInventoryOrder`, `OptionsListAccount`, `OriginPixelActor`, `OtherPlayers`, `PixelHelperActor`, `PlayerDATABASE`, `Sailing`, `Spelunk`, `StampLevel`, `TimeAway`, `UserInfo`, `dummyActor`  
