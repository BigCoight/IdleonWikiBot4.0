# ActorEvents_548

18 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_BulletMove](#_customevent_bulletmove)
- [_customEvent_EnemyHIT](#_customevent_enemyhit)
- [_customEvent_Lab](#_customevent_lab)
- [_customEvent_PetBreed1](#_customevent_petbreed1)
- [_customEvent_PetDeploying](#_customevent_petdeploying)
- [_customEvent_PetDeploying2](#_customevent_petdeploying2)
- [_customEvent_PetUpg](#_customevent_petupg)
- [_event_](#_event_)
- [_event_007sec](#_event_007sec)
- [_event_Drawing](#_event_drawing)
- [_event_Drawing2](#_event_drawing2)
- [_event_LAB](#_event_lab)
- [_event_PetAbilityHotkey](#_event_petabilityhotkey)
- [_event_PetDeploying](#_event_petdeploying)
- [_event_Released](#_event_released)
- [_event_release](#_event_release)
- [_event_release2](#_event_release2)
- [init](#init)

---

### _customEvent_BulletMove

**Tables:** `PetGenes[*][2]`, `TerritoryInfo[*][*]`

```python
PetGenes_entry = CustomLists.PetGenes[floor(save.PetsStored[floor(this._GenINFO[22][floor(this._DN7)])][1])][2]
if "a" == this._TRIGGEREDtext:
    if this._GenINFO[26][floor(this._DN8)][2] == 8
        and this._GenINFO[26][floor(this._DN8)][7] == 1:
        this._GenINFO[26][floor(this._DN8)][5] += 0.02
        if this._GenINFO[26][floor(this._DN8)][5] >= 1.35:
            this._GenINFO[26][floor(this._DN8)][7] = 0
    if this._GenINFO[26][floor(this._DN8)][2] == 13 and this._GenINFO[126] == 0:
        setYForImage(
            this._GenINFO[26][floor(this._DN8)][0], this._GenINFO[26][floor(this._DN8)][4]
              + 20
            * Math.sin(this._GenINFO[26][floor(this._DN8)][3] / 25)
        )
        if Math.cos(this._GenINFO[26][floor(this._DN8)][3] / 25) < 0:
            this._GenINFO[26][floor(this._DN8)][0].set_rotation(-60
              * pow(abs(Math.cos(this._GenINFO[26][floor(this._DN8)][3] / 25)), 0.5))
        else:
            this._GenINFO[26][floor(this._DN8)][0].set_rotation(60
              * pow(Math.cos(this._GenINFO[26][floor(this._DN8)][3] / 25), 0.5))
elif "b" == this._TRIGGEREDtext:
    if this._GenINFO[26][floor(this._DN8)][2] == 11:
        this._GenINFO[26][floor(this._DN8)][6] += 0.02
        if this._GenINFO[26][floor(this._DN8)][4] >= 370:
            e = 0
            while e < 5:
                t = e++
                this._DN9 = t
                if this._GenINFO[21][6 + t].ActorEvents_1._MonsterHPtot > 0
                    and not str(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][8 + 4 * t]).startswith("Mob"):
                    this._DN3 = 0
                    for index in range(5):
                        if not str(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][8 + 4 * index]).startswith("Mob"):
                            this._DN3 += 1
                    this._DN10 = -35 + (this._GenINFO[25][floor(2
                      * (this._DN3 - 1))] + this._DN9
                      * this._GenINFO[25][floor(2
                      * (this._DN3 - 1) + 1)]
                      + PetStuff("Xoffset_PetDisplay", this._GenINFO[21][floor(this._DN9
                      + 6)].ActorEvents_1._MonsterType, 0, 0))
                    this._TRIGGEREDtext = "e"
                    this._customEvent_PetDeploying2()
            save.PopupType = 0
            save.DummyText2 = "Nuke"
            save.DummyNumber2 = 0
            createRecycledActor(
                getActorType(262), 595, 265, 0
            )
            this._GenINFO[26][floor(this._DN8)][7] = 69
elif "c" == this._TRIGGEREDtext:
    if this._GenINFO[26][floor(this._DN8)][2] == 9:
        this._DN9 = 4
        for index2 in range(5):
            if not (this._GenINFO[21][10 - index2].ActorEvents_1._MonsterHPtot <= 0
                or str(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][24 + 4 * (0 - index2)]).startswith("Mob")):
                break
            this._DN9 = 3 - index2
        if this._DN9 == -1:
            this._DN9 = 6
elif "d" == this._TRIGGEREDtext:
    if this._GenINFO[26][floor(this._DN8)][2] == 10:
        if randomFloat() < 0.1:
            for index3 in range(len(this._GenINFO[26])):
                if this._GenINFO[26][index3][9] != -1
                    and DistanceEqn(this._GenINFO[26][floor(this._DN8)][3], this._GenINFO[26][floor(this._DN8)][4], this._GenINFO[26][index3][3], this._GenINFO[26][index3][4]) < 60
                    and index3 != this._DN8
                    and this._GenINFO[26][index3][12] not in this._GenINFO[26][floor(this._DN8)][13]:
                    this._GenINFO[26][floor(this._DN8)][13].push(this._GenINFO[26][index3][12])
                    this._GenINFO[26][floor(this._DN8)][1] = PetStuff("TotalDMG", "0", this._GenINFO[26][floor(this._DN8)][9], 0)
                      * (1 + 0.5 * len(this._GenINFO[26][floor(this._DN8)][13]))
    elif this._GenINFO[26][floor(this._DN8)][2] == 25:
        this._GenINFO[26][floor(this._DN8)][10] = 0.0167
          + this._GenINFO[26][floor(this._DN8)][10]
        if this._GenINFO[26][floor(this._DN8)][10] > 0.999:
            e = 0
            this._GenINFO[26][floor(this._DN8)][10] = 0
            while e < 5:
                t = e++
                this._DN9 = t
                if this._GenINFO[21][6 + t].ActorEvents_1._MonsterHPtot > 0
                    and not str(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][8 + 4 * t]).startswith("Mob"):
                    this._DN3 = 0
                    for index4 in range(5):
                        if not str(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][8 + 4 * index4]).startswith("Mob"):
                            this._DN3 += 1
                    this._DN10 = -35 + (this._GenINFO[25][floor(2
                      * (this._DN3 - 1))] + this._DN9
                      * this._GenINFO[25][floor(2
                      * (this._DN3 - 1) + 1)]
                      + PetStuff("Xoffset_PetDisplay", this._GenINFO[21][floor(this._DN9
                      + 6)].ActorEvents_1._MonsterType, 0, 0))
                    this._TRIGGEREDtext = "e"
                    this._customEvent_PetDeploying2()
        if this._GenINFO[26][floor(this._DN8)][11] > 0.5:
            this._GenINFO[26][floor(this._DN8)][11] = 0.0167
              + this._GenINFO[26][floor(this._DN8)][11]
            if this._GenINFO[26][floor(this._DN8)][11] > 1.5:
                this._GenINFO[26][floor(this._DN8)][11] = -50
                this._GenINFO[26][floor(this._DN8)][7] = 69
    elif this._GenINFO[26][floor(this._DN8)][2] == 29:
        this._GenINFO[26][floor(this._DN8)][10] = 0.0167
          + this._GenINFO[26][floor(this._DN8)][10]
        if this._GenINFO[26][floor(this._DN8)][10] > 0.999:
            this._GenINFO[26][floor(this._DN8)][10] = 0
            this._DL2 = []
            this._DL2.push(addImgInst("PetBullet0.png"))
            this._DL2.push(PetStuff("TotalDMG", "Basic", this._GenINFO[26][floor(this._DN8)][9], 0))
            this._DL2.push(0)
            this._DL2.push(this._GenINFO[26][floor(this._DN8)][3] + -20)
            this._DL2.push(this._GenINFO[26][floor(this._DN8)][4] - 36)
            if PetStuff("TotalFriendlyEffect", "e", 0, 0) != 0:
                this._DL2[3] += randomInt(15, 40) * pow(-1, randomInt(1, 2))
                this._DL2[4] += randomInt(15, 40) * pow(-1, randomInt(1, 2))
            this._DL2[4] = min(400, max(300, this._DL2[4]))
            this._DL2.push(1.3)
            this._DL2.push(0)
            this._DL2.push(0)
            this._DL2.push(0)
            this._DL2.push(this._GenINFO[26][floor(this._DN8)][9])
            this._DL2.push(0)
            this._DL2.push(0)
            this._DL2.push(this._GenINFO[37])
            this._GenINFO[37] = round(this._GenINFO[37] + 1)
            AdjustImgInst("width", this._DL2[0], 200)
            AdjustImgInst("height", this._DL2[0], 200)
            attachImageToActor(
                this._DL2[0],
                save.OriginPixelActor[7], floor(this._DL2[3]), floor(this._DL2[4]), 1
            )
            this._GenINFO[26].push(this._DL2)
    if this._GenINFO[26][floor(this._DN8)][2] == 30 and randomFloat() < 0.1:
        for index5 in range(len(this._GenINFO[26])):
            if this._GenINFO[26][index5][9] != -1
                and DistanceEqn(this._GenINFO[26][floor(this._DN8)][3], 0, this._GenINFO[26][index5][3], 0) < 30
                and index5 != this._DN8
                and this._GenINFO[26][index5][12] not in this._GenINFO[26][floor(this._DN8)][13]:
                this._GenINFO[26][floor(this._DN8)][13].push(this._GenINFO[26][index5][12])
                if randomFloat() < 0.3:
                    AddPetEffect("c", 9999, 1)
elif "e" == this._TRIGGEREDtext:
    if this._GenINFO[26][floor(this._DN8)][2] == 0:
        s = this._GenINFO[40]
        s[18] = this._GenINFO[40][18] + 1
    elif PetStuff("TotalFriendlyEffect", "j", 0, 0) > 0.5
        and this._GenINFO[26][floor(this._DN8)][2] != 11:
        this._DL1 = []
        for index6 in range(6):
            if save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][index6] != -1
                and save.PixelHelperActor[22].ActorEvents_548._GenINFO[21][index6].ActorEvents_1._MonsterHPtot > 0:
                this._DL1.push(index6)
        if len(this._DL1) != 0
            and (this._DN7 = this._DL1[randomInt(0, len(this._DL1) - 1)], this._DNsafe = save.PetsStored[floor(this._GenINFO[22][floor(this._DN7)])][1], this._DNsafe != 14):
            if this._DNsafe == 15
                or this._DNsafe == 18
                or this._DNsafe == 999
                or this._DNsafe == 16
                and PetStuff("TotalFriendlyEffect", "e", 0, 0) != 0:
                if this._DNsafe == 15
                    or this._DNsafe == 18
                    or this._DNsafe == 16
                    and PetStuff("TotalFriendlyEffect", "e", 0, 0) == 0
                    or this._DNsafe == 999:
                    s = this._GenINFO[40]
                    e = str(save.PetsStored[floor(this._GenINFO[22][floor(this._DN7)])][1])
                    i = this._GenINFO[40]
                    r = i[str(save.PetsStored[floor(this._GenINFO[22][floor(this._DN7)])][1])]
                      + 0.35
                        * (1 + 2 * PetStuff("TotalFriendlyEffect", "c", 0, 0) / 100)
                          * PetGenes_entry
                    s[e] = r
            else:
                this._GenINFO[24][floor(this._DN7)] = min(0.999
                  * PetGenes_entry, this._GenINFO[24][floor(this._DN7)]
                  + 0.35 * (1 + 2 * PetStuff("TotalFriendlyEffect", "c", 0, 0) / 100)
                  * PetGenes_entry)
    if this._GenINFO[26][floor(this._DN8)][2] == 12:
        AddPetEffect("g", 9999, 1)
    this._DN7 = 1
    if this._GenINFO[26][floor(this._DN8)][2] == 11:
        this._DN7 = 8
    for t in range(floor(this._DN7)):
        this._DL1 = []
        if this._DN7 > 1:
            this._DL1.push(this._GenINFO[26][floor(this._DN8)][1]
              * randomFloatBetween(0.85, 1.15))
        else:
            this._DL1.push(this._GenINFO[26][floor(this._DN8)][1])
        if randomFloat() < PetStuff("CritChance", "0", this._GenINFO[26][floor(this._DN8)][9], 0) / 100:
            this._DL1.push(PetStuff("CritDMG", "0", this._GenINFO[26][floor(this._DN8)][9], 0))
            s = this._GenINFO[40]
            s[15] = this._GenINFO[40][15] + 1
            if PetStuff("TotalFriendlyEffect", "k", 0, 0) > 0.5:
                AddPetEffect("l", 9999, 1)
        else:
            this._DL1.push(1)
        if not (this._GenINFO[26][floor(this._DN8)][2] != 8
            and this._GenINFO[26][floor(this._DN8)][2] != 25):
            this._GenINFO[26][floor(this._DN8)][1] = PetStuff("TotalDMG", "0", this._GenINFO[26][floor(this._DN8)][9], 0)
        this._DLsafe = []
        this._DLsafe.push(0)
        this._DLsafe.push(0)
        this._DLsafe.push(0)
        this._DLsafe[0] = 5 * PetStuff("TotalFriendlyEffect", "b", 0, 0)
        if t == 0:
            this._GenINFO[26][floor(this._DN8)][1] *= (1
              + (this._DLsafe[0] + (this._DLsafe[1] + this._DLsafe[2]))
              / 100)
        this._GenINFO[116] += this._GenINFO[26][floor(this._DN8)][1] * this._DL1[1]
        s = this._GenINFO[21]
        r = floor(6 + this._DN9)
        s[r].ActorEvents_1._MonsterHPtot = max(0, (this._GenINFO[21][floor(6
          + this._DN9)].ActorEvents_1._MonsterHPtot
          - this._GenINFO[26][floor(this._DN8)][1]
          * this._DL1[1]))
        this._DL1[0] *= this._DL1[1]
        this._DL1.push(t)
        if this._DN7 == 1:
            this._DL1.push(1)
        else:
            this._DL1.push(0)
        this._DL1.push(this._DN10 + 72)
        this._DL1.push(320)
        this._TRIGGEREDtext = "d"
        this._customEvent_PetDeploying2()
```

**Uses:** `AddPetEffect`, `AdjustImgInst`, `Breeding`, `DistanceEqn`, `PetStuff`, `_customEvent_PetDeploying2`, `addImgInst`, `push`, `set_rotation`  
**Reads:** `CustomLists`, `DummyNumber2`, `DummyText2`, `OriginPixelActor`, `PetsStored`, `PixelHelperActor`, `PopupType`  

### _customEvent_EnemyHIT

**Tables:** `TerritoryInfo[*][3]`

```python
if "1" == this._TRIGGEREDtext and randomFloat() < 0.75:
    this._DL2 = []
    this._DL2.push(addImgInst("PetBullet3.png"))
    if this._GenINFO[10] == 14.5:
        this._DL2.push((1 + (2 * this._GenINFO[66] + pow(this._GenINFO[66], 1.7)))
          * pow(1.0035, this._GenINFO[66]))
    else:
        this._DL2.push(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][3])
    this._DL2[1] *= randomFloatBetween(0.7, 1.3)
    this._DL2.push(3)
    this._DL2.push(67 + 67 * this._GenINFO[26][floor(this._DN8)][10])
    this._DL2.push(365)
    this._DL2.push(-0.015)
    this._DL2.push(1)
    this._DL2.push(0)
    this._DL2.push(0)
    this._DL2.push(-1)
    this._DL2.push(this._GenINFO[26][floor(this._DN8)][10])
    this._DL2.push(this._DL2[3])
    this._DL2.push(this._GenINFO[37])
    this._GenINFO[37] = round(this._GenINFO[37] + 1)
    this._DL2.push(this._TRIGGEREDtext)
    this._DL2[0] = addImgInst("PetBullet" + (this._TRIGGEREDtext + 2) + ".png")
    if this._GenINFO[21][floor(this._DL2[10])].ActorEvents_1._MonsterHPtot > 0:
        GrowImgInstREAL(this._DL2[0], 1, 1, 1, "OriginCentered")
        AdjustImgInst("width", this._DL2[0], 200)
        AdjustImgInst("height", this._DL2[0], 200)
        attachImageToActor(
            this._DL2[0],
            save.OriginPixelActor[7], floor(this._DL2[3]), floor(this._DL2[4]), 1
        )
        if this._GenINFO[126] == 0:
            spinImageBy(this._DL2[0], -72000, 100, Easing.linear)
        this._GenINFO[26].push(this._DL2)
if "2" == this._TRIGGEREDtext:
    this._DL2 = []
    this._DL2.push(addImgInst("PetBullet3.png"))
    if this._GenINFO[10] == 14.5:
        this._DL2.push((1 + (2 * this._GenINFO[66] + pow(this._GenINFO[66], 1.7)))
          * pow(1.0035, this._GenINFO[66]))
    else:
        this._DL2.push(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][3])
    this._DL2[1] *= randomFloatBetween(0.7, 1.3)
    this._DL2.push(3)
    this._DL2.push(66 + 67 * this._GenINFO[26][floor(this._DN8)][10])
    this._DL2.push(365)
    this._DL2.push(-0.25)
    this._DL2.push(1)
    this._DL2.push(0)
    this._DL2.push(0)
    this._DL2.push(-1)
    this._DL2.push(this._GenINFO[26][floor(this._DN8)][10] - 1)
    this._DL2.push(this._DL2[3])
    this._DL2.push(this._GenINFO[37])
    this._GenINFO[37] = round(this._GenINFO[37] + 1)
    this._DL2.push(this._TRIGGEREDtext)
    this._DL2[0] = addImgInst("PetBullet" + (this._TRIGGEREDtext + 2) + ".png")
    if this._DL2[10] >= 0
        and this._GenINFO[21][floor(this._DL2[10])].ActorEvents_1._MonsterHPtot > 0:
        GrowImgInstREAL(this._DL2[0], 1, 1, 1, "OriginCentered")
        AdjustImgInst("width", this._DL2[0], 200)
        AdjustImgInst("height", this._DL2[0], 200)
        attachImageToActor(
            this._DL2[0],
            save.OriginPixelActor[7], floor(this._DL2[3]), floor(this._DL2[4]), 1
        )
        if this._GenINFO[126] == 0:
            spinImageBy(this._DL2[0], -72000, 100, Easing.linear)
        this._GenINFO[26].push(this._DL2)
if "3" == this._TRIGGEREDtext:
    this._TRIGGEREDtext = "d"
    this._customEvent_PetDeploying2()
    if this._GenINFO[21][floor(this._GenINFO[26][floor(this._DN8)][14])].ActorEvents_1._MonsterHPtot <= 0
        or this._GenINFO[21][floor(this._GenINFO[26][floor(this._DN8)][14])].ActorEvents_1._MonsterHPtotal2 == this._GenINFO[21][floor(this._GenINFO[26][floor(this._DN8)][14])].ActorEvents_1._MonsterHPtot:
        this._DL1[0] = -32
    else:
        this._DL1[0] = min(this._GenINFO[21][floor(this._GenINFO[26][floor(this._DN8)][14])].ActorEvents_1._MonsterHPtotal2
          - this._GenINFO[21][floor(this._GenINFO[26][floor(this._DN8)][14])].ActorEvents_1._MonsterHPtot, 0.25
          * this._GenINFO[21][floor(this._GenINFO[26][floor(this._DN8)][14])].ActorEvents_1._MonsterHPtotal2)
        e = this._GenINFO[21]
        i = floor(this._GenINFO[26][floor(this._DN8)][14])
        s = this._GenINFO[21][floor(this._GenINFO[26][floor(this._DN8)][14])].ActorEvents_1._MonsterHPtotal2
        e[i].ActorEvents_1._MonsterHPtot = min(s, (this._GenINFO[21][floor(this._GenINFO[26][floor(this._DN8)][14])].ActorEvents_1._MonsterHPtot
          + 0.25 * this._GenINFO[21][floor(this._GenINFO[26][floor(this._DN8)][14])].ActorEvents_1._MonsterHPtotal2))
    this._DL1[4] = 560
    this._DL1[1] = 0.324
if "4" == this._TRIGGEREDtext:
    this._GenINFO[24][floor(this._GenINFO[26][floor(this._DN8)][10])] = 0.4
      * this._GenINFO[24][floor(this._GenINFO[26][floor(this._DN8)][10])]
if "14" == this._TRIGGEREDtext:
    this._DL1[0] = 0
    for index in range(5):
        if not (this._GenINFO[21][6 + index].ActorEvents_1._MonsterHPtot <= 0
            or this._GenINFO[21][6 + index].ActorEvents_1._MonsterHPtotal2 == this._GenINFO[21][6 + index].ActorEvents_1._MonsterHPtot):
            this._DL1[0] = round(this._DL1[0]
              + min(this._GenINFO[21][6 + index].ActorEvents_1._MonsterHPtotal2
              - this._GenINFO[21][6 + index].ActorEvents_1._MonsterHPtot, 0.25
              * this._GenINFO[21][6 + index].ActorEvents_1._MonsterHPtotal2))
            e = this._GenINFO[21]
            i = this._GenINFO[21][6 + index].ActorEvents_1._MonsterHPtotal2
            e[6 + index].ActorEvents_1._MonsterHPtot = min(i, (this._GenINFO[21][6
              + index].ActorEvents_1._MonsterHPtot
              + 0.1 * this._GenINFO[21][6
              + index].ActorEvents_1._MonsterHPtotal2))
    if this._DL1[0] == 0:
        this._DL1[0] = -32
    this._DL1[1] = 0.324
```

**Uses:** `AdjustImgInst`, `Breeding`, `GrowImgInstREAL`, `_customEvent_PetDeploying2`, `addImgInst`, `push`  
**Reads:** `CustomLists`, `OriginPixelActor`  

### _customEvent_Lab

**Tables:** `JewelDesc`, `JewelDesc[*][0]`, `JewelDesc[*][1]`, `JewelDesc[5][12]`, `JewelDesc[9][12]`, `LabMainBonus`, `LabMainBonus[*][1]`, `LabMainBonus[*][2]`, `LabMainBonus[13][5]`

```python
if "a" in this._TRIGGEREDtext:
    for index in range(19):
        this._DN1 = 60 + index
        if this._DN1 in (60, 67, 68, 76, 999, 999):
            if this._UIinventory12On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory12[floor(this._DN1)])
                this._UIinventory12On[floor(this._DN1)] = 0
        else:
            for index2 in range(len(this._UIinventory12[floor(this._DN1)])):
                if this._UIinventory12On[floor(this._DN1)][index2] == 1:
                    removeImage(this._UIinventory12[floor(this._DN1)][index2])
                    this._UIinventory12On[floor(this._DN1)][index2] = 0
if "y" in this._TRIGGEREDtext:
    for index3 in range(8):
        this._DN1 = 66 + index3
        if this._DN1 != 71:
            if this._DN1 in (60, 67, 68, 999, 999, 999):
                if this._UIinventory12On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory12[floor(this._DN1)])
                    this._UIinventory12On[floor(this._DN1)] = 0
            else:
                for index4 in range(len(this._UIinventory12[floor(this._DN1)])):
                    if this._UIinventory12On[floor(this._DN1)][index4] == 1:
                        removeImage(this._UIinventory12[floor(this._DN1)][index4])
                        this._UIinventory12On[floor(this._DN1)][index4] = 0
if "z" in this._TRIGGEREDtext:
    this._GenINFO[99] = -1
    for index5 in range(5):
        this._DN1 = 74 + index5
        if this._DN1 in (76, 999, 999, 999, 999, 999):
            if this._UIinventory12On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory12[floor(this._DN1)])
                this._UIinventory12On[floor(this._DN1)] = 0
        else:
            for index6 in range(len(this._UIinventory12[floor(this._DN1)])):
                if this._UIinventory12On[floor(this._DN1)][index6] == 1:
                    removeImage(this._UIinventory12[floor(this._DN1)][index6])
                    this._UIinventory12On[floor(this._DN1)][index6] = 0
    this._GenINFO[99] = -1
if "b" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory12[73][0], this.actor, floor(0
      - this._GenINFO[88]), 205, 1)
    this._UIinventory12On[73][0] = 1
    for n in range(2):
        this._DN10 = n
        for index7 in range(len(save.GetPlayersUsernames)):
            if this._UIinventory12On[round(64 + this._DN10)][index7] == 1:
                removeImage(this._UIinventory12[round(64 + this._DN10)][index7])
                this._UIinventory12On[round(64 + this._DN10)][index7] = 0
            if len(save.GetPlayersUsernames) > index7:
                if this._DN10 == 0:
                    AdjustImgInst("height", this._UIinventory12[round(64
                      + this._DN10)][index7], 100)
                    AdjustImgInst("width", this._UIinventory12[round(64
                      + this._DN10)][index7], 100)
                attachImageToActor(
                    this._UIinventory12[round(64 + this._DN10)][index7], this.actor,
                    floor(Labb("Player", "X", index7, 0)
                      - 33 + 22 * (1 - this._DN10)
                      - this._GenINFO[88]),
                    floor(Labb("Player", "Y", index7, 0)
                      + 36 * (1 - this._DN10)
                      - 43), 1
                )
                this._UIinventory12On[round(64 + this._DN10)][index7] = 1
    for n in range(12):
        this._DN10 = n
        if this._UIinventory12On[65][floor(this._DN10)] == 1:
            if this._DN10 == 0:
                setOrderForImage(
                    this._UIinventory12[65][floor(this._DN10)],
                    getOrderForImage(this._UIinventory12[61][0]) + 1
                )
            else:
                setOrderForImage(
                    this._UIinventory12[65][floor(this._DN10)],
                    getOrderForImage(this._UIinventory12[65][floor(this._DN10 - 1)]) + 1
                )
        if this._UIinventory12On[64][floor(this._DN10)] == 1:
            if this._DN10 == 0:
                setOrderForImage(
                    this._UIinventory12[64][floor(this._DN10)],
                    getOrderForImage(this._UIinventory12[61][0]) + 1
                )
            else:
                setOrderForImage(
                    this._UIinventory12[64][floor(this._DN10)],
                    getOrderForImage(this._UIinventory12[65][floor(this._DN10 - 1)]) + 1
                )
    for n in range(len(CustomLists.LabMainBonus)):
        this._DN10 = n
        n = 0
        while n < 2:
            r = n
            n += 1
            if r == 0 and this._GenINFO[92][floor(this._DN10)] == 1:
                this._UIinventory12[69 + r][floor(this._DN10)] = addImgInst("LabBonusB1.png")
            attachImageToActor(
                this._UIinventory12[69 + r][floor(this._DN10)], this.actor,
                floor(CustomLists.LabMainBonus[floor(this._DN10)][1]
                  - 38 + (6 * r - this._GenINFO[88])),
                floor(CustomLists.LabMainBonus[floor(this._DN10)][2] - 38 + 6 * r), 1
            )
            this._UIinventory12On[69 + r][floor(this._DN10)] = 1
            if r == 1:
                if this._GenINFO[92][floor(this._DN10)] == 0:
                    setFilterForImage(
                        this._UIinventory12[69 + r][floor(this._DN10)],
                        createBrightnessFilter(this._GenINFO[94])
                    )
                else:
                    clearFiltersForImage(this._UIinventory12[69 + r][floor(this._DN10)])
    for n in range(len(CustomLists.JewelDesc)):
        this._DN10 = n
        if save.Lab[14][n] == 1:
            attachImageToActor(
                this._UIinventory12[72][floor(this._DN10)], this.actor,
                floor(CustomLists.JewelDesc[floor(this._DN10)][0]
                  - 34 + (0 - this._GenINFO[88])),
                floor(CustomLists.JewelDesc[floor(this._DN10)][1] - 34), 1
            )
            this._UIinventory12On[72][floor(this._DN10)] = 1
            if this._GenINFO[92][floor(this._DN10 + len(CustomLists.LabMainBonus))] == 0:
                setFilterForImage(
                    this._UIinventory12[72][floor(this._DN10)],
                    createBrightnessFilter(this._GenINFO[94])
                )
            else:
                clearFiltersForImage(this._UIinventory12[72][floor(this._DN10)])
    if this._UIinventory12On[60] == 1:
        setOrderForImage(
            this._UIinventory12[60],
            getOrderForImage(this._UIinventory12[70][len(CustomLists.LabMainBonus) - 1])
        )
        for index8 in range(len(CustomLists.JewelDesc)):
            if this._UIinventory12On[72][index8] == 1:
                setOrderForImage(
                    this._UIinventory12[72][index8],
                    getOrderForImage(this._UIinventory12[60]) - 1
                )
    attachImageToActor(this._UIinventory12[67], this.actor, 9, 459, 1)
    this._UIinventory12On[67] = 1
    AdjustImgInst("width", this._UIinventory12[67], 7700)
    attachImageToActor(this._UIinventory12[68], this.actor, round(9
      + this._GenINFO[88] / this._GenINFO[89]
      * 746), 459, 1)
    this._UIinventory12On[68] = 1
    for n in range(len(this._UIinventory12[71])):
        clearFiltersForImage(this._UIinventory12[71][n])
        if n != 0:
            setFilterForImage(
                this._UIinventory12[71][n],
                createBrightnessFilter(-33)
            )
if "c" in this._TRIGGEREDtext:
    for n in range(len(save.GetPlayersUsernames)):
        attachImageToActor(this._UIinventory12[74][n], this.actor, 11 + 64 * n, 77, 1)
        this._UIinventory12On[74][n] = 1
        setOrderForImage(
            this._UIinventory12[74][n],
            getOrderForImage(this._UIinventory12[64][0])
        )
    e = 0
    while e < len(save.GetPlayersUsernames):
        e += 1
        this._TRIGGEREDtext = "e"
        this._customEvent_Lab2()
    for n in range(2):
        this._DN10 = n
        for index9 in range(len(save.GetPlayersUsernames)):
            if this._UIinventory12On[round(64 + this._DN10)][index9] == 1:
                removeImage(this._UIinventory12[round(64 + this._DN10)][index9])
                this._UIinventory12On[round(64 + this._DN10)][index9] = 0
            if len(save.GetPlayersUsernames) > index9:
                if this._DN10 == 0:
                    AdjustImgInst("height", this._UIinventory12[round(64
                      + this._DN10)][index9], 100)
                    AdjustImgInst("width", this._UIinventory12[round(64
                      + this._DN10)][index9], 100)
                attachImageToActor(this._UIinventory12[round(64
                  + this._DN10)][index9], this.actor, floor(8
                  + 64 * index9 + 22 * (1 - this._DN10)), floor(103
                  + 36 * (1 - this._DN10) - 39), 1)
                this._UIinventory12On[round(64 + this._DN10)][index9] = 1
    for n in range(len(this._UIinventory12[71])):
        clearFiltersForImage(this._UIinventory12[71][n])
        if n != 1:
            setFilterForImage(
                this._UIinventory12[71][n],
                createBrightnessFilter(-33)
            )
if "d" in this._TRIGGEREDtext:
    LabMainBonus_value = 12 + len(CustomLists.LabMainBonus)
    this._GenINFO[84] = []
    this._GenINFO[85] = []
    for n in range(len(save.GetPlayersUsernames)):
        if (n in this._GenINFO[98] or Divinity("Bonus_MAJOR", n, 2) == 1 or "Laboratory" == save.AFKtarget and save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == n)
            and DistanceEqn(43, 229, Labb("Player", "X", n, 0), Labb("Player", "Y", n, 0)) < Labb("Dist", "Player", n, 0):
            this._DL1 = []
            this._DL1.push(12)
            this._DL1.push(n)
            this._DL1.push(0)
            this._DL1.push(len(this._GenINFO[84]))
            this._GenINFO[84].push(this._DL1)
            this._GenINFO[85].push(n)
            break
    for n in range(len(this._GenINFO[93])):
        this._GenINFO[93][n] = 0
    for n in range(len(save.GetPlayersUsernames)):
        if len(this._GenINFO[85]) > n:
            this._DN9 = this._GenINFO[85][n]
            for index10 in range((12 + (len(CustomLists.LabMainBonus) + len(CustomLists.JewelDesc)))):
                this._DN10 = index10
                if this._DN10 not in this._GenINFO[85]:
                    if this._DN10 < 12:
                        if this._DN10 < len(save.GetPlayersUsernames)
                            and (this._DN10 in this._GenINFO[98] or Divinity("Bonus_MAJOR", this._DN10, 2) == 1 or "Laboratory" == save.AFKtarget and save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == this._DN10)
                            and DistanceEqn(Labb("Player", "X", this._DN9, 0), Labb("Player", "Y", this._DN9, 0), Labb("Player", "X", this._DN10, 0), Labb("Player", "Y", this._DN10, 0)) < Labb("Dist", "Player", this._DN10, 0):
                            this._DL1 = []
                            this._DL1.push(this._DN9)
                            this._DL1.push(this._DN10)
                            this._DL1.push(0)
                            this._DL1.push(len(this._GenINFO[84]))
                            this._GenINFO[84].push(this._DL1)
                            this._GenINFO[85].push(index10)
                    elif this._DN10 < LabMainBonus_value:
                        if this._GenINFO[93][floor(this._DN10 - 12)] == 0
                            and DistanceEqn(Labb("Player", "X", this._DN9, 0), Labb("Player", "Y", this._DN9, 0), CustomLists.LabMainBonus[floor(this._DN10 - 12)][1], CustomLists.LabMainBonus[floor(this._DN10 - 12)][2]) < Labb("Dist", "Bonus", this._DN10 - 12, 0):
                            this._DL1 = []
                            this._DL1.push(this._DN9)
                            this._DL1.push(this._DN10)
                            this._DL1.push(0)
                            this._DL1.push(len(this._GenINFO[84]))
                            this._GenINFO[84].push(this._DL1)
                            this._GenINFO[93][floor(this._DN10 - 12)] = 1
                    elif this._GenINFO[93][floor(this._DN10 - 12)] == 0
                        and save.Lab[14][floor(this._DN10 - (len(CustomLists.LabMainBonus) + 12))] == 1
                        and DistanceEqn(Labb("Player", "X", this._DN9, 0), Labb("Player", "Y", this._DN9, 0), CustomLists.JewelDesc[floor(this._DN10 - LabMainBonus_value)][0], CustomLists.JewelDesc[floor(this._DN10 - LabMainBonus_value)][1]) < Labb("Dist", "Gem", this._DN10 - LabMainBonus_value, 0):
                        this._DL1 = []
                        this._DL1.push(this._DN9)
                        this._DL1.push(this._DN10)
                        this._DL1.push(0)
                        this._DL1.push(len(this._GenINFO[84]))
                        this._GenINFO[84].push(this._DL1)
                        this._GenINFO[93][floor(this._DN10 - 12)] = 1
    i = len(this._GenINFO[93])
    for n in range(i):
        if this._GenINFO[92][n] == 1:
            this._GenINFO[93][n] = 1
    e = 0
    while e < 100:
        n = e
        e += 1
        if n < len(this._GenINFO[84]):
            if this._GenINFO[84][n][0] < 12:
                this._DN1 = Labb("Player", "X", this._GenINFO[84][n][0], 0)
                this._DN2 = Labb("Player", "Y", this._GenINFO[84][n][0], 0)
            else:
                this._DN1 = 43
                this._DN2 = 229
            if this._GenINFO[84][n][1] < 12:
                this._DN3 = Labb("Player", "X", this._GenINFO[84][n][1], 0)
                this._DN4 = Labb("Player", "Y", this._GenINFO[84][n][1], 0)
            elif this._GenINFO[84][n][1] < LabMainBonus_value:
                this._DN5 = this._GenINFO[84][n][1] - 12
                this._DN3 = CustomLists.LabMainBonus[floor(this._DN5)][1]
                this._DN4 = CustomLists.LabMainBonus[floor(this._DN5)][2]
                this._GenINFO[93][floor(this._DN5)] = 0
                if this._GenINFO[92][floor(this._DN5)] == 0:
                    this._GenINFO[92][floor(this._DN5)] = 1
                    if this._DN5 == 10:
                        this._GenINFO[111] = 1
                    elif this._DN5 != 9:
                        if this._DN5 == 13:
                            s = cache.DNSM
                            if cache.DNSM.LabMFbonuses is set:
                                s = cache.DNSM.LabMFbonuses
                                s[13] = CustomLists.LabMainBonus[13][5]
                        elif this._DN5 == 7:
                            this._GenINFO[112] = 1
                        elif this._DN5 == 8:
                            s = cache.DNSM
                            if cache.DNSM.LabMFbonuses is set:
                                s = cache.DNSM.LabMFbonuses
                                s[8] = 1.5 + MainframeBonus(119) / 100
                    if "d*" != this._TRIGGEREDtext:
                        removeImage(this._UIinventory12[69][floor(this._DN5)])
                        this._UIinventory12[69][floor(this._DN5)] = addImgInst("LabBonusB1.png")
                        clearFiltersForImage(this._UIinventory12[70][floor(this._DN5)])
                        attachImageToActor(
                            this._UIinventory12[69][floor(this._DN5)], this.actor,
                            floor(CustomLists.LabMainBonus[floor(this._DN5)][1]
                              - 38 + (0 - this._GenINFO[88])),
                            floor(CustomLists.LabMainBonus[floor(this._DN5)][2] - 38), 1
                        )
                        setOrderForImage(
                            this._UIinventory12[69][floor(this._DN5)],
                            getOrderForImage(this._UIinventory12[70][floor(this._DN5)])
                              - 1
                        )
                        if save.QuestComplete.Gobo5 == 0:
                            save.QuestStatus.Gobo5[1] += 1
            else:
                this._DN5 = this._GenINFO[84][n][1] - LabMainBonus_value
                this._DN3 = CustomLists.JewelDesc[floor(this._DN5)][0]
                this._DN4 = CustomLists.JewelDesc[floor(this._DN5)][1]
                this._GenINFO[93][floor(this._DN5 + len(CustomLists.LabMainBonus))] = 0
                if this._DN5 == 5:
                    s = cache.DNSM
                    if cache.DNSM.LabMFbonuses is set:
                        s = cache.DNSM.LabMFbonuses
                        s[105] = CustomLists.JewelDesc[5 = Dist][12]
                            * MainframeBonus(8)
                elif this._DN5 == 9:
                    i = cache.DNSM
                    if cache.DNSM.LabMFbonuses is set:
                        i = cache.DNSM.LabMFbonuses
                        i[109] = CustomLists.JewelDesc[9][12]
                            * MainframeBonus(8)
                elif this._DN5 == 16:
                    this._GenINFO[113] = 1
                if this._GenINFO[92][floor(this._DN5 + len(CustomLists.LabMainBonus))] == 0:
                    this._GenINFO[92][floor(this._DN5
                      + len(CustomLists.LabMainBonus))] = 1
                    if "d*" != this._TRIGGEREDtext:
                        clearFiltersForImage(this._UIinventory12[72][floor(this._DN5)])
            if "d*" != this._TRIGGEREDtext:
                if this._UIinventory12On[66][n] == 0:
                    setOriginForImage(this._UIinventory12[66][n], 0, 8
                      / (2 * Engine.SCALE))
                    attachImageToActor(this._UIinventory12[66][n], this.actor, floor(this._DN1
                      - this._GenINFO[88]), floor(this._DN2), 1)
                    setOrderForImage(
                        this._UIinventory12[66][n],
                        getOrderForImage(this._UIinventory12[61][0]) + 1
                    )
                else:
                    setXForImage(this._UIinventory12[66][n], this._DN1
                      - this._GenINFO[88])
                    setYForImage(this._UIinventory12[66][n], this._DN2)
                this._DN5 = 57.29577951308402
                  * Math.atan2(this._DN4 - this._DN2, this._DN3 - this._DN1)
                spinImageTo(this._UIinventory12[66][n], this._DN5, 0, Easing.linear)
                AdjustImgInst("width", this._UIinventory12[66][n], 100
                  * floor(sqrt(pow(abs(this._DN4 - this._DN2), 2)
                  + pow(abs(this._DN3 - this._DN1), 2))))
                this._UIinventory12On[66][n] = 1
        elif "d*" != this._TRIGGEREDtext:
            if this._UIinventory12On[66][n] != 1:
                break
            removeImage(this._UIinventory12[66][n])
            this._UIinventory12On[66][n] = 0
    for n in range(len(this._GenINFO[93])):
        if this._GenINFO[93][n] == 1:
            this._DN5 = n
            this._GenINFO[92][floor(this._DN5)] = 0
            this._GenINFO[93][floor(this._DN5)] = 0
            if this._DN5 == 10:
                this._GenINFO[111] = 1
            elif this._DN5 == 7:
                this._GenINFO[112] = 1
            elif this._DN5 == 13:
                s = cache.DNSM
                if cache.DNSM.LabMFbonuses is set:
                    cache.DNSM.LabMFbonuses[13] = 0
            elif this._DN5 == 8:
                s = cache.DNSM
                if cache.DNSM.LabMFbonuses is set:
                    cache.DNSM.LabMFbonuses[8] = 1
            elif this._DN5 - len(CustomLists.LabMainBonus) == 5:
                s = cache.DNSM
                if cache.DNSM.LabMFbonuses is set:
                    cache.DNSM.LabMFbonuses[105] = 0
            elif this._DN5 - len(CustomLists.LabMainBonus) == 9:
                s = cache.DNSM
                if cache.DNSM.LabMFbonuses is set:
                    cache.DNSM.LabMFbonuses[109] = 0
            elif this._DN5 - len(CustomLists.LabMainBonus) == 18:
                s = cache.DNSM
                if cache.DNSM.LabMFbonuses is set:
                    cache.DNSM.LabMFbonuses[118] = 0
            elif this._DN5 - len(CustomLists.LabMainBonus) == 19:
                s = cache.DNSM
                if cache.DNSM.LabMFbonuses is set:
                    cache.DNSM.LabMFbonuses[119] = 0
            elif this._DN5 - len(CustomLists.LabMainBonus) == 16:
                this._GenINFO[113] = 1
            if "d*" != this._TRIGGEREDtext:
                if n < len(CustomLists.LabMainBonus):
                    removeImage(this._UIinventory12[69][floor(this._DN5)])
                    this._UIinventory12[69][floor(this._DN5)] = addImgInst("LabBonusB0.png")
                    setFilterForImage(
                        this._UIinventory12[70][floor(this._DN5)],
                        createBrightnessFilter(this._GenINFO[94])
                    )
                    attachImageToActor(
                        this._UIinventory12[69][floor(this._DN5)], this.actor,
                        floor(CustomLists.LabMainBonus[floor(this._DN5)][1]
                          - 38 + (0 - this._GenINFO[88])),
                        floor(CustomLists.LabMainBonus[floor(this._DN5)][2] - 38), 1
                    )
                    setOrderForImage(
                        this._UIinventory12[69][floor(this._DN5)],
                        getOrderForImage(this._UIinventory12[70][floor(this._DN5)]) - 1
                    )
                else:
                    setFilterForImage(
                        this._UIinventory12[72][floor(this._DN5
                          - len(CustomLists.LabMainBonus))],
                        createBrightnessFilter(this._GenINFO[94])
                    )
            elif "d*" == this._TRIGGEREDtext
                and this._UIinventory12On[69][floor(this._DN5)] == 0:
                this._UIinventory12[69][floor(this._DN5)] = addImgInst("LabBonusB0.png")
if "e" in this._TRIGGEREDtext:
    for index11 in range(2):
        this._DN10 = index11
        for index12 in range(12):
            if this._UIinventory12On[round(62 + this._DN10)][index12] == 1:
                removeImage(this._UIinventory12[round(62 + this._DN10)][index12])
                this._UIinventory12On[round(62 + this._DN10)][index12] = 0
        for index13 in range(6):
            if len(save.GetPlayersUsernames) > index13 + 6 * this._GenINFO[86]:
                if this._DN10 == 0:
                    AdjustImgInst("height", this._UIinventory12[round(62
                      + this._DN10)][floor(index13
                      + 6 * this._GenINFO[86])], 100)
                    AdjustImgInst("width", this._UIinventory12[round(62
                      + this._DN10)][floor(index13
                      + 6 * this._GenINFO[86])], 100)
                attachImageToActor(this._UIinventory12[round(62
                  + this._DN10)][floor(index13
                  + 6 * this._GenINFO[86])], this.actor, floor(790
                  + 22 * (1 - this._DN10)), floor(10
                  + 36 * (1 - this._DN10) + 72
                  * index13), 1)
                this._UIinventory12On[round(62
                  + this._DN10)][floor(index13
                  + 6 * this._GenINFO[86])] = 1
if "f" in this._TRIGGEREDtext:
    for index14 in range(len(this._UIinventory12[71])):
        setOrderForImage(
            this._UIinventory12[71][index14],
            getOrderForImage(this._UIinventory12[60])
        )
    this._DN10 = 0
    for r in range(len(save.GetPlayersUsernames)):
        if len(save.GetPlayersUsernames) > r:
            setOrderForImage(
                this._UIinventory12[round(63 - this._DN10)][r],
                getOrderForImage(this._UIinventory12[60])
            )
    this._DN10 = 1
    for r in range(len(save.GetPlayersUsernames)):
        if len(save.GetPlayersUsernames) > r:
            setOrderForImage(
                this._UIinventory12[round(63 - this._DN10)][r],
                getOrderForImage(this._UIinventory12[60])
            )
```

**Uses:** `AdjustImgInst`, `DistanceEqn`, `Divinity`, `Labb`, `MainframeBonus`, `_customEvent_Lab2`, `addImgInst`, `indexOf`, `push`  
**Reads:** `AFKtarget`, `CustomLists`, `DNSM`, `GetPlayersUsernames`, `Lab`, `QuestComplete`, `QuestStatus`, `UserInfo`  

### _customEvent_PetBreed1

**Tables:** `LabMainBonus[*][1]`, `LabMainBonus[*][2]`, `PetGenes[*][1]`, `PetStats[*]`, `PetStats[*][*][0]`, `PetStats[*][0][0]`

```python
if "a" in this._TRIGGEREDtext:
    for index in range(11):
        this._DN1 = 28 + index
        if index != 9:
            if this._DN1 in (28, 34, 36, 999, 999, 999):
                if this._UIinventory12On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory12[floor(this._DN1)])
                    this._UIinventory12On[floor(this._DN1)] = 0
            else:
                for index2 in range(len(this._UIinventory12[floor(this._DN1)])):
                    if this._UIinventory12On[floor(this._DN1)][index2] == 1:
                        removeImage(this._UIinventory12[floor(this._DN1)][index2])
                        this._UIinventory12On[floor(this._DN1)][index2] = 0
if "b" in this._TRIGGEREDtext:
    if save.Breeding[2][3] > 0:
        this._GenINFO[53][0] = 1
    if save.Breeding[2][5] > 0:
        this._GenINFO[53][1] = 1
    if save.Breeding[2][7] > 0:
        this._GenINFO[53][2] = 1
    if save.Breeding[2][10] > 0:
        this._GenINFO[53][3] = 1
    this._DN1 = 29
    for r in range(len(this._UIinventory12[floor(this._DN1)])):
        if this._UIinventory12On[floor(this._DN1)][r] == 1:
            removeImage(this._UIinventory12[floor(this._DN1)][r])
            this._UIinventory12On[floor(this._DN1)][r] = 0
        if this._DN1 == 29:
            this._UIinventory12[floor(this._DN1)][r] = addImgInst("PetBreedCtg"
              + (r + this._GenINFO[42]) + ".png")
    this._DN1 = 38
    s = len(this._UIinventory12[floor(this._DN1)])
    for r in range(s):
        if this._UIinventory12On[floor(this._DN1)][r] == 1:
            removeImage(this._UIinventory12[floor(this._DN1)][r])
            this._UIinventory12On[floor(this._DN1)][r] = 0
        if this._DN1 == 29:
            this._UIinventory12[floor(this._DN1)][r] = addImgInst("PetBreedCtg"
              + (r + this._GenINFO[42]) + ".png")
    if this._UIinventory12On[36] == 0:
        attachImageToActor(this._UIinventory12[36], this.actor, 929, floor(this._GenINFO[67]), 1)
        this._UIinventory12On[36] = 1
    for i in range(70):
        if this._UIinventory12On[35][i] == 1:
            removeImage(this._UIinventory12[35][i])
            this._UIinventory12On[35][i] = 0
    attachImageToActor(this._UIinventory12[29][0], this.actor, 5, 66, 1)
    this._UIinventory12On[29][0] = 1
    attachImageToActor(this._UIinventory12[29][1], this.actor, 5, 195, 1)
    this._UIinventory12On[29][1] = 1
    attachImageToActor(this._UIinventory12[29][2], this.actor, 5, 324, 1)
    this._UIinventory12On[29][2] = 1
    for i in range(4):
        clearFiltersForImage(this._UIinventory12[14][i])
        if i != 0:
            setFilterForImage(
                this._UIinventory12[14][i],
                createBrightnessFilter(-20)
            )
        attachImageToActor(this._UIinventory12[14][i], this.actor, 28 + 88 * i, 18, 1)
        this._UIinventory12On[14][i] = 1
    this._DN2 = 0
    for i in range(3):
        this._DN1 = i
        for index3 in range(len(CustomLists.PetStats[floor(this._GenINFO[42] + this._DN1)])):
            this._DT = str(CustomLists.PetStats[floor(this._GenINFO[42]
              + this._DN1)][index3][0])
            this._UIinventory12[35][floor(this._DN2)] = imginstACTOR(this._MobImgMap[this._DT].clone())
            this._DN8 = 0
            if index3 >= save.Breeding[1][floor(this._GenINFO[42] + this._DN1)]
                or this._GenINFO[42] + this._DN1 == this._GenINFO[71]:
                if this._DT.indexOf("Pet") == 0:
                    this._UIinventory12[35][floor(this._DN2)] = addImgInst("QmarkB.png")
                    setFilterForImage(
                        this._UIinventory12[35][floor(this._DN2)],
                        createBrightnessFilter(-100)
                    )
                    this._DN8 = 1
                else:
                    setFilterForImage(
                        this._UIinventory12[35][floor(this._DN2)],
                        createBrightnessFilter(-70)
                    )
            if this._DN8 == 1:
                attachImageToActor(this._UIinventory12[35][floor(this._DN2)], this.actor, round(40
                  * index3 + 26 + 57), round(95
                  + 129 * this._DN1 + (-36 * min(0, pow(-1, 1 + index3)) + 17)), 1)
            else:
                AdjustImgInst("height", this._UIinventory12[35][floor(this._DN2)], round(100
                  / Engine.SCALE))
                AdjustImgInst("width", this._UIinventory12[35][floor(this._DN2)], round(100
                  / Engine.SCALE))
                attachImageToActor(
                    this._UIinventory12[35][floor(this._DN2)], this.actor,
                    round(57 + (40 * index3
                      + PetStuff("Xoffset_PetDisplay", this._DT, 0, 0))),
                    round(95 + 129 * this._DN1
                      + (-36 * min(0, pow(-1, 1 + index3))
                      + PetStuff("Yoffset_PetDisplay", this._DT, 0, 0))), 1
                )
            this._UIinventory12On[35][floor(this._DN2)] = 1
            this._DN2 += 1
    if this._GenINFO[42] + 2 == this._GenINFO[71]:
        attachImageToActor(this._UIinventory12[38][0], this.actor, 38, 351, 1)
        this._UIinventory12On[38][0] = 1
    for i in range(6):
        if this._UIinventory12On[38][i + 1] == 1:
            removeImage(this._UIinventory12[38][i + 1])
            this._UIinventory12On[38][i + 1] = 0
    for i in range(3):
        this._DN1 = i
        if this._GenINFO[42] + i != this._GenINFO[71]
            and save.Breeding[1][floor(this._GenINFO[42] + i)] != 0
            and save.Breeding[1][floor(this._GenINFO[42] + (i + 1))] == 0:
            s = 0
            while s < 2:
                r = s
                s += 1
                if r == 0:
                    this._DN5 = this._GenINFO[108][floor(this._GenINFO[42] + this._DN1)]
                    this._DT = str(CustomLists.PetStats[floor(this._GenINFO[42]
                      + this._DN1)][floor(this._DN5)][0])
                    this._DN2 = round(82 + 40 * this._DN5)
                    this._DN3 = round(104 + 129
                      * this._DN1 + (-36 * min(0, pow(-1, 1 + this._DN5))
                      + this._GenINFO[109][floor(this._GenINFO[42] + this._DN1)]))
                else:
                    this._DT = str(CustomLists.PetStats[floor(this._GenINFO[42]
                      + (this._DN1 + 1))][0][0])
                    this._DN2 = 82
                    this._DN3 = round(104 + 129
                      * (this._DN1 + 1) + -36
                      * min(0, pow(-1, 1)))
                this._UIinventory12[38][r
                  + 1] = addImgInst("PetLocks"
                  + min(5, r + 2 * (this._GenINFO[42] + this._DN1))
                  + ".png")
                if r == 0
                    or this._DN1 + 1 < 3
                    and this._GenINFO[42] + (this._DN1 + 1) != this._GenINFO[71]:
                    attachImageToActor(this._UIinventory12[38][r
                      + 1], this.actor, floor(this._DN2), floor(this._DN3), 1)
                    this._UIinventory12On[38][r + 1] = 1
            break
if "c" in this._TRIGGEREDtext:
    this._GenINFO[21][11].disableActorDrawing()
    for index4 in range(5):
        this._DN1 = 30 + index4
        if this._DN1 in (28, 34, 36, 999, 999):
            if this._UIinventory12On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory12[floor(this._DN1)])
                this._UIinventory12On[floor(this._DN1)] = 0
        else:
            for index5 in range(len(this._UIinventory12[floor(this._DN1)])):
                if this._UIinventory12On[floor(this._DN1)][index5] == 1:
                    removeImage(this._UIinventory12[floor(this._DN1)][index5])
                    this._UIinventory12On[floor(this._DN1)][index5] = 0
if "d" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory12[30][1], this.actor, floor(this._GenINFO[48][0]
      + 537), floor(this._GenINFO[48][1]
      + 146), 1)
    this._UIinventory12On[30][1] = 1
    attachImageToActor(this._UIinventory12[31][0], this.actor, floor(this._GenINFO[48][0]
      + 432), floor(this._GenINFO[48][1]
      + 60), 1)
    this._UIinventory12On[31][0] = 1
    attachImageToActor(this._UIinventory12[32][0], this.actor, floor(this._GenINFO[48][0]
      + 432), floor(this._GenINFO[48][1]
      + 72), 1)
    this._UIinventory12On[32][0] = 1
    attachImageToActor(this._UIinventory12[30][0], this.actor, floor(this._GenINFO[48][0]), floor(this._GenINFO[48][1]), 1)
    this._UIinventory12On[30][0] = 1
    for i in range(2): # walks save.Number2Letter[27..28]
        if this._UIinventory12On[33][i] == 1:
            removeImage(this._UIinventory12[33][i])
        this._UIinventory12[33][i] = addImgInst("DNAbar"
          + save.Number2Letter[27 + i]
          + this._GenINFO[44] + ".png")
        attachImageToActor(this._UIinventory12[33][i], this.actor, floor(this._GenINFO[48][0]
          + 432), floor(this._GenINFO[48][1]
          + (60 + 12 * i)), 1)
        this._UIinventory12On[33][i] = 1
    attachImageToActor(this._UIinventory12[34], this.actor, floor(this._GenINFO[48][0]
      + 430), floor(this._GenINFO[48][1]
      + 59), 1)
    this._UIinventory12On[34] = 1
    if this._UIinventory12On[30][2] == 1:
        removeImage(this._UIinventory12[30][2])
    this._UIinventory12[30][2] = addImgInst("Genetic" + this._GenINFO[44] + ".png")
    attachImageToActor(this._UIinventory12[30][2], this.actor, floor(this._GenINFO[48][0]
      + 403), floor(this._GenINFO[48][1]
      + 21), 1)
    if this._UIinventory12On[30][4] == 1:
        removeImage(this._UIinventory12[30][4])
    if this._GenINFO[53][0] == 1:
        this._UIinventory12[30][4] = addImgInst("PetBrd"
          + min(9, floor(pow(Breeding("2ndMulti", "0", this._GenINFO[44], this._GenINFO[46]) - 1, 0.8)))
          + ".png")
        attachImageToActor(this._UIinventory12[30][4], this.actor, floor(this._GenINFO[48][0]
          + 404), floor(this._GenINFO[48][1]
          + 82), 1)
        this._UIinventory12On[30][4] = 1
    this._UIinventory12On[30][2] = 1
    this._UIinventory12On[30][0] = 1
    this._GenINFO[21][11].enableActorDrawing()
    this._GenINFO[21][11].ActorEvents_1._MonsterType = str(CustomLists.PetStats[floor(this._GenINFO[44])][floor(this._GenINFO[46])][0])
    i = save.MonsterDefinitionsGET
    s = i[this._GenINFO[21][11].ActorEvents_1._MonsterType].DeathFrame
    this._GenINFO[21][11].ActorEvents_1._DeathFrame = s
    i = save.MonsterDefinitionsGET
    s = i[this._GenINFO[21][11].ActorEvents_1._MonsterType].MovingFrame
    this._GenINFO[21][11].ActorEvents_1._MovingFrame = s
    this._GenINFO[21][11].setAnimation(this._GenINFO[21][11].ActorEvents_1._MonsterType)
    this._GenINFO[21][11].ActorEvents_1._MonsterHPtotal2 = 1
    this._GenINFO[21][11].ActorEvents_1._MonsterHPtot = this._GenINFO[21][11].ActorEvents_1._MonsterHPtotal2
    this._GenINFO[21][11].setX(this._GenINFO[48][0]
      + 36 + PetStuff("Xoffset_PetDisplay", this._GenINFO[21][11].ActorEvents_1._MonsterType, 0, 0))
    s = this._GenINFO[21][11]
    temp = this._GenINFO[48][1] + 79
    i = save.MonsterDefinitionsGET
    temp += 1.5 * (50 - i[this._GenINFO[21][11].ActorEvents_1._MonsterType].HeightOfMonster)
    i = save.MonsterDefinitionsGET
    s.setY(
        temp + (i[this._GenINFO[21][11].ActorEvents_1._MonsterType].HeightOfMonster
          - 50) / 2
        + PetStuff("Yoffset_PetSpawn", this._GenINFO[21][11].ActorEvents_1._MonsterType, 0, 0)
        + PetStuff("Yoffset_PetFIGHT", this._GenINFO[21][11].ActorEvents_1._MonsterType, 0, 0)
    )
    this._GenINFO[21][11].bringToFront()
    this._GenINFO[21][11].setZIndex(this.actor.getZIndex() + 1)
    this._GenINFO[21][11].growTo(2, 2, 0, Easing.linear)
if "f" in this._TRIGGEREDtext:
    this._DN1 = 31
    for r in range(len(this._UIinventory12[floor(this._DN1)])):
        if this._UIinventory12On[floor(this._DN1)][r] == 1:
            removeImage(this._UIinventory12[floor(this._DN1)][r])
            this._UIinventory12On[floor(this._DN1)][r] = 0
    this._DN1 = 32
    for r in range(len(this._UIinventory12[floor(this._DN1)])):
        if this._UIinventory12On[floor(this._DN1)][r] == 1:
            removeImage(this._UIinventory12[floor(this._DN1)][r])
            this._UIinventory12On[floor(this._DN1)][r] = 0
if "e" in this._TRIGGEREDtext:
    if this._UIinventory12On[31][0] == 1:
        removeImage(this._UIinventory12[31][0])
        this._UIinventory12On[31][0] = 0
    if this._UIinventory12On[32][0] == 1:
        removeImage(this._UIinventory12[32][0])
        this._UIinventory12On[32][0] = 0
    if this._UIinventory12On[31][1] == 1:
        removeImage(this._UIinventory12[31][1])
        this._UIinventory12On[31][1] = 0
    if this._UIinventory12On[32][1] == 1:
        removeImage(this._UIinventory12[32][1])
        this._UIinventory12On[32][1] = 0
    this._UIinventory12[31][0] = addImgInst("PetBackcard"
      + CustomLists.PetGenes[floor(this._GenINFO[51][1])][1]
      + ".png")
    this._UIinventory12[32][0] = imginstACTOR(this._MobImgMap[str(this._GenINFO[51][0])].clone())
    AdjustImgInst("height", this._UIinventory12[32][0], round(100 / Engine.SCALE))
    AdjustImgInst("width", this._UIinventory12[32][0], round(100 / Engine.SCALE))
    if this._GenINFO[51][1] == 5:
        setFilterForImage(
            this._UIinventory12[32][0],
            createHueFilter(this._GenINFO[51][3])
        )
    attachImageToActor(this._UIinventory12[31][0], this.actor, floor(this._GenINFO[48][0]
      + 468), floor(this._GenINFO[48][1]
      + 147), 1)
    attachImageToActor(
        this._UIinventory12[32][0], this.actor,
        floor(this._GenINFO[48][0] + PetStuff("Xoffset_PetDisplay", str(this._GenINFO[51][0]), 0, 0)
          + 468),
        floor(this._GenINFO[48][1] + PetStuff("Yoffset_PetDisplay", str(this._GenINFO[51][0]), 0, 0)
          + 147), 1
    )
    this._UIinventory12On[31][0] = 1
    this._UIinventory12On[32][0] = 1
    setOrderForImage(
        this._UIinventory12[31][0],
        getOrderForImage(this._UIinventory12[30][1]) + 1
    )
    setOrderForImage(
        this._UIinventory12[32][0],
        getOrderForImage(this._UIinventory12[31][0]) + 1
    )
    setOrderForImage(
        this._UIinventory12[30][0],
        getOrderForImage(this._UIinventory12[32][0]) + 1
    )
    setOrderForImage(
        this._UIinventory12[30][2],
        getOrderForImage(this._UIinventory12[30][0]) + 1
    )
    setOrderForImage(
        this._UIinventory12[34],
        getOrderForImage(this._UIinventory12[30][0]) + 1
    )
    setOrderForImage(
        this._UIinventory12[33][0],
        getOrderForImage(this._UIinventory12[30][0]) + 1
    )
    setOrderForImage(
        this._UIinventory12[33][1],
        getOrderForImage(this._UIinventory12[30][0]) + 1
    )
    moveImageTo(this._UIinventory12[31][0], this._GenINFO[48][0]
      + 468 + 95, this._GenINFO[48][1]
      + 147, 1, Easing.expoOut)
    moveImageTo(
        this._UIinventory12[32][0], this._GenINFO[48][0]
        + PetStuff("Xoffset_PetDisplay", str(this._GenINFO[51][0]), 0, 0)
          + 468 + 95, this._GenINFO[48][1]
        + PetStuff("Yoffset_PetDisplay", str(this._GenINFO[51][0]), 0, 0)
          + 147, 1, Easing.expoOut
    )
if "g" in this._TRIGGEREDtext:
    for index6 in range(floor(3 * this._GenINFO[18])):
        if "none" == save.PetsStored[index6][0]:
            save.PetsStored[index6] = FirebaseStorage.deepCopyList(this._GenINFO[51])
            break
if "h" in this._TRIGGEREDtext:
    this._DN2 = 0
    for i in range(floor(Breeding("TotalEggCapacity", "0", 0, 0))):
        if save.Breeding[0][i] != 0:
            this._DN2 += 1
    for i in range(floor(Breeding("TotalEggCapacity", "0", 0, 0))):
        this._DN1 = Breeding("TotalEggCapacity", "0", 0, 0) - (i + 1)
        if this._UIinventory12On[37][floor(this._DN1)] == 1:
            removeImage(this._UIinventory12[37][floor(this._DN1)])
            this._UIinventory12On[37][floor(this._DN1)] = 0
        if save.Breeding[0][floor(this._DN1)] != 0:
            this._UIinventory12[37][floor(this._DN1)] = addImgInst("PetEgg"
              + save.Breeding[0][floor(this._DN1)]
              + ".png")
            attachImageToActor(
                this._UIinventory12[37][floor(this._DN1)],
                save.OriginPixelActor[6], round(917
                  - 8.5 * (this._DN2 - 1) + 17
                  * this._DN1), 746, 1
            )
            this._UIinventory12On[37][floor(this._DN1)] = 1
if "i" in this._TRIGGEREDtext:
    for i in range(1):
        save.DummyNumber5 = i
        save.dummyActor = []
        s = save.dummyActor
        i = save.OtherPlayers
        r = str(save.UserInfo[0])
        s.push(i[r].ActorEvents_20._HelmetActor)
        save.DummyList = []
        save.DummyList.push(save.dummyActor[0].getAnimation())
        save.DummyList.push(save.dummyActor[0].getCurrentFrame())
        save.dummyActor[0].setAnimation("1")
        for r in range(len(save.GetPlayersUsernames)):
            temp = save.PlayerDATABASE
            o = str(save.GetPlayersUsernames[r])
            if "Blank" != temp[o].EquipmentOrder[0][8]:
                temp = save.PlayerDATABASE
                temp = "EquipmentHats38" != temp[str(save.GetPlayersUsernames[r])].EquipmentOrder[0][8]
            else:
                temp = false
            if temp:
                temp = Engine.engine
                o = save.PlayerDATABASE
                save.DummyText = str(o[str(save.GetPlayersUsernames[r])].EquipmentOrder[0][8])
            else:
                temp = Engine.engine
                o = save.PlayerDATABASE
                save.DummyText = str(o[str(save.GetPlayersUsernames[r])].EquipmentOrder[0][0])
            if "Blank" != save.DummyText:
                temp = save.dummyActor[0]
                o = save.ItemDefinitionsGET
                temp.setCurrentFrame(floor(o[save.DummyText].ID + 2))
            else:
                save.dummyActor[0].setCurrentFrame(0)
            this._UIinventory12[floor(82
              + 2 * save.DummyNumber5)][r] = new BitmapWrapper(new Bitmap(getImageForActor(save.dummyActor[0])))
            this._UIinventory12[floor(82 + 2 * save.DummyNumber5)][r].set_scaleY(2)
            this._UIinventory12[floor(82 + 2 * save.DummyNumber5)][r].set_scaleX(-2)
        this.actor.setAnimation(str(save.DummyList[0]))
        this.actor.setCurrentFrame(floor(save.DummyList[1]))
    for i in range(6):
        this._DN1 = i
        attachImageToActor(
            this._UIinventory12[88][floor(this._DN1)],
            save.OriginPixelActor[6], round(this._GenINFO[96]
              + 102 * this._DN1), floor(this._GenINFO[97]), 1
        )
        this._UIinventory12On[88][floor(this._DN1)] = 1
    this._DL3 = this._GenINFO[98]
    this._DN3 = 0
    for i in range((len(save.GetPlayersUsernames) - 1)):
        this._DN1 = i
        this._DN2 = 0
        if i >= save.GetPlayersUsernames.indexOf(save.UserInfo[0]):
            this._DN2 = 1
        if i % 2 == 0 and i < len(this._DL3):
            attachImageToActor(
                this._UIinventory12[80][floor(this._DN1 / 2)],
                save.OriginPixelActor[6], round(this._GenINFO[96]
                  + 102 + 102 * floor(this._DN1 / 2)), floor(this._GenINFO[97]
                  + 56), 1
            )
            attachImageToActor(
                this._UIinventory12[81][floor(this._DL3[i])],
                save.OriginPixelActor[6], round(this._GenINFO[96]
                  + 78 + 102 * floor(this._DN1 / 2)), floor(this._GenINFO[97]
                  + 68), 1
            )
            attachImageToActor(
                this._UIinventory12[82][floor(this._DL3[i])],
                save.OriginPixelActor[6], round(this._GenINFO[96]
                  + 136 + 102 * floor(this._DN1 / 2)), floor(this._GenINFO[97]
                  + 44), 1
            )
            attachImageToActor(
                this._UIinventory12[83][floor(this._DN1 / 2)],
                save.OriginPixelActor[6], round(this._GenINFO[96]
                  + 102 + 102 * floor(this._DN1 / 2)), floor(this._GenINFO[97]
                  + 56), 1
            )
    this._DN3 = 0
    for i in range(11):
        this._DN1 = i
        this._DN2 = 0
        if i >= save.GetPlayersUsernames.indexOf(save.UserInfo[0]):
            this._DN2 = 1
        if i % 2 != 0:
            if i < len(save.GetPlayersUsernames) - 1 and i < len(this._DL3):
                attachImageToActor(
                    this._UIinventory12[84][floor(this._DN1 / 2)],
                    save.OriginPixelActor[6], round(this._GenINFO[96]
                      + 30 + 102 * (floor(this._DN1 / 2) + 1)), floor(this._GenINFO[97]
                      + 66), 1
                )
                attachImageToActor(
                    this._UIinventory12[81][floor(this._DL3[i])],
                    save.OriginPixelActor[6], round(this._GenINFO[96]
                      + 40 + 102 * (floor(this._DN1 / 2) + 1)), floor(this._GenINFO[97]
                      + 78), 1
                )
                attachImageToActor(
                    this._UIinventory12[82][floor(this._DL3[i])],
                    save.OriginPixelActor[6], round(this._GenINFO[96]
                      + 98 + 102 * (floor(this._DN1 / 2) + 1)), floor(this._GenINFO[97]
                      + 54), 1
                )
                attachImageToActor(
                    this._UIinventory12[85][floor(this._DN1 / 2)],
                    save.OriginPixelActor[6], round(this._GenINFO[96]
                      + 30 + 102 * (floor(this._DN1 / 2) + 1)), floor(this._GenINFO[97]
                      + 66), 1
                )
            else:
                attachImageToActor(
                    this._UIinventory12[84][floor(this._DN1 / 2)],
                    save.OriginPixelActor[6], round(this._GenINFO[96]
                      + 30 + 102 * (floor(this._DN1 / 2) + 1)), floor(this._GenINFO[97]
                      + 66), 1
                )
                setFilterForImage(
                    this._UIinventory12[84][floor(this._DN1 / 2)],
                    createSaturationFilter(0)
                )
    attachImageToActor(
        this._UIinventory12[86],
        save.OriginPixelActor[6], round(this._GenINFO[96]
          + 4 + -282), floor(this._GenINFO[97]
          + -6), 1
    )
    this._TRIGGEREDtext = "d*"
    this._customEvent_Lab()
    for i in range(len(this._UIinventory12[87])):
        this._UIinventory12[87][i] = if this._GenINFO[92][i] == 1
            then addImgInst("TubeLight1.png")
            else addImgInst("TubeLight0.png")
        attachImageToActor(
            this._UIinventory12[87][i],
            save.OriginPixelActor[6],
            round(this._GenINFO[96] + -14
              + -267 + CustomLists.LabMainBonus[i][1]
              / (this._GenINFO[89] + 650)
              * 255),
            floor(this._GenINFO[97] + -8 + CustomLists.LabMainBonus[i][2] / 400 * 62), 1
        )
    for i in range(6):
        this._DN1 = i
        attachImageToActor(
            this._UIinventory12[79][floor(this._DN1)],
            save.OriginPixelActor[6], round(this._GenINFO[96]
              + 102 * this._DN1), floor(this._GenINFO[97]), 1
        )
        this._UIinventory12On[79][floor(this._DN1)] = 1
    attachImageToActor(
        this._UIinventory12[84][5],
        save.OriginPixelActor[6], round(this._GenINFO[96]
          + 30), floor(this._GenINFO[97]
          + 66), 1
    )
    setFilterForImage(
        this._UIinventory12[84][5],
        createSaturationFilter(0)
    )
    attachImageToActor(
        this._UIinventory12[85][5],
        save.OriginPixelActor[6], round(this._GenINFO[96]
          + 30), floor(this._GenINFO[97]
          + 66), 1
    )
    this._UIinventory12[85][5].set_alpha(0)
if "j" in this._TRIGGEREDtext:
    if "Laboratory" == save.AFKtarget:
        clearFiltersForImage(this._UIinventory12[84][5])
        removeImage(this._UIinventory12[85][5])
        attachImageToActor(
            this._UIinventory12[85][5],
            save.OriginPixelActor[2], round(this._GenINFO[96]
              + 30), floor(this._GenINFO[97]
              + 66), 1
        )
        this._UIinventory12[85][5].set_alpha(1)
    else:
        setFilterForImage(
            this._UIinventory12[84][5],
            createSaturationFilter(0)
        )
        removeImage(this._UIinventory12[85][5])
        attachImageToActor(
            this._UIinventory12[85][5],
            save.OriginPixelActor[6], round(this._GenINFO[96]
              + 30), floor(this._GenINFO[97]
              + 66), 1
        )
        this._UIinventory12[85][5].set_alpha(0)
        this._TRIGGEREDtext = "d*"
        this._customEvent_Lab()
        for index7 in range(len(this._UIinventory12[87])):
            removeImage(this._UIinventory12[87][index7])
            this._UIinventory12[87][index7] = if this._GenINFO[92][index7] == 1
                then addImgInst("TubeLight1.png")
                else addImgInst("TubeLight0.png")
            attachImageToActor(
                this._UIinventory12[87][index7],
                save.OriginPixelActor[6],
                round(this._GenINFO[96] + -14
                  + -267 + CustomLists.LabMainBonus[index7][1]
                  / (this._GenINFO[89] + 650)
                  * 255),
                floor(this._GenINFO[97] + -8
                  + CustomLists.LabMainBonus[index7][2]
                  / 400 * 62), 1
            )
```

**Uses:** `AdjustImgInst`, `Breeding`, `PetStuff`, `_customEvent_Lab`, `addImgInst`, `bringToFront`, `clone`, `disableActorDrawing`, `enableActorDrawing`, `getAnimation`, `getCurrentFrame`, `getZIndex`, `growTo`, `imginstACTOR`, `indexOf`, `push`, `setAnimation`, `setCurrentFrame`, `setX`, `setY`, `setZIndex`, `set_alpha`, `set_scaleX`, `set_scaleY`  
**Reads:** `AFKtarget`, `Breeding`, `CustomLists`, `DummyList`, `DummyNumber5`, `DummyText`, `GetPlayersUsernames`, `ItemDefinitionsGET`, `MonsterDefinitionsGET`, `Number2Letter`, `OriginPixelActor`, `OtherPlayers`, `PetsStored`, `PlayerDATABASE`, `UserInfo`, `dummyActor`  

### _customEvent_PetDeploying

**Tables:** `PetGenes[*][1]`, `TerritoryInfo[*][0]`

```python
Pets_entry = str(save.Pets[floor(this._GenINFO[16])][0])
PetsStored_entry = str(save.PetsStored[floor(this._GenINFO[16])][0])
TerritoryInfo_entry = str(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][0])
if "a" in this._TRIGGEREDtext:
    for index in range(28):
        this._DN1 = index
        if this._DN1 in (0, 1, 3, 4, 15, 16, 17, 999, 999):
            if this._UIinventory12On[index] == 1:
                removeImage(this._UIinventory12[index])
                this._UIinventory12On[index] = 0
        else:
            for index2 in range(len(this._UIinventory12[floor(this._DN1)])):
                if this._UIinventory12On[floor(this._DN1)][index2] == 1:
                    removeImage(this._UIinventory12[floor(this._DN1)][index2])
                    this._UIinventory12On[floor(this._DN1)][index2] = 0
if "b" in this._TRIGGEREDtext:
    this._GenINFO[20] = Breeding("FenceYardSlots", "0", 0, 0)
    attachImageToActor(this._UIinventory12[0], this.actor, 4, 6, 1)
    this._UIinventory12On[0] = 1
    attachImageToActor(this._UIinventory12[4], this.actor, 930, floor(this._GenINFO[5]), 1)
    this._UIinventory12On[4] = 1
    for index3 in range(4):
        clearFiltersForImage(this._UIinventory12[14][index3])
        if index3 != 1:
            setFilterForImage(
                this._UIinventory12[14][index3],
                createBrightnessFilter(-20)
            )
        attachImageToActor(this._UIinventory12[14][index3], this.actor, 28
          + 88 * index3, 18, 1)
        this._UIinventory12On[14][index3] = 1
if "c" in this._TRIGGEREDtext:
    for i in range(2):
        this._DN1 = 5 + 2 * i
        if this._DN1 in (0, 1, 3, 4, 999, 999):
            if this._UIinventory12On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory12[floor(this._DN1)])
                this._UIinventory12On[floor(this._DN1)] = 0
        else:
            for index4 in range(len(this._UIinventory12[floor(this._DN1)])):
                if this._UIinventory12On[floor(this._DN1)][index4] == 1:
                    removeImage(this._UIinventory12[floor(this._DN1)][index4])
                    this._UIinventory12On[floor(this._DN1)][index4] = 0
    for i in range(15):
        if "none" == save.PetsStored[floor(i + 3 * this._GenINFO[2])][0]:
            this._UIinventory12[5][i] = addImgInst("PetBackcard4.png")
            this._UIinventory12[7][i] = addImgInst("Blank.png")
        else:
            this._UIinventory12[5][i] = addImgInst("PetBackcard"
              + CustomLists.PetGenes[floor(save.PetsStored[floor(i
              + 3 * this._GenINFO[2])][1])][1]
              + ".png")
            o = this._UIinventory12[7]
            s = this._MobImgMap
            o[i] = imginstACTOR(s[str(save.PetsStored[floor(i
              + 3 * this._GenINFO[2])][0])].clone())
            AdjustImgInst("height", this._UIinventory12[7][i], round(100
              / Engine.SCALE))
            AdjustImgInst("width", this._UIinventory12[7][i], round(100 / Engine.SCALE))
            if save.PetsStored[floor(i + 3 * this._GenINFO[2])][1] == 5:
                setFilterForImage(
                    this._UIinventory12[7][i],
                    createHueFilter(save.PetsStored[floor(i + 3 * this._GenINFO[2])][3])
                )
        attachImageToActor(this._UIinventory12[5][i], this.actor, 712
          + 72 * (i - 3 * floor(i / 3)), 101
          + 75 * floor(i / 3), 1)
        this._UIinventory12On[5][i] = 1
    for i in range(15):
        attachImageToActor(
            this._UIinventory12[7][i], this.actor,
            floor(
                PetStuff("Xoffset_PetDisplay", str(save.PetsStored[floor(i
                  + 3 * this._GenINFO[2])][0]), 0, 0)
                  + 712 + 72 * (i - 3 * floor(i
                  / 3))
            ),
            floor(
                PetStuff("Yoffset_PetDisplay", str(save.PetsStored[floor(i
                  + 3 * this._GenINFO[2])][0]), 0, 0)
                  + 101 + 75 * floor(i / 3)
            ), 1
        )
        this._UIinventory12On[7][i] = 1
if "d" in this._TRIGGEREDtext:
    this._GenINFO[10] = -1
    this._GenINFO[30] = 0
    this._GenINFO[33] = 0
    this._GenINFO[34] = 0
    this._GenINFO[38] = []
    if this._GenINFO[128] == 0:
        this._GenINFO[22][0] = -1
        this._GenINFO[23][0] = -1
    if this._GenINFO[128] == 0:
        this._GenINFO[22][1] = -1
        this._GenINFO[23][1] = -1
    if this._GenINFO[128] == 0:
        this._GenINFO[22][2] = -1
        this._GenINFO[23][2] = -1
    if this._GenINFO[128] == 0:
        this._GenINFO[22][3] = -1
        this._GenINFO[23][3] = -1
    if this._GenINFO[128] == 0:
        this._GenINFO[22][4] = -1
        this._GenINFO[23][4] = -1
    if this._GenINFO[128] == 0:
        this._GenINFO[22][5] = -1
        this._GenINFO[23][5] = -1
    for i in range(14):
        this._DN1 = i + 2 * floor(i / 13)
        if this._DN1 != 0
            and this._DN1 != 3
            and this._DN1 != 4
            and this._DN1 != 5
            and this._DN1 != 7:
            if this._DN1 in (0, 1, 3, 4, 15, 999, 999, 999, 999):
                if this._UIinventory12On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory12[floor(this._DN1)])
                    this._UIinventory12On[floor(this._DN1)] = 0
            else:
                for index5 in range(len(this._UIinventory12[floor(this._DN1)])):
                    if this._UIinventory12On[floor(this._DN1)][index5] == 1:
                        removeImage(this._UIinventory12[floor(this._DN1)][index5])
                        this._UIinventory12On[floor(this._DN1)][index5] = 0
    this._UIinventory12[1] = addImgInst("PetBreedFg.png")
    attachImageToActor(this._UIinventory12[1], this.actor, 17, 66, 1)
    this._UIinventory12On[1] = 1
    attachImageToActor(this._UIinventory12[3], this.actor, 680, floor(this._GenINFO[4]), 1)
    this._UIinventory12On[3] = 1
    if this._GenINFO[0] == 0:
        this._UIinventory12[2][0] = addImgInst("PetTerritory0.png")
        attachImageToActor(this._UIinventory12[2][0], this.actor, 25, 68, 1)
        this._UIinventory12On[2][0] = 1
        this._UIinventory12[2][1] = addImgInst("PetTerritory2.png")
        attachImageToActor(this._UIinventory12[2][1], this.actor, 25, 345, 1)
        this._UIinventory12On[2][1] = 1
        this._UIinventory12[12][0] = addImgInst("PetTerritoryBar0.png")
        attachImageToActor(this._UIinventory12[12][0], this.actor, 336, 392, 1)
        AdjustImgInst(
            "width", this._UIinventory12[12][0], 323
            * ceil(
                100
                * min(
                    1,
                    max(
                        0,
                        save.Territory[floor(this._GenINFO[0])][0]
                        / max(PetStuff("TotalTrekkingREQ", "0", this._GenINFO[0], 0), 1)
                    )
                )
            )
        )
        this._UIinventory12On[12][0] = 1
    elif this._GenINFO[0] == 1:
        this._UIinventory12[2][0] = addImgInst("PetTerritory1.png")
        attachImageToActor(this._UIinventory12[2][0], this.actor, 25, 66, 1)
        this._UIinventory12On[2][0] = 1
        this._UIinventory12[2][1] = addImgInst("PetTerritory2.png")
        attachImageToActor(this._UIinventory12[2][1], this.actor, 25, 214, 1)
        this._UIinventory12On[2][1] = 1
        this._UIinventory12[2][2] = addImgInst("PetTerritory3.png")
        attachImageToActor(this._UIinventory12[2][2], this.actor, 25, 345, 1)
        this._UIinventory12On[2][2] = 1
        for index6 in range(2): # walks save.Territory[0..1]
            this._UIinventory12[12][index6] = addImgInst("PetTerritoryBar"
              + index6 + ".png")
            attachImageToActor(this._UIinventory12[12][index6], this.actor, 336, 261
              + 131 * index6, 1)
            AdjustImgInst(
                "width", this._UIinventory12[12][index6], 323
                * ceil(
                    100
                    * min(
                        1,
                        max(
                            0,
                            save.Territory[index6][0]
                            / max(PetStuff("TotalTrekkingREQ", "0", index6, 0), 1)
                        )
                    )
                )
            )
            this._UIinventory12On[12][index6] = 1
    else:
        this._UIinventory12[2][0] = addImgInst("PetTerritory"
          + this._GenINFO[0] + ".png")
        attachImageToActor(this._UIinventory12[2][0], this.actor, 25, 81, 1)
        this._UIinventory12On[2][0] = 1
        this._UIinventory12[2][1] = addImgInst("PetTerritory"
          + (this._GenINFO[0] + 1) + ".png")
        attachImageToActor(this._UIinventory12[2][1], this.actor, 25, 214, 1)
        this._UIinventory12On[2][1] = 1
        this._UIinventory12[2][2] = addImgInst("PetTerritory"
          + (this._GenINFO[0] + 2) + ".png")
        attachImageToActor(this._UIinventory12[2][2], this.actor, 25, 345, 1)
        this._UIinventory12On[2][2] = 1
        for index7 in range(3):
            this._UIinventory12[12][index7] = addImgInst("PetTerritoryBar"
              + round(this._GenINFO[0] - 2 + index7)
              + ".png")
            attachImageToActor(this._UIinventory12[12][index7], this.actor, 336, 133
              * floor(index7) + -2 * floor(index7 / 2)
              + 128, 1)
            AdjustImgInst(
                "width", this._UIinventory12[12][index7], 323
                * ceil(
                    100
                    * min(
                        1,
                        max(
                            0,
                            save.Territory[floor(this._GenINFO[0] - 2 + index7)][0]
                            / max(PetStuff("TotalTrekkingREQ", "0", this._GenINFO[0]
                              - 2 + index7, 0), 1)
                        )
                    )
                )
            )
            this._UIinventory12On[12][index7] = 1
    if this._GenINFO[0] == 0:
        for i in range(31): # walks save.Pets[0..30]
            if "none" == save.Pets[i][0]:
                this._UIinventory12[6][i] = addImgInst("PetBackcard4.png")
                this._UIinventory12[8][i] = addImgInst("Blank.png")
            else:
                this._UIinventory12[6][i] = addImgInst("PetBackcard"
                  + CustomLists.PetGenes[floor(save.Pets[i][1])][1]
                  + ".png")
                o = this._UIinventory12[8]
                s = this._MobImgMap
                o[i] = imginstACTOR(s[str(save.Pets[i][0])].clone())
                AdjustImgInst("height", this._UIinventory12[8][i], round(100
                  / Engine.SCALE))
                AdjustImgInst("width", this._UIinventory12[8][i], round(100
                  / Engine.SCALE))
                if save.Pets[i][1] == 5:
                    setFilterForImage(
                        this._UIinventory12[8][i],
                        createHueFilter(save.Pets[i][3])
                    )
            if i < 27 and i >= this._GenINFO[20]:
                this._UIinventory12[6][i] = addImgInst("Blank.png")
                this._UIinventory12[8][i] = addImgInst("Blank.png")
            if i < 27:
                attachImageToActor(this._UIinventory12[6][i], this.actor, 35
                  + 71 * (i - 9 * floor(i / 9)), 108
                  + 71 * floor(i / 9), 1)
            else:
                attachImageToActor(this._UIinventory12[6][i], this.actor, 35
                  + 71 * (i - 9 * floor(i / 9)), 383
                  + 0 * floor(i / 9), 1)
            this._UIinventory12On[6][i] = 1
        e = 0
        while e < 31:
            i = e
            e += 1
            if i < 27:
                attachImageToActor(
                    this._UIinventory12[8][i], this.actor,
                    floor(
                        PetStuff("Xoffset_PetDisplay", str(save.Pets[i][0]), 0, 0)
                          + 35 + 71 * (i - 9 * floor(i / 9))
                    ),
                    floor(
                        PetStuff("Yoffset_PetDisplay", str(save.Pets[i][0]), 0, 0)
                          + 108 + 71 * floor(i / 9)
                    ), 1
                )
            else:
                attachImageToActor(
                    this._UIinventory12[8][i], this.actor,
                    floor(
                        PetStuff("Xoffset_PetDisplay", str(save.Pets[i][0]), 0, 0)
                          + 35 + 71 * (i - 9 * floor(i / 9))
                    ),
                    floor(
                        PetStuff("Yoffset_PetDisplay", str(save.Pets[i][0]), 0, 0)
                          + 383 + 0 * floor(i / 9)
                    ), 1
                )
            this._UIinventory12On[8][i] = 1
        this._UIinventory12[9][0] = addImgInst(save.Territory[floor(this._GenINFO[0])][3]
          + ".png")
        attachImageToActor(this._UIinventory12[9][0], this.actor, 404, 419, 1)
        this._UIinventory12On[9][0] = 1
        this._UIinventory12[9][1] = addImgInst(save.Territory[floor(this._GenINFO[0])][5]
          + ".png")
        attachImageToActor(this._UIinventory12[9][1], this.actor, 454, 419, 1)
        this._UIinventory12On[9][1] = 1
        this._UIinventory12[9][2] = addImgInst(save.Territory[floor(this._GenINFO[0])][7]
          + ".png")
        attachImageToActor(this._UIinventory12[9][2], this.actor, 504, 419, 1)
        this._UIinventory12On[9][2] = 1
    elif this._GenINFO[0] == 1:
        for i in range(26): # walks save.Pets[9..34]
            if "none" == save.Pets[i + 9][0]:
                this._UIinventory12[6][i] = addImgInst("PetBackcard4.png")
                this._UIinventory12[8][i] = addImgInst("Blank.png")
            else:
                this._UIinventory12[6][i] = addImgInst("PetBackcard"
                  + CustomLists.PetGenes[floor(save.Pets[i + 9][1])][1]
                  + ".png")
                o = this._UIinventory12[8]
                s = this._MobImgMap
                o[i] = imginstACTOR(s[str(save.Pets[i + 9][0])].clone())
                AdjustImgInst("height", this._UIinventory12[8][i], round(100
                  / Engine.SCALE))
                AdjustImgInst("width", this._UIinventory12[8][i], round(100
                  / Engine.SCALE))
                if save.Pets[i + 9][1] == 5:
                    setFilterForImage(
                        this._UIinventory12[8][i],
                        createHueFilter(save.Pets[i + 9][3])
                    )
            if i < 18 and i + 9 >= this._GenINFO[20]:
                this._UIinventory12[6][i] = addImgInst("Blank.png")
                this._UIinventory12[8][i] = addImgInst("Blank.png")
            if i < 18:
                attachImageToActor(this._UIinventory12[6][i], this.actor, 35
                  + 71 * (i - 9 * floor(i / 9)), 68
                  + 71 * floor(i / 9), 1)
            else:
                attachImageToActor(this._UIinventory12[6][i], this.actor, 35
                  + 71 * (i - 18 - 4 * floor((i - 18) / 4)), 252
                  + 131 * floor((i - 18) / 4), 1)
            this._UIinventory12On[6][i] = 1
        e = 0
        while e < 26:
            i = e
            e += 1
            if i < 18:
                attachImageToActor(
                    this._UIinventory12[8][i], this.actor,
                    floor(
                        35
                        + PetStuff("Xoffset_PetDisplay", str(save.Pets[i + 9][0]), 0, 0)
                          + 71 * (i - 9 * floor(i / 9))
                    ),
                    floor(
                        PetStuff("Yoffset_PetDisplay", str(save.Pets[i + 9][0]), 0, 0)
                          + 68 + 71 * floor(i / 9)
                    ), 1
                )
            else:
                attachImageToActor(
                    this._UIinventory12[8][i], this.actor,
                    floor(
                        35
                        + PetStuff("Xoffset_PetDisplay", str(save.Pets[i + 9][0]), 0, 0)
                          + 71 * (i - 18 - 4 * floor((i - 18) / 4))
                    ),
                    floor(
                        PetStuff("Yoffset_PetDisplay", str(save.Pets[i + 9][0]), 0, 0)
                          + 252 + 131 * floor((i - 18) / 4)
                    ), 1
                )
            this._UIinventory12On[8][i] = 1
        this._DN1 = 0
        for temp in range(3):
            this._UIinventory12[floor(9
              + this._DN1)][temp] = addImgInst(save.Territory[floor(this._DN1)][3
              + 2 * temp] + ".png")
            attachImageToActor(this._UIinventory12[floor(9
              + this._DN1)][temp], this.actor, 404
              + 50 * temp, floor(288 + 131
              * this._DN1), 1)
            this._UIinventory12On[floor(9 + this._DN1)][temp] = 1
        this._DN1 = 1
        for temp in range(3):
            this._UIinventory12[floor(9
              + this._DN1)][temp] = addImgInst(save.Territory[floor(this._DN1)][3
              + 2 * temp] + ".png")
            attachImageToActor(this._UIinventory12[floor(9
              + this._DN1)][temp], this.actor, 404
              + 50 * temp, floor(288 + 131
              * this._DN1), 1)
            this._UIinventory12On[floor(9 + this._DN1)][temp] = 1
    else:
        for i in range(12):
            if "none" == save.Pets[floor(i + (27 + 4 * (this._GenINFO[0] - 2)))][0]:
                this._UIinventory12[6][i] = addImgInst("PetBackcard4.png")
                this._UIinventory12[8][i] = addImgInst("Blank.png")
            else:
                this._UIinventory12[6][i] = addImgInst("PetBackcard"
                  + CustomLists.PetGenes[floor(save.Pets[floor(i
                  + (27 + 4 * (this._GenINFO[0] - 2)))][1])][1]
                  + ".png")
                o = this._UIinventory12[8]
                s = this._MobImgMap
                o[i] = imginstACTOR(s[str(save.Pets[floor(i
                  + (27 + 4 * (this._GenINFO[0] - 2)))][0])].clone())
                AdjustImgInst("height", this._UIinventory12[8][i], round(100
                  / Engine.SCALE))
                AdjustImgInst("width", this._UIinventory12[8][i], round(100
                  / Engine.SCALE))
                if save.Pets[floor(i + (27 + 4 * (this._GenINFO[0] - 2)))][1] == 5:
                    setFilterForImage(
                        this._UIinventory12[8][i],
                        createHueFilter(save.Pets[floor(i
                          + (27 + 4 * (this._GenINFO[0] - 2)))][3])
                    )
            attachImageToActor(this._UIinventory12[6][i], this.actor, 35
              + 71 * (i - 4 * floor(i / 4)), 133
              * floor(i / 4) + -2 * floor(i / 8)
              + 119, 1)
            this._UIinventory12On[6][i] = 1
        for i in range(12):
            attachImageToActor(
                this._UIinventory12[8][i], this.actor,
                floor(
                    PetStuff("Xoffset_PetDisplay", str(save.Pets[floor(i
                      + (27 + 4 * (this._GenINFO[0] - 2)))][0]), 0, 0)
                      + 35 + 71 * (i - 4 * floor(i
                      / 4))
                ),
                floor(
                    PetStuff("Yoffset_PetDisplay", str(save.Pets[floor(i
                      + (27 + 4 * (this._GenINFO[0] - 2)))][0]), 0, 0)
                      + 119 + 133 * floor(i / 4)
                      + -2 * floor(i / 8)
                ), 1
            )
            this._UIinventory12On[8][i] = 1
        for i in range(3):
            this._DN1 = i
            for index8 in range(3):
                this._UIinventory12[floor(9
                  + this._DN1)][index8] = addImgInst(save.Territory[floor(this._GenINFO[0]
                  - 2 + this._DN1)][3 + 2 * index8]
                  + ".png")
                attachImageToActor(this._UIinventory12[floor(9
                  + this._DN1)][index8], this.actor, 404
                  + 50 * index8, floor(133 * this._DN1
                  + -2 * floor(this._DN1 / 2)
                  + 155), 1)
                this._UIinventory12On[floor(9 + this._DN1)][index8] = 1
    if this._GenINFO[0] == 0:
        if this._GenINFO[19] < 1:
            attachImageToActor(this._UIinventory12[15], this.actor, 35, 380, 1)
            this._UIinventory12On[15] = 1
    elif this._GenINFO[0] == 1:
        if this._GenINFO[19] < 2:
            attachImageToActor(this._UIinventory12[15], this.actor, 35, 380, 1)
            this._UIinventory12On[15] = 1
    elif this._GenINFO[19] < round(this._GenINFO[0] + 1):
        attachImageToActor(this._UIinventory12[15], this.actor, 35, 380, 1)
        this._UIinventory12On[15] = 1
if "e" in this._TRIGGEREDtext and save.CurrentMap == 150:
    for index9 in range(27): # walks save.Pets[0..26]
        this._DT = save.Pets[index9][0]
          + ("," + save.Pets[index9][1]
          + "," + save.Pets[index9][2]
          + "," + save.Pets[index9][3])
        if this._GenINFO[12][index9] != this._DT:
            if null != this._GenINFO[13][index9]:
                this._DummyDistance = this._GenINFO[13][index9].ActorEvents_1._MonsterID
                  - 1
                save.MonsterWillDie.splice(
                    floor(this._GenINFO[13][index9].ActorEvents_1._MonsterID), 1
                )
                save.MonsterAlive.splice(
                    floor(this._GenINFO[13][index9].ActorEvents_1._MonsterID), 1
                )
                save.MonsterHP.splice(
                    floor(this._GenINFO[13][index9].ActorEvents_1._MonsterID), 1
                )
                setValueForScene(
                    save.SceneEvents_n, "_NumberOfEnemiesTEMP",
                    getValueForScene(
                        save.SceneEvents_n, "_NumberOfEnemiesTEMP"
                    ) - 1
                )
                for index10 in range(floor(len(save.MapMonstersList) - (this._DummyDistance + 1))):
                    o = save.MapMonstersList
                    m = floor(this._DummyDistance + (index10 + 1))
                    o[m].ActorEvents_1._MonsterID = save.MapMonstersList[floor(this._DummyDistance
                      + (index10 + 1))].ActorEvents_1._MonsterID
                      - 1
                HxOverrides.remove(save.MapMonstersList, this._GenINFO[13][index9])
                recycleActor(this._GenINFO[13][index9])
                this._GenINFO[13][index9] = null
            if "none" != save.Pets[index9][0]:
                save.DummyText3 = "PetInFenceYard"
                CreateMonster(
                    str(save.Pets[index9][0]), 9,
                    randomInt(
                        floor(save.NodeX[9]),
                        floor(save.NodeLength[9])
                    )
                )
                this._GenINFO[13][index9] = getLastCreatedActor()
                this._GenINFO[13][index9].clearFilters()
                save.Pets
            this._GenINFO[12][index9] = this._DT
if "g" in this._TRIGGEREDtext:
    if this._UIinventory12On[13][0] == 1:
        removeImage(this._UIinventory12[13][0])
        this._UIinventory12On[13][0] = 0
    if this._UIinventory12On[13][1] == 1:
        removeImage(this._UIinventory12[13][1])
        this._UIinventory12On[13][1] = 0
if "f" in this._TRIGGEREDtext:
    if this._UIinventory12On[13][0] == 1:
        removeImage(this._UIinventory12[13][0])
        this._UIinventory12On[13][0] = 0
    if this._UIinventory12On[13][1] == 1:
        removeImage(this._UIinventory12[13][1])
        this._UIinventory12On[13][1] = 0
    if this._GenINFO[15] == 1:
        this._UIinventory12[13][0] = addImgInst("PetBackcard"
          + CustomLists.PetGenes[floor(save.Pets[floor(this._GenINFO[16])][1])][1]
          + ".png")
        o = this._UIinventory12[13]
        s = this._MobImgMap
        o[1] = imginstACTOR(s[Pets_entry].clone())
        this._GenINFO[17][0] = PetStuff("Xoffset_PetDisplay", Pets_entry, 0, 0)
        this._GenINFO[17][1] = PetStuff("Yoffset_PetDisplay", Pets_entry, 0, 0)
    elif this._GenINFO[15] == 2:
        this._UIinventory12[13][0] = addImgInst("PetBackcard"
          + CustomLists.PetGenes[floor(save.PetsStored[floor(this._GenINFO[16])][1])][1]
          + ".png")
        o = this._UIinventory12[13]
        s = this._MobImgMap
        o[1] = imginstACTOR(s[PetsStored_entry].clone())
        this._GenINFO[17][0] = PetStuff("Xoffset_PetDisplay", PetsStored_entry, 0, 0)
        this._GenINFO[17][1] = PetStuff("Yoffset_PetDisplay", PetsStored_entry, 0, 0)
    AdjustImgInst("height", this._UIinventory12[13][1], round(100 / Engine.SCALE))
    AdjustImgInst("width", this._UIinventory12[13][1], round(100 / Engine.SCALE))
    if this._GenINFO[15] == 1:
        if save.Pets[floor(this._GenINFO[16])][1] == 5:
            setFilterForImage(
                this._UIinventory12[13][1],
                createHueFilter(save.Pets[floor(this._GenINFO[16])][3])
            )
    elif this._GenINFO[15] == 2 and save.PetsStored[floor(this._GenINFO[16])][1] == 5:
        setFilterForImage(
            this._UIinventory12[13][1],
            createHueFilter(save.PetsStored[floor(this._GenINFO[16])][3])
        )
    this._UIinventory12[13][0].set_alpha(0.8)
    this._UIinventory12[13][1].set_alpha(0.8)
    attachImageToActor(
        this._UIinventory12[13][0], this.actor,
        floor(getMouseX() - 33),
        floor(getMouseY() - 33), 1
    )
    this._UIinventory12On[13][0] = 1
    if this._GenINFO[15] == 1 or this._GenINFO[15] == 2:
        attachImageToActor(
            this._UIinventory12[13][1], this.actor,
            floor(this._GenINFO[17][0] + (getMouseX() - 33)),
            floor(this._GenINFO[17][1] + (getMouseY() - 33)), 1
        )
    this._UIinventory12On[13][1] = 1
if "h" in this._TRIGGEREDtext:
    this._GenINFO[30] = 0
    this._GenINFO[33] = 0
    this._GenINFO[34] = 0
    this._GenINFO[38] = []
    if this._GenINFO[128] == 0:
        this._GenINFO[22][0] = -1
    this._GenINFO[23][0] = -1
    if this._GenINFO[128] == 0:
        this._GenINFO[22][1] = -1
    this._GenINFO[23][1] = -1
    if this._GenINFO[128] == 0:
        this._GenINFO[22][2] = -1
    this._GenINFO[23][2] = -1
    if this._GenINFO[128] == 0:
        this._GenINFO[22][3] = -1
    this._GenINFO[23][3] = -1
    if this._GenINFO[128] == 0:
        this._GenINFO[22][4] = -1
    this._GenINFO[23][4] = -1
    if this._GenINFO[128] == 0:
        this._GenINFO[22][5] = -1
    this._GenINFO[23][5] = -1
    for i in range(28):
        this._DN1 = i
        if this._DN1 != 0
            and this._DN1 != 4
            and this._DN1 != 5
            and this._DN1 != 7
            and this._DN1 != 13
            and this._DN1 != 14:
            if this._DN1 in (0, 1, 3, 4, 15, 16, 17, 999, 999):
                if this._UIinventory12On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory12[floor(this._DN1)])
                    this._UIinventory12On[floor(this._DN1)] = 0
            else:
                for index11 in range(len(this._UIinventory12[floor(this._DN1)])):
                    if this._UIinventory12On[floor(this._DN1)][index11] == 1:
                        removeImage(this._UIinventory12[floor(this._DN1)][index11])
                        this._UIinventory12On[floor(this._DN1)][index11] = 0
    if "PetFight" in TerritoryInfo_entry:
        this._UIinventory12[1] = addImgInst(TerritoryInfo_entry)
    else:
        s = cache.DNSM
        s.InstaceImgZz = getSubImage(
            getExternalImage(TerritoryInfo_entry), round(261
              / (2 * Engine.SCALE)), round(134
              / (2 * Engine.SCALE)), floor(676
              / Engine.SCALE), floor(408
              / Engine.SCALE)
        )
        s = cache.DNSM
        s.InstaceImgZz = new BitmapWrapper(new Bitmap(cache.DNSM.InstaceImgZz))
        cache.DNSM.InstaceImgZz.set_scaleY(
            100 * Engine.SCALE / 100
        )
        cache.DNSM.InstaceImgZz.set_scaleX(
            100 * Engine.SCALE / 100
        )
        this._UIinventory12[1] = cache.DNSM.InstaceImgZz
        cache.DNSM.InstaceImgZz = "hi"
    attachImageToActor(this._UIinventory12[1], this.actor, 17, 66, 1)
    this._UIinventory12On[1] = 1
    this._UIinventory12[17] = addImgInst("PetFightFloor"
      + Breeding("TerritoryID", "0", this._GenINFO[10], 0)
      + ".png")
    attachImageToActor(this._UIinventory12[17], this.actor, 17, 317, 1)
    this._UIinventory12On[17] = 1
    attachImageToActor(this._UIinventory12[16], this.actor, 28, 13, 1)
    this._UIinventory12On[16] = 1
    moveImageTo(this._UIinventory12[16], 28, 71, 1, Easing.expoOut)
    if this._GenINFO[10] == 14.5:
        attachImageToActor(this._UIinventory12[24][1], this.actor, 260, 13, 1)
        this._UIinventory12On[24][1] = 1
        moveImageTo(this._UIinventory12[24][1], 260, 179, 1.83, Easing.expoOut)
        attachImageToActor(this._UIinventory12[24][2], this.actor, 586, 13, 1)
        this._UIinventory12On[24][2] = 1
        moveImageTo(this._UIinventory12[24][2], 586, 114, 1.83, Easing.expoOut)
    attachImageToActor(this._UIinventory12[24][0], this.actor, 268, 13, 1)
    this._UIinventory12On[24][0] = 1
    moveImageTo(this._UIinventory12[24][0], 268, 119, 1.83, Easing.expoOut)
    attachImageToActor(this._UIinventory12[21][0], this.actor, 58, 29, 1)
    this._UIinventory12On[21][0] = 1
    AdjustImgInst("width", this._UIinventory12[21][0], 27000 * pow(-1, 2))
    moveImageTo(this._UIinventory12[21][0], 58, 87, 1, Easing.expoOut)
    setOrderForImage(this._UIinventory12[21][0], 0)
    attachImageToActor(this._UIinventory12[21][1], this.actor, 652, 29, 1)
    this._UIinventory12On[21][1] = 1
    AdjustImgInst("width", this._UIinventory12[21][1], 27000 * pow(-1, 3))
    moveImageTo(this._UIinventory12[21][1], 652, 87, 1, Easing.expoOut)
    setOrderForImage(this._UIinventory12[21][1], 0)
    setOrderForImage(this._UIinventory12[16], 0)
    setOrderForImage(this._UIinventory12[24][0], 0)
    setOrderForImage(this._UIinventory12[24][1], 0)
    setOrderForImage(this._UIinventory12[24][2], 0)
    setOrderForImage(this._UIinventory12[1], 0)
    for i in range(floor(max(6 - Breeding("PetBattleSlots", "0", 0, 0), 0))):
        attachImageToActor(this._UIinventory12[25][i], this.actor, 44 + 67 * i, 354, 1)
        this._UIinventory12On[25][i] = 1
    this._TRIGGEREDtext = "c"
    this._customEvent_PetDeploying2()
```

**Uses:** `AdjustImgInst`, `Breeding`, `CreateMonster`, `PetStuff`, `_customEvent_PetDeploying2`, `addImgInst`, `clearFilters`, `clone`, `imginstACTOR`, `set_alpha`, `set_scaleX`, `set_scaleY`, `splice`  
**Reads:** `CurrentMap`, `CustomLists`, `DummyNumbersStatManager`, `DummyText3`, `MapMonstersList`, `MonsterAlive`, `MonsterHP`, `MonsterWillDie`, `NodeLength`, `NodeX`, `Pets`, `PetsStored`, `SceneEvents_n`, `Territory`  

### _customEvent_PetDeploying2

**Tables:** `TerritoryInfo[*][*]`

```python
if "a" in this._TRIGGEREDtext:
    for i in range(6):
        if this._GenINFO[22][i] != this._GenINFO[23][i]:
            if this._GenINFO[22][i] == -1:
                this._GenINFO[21][i].disableActorDrawing()
            else:
                this._GenINFO[21][i].enableActorDrawing()
                this._GenINFO[21][i].ActorEvents_1._MonsterType = str(save.PetsStored[floor(this._GenINFO[22][i])][0])
                r = save.MonsterDefinitionsGET
                r = r[this._GenINFO[21][i].ActorEvents_1._MonsterType].DeathFrame
                this._GenINFO[21][i].ActorEvents_1._DeathFrame = r
                r = save.MonsterDefinitionsGET
                s = r[this._GenINFO[21][i].ActorEvents_1._MonsterType].MovingFrame
                this._GenINFO[21][i].ActorEvents_1._MovingFrame = s
                this._GenINFO[21][i].ActorEvents_1._MonsterHPtotal2 = PetStuff("TotalHP", "0", i, 0)
                this._GenINFO[21][i].ActorEvents_1._MonsterHPtot = this._GenINFO[21][i].ActorEvents_1._MonsterHPtotal2
                this._GenINFO[21][i].setAnimation(this._GenINFO[21][i].ActorEvents_1._MonsterType)
                this._GenINFO[21][i].setX(31
                  + 67 * i + PetStuff("Xoffset_PetDisplay", this._GenINFO[21][i].ActorEvents_1._MonsterType, 0, 0))
                s = this._GenINFO[21][i]
                r = save.MonsterDefinitionsGET
                o = 347 + 1.5 * (50 - r[this._GenINFO[21][i].ActorEvents_1._MonsterType].HeightOfMonster)
                r = save.MonsterDefinitionsGET
                s.setY(
                    o + (r[this._GenINFO[21][i].ActorEvents_1._MonsterType].HeightOfMonster
                      - 50) / 2
                    + PetStuff("Yoffset_PetSpawn", this._GenINFO[21][i].ActorEvents_1._MonsterType, 0, 0)
                    + PetStuff("Yoffset_PetFIGHT", this._GenINFO[21][i].ActorEvents_1._MonsterType, 0, 0)
                )
                this._GenINFO[21][i].bringToFront()
                this._GenINFO[21][i].setZIndex(this.actor.getZIndex() + 1)
                this._GenINFO[21][i].growTo(2, 2, 0, Easing.linear)
                this._GenINFO[21][i].clearFilters()
                if save.PetsStored[floor(this._GenINFO[22][i])][1] == 5:
                    this._GenINFO[21][i].setFilter([createHueFilter(save.PetsStored[floor(this._GenINFO[22][i])][3])])
            this._GenINFO[23][i] = this._GenINFO[22][i]
    for i in range(6):
        if this._GenINFO[22][i] != -1:
            this._GenINFO[21][i].ActorEvents_1._MonsterHPtotal2 = PetStuff("TotalHP", "0", i, 0)
            this._GenINFO[21][i].ActorEvents_1._MonsterHPtot = this._GenINFO[21][i].ActorEvents_1._MonsterHPtotal2
        this._GenINFO[21][5 - i].setZIndex(this.actor.getZIndex() + 1)
if "b" in this._TRIGGEREDtext:
    for i in range(6):
        this._DN1 = 18 + i
        if this._DN1 != 21:
            for index in range(len(this._UIinventory12[floor(this._DN1)])):
                if this._UIinventory12On[floor(this._DN1)][index] == 1:
                    removeImage(this._UIinventory12[floor(this._DN1)][index])
                    this._UIinventory12On[floor(this._DN1)][index] = 0
    for i in range(6):
        if this._GenINFO[22][i] != -1:
            this._UIinventory12[19][i] = addImgInst("GeneFill"
              + save.PetsStored[floor(this._GenINFO[22][i])][1]
              + ".png")
            this._UIinventory12[20][i] = addImgInst("GeneOver"
              + save.PetsStored[floor(this._GenINFO[22][i])][1]
              + ".png")
            attachImageToActor(this._UIinventory12[18][i], this.actor, 45
              + 67 * i, 427, 1)
            this._UIinventory12On[18][i] = 1
            attachImageToActor(this._UIinventory12[19][i], this.actor, 47
              + 67 * i, 469, 1)
            this._UIinventory12On[19][i] = 1
            attachImageToActor(this._UIinventory12[20][i], this.actor, 45
              + 67 * i, 427, 1)
            this._UIinventory12On[20][i] = 1
            attachImageToActor(this._UIinventory12[22][i], this.actor, 38
              + 67 * i, 418, 1)
            this._UIinventory12On[22][i] = 1
            attachImageToActor(this._UIinventory12[23][i], this.actor, 39
              + 67 * i, 419, 1)
            this._UIinventory12On[23][i] = 1
            AdjustImgInst("width", this._UIinventory12[23][i], 5600)
if "c" in this._TRIGGEREDtext:
    this._DN3 = 0
    for i in range(5):
        if not str(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][8 + 4 * i]).startswith("Mob"):
            this._DN3 += 1
    for i in range(5):
        if str(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][8 + 4 * i]).startswith("Mob"):
            this._GenINFO[21][i + 6].disableActorDrawing()
        else:
            if "c#" != this._TRIGGEREDtext:
                this._GenINFO[21][i + 6].enableActorDrawing()
            else:
                this._GenINFO[21][i + 6].disableActorDrawing()
            s = this._GenINFO[21]
            s[i + 6].ActorEvents_1._MonsterType = str(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][8
              + 4 * i])
            s = this._GenINFO[21]
            r = save.MonsterDefinitionsGET
            r = r[this._GenINFO[21][i + 6].ActorEvents_1._MonsterType].DeathFrame
            s[i + 6].ActorEvents_1._DeathFrame = r
            s = this._GenINFO[21]
            r = save.MonsterDefinitionsGET
            o = r[this._GenINFO[21][i + 6].ActorEvents_1._MonsterType].MovingFrame
            s[i + 6].ActorEvents_1._MovingFrame = o
            s = this._GenINFO[21]
            s[i + 6].ActorEvents_1._MonsterHPtotal2 = CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][9
              + 4 * i]
            this._GenINFO[21][i + 6].ActorEvents_1._MonsterHPtot = this._GenINFO[21][i
              + 6].ActorEvents_1._MonsterHPtotal2
            this._GenINFO[21][i + 6].setAnimation(this._GenINFO[21][i
              + 6].ActorEvents_1._MonsterType)
            this._GenINFO[21][i + 6].setX(this._GenINFO[25][floor(2
              * (this._DN3 - 1))] + i * this._GenINFO[25][floor(2
              * (this._DN3 - 1) + 1)] + PetStuff("Xoffset_PetDisplay", this._GenINFO[21][i
              + 6].ActorEvents_1._MonsterType, 0, 0))
            s = this._GenINFO[21][i + 6]
            r = save.MonsterDefinitionsGET
            o = 347 + 1.5 * (50 - r[this._GenINFO[21][i
              + 6].ActorEvents_1._MonsterType].HeightOfMonster)
            r = save.MonsterDefinitionsGET
            s.setY(
                o + (r[this._GenINFO[21][i
                  + 6].ActorEvents_1._MonsterType].HeightOfMonster
                  - 50) / 2
                + PetStuff("Yoffset_PetSpawn", this._GenINFO[21][i
                  + 6].ActorEvents_1._MonsterType, 0, 0)
                + PetStuff("Yoffset_PetFIGHT", this._GenINFO[21][i
                  + 6].ActorEvents_1._MonsterType, 0, 0)
            )
            this._GenINFO[21][i + 6].bringToFront()
            this._GenINFO[21][i + 6].setZIndex(this.actor.getZIndex() + 1)
            this._GenINFO[21][i + 6].clearFilters()
            this._GenINFO[21][i + 6].setFilter([createHueFilter(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][10
              + 4 * i])])
            this._GenINFO[21][i + 6].growTo(-1
              * CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][11
              + 4 * i] / 100, CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][11
              + 4 * i] / 100, 0, Easing.linear)
    this._GenINFO[21][10].setZIndex(this.actor.getZIndex() + 1)
    this._GenINFO[21][9].setZIndex(this.actor.getZIndex() + 1)
    this._GenINFO[21][8].setZIndex(this.actor.getZIndex() + 1)
    this._GenINFO[21][7].setZIndex(this.actor.getZIndex() + 1)
    this._GenINFO[21][6].setZIndex(this.actor.getZIndex() + 1)
    save.OriginPixelActor[7].setZIndex(this._GenINFO[21][10].getZIndex() + 1)
if "d" in this._TRIGGEREDtext:
    this._DL2 = []
    this._DN1 = this._DL1[1]
    this._DT = if this._DN1 > 1 then "c" else if this._DN1 == 0.324 then "_c" else "temp"
    this._DN2 = this._DL1[2]
    this._DN3 = this._DL1[4] + (randomInt(-28, 28)
      * this._DL1[3] + 3.5 * (1 + pow(-1, this._DN2 + 1)))
    this._DN4 = this._DL1[5] + (randomInt(-2, 2) * this._DL1[3] + -17 * this._DN2)
    this._DN5 = this._DL1[0]
    if this._DN5 >= pow(10, 0):
        this._DN6 = 1
    if this._DN5 >= pow(10, 1):
        this._DN6 = 2
    if this._DN5 >= pow(10, 2):
        this._DN6 = 3
    if this._DN5 >= pow(10, 3):
        this._DN6 = 4
    if this._DN5 >= pow(10, 4):
        this._DN6 = 5
    if this._DN5 >= pow(10, 5):
        this._DN6 = 6
    if this._DN5 >= pow(10, 6):
        this._DN6 = 7
    if this._GenINFO[126] == 0:
        if "c" == this._DT:
            this._DL2.push(addImgInst("critc.png"))
        else:
            this._DL2.push(addImgInst("Blank.png"))
        if this._DN5 == 0:
            this._DL2[0] = addImgInst("Blank.png")
        attachImageToActor(
            this._DL2[0],
            save.OriginPixelActor[7], floor(this._DN3
              - (5 * this._DN6 + 8)), floor(this._DN4
              - 21), 1
        )
        for index2 in range(7):
            if this._DN5 >= pow(10, index2):
                this._DL2.push(addImgInst(str(str(round(this._DN5)).charAt(index2))
                  + this._DT + ".png"))
                attachImageToActor(
                    this._DL2[index2 + 1],
                    save.OriginPixelActor[7], floor(this._DN3
                      + (10 * index2 - 5 * this._DN6)), floor(this._DN4
                      - 15 + 0.5 * (pow(-1, index2 + 1) + 1)), 1
                )
                if "1" == str(round(this._DN5)).charAt(index2):
                    this._DN3 -= 2
            elif index2 == 0:
                if this._DN1 == -1:
                    this._DL2.push(addImgInst("miss.png"))
                else:
                    this._DL2.push(addImgInst("block.png"))
                attachImageToActor(
                    this._DL2[1],
                    save.OriginPixelActor[7], floor(this._DN3
                      + -20), floor(this._DN4
                      - 15 + 0.5 * (pow(-1, index2 + 1) + 1)), 1
                )
            else:
                this._DL2.push(addImgInst("Blank.png"))
                attachImageToActor(
                    this._DL2[index2 + 1],
                    save.OriginPixelActor[7], floor(this._DN3
                      + (10 * index2 - 5 * this._DN6)), floor(this._DN4
                      - 15 + 0.5 * (pow(-1, index2 + 1) + 1)), 1
                )
    else:
        this._DL2.push(0)
        this._DL2.push(0)
        this._DL2.push(0)
        this._DL2.push(0)
        this._DL2.push(0)
        this._DL2.push(0)
        this._DL2.push(0)
        this._DL2.push(0)
    this._DL2.push(this._DN4)
    this._DL2.push(0.1 * this._DN2)
    if 0.1 * this._DN2 > 0 and this._GenINFO[126] == 0:
        this._DL2[0].set_alpha(0)
        this._DL2[1].set_alpha(0)
        this._DL2[2].set_alpha(0)
        this._DL2[3].set_alpha(0)
        this._DL2[4].set_alpha(0)
        this._DL2[5].set_alpha(0)
        this._DL2[6].set_alpha(0)
        this._DL2[7].set_alpha(0)
    this._DL2.push(5)
    if this._GenINFO[126] == 1:
        this._DL2.push(0)
    else:
        this._DL2.push(1)
    this._GenINFO[27].push(this._DL2)
if "e" in this._TRIGGEREDtext:
    this._TRIGGEREDtext = "e"
    this._customEvent_BulletMove()
```

**Uses:** `AdjustImgInst`, `Breeding`, `PetStuff`, `_customEvent_BulletMove`, `addImgInst`, `bringToFront`, `charAt`, `clearFilters`, `disableActorDrawing`, `enableActorDrawing`, `getZIndex`, `growTo`, `push`, `setAnimation`, `setFilter`, `setX`, `setY`, `setZIndex`, `set_alpha`  
**Reads:** `CustomLists`, `MonsterDefinitionsGET`, `OriginPixelActor`, `PetsStored`  

### _customEvent_PetUpg

**Tables:** `PetGenes[*][1]`, `PetStats[*][*][1]`, `PetUpgradeINFO[*]`, `PetUpgradeINFO[*][2]`, `PetUpgradeINFO[*][3]`, `RANDOlist[55]`, `RANDOlist[55][*]`

```python
if "a" in this._TRIGGEREDtext:
    for index in range(6):
        this._DN1 = 39 + index
        if this._DN1 in (39, 40, 43, 999, 999, 999):
            if this._UIinventory12On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory12[floor(this._DN1)])
                this._UIinventory12On[floor(this._DN1)] = 0
        else:
            for index2 in range(len(this._UIinventory12[floor(this._DN1)])):
                if this._UIinventory12On[floor(this._DN1)][index2] == 1:
                    removeImage(this._UIinventory12[floor(this._DN1)][index2])
                    this._UIinventory12On[floor(this._DN1)][index2] = 0
if "b" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory12[40], this.actor, 22, 70, 1)
    this._UIinventory12On[40] = 1
    attachImageToActor(this._UIinventory12[43], this.actor, 0, 0, 1)
    this._UIinventory12On[43] = 1
    for t in range(12):
        clearFiltersForImage(this._UIinventory12[41][t])
        attachImageToActor(this._UIinventory12[41][t], this.actor, 69
          + 137 * (t - 6 * floor(t / 6)), 132
          + 126 * floor(t / 6), 1)
        this._UIinventory12On[41][t] = 1
        if save.Lv0[11] < 5 * t + 5 * max(0, t - 6):
            setFilterForImage(
                this._UIinventory12[41][t],
                createBrightnessFilter(-100)
            )
            attachImageToActor(this._UIinventory12[42][t], this.actor, 114
              + 137 * (t - 6 * floor(t / 6)), 95
              + 137 * floor(t / 6), 1)
            this._UIinventory12On[42][t] = 1
    for t in range(4):
        clearFiltersForImage(this._UIinventory12[14][t])
        if t != 2:
            setFilterForImage(
                this._UIinventory12[14][t],
                createBrightnessFilter(-20)
            )
        attachImageToActor(this._UIinventory12[14][t], this.actor, 28 + 88 * t, 18, 1)
        this._UIinventory12On[14][t] = 1
    if this._GenINFO[56] == -1:
        setXForImage(this._UIinventory12[43], 0)
        setYForImage(this._UIinventory12[43], 0)
        this._UIinventory12[43].set_alpha(0)
    else:
        setXForImage(this._UIinventory12[43], 82
          + 137 * (this._GenINFO[56] - 6 * floor(this._GenINFO[56] / 6)))
        setYForImage(this._UIinventory12[43], 119 + 126 * floor(this._GenINFO[56] / 6))
        this._UIinventory12[43].set_alpha(1)
    this._DL1 = CustomLists.PetUpgradeINFO[round(this._GenINFO[56] + 1)]
    for t in range(2):
        this._UIinventory12[44][t] = if t == 0
            then addImgInst(this._DL1[2] + ".png") else if "Blank" == this._DL1[3]
            then addImgInst("Blank.png")
            else addImgInst("CookingMB" + this._DL1[3] + ".png")
        attachImageToActor(this._UIinventory12[44][t], this.actor, 621
          + 87 * t, 379 + -18 * t, 1)
        this._UIinventory12On[44][t] = 1
    if "Blank" != this._DL1[3]:
        attachImageToActor(this._UIinventory12[44][2], this.actor, 727, 417, 1)
        this._UIinventory12On[44][2] = 1
if "c" in this._TRIGGEREDtext:
    if this._UIinventory12On[44][0] == 1:
        removeImage(this._UIinventory12[44][0])
        this._UIinventory12On[44][0] = 0
    if this._UIinventory12On[44][1] == 1:
        removeImage(this._UIinventory12[44][1])
        this._UIinventory12On[44][1] = 0
    if this._UIinventory12On[44][2] == 1:
        removeImage(this._UIinventory12[44][2])
        this._UIinventory12On[44][2] = 0
    this._DL1 = CustomLists.PetUpgradeINFO[round(this._GenINFO[56] + 1)]
    for index3 in range(2):
        this._UIinventory12[44][index3] = if index3 == 0
            then addImgInst(this._DL1[2] + ".png") else if "Blank" == this._DL1[3]
            then addImgInst("Blank.png")
            else addImgInst("CookingMB" + this._DL1[3] + ".png")
        attachImageToActor(this._UIinventory12[44][index3], this.actor, 621
          + 85 * index3, 379 + -18 * index3, 1)
        this._UIinventory12On[44][index3] = 1
    if "Blank" != this._DL1[3]:
        attachImageToActor(this._UIinventory12[44][2], this.actor, 726, 417, 1)
        this._UIinventory12On[44][2] = 1
if "d" in this._TRIGGEREDtext:
    for index4 in range(15):
        this._DN1 = 45 + index4
        if this._DN1 in (45, 51, 55, 56, 58, 999):
            if this._UIinventory12On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory12[floor(this._DN1)])
                this._UIinventory12On[floor(this._DN1)] = 0
        else:
            for index5 in range(len(this._UIinventory12[floor(this._DN1)])):
                if this._UIinventory12On[floor(this._DN1)][index5] == 1:
                    removeImage(this._UIinventory12[floor(this._DN1)][index5])
                    this._UIinventory12On[floor(this._DN1)][index5] = 0
if "e" in this._TRIGGEREDtext:
    this._DN1 = 49
    for t in range(len(this._UIinventory12[floor(this._DN1)])):
        if this._UIinventory12On[floor(this._DN1)][t] == 1:
            removeImage(this._UIinventory12[floor(this._DN1)][t])
            this._UIinventory12On[floor(this._DN1)][t] = 0
    if "e0" == this._TRIGGEREDtext:
        for index6 in range(5):
            this._DN1 = 46 + index6
            if this._DN1 != 49:
                for index7 in range(len(this._UIinventory12[floor(this._DN1)])):
                    if this._UIinventory12On[floor(this._DN1)][index7] == 1:
                        removeImage(this._UIinventory12[floor(this._DN1)][index7])
                        this._UIinventory12On[floor(this._DN1)][index7] = 0
    elif "e1" == this._TRIGGEREDtext:
        for index8 in range(5):
            this._DN1 = 51 + index8
            if this._DN1 in (45, 51, 55, 56, 58, 999):
                if this._UIinventory12On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory12[floor(this._DN1)])
                    this._UIinventory12On[floor(this._DN1)] = 0
            else:
                for index9 in range(len(this._UIinventory12[floor(this._DN1)])):
                    if this._UIinventory12On[floor(this._DN1)][index9] == 1:
                        removeImage(this._UIinventory12[floor(this._DN1)][index9])
                        this._UIinventory12On[floor(this._DN1)][index9] = 0
    else:
        for index10 in range(4):
            this._DN1 = 56 + index10
            if this._DN1 in (45, 51, 55, 56, 58, 999):
                if this._UIinventory12On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory12[floor(this._DN1)])
                    this._UIinventory12On[floor(this._DN1)] = 0
            else:
                for index11 in range(len(this._UIinventory12[floor(this._DN1)])):
                    if this._UIinventory12On[floor(this._DN1)][index11] == 1:
                        removeImage(this._UIinventory12[floor(this._DN1)][index11])
                        this._UIinventory12On[floor(this._DN1)][index11] = 0
if "f" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory12[49][0], this.actor, 367, 18, 1)
    this._UIinventory12On[49][0] = 1
    this._UIinventory12[49][1] = addImgInst("PetDBtab"
      + round(this._GenINFO[54] + 1)
      + ".png")
    attachImageToActor(this._UIinventory12[49][1], this.actor, floor(397
      + 123 * this._GenINFO[54]), 18, 1)
    this._UIinventory12On[49][1] = 1
    if "f0" == this._TRIGGEREDtext:
        this._GenINFO[63] = 0
        for t in range(60):
            attachImageToActor(this._UIinventory12[46][t], this.actor, 98
              + 70 * (t - 12 * floor(t / 12)), 95
              + 75 * floor(t / 12), 1)
            this._UIinventory12On[46][t] = 1
        for t in range(60):
            if "none" == save.PetsStored[floor(t + 60 * this._GenINFO[58])][0]:
                this._UIinventory12[47][t] = addImgInst("PetBackcard4.png")
                this._UIinventory12[48][t] = addImgInst("Blank.png")
            else:
                this._UIinventory12[47][t] = addImgInst("PetBackcard"
                  + CustomLists.PetGenes[floor(save.PetsStored[floor(t
                  + 60 * this._GenINFO[58])][1])][1]
                  + ".png")
                i = this._UIinventory12[48]
                n = this._MobImgMap
                i[t] = imginstACTOR(n[str(save.PetsStored[floor(t
                  + 60 * this._GenINFO[58])][0])].clone())
                AdjustImgInst("height", this._UIinventory12[48][t], round(100
                  / Engine.SCALE))
                AdjustImgInst("width", this._UIinventory12[48][t], round(100
                  / Engine.SCALE))
                if save.PetsStored[floor(t + 60 * this._GenINFO[58])][1] == 5:
                    setFilterForImage(
                        this._UIinventory12[48][t],
                        createHueFilter(save.PetsStored[floor(t
                          + 60 * this._GenINFO[58])][3])
                    )
            if t + 60 * this._GenINFO[58] >= 3 * this._GenINFO[18]:
                this._UIinventory12[47][t] = addImgInst("Blank.png")
                this._UIinventory12[48][t] = addImgInst("Blank.png")
            attachImageToActor(this._UIinventory12[47][t], this.actor, 99
              + 70 * (t - 12 * floor(t / 12)), 96
              + 75 * floor(t / 12), 1)
            this._UIinventory12On[47][t] = 1
        for t in range(60):
            attachImageToActor(
                this._UIinventory12[48][t], this.actor,
                floor(
                    PetStuff("Xoffset_PetDisplay", str(save.PetsStored[floor(t
                      + 60 * this._GenINFO[58])][0]), 0, 0)
                      + 99 + 70 * (t - 12 * floor(t
                      / 12))
                ),
                floor(
                    PetStuff("Yoffset_PetDisplay", str(save.PetsStored[floor(t
                      + 60 * this._GenINFO[58])][0]), 0, 0)
                      + 96 + 75 * floor(t / 12)
                ), 1
            )
            this._UIinventory12On[48][t] = 1
        attachImageToActor(this._UIinventory12[50][0], this.actor, 17, 66, 1)
        this._UIinventory12On[50][0] = 1
        for t in range(3):
            if this._GenINFO[58] == t:
                attachImageToActor(this._UIinventory12[50][t
                  + 1], this.actor, 20, 95 + 42
                  * t, 1)
                this._UIinventory12On[50][t + 1] = 1
                break
        if this._UIinventory12On[13][0] == 1:
            bringImageToFront(this._UIinventory12[13][0])
        if this._UIinventory12On[13][1] == 1:
            bringImageToFront(this._UIinventory12[13][1])
        if this._GenINFO[62] == 1:
            attachImageToActor(this._UIinventory12[50][4], this.actor, 20, 426, 1)
            this._UIinventory12On[50][4] = 1
    elif "f1" == this._TRIGGEREDtext:
        this._GenINFO[79] = []
        this._GenINFO[80] = []
        this._GenINFO[81] = []
        for t in range(8):
            this._DN1 = t
            for index12 in range(floor(save.Breeding[1][floor(this._DN1)])):
                if CustomLists.PetStats[floor(this._DN1)][index12][1] not in this._GenINFO[79]:
                    this._GenINFO[79].push(CustomLists.PetStats[floor(this._DN1)][index12][1])
        if save.Breeding[2][3] > 0:
            this._GenINFO[79].push(4)
        if save.Breeding[2][8] > 0:
            this._GenINFO[79].push(5)
        for t in range(len(CustomLists.RANDOlist[55])):
            this._DN1 = CustomLists.RANDOlist[55][t]
            if not (this._DN1 in this._GenINFO[80] or this._DN1 in this._GenINFO[81]):
                if CustomLists.PetGenes[floor(this._DN1)][1] == 0:
                    this._GenINFO[80].push(this._DN1)
                elif CustomLists.PetGenes[floor(this._DN1)][1] == 1:
                    this._GenINFO[81].push(this._DN1)
        this._GenINFO[81].push(4)
        this._GenINFO[81].push(5)
        attachImageToActor(this._UIinventory12[51], this.actor, 42, 84, 1)
        this._UIinventory12On[51] = 1
        attachImageToActor(this._UIinventory12[55], this.actor, 42, 84, 1)
        this._UIinventory12On[55] = 1
        this._UIinventory12[55].set_alpha(0)
        for t in range(len(this._GenINFO[80])):
            if this._GenINFO[80][t] in this._GenINFO[79]:
                this._UIinventory12[52][t] = addImgInst("GeneReady"
                  + this._GenINFO[80][t] + ".png")
            else:
                this._UIinventory12[52][t] = addImgInst("GeneReadyQMARK.png")
            attachImageToActor(this._UIinventory12[52][t], this.actor, 55
              + 54 * (t - 8 * floor(t / 8)), 52
              * floor(t / 8) + 29 * floor((t + 24) / 48)
              + 116, 1)
            this._UIinventory12On[52][t] = 1
        for t in range(len(this._GenINFO[81])):
            if this._GenINFO[81][t] in this._GenINFO[79]:
                this._UIinventory12[52][t
                  + 24] = addImgInst("GeneReady" + this._GenINFO[81][t] + ".png")
            else:
                this._UIinventory12[52][t + 24] = addImgInst("GeneReadyQMARK.png")
            attachImageToActor(this._UIinventory12[52][t
              + 24], this.actor, 55 + 54
              * (t + 24 - 8 * floor((t + 24) / 8)), 52
              * floor((t + 24) / 8) + 29
              + 116, 1)
            this._UIinventory12On[52][t + 24] = 1
        attachImageToActor(this._UIinventory12[53][0], this.actor, 572, 101, 1)
        this._UIinventory12On[53][0] = 1
        this._UIinventory12[53][0].set_alpha(0)
        attachImageToActor(this._UIinventory12[53][1], this.actor, 850, 101, 1)
        this._UIinventory12On[53][1] = 1
        this._UIinventory12[53][1].set_alpha(0)
    else:
        this._GenINFO[130].recalco = 1
        this._GenINFO[77] = 0
        for t in range(len(this._GenINFO[76])):
            this._DT = str(this._GenINFO[76][t])
            for index13 in range(9):
                if this._DT in this._GenINFO[65][index13]:
                    this._DN2 = this._GenINFO[65][index13].indexOf(this._DT)
                    this._DN3 = index13
                    break
            this._DN4 = save.Breeding[floor(22 + this._DN3)][floor(this._DN2)]
            if this._DN4 > 0:
                this._GenINFO[77] += 1
        attachImageToActor(this._UIinventory12[56], this.actor, 31, 80, 1)
        this._UIinventory12On[56] = 1
        e = 0
        while e < 15:
            t = e
            e += 1
            if t + 3 * this._GenINFO[72] < len(this._GenINFO[76]):
                this._DT = str(this._GenINFO[76][floor(t + 3 * this._GenINFO[72])])
                for index14 in range(9):
                    if this._DT in this._GenINFO[65][index14]:
                        this._DN2 = this._GenINFO[65][index14].indexOf(this._DT)
                        this._DN3 = index14
                        break
                this._DN4 = save.Breeding[floor(22 + this._DN3)][floor(this._DN2)]
                if this._DN4 > 0:
                    this._UIinventory12[57][t] = addImgInst("PetShinyDB1.png")
                    attachImageToActor(this._UIinventory12[57][t], this.actor, 40
                      + 293 * (t - 3 * floor(t / 3)), 122
                      + 66 * floor(t / 3), 1)
                    this._UIinventory12On[57][t] = 1
                    this._UIinventory12[59][t] = imginstACTOR(this._MobImgMap[this._DT].clone())
                    AdjustImgInst("height", this._UIinventory12[59][t], round(100
                      / Engine.SCALE))
                    AdjustImgInst("width", this._UIinventory12[59][t], round(100
                      / Engine.SCALE))
                    attachImageToActor(
                        this._UIinventory12[59][t], this.actor,
                        floor(34 + PetStuff("Xoffset_PetDisplay", this._DT, 0, 0)
                          + 293 * (t - 3 * floor(t / 3))),
                        floor(121 + PetStuff("Yoffset_PetDisplay", this._DT, 0, 0)
                          + 66 * floor(t / 3)), 1
                    )
                    this._UIinventory12On[59][t] = 1
                else:
                    this._UIinventory12[57][t] = addImgInst("PetShinyDB0.png")
                    attachImageToActor(this._UIinventory12[57][t], this.actor, 40
                      + 293 * (t - 3 * floor(t / 3)), 122
                      + 66 * floor(t / 3), 1)
                    this._UIinventory12On[57][t] = 1
        attachImageToActor(this._UIinventory12[58], this.actor, 913, floor(this._GenINFO[74]), 1)
        this._UIinventory12On[58] = 1
if "z" in this._TRIGGEREDtext:
    this._DN5 = 0
    for index15 in range(len(save.Territory)):
        this._DN2 = index15
        this._DN1 = this._DN2
        if this._DN1 >= 0 and save.Territory[floor(this._DN1)][1] > 0:
            if "zQQQ" != this._TRIGGEREDtext:
                save.OptionsListAccount[100] += 1
                Reg_ach_add_status(230, 1)
            for n in range(3):
                if str(save.Territory[floor(this._DN1)][3 + 2 * n]).startswith("CookingSpice"):
                    this._DN6 = StringTools.replace(str(save.Territory[floor(this._DN1)][3
                      + 2 * n]), "CookingSpice", "")
                    save.Meals[3][floor(this._DN6)] += save.Territory[floor(this._DN1)][4
                      + 2 * n]
                        * (1 + 0.5 * GamingStatType("SuperBitType", 14, 0))
                        * (1 + GamingStatType("SuperBitType", 17, 0))
                    if save.QuestComplete.Gobo3 == 0:
                        save.QuestStatus.Gobo3[1] += 1
            if PetStuff("DontResetTrekProgChance", "0", this._DN1, 0) != 1:
                for index16 in range(3):
                    save.Territory[floor(this._DN1)][3 + 2 * index16] = "Blank"
                    save.Territory[floor(this._DN1)][4 + 2 * index16] = 0
                    save.Territory[floor(this._DN1)][0] = 0
                    save.Territory[floor(this._DN1)][1] = 0
            else:
                runLater(1000 * (0.1 + 0.25 * this._DN5), this.actor):
                    save.PopupType = 155
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40), 450 + randomInt(-100, 100), 80
                          + randomInt(0, 10), 0
                    )
                this._DN5 += 1
            for n in range(3):
                if this._GenINFO[0] + n - 2 >= 0
                    and save.Territory[floor(this._GenINFO[0] + n - 2)][4] == 0:
                    this._DN2 = n
                    if this._GenINFO[0] == 0:
                        this._DN2 = 0
                    elif this._GenINFO[0] == 1:
                        this._DN2 -= 1
                    for index17 in range(6):
                        if this._UIinventory12On[floor(9 + this._DN2)][index17] == 1:
                            removeImage(this._UIinventory12[floor(9
                              + this._DN2)][index17])
                            this._UIinventory12On[floor(9 + this._DN2)][index17] = 0
```

**Uses:** `AdjustImgInst`, `GamingStatType`, `PetStuff`, `Reg_ach_add_status`, `addImgInst`, `clone`, `imginstACTOR`, `indexOf`, `push`, `set_alpha`  
**Reads:** `Breeding`, `CustomLists`, `DummyNumber`, `Lv0`, `Meals`, `OptionsListAccount`, `PetsStored`, `PopupType`, `QuestComplete`, `QuestStatus`, `Territory`  

### _event_

**Inputs:** `graphics`, `t`, `i`

**Tables:** `PetGenes[*]`, `PetGenes[*][*]`, `PetGenes[*][0]`, `PetGenes[*][3]`, `PetGenes[*][4]`, `PetGenes[*][5]`, `PetGenes[*][6]`, `PetStats`, `PetStats[*]`, `PetStats[*][*][0]`, `PetStats[*][*][1]`, `PetStats[*][*][5]`, `PetUpgradeINFO[*]`, `PetUpgradeINFO[*][0]`, `PetUpgradeINFO[*][10]`, `PetUpgradeINFO[*][3]`, `RANDOlist[90][*]`, `RANDOlist[91][*]`, `RANDOlist[92][*]`

```python
Breeding_entry = save.Breeding[1][floor(this._GenINFO[44])]
if this.wrapper.enabled:
    if save.MenuType2 == 38
        and this._GenINFO[8] == 0
        and this._UIinventory12On[28] == 1:
        if save.OptionsListAccount[87] < Breeding("TotalTimeForEgg", "0", 0, 0):
            graphics.setFont(getFont(109))
            graphics.drawString("Next_In", 796, 26)
            if Breeding("TotalTimeForEgg", "0", 0, 0) - save.OptionsListAccount[87] > 3600:
                this._DT = ceil(
                    (
                        Breeding("TotalTimeForEgg", "0", 0, 0)
                        - save.OptionsListAccount[87]
                    ) / 3600 * 10
                ) / 10 + "@Hr"
            elif Breeding("TotalTimeForEgg", "0", 0, 0) - save.OptionsListAccount[87] > 60:
                this._DT = ceil(
                    (
                        Breeding("TotalTimeForEgg", "0", 0, 0)
                        - save.OptionsListAccount[87]
                    ) / 60
                ) + "@Min"
            else:
                this._DT = ceil(
                    Breeding("TotalTimeForEgg", "0", 0, 0)
                    - save.OptionsListAccount[87]
                ) + "@Sec"
            graphics.drawString(
                this._DT,
                round(820 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 40
            )
        else:
            graphics.setFont(getFont(259))
            this._DT = str(floor(save.OptionsListAccount[87]
              / Breeding("TotalTimeForEgg", "0", 0, 0)))
            graphics.drawString(
                this._DT,
                round(820 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 31
            )
        graphics.setFont(getFont(560))
        n = floor(Breeding("TotalEggCapacity", "0", 0, 0))
        for i in range(n):
            if save.Breeding[0][i] == 11:
                graphics.drawString(
                    "|",
                    round(461 + i * (297 / max(11, Breeding("TotalEggCapacity", "0", 0, 0)
                      - 1))), 19
                )
            elif save.Breeding[0][i] == 10:
                graphics.drawString(
                    "`",
                    round(461 + i * (297 / max(11, Breeding("TotalEggCapacity", "0", 0, 0)
                      - 1))), 19
                )
            else:
                graphics.drawString(
                    str(save.Breeding[0][i]),
                    round(461 + i * (297 / max(11, Breeding("TotalEggCapacity", "0", 0, 0)
                      - 1))), 19
                )
        if this._GenINFO[123] == 1:
            graphics.setFont(getFont(544))
            graphics.drawString("!", 896, 73)
            if this._GenINFO[44] == -1:
                for index in range(3):
                    this._DN1 = index
                    if this._GenINFO[42] + this._DN1 != this._GenINFO[71]:
                        for index2 in range(len(CustomLists.PetStats[floor(this._DN1 + this._GenINFO[42])])):
                            if index2 < save.Breeding[1][floor(this._DN1 + this._GenINFO[42])]:
                                graphics.setFont(getFont(551))
                                this._DT = str(CustomLists.PetGenes[floor(CustomLists.PetStats[floor(this._DN1
                                  + this._GenINFO[42])][index2][1])][4])
                                graphics.drawString(
                                    this._DT,
                                    round(40 * index2 - graphics.font.getTextWidth(this._DT)
                                      / Engine.SCALE / 2
                                      + 90), round(99 + 129
                                      * this._DN1 + (-50
                                      * min(0, pow(-1, 1 + index2))
                                      + 16 * min(0, pow(-1, 1 + floor(index2 / 2)))))
                                )
        if this._GenINFO[50] == 1:
            if this._UIinventory12[31][0].get_x() / Engine.SCALE > round(this._GenINFO[48][0] + 468 + 94):
                setXForImage(this._UIinventory12[31][0], round(this._GenINFO[48][0]
                  + 468 + 96))
                setXForImage(
                    this._UIinventory12[32][0],
                    round(this._GenINFO[48][0]
                      + PetStuff("Xoffset_PetDisplay", str(this._GenINFO[51][0]), 0, 0)
                      + 468 + 96)
                )
            this._DN1 = this._UIinventory12[31][0].get_x() / Engine.SCALE + 2
            this._DN2 = this._UIinventory12[31][0].get_y() / Engine.SCALE + 37
            graphics.setFont(getFont(551))
            if this._DN1 > this._GenINFO[48][0] + 503:
                graphics.drawString(
                    str(CustomLists.PetGenes[floor(this._GenINFO[51][1])][3]), this._DN1, round(this._DN2)
                )
            graphics.setFont(getFont(80))
            this._DT2 = str(NotateNumber(this._GenINFO[51][2], "Bigish"))
            if this._DN1 - graphics.font.getTextWidth(this._DT2) / Engine.SCALE + 64 > this._GenINFO[48][0] + 503:
                graphics.drawString(
                    this._DT2, this._DN1
                    - graphics.font.getTextWidth(this._DT2)
                      / Engine.SCALE + 64, round(this._DN2 + 17)
                )
            graphics.setFont(getFont(560))
            graphics.drawString("g", this._GenINFO[48][0]
              + 501, round(this._GenINFO[48][1] + 146))
            graphics.alpha = round(100
              * max(0, min(1, (this._DN1 - (this._GenINFO[48][0] + 468)) / 90)))
              / 100
            graphics.drawString("h", this._DN1 + 71, round(this._DN2 + -37))
            graphics.alpha = 1
        if this._GenINFO[44] != -1:
            graphics.setFont(getFont(336))
            if Language() >= 2:
                graphics.setFont(LANGUAGEfont())
            s = save.MonsterDefinitionsGET
            n = str(CustomLists.PetStats[floor(this._GenINFO[44])][floor(this._GenINFO[46])][0])
            graphics.drawString(str(s[n].Name), this._GenINFO[48][0]
              + 144, this._GenINFO[48][1]
              + 29)
            graphics.setFont(getFont(551))
            this._DT = if this._GenINFO[49] == 1 then "F"
                else str(CustomLists.PetGenes[floor(CustomLists.PetStats[floor(this._GenINFO[44])][floor(this._GenINFO[46])][1])][4])
            graphics.drawString(this._DT, this._GenINFO[48][0]
              + 141, this._GenINFO[48][1]
              + 52)
            graphics.setFont(getFont(560))
            if this._GenINFO[49] == 1:
                graphics.alpha = 0.5
            elif this._GenINFO[46] + 2 > Breeding_entry:
                graphics.drawString("c", this._GenINFO[48][0]
                  + 21, this._GenINFO[48][1]
                  + 152)
            else:
                graphics.drawString("k", this._GenINFO[48][0]
                  + 21, this._GenINFO[48][1]
                  + 152)
            if this._GenINFO[46] + 2 > Breeding_entry:
                graphics.drawString("a", this._GenINFO[48][0]
                  + 21, this._GenINFO[48][1]
                  + 152)
            else:
                graphics.drawString("j", this._GenINFO[48][0]
                  + 21, this._GenINFO[48][1]
                  + 152)
                graphics.drawString("Y", this._GenINFO[48][0]
                  + 154, this._GenINFO[48][1]
                  + 97)
            graphics.alpha = 1
            if this._GenINFO[49] == 0:
                graphics.alpha = 0.5
            else:
                graphics.drawString("d", this._GenINFO[48][0]
                  + 80, this._GenINFO[48][1]
                  + 152)
                graphics.drawString("*", this._GenINFO[48][0]
                  + 152, this._GenINFO[48][1]
                  + 97)
            graphics.drawString("b", this._GenINFO[48][0]
              + 80, this._GenINFO[48][1]
              + 152)
            graphics.alpha = 1
            if not ((this._GenINFO[46] == len(CustomLists.PetStats[floor(this._GenINFO[44])]) - 1 or Breeding_entry >= this._GenINFO[46] + 2)
                and save.Breeding[2][8] != 0):
                graphics.drawString("e", this._GenINFO[48][0]
                  + 80, this._GenINFO[48][1]
                  + 152)
            this._DN1 = save.Breeding[3][floor(this._GenINFO[44])]
            this._DN2 = Breeding("GeneticCost", "0", this._GenINFO[44], this._GenINFO[46])
            graphics.setFont(getFont(560))
            if this._DN1 < this._DN2:
                graphics.drawString("f", this._GenINFO[48][0]
                  + 456, this._GenINFO[48][1]
                  + 83)
            this._DT = NotateNumber(this._DN1, "Bigish")
              + "]" + NotateNumber(this._DN2, "Bigish")
            graphics.setFont(getFont(33))
            graphics.drawString(
                this._DT,
                round(this._GenINFO[48][0]
                  + 480 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), this._GenINFO[48][1]
                  + 36
            )
            graphics.setFont(getFont(309))
            this._DT = str(save.Breeding[floor(this._GenINFO[44]
              + 4)][floor(this._GenINFO[46])])
            graphics.drawString(
                this._DT,
                round(this._GenINFO[48][0]
                  + 418 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), this._GenINFO[48][1]
                  + 68
            )
            graphics.drawString(":", this._GenINFO[48][0]
              + 410, this._GenINFO[48][1]
              + 54)
            graphics.setFont(getFont(560))
            this._DN2 = save.Breeding[floor(4
              + this._GenINFO[44])][floor(this._GenINFO[46])]
            if this._UIinventory12On[33][0] == 1:
                this._DN1 = 1000 * floor(this._DN2 / 10)
                AdjustImgInst("width", this._UIinventory12[33][0], this._DN1)
            if this._UIinventory12On[33][1] == 1:
                this._DN1 = 900 * (this._DN2 - 10 * floor(this._DN2 / 10))
                AdjustImgInst("width", this._UIinventory12[33][1], this._DN1)
            graphics.setFont(getFont(472))
            graphics.alpha = 0.7
            if this._GenINFO[49] == 0:
                if Breeding("BaseBreedChance", "0", this._GenINFO[44], this._GenINFO[46]) > 0.1:
                    graphics.drawString(
                        NotateNumber(min(100, 100
                          * Breeding("BaseBreedChance", "0", this._GenINFO[44], this._GenINFO[46])), "Micro")
                          + "%", this._GenINFO[48][0]
                          + 286, this._GenINFO[48][1]
                          + 100
                    )
                elif 1 / Breeding("BaseBreedChance", "0", this._GenINFO[44], this._GenINFO[46]) < 1000000:
                    graphics.drawString(
                        "1_in_"
                        + CommaNotation(ceil(1
                          / Breeding("BaseBreedChance", "0", this._GenINFO[44], this._GenINFO[46]))), this._GenINFO[48][0]
                          + 286, this._GenINFO[48][1]
                          + 100
                    )
                else:
                    graphics.drawString(
                        "1_in_"
                        + CommaNotation(ceil(1
                          / Breeding("BaseBreedChance", "0", this._GenINFO[44], this._GenINFO[46])
                          / 1000000)) + "_Million", this._GenINFO[48][0]
                          + 286, this._GenINFO[48][1]
                          + 100
                    )
            else:
                graphics.drawString(
                    "1_in_"
                    + CommaNotation(ceil(1 / Breeding("BaseBreedChance", "0", this._GenINFO[44], this._GenINFO[46]))), this._GenINFO[48][0]
                      + 286, this._GenINFO[48][1]
                      + 100
                )
            graphics.alpha = 1
            if this._GenINFO[49] == 0
                and Breeding("TotalBreedChance", "0", this._GenINFO[44], this._GenINFO[46]) > 0.1:
                graphics.drawString(
                    "Chance:@"
                    + NotateNumber(min(100, 100
                      * Breeding("TotalBreedChance", "0", this._GenINFO[44], this._GenINFO[46])), "Micro")
                      + "%", this._GenINFO[48][0]
                      + 198, this._GenINFO[48][1]
                      + 187
                )
            else:
                graphics.drawString(
                    ":@1_in_"
                    + CommaNotation(max(1, ceil(1
                      / Breeding("TotalBreedChance", "0", this._GenINFO[44], this._GenINFO[46])))), this._GenINFO[48][0]
                      + 193, this._GenINFO[48][1]
                      + 187
                )
            graphics.setFont(getFont(109))
            this._DT = StringTools.replace(
                str(NotateNumber(Breeding("1stMulti", "0", this._GenINFO[44], this._GenINFO[46]), "MultiplierInfo")), "#", ""
            ) + "x"
            graphics.drawString(
                this._DT,
                round(this._GenINFO[48][0]
                  + (317 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE)), this._GenINFO[48][1]
                  + 120
            )
            if save.Breeding[2][1] == 0:
                graphics.setFont(getFont(560))
                this._DT = "s"
                graphics.drawString(this._DT, this._GenINFO[48][0]
                  + 150, this._GenINFO[48][1]
                  + 116)
                this._DT = "t"
                graphics.drawString(this._DT, this._GenINFO[48][0]
                  + 404, this._GenINFO[48][1]
                  + 21)
            graphics.setFont(getFont(109))
            if this._GenINFO[53][0] == 1:
                graphics.alpha = 0.7
                graphics.drawString("$Breedable_Multi:", this._GenINFO[48][0]
                  + 150, this._GenINFO[48][1]
                  + 133)
                graphics.alpha = 1
                this._DT = StringTools.replace(
                    str(NotateNumber(Breeding("2ndMulti", "0", this._GenINFO[44], this._GenINFO[46]), "MultiplierInfo")), "#", ""
                ) + "x"
                graphics.drawString(
                    this._DT,
                    round(this._GenINFO[48][0]
                      + (317 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE)), this._GenINFO[48][1]
                      + 133
                )
                graphics.setFont(getFont(560))
                graphics.drawString("i", round(this._GenINFO[48][0]
                  + 321), this._GenINFO[48][1]
                  + 127)
                graphics.setFont(getFont(109))
            if this._GenINFO[53][1] == 1:
                graphics.alpha = 0.7
                graphics.drawString("$Rarity_Multi:", this._GenINFO[48][0]
                  + 150, this._GenINFO[48][1]
                  + 146)
                graphics.alpha = 1
                this._DT = StringTools.replace(
                    str(NotateNumber(Breeding("3rdMulti", "0", this._GenINFO[44], this._GenINFO[46]), "MultiplierInfo")), "#", ""
                ) + "x"
                graphics.drawString(
                    this._DT,
                    round(this._GenINFO[48][0]
                      + (317 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE)), this._GenINFO[48][1]
                      + 146
                )
                graphics.setFont(getFont(560))
                graphics.drawString("l", round(this._GenINFO[48][0]
                  + 321), this._GenINFO[48][1]
                  + 148)
                graphics.setFont(getFont(109))
            if this._GenINFO[53][2] == 1:
                graphics.alpha = 0.7
                graphics.drawString("$Pastpres_Multi:", this._GenINFO[48][0]
                  + 150, this._GenINFO[48][1]
                  + 159)
                graphics.alpha = 1
                this._DT = StringTools.replace(
                    str(NotateNumber(Breeding("4thMulti", "0", this._GenINFO[44], this._GenINFO[46]), "MultiplierInfo")), "#", ""
                ) + "x"
                graphics.drawString(
                    this._DT,
                    round(this._GenINFO[48][0]
                      + (317 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE)), this._GenINFO[48][1]
                      + 159
                )
                graphics.setFont(getFont(560))
                graphics.drawString("n", round(this._GenINFO[48][0]
                  + 321), this._GenINFO[48][1]
                  + 116)
                graphics.setFont(getFont(80))
                graphics.drawString(str(round(this._GenINFO[44])), round(this._GenINFO[48][0]
                  + 519), this._GenINFO[48][1]
                  + 116)
                this._DT = if this._GenINFO[44] == 0 then "0" else str(save.Breeding[1][floor(this._GenINFO[44]
                  - 1)])
                graphics.drawString(
                    this._DT,
                    round(this._GenINFO[48][0]
                      + (519 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2)), this._GenINFO[48][1]
                      + 149
                )
                graphics.setFont(getFont(109))
            if this._GenINFO[53][3] == 1:
                graphics.alpha = 0.7
                graphics.drawString("$Failure_Multi:", this._GenINFO[48][0]
                  + 150, this._GenINFO[48][1]
                  + 172)
                graphics.alpha = 1
                this._DT = StringTools.replace(
                    str(NotateNumber(Breeding("5thMulti", "0", this._GenINFO[44], this._GenINFO[46]), "MultiplierInfo")), "#", ""
                ) + "x"
                graphics.drawString(
                    this._DT,
                    round(this._GenINFO[48][0]
                      + (317 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE)), this._GenINFO[48][1]
                      + 172
                )
                graphics.setFont(getFont(560))
                graphics.drawString("m", round(this._GenINFO[48][0]
                  + 321), this._GenINFO[48][1]
                  + 136)
                graphics.setFont(getFont(33))
                this._DT = str(save.OptionsListAccount[86])
                graphics.drawString(
                    this._DT,
                    round(this._GenINFO[48][0]
                      + (448 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2)), this._GenINFO[48][1]
                      + 144
                )
            graphics.setFont(getFont(560))
            if save.Breeding[0][0] == 0:
                graphics.drawString("f", round(this._GenINFO[48][0]
                  + 433), this._GenINFO[48][1]
                  + 166)
            elif this._GenINFO[50] == 0:
                if save.Breeding[0][0] == 11:
                    graphics.drawString("|", this._GenINFO[48][0]
                      + 497, this._GenINFO[48][1]
                      + 161)
                elif save.Breeding[0][0] == 10:
                    graphics.drawString("`", this._GenINFO[48][0]
                      + 497, this._GenINFO[48][1]
                      + 161)
                else:
                    graphics.drawString(
                        str(save.Breeding[0][0]), this._GenINFO[48][0]
                          + 497, this._GenINFO[48][1]
                          + 161
                    )
            this._DNsafe = 0
            for i in range(floor(3 * this._GenINFO[18])):
                if "none" == save.PetsStored[i][0]:
                    this._DNsafe = 1
                    break
            if this._DNsafe == 0:
                if save.Breeding[0][0] != 0:
                    graphics.drawString("f", round(this._GenINFO[48][0]
                      + 433), this._GenINFO[48][1]
                      + 166)
                graphics.drawString("o", this._GenINFO[48][0]
                  + 419, this._GenINFO[48][1]
                  + 196)
    if save.MenuType2 == 38
        and this._GenINFO[8] == 2
        and this._UIinventory12On[39] == 1:
        this._DL3 = CustomLists.PetUpgradeINFO[round(this._GenINFO[56] + 1)]
        graphics.setFont(getFont(560))
        graphics.drawString("p", 379, 17)
        if this._UIinventory12On[43] == 1 and this._GenINFO[56] != -1:
            setYForImage(
                this._UIinventory12[41][floor(this._GenINFO[56])], 132
                  + 126 * floor(this._GenINFO[56] / 6)
                + 5 * (SinTime(1.3) - 1)
            )
            this._UIinventory12[43].set_alpha((75 + 25 * SinTime(1.15)) / 100)
        graphics.setFont(getFont(259))
        graphics.drawString(str(this._DL3[0]).toUpperCase(), 58, 373)
        this._DT = "#" + save.Breeding[2][floor(this._GenINFO[56] + 1)]
          + "/" + Breeding("PetUpgMaxLV", "0", this._GenINFO[56] + 1, 0)
        graphics.drawString(
            this._DT,
            round(849 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 373
        )
        graphics.setFont(getFont(316))
        this._DT = StringTools.replace(str(this._DL3[10]), "}", str(floor(100
          * Breeding("PetUpgBONUS", "0", this._GenINFO[56] + 1, 0))
          / 100))
        graphics.drawString(
            this._DT,
            round(585 - graphics.font.getTextWidth(this._DT) / Engine.SCALE), 421
        )
        this._DL1 = []
        this._Texto = getFont(316)
        this._DL1.push(520)
        this._DL1.push(1)
        this._DL1.push("")
        this._DL1.push(this._Texto)
        this._DL3 = linesofText(str(this._DL3[9]), this._DL1)
        for i in range(len(this._DL3)):
            graphics.drawString(str(this._DL3[i]), 62, 404 + 17 * i)
        this._DN7 = 1
        for i in range(2):
            graphics.setFont(getFont(473))
            if i == 0:
                this._DN1 = save.Breeding[3][8]
                this._DN2 = Breeding("PetUpgCostREAL", "0", this._GenINFO[56] + 1, 0)
                this._DT = NotateNumber(this._DN1, "Big")
                  + ("/" + NotateNumber(this._DN2, "Big"))
                if this._DN1 >= this._DN2:
                    graphics.setFont(getFont(472))
                else:
                    this._DN7 = 0
            elif "Blank" != CustomLists.PetUpgradeINFO[round(this._GenINFO[56] + 1)][3]:
                this._DN1 = save.Meals[2][floor(CustomLists.PetUpgradeINFO[round(this._GenINFO[56]
                  + 1)][3])]
                this._DN2 = Breeding("PetUpgCostREAL", "0", this._GenINFO[56] + 1, 1)
                this._DT = NotateNumber(this._DN1, "Big")
                  + ("/" + NotateNumber(this._DN2, "Big"))
                if this._DN1 >= this._DN2:
                    graphics.setFont(getFont(472))
                else:
                    this._DN7 = 0
            if not (i != 0
                and "Blank" == CustomLists.PetUpgradeINFO[round(this._GenINFO[56] + 1)][3]):
                graphics.drawString(
                    this._DT, 644
                    - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2 + 103
                      * i, 427
                )
        this._DT = if this._DN7 == 1 and this._GenINFO[63] == 0 then "r" else "q"
        graphics.setFont(getFont(560))
        graphics.drawString(this._DT, 797, 395)
    elif save.MenuType2 == 38
        and this._GenINFO[8] == 3
        and this._UIinventory12On[45] == 1:
        if this._GenINFO[54] == 0:
            if this._GenINFO[62] == 1:
                graphics.setFont(getFont(473))
                this._DT = "TRASH_MODE_ON_-_CLICK_PET_TO_REMOVE_PERMANENTLY"
                graphics.drawString(
                    this._DT,
                    round(517 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), 74
                )
            for index3 in range(60):
                this._DL1 = save.PetsStored[floor(index3 + 60 * this._GenINFO[58])]
                if "none" != this._DL1[0]:
                    graphics.setFont(getFont(551))
                    graphics.drawString(
                        str(CustomLists.PetGenes[floor(this._DL1[1])][3]), 100
                          + 70 * (index3 - 12 * floor(index3 / 12)), 132
                          + 75 * floor(index3 / 12)
                    )
                    graphics.setFont(getFont(80))
                    this._DT2 = str(NotateNumber(this._DL1[2], "Bigish"))
                    graphics.drawString(
                        this._DT2, 164 - graphics.font.getTextWidth(this._DT2)
                          / Engine.SCALE + 70 * (index3 - 12 * floor(index3 / 12)), 149
                          + 75 * floor(index3 / 12)
                    )
                if this._GenINFO[10] != -1
                    and index3 + 3 * this._GenINFO[2] in this._GenINFO[22]:
                    graphics.setFont(getFont(551))
                    graphics.drawString("[", 100
                      + 70 * (index3 - 12 * floor(index3 / 12)), 97
                      + 75 * floor(index3 / 12))
        elif this._GenINFO[54] == 1:
            if this._GenINFO[60] == -1:
                if this._UIinventory12[55].get_alpha() > 50:
                    this._UIinventory12[55].set_alpha(0)
                    this._UIinventory12[53][0].set_alpha(0)
                    this._UIinventory12[53][1].set_alpha(0)
            else:
                if this._UIinventory12[55].get_alpha() < 50:
                    this._UIinventory12[55].set_alpha(1)
                    this._UIinventory12[53][0].set_alpha(1)
                    this._UIinventory12[53][1].set_alpha(1)
                    setXForImage(this._UIinventory12[55], 54
                      + 54 * (this._GenINFO[60] - 8 * floor(this._GenINFO[60] / 8)))
                    setYForImage(this._UIinventory12[55], 52
                      * floor(this._GenINFO[60] / 8)
                      + 29 * floor((this._GenINFO[60] + 24) / 48)
                      + 115)
                graphics.setFont(getFont(336))
                this._DL2 = CustomLists.PetGenes[floor(this._GenINFO[round(80
                  + floor(this._GenINFO[60] / 24))][round(this._GenINFO[60]
                  - 24 * floor(this._GenINFO[60] / 24))])]
                this._DT2 = str(this._DL2[0]).toUpperCase()
                graphics.drawString(
                    this._DT2,
                    round(733 - graphics.font.getTextWidth(this._DT2)
                      / Engine.SCALE / 2), 114
                )
                graphics.setFont(getFont(109))
                this._DN5 = 174
                graphics.drawString('"', 579, this._DN5)
                this._DN5 += 19
                this._DL1 = []
                this._Texto = getFont(109)
                this._DL1.push(300)
                this._DL1.push(1)
                this._DL1.push("")
                this._DL1.push(this._Texto)
                this._DL3 = linesofText(str(this._DL2[5]), this._DL1)
                for i in range(len(this._DL3)):
                    graphics.drawString(str(this._DL3[i]), 583, this._DN5)
                    this._DN5 += 17
                this._DN5 += 7
                graphics.drawString("=", 579, this._DN5)
                this._DN5 += 20
                this._Texto = getFont(109)
                this._DL1.push(300)
                this._DL1.push(1)
                this._DL1.push("")
                this._DL1.push(this._Texto)
                this._DL3 = linesofText(str(this._DL2[6]), this._DL1)
                for i in range(len(this._DL3)):
                    graphics.drawString(str(this._DL3[i]), 583, this._DN5)
                    this._DN5 += 17
        elif this._GenINFO[54] == 2:
            graphics.setFont(getFont(472))
            this._DT2 = this._GenINFO[77] + ("/" + len(this._GenINFO[76]))
            graphics.drawString(
                this._DT2,
                round(116 - (graphics.font.getTextWidth(this._DT2) / Engine.SCALE + 19)
                  / 2), 101
            )
            graphics.setFont(getFont(560))
            graphics.drawString(
                "x",
                round(
                    116
                    - (
                        getFont(472).getTextWidth(this._DT2) / Engine.SCALE + 19
                    ) / 2
                    + getFont(472).getTextWidth(this._DT2) / Engine.SCALE
                ), 97
            )
            for index4 in range(15):
                this._DT = str(this._GenINFO[76][floor(index4 + 3 * this._GenINFO[72])])
                if index4 + 3 * this._GenINFO[72] < 68:
                    for r in range(9):
                        if this._DT in this._GenINFO[65][r]:
                            this._DN2 = this._GenINFO[65][r].indexOf(this._DT)
                            this._DN3 = r
                            break
                    this._DL1 = CustomLists.PetGenes[floor(this._DN3)][floor(this._DN2)]
                    this._DN4 = save.Breeding[floor(22 + this._DN3)][floor(this._DN2)]
                    if this._DN4 > 0:
                        this._DN6 = Breeding("SpecialPassives", "Lv", this._DN3, this._DN2)
                        this._DN7 = Breeding("SpecialPassives", "REQ", this._DN3, this._DN2)
                        this._DN1 = index4
                        graphics.setFont(getFont(472))
                        this._DT = "Lv." + this._DN6 + "temp"
                        s = 0
                        while s < floor(this._DN6 - 4 * floor(this._DN6 / 5)):
                            if s++ < floor(this._DN6 / 5):
                                this._DT += ">"
                            else:
                                this._DT += "<"
                        graphics.drawString(this._DT, 99
                          + 293 * (index4 - 3 * floor(index4 / 3)), 130
                          + 66 * floor(index4 / 3))
                        graphics.setFont(getFont(109))
                        this._DT2 = NotateNumber(this._DN4, "Smallish")
                          + ("/" + NotateNumber(this._DN7, "Smallish") + "@Days")
                        graphics.drawString(
                            this._DT2, 298 - graphics.font.getTextWidth(this._DT2)
                              / Engine.SCALE + 293 * (index4
                              - 3 * floor(index4 / 3)), 130
                              + 66 * floor(index4 / 3)
                        )
                        this._DN10 = CustomLists.RANDOlist[90][floor(CustomLists.PetStats[floor(this._DN3)][floor(this._DN2)][5])]
                        this._DL1 = []
                        this._Texto = getFont(316)
                        this._DL1.push(197)
                        this._DL1.push(1)
                        this._DL1.push("")
                        this._DL1.push(this._Texto)
                        this._DT2 = str(CustomLists.RANDOlist[91][floor(this._DN10)])
                        this._DT2 = StringTools.replace(this._DT2, "{", str(round(this._DN6
                          * CustomLists.RANDOlist[92][floor(this._DN10)])))
                        this._DL3 = linesofText(this._DT2, this._DL1)
                        n = len(this._DL3)
                        for r in range(n):
                            graphics.drawString(str(this._DL3[r]), 98
                              + 293 * (this._DN1 - 3 * floor(this._DN1 / 3)), 66
                              * floor(this._DN1 / 3)
                              + 15 * r + 152)
                        if this._GenINFO[130].recalco == 1:
                            this._GenINFO[130] = new StringMap()
                            r = 0
                            this._GenINFO[130].recalco = 0
                            while r < 27:
                                this._DN1 = r++
                                if "none" != save.Pets[floor(this._DN1)][0]
                                    and save.Pets[floor(this._DN1)][1] == 5:
                                    s = this._GenINFO[130]
                                    n = str(save.Pets[floor(this._DN1)][0])
                                    temp = this._GenINFO[130]
                                    s[n] = temp[str(save.Pets[floor(this._DN1)][0])] + 1
                        s = this._GenINFO[130]
                        this._DN1 = s[str(CustomLists.PetStats[floor(this._DN3)][floor(this._DN2)][0])]
                        if this._DN1 >= 1:
                            graphics.setFont(getFont(650))
                            this._DT = str(this._DN1)
                            graphics.drawString(
                                this._DT, 308 - graphics.font.getTextWidth(this._DT)
                                  / Engine.SCALE + 293
                                  * (index4 - 3 * floor(index4 / 3)), 164
                                  + 66 * floor(index4 / 3)
                            )
                            graphics.drawString(
                                "`", 306 - (graphics.font.getTextWidth(this._DT)
                                  / Engine.SCALE + graphics.font.getTextWidth("`")
                                  / Engine.SCALE) + 293
                                  * (index4 - 3 * floor(index4 / 3)), 164
                                  + 66 * floor(index4
                                  / 3)
                            )
```

**Uses:** `AdjustImgInst`, `Breeding`, `CommaNotation`, `LANGUAGEfont`, `Language`, `NotateNumber`, `PetStuff`, `SinTime`, `drawString`, `getTextWidth`, `get_alpha`, `get_x`, `get_y`, `indexOf`, `linesofText`, `push`, `setFont`, `set_alpha`, `toUpperCase`  
**Reads:** `Breeding`, `CustomLists`, `Meals`, `MenuType2`, `MonsterDefinitionsGET`, `OptionsListAccount`, `Pets`, `PetsStored`  

### _event_007sec

**Inputs:** `e`

**Tables:** `PetGenes[*][2]`

```python
if this.wrapper.enabled:
    this._GenINFO[35] += 0.07
    if (save.CurrentMap == 150 or save.MenuType2 == 38 and this._GenINFO[8] == 0 and this._UIinventory12On[28] == 1)
        and save.OptionsListAccount[87] > Breeding("TotalTimeForEgg", "0", 0, 0):
        this._DN1 = 0
        this._GenINFO[64] += 1
        if save.OptionsListAccount[87] > 100 * Breeding("TotalTimeForEgg", "0", 0, 0)
            or save.MenuType2 != 38:
            this._DN1 = 5
        elif save.OptionsListAccount[87] > 50 * Breeding("TotalTimeForEgg", "0", 0, 0):
            this._GenINFO[64] = 0
            this._DN1 = 2
        elif save.OptionsListAccount[87] > 10 * Breeding("TotalTimeForEgg", "0", 0, 0)
            and this._GenINFO[64] >= 1
            or this._GenINFO[64] >= 2:
            this._GenINFO[64] = 0
            this._DN1 = 1
        if this._DN1 > 0:
            e = 0
            while e < floor(this._DN1):
                e += 1
                if save.OptionsListAccount[87] > Breeding("TotalTimeForEgg", "0", 0, 0):
                    save.OptionsListAccount[87] -= Breeding("TotalTimeForEgg", "0", 0, 0)
                    this._DN1 = 0
                    for index in range(floor(Breeding("TotalEggCapacity", "0", 0, 0))):
                        if save.Breeding[0][index] == 0
                            and (index == 0 or save.Breeding[0][floor(max(0, index - 1))] != 0):
                            save.Breeding[0][index] += 1
                            this._TRIGGEREDtext = "h"
                            this._customEvent_PetBreed1()
                            break
                        if index == Breeding("TotalEggCapacity", "0", 0, 0) - 1
                            and this._GenINFO[53][1] == 1:
                            for index2 in range(floor(Breeding("TotalEggCapacity", "0", 0, 0))):
                                if save.Breeding[0][index2] > 0
                                    and randomFloat() < pow(0.29 + 0.005 * save.Breeding[2][5], 1 + save.Breeding[0][index2]) * Breeding("PetUpgBONUS", "0", 5, 0) * (1 + Thingies("LegendPTS_bonus", 32, 0) / 100):
                                    save.Breeding[0][index2] = min(save.Breeding[0][index2]
                                      + 1, 11)
                                    this._TRIGGEREDtext = "h"
                                    this._customEvent_PetBreed1()
                                    break
    if save.MenuType2 == 38
        and save.MenuType == 0
        and this._GenINFO[8] == 1
        and this._GenINFO[10] != -1
        and this._GenINFO[30] == 1
        and this._GenINFO[33] == 0:
        for index3 in range(6):
            if this._GenINFO[22][index3] != -1
                and this._GenINFO[125][index3] == 1
                and this._GenINFO[124] == 1
                and this._GenINFO[21][index3].ActorEvents_1._MonsterHPtot > 0
                and this._GenINFO[24][index3] >= CustomLists.PetGenes[floor(save.PetsStored[floor(this._GenINFO[22][index3])][1])][2]:
                if PetStuff("TotalFriendlyEffect", "n", 0, 0) > 0:
                    AddPetEffect("n", 999, -1)
                for index4 in range(len(this._GenINFO[26])):
                    if this._GenINFO[26][index4][2] == 25
                        and this._GenINFO[26][index4][11] == 0:
                        fadeImageTo(this._GenINFO[26][index4][0], 0, 1, Easing.linear)
                        this._GenINFO[26][index4][11] = 1
                this._TRIGGEREDtext = str(save.PetsStored[floor(this._GenINFO[22][index3])][1])
                this._DNgene = index3
                this._DLgene = save.PetsStored[floor(this._GenINFO[22][index3])]
                this._customEvent_PetGeneAbility()
                this._GenINFO[24][index3] = 0
                if index3 > 0
                    and this._GenINFO[22][index3 - 1] != -1
                    and save.PetsStored[floor(this._GenINFO[22][index3 - 1])][1] == 7:
                    this._GenINFO[24][index3] = 0.3
                        * CustomLists.PetGenes[floor(save.PetsStored[floor(this._GenINFO[22][index3])][1])][2]
                if this._UIinventory12On[20][index3] == 1:
                    removeImage(this._UIinventory12[20][index3])
                    this._UIinventory12On[20][index3] = 0
                this._UIinventory12[20][index3] = addImgInst("GeneOver"
                  + save.PetsStored[floor(this._GenINFO[22][index3])][1]
                  + ".png")
                attachImageToActor(this._UIinventory12[20][index3], this.actor, 45
                  + 67 * index3, 427, 1)
                this._UIinventory12On[20][index3] = 1
```

**Uses:** `AddPetEffect`, `Breeding`, `PetStuff`, `Thingies`, `_customEvent_PetBreed1`, `_customEvent_PetGeneAbility`, `addImgInst`  
**Reads:** `Breeding`, `CurrentMap`, `CustomLists`, `MenuType`, `MenuType2`, `OptionsListAccount`, `PetsStored`  

### _event_Drawing

**Inputs:** `graphics`, `t`, `i`

**Tables:** `LabMainBonusDESC[*]`, `PetGenes[*][2]`, `PetGenes[*][3]`, `RANDOlist[53][*]`, `TerritoryINF`, `TerritoryINF[*][*]`, `TerritoryInfo[*][*]`, `TerritoryInfo[*][4]`, `TerritoryInfo[14][*]`

```python
PetGenes_entry = str(CustomLists.PetGenes[floor(this._DL1[1])][3])
if this.wrapper.enabled and save.MenuType2 == 38:
    if this._GenINFO[8] == 1 and this._UIinventory12On[0] == 1:
        this._DN1 = 0
        for i in range(len(save.Territory)):
            if save.Territory[i][1] > 0:
                this._DN1 = 1
        this._DT = if this._DN1 == 1 then "]" else "="
        graphics.setFont(getFont(544))
        graphics.drawString(this._DT, 390, 20)
        graphics.setFont(getFont(560))
        if save.Lv0[11] > 7 and this._GenINFO[10] == -1:
            graphics.setFont(getFont(560))
            graphics.drawString("u", 507, 18)
            if save.OptionsListAccount[88] == 1:
                this._DT = "w"
                if save.OptionsListAccount[89] < 25:
                    this._GenINFO[132] -= 1
                    if this._GenINFO[132] < 0:
                        this._GenINFO[132] = 100
                        save.DummyPixelType = 0
                        save.DummyNumber = 270
                        save.DummyNumber2 = 0
                        save.DummyText = "Randomsize"
                        save.DummyText2 = "PetArSq"
                        save.DummyText3 = "VVslow"
                        createRecycledActor(
                            getActorType(119), 505
                            + getScreenX(), 16
                            + getScreenY(), 0
                        )
                        save.DummyText3 = "none"
                        PlaySound("aDing2")
            else:
                this._DT = "v"
            graphics.drawString(this._DT, 607, 23)
            if save.OptionsListAccount[88] != 1:
                graphics.setFont(getFont(109))
                this._DT = str(TimerDisplay(save.TimeAway.ShopRestock))
                graphics.drawString(
                    this._DT,
                    round(679 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), 39
                )
        else:
            graphics.setFont(getFont(560))
            graphics.drawString("u", 507, 18)
            if save.Lv0[11] <= 7:
                graphics.drawString("U", 607, 23)
        for i in range(len(this._GenINFO[38])):
            this._DN1 = 50
            graphics.setFont(getFont(558))
            graphics.drawString(str(this._GenINFO[38][i][0]), round(this._DN1
              + 40 * i), 105)
            graphics.setFont(getFont(80))
            graphics.drawString(str(this._GenINFO[38][i][2]), round(this._DN1
              + 23 + 40 * i), 112)
            this._DN1 += graphics.font.getTextWidth(str(this._GenINFO[38][i][2]))
              / Engine.SCALE + 5
        if this._GenINFO[10] != -1:
            if this._GenINFO[10] == 14.5:
                if round(this._UIinventory12[24][2].get_y() / Engine.SCALE + 9) > 67:
                    graphics.setFont(getFont(259))
                    this._DT = "ROUND_" + round(this._GenINFO[66] + 1)
                    graphics.drawString(
                        this._DT,
                        round(643 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2),
                        round(this._UIinventory12[24][2].get_y() / Engine.SCALE + 10)
                    )
                    if round(this._GenINFO[66] + 1) == 100
                        and 1000 - this._GenINFO[129] > save.OptionsListAccount[220]:
                        save.OptionsListAccount[220] = 1000 - this._GenINFO[129]
                if this._GenINFO[78] == 1:
                    graphics.setFont(getFont(560))
                    graphics.drawString("[", 26, 124)
                    graphics.drawString("]", 26, 182)
                    graphics.drawString("]", 26, 248)
                    graphics.drawString("]", 26, 314)
                    graphics.drawString("]", 26, 380)
                    graphics.drawString("\\", 26, 445)
                    graphics.setFont(getFont(251))
                    this._DT = "BEST_ROUND_DEFEATED;temp" + save.OptionsListAccount[89]
                    graphics.drawString(
                        this._DT,
                        round(426 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2), 161
                    )
                    for index in range(16):
                        this._DN2 = 47 + 157 * (index - 4 * floor(index / 4))
                        this._DN3 = 182 + 66 * floor(index / 4)
                        if save.OptionsListAccount[89] >= CustomLists.RANDOlist[53][index]:
                            graphics.setFont(getFont(560))
                            graphics.drawString("'", this._DN2, this._DN3)
                        graphics.setFont(getFont(324))
                        this._DT = "ROUND_" + CustomLists.RANDOlist[53][index]
                        graphics.drawString(
                            this._DT,
                            round(this._DN2 + 71 - graphics.font.getTextWidth(this._DT)
                              / Engine.SCALE / 2), this._DN3
                              + 7
                        )
                        graphics.setFont(getFont(251))
                        if index < 4
                            or save.OptionsListAccount[89] >= CustomLists.RANDOlist[53][floor(max(0, 4 * floor(index / 4) - 1))]:
                            this._DT = str(CustomLists.LabMainBonusDESC[index])
                        else:
                            this._DT = "????temp????"
                        this._DL1 = this._DT.split("|")
                        for temp in range(len(this._DL1)):
                            graphics.drawString(
                                str(this._DL1[temp]),
                                round(this._DN2 + 71
                                  - graphics.font.getTextWidth(str(this._DL1[temp]))
                                  / Engine.SCALE / 2), round(this._DN3
                                  + 38 + (14 * temp - 7 * floor(len(this._DL1) / 2)))
                            )
            if this._GenINFO[78] != 1 and save.OptionsListAccount[85] > 3:
                graphics.setFont(getFont(544))
                graphics.drawString('"', 466, 428)
                this._DT = if this._GenINFO[124] == 0 then "m" else "n"
                graphics.drawString(this._DT, 638 + 26 * this._GenINFO[124], 455)
                this._DT = if this._GenINFO[126] == 0 then "m" else "n"
                graphics.drawString(this._DT, 638 + 26 * this._GenINFO[126], 432)
                graphics.setFont(getFont(496))
                if this._GenINFO[124] == 1:
                    for index2 in range(6):
                        if this._GenINFO[22][index2] != -1:
                            this._DT = if this._GenINFO[125][index2] == 0 then ">" else ","
                            graphics.drawString(this._DT, 80 + 67 * index2, 423)
            graphics.setFont(getFont(80))
            t = 0
            while t < 2:
                i = t
                t += 1
                if i == 0:
                    this._DT2 = NotateNumber(PetStuff("TotalPetHPcurrent", "0", 0, 0), "Bigish")
                      + ("/" + NotateNumber(PetStuff("TotalPetHP", "0", 0, 0), "Bigish"))
                    this._DN1 = max(0, PetStuff("TotalPetHPcurrent", "0", 0, 0))
                        / max(1, PetStuff("TotalPetHP", "0", 0, 0))
                else:
                    this._DT2 = NotateNumber(PetStuff("TotalEnemyHPcurrent", "0", 0, 0), "Bigish")
                      + ("/" + NotateNumber(PetStuff("TotalEnemyHP", "0", 0, 0), "Bigish"))
                    this._DN1 = max(0, PetStuff("TotalEnemyHPcurrent", "0", 0, 0))
                        / max(1, PetStuff("TotalEnemyHP", "0", 0, 0))
                if round(this._UIinventory12[16].get_y() / Engine.SCALE + 19) > 66:
                    graphics.drawString(
                        this._DT2,
                        round(193 - graphics.font.getTextWidth(this._DT2)
                          / Engine.SCALE / 2 + 324
                          * i),
                        round(this._UIinventory12[16].get_y() / Engine.SCALE + 19)
                    )
                AdjustImgInst("width", this._UIinventory12[21][i], 100
                  * ceil(270 * min(1, max(0, this._DN1)))
                  * pow(-1, 2 + i))
                if this._UIinventory12On[24][0] == 1:
                    if PetStuff("TotalPetHP", "0", 0, 0) <= 0:
                        this._UIinventory12[24][0].set_alpha(0.4)
                    else:
                        this._UIinventory12[24][0].set_alpha(1)
                if not (this._GenINFO[30] != 0
                    or save.OptionsListAccount[85] != 0
                    or this._GenINFO[22][4] >= 0
                    or this._GenINFO[22][5] >= 0
                    or i != 0):
                    graphics.setFont(getFont(33))
                    graphics.drawString(
                        "DRAG_MOB_INTO_POSITION",
                        round(368 - graphics.font.getTextWidth("DRAG_MOB_INTO_POSITION")
                          / Engine.SCALE / 2),
                        round(315 + 5 * Trigg("sin", 0, 1))
                    )
                    graphics.setFont(getFont(6))
                    graphics.drawString(
                        "透", 322,
                        round(342 + 5 * Trigg("sin", 0, 1))
                    )
                    graphics.drawString(
                        "透", 389,
                        round(342 + 5 * Trigg("sin", 0, 1))
                    )
                    graphics.alpha = max(min(300 * Trigg("sin", 0, 1.6), 100), 0) / 100
                    graphics.drawString(
                        "逊",
                        round(35 + -418 * abs(Trigg("sin", 0, 0.8)) + 705),
                        round(107 + 266 * abs(Trigg("sin", 0, 0.8)))
                    )
                    graphics.alpha = 1
                graphics.setFont(getFont(80))
                if this._GenINFO[33] == 0 and this._GenINFO[30] == 1:
                    this._DN1 = 0
                    if PetStuff("TotalEnemyHPcurrent", "0", 0, 0) <= 0:
                        if this._GenINFO[10] != 14.5:
                            if save.QuestComplete.Gobo2 == 0:
                                save.QuestStatus.Gobo2[0] += 1
                            this._DN1 = 1
                            this._GenINFO[0] = 0
                            this._GenINFO[33] = 1
                            save.PopupType = 0
                            save.DummyText2 = "Victory"
                            save.DummyNumber2 = 0
                            createRecycledActor(
                                getActorType(262), 324, 166, 0
                            )
                            save.OptionsListAccount[85] = max(this._GenINFO[10]
                              + 1, save.OptionsListAccount[85])
                            this._GenINFO[19] = save.OptionsListAccount[85]
                            this._GenINFO[4] = 72
                            this._DN3 = 5
                        else:
                            this._GenINFO[66] += 1
                            save.OptionsListAccount[89] = max(this._GenINFO[66], save.OptionsListAccount[89])
                            this._DN3 = 0
                            if this._GenINFO[22][0] >= 0:
                                this._DN3 += 1
                            if this._GenINFO[22][1] >= 0:
                                this._DN3 += 1
                            if this._GenINFO[22][2] >= 0:
                                this._DN3 += 1
                            if this._GenINFO[22][3] >= 0:
                                this._DN3 += 1
                            if this._GenINFO[22][4] >= 0:
                                this._DN3 += 1
                            if this._GenINFO[22][5] >= 0:
                                this._DN3 += 1
                            if this._DN3 <= 4:
                                this._DN3 = Dreamstuff("CloudProgressTOTAL,20", this._GenINFO[66])
                            for index3 in range(5):
                                if not str(CustomLists.TerritoryINF[floor(this._DN1)][4 * index3]).startswith("Mob"):
                                    this._DN1 = this._GenINFO[66]
                                      - floor(this._GenINFO[66]
                                      / len(CustomLists.TerritoryINF))
                                        * len(CustomLists.TerritoryINF)
                                    this._DN2 = floor(this._GenINFO[66]
                                      / len(CustomLists.TerritoryINF))
                                    CustomLists.TerritoryInfo[14 = TotalEnemyHP][8
                                      + 4 * index3] = CustomLists.TerritoryINF[floor(this._DN1)][4
                                      * index3]
                                    CustomLists.TerritoryInfo[14 = TotalEnemyHP][9
                                      + 4 * index3] = (75
                                      + pow(this._DN1 + this._DN2
                                      * len(CustomLists.TerritoryINF)
                                      + 4, 2))
                                        * pow(1.13 + 0.003
                                          * floor(this._DN1
                                          / 20), this._DN1 + this._DN2
                                          * len(CustomLists.TerritoryINF))
                                          * (1 + round(100 * pow(index3
                                          + (this._DN1 - 13 * floor(this._DN1 / 13)), index3
                                          + 1.3)) % 5 * 0.2)
                                    CustomLists.TerritoryInfo[14 = TotalEnemyHP][10
                                      + 4 * index3] = 0 + 80
                                      * this._DN2
                                    CustomLists.TerritoryInfo[14 = TotalEnemyHP][11
                                      + 4 * index3] = 200
                                      + 100 * this._DN2
                                else:
                                    CustomLists.TerritoryInfo[14 = TotalEnemyHP][8
                                      + 4 * index3] = CustomLists.TerritoryINF[floor(this._DN1)][4
                                      * index3]
                                    CustomLists.TerritoryInfo[14 = TotalEnemyHP][9
                                      + 4 * index3] = CustomLists.TerritoryINF[floor(this._DN1)][1
                                      + 4 * index3]
                                    CustomLists.TerritoryInfo[14 = TotalEnemyHP][10
                                      + 4 * index3] = CustomLists.TerritoryINF[floor(this._DN1)][2
                                      + 4 * index3]
                                    CustomLists.TerritoryInfo[14 = TotalEnemyHP][11
                                      + 4 * index3] = CustomLists.TerritoryINF[floor(this._DN1)][3
                                      + 4 * index3]
                            this._TRIGGEREDtext = "c#"
                            this._customEvent_PetDeploying2()
                            this._GenINFO[21][5].setZIndex(this.actor.getZIndex() + 1)
                            this._GenINFO[21][4].setZIndex(this.actor.getZIndex() + 1)
                            this._GenINFO[21][3].setZIndex(this.actor.getZIndex() + 1)
                            this._GenINFO[21][2].setZIndex(this.actor.getZIndex() + 1)
                            this._GenINFO[21][1].setZIndex(this.actor.getZIndex() + 1)
                            this._GenINFO[21][0].setZIndex(this.actor.getZIndex() + 1)
                            runLater(10, this.actor) given e:
                                graphics = 0
                                while graphics < 5:
                                    t = e++
                                    if not str(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][8 + 4 * t]).startswith("Mob"):
                                        this._GenINFO[21][t + 6].enableActorDrawing()
                            this._DN1 = 0
                    elif PetStuff("TotalPetHPcurrent", "0", 0, 0) <= 0:
                        if PetStuff("TotalEnemyHPcurrent", "0", 0, 0) / max(1, PetStuff("TotalEnemyHP", "0", 0, 0)) < 0.05
                            and PetStuff("TotalEnemyHPcurrent", "0", 0, 0) / max(1, PetStuff("TotalEnemyHP", "0", 0, 0)) > 0:
                            Reg_ach_add_status(222, 10)
                        this._DN1 = 1
                        this._GenINFO[33] = 2
                        save.PopupType = 0
                        save.DummyText2 = "Defeat"
                        save.DummyNumber2 = 0
                        createRecycledActor(
                            getActorType(262), 350, 166, 0
                        )
                        this._DN3 = 3
                    if this._DN1 == 1:
                        this._GenINFO[34] = 1
                        runLater(1000 * this._DN3, this.actor):
                            if this._GenINFO[34] == 1:
                                this._GenINFO[21][0].disableActorDrawing()
                                this._GenINFO[21][1].disableActorDrawing()
                                this._GenINFO[21][2].disableActorDrawing()
                                this._GenINFO[21][3].disableActorDrawing()
                                this._GenINFO[21][4].disableActorDrawing()
                                this._GenINFO[21][5].disableActorDrawing()
                                this._GenINFO[21][6].disableActorDrawing()
                                this._GenINFO[21][7].disableActorDrawing()
                                this._GenINFO[21][8].disableActorDrawing()
                                this._GenINFO[21][9].disableActorDrawing()
                                this._GenINFO[21][10].disableActorDrawing()
                                this._GenINFO[33] = 0
                                this._TRIGGEREDtext = "abcd"
                                this._customEvent_PetDeploying()
                        for index4 in range(len(this._GenINFO[26])):
                            if this._GenINFO[26][index4][10] != 69.9:
                                removeImage(this._GenINFO[26][index4][0])
                        i = 0
                        while i < len(this._GenINFO[26]):
                            i += 1
                            this._GenINFO[26].splice(0, 1)
            for i in range(6):
                if this._UIinventory12On[23][i] == 1
                    and this._UIinventory12On[20][i] == 1:
                    AdjustImgInst("width", this._UIinventory12[23][i], 100
                      * ceil(56 * max(0, this._GenINFO[21][i].ActorEvents_1._MonsterHPtot
                      / this._GenINFO[21][i].ActorEvents_1._MonsterHPtotal2)))
                    if this._GenINFO[21][i].ActorEvents_1._MonsterHPtot <= 0:
                        this._UIinventory12On[20][i] = 0
                        removeImage(this._UIinventory12[20][i])
                        this._UIinventory12On[19][i] = 0
                        removeImage(this._UIinventory12[19][i])
                        this._UIinventory12On[18][i] = 0
                        removeImage(this._UIinventory12[18][i])
                if this._UIinventory12On[19][i] == 1:
                    AdjustImgInst(
                        "height", this._UIinventory12[19][i], 100
                        * ceil(
                            -40
                            * min(
                                1,
                                max(
                                    0, this._GenINFO[24][i]
                                    / CustomLists.PetGenes[floor(save.PetsStored[floor(this._GenINFO[22][i])][1])][2]
                                )
                            )
                        )
                    )
        if this._GenINFO[8] == 1 and this._GenINFO[10] == -1:
            if this._UIinventory12On[15] == 1:
                graphics.setFont(getFont(472))
                graphics.drawString(
                    str(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[0], 0))][4]), 55, 402
                )
                graphics.setFont(getFont(74))
                this._DN1 = 0
                for index5 in range(5):
                    if not str(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[0], 0))][8 + 4 * index5]).startswith("Mob"):
                        this._DN1 += CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[0], 0))][9
                          + 4 * index5]
                graphics.drawString(
                    str(CommaNotation(this._DN1)), 73, 424
                )
            if this._GenINFO[0] == 0:
                if save.OptionsListAccount[85] > 0.5
                    and save.OptionsListAccount[85] < 2:
                    graphics.setFont(getFont(560))
                    graphics.drawString(
                        "W", 518 + 4
                        * SinTime(1.2), 331
                    )
                for i in range(31): # walks save.Pets[0..30]
                    this._DL1 = save.Pets[i]
                    if "none" != this._DL1[0]:
                        graphics.setFont(getFont(551))
                        if i < 27:
                            graphics.drawString(PetGenes_entry, 36
                              + 71 * (i - 9 * floor(i / 9)), 144
                              + 71 * floor(i / 9))
                            graphics.setFont(getFont(80))
                            this._DT2 = str(NotateNumber(this._DL1[2], "Bigish"))
                            graphics.drawString(
                                this._DT2, 100 - graphics.font.getTextWidth(this._DT2)
                                  / Engine.SCALE + 71
                                  * (i - 9 * floor(i / 9)), 161
                                  + 71 * floor(i / 9)
                            )
                        else:
                            graphics.drawString(PetGenes_entry, 36
                              + 71 * (i - 9 * floor(i / 9)), 419
                              + 0 * floor(i / 9))
                            graphics.setFont(getFont(80))
                            this._DT2 = str(NotateNumber(this._DL1[2], "Bigish"))
                            graphics.drawString(
                                this._DT2, 100 - graphics.font.getTextWidth(this._DT2)
                                  / Engine.SCALE + 71
                                  * (i - 9 * floor(i / 9)), 436
                                  + 0 * floor(i / 9)
                            )
                if not (this._GenINFO[19] < 1):
                    graphics.setFont(getFont(80))
                    this._DT2 = NotateNumber(save.Territory[floor(this._GenINFO[0])][0], "Big")
                      + ("/" + NotateNumber(PetStuff("TotalTrekkingREQ", "0", this._GenINFO[0], 0), "Big"))
                    graphics.drawString(
                        this._DT2,
                        round(497 - graphics.font.getTextWidth(this._DT2)
                          / Engine.SCALE / 2), 389
                    )
                    graphics.setFont(getFont(472))
                    this._DN10 = PetStuff("TotalTrekkingHR", "0", this._GenINFO[0], 0)
                    this._DT2 = NotateNumber(this._DN10, "Big") + "/Hr"
                    graphics.drawString(this._DT2, 481, 405)
                    graphics.setFont(getFont(33))
                    this._DN2 = 0
                    for index6 in range(3):
                        this._DN1 = save.Territory[floor(this._GenINFO[0])][4
                          + 2 * index6]
                        this._DT2 = str(NotateNumber(this._DN1, "Big"))
                        if "Blank" != save.Territory[floor(this._GenINFO[0])][3 + 2 * index6]:
                            graphics.drawString(
                                this._DT2,
                                round(429 - graphics.font.getTextWidth(this._DT2)
                                  / Engine.SCALE / 2 + 50
                                  * index6), 441
                            )
                        if this._DN1 > 0:
                            this._DN2 = 1
                    if this._DN2 == 0:
                        graphics.setFont(getFont(551))
                        graphics.drawString("}", 591, 417)
            elif this._GenINFO[0] == 1:
                for i in range(26): # walks save.Pets[9..34]
                    this._DL1 = save.Pets[i + 9]
                    if "none" != this._DL1[0]:
                        graphics.setFont(getFont(551))
                        if i < 18:
                            graphics.drawString(PetGenes_entry, 36
                              + 71 * (i - 9 * floor(i / 9)), 104
                              + 71 * floor(i / 9))
                            graphics.setFont(getFont(80))
                            this._DT2 = str(NotateNumber(this._DL1[2], "Bigish"))
                            graphics.drawString(
                                this._DT2, 100 - graphics.font.getTextWidth(this._DT2)
                                  / Engine.SCALE + 71
                                  * (i - 9 * floor(i / 9)), 121
                                  + 71 * floor(i / 9)
                            )
                        else:
                            graphics.drawString(PetGenes_entry, 36
                              + 71 * (i - 18 - 4 * floor((i - 18) / 4)), 288
                              + 131 * floor((i - 18) / 4))
                            graphics.setFont(getFont(80))
                            this._DT2 = str(NotateNumber(this._DL1[2], "Bigish"))
                            graphics.drawString(
                                this._DT2, 100 - graphics.font.getTextWidth(this._DT2)
                                  / Engine.SCALE + 71
                                  * (i - 18 - 4 * floor((i - 18) / 4)), 305
                                  + 131 * floor((i - 18) / 4)
                            )
                t = 0
                while t < 2:
                    i = t
                    t += 1
                    if not (i == 1 and this._GenINFO[19] < 2):
                        this._DN2 = i
                        graphics.setFont(getFont(80))
                        this._DT2 = NotateNumber(save.Territory[floor(this._GenINFO[0]
                          - 1 + i)][0], "Big") + ("/"
                          + NotateNumber(PetStuff("TotalTrekkingREQ", "0", this._GenINFO[0]
                          - 1 + i, 0), "Big"))
                        graphics.drawString(
                            this._DT2,
                            round(497 - graphics.font.getTextWidth(this._DT2)
                              / Engine.SCALE / 2), 258
                              + 131 * floor(i)
                        )
                        graphics.setFont(getFont(472))
                        this._DN10 = PetStuff("TotalTrekkingHR", "0", this._GenINFO[0]
                          - 1 + i, 0)
                        this._DT2 = NotateNumber(this._DN10, "Big") + "/Hr"
                        graphics.drawString(this._DT2, 481, 274 + 131 * floor(i))
                        graphics.setFont(getFont(33))
                        this._DN10 = 0
                        for index7 in range(3):
                            this._DN1 = save.Territory[floor(this._GenINFO[0]
                              - 1 + this._DN2)][4 + 2
                              * index7]
                            this._DT2 = str(NotateNumber(this._DN1, "Big"))
                            if "Blank" != save.Territory[floor(this._GenINFO[0] - 1 + this._DN2)][3 + 2 * index7]:
                                graphics.drawString(
                                    this._DT2,
                                    round(429 - graphics.font.getTextWidth(this._DT2)
                                      / Engine.SCALE / 2
                                      + 50 * index7), 310
                                      + 131 * floor(this._DN2)
                                )
                            if this._DN1 > 0:
                                this._DN10 = 1
                        if this._DN10 == 0:
                            graphics.setFont(getFont(551))
                            graphics.drawString("}", 591, 286 + 131 * floor(this._DN2))
                        if PetStuff("TotalTrekkingFightPOW", "0", this._GenINFO[0] - 1 + i, 0) < PetStuff("TotalTrekkingFightPowREQ", "0", this._GenINFO[0] - 1 + i, 0):
                            graphics.setFont(getFont(551))
                            graphics.drawString("]", 334, 257 + 131 * floor(i))
                            this._DT = NotateNumber(PetStuff("TotalTrekkingFightPOW", "0", this._GenINFO[0]
                              - 1 + i, 0), "Big") + "]"
                              + NotateNumber(PetStuff("TotalTrekkingFightPowREQ", "0", this._GenINFO[0]
                              - 1 + i, 0), "Big")
                            graphics.drawString(
                                "{", 650
                                - (getFont(319).getTextWidth(this._DT)
                                  / Engine.SCALE + 19), 262
                                  + 131 * floor(i)
                            )
                            graphics.setFont(getFont(319))
                            graphics.drawString(
                                this._DT, 650
                                - graphics.font.getTextWidth(this._DT)
                                  / Engine.SCALE, 266
                                  + 131 * floor(i)
                            )
            else:
                for i in range(12):
                    this._DL1 = save.Pets[floor(i + (27 + 4 * (this._GenINFO[0] - 2)))]
                    if "none" != this._DL1[0]:
                        graphics.setFont(getFont(551))
                        graphics.drawString(PetGenes_entry, 36
                          + 71 * (i - 4 * floor(i / 4)), 133
                          * floor(i / 4) + -2 * floor(i / 8)
                          + 155)
                        graphics.setFont(getFont(80))
                        this._DT2 = str(NotateNumber(this._DL1[2], "Bigish"))
                        graphics.drawString(
                            this._DT2, 100 - graphics.font.getTextWidth(this._DT2)
                              / Engine.SCALE + 71 * (i - 4 * floor(i / 4)), 133
                              * floor(i / 4) + -2 * floor(i / 8)
                              + 172
                        )
                t = 0
                while t < 3:
                    i = t
                    t += 1
                    if not (i == 2 and this._GenINFO[19] < round(this._GenINFO[0] + 1)):
                        this._DN2 = i
                        graphics.setFont(getFont(80))
                        this._DT2 = NotateNumber(save.Territory[floor(this._GenINFO[0]
                          - 2 + i)][0], "Big") + ("/"
                          + NotateNumber(PetStuff("TotalTrekkingREQ", "0", this._GenINFO[0]
                          - 2 + i, 0), "Big"))
                        graphics.drawString(
                            this._DT2, round(497 - graphics.font.getTextWidth(this._DT2)
                              / Engine.SCALE / 2), 133
                              * floor(i) + -2 * floor(i
                              / 2) + 125
                        )
                        graphics.setFont(getFont(472))
                        this._DN10 = PetStuff("TotalTrekkingHR", "0", this._GenINFO[0]
                          - 2 + i, 0)
                        this._DT2 = NotateNumber(this._DN10, "Big") + "/Hr"
                        graphics.drawString(this._DT2, 481, 133
                          * floor(i) + -2 * floor(i / 2)
                          + 141)
                        graphics.setFont(getFont(33))
                        this._DN10 = 0
                        for index8 in range(3):
                            this._DN1 = save.Territory[floor(this._GenINFO[0]
                              - 2 + this._DN2)][4 + 2
                              * index8]
                            this._DT2 = str(NotateNumber(this._DN1, "Big"))
                            if "Blank" != save.Territory[floor(this._GenINFO[0] - 2 + this._DN2)][3 + 2 * index8]:
                                graphics.drawString(
                                    this._DT2, round(429
                                      - graphics.font.getTextWidth(this._DT2)
                                      / Engine.SCALE / 2
                                      + 50 * index8), 133
                                      * floor(this._DN2)
                                      + -2 * floor(this._DN2
                                      / 2) + 177
                                )
                            if this._DN1 > 0:
                                this._DN10 = 1
                        if this._DN10 == 0:
                            graphics.setFont(getFont(551))
                            graphics.drawString("}", 591, 133
                              * floor(i) + -2 * floor(i / 2)
                              + 153)
                        if PetStuff("TotalTrekkingFightPOW", "0", this._GenINFO[0] - 2 + i, 0) < PetStuff("TotalTrekkingFightPowREQ", "0", this._GenINFO[0] - 2 + i, 0):
                            graphics.setFont(getFont(551))
                            graphics.drawString("]", 334, 133
                              * floor(i) + -2 * floor(i / 2)
                              + 124)
                            this._DT = NotateNumber(PetStuff("TotalTrekkingFightPOW", "0", this._GenINFO[0]
                              - 2 + i, 0), "Big") + "]"
                              + NotateNumber(PetStuff("TotalTrekkingFightPowREQ", "0", this._GenINFO[0]
                              - 2 + i, 0), "Big")
                            graphics.drawString(
                                "{", 650 - (getFont(319).getTextWidth(this._DT)
                                  / Engine.SCALE + 19), 133
                                  * floor(i) + -2 * floor(i
                                  / 2) + 130
                            )
                            graphics.setFont(getFont(319))
                            graphics.drawString(
                                this._DT, 650 - graphics.font.getTextWidth(this._DT)
                                  / Engine.SCALE, 133
                                  * floor(i) + -2 * floor(i / 2)
                                  + 134
                            )
        for i in range(15):
            this._DL1 = save.PetsStored[floor(i + 3 * this._GenINFO[2])]
            if "none" != this._DL1[0]:
                graphics.setFont(getFont(551))
                graphics.drawString(PetGenes_entry, 713
                  + 72 * (i - 3 * floor(i / 3)), 137
                  + 75 * floor(i / 3))
                graphics.setFont(getFont(80))
                this._DT2 = str(NotateNumber(this._DL1[2], "Bigish"))
                graphics.drawString(
                    this._DT2, 777 - graphics.font.getTextWidth(this._DT2)
                      / Engine.SCALE + 72 * (i - 3 * floor(i / 3)), 154
                      + 75 * floor(i / 3)
                )
            if this._GenINFO[10] != -1
                and i + 3 * this._GenINFO[2] in this._GenINFO[22]:
                graphics.setFont(getFont(551))
                graphics.drawString("[", 713
                  + 72 * (i - 3 * floor(i / 3)), 102
                  + 75 * floor(i / 3))
    if this._GenINFO[15] != 0
        and (this._GenINFO[8] == 1 and this._UIinventory12On[0] == 1 or this._GenINFO[54] == 0):
        this._DN1 = this._GenINFO[17][0]
        this._DN2 = this._GenINFO[17][1]
        setXForImage(
            this._UIinventory12[13][0],
            round(getMouseX() - 33)
        )
        setYForImage(
            this._UIinventory12[13][0],
            round(getMouseY() - 33)
        )
        setXForImage(
            this._UIinventory12[13][1],
            round(this._DN1 + (getMouseX() - 33))
        )
        setYForImage(
            this._UIinventory12[13][1],
            round(this._DN2 + (getMouseY() - 33))
        )
        if this._GenINFO[15] == 1:
            this._DL1 = save.Pets[floor(this._GenINFO[16])]
        elif not (this._GenINFO[15] != 2 and this._GenINFO[15] != 3):
            this._DL1 = save.PetsStored[floor(this._GenINFO[16])]
        graphics.alpha = 0.8
        graphics.setFont(getFont(551))
        graphics.drawString(
            PetGenes_entry,
            round(getMouseX() - 33 + 1),
            round(getMouseY() - 33 + 36)
        )
        graphics.setFont(getFont(80))
        this._DT2 = str(NotateNumber(this._DL1[2], "Bigish"))
        graphics.drawString(
            this._DT2,
            round(
                getMouseX() - 33 + 65
                - graphics.font.getTextWidth(this._DT2) / Engine.SCALE
            ),
            round(getMouseY() - 33 + 53)
        )
        graphics.alpha = 1
```

**Uses:** `AdjustImgInst`, `Breeding`, `CommaNotation`, `Dreamstuff`, `NotateNumber`, `PetStuff`, `PlaySound`, `Reg_ach_add_status`, `SinTime`, `TimerDisplay`, `Trigg`, `_customEvent_PetDeploying`, `_customEvent_PetDeploying2`, `disableActorDrawing`, `drawString`, `enableActorDrawing`, `getTextWidth`, `getZIndex`, `get_y`, `setFont`, `setZIndex`, `set_alpha`, `splice`, `split`  
**Reads:** `CustomLists`, `DummyNumber`, `DummyNumber2`, `DummyPixelType`, `DummyText`, `DummyText2`, `DummyText3`, `Lv0`, `MenuType2`, `OptionsListAccount`, `Pets`, `PetsStored`, `PopupType`, `QuestComplete`, `QuestStatus`, `Territory`, `TimeAway`  

### _event_Drawing2

**Inputs:** `graphics`, `t`, `i`

**Tables:** `ChipDesc[*][0]`, `ChipDesc[*][11]`, `ChipDesc[*][1]`, `ChipDesc[*][2]`, `JewelDesc[*][0]`, `JewelDesc[*][11]`, `JewelDesc[*][12]`, `JewelDesc[*][1]`, `JewelDesc[*][3]`, `JewelDesc[*][4]`, `LabMainBonus`, `LabMainBonus[*][1]`, `LabMainBonus[*][2]`, `LabMainBonus[*][6]`, `LabMainBonus[*][7]`

```python
JewelDesc_entry = str(CustomLists.JewelDesc[floor(this._GenINFO[106]
  - len(CustomLists.LabMainBonus))][3])
if this.wrapper.enabled:
    if save.CurrentMap == 150:
        for n in range(floor(Breeding("TotalEggCapacity", "0", 0, 0))):
            if this._UIinventory12On[37][n] == 1:
                setYForImage(
                    this._UIinventory12[37][n], 746 + 5
                    * Trigg("sin", -0.23 * n, 2)
                )
        for n in range(len(this._GenINFO[98])):
            this._DN1 = n
            if n % 2 == 0:
                setYForImage(
                    this._UIinventory12[81][floor(this._GenINFO[98][floor(this._DN1)])],
                    round(this._GenINFO[97] + (68 + 6 * Trigg("sin", n / -28, 0.96)))
                )
                setYForImage(
                    this._UIinventory12[82][floor(this._GenINFO[98][floor(this._DN1)])],
                    round(this._GenINFO[97] + (44 + 6 * Trigg("sin", n / -28, 0.96)))
                )
            else:
                setYForImage(
                    this._UIinventory12[81][floor(this._GenINFO[98][floor(this._DN1)])],
                    round(this._GenINFO[97] + (78 + 6 * Trigg("sin", n / -28, 0.96)))
                )
                setYForImage(
                    this._UIinventory12[82][floor(this._GenINFO[98][floor(this._DN1)])],
                    round(this._GenINFO[97] + (54 + 6 * Trigg("sin", n / -28, 0.96)))
                )
    if save.MenuType2 == 39:
        graphics.setFont(getFont(560))
        graphics.drawString("C", 397, 9)
        if "Laboratory" == save.AFKtarget:
            this._DT = "B"
        else:
            this._DT = "A"
        graphics.drawString(this._DT, 463, 14)
        graphics.setFont(getFont(33))
        i = "Page_" + round(this._GenINFO[86] + 1)
        save.DummyText = i
        graphics.drawString(
            save.DummyText,
            round(
                875
                - graphics.font.getTextWidth(save.DummyText) / Engine.SCALE / 2
            ), 450
        )
        if this._GenINFO[86] > 0:
            save.DummyText = "d"
        else:
            save.DummyText = "f"
        graphics.setFont(getFont(106))
        graphics.drawString(
            save.DummyText, 800, 442
        )
        if round(this._GenINFO[86] + 1) < ceil(len(save.GetPlayersUsernames) / 6):
            save.DummyText = "e"
        else:
            save.DummyText = "g"
        graphics.setFont(getFont(106))
        graphics.drawString(
            save.DummyText, 920, 442
        )
        if this._GenINFO[82] == 0:
            graphics.setFont(getFont(560))
            this._DN1 = 0
            i = len(save.GetPlayersUsernames)
            for n in range(i):
                this._DN2 = 0
                if Labb("Player", "X", n, 0) - 33 - this._GenINFO[88] > -60
                    and Labb("Player", "X", n, 0) - 33 - this._GenINFO[88] < 774
                    and not (n in this._GenINFO[98] or "Laboratory" == save.AFKtarget and save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == n):
                    if Labb("Player", "X", n, 0) - 20 - this._GenINFO[88] > 741:
                        graphics.alpha = 4 * (774
                          - (Labb("Player", "X", n, 0) - 20 - this._GenINFO[88]))
                          / 100
                    if Divinity("Bonus_MAJOR", n, 2) == 1:
                        graphics.drawString(
                            "{",
                            min(741, Labb("Player", "X", n, 0)
                              - 20 - this._GenINFO[88]),
                            Labb("Player", "Y", n, 0) - 24
                        )
                    else:
                        graphics.drawString(
                            "K",
                            min(741, Labb("Player", "X", n, 0)
                              - 20 - this._GenINFO[88]),
                            Labb("Player", "Y", n, 0) - 24
                        )
                    this._DN2 = 1
                    graphics.alpha = 1
                if this._DN2 == 0:
                    this._DN1 = 1
            if this._DN1 == 1 and len(this._GenINFO[84]) < 1:
                graphics.drawString(
                    "V", 8 - this._GenINFO[88], 162 + 5
                    * SinTime(1.1)
                )
            if this._GenINFO[106] != -1:
                this._DT = "I"
                if this._GenINFO[106] < len(CustomLists.LabMainBonus):
                    this._DN1 = round(CustomLists.LabMainBonus[floor(this._GenINFO[106])][1]
                      - -38 + 20 - this._GenINFO[88])
                    this._DN2 = CustomLists.LabMainBonus[floor(this._GenINFO[106])][2]
                      - 38 - 50
                else:
                    this._DN1 = CustomLists.JewelDesc[floor(this._GenINFO[106]
                      - len(CustomLists.LabMainBonus))][0]
                      - -34 + (20 - this._GenINFO[88])
                    this._DN2 = CustomLists.JewelDesc[floor(this._GenINFO[106]
                      - len(CustomLists.LabMainBonus))][1]
                      - 34 - 50
                if this._GenINFO[106] - len(CustomLists.LabMainBonus) == 5:
                    n = 204
                    i = 153
                    graphics.strokeColor = 0 << 16 | i << 8 | n
                    graphics.strokeSize = 3
                    graphics.drawCircle(this._DN1 + -62, this._DN2 + 80, 150)
                    graphics.strokeSize = 0
                    n = 255
                    i = 255
                    t = 255
                    if null == i:
                        i = 0
                    if null == t:
                        t = 0
                    graphics.strokeColor = t << 16 | i << 8 | n
                if this._DN1 > 469:
                    this._DT = "J"
                    this._DN1 -= 426
                this._DN3 = max(72, min(274, this._DN2))
                graphics.setFont(getFont(560))
                graphics.drawString("FGGGGGGH", this._DN1, this._DN3)
                if "J" == this._DT:
                    graphics.drawString(this._DT, this._DN1 + 309, this._DN2 + 80)
                else:
                    graphics.drawString(this._DT, this._DN1 - 8, this._DN2 + 80)
                graphics.setFont(getFont(472))
                if this._GenINFO[106] < len(CustomLists.LabMainBonus):
                    if this._GenINFO[92][floor(this._GenINFO[106])] == 1:
                        this._DT = str(CustomLists.LabMainBonus[floor(this._GenINFO[106])][6])
                    else:
                        this._DT = "????temp???????"
                else:
                    this._DN4 = this._GenINFO[106] - len(CustomLists.LabMainBonus)
                    this._DT = str(CustomLists.JewelDesc[floor(this._DN4)][11])
                graphics.drawString(
                    this._DT, this._DN1 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2 + 155, this._DN3
                      + 8
                )
                graphics.setFont(getFont(316))
                this._DL1 = []
                this._Texto = getFont(316)
                this._DL1.push(270)
                this._DL1.push(1)
                this._DL1.push("")
                this._DL1.push(this._Texto)
                if this._GenINFO[106] < len(CustomLists.LabMainBonus):
                    this._DT = str(CustomLists.LabMainBonus[floor(this._GenINFO[106])][7])
                    if this._GenINFO[106] == 0:
                        this._DT = StringTools.replace(this._DT, "1%", round(100
                          * (1 + MainframeBonus(101)))
                          / 100 + "%")
                        this._DT = StringTools.replace(this._DT, "{", str(MainframeBonus(0)))
                    elif this._GenINFO[106] == 9:
                        this._DT = StringTools.replace(this._DT, "2%", round(100
                          * (2 + MainframeBonus(113)))
                          / 100 + "%")
                        this._DT = StringTools.replace(
                            this._DT, "{",
                            str(NotateNumber(MainframeBonus(9), "Big"))
                        )
                    elif this._GenINFO[106] == 11:
                        this._DT = StringTools.replace(this._DT, "2%", round(10
                          * (2 + MainframeBonus(117)))
                          / 10 + "%")
                        this._DT = StringTools.replace(this._DT, "{", str(MainframeBonus(11)))
                    elif this._GenINFO[106] == 15:
                        this._DT = StringTools.replace(this._DT, "1.25x", round(100
                          * (1.25 + MainframeBonus(118) / 100))
                          / 100 + "x")
                    elif this._GenINFO[106] == 17:
                        this._DT = StringTools.replace(this._DT, "1.30x", round(100
                          * (1.3 + MainframeBonus(120) / 100))
                          / 100 + "x")
                else:
                    if "}x" in JewelDesc_entry:
                        this._DT = StringTools.replace(
                            JewelDesc_entry, "}",
                            str(round(CustomLists.JewelDesc[floor(this._GenINFO[106]
                              - len(CustomLists.LabMainBonus))][12]
                              * MainframeBonus(8)))
                        )
                    else:
                        this._DT = StringTools.replace(
                            JewelDesc_entry, "}",
                            str(
                                round(
                                    CustomLists.JewelDesc[floor(this._GenINFO[106]
                                      - len(CustomLists.LabMainBonus))][12]
                                    * MainframeBonus(8) * 100
                                ) / 100
                            )
                        )
                    if this._GenINFO[106] - len(CustomLists.LabMainBonus) == 14:
                        this._DT = StringTools.replace(this._DT, "{", str(MainframeBonus(114)))
                    elif this._GenINFO[106] - len(CustomLists.LabMainBonus) == -1:
                        this._DT = StringTools.replace(this._DT, "{", "temp")
                this._DL3 = linesofText(this._DT, this._DL1)
                if this._GenINFO[92][floor(this._GenINFO[106])] != 1
                    and this._GenINFO[106] < len(CustomLists.LabMainBonus):
                    this._DL3 = linesofText("?????temp??????temp???temp?????", this._DL1)
                for n in range(len(this._DL3)):
                    graphics.drawString(
                        str(this._DL3[n]), round(this._DN1
                          - graphics.font.getTextWidth(str(this._DL3[n]))
                          / Engine.SCALE / 2 + 158), this._DN3
                          + 17 * n + 44
                    )
        elif this._GenINFO[82] == 1:
            for n in range(len(save.GetPlayersUsernames)):
                if save.UserInfo[0] == save.GetPlayersUsernames[n]:
                    this._DN1 = save.Lv0[12]
                else:
                    s = save.PlayerDATABASE
                    this._DN1 = s[str(save.GetPlayersUsernames[n])].Lv0[12]
                this._DN10 = n
                for s in range(7):
                    this._DN8 = 0
                    if this._GenINFO[99] == -1:
                        this._DN8 = 1
                    elif not (s >= min(1, this._GenINFO[99] - 7 * floor(this._GenINFO[99] / 7) - 1)
                        and s <= this._GenINFO[99] - 7 * floor(this._GenINFO[99] / 7) + 4
                        and this._DN10 >= floor(this._GenINFO[99] / 7) + (1 + -7 * floor(this._GenINFO[99] / 42))
                        and this._DN10 <= floor(this._GenINFO[99] / 7) + (6 + -7 * floor(this._GenINFO[99] / 42))):
                        this._DN8 = 1
                    if this._DN8 == 1 and this._DN1 < this._GenINFO[95][s]:
                        graphics.setFont(getFont(560))
                        graphics.drawString("y", round(18
                          + 64 * this._DN10), round(141
                          + 46 * s))
                        graphics.drawString("z", round(31
                          + 64 * this._DN10), round(159
                          + 46 * s))
                        graphics.setFont(getFont(309))
                        this._DT2 = ":@" + this._GenINFO[95][s]
                        graphics.drawString(
                            this._DT2,
                            round(41 - graphics.font.getTextWidth(this._DT2)
                              / Engine.SCALE / 2 + 64
                              * this._DN10), round(145
                              + 46 * s)
                        )
            if this._GenINFO[99] != -1:
                graphics.setFont(getFont(309))
                for n in range(len(this._UIinventory12[77])):
                    graphics.setFont(getFont(309))
                    if save.Lab[15][n] - this._GenINFO[105][n] >= 0:
                        if save.Lab[15][n] - this._GenINFO[105][n] == 0:
                            graphics.setFont(getFont(74))
                        this._DT = str(round(save.Lab[15][n] - this._GenINFO[105][n]))
                        graphics.drawString(
                            this._DT, 39 - graphics.font.getTextWidth(this._DT)
                              / Engine.SCALE + (this._GenINFO[100][0]
                              + 15 + 47 * (n - 7 * floor(n / 7))), 28
                              + this._GenINFO[100][1]
                              + 20 + 46 * floor(n / 7)
                        )
                this._GenINFO[103] = -1
                if IsXYmouseWithinBounds(this._GenINFO[100][0] + 15, this._GenINFO[100][0] + 337, this._GenINFO[100][1] + 20, this._GenINFO[100][1] + 208) == 1:
                    this._DN10 = min(
                        len(this._UIinventory12[77]),
                        floor((getMouseX() - (this._GenINFO[100][0] + 15)) / 47) + 7
                        * floor((getMouseY() - (this._GenINFO[100][1] + 20)) / 46)
                    )
                    if save.Lab[15][floor(this._DN10)] > 0:
                        this._GenINFO[103] = this._DN10
                graphics.setFont(getFont(316))
                if this._GenINFO[103] == -1:
                    this._DT = "Hover_over_a_chip_to_see_what_it_does!"
                    if save.OptionsListAccount[91] < 0.95:
                        this._DT = "Unlock_Console_Chips_by_buying"
                        graphics.drawString(
                            this._DT, round(39 - graphics.font.getTextWidth(this._DT)
                              / Engine.SCALE / 2 + (this._GenINFO[100][0]
                              + 15 + 124)), -10 + this._GenINFO[100][1]
                              + 224
                        )
                        this._DT = "3_Processor_Chips_at_the_Town_Store!"
                        graphics.drawString(
                            this._DT, round(39 - graphics.font.getTextWidth(this._DT)
                              / Engine.SCALE / 2 + (this._GenINFO[100][0]
                              + 15 + 124)), 10 + this._GenINFO[100][1]
                              + 224
                        )
                    else:
                        graphics.drawString(
                            this._DT,
                            round(39 - graphics.font.getTextWidth(this._DT)
                              / Engine.SCALE / 2 + (this._GenINFO[100][0]
                              + 15 + 124)), this._GenINFO[100][1]
                              + 224
                        )
                else:
                    graphics.setFont(getFont(316))
                    this._DL1 = []
                    this._Texto = getFont(316)
                    this._DL1.push(315)
                    this._DL1.push(1)
                    this._DL1.push("")
                    this._DL1.push(this._Texto)
                    if this._GenINFO[103] == 15
                        and RiftStuff("enabledStarSigns", 0) >= 1:
                        this._DL3 = linesofText("Doubles_the_bonuses_of_all_infinite_Star_Signs._*Can_Only_Equip_1_per_player*", this._DL1)
                    elif this._GenINFO[103] == 16
                        and Gallery("GalleryBonusSystemON", 0, 0) >= 1:
                        this._DL3 = linesofText("+10%_Gallery_Bonus_Multi._*Can_Only_Equip_1_per_player*", this._DL1)
                    else:
                        this._DL3 = linesofText(
                            StringTools.replace(
                                str(CustomLists.ChipDesc[floor(this._GenINFO[103])][1]), "{",
                                str(CustomLists.ChipDesc[floor(this._GenINFO[103])][11])
                            ), this._DL1
                        )
                    for index in range(len(this._DL3)):
                        graphics.drawString(
                            str(this._DL3[index]),
                            round(39 - graphics.font.getTextWidth(str(this._DL3[index]))
                              / Engine.SCALE / 2 + (this._GenINFO[100][0]
                              + 15 + 124)), round(this._GenINFO[100][1]
                              + 17 * index + 224 - 9
                              * floor(len(this._DL3)
                              / 2))
                        )
        for n in range(6):
            if len(save.GetPlayersUsernames) > n + 6 * this._GenINFO[86]:
                this._DT = str(save.GetPlayersUsernames[floor(n
                  + 6 * this._GenINFO[86])])
                this._DN1 = n
                graphics.setFont(getFont(33))
                this._DN2 = round(875 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2)
                graphics.drawString(this._DT, this._DN2, 17 + 72 * this._DN1)
                graphics.setFont(getFont(109))
                for s in range(8):
                    this._DN3 = s
                    if 7 * (s + 1) + 810 < this._DN2:
                        graphics.drawString("{", 809
                          + 7 * this._DN3 + 0 * (125 + -14 * this._DN3), 22
                          + 72 * this._DN1)
                        graphics.drawString("{", 809
                          + 7 * this._DN3 + (125 + -14 * this._DN3), 22
                          + 72 * this._DN1)
                graphics.drawString("<", 805, 22 + 72 * this._DN1)
                graphics.drawString("<", 943, 22 + 72 * this._DN1)
                graphics.setFont(getFont(108))
                s = save.PlayerDATABASE
                this._DT = "LV." + max(0, s[str(save.GetPlayersUsernames[floor(n
                  + 6 * this._GenINFO[86])])].Lv0[12])
                graphics.drawString(
                    this._DT,
                    round(923 - graphics.font.getTextWidth(this._DT) / Engine.SCALE), 55
                      + 72 * this._DN1
                )
                graphics.setFont(getFont(560))
                graphics.drawString("z", 927, 51 + 72 * this._DN1)
                if n + 6 * this._GenINFO[86] in this._GenINFO[98]
                    or Divinity("Bonus_MAJOR", n + 6 * this._GenINFO[86], 2) == 1
                    or "Laboratory" == save.AFKtarget
                    and save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == n + 6 * this._GenINFO[86]:
                    if Labb("BonusLineWidth", "0", n + 6 * this._GenINFO[86], 0) > 10:
                        graphics.setFont(getFont(324))
                    else:
                        graphics.setFont(getFont(319))
                    this._DT = str(Labb("Dist", "Player", n + 6 * this._GenINFO[86], 0))
                    graphics.drawString(
                        this._DT,
                        round(885 - (graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE + 35) / 2), 35
                          + 72 * this._DN1
                    )
                    graphics.drawString(
                        "<",
                        round(
                            885
                            - (graphics.font.getTextWidth(this._DT) / Engine.SCALE + 35)
                              / 2
                            + graphics.font.getTextWidth(this._DT) / Engine.SCALE
                        ), 33 + 72 * this._DN1
                    )
                else:
                    graphics.setFont(getFont(74))
                    this._DT = "OFFLINE!"
                    graphics.drawString(
                        this._DT,
                        round(885 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2), 35
                          + 72 * this._DN1
                    )
        graphics.setFont(getFont(101))
        if save.OptionsListAccount[349] == 0:
            graphics.drawString("E", 343, 48)
        elif save.OptionsListAccount[349] == 1:
            graphics.drawString("F", 463, 363)
        elif save.OptionsListAccount[349] == 2:
            graphics.drawString("OP", 247, 65)
    elif save.MenuType2 == 40:
        graphics.setFont(getFont(319))
        t = 0
        while t < 3:
            n = t
            t += 1
            if n < 2 or save.OptionsListAccount[91] > 1.5:
                if n < 2:
                    this._DT = str(CustomLists.ChipDesc[floor(this._GenINFO[102][n])][0])
                else:
                    this._DN4 = this._GenINFO[102][n]
                    this._DT = str(CustomLists.JewelDesc[floor(this._DN4)][11])
                graphics.drawString(this._DT, this._GenINFO[101][0]
                  + 101, this._GenINFO[101][1]
                  + (44 + 104 * floor(n) + 33 * floor(n / 2)))
        graphics.setFont(getFont(109))
        t = 0
        while t < 3:
            n = t
            t += 1
            if n < 2 or save.OptionsListAccount[91] > 1.5:
                this._DT = if n < 2
                    then str(CustomLists.ChipDesc[floor(this._GenINFO[102][n])][2])
                    else str(CustomLists.JewelDesc[floor(this._GenINFO[102][n])][4])
                if save.Lab[13][n] == this._GenINFO[102][n]:
                    graphics.setFont(getFont(315))
                    graphics.drawString("SOLD_OUT", this._GenINFO[101][0]
                      + 111, this._GenINFO[101][1]
                      + (59 + 104 * floor(n) + 33 * floor(n / 2)))
                else:
                    graphics.setFont(getFont(109))
                    graphics.drawString(this._DT, this._GenINFO[101][0]
                      + 111, this._GenINFO[101][1]
                      + (59 + 104 * floor(n) + 33 * floor(n / 2)))
        getFont(33).set_letterSpacing(-1)
        getFont(74).set_letterSpacing(-1)
        this._DL1 = []
        this._DL1.push(0)
        this._DL1.push(0)
        this._DL1.push(0)
        t = 0
        while t < 9:
            n = t
            t += 1
            if n < 6 or save.OptionsListAccount[91] > 1.5:
                if n < 6:
                    this._DN1 = Labb("ChipRepoCHIP", "QTYowned", this._GenINFO[102][floor(n
                      / 3)], n - 3 * floor(n / 3))
                    this._DN2 = Labb("ChipRepoCHIP", "Cost", this._GenINFO[102][floor(n
                      / 3)], n - 3 * floor(n / 3))
                else:
                    this._DN1 = Labb("ChipRepoJEWEL", "QTYowned", this._GenINFO[102][floor(n
                      / 3)], n - 3 * floor(n / 3))
                    this._DN2 = Labb("ChipRepoJEWEL", "Cost", this._GenINFO[102][floor(n
                      / 3)], n - 3 * floor(n / 3))
                this._DT = NotateNumber(this._DN1, "Big")
                  + "]" + NotateNumber(this._DN2, "Big")
                graphics.setFont(getFont(33))
                if this._DN1 < this._DN2:
                    graphics.setFont(getFont(74))
                else:
                    this._DL1[floor(n / 3)] += 1.1
                graphics.drawString(
                    this._DT, round(this._GenINFO[101][0]
                      + 161 + 93 * (n - 3 * floor(n / 3))
                      - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), this._GenINFO[101][1]
                      + 114 + 104 * floor(n / 3)
                      + 33 * floor(n / 6)
                )
        getFont(33).set_letterSpacing(0)
        getFont(74).set_letterSpacing(0)
        graphics.setFont(getFont(560))
        t = 0
        while t < 3:
            n = t
            t += 1
            if n < 2 or save.OptionsListAccount[91] > 1.5:
                this._DT = "D"
                if n > 1.5:
                    this._DT = "E"
                if this._DL1[n] >= 3
                    and not (isMouseDown() and IsXYmouseWithinBounds(this._GenINFO[101][0] + 405, this._GenINFO[101][0] + 405 + 107, this._GenINFO[101][1] + (64 + 104 * floor(n) + 33 * floor(n / 2)), this._GenINFO[101][1] + (64 + 104 * floor(n) + 33 * floor(n / 2)) + 43) == 1 or save.Lab[13][n] == this._GenINFO[102][n] or n == 2 and save.Lab[14][floor(this._GenINFO[102][2])] == 1):
                    graphics.drawString(this._DT, this._GenINFO[101][0]
                      + 405, this._GenINFO[101][1]
                      + (64 + 104 * floor(n) + 33 * floor(n / 2)))
        if this._UIinventory12On[92][0] == 1:
            this._UIinventory12[92][0].set_rotation(23 * Trigg("sin", -0, 1.05))
        if this._UIinventory12On[92][1] == 1:
            this._UIinventory12[92][1].set_rotation(23 * Trigg("sin", -0.1, 1.05))
        if this._UIinventory12On[92][2] == 1:
            this._UIinventory12[92][2].set_rotation(23 * Trigg("sin", -0.2, 1.05))
        graphics.setFont(getFont(75))
        this._DT = str(timeDisp2(604800
          - (save.TimeAway.GlobalTime
          - 604800 * floor(save.TimeAway.GlobalTime / 604800))))
        graphics.drawString(this._DT, this._GenINFO[101][0]
          + 37, this._GenINFO[101][1]
          + 16)
```

**Uses:** `Breeding`, `Divinity`, `Gallery`, `IsXYmouseWithinBounds`, `Labb`, `MainframeBonus`, `NotateNumber`, `RiftStuff`, `SinTime`, `Trigg`, `drawCircle`, `drawString`, `getTextWidth`, `indexOf`, `linesofText`, `push`, `setFont`, `set_letterSpacing`, `set_rotation`, `timeDisp2`  
**Reads:** `AFKtarget`, `CurrentMap`, `CustomLists`, `DummyText`, `GetPlayersUsernames`, `Lab`, `Lv0`, `MenuType2`, `OptionsListAccount`, `PlayerDATABASE`, `TimeAway`, `UserInfo`  

### _event_LAB

**Inputs:** `e`

**Tables:** `JewelDesc`, `JewelDesc[*][0]`, `LabMainBonus`, `LabMainBonus[*][1]`, `LabMainBonus[*][2]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 39 and this._UIinventory12On[60] == 0:
        attachImageToActor(this._UIinventory12[61][1], this.actor, 0, 58, 1)
        this._UIinventory12On[61][1] = 1
        attachImageToActor(this._UIinventory12[61][0], this.actor, 0, 58, 1)
        this._UIinventory12On[61][0] = 1
        t = len(this._UIinventory12[71])
        for i in range(t):
            attachImageToActor(this._UIinventory12[71][i], this.actor, 17
              + 92 * i, 10, 1)
            this._UIinventory12On[71][i] = 1
        if this._GenINFO[82] == 0:
            this._TRIGGEREDtext = "bde"
        elif this._GenINFO[82] == 1:
            this._TRIGGEREDtext = "ce"
        for i in range(2):
            save.DummyNumber5 = i
            save.dummyActor = []
            t = save.dummyActor
            s = save.OtherPlayers
            i = str(save.UserInfo[0])
            t.push(s[i].ActorEvents_20._HelmetActor)
            save.DummyList = []
            save.DummyList.push(save.dummyActor[0].getAnimation())
            save.DummyList.push(save.dummyActor[0].getCurrentFrame())
            save.dummyActor[0].setAnimation("1")
            for i in range(len(save.GetPlayersUsernames)):
                r = save.PlayerDATABASE
                temp = str(save.GetPlayersUsernames[i])
                if "Blank" != r[temp].EquipmentOrder[0][8]:
                    r = save.PlayerDATABASE
                    r = "EquipmentHats38" != r[str(save.GetPlayersUsernames[i])].EquipmentOrder[0][8]
                else:
                    r = false
                if r:
                    r = Engine.engine
                    temp = save.PlayerDATABASE
                    save.DummyText = str(temp[str(save.GetPlayersUsernames[i])].EquipmentOrder[0][8])
                else:
                    r = Engine.engine
                    temp = save.PlayerDATABASE
                    save.DummyText = str(temp[str(save.GetPlayersUsernames[i])].EquipmentOrder[0][0])
                if "Blank" != save.DummyText:
                    r = save.dummyActor[0]
                    temp = save.ItemDefinitionsGET
                    r.setCurrentFrame(floor(temp[save.DummyText].ID + 2))
                else:
                    save.dummyActor[0].setCurrentFrame(0)
                this._UIinventory12[floor(63
                  + 2 * save.DummyNumber5)][i] = new BitmapWrapper(new Bitmap(getImageForActor(save.dummyActor[0])))
                this._UIinventory12[floor(63 + 2 * save.DummyNumber5)][i].set_scaleY(2)
                this._UIinventory12[floor(63 + 2 * save.DummyNumber5)][i].set_scaleX(2)
            this.actor.setAnimation(str(save.DummyList[0]))
            this.actor.setCurrentFrame(floor(save.DummyList[1]))
        this._customEvent_Lab()
        attachImageToActor(this._UIinventory12[60], this.actor, 0, 0, 1)
        this._UIinventory12On[60] = 1
        this._TRIGGEREDtext = "f"
        this._customEvent_Lab()
        cache.DNSM.CalcTalentDN2 = 0
        for i in range(10):
            cache.DNSM.CalcTalentDN1 = i
            if save.Cooking[i][0] == 0:
                break
            for i in range(3):
                s = cache.DNSM
                s.CalcTalentDN2 = cache.DNSM.CalcTalentDN2
                  + save.Cooking[floor(cache.DNSM.CalcTalentDN1)][6
                  + i]
        s = cache.DNSM.LabMFbonuses
        s[114] = this._GenINFO[92][14 + len(CustomLists.LabMainBonus)]
            * floor((cache.DNSM.CalcTalentDN2 + 0.5) / 25)
    elif save.MenuType2 == 39 and this._UIinventory12On[60] == 1:
        if this._GenINFO[87] != -1:
            this._DN4 = 1
            if IsXYmouseWithinBounds(0, 783, 0, 540) == 0:
                this._DN4 = 0
            for index in range(len(CustomLists.LabMainBonus)):
                this._DN1 = CustomLists.LabMainBonus[index][1] - this._GenINFO[88]
                this._DN2 = CustomLists.LabMainBonus[index][2]
                if IsXYmouseWithinBounds(this._DN1 - 51, this._DN1 + 51, this._DN2 - 51, this._DN2 + 51) == 1:
                    this._DN4 = 57.29577951308402
                        * Math.atan2(
                            this._DN2
                            - save.Lab[0][floor(1 + 2 * this._GenINFO[87])], this._DN1
                            - (save.Lab[0][floor(2 * this._GenINFO[87])]
                              - this._GenINFO[88])
                        )
                    if this._DN4 > -135
                        and this._DN4 < -45
                        or this._DN4 > 45
                        and this._DN4 < 135:
                        save.Lab[0][floor(2 * this._GenINFO[87])] = max(10, this._GenINFO[88]
                          + min(getMouseX(), 771))
                        this._DN10 = 0
                        setXForImage(
                            this._UIinventory12[round(64
                              + this._DN10)][floor(this._GenINFO[87])],
                            round(Labb("Player", "X", this._GenINFO[87], 0)
                              - 33 + 22 * (1 - this._DN10)
                              - this._GenINFO[88])
                        )
                        this._DN10 = 1
                        setXForImage(
                            this._UIinventory12[round(64
                              + this._DN10)][floor(this._GenINFO[87])],
                            round(Labb("Player", "X", this._GenINFO[87], 0)
                              - 33 + 22 * (1 - this._DN10)
                              - this._GenINFO[88])
                        )
                    else:
                        save.Lab[0][floor(1 + 2
                          * this._GenINFO[87])] = min(440, max(85, getMouseY()))
                        this._DN10 = 0
                        setYForImage(
                            this._UIinventory12[round(64
                              + this._DN10)][floor(this._GenINFO[87])],
                            Labb("Player", "Y", this._GenINFO[87], 0)
                              - 43 + 36 * (1 - this._DN10)
                        )
                        this._DN10 = 1
                        setYForImage(
                            this._UIinventory12[round(64
                              + this._DN10)][floor(this._GenINFO[87])],
                            Labb("Player", "Y", this._GenINFO[87], 0)
                              - 43 + 36 * (1 - this._DN10)
                        )
                    this._TRIGGEREDtext = "d"
                    this._customEvent_Lab()
                    this._DN4 = 0
                    break
            if this._DN4 == 1:
                save.Lab[0][floor(2 * this._GenINFO[87])] = max(10, this._GenINFO[88]
                  + min(getMouseX(), 771))
                save.Lab[0][floor(1 + 2 * this._GenINFO[87])] = min(440, max(85, getMouseY()))
                this._DN10 = 0
                setXForImage(
                    this._UIinventory12[round(64
                      + this._DN10)][floor(this._GenINFO[87])],
                    round(Labb("Player", "X", this._GenINFO[87], 0)
                      - 33 + 22 * (1 - this._DN10)
                      - this._GenINFO[88])
                )
                setYForImage(
                    this._UIinventory12[round(64
                      + this._DN10)][floor(this._GenINFO[87])],
                    Labb("Player", "Y", this._GenINFO[87], 0)
                      - 43 + 36 * (1 - this._DN10)
                )
                this._DN10 = 1
                setXForImage(
                    this._UIinventory12[round(64
                      + this._DN10)][floor(this._GenINFO[87])],
                    round(Labb("Player", "X", this._GenINFO[87], 0)
                      - 33 + 22 * (1 - this._DN10)
                      - this._GenINFO[88])
                )
                setYForImage(
                    this._UIinventory12[round(64
                      + this._DN10)][floor(this._GenINFO[87])],
                    Labb("Player", "Y", this._GenINFO[87], 0)
                      - 43 + 36 * (1 - this._DN10)
                )
                this._TRIGGEREDtext = "d"
                this._customEvent_Lab()
        if abs(this._GenINFO[131]) > 0.5:
            this._GenINFO[88] = min(this._GenINFO[89], max(0, this._GenINFO[88]
              + this._GenINFO[131]))
            if this._GenINFO[131] > 0:
                this._GenINFO[131] = floor(this._GenINFO[131] / 1.075)
            else:
                this._GenINFO[131] = ceil(this._GenINFO[131] / 1.075)
        if this._GenINFO[90] != 0:
            this._GenINFO[88] = round(min(746, max(0, getMouseX() - 21))
              / 746 * this._GenINFO[89])
        if this._GenINFO[88] != this._GenINFO[91]:
            setXForImage(this._UIinventory12[68], round(9
              + this._GenINFO[88] / this._GenINFO[89]
              * 746))
            setXForImage(this._UIinventory12[61][1], round(this._GenINFO[88]
              / this._GenINFO[89] * -140))
            setXForImage(this._UIinventory12[61][0], round(this._GenINFO[88]
              / this._GenINFO[89] * -210))
            this._GenINFO[91] = this._GenINFO[88]
            setXForImage(this._UIinventory12[73][0], 0 - this._GenINFO[88])
            for i in range(len(save.GetPlayersUsernames)):
                this._DN9 = i
                this._DN10 = 0
                setXForImage(
                    this._UIinventory12[round(64 + this._DN10)][floor(this._DN9)],
                    round(Labb("Player", "X", this._DN9, 0)
                      - 33 + 22 * (1 - this._DN10)
                      - this._GenINFO[88])
                )
                this._DN10 = 1
                setXForImage(
                    this._UIinventory12[round(64 + this._DN10)][floor(this._DN9)],
                    round(Labb("Player", "X", this._DN9, 0)
                      - 33 + 22 * (1 - this._DN10)
                      - this._GenINFO[88])
                )
            for i in range(len(CustomLists.LabMainBonus)):
                this._DN10 = i
                setXForImage(
                    this._UIinventory12[69][floor(this._DN10)],
                    round(CustomLists.LabMainBonus[floor(this._DN10)][1]
                      - 38 - this._GenINFO[88])
                )
                setXForImage(
                    this._UIinventory12[70][floor(this._DN10)],
                    round(CustomLists.LabMainBonus[floor(this._DN10)][1]
                      - 38 + 6 - this._GenINFO[88])
                )
            for i in range(len(CustomLists.JewelDesc)):
                this._DN10 = i
                if this._UIinventory12On[72][floor(this._DN10)] == 1:
                    setXForImage(
                        this._UIinventory12[72][floor(this._DN10)],
                        CustomLists.JewelDesc[floor(this._DN10)][0]
                          - 34 + (0 - this._GenINFO[88])
                    )
            this._TRIGGEREDtext = "d"
            this._customEvent_Lab()
    elif save.MenuType2 != 39 and this._UIinventory12On[60] == 1:
        if this._GenINFO[111] == 1:
            save.DummyNumber4 = TalentCalc(-2)
            this._GenINFO[111] = 0
        if this._GenINFO[112] == 1:
            s = cache.DNSM
            s.StampBonuses_Map_Of_Val = new StringMap()
            this._GenINFO[112] = 0
        if this._GenINFO[113] == 1:
            t = Engine.engine
            save.DummyNumber4 = TalentCalc(-6)
            this._GenINFO[113] = 0
        for i in range(len(this._UIinventory12[87])):
            removeImage(this._UIinventory12[87][i])
            this._UIinventory12[87][i] = if this._GenINFO[92][i] == 1
                then addImgInst("TubeLight1.png")
                else addImgInst("TubeLight0.png")
            attachImageToActor(
                this._UIinventory12[87][i],
                save.OriginPixelActor[6],
                round(this._GenINFO[96] + -14
                  + -267 + CustomLists.LabMainBonus[i][1]
                  / (this._GenINFO[89] + 650)
                  * 255),
                floor(this._GenINFO[97] + -8
                  + CustomLists.LabMainBonus[i][2]
                  / 400 * 62), 1
            )
        this._TRIGGEREDtext = "a"
        this._customEvent_Lab()
        this._GenINFO[99] = -1
        save.DummyNumber4 = TalentCalc(-7)
        save.DummyNumber4 = TalentCalc(-4)
        i = TotalStats("calcEtcBonuses")
        save.DummyNumber3 = i
        this._DN1 = 0
        for i in range(len(this._GenINFO[92])):
            if this._GenINFO[92][i] == 1:
                this._DN1 += 1
        if this._DN1 > save.Tasks[0][3][4]:
            TaskProgress(3, 4, "total", this._DN1)
        StarSigns(0)
    if save.MenuType2 == 40 and this._UIinventory12On[90][0] == 0:
        save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
        save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
        this._TRIGGEREDtext = "cd"
        this._customEvent_Lab2()
    elif save.MenuType2 != 40 and this._UIinventory12On[90][0] == 1:
        this._TRIGGEREDtext = "c"
        this._customEvent_Lab2()
```

**Uses:** `IsXYmouseWithinBounds`, `Labb`, `StarSigns`, `TalentCalc`, `TaskProgress`, `TotalStats`, `_customEvent_Lab`, `_customEvent_Lab2`, `addImgInst`, `getAnimation`, `getCurrentFrame`, `push`, `setAnimation`, `setCurrentFrame`, `set_scaleX`, `set_scaleY`, `shout`  
**Reads:** `Cooking`, `CustomLists`, `DNSM`, `DummyList`, `DummyNumber3`, `DummyNumber4`, `DummyNumber5`, `DummyText`, `GetPlayersUsernames`, `ItemDefinitionsGET`, `Lab`, `MenuType2`, `OriginPixelActor`, `OtherPlayers`, `PixelHelperActor`, `PlayerDATABASE`, `Tasks`, `UserInfo`, `dummyActor`  

### _event_PetAbilityHotkey

**Inputs:** `e`

**Tables:** `PetGenes[*][2]`

```python
if this.wrapper.enabled
    and save.MenuType == 0
    and save.MenuType2 == 38
    and this._GenINFO[8] == 1
    and this._GenINFO[10] != -1
    and this._GenINFO[30] == 1
    and this._GenINFO[33] == 0:
    if PetStuff("TotalFriendlyEffect", "n", 0, 0) > 0:
        AddPetEffect("n", 999, -1)
    for r in range(len(this._GenINFO[26])):
        if this._GenINFO[26][r][2] == 25 and this._GenINFO[26][r][11] == 0:
            fadeImageTo(this._GenINFO[26][r][0], 0, 1, Easing.linear)
            this._GenINFO[26][r][11] = 1
    for r in range(6):
        if e.keyCode == 49 + r
            and this._GenINFO[22][r] != -1
            and this._GenINFO[21][r].ActorEvents_1._MonsterHPtot > 0
            and this._GenINFO[24][r] >= CustomLists.PetGenes[floor(save.PetsStored[floor(this._GenINFO[22][r])][1])][2]:
            this._TRIGGEREDtext = str(save.PetsStored[floor(this._GenINFO[22][r])][1])
            this._DNgene = r
            this._DLgene = save.PetsStored[floor(this._GenINFO[22][r])]
            this._customEvent_PetGeneAbility()
            this._GenINFO[24][r] = 0
            if r > 0
                and this._GenINFO[22][r - 1] != -1
                and save.PetsStored[floor(this._GenINFO[22][r - 1])][1] == 7:
                this._GenINFO[24][r] = 0.3
                    * CustomLists.PetGenes[floor(save.PetsStored[floor(this._GenINFO[22][r])][1])][2]
            if this._UIinventory12On[20][r] == 1:
                removeImage(this._UIinventory12[20][r])
                this._UIinventory12On[20][r] = 0
            this._UIinventory12[20][r] = addImgInst("GeneOver"
              + save.PetsStored[floor(this._GenINFO[22][r])][1]
              + ".png")
            attachImageToActor(this._UIinventory12[20][r], this.actor, 45
              + 67 * r, 427, 1)
            this._UIinventory12On[20][r] = 1
```

**Uses:** `AddPetEffect`, `PetStuff`, `_customEvent_PetGeneAbility`, `addImgInst`  
**Reads:** `CustomLists`, `MenuType`, `MenuType2`, `PetsStored`  

### _event_PetDeploying

**Inputs:** `e`

**Tables:** `PetGenes[*][2]`, `RANDOlist[76]`, `TerritoryInfo[*][*]`, `TerritoryInfo[*][3]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 38 and this._GenINFO[8] == 1 and this._UIinventory12On[0] == 0:
        this._GenINFO[21][0].disableActorDrawing()
        this._GenINFO[21][1].disableActorDrawing()
        this._GenINFO[21][2].disableActorDrawing()
        this._GenINFO[21][3].disableActorDrawing()
        this._GenINFO[21][4].disableActorDrawing()
        this._GenINFO[21][5].disableActorDrawing()
        this._GenINFO[21][6].disableActorDrawing()
        this._GenINFO[21][7].disableActorDrawing()
        this._GenINFO[21][8].disableActorDrawing()
        this._GenINFO[21][9].disableActorDrawing()
        this._GenINFO[21][10].disableActorDrawing()
        if this._GenINFO[128] == 0:
            this._GenINFO[22][0] = -1
            this._GenINFO[23][0] = -1
        if this._GenINFO[128] == 0:
            this._GenINFO[22][1] = -1
            this._GenINFO[23][1] = -1
        if this._GenINFO[128] == 0:
            this._GenINFO[22][2] = -1
            this._GenINFO[23][2] = -1
        if this._GenINFO[128] == 0:
            this._GenINFO[22][3] = -1
            this._GenINFO[23][3] = -1
        if this._GenINFO[128] == 0:
            this._GenINFO[22][4] = -1
            this._GenINFO[23][4] = -1
        if this._GenINFO[128] == 0:
            this._GenINFO[22][5] = -1
            this._GenINFO[23][5] = -1
        this._TRIGGEREDtext = "bcd"
        this._customEvent_PetDeploying()
    elif save.MenuType2 == 38
        and this._GenINFO[8] == 1
        and this._UIinventory12On[0] == 1:
        if this._GenINFO[10] != -1:
            if PetStuff("TotalFriendlyEffect", "e", 0, 0) == 0:
                e = 0
                this._GenINFO[29] = 0
                while e < len(this._GenINFO[26]):
                    s = e++
                    this._DN8 = s - this._GenINFO[29]
                    this._TRIGGEREDtext = "d"
                    this._customEvent_BulletMove()
                    if this._GenINFO[26][floor(this._DN8)][5] != 0:
                        this._GenINFO[26][floor(this._DN8)][3] += this._GenINFO[26][floor(this._DN8)][5]
                        setXForImage(this._GenINFO[26][floor(this._DN8)][0], this._GenINFO[26][floor(this._DN8)][3])
                        this._TRIGGEREDtext = "a"
                        this._customEvent_BulletMove()
                    if this._GenINFO[26][floor(this._DN8)][6] != 0:
                        if this._GenINFO[26][floor(this._DN8)][9] != -1:
                            this._GenINFO[26][floor(this._DN8)][4] += this._GenINFO[26][floor(this._DN8)][6]
                            setYForImage(this._GenINFO[26][floor(this._DN8)][0], this._GenINFO[26][floor(this._DN8)][4])
                            this._TRIGGEREDtext = "b"
                            this._customEvent_BulletMove()
                        else:
                            this._GenINFO[26][floor(this._DN8)][4] = 365
                              - Math.sin((this._GenINFO[26][floor(this._DN8)][11]
                              - this._GenINFO[26][floor(this._DN8)][3])
                              / (this._GenINFO[26][floor(this._DN8)][11]
                              - (64 + 67 * this._GenINFO[26][floor(this._DN8)][10]))
                              * 3.1415926535897003)
                              * (65 + (this._GenINFO[26][floor(this._DN8)][11]
                              - (64 + 67 * this._GenINFO[26][floor(this._DN8)][10]))
                              / 300 * 120)
                            setYForImage(this._GenINFO[26][floor(this._DN8)][0], this._GenINFO[26][floor(this._DN8)][4])
                            if this._GenINFO[26][floor(this._DN8)][3] <= 64 + 67 * this._GenINFO[26][floor(this._DN8)][10]:
                                this._GenINFO[26][floor(this._DN8)][7] = 99
                    if this._GenINFO[26][floor(this._DN8)][9] != -1:
                        if this._GenINFO[26][floor(this._DN8)][7] == 0:
                            if this._GenINFO[26][floor(this._DN8)][3] > 455
                                and this._GenINFO[26][floor(this._DN8)][4] > 290:
                                this._DN9 = 0
                                for index in range(5):
                                    if not (this._GenINFO[21][6 + index].ActorEvents_1._MonsterHPtot <= 0):
                                        break
                                    this._DN9 = 1 + index
                                this._TRIGGEREDtext = "c"
                                this._customEvent_BulletMove()
                                this._DN3 = 0
                                for index2 in range(5):
                                    if not str(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][8 + 4 * index2]).startswith("Mob"):
                                        this._DN3 += 1
                                if this._DN9 >= this._DN3:
                                    if this._GenINFO[26][floor(this._DN8)][10] != 69.9:
                                        removeImage(this._GenINFO[26][floor(this._DN8)][0])
                                    this._GenINFO[26].splice(floor(this._DN8), 1)
                                    this._GenINFO[29] += 1
                                else:
                                    this._DN10 = -35 + (this._GenINFO[25][floor(2
                                      * (this._DN3 - 1))]
                                      + this._DN9 * this._GenINFO[25][floor(2
                                      * (this._DN3 - 1) + 1)]
                                      + PetStuff("Xoffset_PetDisplay", this._GenINFO[21][floor(this._DN9
                                      + 6)].ActorEvents_1._MonsterType, 0, 0))
                                    if this._GenINFO[26][floor(this._DN8)][3] > this._DN10:
                                        this._TRIGGEREDtext = "e"
                                        this._customEvent_BulletMove()
                                        if this._GenINFO[26][floor(this._DN8)][2] == 13:
                                            AddPetEffect("b", 9999, 1)
                                        if randomFloat() > 0.2
                                            and this._GenINFO[26][floor(this._DN8)][2] == 8:
                                            this._GenINFO[26][floor(this._DN8)][5] = -1.3
                                              * this._GenINFO[26][floor(this._DN8)][5]
                                            this._GenINFO[26][floor(this._DN8)][7] = 1
                                        else:
                                            if len(this._GenINFO[26][floor(this._DN8)]) > 10
                                                and this._GenINFO[26][floor(this._DN8)][10] != 69.9:
                                                removeImage(this._GenINFO[26][floor(this._DN8)][0])
                                            this._GenINFO[26].splice(floor(this._DN8), 1)
                                            this._GenINFO[29] += 1
                        elif this._GenINFO[26][floor(this._DN8)][7] == 69:
                            if this._GenINFO[26][floor(this._DN8)][10] != 69.9:
                                removeImage(this._GenINFO[26][floor(this._DN8)][0])
                            this._GenINFO[26].splice(floor(this._DN8), 1)
                            this._GenINFO[29] += 1
                    elif this._GenINFO[26][floor(this._DN8)][7] == 99:
                        if this._GenINFO[21][floor(this._GenINFO[26][floor(this._DN8)][10])].ActorEvents_1._MonsterHPtot > 0:
                            this._DN7 = 1
                            for index3 in range(floor(this._DN7)):
                                this._DL1 = []
                                this._DL1.push(this._GenINFO[26][floor(this._DN8)][1])
                                if randomFloat() < 0.1
                                    and PetStuff("TotalFriendlyEffect", "o", 0, 0) == 0:
                                    this._DL1.push(1.75)
                                else:
                                    this._DL1.push(1)
                                this._DNsafe = 0
                                m = len(this._GenINFO[26])
                                for index4 in range(m):
                                    if this._GenINFO[26][index4][2] == 2
                                        and DistanceEqn(this._GenINFO[26][floor(this._DN8)][3], 0, this._GenINFO[26][index4][3], 0) < 55
                                        and randomFloat() < 0.85:
                                        this._DNsafe = 1
                                if 100 * randomFloat() < PetStuff("BlockChance", "0", index3, 0)
                                    or this._DNsafe == 1:
                                    this._DL1[1] = 0
                                    for index5 in range(6):
                                        if this._GenINFO[22][index5] != -1
                                            and save.PetsStored[floor(this._GenINFO[22][index5])][1] == 19:
                                            AddPetEffect("h", 9999, 1)
                                            break
                                elif this._GenINFO[26][floor(this._DN8)][13] == 14:
                                    this._DL1[1] = 0.324
                                elif this._GenINFO[26][floor(this._DN8)][13] == 4:
                                    this._DL1[1] = 5
                                if this._DL1[1] != 0.324:
                                    o = this._GenINFO[21]
                                    m = floor(this._GenINFO[26][floor(this._DN8)][10])
                                    o[m].ActorEvents_1._MonsterHPtot = max(0, (this._GenINFO[21][floor(this._GenINFO[26][floor(this._DN8)][10])].ActorEvents_1._MonsterHPtot
                                      - ceil(this._GenINFO[26][floor(this._DN8)][1] * this._DL1[1])))
                                    this._DL1[0] = ceil(this._DL1[0] * this._DL1[1])
                                this._DL1.push(index3)
                                if this._DN7 == 1:
                                    this._DL1.push(1)
                                else:
                                    this._DL1.push(0)
                                this._DL1.push(64 + 67
                                  * this._GenINFO[26][floor(this._DN8)][10])
                                this._DL1.push(320)
                                if this._DL1[1] != 0:
                                    this._TRIGGEREDtext = str(this._GenINFO[26][floor(this._DN8)][13])
                                    this._customEvent_EnemyHIT()
                                if this._DL1[0] != -32:
                                    this._TRIGGEREDtext = "d"
                                    this._customEvent_PetDeploying2()
                        removeImage(this._GenINFO[26][floor(this._DN8)][0])
                        this._GenINFO[26].splice(floor(this._DN8), 1)
                        this._GenINFO[29] += 1
            if PetStuff("TotalFriendlyEffect", "e", 0, 0) == 0:
                if save.MenuType2 == 38
                    and this._UIinventory12On[0] == 1
                    and this._GenINFO[10] != -1:
                    this._GenINFO[28] = 0
                    for index6 in range(len(this._GenINFO[27])):
                        this._DN1 = index6 - this._GenINFO[28]
                        if this._GenINFO[27][floor(this._DN1)][10] < 0:
                            if this._GenINFO[27][floor(this._DN1)][11] == 1:
                                for index7 in range(8):
                                    setYForImage(
                                        this._GenINFO[27][floor(this._DN1)][index7],
                                        this._GenINFO[27][floor(this._DN1)][index7].get_y()
                                          / Engine.SCALE - 1
                                    )
                            this._GenINFO[27][floor(this._DN1)][10] = 4
                        else:
                            this._GenINFO[27][floor(this._DN1)][10] -= 1
                        this._GenINFO[27][floor(this._DN1)][9] -= 0.013
                        if this._GenINFO[27][floor(this._DN1)][9] < 0:
                            this._GenINFO[27][floor(this._DN1)][9] = 101.1
                            if this._GenINFO[27][floor(this._DN1)][11] == 1:
                                this._GenINFO[27][floor(this._DN1)][0].set_alpha(1)
                                this._GenINFO[27][floor(this._DN1)][1].set_alpha(1)
                                this._GenINFO[27][floor(this._DN1)][2].set_alpha(1)
                                this._GenINFO[27][floor(this._DN1)][3].set_alpha(1)
                                this._GenINFO[27][floor(this._DN1)][4].set_alpha(1)
                                this._GenINFO[27][floor(this._DN1)][5].set_alpha(1)
                                this._GenINFO[27][floor(this._DN1)][6].set_alpha(1)
                                this._GenINFO[27][floor(this._DN1)][7].set_alpha(1)
                        elif this._GenINFO[27][floor(this._DN1)][9] > 99
                            and this._GenINFO[27][floor(this._DN1)][9] < 100:
                            if this._GenINFO[27][floor(this._DN1)][11] == 1:
                                fadeImageTo(this._GenINFO[27][floor(this._DN1)][0], 0, 0.2, Easing.linear)
                                fadeImageTo(this._GenINFO[27][floor(this._DN1)][1], 0, 0.2, Easing.linear)
                                fadeImageTo(this._GenINFO[27][floor(this._DN1)][2], 0, 0.2, Easing.linear)
                                fadeImageTo(this._GenINFO[27][floor(this._DN1)][3], 0, 0.2, Easing.linear)
                                fadeImageTo(this._GenINFO[27][floor(this._DN1)][4], 0, 0.2, Easing.linear)
                                fadeImageTo(this._GenINFO[27][floor(this._DN1)][5], 0, 0.2, Easing.linear)
                                fadeImageTo(this._GenINFO[27][floor(this._DN1)][6], 0, 0.2, Easing.linear)
                                fadeImageTo(this._GenINFO[27][floor(this._DN1)][7], 0, 0.2, Easing.linear)
                            this._GenINFO[27][floor(this._DN1)][9] = 50.4
                        elif this._GenINFO[27][floor(this._DN1)][9] > 49
                            and this._GenINFO[27][floor(this._DN1)][9] < 50:
                            for index8 in range(8):
                                if this._GenINFO[27][floor(this._DN1)][11] == 1:
                                    removeImage(this._GenINFO[27][floor(this._DN1)][index8])
                            this._GenINFO[27].splice(floor(this._DN1), 1)
                            this._GenINFO[28] += 1
            else:
                for s in range(5):
                    if not str(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][8 + 4 * s]).startswith("Mob"):
                        this._GenINFO[21][s + 6].setCurrentFrame(0)
                for s in range(len(this._GenINFO[26])):
                    this._GenINFO[26][s][0].set_rotation(0)
            if this._GenINFO[30] == 1 and this._GenINFO[33] == 0:
                e = 0
                while e < 6:
                    s = e++
                    this._DN6 = s
                    if this._UIinventory12On[19][s] == 1
                        and this._GenINFO[21][s].ActorEvents_1._MonsterHPtot > 0:
                        PetsStored_entry2 = save.PetsStored[floor(this._GenINFO[22][s])][1]
                        entry_entry = str(PetsStored_entry2)
                        if this._GenINFO[24][s] < CustomLists.PetGenes[floor(PetsStored_entry2)][2]:
                            this._DNsafe = PetsStored_entry2
                            if not (this._DNsafe == 15
                                or this._DNsafe == 18
                                or this._DNsafe == 999
                                or this._DNsafe == 16
                                and PetStuff("TotalFriendlyEffect", "e", 0, 0) != 0):
                                this._GenINFO[24][s] += 0.016666666666666666
                                    * PetStuff("GeneFillRate", "0", s, 0)
                                    * (1 + 2 * PetStuff("TotalFriendlyEffect", "c", 0, 0)
                                      / 100)
                            i = this._GenINFO[40]
                            r = entry_entry
                            if r in i:
                                i = this._GenINFO[24]
                                o = this._GenINFO[24][s]
                                r = this._GenINFO[40]
                                i[s] = o + r[entry_entry]
                            if this._GenINFO[24][s] >= CustomLists.PetGenes[floor(PetsStored_entry2)][2]:
                                this._DN1 = 20
                                if this._UIinventory12On[floor(this._DN1)][s] == 1:
                                    removeImage(this._UIinventory12[floor(this._DN1)][s])
                                    this._UIinventory12On[floor(this._DN1)][s] = 0
                                this._UIinventory12[20][s] = addImgInst("GeneReady"
                                  + PetsStored_entry2
                                  + ".png")
                                attachImageToActor(this._UIinventory12[20][s], this.actor, 45
                                  + 67 * s, 427, 1)
                                this._UIinventory12On[20][s] = 1
                        this._GenINFO[32][s] += 0.016666666666666666
                          * (1 + 35 * pow(PetStuff("TotalFriendlyEffect", "f", 0, 0), 0.8)
                          / 100)
                        if this._GenINFO[32][s] >= PetStuff("BasicAttackCDreq", "0", s, 0):
                            this._DN7 = 0
                            this._GenINFO[32][s] = 0
                            for index9 in range(6):
                                if this._GenINFO[22][index9] != -1
                                    and randomFloat() < 0.25
                                    and save.PetsStored[floor(this._GenINFO[22][index9])][1] == 32:
                                    this._DN7 = 1
                                    break
                            if this._DN7 == 1:
                                this._GenINFO[32][s] = 0.94
                                  * PetStuff("BasicAttackCDreq", "0", s, 0)
                            this._DN7 = 0
                            for index10 in range(3):
                                if this._DN6 + (index10 - 1) >= 0
                                    and this._DN6 + (index10 - 1) < 6
                                    and this._GenINFO[22][floor(this._DN6 + (index10 - 1))] != -1
                                    and this._GenINFO[21][floor(this._DN6 + (index10 - 1))].ActorEvents_1._MonsterHPtot > 0
                                    and save.PetsStored[floor(this._GenINFO[22][floor(this._DN6 + (index10 - 1))])][1] == 30:
                                    this._DN7 = 1
                            if this._DN7 == 1:
                                this._DNgene = s
                                this._TRIGGEREDtext = "30b"
                                this._customEvent_PetGeneAbility()
                            elif PetsStored_entry2 == 11:
                                this._DNgene = s
                                this._TRIGGEREDtext = "11b"
                                this._customEvent_PetGeneAbility()
                            elif PetStuff("TotalFriendlyEffect", "p", 0, 0) >= 1
                                and randomFloat() < 0.3
                                and entry_entry in CustomLists.RANDOlist[76]:
                                this._TRIGGEREDtext = entry_entry
                                this._DNgene = s
                                this._DLgene = save.PetsStored[floor(this._GenINFO[22][s])]
                                this._customEvent_PetGeneAbility()
                            else:
                                this._DL2 = []
                                this._DL2.push(addImgInst("PetBullet0.png"))
                                this._DL2.push(PetStuff("TotalDMG", "Basic", s, 0))
                                this._DL2.push(0)
                                this._DL2.push(52 + 67 * s)
                                this._DL2.push(296 + 5 * s)
                                if PetStuff("TotalFriendlyEffect", "e", 0, 0) != 0:
                                    this._DL2[3] += randomInt(15, 40)
                                      * pow(-1, randomInt(1, 2))
                                    this._DL2[4] += randomInt(15, 40)
                                      * pow(-1, randomInt(1, 2))
                                this._DL2[4] = min(400, max(300, this._DL2[4]))
                                this._DL2.push(1.3)
                                this._DL2.push(0)
                                this._DL2.push(0)
                                this._DL2.push(0)
                                this._DL2.push(s)
                                if this._GenINFO[126] == 1:
                                    this._DL2.push(69.9)
                                else:
                                    this._DL2.push(0)
                                this._DL2.push(0)
                                this._DL2.push(this._GenINFO[37])
                                this._GenINFO[37] = round(this._GenINFO[37] + 1)
                                AdjustImgInst("width", this._DL2[0], 200)
                                AdjustImgInst("height", this._DL2[0], 200)
                                if this._GenINFO[126] == 0:
                                    attachImageToActor(
                                        this._DL2[0],
                                        save.OriginPixelActor[7], floor(this._DL2[3]), floor(this._DL2[4]), 1
                                    )
                                this._GenINFO[26].push(this._DL2)
                this._GenINFO[40] = new StringMap()
                if PetStuff("TotalFriendlyEffect", "e", 0, 0) == 0:
                    e = 0
                    while e < 5:
                        if (s = e++) == 1
                            and "Mob2" == CustomLists.TerritoryInfo[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[10])][8 + 4 * s]
                            or this._GenINFO[21][6 + s].ActorEvents_1._MonsterHPtot > 0
                            and not str(CustomLists.TerritoryInfo[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[10])][8 + 4 * s]).startswith("Mob"):
                            this._GenINFO[36][s] += 0.016666666666666666
                            if this._GenINFO[36][s] >= 7 - 0.2 * floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0) / 4):
                                this._DNsafe = 0
                                this._GenINFO[36][s] = 0
                                if this._GenINFO[10] == 14.5:
                                    for index11 in range(5):
                                        if randomFloat() < pow(0.7, index11 + 1) / 3.5
                                            and this._GenINFO[66] > 2 + 1.25 * pow(2.5, index11 + 1):
                                            this._DNsafe = index11
                                              + 1 + 9 * floor((index11 + 95) / 100)
                                else:
                                    for index12 in range(5):
                                        if randomFloat() < pow(0.7, index12 + 1) / 3.5
                                            and Breeding("TerritoryID", "0", this._GenINFO[10], 0) > (index12 + 1) * (3 + index12):
                                            this._DNsafe = index12
                                              + 1 + 9 * floor((index12 + 95) / 100)
                                if CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][11 + 4 * s] == 100:
                                    this._DNsafe = 14
                                this._DL2 = []
                                this._DL2.push(addImgInst("PetBullet3.png"))
                                if this._GenINFO[10] == 14.5:
                                    this._DL2.push((3 + (2
                                      * this._GenINFO[66]
                                      + pow(this._GenINFO[66], 1.7)))
                                      * pow(1.015 + 0.002
                                      * floor(this._GenINFO[66]
                                      / 20), this._GenINFO[66]))
                                else:
                                    this._DL2.push(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", this._GenINFO[10], 0))][3])
                                this._DL2[1] *= randomFloatBetween(0.7, 1.3)
                                this._DL2.push(3)
                                if this._GenINFO[21][6 + s].getX() + 25 < 450:
                                    this._DL2.push(564)
                                else:
                                    this._DL2.push(this._GenINFO[21][6 + s].getX() + 25)
                                this._DL2.push(365)
                                this._DL2.push(0.17 * this._DNsafe - 1.4)
                                this._DL2.push(1)
                                this._DL2.push(0)
                                this._DL2.push(0)
                                this._DL2.push(-1)
                                this._DL2.push(0)
                                for index13 in range(6):
                                    if this._GenINFO[21][5 - index13].ActorEvents_1._MonsterHPtot > 0
                                        and this._GenINFO[22][5 - index13] != -1:
                                        this._DL2[10] = 5 - index13
                                        break
                                if this._DNsafe == 14:
                                    this._DL2[10] = (this._GenINFO[21][6
                                      + s].getX() + -55)
                                      / 67
                                    this._DL2[5] = -0.05
                                this._DL2.push(this._DL2[3])
                                this._DL2.push(this._GenINFO[37])
                                this._GenINFO[37] = round(this._GenINFO[37] + 1)
                                this._DL2.push(this._DNsafe)
                                this._DL2.push(6 + s)
                                this._DL2[0] = addImgInst("PetBullet"
                                  + (this._DL2[13] + 2)
                                  + ".png")
                                GrowImgInstREAL(this._DL2[0], 1, 1, 1, "OriginCentered")
                                AdjustImgInst("width", this._DL2[0], 200)
                                AdjustImgInst("height", this._DL2[0], 200)
                                attachImageToActor(
                                    this._DL2[0],
                                    save.OriginPixelActor[7], floor(this._DL2[3]), floor(this._DL2[4]), 1
                                )
                                if this._GenINFO[126] == 0:
                                    spinImageBy(this._DL2[0], -72000, 100, Easing.linear)
                                this._GenINFO[26].push(this._DL2)
    elif (save.MenuType2 != 38 or this._GenINFO[8] != 1)
        and this._UIinventory12On[0] == 1:
        this._GenINFO[10] = -1
        this._GenINFO[21][0].disableActorDrawing()
        this._GenINFO[21][1].disableActorDrawing()
        this._GenINFO[21][2].disableActorDrawing()
        this._GenINFO[21][3].disableActorDrawing()
        this._GenINFO[21][4].disableActorDrawing()
        this._GenINFO[21][5].disableActorDrawing()
        this._GenINFO[21][6].disableActorDrawing()
        this._GenINFO[21][7].disableActorDrawing()
        this._GenINFO[21][8].disableActorDrawing()
        this._GenINFO[21][9].disableActorDrawing()
        this._GenINFO[21][10].disableActorDrawing()
        this._GenINFO[21][11].disableActorDrawing()
        this._TRIGGEREDtext = "a"
        this._customEvent_PetDeploying()
        for s in range(len(this._GenINFO[26])):
            if this._GenINFO[26][s][10] != 69.9:
                removeImage(this._GenINFO[26][s][0])
        e = 0
        while e < len(this._GenINFO[26]):
            e += 1
            this._GenINFO[26].splice(0, 1)
        for s in range(len(this._GenINFO[27])):
            this._DN1 = s
            if this._GenINFO[27][floor(this._DN1)][11] == 1:
                removeImage(this._GenINFO[27][floor(this._DN1)][0])
                removeImage(this._GenINFO[27][floor(this._DN1)][1])
                removeImage(this._GenINFO[27][floor(this._DN1)][2])
                removeImage(this._GenINFO[27][floor(this._DN1)][3])
                removeImage(this._GenINFO[27][floor(this._DN1)][4])
                removeImage(this._GenINFO[27][floor(this._DN1)][5])
                removeImage(this._GenINFO[27][floor(this._DN1)][6])
                removeImage(this._GenINFO[27][floor(this._DN1)][7])
        e = 0
        while e < len(this._GenINFO[27]):
            e += 1
            this._GenINFO[27].splice(0, 1)
    if save.NONdummies[0] != this._GenINFO[14]:
        this._customEvent_MouseScrolling12()
```

**Uses:** `AddPetEffect`, `AdjustImgInst`, `Breeding`, `DistanceEqn`, `GrowImgInstREAL`, `PetStuff`, `_customEvent_BulletMove`, `_customEvent_EnemyHIT`, `_customEvent_MouseScrolling12`, `_customEvent_PetDeploying`, `_customEvent_PetDeploying2`, `_customEvent_PetGeneAbility`, `addImgInst`, `disableActorDrawing`, `getX`, `get_y`, `push`, `setCurrentFrame`, `set_alpha`, `set_rotation`, `splice`  
**Reads:** `CustomLists`, `MenuType2`, `NONdummies`, `OriginPixelActor`, `PetsStored`, `PixelHelperActor`  

### _event_Released

**Tables:** `PetGenes[*][2]`, `TerritoryInfo[14]`

```python
if this.wrapper.enabled and save.MenuType == 0 and save.MenuType2 == 38:
    if IsXYmouseWithinBounds(22, 374, 0, 62) == 1:
        if this._GenINFO[50] == 0:
            this._GenINFO[34] = 0
            this._GenINFO[44] = -1
            this._GenINFO[46] = -1
            this._GenINFO[62] = 0
            this._GenINFO[8] = min(floor((getMouseX() - 22) / 88), 3)
            if this._GenINFO[8] == 1:
                UnlockHint(3, 4)
    elif IsXYmouseWithinBounds(865, 960, 0, 62) == 1:
        save.MenuType2 = 0
    elif this._GenINFO[8] == 1:
        this._GenINFO[6] = 0
        this._GenINFO[7] = 0
        runLater(250, this.actor):
            this._GenINFO[31] = 0
        if IsXYmouseWithinBounds(880, 916, 66, 99) == 1
            and this._GenINFO[50] == 0
            and this._GenINFO[31] == 0:
            this._GenINFO[34] = 0
            this._GenINFO[44] = -1
            this._GenINFO[46] = -1
            this._GenINFO[8] = 3
            this._GenINFO[62] = 1
        if this._GenINFO[15] != 0:
            this._DN2 = 0
            this._DN1 = 0
            if IsXYmouseWithinBounds(711, 919, 101, 465) == 1:
                this._DN1 = 2
                this._DN2 = 3
                    * this._GenINFO[2] + floor((getMouseX() - 711) / 72) + 3
                    * floor((getMouseY() - 101) / 75)
            if this._GenINFO[0] == 0:
                if IsXYmouseWithinBounds(35, 663, 108, 313) == 1:
                    this._DN1 = 1
                    this._DN2 = floor((getMouseX() - 35) / 72) + 9
                        * floor((getMouseY() - 108) / 75)
                    if this._DN2 >= this._GenINFO[20]:
                        this._DN2 = 0
                        this._DN1 = 0
                    elif save.PetsStored[floor(this._GenINFO[16])][1] != 4
                        and save.PetsStored[floor(this._GenINFO[16])][1] != 5
                        and this._GenINFO[15] == 2:
                        save.PopupType = 149
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40),
                            getMouseX(),
                            getMouseY(), 0
                        )
                        this._DN2 = 0
                        this._DN1 = 0
                elif IsXYmouseWithinBounds(35, 314, 383, 449) == 1:
                    this._DN1 = 1
                    this._DN2 = 27 + floor((getMouseX() - 35) / 72)
            elif this._GenINFO[0] == 1:
                if IsXYmouseWithinBounds(35, 663, 68, 202) == 1:
                    this._DN1 = 1
                    this._DN2 = 9 + (
                        floor((getMouseX() - 35) / 72) + 9
                        * floor((getMouseY() - 68) / 75)
                    )
                    if this._DN2 >= this._GenINFO[20]:
                        this._DN2 = 0
                        this._DN1 = 0
                elif IsXYmouseWithinBounds(35, 314, 252, 318) == 1:
                    this._DN1 = 1
                    this._DN2 = 27 + floor((getMouseX() - 35) / 72)
                elif IsXYmouseWithinBounds(35, 314, 383, 449) == 1:
                    this._DN1 = 1
                    this._DN2 = 31 + floor((getMouseX() - 35) / 72)
            elif IsXYmouseWithinBounds(35, 314, 119, 185) == 1:
                this._DN1 = 1
                this._DN2 = 27 + 4 * (this._GenINFO[0] - 2)
                  + floor((getMouseX() - 35) / 72)
            elif IsXYmouseWithinBounds(35, 314, 252, 318) == 1:
                this._DN1 = 1
                this._DN2 = 31 + 4 * (this._GenINFO[0] - 2)
                  + floor((getMouseX() - 35) / 72)
            elif IsXYmouseWithinBounds(35, 314, 383, 449) == 1:
                this._DN1 = 1
                this._DN2 = 35 + 4 * (this._GenINFO[0] - 2)
                  + floor((getMouseX() - 35) / 72)
            this._DN10 = 1
            if IsXYmouseWithinBounds(35, 314, 383, 449) == 1
                and this._GenINFO[10] == -1:
                if this._GenINFO[0] == 0:
                    if this._GenINFO[19] < 1:
                        this._DN10 = 0
                elif this._GenINFO[0] == 1:
                    if this._GenINFO[19] < 2:
                        this._DN10 = 0
                elif this._GenINFO[19] < round(this._GenINFO[0] + 1):
                    this._DN10 = 0
            if this._DN1 == 2 and this._DN2 in this._GenINFO[22]:
                this._DN10 = 0
            if this._GenINFO[30] == 0 and this._DN10 == 1:
                if this._DN1 == 2
                    and this._GenINFO[16] not in this._GenINFO[22]
                    or this._GenINFO[10] == -1:
                    if this._DN1 != 0:
                        if this._GenINFO[15] == 1:
                            this._DL2 = save.Pets[floor(this._GenINFO[16])]
                        elif this._GenINFO[15] == 2:
                            this._DL2 = save.PetsStored[floor(this._GenINFO[16])]
                        if this._DN1 == 1:
                            if this._GenINFO[15] == 1:
                                save.Pets[floor(this._GenINFO[16])] = save.Pets[floor(this._DN2)]
                            elif this._GenINFO[15] == 2:
                                save.PetsStored[floor(this._GenINFO[16])] = save.Pets[floor(this._DN2)]
                            save.Pets[floor(this._DN2)] = this._DL2
                        elif this._DN1 == 2:
                            if this._GenINFO[15] == 1:
                                save.Pets[floor(this._GenINFO[16])] = save.PetsStored[floor(this._DN2)]
                            elif this._GenINFO[15] == 2:
                                save.PetsStored[floor(this._GenINFO[16])] = save.PetsStored[floor(this._DN2)]
                            save.PetsStored[floor(this._DN2)] = this._DL2
                        this._DL2 = []
                        for index in range(floor(this._GenINFO[19])):
                            this._DN1 = index
                            for index2 in range(4):
                                if save.Pets[floor(index2 + (27 + 4 * this._DN1))][1] == 27:
                                    if this._GenINFO[122][floor(this._DN1)] == 0:
                                        for index3 in range(3):
                                            save.Territory[floor(this._DN1)][3
                                              + 2 * index3] = "Blank"
                                            save.Territory[floor(this._DN1)][4
                                              + 2 * index3] = 0
                                            save.Territory[floor(this._DN1)][0] = 0
                                            save.Territory[floor(this._DN1)][1] = 0
                                    this._GenINFO[122][floor(this._DN1)] = 1
                                    break
                                if index2 == 3:
                                    this._GenINFO[122][floor(this._DN1)] = 0
                        this._TRIGGEREDtext = "c"
                        if this._GenINFO[10] == -1:
                            this._TRIGGEREDtext += "de"
                        this._customEvent_PetDeploying()
                    this._TRIGGEREDtext = "g"
                    this._customEvent_PetDeploying()
                else:
                    for r in range(6):
                        if IsXYmouseWithinBounds(34 + 67 * r, 101 + 67 * r, 343, 443) == 1
                            and not (6 - r > Breeding("PetBattleSlots", "0", 0, 0)):
                            this._DN7 = 0
                            for index4 in range(6):
                                if this._GenINFO[22][index4] != -1
                                    and save.PetsStored[floor(this._GenINFO[22][index4])][0] == save.PetsStored[floor(this._GenINFO[16])][0]:
                                    this._DN7 = 1
                            if this._GenINFO[16] in this._GenINFO[22]:
                                this._DN7 = 0
                            if this._DN7 != 1:
                                if this._GenINFO[22][r] == this._GenINFO[16]:
                                    this._GenINFO[22][r] = -1
                                else:
                                    if this._GenINFO[16] in this._GenINFO[22]:
                                        if this._GenINFO[22][r] != -1
                                            and this._GenINFO[22][r] != this._GenINFO[16]:
                                            this._DNsafe = this._GenINFO[22].indexOf(this._GenINFO[16])
                                            this._GenINFO[22][this._GenINFO[22].indexOf(this._GenINFO[16])] = this._GenINFO[22][r]
                                            this._GenINFO[24][floor(this._DNsafe)] = PetStuff("StartingGeneFill", "0", save.PetsStored[floor(this._GenINFO[22][floor(this._DNsafe)])][1], 0)
                                              / 100
                                                * CustomLists.PetGenes[floor(save.PetsStored[floor(this._GenINFO[22][floor(this._DNsafe)])][1])][2]
                                        else:
                                            this._GenINFO[22][this._GenINFO[22].indexOf(this._GenINFO[16])] = -1
                                    this._GenINFO[22][r] = this._GenINFO[16]
                                if this._GenINFO[22][r] != -1:
                                    this._GenINFO[24][r] = PetStuff("StartingGeneFill", "0", save.PetsStored[floor(this._GenINFO[22][r])][1], 0)
                                      / 100
                                        * CustomLists.PetGenes[floor(save.PetsStored[floor(this._GenINFO[22][r])][1])][2]
                                this._GenINFO[32][r] = 0.32 * r
                                this._TRIGGEREDtext = "ab"
                                this._customEvent_PetDeploying2()
                                this._TRIGGEREDtext = "g"
                                this._customEvent_PetDeploying()
                                break
                            save.PopupType = 147
                            save.DummyNumber = 0
                            createRecycledActor(
                                getActorType(40),
                                getMouseX(),
                                getMouseY(), 0
                            )
                    for r in range(6):
                        if this._GenINFO[22][r] != -1:
                            this._DNsafe = r
                            this._GenINFO[24][floor(this._DNsafe)] = PetStuff("StartingGeneFill", "0", save.PetsStored[floor(this._GenINFO[22][floor(this._DNsafe)])][1], 0)
                              / 100
                                * CustomLists.PetGenes[floor(save.PetsStored[floor(this._GenINFO[22][floor(this._DNsafe)])][1])][2]
            this._TRIGGEREDtext = "g"
            this._customEvent_PetDeploying()
        elif IsXYmouseWithinBounds(630, 691, 450, 474) == 1:
            this._GenINFO[124] = if this._GenINFO[124] == 1 then 0 else 1
        elif IsXYmouseWithinBounds(630, 691, 427, 450) == 1:
            this._GenINFO[126] = if this._GenINFO[126] == 1 then 0 else 1
        elif IsXYmouseWithinBounds(23, 433, 424, 474) == 1
            and this._GenINFO[30] == 0
            and this._GenINFO[124] == 1:
            for index5 in range(6):
                if IsXYmouseWithinBounds(33 + 67 * index5, 101 + 67 * index5, 416, 473) == 1:
                    this._GenINFO[125][index5] = if this._GenINFO[125][index5] == 1 then 0 else 1
        elif IsXYmouseWithinBounds(462, 580, 396, 445) == 1 and this._GenINFO[10] == -1:
            this._DN1 = 0
            if this._GenINFO[0] == 0:
                if this._GenINFO[19] < 1:
                    this._DN1 = 1
            elif this._GenINFO[0] == 1:
                if this._GenINFO[19] < 2:
                    this._DN1 = 1
            elif this._GenINFO[19] < round(this._GenINFO[0] + 1):
                this._DN1 = 1
            if this._DN1 == 1:
                this._GenINFO[10] = this._GenINFO[0]
                save.OriginPixelActor[7].setZIndex(this.actor.getZIndex() + 1)
                this._TRIGGEREDtext = "h"
                this._customEvent_PetDeploying()
                if this._GenINFO[128] == 1:
                    this._TRIGGEREDtext = "ab"
                    this._customEvent_PetDeploying2()
        elif IsXYmouseWithinBounds(584, 669, 148, 457) == 1 and this._GenINFO[10] == -1:
            if save.OptionsListAccount[100] < this._GenINFO[115]:
                i = 0
                while i < 3:
                    r = i++
                    if IsXYmouseWithinBounds(584, 669, 148 + 132 * r, 192 + 132 * r) == 1:
                        this._DN2 = r
                        this._DN1 = r - 2 + this._GenINFO[0]
                        if this._DN1 >= 0 and save.Territory[floor(this._DN1)][1] > 0:
                            save.OptionsListAccount[100] += 1
                            Reg_ach_add_status(230, 1)
                            for index6 in range(3):
                                if str(save.Territory[floor(this._DN1)][3 + 2 * index6]).startswith("CookingSpice"):
                                    this._DN6 = StringTools.replace(str(save.Territory[floor(this._DN1)][3
                                      + 2 * index6]), "CookingSpice", "")
                                    save.Meals[3][floor(this._DN6)] += save.Territory[floor(this._DN1)][4
                                      + 2 * index6]
                                        * (1 + 0.5 * GamingStatType("SuperBitType", 14, 0))
                                        * (1 + GamingStatType("SuperBitType", 17, 0))
                                    if save.QuestComplete.Gobo3 == 0:
                                        save.QuestStatus.Gobo3[1] += 1
                            if PetStuff("DontResetTrekProgChance", "0", this._DN1, 0) != 1:
                                for i in range(3):
                                    save.Territory[floor(this._DN1)][3
                                      + 2 * i] = "Blank"
                                    save.Territory[floor(this._DN1)][4 + 2 * i] = 0
                                    save.Territory[floor(this._DN1)][0] = 0
                                    save.Territory[floor(this._DN1)][1] = 0
                                if this._GenINFO[0] == 0:
                                    this._DN2 = 0
                                elif this._GenINFO[0] == 1:
                                    this._DN2 -= 1
                                for i in range(6):
                                    if this._UIinventory12On[floor(9 + this._DN2)][i] == 1:
                                        removeImage(this._UIinventory12[floor(9
                                          + this._DN2)][i])
                                        this._UIinventory12On[floor(9
                                          + this._DN2)][i] = 0
                            else:
                                save.PopupType = 155
                                save.DummyNumber = 0
                                createRecycledActor(
                                    getActorType(40),
                                    getMouseX() - 48,
                                    max(102, getMouseY() - 45), 0
                                )
                            break
            else:
                save.PopupType = 154
                save.DummyNumber = 0
                createRecycledActor(
                    getActorType(40),
                    getMouseX(),
                    max(102, getMouseY()), 0
                )
        elif IsXYmouseWithinBounds(389, 494, 19, 57) == 1 and this._GenINFO[10] == -1:
            if save.OptionsListAccount[100] < this._GenINFO[115]:
                this._TRIGGEREDtext = "z"
                this._customEvent_PetUpg()
            else:
                save.PopupType = 154
                save.DummyNumber = 0
                createRecycledActor(
                    getActorType(40),
                    getMouseX(),
                    max(102, getMouseY()), 0
                )
        elif IsXYmouseWithinBounds(607, 750, 23, 52) == 1
            and save.Lv0[11] > 7
            and this._GenINFO[10] == -1:
            this._GenINFO[66] = 0
            CustomLists.TerritoryInfo[14 = TotalEnemyHP] = FirebaseStorage.deepCopyList(CustomLists2.TerritoryInfo()[14])
            this._GenINFO[10] = 14.5
            save.OriginPixelActor[7].setZIndex(this.actor.getZIndex() + 1)
            this._TRIGGEREDtext = "h"
            this._customEvent_PetDeploying()
            if this._GenINFO[128] == 1:
                this._TRIGGEREDtext = "ab"
                this._customEvent_PetDeploying2()
        elif this._GenINFO[10] != -1:
            if this._GenINFO[30] == 0:
                if IsXYmouseWithinBounds(280, 436, 126, 174) == 1
                    and PetStuff("TotalPetHPcurrent", "0", 0, 0) > 0.5:
                    if this._GenINFO[10] != 14.5
                        or save.OptionsListAccount[88] == 1
                        and this._GenINFO[78] != 1:
                        this._GenINFO[30] = 1
                        if this._UIinventory12On[24][0] == 1:
                            removeImage(this._UIinventory12[24][0])
                            this._UIinventory12On[24][0] = 0
                            if this._UIinventory12On[24][1] == 1:
                                removeImage(this._UIinventory12[24][1])
                                this._UIinventory12On[24][1] = 0
                        if this._GenINFO[10] == 14.5:
                            if GetBuffBonuses(370, 1) < 1:
                                save.OptionsListAccount[88] = 0
                            this._GenINFO[129] = 0
                        this._GenINFO[36][0] = -1.35
                        this._GenINFO[36][1] = -0.40000000000000013
                        this._GenINFO[36][2] = 0.5499999999999998
                        this._GenINFO[36][3] = 1.4999999999999996
                        this._GenINFO[36][4] = 2.4499999999999997
                        this._GenINFO[36][5] = 3.4
                elif IsXYmouseWithinBounds(280, 436, 181, 228) == 1
                    and this._GenINFO[10] == 14.5
                    and this._GenINFO[30] == 0:
                    this._GenINFO[78] = 1
                elif IsXYmouseWithinBounds(648, 678, 127, 157) == 1
                    and this._GenINFO[10] == 14.5
                    and this._GenINFO[78] == 1:
                    this._GenINFO[78] = 0
                elif this._GenINFO[15] == 0:
                    for index7 in range(6):
                        if IsXYmouseWithinBounds(34 + 67 * index7, 101 + 67 * index7, 343, 443) == 1:
                            this._GenINFO[22][index7] = -1
                            this._TRIGGEREDtext = "ab"
                            this._customEvent_PetDeploying2()
                            this._TRIGGEREDtext = "g"
                            this._customEvent_PetDeploying()
                            break
            elif this._GenINFO[33] == 0:
                if PetStuff("TotalFriendlyEffect", "n", 0, 0) > 0:
                    for index8 in range(len(this._GenINFO[26])):
                        if this._GenINFO[26][index8][9] == -1
                            and IsXYmouseWithinBounds(this._GenINFO[26][index8][3] - 20, this._GenINFO[26][index8][3] + 55, this._GenINFO[26][index8][4] - 50, this._GenINFO[26][index8][4] + 55) == 1:
                            removeImage(this._GenINFO[26][index8][0])
                            this._GenINFO[26].splice(index8, 1)
                            break
                    AddPetEffect("n", 999, -1)
                for r in range(len(this._GenINFO[26])):
                    if this._GenINFO[26][r][2] == 25 and this._GenINFO[26][r][11] == 0:
                        fadeImageTo(this._GenINFO[26][r][0], 0, 1, Easing.linear)
                        this._GenINFO[26][r][11] = 1
                for r in range(6):
                    if IsXYmouseWithinBounds(33 + 67 * r, 101 + 67 * r, 416, 473) == 1
                        and this._GenINFO[22][r] != -1
                        and this._GenINFO[21][r].ActorEvents_1._MonsterHPtot > 0
                        and this._GenINFO[24][r] >= CustomLists.PetGenes[floor(save.PetsStored[floor(this._GenINFO[22][r])][1])][2]:
                        this._TRIGGEREDtext = str(save.PetsStored[floor(this._GenINFO[22][r])][1])
                        this._DNgene = r
                        this._DLgene = save.PetsStored[floor(this._GenINFO[22][r])]
                        this._customEvent_PetGeneAbility()
                        this._GenINFO[24][r] = 0
                        if r > 0
                            and this._GenINFO[22][r - 1] != -1
                            and save.PetsStored[floor(this._GenINFO[22][r - 1])][1] == 7:
                            this._GenINFO[24][r] = 0.3
                                * CustomLists.PetGenes[floor(save.PetsStored[floor(this._GenINFO[22][r])][1])][2]
                        if this._UIinventory12On[20][r] == 1:
                            removeImage(this._UIinventory12[20][r])
                            this._UIinventory12On[20][r] = 0
                        this._UIinventory12[20][r] = addImgInst("GeneOver"
                          + save.PetsStored[floor(this._GenINFO[22][r])][1]
                          + ".png")
                        attachImageToActor(this._UIinventory12[20][r], this.actor, 45
                          + 67 * r, 427, 1)
                        this._UIinventory12On[20][r] = 1
                        runLater(50, this.actor):
                            pass
        this._GenINFO[15] = 0
```

**Uses:** `AddPetEffect`, `Breeding`, `GamingStatType`, `GetBuffBonuses`, `IsXYmouseWithinBounds`, `PetStuff`, `Reg_ach_add_status`, `UnlockHint`, `_customEvent_PetDeploying`, `_customEvent_PetDeploying2`, `_customEvent_PetGeneAbility`, `_customEvent_PetUpg`, `addImgInst`, `getZIndex`, `indexOf`, `setZIndex`, `splice`  
**Reads:** `CustomLists`, `DummyNumber`, `Lv0`, `Meals`, `MenuType`, `MenuType2`, `OptionsListAccount`, `OriginPixelActor`, `Pets`, `PetsStored`, `PopupType`, `QuestComplete`, `QuestStatus`, `Territory`  

### _event_release

**Tables:** `PetStats[*]`, `PetStats[*][*]`, `PetStats[*][*][0]`, `PetStats[*][*][1]`, `PetUpgradeINFO[*][3]`, `RANDOlist[62][*]`

```python
PetStats_entry = len(CustomLists.PetStats[floor(this._GenINFO[44])])
PetUpgradeINFO_entry = floor(CustomLists.PetUpgradeINFO[round(this._GenINFO[56]
  + 1)][3])
if this.wrapper.enabled:
    if save.MenuType2 == 38
        and this._GenINFO[8] == 0
        and this._UIinventory12On[28] == 1:
        this._GenINFO[69] = 0
        runLater(250, this.actor):
            this._GenINFO[31] = 0
        if this._GenINFO[50] == 1:
            if IsXYmouseWithinBounds(this._GenINFO[48][0] + 630, this._GenINFO[48][0] + 718, this._GenINFO[48][1] + 140, this._GenINFO[48][1] + 213) == 1:
                if getMouseY() < this._GenINFO[48][1] + 189:
                    this._TRIGGEREDtext = "g"
                    this._customEvent_PetBreed1()
                else:
                    save.PopupType = 1.2
                    save.DummyText2 = "Deadcell"
                    this._DN1 = Breeding("GeneticsPerTrashPet", "0", 0, 0)
                    save.DummyNumber2 = this._DN1
                    createRecycledActor(
                        getActorType(262),
                        getMouseX(),
                        getMouseY(), 0
                    )
                    save.Breeding[3][8] += this._DN1
                    steamachieve(59, 1)
                this._DL1 = []
                this._DL1.push(0)
                this._DL1.push(0)
                this._DL1.push(0)
                this._DL1.push(0)
                this._GenINFO[51] = this._DL1
                this._DL1 = []
                this._GenINFO[50] = 0
                this._TRIGGEREDtext = "f"
                this._customEvent_PetBreed1()
        else:
            this._DN4 = this._GenINFO[44]
            this._DN5 = this._GenINFO[46]
            if this._GenINFO[44] != -1:
                if IsXYmouseWithinBounds(this._GenINFO[48][0], this._GenINFO[48][0] + 548, this._GenINFO[48][1], this._GenINFO[48][1] + 227) == 1:
                    if IsXYmouseWithinBounds(this._GenINFO[48][0] + 18, this._GenINFO[48][0] + 127, this._GenINFO[48][1] + 148, this._GenINFO[48][1] + 208) == 1:
                        if getMouseX() > this._GenINFO[48][0] + 73
                            and (this._GenINFO[46] == PetStats_entry - 1 or save.Breeding[1][floor(this._GenINFO[44])] >= this._GenINFO[46] + 2)
                            and save.Breeding[2][8] != 0:
                            this._GenINFO[49] = 1
                        else:
                            this._GenINFO[49] = 0
                    elif save.Breeding[0][0] != 0
                        and this._GenINFO[50] == 0
                        and IsXYmouseWithinBounds(this._GenINFO[48][0] + 430, this._GenINFO[48][0] + 502, this._GenINFO[48][1] + 156, this._GenINFO[48][1] + 202) == 1:
                        this._DNsafe = 0
                        for n in range(floor(3 * this._GenINFO[18])):
                            if "none" == save.PetsStored[n][0]:
                                this._DNsafe = 1
                                break
                        if this._DNsafe == 1:
                            this._GenINFO[50] = 1
                            if this._GenINFO[49] == 0:
                                if this._GenINFO[46] < PetStats_entry - 1
                                    and (Breeding("BREED_RIG", "0", this._GenINFO[44], this._GenINFO[46]) == 2 or Breeding("BREED_RIG", "0", this._GenINFO[44], this._GenINFO[46]) == 0 and randomFloat() < Breeding("TotalBreedChance", "0", this._GenINFO[44], this._GenINFO[46]) and this._GenINFO[46] + 2 > save.Breeding[1][floor(this._GenINFO[44])]):
                                    this._DL1 = CustomLists.PetStats[floor(this._GenINFO[44])][floor(min(this._GenINFO[46]
                                      + 1, PetStats_entry
                                      - 1))]
                                    if this._GenINFO[46] + 2 > save.Breeding[1][floor(this._GenINFO[44])]:
                                        save.PopupType = 3
                                        save.DummyText2 = "PetNew"
                                        save.DummyNumber2 = 0
                                        createRecycledActor(
                                            getActorType(262), this._GenINFO[48][0]
                                              + 560, this._GenINFO[48][1]
                                              + 120, 0
                                        )
                                        save.OptionsListAccount[86] = 0
                                        ActionBlock("GiveBreedEXP", "0", 1, 0)
                                        if this._GenINFO[46] + 1 == this._GenINFO[108][floor(this._GenINFO[44])]
                                            and save.Breeding[1][floor(this._GenINFO[44] + 1)] == 0:
                                            save.Breeding[1][floor(this._GenINFO[44]
                                              + 1)] = 1
                                    else:
                                        save.OptionsListAccount[86] = min(Breeding("PetUpgBONUS", "0", 10, 0), save.OptionsListAccount[86]
                                          + 1)
                                        ActionBlock("GiveBreedEXP", "0", 0, 0)
                                    save.Breeding[1][floor(this._GenINFO[44])] = max(this._GenINFO[46]
                                      + 2, save.Breeding[1][floor(this._GenINFO[44])])
                                    this._GenINFO[110] = 0
                                    for n in range(floor(this._GenINFO[71])):
                                        this._GenINFO[110] += save.Breeding[1][n]
                                    this._TRIGGEREDtext = "bcd"
                                    this._customEvent_PetBreed1()
                                    this._DN2 = 0
                                    for n in range(3):
                                        this._DN1 = n
                                        for index in range(len(CustomLists.PetStats[floor(this._GenINFO[42] + this._DN1)])):
                                            if index < save.Breeding[1][floor(this._GenINFO[42] + this._DN1)]:
                                                clearFiltersForImage(this._UIinventory12[35][floor(this._DN2)])
                                            this._DN2 += 1
                                else:
                                    this._DL1 = CustomLists.PetStats[floor(this._GenINFO[44])][floor(this._GenINFO[46])]
                                    save.OptionsListAccount[86] = min(Breeding("PetUpgBONUS", "0", 10, 0), save.OptionsListAccount[86]
                                      + 1)
                                    ActionBlock("GiveBreedEXP", "0", 0, 0)
                                    if save.QuestComplete.Gobo1 == 0:
                                        save.QuestStatus.Gobo1[0] += 1
                                if save.Breeding[1][floor(this._GenINFO[44])] >= 2
                                    and save.QuestComplete.Gobo3 == 0:
                                    save.QuestStatus.Gobo3[0] += 1
                                this._GenINFO[51][0] = this._DL1[0]
                                if randomInt(1, 6) == 1 and this._GenINFO[53][0] == 1:
                                    this._GenINFO[51][1] = 4
                                else:
                                    this._GenINFO[51][1] = this._DL1[1]
                                this._GenINFO[51][2] = Breeding("PetQTYonBreed", "0", save.Breeding[0][0], 0)
                                this._GenINFO[51][3] = 0
                                this._TRIGGEREDtext = "e"
                                this._customEvent_PetBreed1()
                            if this._GenINFO[49] == 1:
                                this._DN9 = randomFloat()
                                if this._DN9 < Breeding("TotalBreedChance", "0", this._GenINFO[44], this._GenINFO[46]):
                                    save.OptionsListAccount[126] = 0
                                    save.PopupType = 3
                                    save.DummyText2 = "PetShiny"
                                    save.DummyNumber2 = 0
                                    createRecycledActor(
                                        getActorType(262), this._GenINFO[48][0]
                                          + 549, this._GenINFO[48][1]
                                          + 120, 0
                                    )
                                    this._GenINFO[51][0] = CustomLists.PetStats[floor(this._GenINFO[44])][floor(this._GenINFO[46])][0]
                                    this._GenINFO[51][1] = 5
                                    this._GenINFO[51][2] = 1
                                    this._GenINFO[51][3] = 60 * randomInt(1, 5)
                                    this._TRIGGEREDtext = "e"
                                    this._customEvent_PetBreed1()
                                    save.OptionsListAccount[86] = 0
                                    ActionBlock("GiveBreedEXP", "0", 2, 0)
                                else:
                                    this._GenINFO[50] = 0
                                    save.PopupType = 1.1
                                    save.DummyText2 = "Deadcell"
                                    this._DN1 = Breeding("GeneticsPerTrashPet", "0", 0, 0)
                                    save.DummyNumber2 = this._DN1
                                    createRecycledActor(
                                        getActorType(262), this._GenINFO[48][0]
                                          + 549, this._GenINFO[48][1]
                                          + 174, 0
                                    )
                                    save.Breeding[3][8] += this._DN1
                                    steamachieve(59, 1)
                                    save.OptionsListAccount[86] = min(Breeding("PetUpgBONUS", "0", 10, 0), save.OptionsListAccount[86]
                                      + 1)
                                    ActionBlock("GiveBreedEXP", "0", 0, 0)
                            if this._GenINFO[51][0] == CustomLists.RANDOlist[62][floor(save.Tasks[1][3][2])]:
                                TaskProgress(3, 2, "add", 1)
                            t = 0
                            while t < len(save.Breeding[0]):
                                n = t
                                t += 1
                                if n + 1 == len(save.Breeding[0]):
                                    save.Breeding[0][n] = 0
                                else:
                                    save.Breeding[0][n] = save.Breeding[0][n + 1]
                            if save.Breeding[0][0] == 0
                                and randomFloat() < Breeding("PetUpgBONUS", "0", 11, 0) / 100:
                                save.Breeding[0][0] = 1
                                save.Breeding[0][1] = 1
                            this._TRIGGEREDtext = "h"
                            this._customEvent_PetBreed1()
                    elif IsXYmouseWithinBounds(this._GenINFO[48][0] + 429, this._GenINFO[48][0] + 506, this._GenINFO[48][1] + 77, this._GenINFO[48][1] + 113) == 1
                        and save.Breeding[floor(4 + this._GenINFO[44])][floor(this._GenINFO[46])] < 100:
                        this._DN1 = save.Breeding[3][floor(this._GenINFO[44])]
                        this._DN2 = Breeding("GeneticCost", "0", this._GenINFO[44], this._GenINFO[46])
                        if this._DN1 >= this._DN2:
                            save.Breeding[3][floor(this._GenINFO[44])] -= Breeding("GeneticCost", "0", this._GenINFO[44], this._GenINFO[46])
                            save.Breeding[floor(4
                              + this._GenINFO[44])][floor(this._GenINFO[46])] += 1
                else:
                    this._GenINFO[44] = -1
                    this._GenINFO[46] = -1
            if this._GenINFO[44] == -1:
                if IsXYmouseWithinBounds(793, 925, 62, 96) == 1:
                    this._GenINFO[123] = if this._GenINFO[123] == 1 then 0 else 1
                else:
                    this._GenINFO[44] = -1
                    this._GenINFO[46] = -1
                    for index2 in range(3):
                        this._DN1 = index2
                        if this._GenINFO[42] + this._DN1 != this._GenINFO[71]:
                            for index3 in range(len(CustomLists.PetStats[floor(this._DN1 + this._GenINFO[42])])):
                                if DistanceEqn(getMouseX(), getMouseY(), round(90 + 40 * index3), round(140 + 129 * this._DN1 + -36 * min(0, pow(-1, 1 + index3)))) < 33:
                                    this._GenINFO[44] = this._DN1 + this._GenINFO[42]
                                    this._GenINFO[46] = index3
                                    if getMouseX() > 582:
                                        this._GenINFO[48][0] = max(getMouseX()
                                          - 580, 38)
                                    else:
                                        this._GenINFO[48][0] = min(getMouseX()
                                          + 80, 226)
                                    this._GenINFO[48][1] = min(76
                                      + 129 * this._DN1, 242)
                                    break
                            if this._GenINFO[44] != -1:
                                break
                    if this._GenINFO[44] != -1
                        and this._GenINFO[46] >= save.Breeding[1][floor(this._GenINFO[44])]:
                        this._GenINFO[44] = -1
                        this._GenINFO[46] = -1
            if IsXYmouseWithinBounds(this._GenINFO[48][0], this._GenINFO[48][0] + 548, this._GenINFO[48][1], this._GenINFO[48][1] + 227) != 1
                and this._DN4 == this._GenINFO[44]
                and this._DN5 == this._GenINFO[46]:
                this._GenINFO[44] = -1
                this._GenINFO[46] = -1
    elif save.MenuType2 == 38
        and this._GenINFO[8] == 2
        and this._UIinventory12On[39] == 1:
        if IsXYmouseWithinBounds(80, 879, 137, 348) == 1:
            this._DN1 = floor((getMouseX() - 80) / 137) + 6
                * floor((getMouseY() - 137) / 126)
            if not (save.Lv0[11] < 5 * this._DN1 + 5 * max(0, this._DN1 - 6)):
                for index4 in range(12):
                    setYForImage(this._UIinventory12[41][index4], 132
                      + 126 * floor(index4 / 6))
                if this._GenINFO[56] == this._DN1:
                    this._GenINFO[56] = -1
                    setXForImage(this._UIinventory12[43], 0)
                    setYForImage(this._UIinventory12[43], 0)
                    this._UIinventory12[43].set_alpha(0)
                else:
                    this._GenINFO[56] = this._DN1
                    setXForImage(this._UIinventory12[43], 82
                      + 137 * (this._DN1 - 6 * floor(this._DN1 / 6)))
                    setYForImage(this._UIinventory12[43], 119
                      + 126 * floor(this._DN1 / 6))
                    this._UIinventory12[43].set_alpha(1)
                this._TRIGGEREDtext = "c"
                this._customEvent_PetUpg()
        elif IsXYmouseWithinBounds(792, 906, 383, 436) == 1:
            this._DN7 = 1
            this._DN1 = save.Breeding[3][8]
            this._DN2 = Breeding("PetUpgCostREAL", "0", this._GenINFO[56] + 1, 0)
            if this._DN1 < this._DN2:
                this._DN7 = 0
            if "Blank" != CustomLists.PetUpgradeINFO[round(this._GenINFO[56] + 1)][3]:
                this._DN1 = save.Meals[2][PetUpgradeINFO_entry]
                this._DN2 = Breeding("PetUpgCostREAL", "0", this._GenINFO[56] + 1, 1)
                if this._DN1 < this._DN2:
                    this._DN7 = 0
            if this._DN7 == 1
                and save.Breeding[2][floor(this._GenINFO[56] + 1)] < Breeding("PetUpgMaxLV", "0", this._GenINFO[56] + 1, 0):
                save.Breeding[3][8] -= Breeding("PetUpgCostREAL", "0", this._GenINFO[56]
                  + 1, 0)
                if "Blank" != CustomLists.PetUpgradeINFO[round(this._GenINFO[56] + 1)][3]:
                    save.Meals[2][PetUpgradeINFO_entry] -= Breeding("PetUpgCostREAL", "0", this._GenINFO[56]
                      + 1, 1)
                save.Breeding[2][floor(this._GenINFO[56] + 1)] += 1
                if this._GenINFO[56] + 1 == 1:
                    UnlockHint(3, 5)
                if save.QuestComplete.Oinkin2 == 0:
                    save.QuestStatus.Oinkin2[0] = save.Breeding[2][1]
                    save.QuestStatus.Oinkin2[1] = save.Breeding[2][2]
                    save.QuestStatus.Oinkin2[2] = save.Breeding[2][3]
                if this._GenINFO[56] + 1 == 0
                    and save.Breeding[2][floor(this._GenINFO[56] + 1)] >= 5:
                    steamachieve(58, 10)
        this._GenINFO[63] = 0
    elif save.MenuType2 == 38
        and this._GenINFO[8] == 3
        and this._UIinventory12On[45] == 1:
        if IsXYmouseWithinBounds(400, 740, 10, 62) == 1:
            this._GenINFO[54] = floor((getMouseX() - 400) / 123)
        elif this._GenINFO[54] == 0:
            if this._GenINFO[15] == 2:
                if IsXYmouseWithinBounds(101, 932, 98, 461) == 1:
                    this._DN2 = 60
                        * this._GenINFO[58] + floor((getMouseX() - 101) / 70) + 12
                        * floor((getMouseY() - 98) / 75)
                    if this._DN2 < 3 * this._GenINFO[18]:
                        this._DL2 = save.PetsStored[floor(this._GenINFO[16])]
                        save.PetsStored[floor(this._GenINFO[16])] = save.PetsStored[floor(this._DN2)]
                        save.PetsStored[floor(this._DN2)] = this._DL2
                        this._TRIGGEREDtext = "e0"
                        this._customEvent_PetUpg()
                        this._TRIGGEREDtext = "f0"
                        this._customEvent_PetUpg()
                this._TRIGGEREDtext = "g"
                this._customEvent_PetDeploying()
                this._GenINFO[15] = 0
            elif IsXYmouseWithinBounds(20, 94, 95, 215) == 1:
                this._DN1 = floor((getMouseY() - 95) / 42)
                this._GenINFO[58] = this._DN1
            elif IsXYmouseWithinBounds(20, 95, 422, 462) == 1:
                if this._GenINFO[62] == 1:
                    this._GenINFO[62] = 0
                    if this._UIinventory12On[50][4] == 1:
                        removeImage(this._UIinventory12[50][4])
                        this._UIinventory12On[50][4] = 0
                else:
                    this._GenINFO[62] = 1
                    if this._UIinventory12On[50][4] == 0:
                        attachImageToActor(this._UIinventory12[50][4], this.actor, 20, 426, 1)
                        this._UIinventory12On[50][4] = 1
            elif this._GenINFO[62] == 1
                and IsXYmouseWithinBounds(101, 932, 98, 461) == 1:
                this._DN2 = 60
                    * this._GenINFO[58] + floor((getMouseX() - 101) / 70) + 12
                    * floor((getMouseY() - 98) / 75)
                if this._DN2 < 3 * this._GenINFO[18]
                    and "none" != save.PetsStored[floor(this._DN2)][0]:
                    save.PopupType = 0
                    save.DummyText2 = "Deadcell"
                    this._DN1 = Breeding("GeneticsPerTrashPet", "0", 0, 0)
                    save.DummyNumber2 = this._DN1
                    createRecycledActor(
                        getActorType(262),
                        getMouseX(),
                        getMouseY(), 0
                    )
                    save.Breeding[3][8] += this._DN1
                    steamachieve(59, 1)
                    save.DummyList2 = []
                    save.DummyList2.push("none")
                    save.DummyList2.push(0)
                    save.DummyList2.push(0)
                    save.DummyList2.push(0)
                    save.PetsStored[floor(this._DN2)] = save.DummyList2
                    save.DummyList2 = []
                    this._DN1 = round(this._DN2 - 60 * this._GenINFO[58])
                    if this._UIinventory12On[47][floor(this._DN1)] == 1:
                        removeImage(this._UIinventory12[47][floor(this._DN1)])
                        this._UIinventory12On[47][floor(this._DN1)] = 0
                    if this._UIinventory12On[48][floor(this._DN1)] == 1:
                        removeImage(this._UIinventory12[48][floor(this._DN1)])
                        this._UIinventory12On[48][floor(this._DN1)] = 0
                    this._UIinventory12[47][floor(this._DN1)] = addImgInst("PetBackcard4.png")
                    this._UIinventory12[48][floor(this._DN1)] = addImgInst("Blank.png")
                    attachImageToActor(this._UIinventory12[47][floor(this._DN1)], this.actor, floor(99
                      + 70 * (this._DN1 - 12 * floor(this._DN1 / 12))), 96
                      + 75 * floor(this._DN1 / 12), 1)
                    attachImageToActor(
                        this._UIinventory12[48][floor(this._DN1)], this.actor,
                        floor(
                            PetStuff("Xoffset_PetDisplay", str(save.PetsStored[floor(this._DN1
                              + 60 * this._GenINFO[58])][0]), 0, 0)
                              + 99 + 70 * (this._DN1
                              - 12 * floor(this._DN1
                              / 12))
                        ),
                        floor(
                            PetStuff("Yoffset_PetDisplay", str(save.PetsStored[floor(this._DN1
                              + 60 * this._GenINFO[58])][0]), 0, 0)
                              + 96 + 75 * floor(this._DN1
                              / 12)
                        ), 1
                    )
                    this._UIinventory12On[47][floor(this._DN1)] = 1
                    this._UIinventory12On[48][floor(this._DN1)] = 1
        elif this._GenINFO[54] == 1:
            for index5 in range(2):
                this._DN1 = index5
                if IsXYmouseWithinBounds(57, 473, 118 + 185 * this._DN1, 260 + 185 * this._DN1) == 1:
                    this._DN2 = floor((getMouseX() - 55) / 54) + 8
                        * floor((getMouseY() - 185 * this._DN1 - 116) / 52)
                          + 24 * this._DN1
                    if this._DN2 - 24 * this._DN1 < len(this._GenINFO[floor(80 + this._DN1)])
                        and this._GenINFO[floor(80 + this._DN1)][floor(this._DN2 - 24 * this._DN1)] in this._GenINFO[79]:
                        if this._GenINFO[60] == this._DN2:
                            this._GenINFO[60] = -1
                            this._UIinventory12[55].set_alpha(0)
                            this._UIinventory12[53][0].set_alpha(0)
                            this._UIinventory12[53][1].set_alpha(0)
                        else:
                            this._GenINFO[60] = this._DN2
                            for index6 in range(2):
                                if this._UIinventory12On[53][index6] == 1:
                                    removeImage(this._UIinventory12[53][index6])
                                this._UIinventory12[53][index6] = addImgInst("GeneReady"
                                  + this._GenINFO[round(80
                                  + floor(this._GenINFO[60]
                                  / 24))][round(this._GenINFO[60]
                                  - 24 * floor(this._GenINFO[60]
                                  / 24))] + ".png")
                                attachImageToActor(this._UIinventory12[53][index6], this.actor, 572
                                  + 278 * index6, 101, 1)
                                this._UIinventory12On[53][index6] = 1
    runLater(50, this.actor):
        this._GenINFO[31] = 0
        this._GenINFO[75] = 0
```

**Uses:** `ActionBlock`, `Breeding`, `DistanceEqn`, `IsXYmouseWithinBounds`, `PetStuff`, `TaskProgress`, `UnlockHint`, `_customEvent_PetBreed1`, `_customEvent_PetDeploying`, `_customEvent_PetUpg`, `addImgInst`, `push`, `set_alpha`, `steamachieve`  
**Reads:** `Breeding`, `CustomLists`, `DummyList2`, `DummyNumber2`, `DummyText2`, `Lv0`, `Meals`, `MenuType2`, `OptionsListAccount`, `PetsStored`, `PopupType`, `QuestComplete`, `QuestStatus`, `Tasks`  

### _event_release2

**Tables:** `ChipDesc[*][3]`, `ChipDesc[*][5]`, `ChipDesc[*][7]`, `ChipDesc[*][9]`, `JewelDesc`, `JewelDesc[*][0]`, `JewelDesc[*][1]`, `JewelDesc[*][5]`, `JewelDesc[*][7]`, `JewelDesc[*][9]`, `LabMainBonus`, `LabMainBonus[*][1]`, `LabMainBonus[*][2]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 39:
        if save.OptionsListAccount[349] == 0:
            if IsXYmouseWithinBounds(495, 576, 135, 171) == 1:
                save.OptionsListAccount[349] = 1
        elif save.OptionsListAccount[349] == 1:
            if IsXYmouseWithinBounds(571, 664, 408, 447) == 1:
                save.OptionsListAccount[349] = 2
        elif save.OptionsListAccount[349] == 2
            and IsXYmouseWithinBounds(467, 549, 186, 222) == 1:
            save.OptionsListAccount[349] = 3
        if IsXYmouseWithinBounds(308, 390, 10, 47) == 1:
            save.OptionsListAccount[349] = 0
        runLater(250, this.actor):
            this._GenINFO[31] = 0
        if IsXYmouseWithinBounds(791, 960, 437, 474) == 1:
            if getMouseX() < 880 and this._GenINFO[86] == 1:
                this._GenINFO[86] = 0
                this._TRIGGEREDtext = "e"
                this._customEvent_Lab()
            elif getMouseX() >= 880 and this._GenINFO[86] == 0:
                this._GenINFO[86] = 1
                this._TRIGGEREDtext = "e"
                this._customEvent_Lab()
        elif IsXYmouseWithinBounds(687, 788, 0, 55) == 1:
            save.MenuType = 0
            save.MenuType2 = 0
        elif IsXYmouseWithinBounds(391, 678, 3, 53) == 1:
            if "Laboratory" != save.AFKtarget:
                this._DN7 = 17
            else:
                this._DN7 = 14
                save.AFKtarget = "Nothing"
            this._DL1 = []
            this._DL1.push(save.UserInfo[0])
            t = save.PlayerMoveMaps[3]
            i = str(this._DL1[0])
            t[i] = []
            save.OtherPlayers[str(this._DL1[0])].setX(save.NodeX[floor(this._DN7)] - 51)
            save.OtherPlayers[str(this._DL1[0])].setY(save.NodeY[floor(this._DN7)] - 49)
            save.OtherPlayers[str(this._DL1[0])].ActorEvents_20._PlayerNode = this._DN7
            s = save.OtherPlayers[str(this._DL1[0])]
            s.ActorEvents_20._MouseClickX = save.OtherPlayers[str(this._DL1[0])].getX()
              + 32
            save.PlayerMoveMaps[2][str(this._DL1[0])] = this._DN7
            NetworkMove(
                save.OtherPlayers[str(this._DL1[0])].getX(), 17,
                save.OtherPlayers[str(this._DL1[0])].getX(), 17
            )
            this._DL1 = []
            if this._GenINFO[82] == 0:
                this._TRIGGEREDtext = "d"
                this._customEvent_Lab()
            runLater(30, this.actor):
                this._TRIGGEREDtext = "j"
                this._customEvent_PetBreed1()
                this._TRIGGEREDtext = if this._GenINFO[82] == 0 then "d" else "d*"
                this._customEvent_Lab()
            if save.QuestComplete.Gobo5 == 0:
                save.QuestStatus.Gobo5[0] += 1
        elif IsXYmouseWithinBounds(13, 97, 8, 57) == 1:
            if this._GenINFO[82] != 0:
                this._TRIGGEREDtext = "yzbdf"
                this._customEvent_Lab()
            this._GenINFO[82] = 0
        elif IsXYmouseWithinBounds(105, 189, 8, 57) == 1:
            if this._GenINFO[82] != 1:
                UnlockHint(3, 7)
                this._TRIGGEREDtext = "yzc"
                this._customEvent_Lab()
            this._GenINFO[82] = 1
        elif this._GenINFO[82] == 0:
            if IsXYmouseWithinBounds(5, 770, 68, 440) == 1:
                this._DN4 = -1
                for t in range(len(CustomLists.LabMainBonus)):
                    this._DN1 = CustomLists.LabMainBonus[t][1] - this._GenINFO[88]
                    this._DN2 = CustomLists.LabMainBonus[t][2]
                    if IsXYmouseWithinBounds(this._DN1 - 58, this._DN1 + 58, this._DN2 - 58, this._DN2 + 58) == 1:
                        this._DN4 = t
                        break
                if this._DN4 == -1:
                    for index in range(len(CustomLists.JewelDesc)):
                        if save.Lab[14][index] == 1:
                            this._DN1 = CustomLists.JewelDesc[index][0]
                              - this._GenINFO[88]
                            this._DN2 = CustomLists.JewelDesc[index][1]
                            if IsXYmouseWithinBounds(this._DN1 - 28, this._DN1 + 28, this._DN2 - 28, this._DN2 + 28) == 1:
                                this._DN4 = len(CustomLists.LabMainBonus) + index
                                break
                if this._DN4 != -1:
                    save.DummyNumber4 = TalentCalc(-7)
                this._GenINFO[106] = this._DN4
        elif this._GenINFO[82] == 1:
            if this._GenINFO[99] != -1
                and IsXYmouseWithinBounds(this._GenINFO[100][0], this._GenINFO[100][0] + 354, this._GenINFO[100][1], this._GenINFO[100][1] + 210) == 1:
                if this._GenINFO[104] == -1
                    and IsXYmouseWithinBounds(this._GenINFO[100][0] + 15, this._GenINFO[100][0] + 337, this._GenINFO[100][1] + 30, this._GenINFO[100][1] + 208) == 1:
                    this._DN10 = min(
                        len(this._UIinventory12[77]),
                        floor((getMouseX() - (this._GenINFO[100][0] + 15)) / 46) + 7
                        * floor((getMouseY() - (this._GenINFO[100][1] + 30)) / 47)
                    )
                    if save.Lab[15][floor(this._DN10)] - this._GenINFO[105][floor(this._DN10)] > 0:
                        if save.Lab[1 + floor(this._GenINFO[99] / 7)][floor(this._GenINFO[99] - 7 * floor(this._GenINFO[99] / 7))] == this._DN10:
                            save.Lab[1 + floor(this._GenINFO[99]
                              / 7)][floor(this._GenINFO[99]
                              - 7 * floor(this._GenINFO[99] / 7))] = -1
                        elif this._DN10 not in save.Lab[1 + floor(this._GenINFO[99] / 7)]
                            or CustomLists.ChipDesc[floor(this._DN10)][9] != 1:
                            save.Lab[1 + floor(this._GenINFO[99]
                              / 7)][floor(this._GenINFO[99]
                              - 7 * floor(this._GenINFO[99] / 7))] = this._DN10
                            this._DN2 = 0
                            for index2 in range(12):
                                this._DN1 = 1 + index2
                                if save.Lab[floor(this._DN1)][0] != -1:
                                    this._DN2 += 1
                                if save.Lab[floor(this._DN1)][1] != -1:
                                    this._DN2 += 1
                                if save.Lab[floor(this._DN1)][2] != -1:
                                    this._DN2 += 1
                                if save.Lab[floor(this._DN1)][3] != -1:
                                    this._DN2 += 1
                                if save.Lab[floor(this._DN1)][4] != -1:
                                    this._DN2 += 1
                                if save.Lab[floor(this._DN1)][5] != -1:
                                    this._DN2 += 1
                                if save.Lab[floor(this._DN1)][6] != -1:
                                    this._DN2 += 1
                            TaskProgress(3, 5, "total", this._DN2)
                        ActionBlock("RecalcChipBonuses", "0", 0, 0)
                        this._TRIGGEREDtext = "ae"
                        this._customEvent_Lab2()
                        this._GenINFO[99] = -1
            elif IsXYmouseWithinBounds(20, 764, 141, 457) == 1:
                if floor((getMouseX() - 20) / 64 + 1.01) > len(save.GetPlayersUsernames):
                    this._GenINFO[99] = -1
                    this._TRIGGEREDtext = "a"
                else:
                    this._DN10 = floor((getMouseY() - 141) / 46) + 7
                        * floor((getMouseX() - 20) / 64)
                    if save.UserInfo[0] == save.GetPlayersUsernames[floor((getMouseX() - 20) / 64)]:
                        this._DN1 = save.Lv0[12]
                    else:
                        t = save.PlayerDATABASE
                        this._DN1 = t[str(save.GetPlayersUsernames[floor((getMouseX()
                          - 20) / 64)])].Lv0[12]
                    if this._DN1 < this._GenINFO[95][floor((getMouseY() - 141) / 46)]:
                        this._GenINFO[99] = -1
                    elif this._GenINFO[99] == this._DN10:
                        save.Lab[1 + floor(this._GenINFO[99]
                          / 7)][floor(this._GenINFO[99]
                          - 7 * floor(this._GenINFO[99] / 7))] = -1
                        ActionBlock("RecalcChipBonuses", "0", 0, 0)
                        this._TRIGGEREDtext = "e"
                        this._customEvent_Lab2()
                        this._GenINFO[99] = -1
                    else:
                        this._GenINFO[99] = this._DN10
                    this._TRIGGEREDtext = "a"
                    if this._GenINFO[99] != -1:
                        this._TRIGGEREDtext = "ab"
                        this._GenINFO[100][1] = 104
                          + 46 * min(2, this._GenINFO[99]
                          - 7 * floor(this._GenINFO[99] / 7))
                        if this._GenINFO[99] < 42:
                            this._GenINFO[100][0] = 86
                              + 64 * floor(this._GenINFO[99] / 7)
                        else:
                            this._GenINFO[100][0] = 64
                              * floor(this._GenINFO[99] / 7)
                              - 350
                this._customEvent_Lab2()
        this._GenINFO[87] = -1
        this._GenINFO[90] = 0
        this._GenINFO[104] = -1
    elif save.MenuType2 == 40:
        if save.OptionsListAccount[91] < 1.5
            and IsXYmouseWithinBounds(this._GenINFO[101][0], this._GenINFO[101][0] + 540, this._GenINFO[101][1], this._GenINFO[101][1] + 260) != 1:
            save.MenuType2 = 0
        elif IsXYmouseWithinBounds(this._GenINFO[101][0], this._GenINFO[101][0] + 540, this._GenINFO[101][1], this._GenINFO[101][1] + 388) != 1:
            save.MenuType2 = 0
        else:
            i = 0
            while i < 3:
                t = i++
                if IsXYmouseWithinBounds(this._GenINFO[101][0] + 405, this._GenINFO[101][0] + 405 + 107, this._GenINFO[101][1] + (64 + 104 * floor(t) + 33 * floor(t / 2)), this._GenINFO[101][1] + (64 + 104 * floor(t) + 33 * floor(t / 2)) + 43) == 1:
                    this._DN1 = t
                    this._DN2 = 1
                    for index3 in range(3):
                        if this._DN1 < 2:
                            this._DN3 = Labb("ChipRepoCHIP", "QTYowned", this._GenINFO[102][floor(this._DN1)], index3)
                            this._DN4 = Labb("ChipRepoCHIP", "Cost", this._GenINFO[102][floor(this._DN1)], index3)
                        else:
                            this._DN3 = Labb("ChipRepoJEWEL", "QTYowned", this._GenINFO[102][floor(this._DN1)], index3)
                            this._DN4 = Labb("ChipRepoJEWEL", "Cost", this._GenINFO[102][floor(this._DN1)], index3)
                        if this._DN3 < this._DN4:
                            this._DN2 = 0
                            break
                    if t == 2 and save.OptionsListAccount[91] < 1.5:
                        this._DN2 = 0
                    if not (this._DN2 != 1
                        or save.Lab[13][floor(this._DN1)] == this._GenINFO[102][floor(this._DN1)]
                        or this._DN1 == 2
                        and save.Lab[14][floor(this._GenINFO[102][2])] == 1):
                        save.Lab[13][floor(this._DN1)] = this._GenINFO[102][floor(this._DN1)]
                        if this._DN1 < 2:
                            save.Lab[15][floor(this._GenINFO[102][floor(this._DN1)])] = round(max(0, save.Lab[15][floor(this._GenINFO[102][floor(this._DN1)])])
                              + 1)
                            removeitems(
                                str(CustomLists.ChipDesc[floor(this._GenINFO[102][floor(this._DN1)])][3]),
                                Labb("ChipRepoCHIP", "Cost", this._GenINFO[102][floor(this._DN1)], 0), "InventoryStorage"
                            )
                            removeitems(
                                str(CustomLists.ChipDesc[floor(this._GenINFO[102][floor(this._DN1)])][5]),
                                Labb("ChipRepoCHIP", "Cost", this._GenINFO[102][floor(this._DN1)], 1), "InventoryStorage"
                            )
                            removeitems(
                                str(CustomLists.ChipDesc[floor(this._GenINFO[102][floor(this._DN1)])][7]),
                                Labb("ChipRepoCHIP", "Cost", this._GenINFO[102][floor(this._DN1)], 2), "InventoryStorage"
                            )
                            Reg_ach_add_status(229, 1)
                        else:
                            save.Lab[14][floor(this._GenINFO[102][floor(this._DN1)])] = 1
                            removeitems(
                                str(CustomLists.JewelDesc[floor(this._GenINFO[102][floor(this._DN1)])][5]),
                                Labb("ChipRepoJEWEL", "Cost", this._GenINFO[102][floor(this._DN1)], 0), "InventoryStorage"
                            )
                            removeitems(
                                str(CustomLists.JewelDesc[floor(this._GenINFO[102][floor(this._DN1)])][7]),
                                Labb("ChipRepoJEWEL", "Cost", this._GenINFO[102][floor(this._DN1)], 1), "InventoryStorage"
                            )
                            removeitems(
                                str(CustomLists.JewelDesc[floor(this._GenINFO[102][floor(this._DN1)])][9]),
                                Labb("ChipRepoJEWEL", "Cost", this._GenINFO[102][floor(this._DN1)], 2), "InventoryStorage"
                            )
                        save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
                        save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
                    break
```

**Uses:** `ActionBlock`, `IsXYmouseWithinBounds`, `Labb`, `NetworkMove`, `Reg_ach_add_status`, `TalentCalc`, `TaskProgress`, `UnlockHint`, `_customEvent_Lab`, `_customEvent_Lab2`, `_customEvent_PetBreed1`, `getX`, `push`, `removeitems`, `setX`, `setY`, `shout`  
**Reads:** `AFKtarget`, `CustomLists`, `DummyNumber4`, `GetPlayersUsernames`, `Lab`, `Lv0`, `MenuType`, `MenuType2`, `NodeX`, `NodeY`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `PlayerDATABASE`, `PlayerMoveMaps`, `QuestComplete`, `QuestStatus`, `UserInfo`  

### init

**Tables:** `ChipDesc`, `ChipDesc[*][*]`, `IslandInfobox[14][2]`, `JewelDesc`, `JewelDesc[*][*]`, `LabMainBonus`, `LabMainBonus[*][1]`, `NinjaInfo[*]`, `PetGenes`, `PetGenes[*][1]`, `PetStats[*]`, `PetStats[*][*][0]`, `PetStats[*][*][1]`, `PetStats[*][*][5]`, `RANDOlist[55][*]`, `TerritoryInfo`

```python
this.actor.anchorToScreen()
save.PixelHelperActor[22] = this.actor
createRecycledActor(
    getActorType(577), 0, 0, 0
)
this._GenINFO = []
this._MobImgMap = new StringMap()
this._MobWidth = new StringMap()
for i in range(4):
    if len(CustomLists.LabMainBonus) < 15 + i
        and Ninja("EmporiumBonus", round(8 + i), 0) == 1:
        CustomLists.LabMainBonus.push(CustomLists.NinjaInfo[25 + i])
if Ninja("EmporiumBonus", 37, 0) == 1:
    this._DN3 = 0
    for index in range(len(save.GetPlayersUsernames)):
        s = this._DN3
        r = save.PlayerDATABASE
        this._DN3 = s + r[str(save.GetPlayersUsernames[index])].Lv0[12]
    if this._DN3 >= 700:
        save.Lab[14][18] = 1
    if this._DN3 >= 1400:
        save.Lab[14][19] = 1
    if this._DN3 >= 2100:
        save.Lab[14][20] = 1
if Ninja("EmporiumBonus", 34, 0) == 1:
    CustomLists.IslandInfobox[14][2] = 4
save.Summon[3][2] = 0
if save.KillsLeft2Advance[200][0] <= 0:
    save.Summon[3][2] += 1
t = CustomMaps.MapMulticharReq
t = keys(t)
n = len(t)
i = 0
while i < n:
    r = t[i++]
    if Summoning("RegionLockMulticharProg", r, 0) >= CustomMaps.MapMulticharReq[str(r)]:
        save.Summon[3][2] += 1
save.Summon[3][2] = min(4, save.Summon[3][2])
if save.KillsLeft2Advance[250][0] <= 0:
    save.Summon[3][2] = 5
if Summoning("RegionLockMulticharProg", "305", 0) >= CustomMaps.MapMulticharReq[305]:
    save.Summon[3][2] = 6
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(72)
this._GenINFO.push(72)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(1)
this._GenINFO.push(1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push([])
for i in range(27): # walks save.Pets[0..26]
    this._GenINFO[12].push(save.Pets[i][0]
      + ("," + save.Pets[i][1] + "," + save.Pets[i][2] + "," + save.Pets[i][3]))
this._GenINFO.push([])
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
this._GenINFO[13].push(null)
runLater(10, this.actor) given t:
    save.DummyNumber4 = TalentCalc(-6)
    this._TRIGGEREDtext = "d*"
    this._customEvent_Lab()
    t = Engine.engine
    i = TalentCalc(-7)
    save.DummyNumber4 = i
    runLater(20, this.actor) given t:
        this._TRIGGEREDtext = "d*"
        this._customEvent_Lab()
        save.DummyNumber4 = TalentCalc(-7)
    runLater(50, this.actor) given e:
        t = cache.DNSM
        t.StampBonuses_Map_Of_Val = new StringMap()
        t = Engine.engine
        save.DummyNumber = StampBonus("Talent1")
    if save.CurrentMap == 150:
        this._TRIGGEREDtext = "i"
        this._customEvent_PetBreed1()
        this._TRIGGEREDtext = "j"
        this._customEvent_PetBreed1()
        this._TRIGGEREDtext = "h"
        this._customEvent_PetBreed1()
        for i in range(27): # walks save.Pets[0..26]
            if "none" != save.Pets[i][0]:
                save.DummyText3 = "PetInFenceYard"
                CreateMonster(
                    str(save.Pets[i][0]), 9,
                    randomInt(
                        floor(save.NodeX[9]),
                        floor(save.NodeLength[9])
                    )
                )
                this._GenINFO[13][i] = getLastCreatedActor()
                this._GenINFO[13][i].clearFilters()
                save.Pets
        for i in range(11):
            save.DummyText = "a"
            save.DummyText3 = "PetInTerritoryBattle"
            createRecycledActor(
                getActorType(1), 0, 0, 0
            )
            getLastCreatedActor().disableActorDrawing()
            this._GenINFO[21].push(getLastCreatedActor())
        save.DummyText = "a"
        save.DummyText3 = "PetInTerritoryBattle"
        createRecycledActor(
            getActorType(1), 0, 0, 0
        )
        getLastCreatedActor().disableActorDrawing()
        this._GenINFO[21].push(getLastCreatedActor())
this._GenINFO.push(save.NONdummies[0])
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO[17].push(0)
this._GenINFO[17].push(1)
this._GenINFO.push(round(12 + 4 * save.GemItemsPurchased[124]))
this._GenINFO.push(min(save.OptionsListAccount[85], round(len(CustomLists.TerritoryInfo)
  - 1)))
this._GenINFO.push(Breeding("FenceYardSlots", "0", 0, 0))
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO[22].push(-1)
this._GenINFO[22].push(-1)
this._GenINFO[22].push(-1)
this._GenINFO[22].push(-1)
this._GenINFO[22].push(-1)
this._GenINFO[22].push(-1)
this._GenINFO.push([])
this._GenINFO[23].push(-1)
this._GenINFO[23].push(-1)
this._GenINFO[23].push(-1)
this._GenINFO[23].push(-1)
this._GenINFO[23].push(-1)
this._GenINFO[23].push(-1)
this._GenINFO.push([])
this._GenINFO[24].push(-1)
this._GenINFO[24].push(-1)
this._GenINFO[24].push(-1)
this._GenINFO[24].push(-1)
this._GenINFO[24].push(-1)
this._GenINFO[24].push(-1)
this._GenINFO.push([])
this._GenINFO[25].push(541)
this._GenINFO[25].push(50)
this._GenINFO[25].push(500)
this._GenINFO[25].push(80)
this._GenINFO[25].push(485)
this._GenINFO[25].push(56)
this._GenINFO[25].push(485)
this._GenINFO[25].push(43)
this._GenINFO[25].push(480)
this._GenINFO[25].push(35)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[32].push(0)
this._GenINFO[32].push(0)
this._GenINFO[32].push(0)
this._GenINFO[32].push(0)
this._GenINFO[32].push(0)
this._GenINFO[32].push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[36].push(0)
this._GenINFO[36].push(0)
this._GenINFO[36].push(0)
this._GenINFO[36].push(0)
this._GenINFO[36].push(0)
this._GenINFO[36].push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(new StringMap())
this._GenINFO.push(new StringMap())
for i in range(20):
    this._GenINFO[41][str(i)] = i
this._GenINFO[41][2] = 13
this._GenINFO[41][13] = 14
this._GenINFO[41][19] = 20
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO[48].push(0)
this._GenINFO[48].push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[51].push(0)
this._GenINFO[51].push(0)
this._GenINFO[51].push(0)
this._GenINFO[51].push(0)
this._GenINFO.push([])
this._GenINFO[52].push(0)
this._GenINFO[52].push(0)
this._GenINFO[52].push(0)
this._GenINFO[52].push(0)
this._GenINFO.push([])
this._GenINFO[53].push(0)
this._GenINFO[53].push(0)
this._GenINFO[53].push(0)
this._GenINFO[53].push(0)
if save.Breeding[2][3] > 0:
    this._GenINFO[53][0] = 1
if save.Breeding[2][5] > 0:
    this._GenINFO[53][1] = 1
if save.Breeding[2][7] > 0:
    this._GenINFO[53][2] = 1
if save.Breeding[2][10] > 0:
    this._GenINFO[53][3] = 1
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._DN2 = 0
for i in range(9):
    this._GenINFO[65].push([])
    this._DN1 = i
    for index2 in range(len(CustomLists.PetStats[floor(this._DN1)])):
        this._GenINFO[65][floor(this._DN1)].push(CustomLists.PetStats[floor(this._DN1)][index2][0])
        CustomLists.PetStats[floor(this._DN1)][index2][1] = CustomLists.RANDOlist[55][floor(CustomLists.PetStats[floor(this._DN1)][index2][5]
          - 1)]
        this._DN2 = round(this._DN2 + 1)
this._GenINFO.push(0)
this._GenINFO.push(72)
this._GenINFO.push(72)
this._GenINFO.push(0)
this._GenINFO.push(4)
this._GenINFO.push(max(3, save.OptionsListAccount[117]))
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(87)
this._GenINFO.push(0)
this._GenINFO.push([])
for i in range(5):
    this._DN1 = i
    for index3 in range(len(CustomLists.PetStats[floor(this._DN1)])):
        if "index3" != CustomLists.PetStats[floor(this._DN1)][index3][0]:
            this._GenINFO[76].push(CustomLists.PetStats[floor(this._DN1)][index3][0])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(
    CustomLists.LabMainBonus[len(CustomLists.LabMainBonus) - 1][1] - 650
)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
for i in range(len(CustomLists.LabMainBonus)):
    this._GenINFO[92].push(0)
for i in range(len(CustomLists.JewelDesc)):
    this._GenINFO[92].push(0)
this._GenINFO.push([])
for i in range(len(CustomLists.LabMainBonus)):
    this._GenINFO[93].push(0)
for i in range(len(CustomLists.JewelDesc)):
    this._GenINFO[93].push(0)
this._GenINFO.push(-40)
this._GenINFO.push([])
this._GenINFO[95].push(5)
this._GenINFO[95].push(10)
this._GenINFO[95].push(15)
this._GenINFO[95].push(25)
this._GenINFO[95].push(35)
this._GenINFO[95].push(50)
this._GenINFO[95].push(75)
this._GenINFO.push(1533)
this._GenINFO.push(684)
this._DL3 = []
n = len(save.GetPlayersUsernames) - 1
for i in range(n):
    this._DN2 = 0
    if i >= save.GetPlayersUsernames.indexOf(save.UserInfo[0]):
        this._DN2 = 1
    r = save.PlayerDATABASE
    if "Laboratory" == r[str(save.GetPlayersUsernames[floor(i + this._DN2)])].AFKtarget:
        this._DL3.push(i + this._DN2)
this._GenINFO.push(this._DL3)
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO[100].push(0)
this._GenINFO[100].push(0)
this._GenINFO.push([])
this._GenINFO[101].push(320)
this._GenINFO[101].push(64)
this._GenINFO.push([])
if getCurrentSceneName().indexOf("utorial") == 1:
    this._GenINFO[102].push(0)
    this._GenINFO[102].push(0)
    this._GenINFO[102].push(0)
else:
    this._DN1 = floor(save.TimeAway.GlobalTime / 604800)
    FirebaseStorage.makeRandom(round(this._DN1))
    this._DN2 = floor(1000 * FirebaseStorage.getRandom())
    this._GenINFO[102].push(round(this._DN2
      - floor(this._DN2 / (len(CustomLists.ChipDesc) - 10))
      * (len(CustomLists.ChipDesc) - 10)))
    FirebaseStorage.makeRandom(round(this._DN1 + 500))
    this._DN2 = floor(1000 * FirebaseStorage.getRandom())
    this._GenINFO[102].push(round(this._DN2
      - floor(this._DN2 / len(CustomLists.ChipDesc))
      * len(CustomLists.ChipDesc)))
    FirebaseStorage.makeRandom(round(this._DN1 + 1000))
    this._DN2 = floor(1000 * FirebaseStorage.getRandom())
    this._GenINFO[102].push(round(this._DN2
      - floor(this._DN2 / len(CustomLists.JewelDesc))
      * len(CustomLists.JewelDesc)))
    for i in range(3):
        this._DN5 = i
        this._DL1 = []
        for index4 in range(2):
            FirebaseStorage.makeRandom(round(this._DN1
              + 500 * this._DN5 + (2 * index4 - 1)))
            this._DN3 = floor(1000 * FirebaseStorage.getRandom())
            this._DN4 = if this._DN5 == 2
                then round(
                    this._DN3
                    - floor(this._DN3 / len(CustomLists.JewelDesc))
                    * len(CustomLists.JewelDesc)
                )
                else round(
                    this._DN3
                    - floor(this._DN3 / (len(CustomLists.ChipDesc)
                      - 10 * (1 - this._DN5)))
                    * (len(CustomLists.ChipDesc) - round(10 * (1 - this._DN5)))
                )
            this._DL1.push(this._DN4)
        if this._DL1[0] == this._GenINFO[102][floor(this._DN5)]:
            for index5 in range(100):
                FirebaseStorage.makeRandom(round(this._DN1
                  + 500 * this._DN5 + 765 * (index5 + 1)))
                this._DN2 = floor(1000 * FirebaseStorage.getRandom())
                this._DN4 = if this._DN5 == 2
                    then round(
                        this._DN2
                        - floor(this._DN2 / len(CustomLists.JewelDesc))
                        * len(CustomLists.JewelDesc)
                    )
                    else round(
                        this._DN2
                        - floor(this._DN2 / (len(CustomLists.ChipDesc)
                          - 10 * (1 - this._DN5)))
                        * (len(CustomLists.ChipDesc) - round(10 * (1 - this._DN5)))
                    )
                if this._DL1[0] != this._DN4 and this._DL1[1] != this._DN4:
                    this._GenINFO[102][floor(this._DN5)] = this._DN4
                    break
    for i in range(3):
        if FirebaseStorage.getServerVarLoadList("ChipRepo")[i] != -1:
            this._GenINFO[102][i] = FirebaseStorage.getServerVarLoadList("ChipRepo")[i]
        if this._GenINFO[102][i] >= 21
            and this._GenINFO[102][i] <= 23
            or this._GenINFO[102][i] >= 18
            and this._GenINFO[102][i] <= 20
            and Ninja("EmporiumBonus", 37, 0) != 1:
            this._GenINFO[102][i] = max(1, this._GenINFO[102][i] - 10)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push([])
for i in range(len(CustomLists.ChipDesc)):
    this._GenINFO[105].push(0)
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO.push([])
this._GenINFO[108].push(4)
this._GenINFO[108].push(6)
this._GenINFO[108].push(8)
this._GenINFO[108].push(8)
this._GenINFO.push([])
this._GenINFO[109].push(12)
this._GenINFO[109].push(-17)
this._GenINFO[109].push(-21)
this._GenINFO[109].push(4)
this._GenINFO.push(0)
for i in range(floor(this._GenINFO[71])):
    this._GenINFO[110] += save.Breeding[1][i]
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(100)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(getbonus2(2, 370, -1))
this._GenINFO.push(getbonus2(1, 535, -1))
this._GenINFO.push(getbonus2(1, 536, -1))
this._GenINFO.push(0)
for i in range(len(save.GetPlayersUsernames)):
    if getbonus2(1, 535, i) > 0 or getbonus2(1, 535, i) > 0:
        this._GenINFO[121] = i
this._GenINFO.push([])
for i in range(40):
    this._GenINFO[122].push(0)
for i in range(floor(this._GenINFO[19])):
    this._DN1 = i
    for index6 in range(4):
        if save.Pets[floor(index6 + (27 + 4 * this._DN1))][1] == 27:
            this._GenINFO[122][floor(this._DN1)] = 1
            break
        if index6 == 3:
            this._GenINFO[122][floor(this._DN1)] = 0
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[125].push(1)
this._GenINFO[125].push(1)
this._GenINFO[125].push(1)
this._GenINFO[125].push(1)
this._GenINFO[125].push(1)
this._GenINFO[125].push(1)
this._GenINFO.push(0)
this._GenINFO.push(0)
for i in range(len(save.PrayersActive)):
    if save.PrayersActive[i] != -1:
        break
    if i == len(save.PrayersActive) - 1:
        this._GenINFO[127] = 1
this._GenINFO.push(1)
this._GenINFO.push(1)
this._GenINFO.push(new StringMap())
this._GenINFO[130].recalco = 1
this._GenINFO.push(0)
this._GenINFO.push(0)
this._TRIGGEREDtext = "f"
this._customEvent_Lab2()
for i in range(len(save.GetPlayersUsernames)):
    this._DN1 = i
    for index7 in range(7):
        this._DN2 = save.Lab[floor(this._DN1 + 1)][index7]
        if this._DN2 != -1:
            this._GenINFO[105][floor(this._DN2)] += 1
this._GenINFO[79] = []
this._GenINFO[80] = []
this._GenINFO[81] = []
for i in range(8):
    this._DN1 = i
    for index8 in range(floor(save.Breeding[1][floor(this._DN1)])):
        if CustomLists.PetStats[floor(this._DN1)][index8][1] not in this._GenINFO[79]:
            this._GenINFO[79].push(CustomLists.PetStats[floor(this._DN1)][index8][1])
n = len(CustomLists.PetGenes)
for i in range(n):
    if CustomLists.PetGenes[i][1] == 0:
        this._GenINFO[80].push(i)
    elif CustomLists.PetGenes[i][1] == 1:
        this._GenINFO[81].push(i)
if save.OptionsListAccount[87] > Breeding("TotalTimeForEgg", "0", 0, 0):
    this._DN1 = floor(
        save.OptionsListAccount[87]
        / Breeding("TotalTimeForEgg", "0", 0, 0)
    )
    for index9 in range(floor(this._DN1)):
        save.OptionsListAccount[87] -= Breeding("TotalTimeForEgg", "0", 0, 0)
        this._DN1 = 0
        for index10 in range(floor(Breeding("TotalEggCapacity", "0", 0, 0))):
            if save.Breeding[0][index10] == 0
                and (index10 == 0 or save.Breeding[0][floor(max(0, index10 - 1))] != 0):
                save.Breeding[0][index10] += 1
                break
            if index10 == Breeding("TotalEggCapacity", "0", 0, 0) - 1
                and this._GenINFO[53][1] == 1:
                for index11 in range(floor(Breeding("TotalEggCapacity", "0", 0, 0))):
                    if save.Breeding[0][index11] > 0
                        and randomFloat() < pow(0.3 + 0.005 * save.Breeding[2][5], 1 + save.Breeding[0][index11]) * Breeding("PetUpgBONUS", "0", 5, 0):
                        save.Breeding[0][index11] = min(save.Breeding[0][index11]
                          + 1, 11)
                        break
runLater(1000, this.actor) given t:
    this._DN7 = 0
    this._DN8 = 0
    for index12 in range(len(save.Breeding[0])):
        if save.Breeding[0][index12] >= 2:
            this._DN7 += 1
        if save.Breeding[0][index12] >= 4:
            this._DN8 += 1
    if this._DN7 >= 6:
        Reg_ach_add_status(220, 2)
    if this._DN8 >= 12:
        Reg_ach_add_status(221, 2)
this._UIinventory12 = []
this._UIinventory12On = []
this._UIinventory12.push(addImgInst("PetBreedBg.png"))
this._UIinventory12On.push(0)
this._UIinventory12.push(addImgInst("PetBreedFg.png"))
this._UIinventory12On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("PetTerritory0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetTerritory1.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetTerritory2.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._UIinventory12.push(addImgInst("PetScroll.png"))
this._UIinventory12On.push(0)
this._UIinventory12.push(addImgInst("PetScroll.png"))
this._UIinventory12On.push(0)
this._DL1 = []
this._DL2 = []
for i in range(15):
    this._DL1.push(addImgInst("PetBackcard0.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range(31):
    this._DL1.push(addImgInst("PetBackcard0.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range(15):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range(31):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("CookingSpice0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("CookingSpice0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("CookingSpice0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("CookingSpice0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("CookingSpice0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("CookingSpice0.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("CookingSpice0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("CookingSpice0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("CookingSpice0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("CookingSpice0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("CookingSpice0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("CookingSpice0.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("CookingSpice0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("CookingSpice0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("CookingSpice0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("CookingSpice0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("CookingSpice0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("CookingSpice0.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("PetTerritoryBar0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetTerritoryBar1.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetTerritoryBar2.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("PetTab0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetTab1.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetTab2.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetTab3.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._UIinventory12.push(addImgInst("PetTerritoryLock.png"))
this._UIinventory12On.push(0)
this._UIinventory12.push(addImgInst("PetFightHPtop.png"))
this._UIinventory12On.push(0)
this._UIinventory12.push(addImgInst("PetFightFloor0.png"))
this._UIinventory12On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("GeneBg.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("GeneBg.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("GeneBg.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("GeneBg.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("GeneBg.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("GeneBg.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("GeneFill0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("GeneFill0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("GeneFill0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("GeneFill0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("GeneFill0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("GeneFill0.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("GeneOver0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("GeneOver0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("GeneOver0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("GeneOver0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("GeneOver0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("GeneOver0.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range(21):
    this._DL1.push(addImgInst("PetTotalHP.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("PetCurrentHP.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetCurrentHP.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetCurrentHP.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetCurrentHP.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetCurrentHP.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetCurrentHP.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("PetCurrentHP2.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetCurrentHP2.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetCurrentHP2.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetCurrentHP2.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetCurrentHP2.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetCurrentHP2.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("PetFightStart.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetFightStartb.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetFightStartF.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("PetLockB0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetLockB1.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetLockB2.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetLockB0.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._UIinventory12.push(addImgInst("PetBreedBgA.png"))
this._UIinventory12On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("PetBreedCtg0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetBreedCtg1.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetBreedCtg2.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
t = 0
while t < 4:
    i = t
    t += 1
    if i == 1:
        this._DL1.push(addImgInst("PetMenuB.png"))
    elif i == 2:
        this._DL1.push(addImgInst("Blank.png"))
    else:
        this._DL1.push(addImgInst("PetMenu.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("PetBackcard0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetBackcard1.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("DNAbar" + save.Number2Letter[27] + "0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("DNAbar" + save.Number2Letter[28] + "0.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._UIinventory12.push(addImgInst("DNAcage.png"))
this._UIinventory12On.push(0)
this._DL1 = []
this._DL2 = []
for i in range(70):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._UIinventory12.push(addImgInst("PetScroll2.png"))
this._UIinventory12On.push(0)
this._DL1 = []
this._DL2 = []
for i in range(25):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
t = 0
while t < 5:
    i = t
    t += 1
    if i == 0:
        this._DL1.push(addImgInst("PetBreedCtgB.png"))
        this._DL2.push(0)
    elif i < 7:
        this._DL1.push(addImgInst("PetLocks" + min(5, i - 1) + ".png"))
        this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._UIinventory12.push(addImgInst("PetBreedBgA.png"))
this._UIinventory12On.push(0)
this._UIinventory12.push(addImgInst("PetUpgBG.png"))
this._UIinventory12On.push(0)
this._DL1 = []
this._DL2 = []
for i in range(12):
    this._DL1.push(addImgInst("PetUpg" + i + ".png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range(12):
    this._DL1.push(addImgInst("PetUpgLv" + max(1, i) + ".png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._UIinventory12.push(addImgInst("PetUpgSel.png"))
this._UIinventory12On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1[2] = addImgInst("Plate.png")
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._UIinventory12.push(addImgInst("PetDataBG.png"))
this._UIinventory12On.push(0)
this._DL1 = []
this._DL2 = []
for i in range(60):
    this._DL1.push(addImgInst("PetBackcardData.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range(60):
    this._DL1.push(addImgInst("PetBackcard4.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range(60):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("PetDBtab0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetDBtab1.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("PetStorageTab0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetStorageTab1.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetStorageTab2.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetStorageTab3.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("PetStorageTab4.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._UIinventory12.push(addImgInst("PetDataBGb.png"))
this._UIinventory12On.push(0)
this._DL1 = []
this._DL2 = []
for i in range(48):
    this._DL1.push(addImgInst("GeneReadyQMARK.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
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
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._UIinventory12.push(addImgInst("PetDBsel.png"))
this._UIinventory12On.push(0)
this._UIinventory12.push(addImgInst("PetDataBGc.png"))
this._UIinventory12On.push(0)
this._DL1 = []
this._DL2 = []
for i in range(15):
    this._DL1.push(addImgInst("PetShinyDB0.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._UIinventory12.push(addImgInst("PetScrollz.png"))
this._UIinventory12On.push(0)
this._DL1 = []
this._DL2 = []
for i in range(15):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._UIinventory12.push(addImgInst("LabBG.png"))
this._UIinventory12On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("LabBGa0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("LabBGa1.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range(len(save.GetPlayersUsernames)):
    this._DL1.push(addImgInst("headBIG.png"))
    r = save.PlayerDATABASE
    r = r[str(save.GetPlayersUsernames[i])].CharacterClass
    save.DummyNumber = r
    if save.DummyNumber < 5:
        setFilterForImage(
            this._DL1[i],
            createHueFilter(10)
        )
    elif save.DummyNumber < 6:
        setFilterForImage(
            this._DL1[i],
            createHueFilter(136)
        )
    elif save.DummyNumber < 18:
        setFilterForImage(
            this._DL1[i],
            createHueFilter(182)
        )
    elif save.DummyNumber < 30:
        setFilterForImage(
            this._DL1[i],
            createHueFilter(300)
        )
    elif save.DummyNumber < 250:
        setFilterForImage(
            this._DL1[i],
            createHueFilter(90)
        )
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range(12):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range(len(save.GetPlayersUsernames)):
    this._DL1.push(addImgInst("headBIG.png"))
    r = save.PlayerDATABASE
    r = r[str(save.GetPlayersUsernames[i])].CharacterClass
    save.DummyNumber = r
    if save.DummyNumber < 5:
        setFilterForImage(
            this._DL1[i],
            createHueFilter(10)
        )
    elif save.DummyNumber < 6:
        setFilterForImage(
            this._DL1[i],
            createHueFilter(136)
        )
    elif save.DummyNumber < 18:
        setFilterForImage(
            this._DL1[i],
            createHueFilter(182)
        )
    elif save.DummyNumber < 30:
        setFilterForImage(
            this._DL1[i],
            createHueFilter(300)
        )
    elif save.DummyNumber < 250:
        setFilterForImage(
            this._DL1[i],
            createHueFilter(90)
        )
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range(12):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range(100):
    this._DL1.push(addImgInst("LabLine.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._UIinventory12.push(addImgInst("LabScB.png"))
this._UIinventory12On.push(0)
this._UIinventory12.push(addImgInst("LabSc.png"))
this._UIinventory12On.push(0)
this._DL1 = []
this._DL2 = []
for i in range(len(CustomLists.LabMainBonus)):
    this._DL1.push(addImgInst("LabBonusB0.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range(len(CustomLists.LabMainBonus)):
    this._DL1.push(addImgInst("LabBonus" + i + ".png"))
    setFilterForImage(
        this._DL1[0],
        createBrightnessFilter(this._GenINFO[94])
    )
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("LabTab0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("LabTab1.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range(len(CustomLists.JewelDesc)):
    this._DL1.push(addImgInst("ConsoleJwl" + i + ".png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Prism.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range(12):
    this._DL1.push(addImgInst("ConsoleColumn.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range((7 * len(save.GetPlayersUsernames))):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._UIinventory12.push(addImgInst("ChipSel.png"))
this._UIinventory12On.push(0)
this._DL1 = []
this._DL2 = []
for i in range(len(CustomLists.ChipDesc)):
    this._DL1.push(addImgInst("ConsoleChip" + i + ".png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range(6):
    if save.GemItemsPurchased[123] > i:
        this._DL1.push(addImgInst("TubeBIGz.png"))
    else:
        this._DL1.push(addImgInst("TubeBIG.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Tube00.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube00.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube00.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube00.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube00.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube00.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range(len(save.GetPlayersUsernames)):
    this._DL1.push(addImgInst("HeadBodyBIG.png"))
    r = save.PlayerDATABASE
    r = r[str(save.GetPlayersUsernames[i])].CharacterClass
    save.DummyNumber = r
    if save.DummyNumber < 5:
        setFilterForImage(
            this._DL1[i],
            createHueFilter(10)
        )
    elif save.DummyNumber < 6:
        setFilterForImage(
            this._DL1[i],
            createHueFilter(136)
        )
    elif save.DummyNumber < 18:
        setFilterForImage(
            this._DL1[i],
            createHueFilter(182)
        )
    elif save.DummyNumber < 30:
        setFilterForImage(
            this._DL1[i],
            createHueFilter(300)
        )
    elif save.DummyNumber < 250:
        setFilterForImage(
            this._DL1[i],
            createHueFilter(90)
        )
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range(12):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Tube01.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube01.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube01.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube01.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube01.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube01.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Tube10.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube10.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube10.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube10.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube10.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube10.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Tube11.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube11.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube11.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube11.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube11.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Tube11.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._UIinventory12.push(addImgInst("TubeBoard.png"))
this._UIinventory12On.push(0)
this._DL1 = []
this._DL2 = []
for i in range(len(CustomLists.LabMainBonus)):
    this._DL1.push(addImgInst("TubeLight0.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("TubeBIGb.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("TubeBIGb.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("TubeBIGb.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("TubeBIGb.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("TubeBIGb.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("TubeBIGb.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("ChipRep0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("ChipRep1.png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for i in range(9):
    this._DT = if i < 6
        then str(CustomLists.ChipDesc[floor(this._GenINFO[102][floor(i / 3)])][round(3
          + 2 * (i - 3 * floor(i / 3)))])
        else str(CustomLists.JewelDesc[floor(this._GenINFO[102][2])][round(5
          + 2 * (i - 3 * floor(i / 3)))])
    if this._DT.indexOf("Meal") == 0:
        this._DL1.push(addImgInst(StringTools.replace(this._DT, "Meal", "CookingM")
          + ".png"))
        AdjustImgInst("width", this._DL1[i], 200)
        AdjustImgInst("height", this._DL1[i], 200)
        this._GenINFO[107][i] = 1
    elif this._DT.indexOf("Spice") == 0:
        this._DL1.push(addImgInst(StringTools.replace(this._DT, "Spice", "CookingSpice")
          + ".png"))
    else:
        this._DL1.push(addImgInst(this._DT + "_x1.png"))
    this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("ConsoleChip" + this._GenINFO[102][0] + ".png"))
this._DL2.push(0)
this._DL1.push(addImgInst("ConsoleChip" + this._GenINFO[102][1] + ".png"))
this._DL2.push(0)
this._DL1.push(addImgInst("ConsoleJwl" + this._GenINFO[102][2] + ".png"))
this._DL2.push(0)
this._UIinventory12.push(this._DL1)
this._UIinventory12On.push(this._DL2)
GrowImgInstREAL(this._UIinventory12[92][0], 1, 1, 1, "OriginCentered")
GrowImgInstREAL(this._UIinventory12[92][1], 1, 1, 1, "OriginCentered")
GrowImgInstREAL(this._UIinventory12[92][2], 1, 1, 1, "OriginCentered")
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_PetDeploying)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_AFKTime)
)
this.addListener(
    Script.engine.whenAnyKeyPressed,
    v(this, this._event_PetAbilityHotkey)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_Pressed)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_Released)
)
runPeriodically(
    70,
    v(this, this._event_007sec), this.actor
)
runPeriodically(
    250,
    v(this, this._event_Every025sec), this.actor
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_Drawing)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_PetBreedingUPG)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_release)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_LAB)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_release2)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_Drawing2)
)
```

**Uses:** `AdjustImgInst`, `Breeding`, `CreateMonster`, `GrowImgInstREAL`, `Ninja`, `Reg_ach_add_status`, `StampBonus`, `Summoning`, `TalentCalc`, `_customEvent_Lab`, `_customEvent_Lab2`, `_customEvent_PetBreed1`, `addImgInst`, `addListener`, `anchorToScreen`, `clearFilters`, `disableActorDrawing`, `getbonus2`, `indexOf`, `push`, `v`  
**Reads:** `Breeding`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyNumber`, `DummyNumber4`, `DummyText`, `DummyText3`, `GemItemsPurchased`, `GetPlayersUsernames`, `KillsLeft2Advance`, `Lab`, `NONdummies`, `NodeLength`, `NodeX`, `Number2Letter`, `OptionsListAccount`, `Pets`, `PixelHelperActor`, `PlayerDATABASE`, `PrayersActive`, `Summon`, `TimeAway`, `UserInfo`  
