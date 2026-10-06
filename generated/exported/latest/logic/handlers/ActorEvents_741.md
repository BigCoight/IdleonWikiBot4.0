# ActorEvents_741

30 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_HoldDownLol](#_customevent_holddownlol)
- [_customEvent_JellyStuff](#_customevent_jellystuff)
- [_customEvent_MineheadStuff](#_customevent_mineheadstuff)
- [_customEvent_RG_Stuff](#_customevent_rg_stuff)
- [_customEvent_ResearchStuffs](#_customevent_researchstuffs)
- [_customEvent_TournyStuff](#_customevent_tournystuff)
- [_customEvent_TournyStuff2](#_customevent_tournystuff2)
- [_customEvent_sushistuff](#_customevent_sushistuff)
- [_event_](#_event_)
- [_event_10](#_event_10)
- [_event_11](#_event_11)
- [_event_12](#_event_12)
- [_event_13](#_event_13)
- [_event_14](#_event_14)
- [_event_15](#_event_15)
- [_event_2](#_event_2)
- [_event_3](#_event_3)
- [_event_5](#_event_5)
- [_event_6](#_event_6)
- [_event_7](#_event_7)
- [_event_8](#_event_8)
- [_event_GlimboTrading](#_event_glimbotrading)
- [_event_Jelly](#_event_jelly)
- [_event_Minehead](#_event_minehead)
- [_event_RGroyalguardian](#_event_rgroyalguardian)
- [_event_Research](#_event_research)
- [_event_SushiandRG](#_event_sushiandrg)
- [_event_Tournament](#_event_tournament)
- [_event_pressed](#_event_pressed)
- [init](#init)

---

### _customEvent_HoldDownLol

**Tables:** `ArmoryUpg[*][3]`, `ArmoryUpg[*][4]`, `Research[43][*]`

```python
if save.MenuType2 == 35
    and save.PixelHelperActor[21].ActorEvents_510._UIinventory11On[2] == 1
    and IsXYmouseWithinBounds(696, 811, 96, 135) == 1
    and save.PixelHelperActor[21].ActorEvents_510._GenINFO[51] == 1
    and save.PixelHelperActor[21].ActorEvents_510._GenINFO[53] >= 0:
    save.PixelHelperActor[21].ActorEvents_510._TRIGGEREDtext = "Z"
    save.PixelHelperActor[21].shout("_customEvent_PachiStuff")
if save.MenuType2 == 96
    and this._GenINFO[0] == 1
    and this._GenINFO[6] >= 0
    and ResearchStuff("CanRotateShapes", 0, 0) == 1:
    if IsXYmouseWithinBounds(547, 602, 395, 447) == 1:
        save.Research[6][round(4 * this._GenINFO[6] + 2)] += 5
        this._UIinventory17[10][2].set_rotation(27)
        spinImageTo(this._UIinventory17[10][2], 0, 0.25, Easing.backOut)
    elif IsXYmouseWithinBounds(136, 191, 395, 447) == 1:
        save.Research[6][round(4 * this._GenINFO[6] + 2)] += -5
        this._UIinventory17[10][1].set_rotation(-27)
        spinImageTo(this._UIinventory17[10][1], 0, 0.25, Easing.backOut)
    this._TRIGGEREDtext = "cb"
    this._customEvent_ResearchStuffs()
if save.MenuType2 == 97 and this._GenINFO[19] == 1:
    this._TRIGGEREDtext = "h"
    this._customEvent_MineheadStuff()
if save.MenuType2 == 102:
    if this._GenINFO[142] == 1 and IsXYmouseWithinBounds(24, 744, 26, 420) == 1:
        this._TRIGGEREDtext = "j"
        this._customEvent_sushistuff()
    if IsXYmouseWithinBounds(909, 956, 152, 195) == 1:
        this._TRIGGEREDtext = "A"
        this._customEvent_sushistuff2()
    if IsXYmouseWithinBounds(752, 800, 149, 192) == 1:
        this._TRIGGEREDtext = "B"
        this._customEvent_sushistuff2()
if save.MenuType2 == 105 and IsXYmouseWithinBounds(576, 723, 65, 113) == 1:
    this._TRIGGEREDtext = "a"
    this._customEvent_RG_Stuff()
if save.MenuType2 == 106:
    for index in range(7):
        if index + this._GenINFO[196] < RoyalG("ArmoryUpgUNLOCKED", 0, 0)
            and save.RoyalG[1][round(CustomLists.ArmoryUpg[round(index + this._GenINFO[196])][3])] >= RoyalG("ArmoryUpgCost", round(index + this._GenINFO[196]), 0)
            and save.RoyalG[2][floor(CustomLists.Research[43 = ArmoryUpgradeOrder][round(index + this._GenINFO[196])])] < CustomLists.ArmoryUpg[floor(CustomLists.Research[43 = ArmoryUpgradeOrder][round(index + this._GenINFO[196])])][4]
            and IsXYmouseWithinBounds(800, 900, round(56 + 60 * index), round(102 + 60 * index)) == 1:
            this._GenINFO[204] = round(index + this._GenINFO[196])
            this._TRIGGEREDtext = "b"
            this._customEvent_RG_Stuff()
if save.MenuType2 == 108
    and this._GenINFO[212] == 1
    and IsXYmouseWithinBounds(726, 830, 58, 439) == 1:
    this._TRIGGEREDtext = "k"
    this._customEvent_JellyStuff()
```

**Uses:** `IsXYmouseWithinBounds`, `ResearchStuff`, `RoyalG`, `_customEvent_JellyStuff`, `_customEvent_MineheadStuff`, `_customEvent_RG_Stuff`, `_customEvent_ResearchStuffs`, `_customEvent_sushistuff`, `_customEvent_sushistuff2`, `set_rotation`, `shout`  
**Reads:** `CustomLists`, `MenuType2`, `PixelHelperActor`, `Research`, `RoyalG`  

### _customEvent_JellyStuff

**Tables:** `Research[44][*]`, `Research[49][*]`, `Research[4][*]`

```python
if "a" in this._TRIGGEREDtext:
    for index in range(180):
        this._UIinventory17[89][index].set_alpha(0)
        this._UIinventory17[98][index].set_alpha(0)
    this._UIinventory17[90].set_alpha(0)
    this._UIinventory17[91].set_alpha(0)
    moveImageTo(this._UIinventory17[88], -135, 0, 0.5, Easing.quadOut)
    JellyOperation("CanLvUpUnits", 0, 0)
if "b" in this._TRIGGEREDtext:
    this._UIinventory17[93].set_alpha(0)
    this._UIinventory17[94][0].set_alpha(0)
    this._UIinventory17[94][1].set_alpha(0)
    this._UIinventory17[94][2].set_alpha(0)
    this._UIinventory17[94][3].set_alpha(0)
    this._UIinventory17[94][4].set_alpha(0)
    this._UIinventory17[94][5].set_alpha(0)
if "c" in this._TRIGGEREDtext:
    this._UIinventory17[95].set_alpha(0)
    for index2 in range(len(this._UIinventory17[96])):
        this._UIinventory17[96][index2].set_alpha(0)
if "d" in this._TRIGGEREDtext:
    this._GenINFO[230] = 0
    moveImageTo(this._UIinventory17[88], 0, 0, 0.3, Easing.quadOut)
    for index3 in range(180):
        this._UIinventory17[89][index3].set_alpha(1)
        this._UIinventory17[98][index3].set_alpha(1)
    this._UIinventory17[90].set_alpha(1)
    this._UIinventory17[91].set_alpha(1)
if "e" in this._TRIGGEREDtext:
    this._UIinventory17[93].set_alpha(1)
    this._UIinventory17[94][0].set_alpha(1)
    this._UIinventory17[94][1].set_alpha(1)
    this._UIinventory17[94][2].set_alpha(1)
    this._UIinventory17[94][3].set_alpha(1)
    this._UIinventory17[94][4].set_alpha(1)
    this._UIinventory17[94][5].set_alpha(1)
if "f" in this._TRIGGEREDtext:
    for index4 in range(len(this._UIinventory17[96])):
        if save.Research[7][9] > index4:
            this._UIinventory17[96][index4].set_alpha(1)
if "g" in this._TRIGGEREDtext:
    for index5 in range(6):
        if this._UIinventory17On[94][index5] == 1:
            removeImage(this._UIinventory17[94][index5])
            this._UIinventory17On[94][index5] = 0
        this._UIinventory17[94][index5] = addImgInst("JellyUpg"
          + CustomLists.Research[44 = JellyUpgradeOrder][round(this._GenINFO[215]
          + index5)] + ".png")
        if save.Lv0[20] < JellyOperation("UpgLvREQ", round(this._GenINFO[215] + index5), 0):
            this._UIinventory17[94][index5] = addImgInst("Blank.png")
        if round(this._GenINFO[215] + index5) >= 1
            and save.Research[17][floor(CustomLists.Research[44 = JellyUpgradeOrder][round(this._GenINFO[215] + index5 - 1)])] == 0:
            this._UIinventory17[94][index5] = addImgInst("Blank.png")
        attachImageToActor(this._UIinventory17[94][index5], this.actor, 154, round(61
          + 67 * index5), 1)
        this._UIinventory17On[94][index5] = 1
if "h" in this._TRIGGEREDtext:
    for index6 in range(180):
        if this._UIinventory17On[89][index6] == 1:
            removeImage(this._UIinventory17[89][index6])
        if JellyOperation("SlotUnlocked", index6, 0) == 1:
            this._UIinventory17[89][index6] = addImgInst("JellySq0_"
              + floor(save.Research[7][9] / 12)
              + ".png")
        else:
            this._UIinventory17[89][index6] = addImgInst("JellySq1_"
              + floor(save.Research[7][9] / 12)
              + ".png")
        if str(index6) in "61 62 63 64 79 80 81 82 97 98 99 100 115 116 117 118".split(" "):
            this._UIinventory17[89][index6] = addImgInst("Blank.png")
        attachImageToActor(this._UIinventory17[89][index6], this.actor, round(170
          + 37 * (index6 - 18 * floor(index6 / 18))), round(61
          + 37 * floor(index6 / 18)), 1)
        this._UIinventory17On[89][index6] = 1
        bringImageToFront(this._UIinventory17[90])
if "i" in this._TRIGGEREDtext:
    for i in range(180):
        if this._UIinventory17On[98][i] == 1:
            removeImage(this._UIinventory17[98][i])
            this._UIinventory17On[98][i] = 0
        if save.Research[14][i] >= 0:
            this._UIinventory17[98][i] = addImgInst("JellyUnit"
              + save.Research[14][i] + ".png")
            attachImageToActor(
                this._UIinventory17[98][i], this.actor,
                round(
                    37 * JellyOperation("UnitOffset", save.Research[14][i], 0)
                      + 37 * (i - 18 * floor(i / 18))
                      + 170
                ),
                round(
                    61
                    + 37 * JellyOperation("UnitOffset", save.Research[14][i], 0)
                      + 37 * floor(i / 18)
                ), 1
            )
            GrowImgInstREAL(this._UIinventory17[98][i], 0, 0, 0, "OriginCentered")
            this._UIinventory17On[98][i] = 1
    this._GenINFO[233][0] = 0
    this._GenINFO[233][1] = 0
    this._GenINFO[233][2] = 0
    this._GenINFO[233][3] = 0
    this._GenINFO[233][4] = 0
    this._GenINFO[233][5] = 0
    this._GenINFO[233][6] = 0
    this._GenINFO[233][7] = 0
    this._GenINFO[233][8] = 0
    for i in range(180):
        if save.Research[14][i] >= 0:
            this._GenINFO[233][floor(save.Research[14][i])] = round(this._GenINFO[233][floor(save.Research[14][i])]
              + 1)
    if JellyOperation("UpgradeQTY", 14, 0) >= 1:
        e = 0
        while e < 9:
            i = e
            e += 1
            if i != 5:
                this._GenINFO[233][i] = round(this._GenINFO[233][i]
                  + floor(this._GenINFO[233][i] / 3))
    this._GenINFO[243] = []
    if JellyOperation("UpgradeQTY", 13, 0) >= 1:
        for index7 in range(180):
            if save.Research[14][index7] >= 0
                and str(index7) in "43 44 45 46 60 65 78 83 96 101 114 119 133 134 135 136".split(" "):
                this._GenINFO[243].push(index7)
    this._GenINFO[234] = []
    this._DL3 = []
    this._DL1 = []
    for i in range(180):
        if save.Research[14][i] == 3:
            this._DL3.push(round(i + -36))
            this._DL3.push(round(i + -19))
            this._DL3.push(round(i + -17))
            this._DL3.push(round(i + 17))
            this._DL3.push(round(i + 19))
            this._DL3.push(round(i + 36))
            if i % 18 > 1:
                this._DL3.push(round(i + -2))
            if i % 18 < 16:
                this._DL3.push(round(i + 2))
    for i in range(180):
        this._DRI = i
        if save.Research[14][i] >= 0:
            this._DL2 = str(CustomLists.Research[49 = JellyCellShapes][floor(save.Research[14][floor(this._DRI)])]).split(",")
            for index8 in range(len(this._DL2)):
                if round(this._DRI + this._DL2[index8]) in this._DL3:
                    if this._DRI not in this._DL1:
                        this._DL1.push(this._DRI)
    for i in range(len(this._DL1)):
        this._DRI = this._DL1[i]
        this._DL2 = str(CustomLists.Research[49 = JellyCellShapes][floor(save.Research[14][floor(this._DRI)])]).split(",")
        for index9 in range(len(this._DL2)):
            if round(this._DRI + this._DL2[index9]) not in this._GenINFO[234]:
                this._GenINFO[234].push(round(this._DRI + this._DL2[index9]))
    this._GenINFO[235] = []
    this._DL3 = []
    this._DL1 = []
    for i in range(180):
        if save.Research[14][i] == 5:
            this._DL3.push(round(i + -18))
            this._DL3.push(round(i + 18))
            if i % 18 > 0:
                this._DL3.push(round(i + -1))
            if i % 18 < 17:
                this._DL3.push(round(i + 1))
    for i in range(180):
        this._DRI = i
        if save.Research[14][i] >= 0:
            this._DL2 = str(CustomLists.Research[49 = JellyCellShapes][floor(save.Research[14][floor(this._DRI)])]).split(",")
            for index10 in range(len(this._DL2)):
                if round(this._DRI + this._DL2[index10]) in this._DL3:
                    if this._DRI not in this._DL1:
                        this._DL1.push(this._DRI)
    for i in range(len(this._DL1)):
        this._DRI = this._DL1[i]
        this._DL2 = str(CustomLists.Research[49 = JellyCellShapes][floor(save.Research[14][floor(this._DRI)])]).split(",")
        for index11 in range(len(this._DL2)):
            if round(this._DRI + this._DL2[index11]) not in this._GenINFO[235]:
                this._GenINFO[235].push(round(this._DRI + this._DL2[index11]))
if "j" in this._TRIGGEREDtext:
    for index12 in range(len(this._GenINFO[224])):
        removeImage(this._GenINFO[224][index12][0])
    this._GenINFO[224] = []
if "k" in this._TRIGGEREDtext:
    e = 0
    while e < 6:
        i = e++
        this._DRI = i
        if JellyOperation("CanWeBuyUpg", round(this._DRI + this._GenINFO[215]), 0) == 1
            and IsXYmouseWithinBounds(726, 830, 63 + 67 * this._DRI, 113 + 67 * this._DRI) == 1
            and save.Lv0[20] >= JellyOperation("UpgLvREQ", round(this._DRI + this._GenINFO[215]), 0):
            save.Research[7][11] -= JellyOperation("UpgCost", round(this._DRI
              + this._GenINFO[215]), 0)
            save.Research[17][floor(CustomLists.Research[44 = JellyUpgradeOrder][round(this._DRI
              + this._GenINFO[215])])] = round(save.Research[17][floor(CustomLists.Research[44 = JellyUpgradeOrder][round(this._DRI
              + this._GenINFO[215])])] + 1)
            if CustomLists.Research[44 = JellyUpgradeOrder][round(this._DRI + this._GenINFO[215])] == 33
                or CustomLists.Research[44 = JellyUpgradeOrder][round(this._DRI + this._GenINFO[215])] == 32:
                e = cache.DNSM
                if cache.DNSM.CellLV_tot is set:
                    e = cache.DNSM
                    if cache.DNSM.CellLV_tot is set:
                        deletee.CellLV_tot
            else:
                CustomLists.Research[4][round(this._DRI + this._GenINFO[215])]
            break
```

**Uses:** `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `JellyOperation`, `addImgInst`, `push`, `set_alpha`, `split`  
**Reads:** `CustomLists`, `DNSM`, `Lv0`, `Research`  

### _customEvent_MineheadStuff

**Tables:** `Research[11][*]`, `Research[12][*]`, `Research[13][*]`, `Research[17][*]`, `Research[18][*]`, `Research[21][*]`, `Research[22][*]`

```python
Research_entry2 = CustomLists.Research[11][floor(Minehead("MineheadID", this._GenINFO[20], 0))]
Research_entry = CustomLists.Research[13][floor(CustomLists.Research[12][floor(Minehead("MineheadID", this._GenINFO[20], 0))])]
if "a" in this._TRIGGEREDtext:
    this._UIinventory17[14].set_alpha(0)
    this._UIinventory17[15].set_alpha(0)
    this._UIinventory17[16].set_alpha(0)
    for index in range(len(this._UIinventory17On[32])):
        if this._UIinventory17On[32][index] == 1:
            removeImage(this._UIinventory17[32][index])
            this._UIinventory17On[32][index] = 0
if "b" in this._TRIGGEREDtext:
    this._UIinventory17[14].set_alpha(1)
    this._UIinventory17[15].set_alpha(0.5)
    this._UIinventory17[16].set_alpha(1)
    if this._UIinventory17On[16] == 1:
        removeImage(this._UIinventory17[16])
    this._UIinventory17[16] = addImgInst("MineH"
      + Minehead("MineheadID", this._GenINFO[20], 0)
      + ".png")
    GrowImgInstREAL(this._UIinventory17[16], 0, 0, 0, "OriginCentered")
    attachImageToActor(
        this._UIinventory17[16], this.actor,
        round(
            579
            + str(CustomLists.Research[21][floor(CustomLists.Research[12][floor(Minehead("MineheadID", this._GenINFO[20], 0))])]).split(",")[0]
        ),
        round(
            231
            + str(CustomLists.Research[21][floor(CustomLists.Research[12][floor(Minehead("MineheadID", this._GenINFO[20], 0))])]).split(",")[1]
        ), 1
    )
    this._UIinventory17On[16] = 1
    GrowImgInstREAL(this._UIinventory17[16], 2
      * Research_entry, 2 * Research_entry, 0.35, "None")
    this._UIinventory17[16].set_rotation(45)
    spinImageTo(this._UIinventory17[16], 0, 1.3, Easing.elasticOut)
    for s in range(len(this._UIinventory17On[32])):
        if this._UIinventory17On[32][s] == 1:
            removeImage(this._UIinventory17[32][s])
            this._UIinventory17On[32][s] = 0
    this._UIinventory17[32] = []
    this._UIinventory17On[32] = []
    this._DT1 = str(Research_entry2).toUpperCase()
    for s in range(len(this._DT1)):
        this._UIinventory17[32].push(getExternalImage(this._DT1.charAt(s)
          + "_w.png").clone())
        this._DL1 = str(CustomLists.Research[18][floor(CustomLists.Research[17][floor(Minehead("MineheadID", this._GenINFO[20], 0))])]).split(";")
        r = this._UIinventory17[32][s]
        temp = 255
        o = 255
        u = 255
        if null == u:
            u = 0
        if null == o:
            o = 0
        if null == temp:
            temp = 0
        g = floor(str(this._DL1[0]).split(",")[0])
        l = floor(str(this._DL1[0]).split(",")[1])
        d = floor(str(this._DL1[0]).split(",")[2])
        if null == d:
            d = 0
        if null == l:
            l = 0
        if null == g:
            g = 0
        imageSwapColor(r, temp << 16 | o << 8 | u, g << 16 | l << 8 | d)
        r = this._UIinventory17[32][s]
        u = 235
        o = 232
        temp = 133
        g = floor(str(this._DL1[1]).split(",")[0])
        l = floor(str(this._DL1[1]).split(",")[1])
        d = floor(str(this._DL1[1]).split(",")[2])
        if null == d:
            d = 0
        if null == l:
            l = 0
        if null == g:
            g = 0
        imageSwapColor(r, temp << 16 | o << 8 | u, g << 16 | l << 8 | d)
        r = this._UIinventory17[32][s]
        u = 0
        o = 0
        temp = 0
        if null == o:
            o = 0
        if null == temp:
            temp = 0
        g = floor(str(this._DL1[2]).split(",")[0])
        l = floor(str(this._DL1[2]).split(",")[1])
        d = floor(str(this._DL1[2]).split(",")[2])
        if null == d:
            d = 0
        if null == l:
            l = 0
        if null == g:
            g = 0
        imageSwapColor(r, temp << 16 | o << 8 | u, g << 16 | l << 8 | d)
        this._UIinventory17[32][s] = new BitmapWrapper(new Bitmap(this._UIinventory17[32][s]))
        this._UIinventory17On[32].push(0)
    n = len(this._UIinventory17[32])
    for s in range(n):
        GrowImgInstREAL(this._UIinventory17[32][s], 0, 0, 0, "OriginCentered")
        attachImageToActor(this._UIinventory17[32][s], this.actor, round(359
          - 18 * len(this._UIinventory17[32])
          + 36 * s), 204, 1)
        this._UIinventory17On[32][s] = 1
        this._UIinventory17[32][s].set_alpha(0)
        fadeImageTo(this._UIinventory17[32][s], 1, 0.1 + 0.07 * s, Easing.expoIn)
        AdjustImgInst("width", this._UIinventory17[32][s], -100)
        AdjustImgInst("height", this._UIinventory17[32][s], -100)
        GrowImgInstREAL(this._UIinventory17[32][s], 400, 400, 1.1
          + 0.07 * s, "Back Out")
    this._UIinventory17[25] = []
    this._UIinventory17On[25] = []
    this._DL1 = str(CustomLists.Research[22][floor(CustomLists.Research[17][floor(Minehead("MineheadID", this._GenINFO[20], 0))])]).split(";")
    for s in range(3):
        this._UIinventory17[25].push(getExternalImage("MineHeada.png").clone())
        r = this._UIinventory17[25][s]
        u = 172
        o = 165
        temp = 144
        g = floor(str(this._DL1[0]).split(",")[0])
        l = floor(str(this._DL1[0]).split(",")[1])
        d = floor(str(this._DL1[0]).split(",")[2])
        if null == d:
            d = 0
        if null == l:
            l = 0
        if null == g:
            g = 0
        imageSwapColor(r, temp << 16 | o << 8 | u, g << 16 | l << 8 | d)
        r = this._UIinventory17[25][s]
        u = 154
        o = 145
        temp = 122
        g = floor(str(this._DL1[1]).split(",")[0])
        l = floor(str(this._DL1[1]).split(",")[1])
        d = floor(str(this._DL1[1]).split(",")[2])
        if null == d:
            d = 0
        if null == l:
            l = 0
        if null == g:
            g = 0
        imageSwapColor(r, temp << 16 | o << 8 | u, g << 16 | l << 8 | d)
        r = this._UIinventory17[25][s]
        u = 135
        o = 125
        temp = 102
        g = floor(str(this._DL1[2]).split(",")[0])
        l = floor(str(this._DL1[2]).split(",")[1])
        d = floor(str(this._DL1[2]).split(",")[2])
        if null == d:
            d = 0
        if null == l:
            l = 0
        if null == g:
            g = 0
        imageSwapColor(r, temp << 16 | o << 8 | u, g << 16 | l << 8 | d)
        n = this._UIinventory17[25][s]
        o = 112
        temp = 103
        r = 86
        u = floor(str(this._DL1[3]).split(",")[0])
        g = floor(str(this._DL1[3]).split(",")[1])
        l = floor(str(this._DL1[3]).split(",")[2])
        if null == l:
            l = 0
        if null == g:
            g = 0
        if null == u:
            u = 0
        imageSwapColor(n, r << 16 | temp << 8 | o, u << 16 | g << 8 | l)
        this._UIinventory17[25][s] = new BitmapWrapper(new Bitmap(this._UIinventory17[25][s]))
        GrowImgInstREAL(this._UIinventory17[25][s], 0, 0, 0, "OriginCentered")
        attachImageToActor(this._UIinventory17[25][s], this.actor, 876, 147, 1)
        this._UIinventory17On[25][s] = 1
        this._UIinventory17[25][s].set_alpha(0)
        AdjustImgInst("width", this._UIinventory17[25][s], 200)
        AdjustImgInst("height", this._UIinventory17[25][s], 200)
if "c" in this._TRIGGEREDtext:
    this._UIinventory17[19].set_alpha(0)
    this._UIinventory17[17][0].set_alpha(0)
    this._UIinventory17[17][1].set_alpha(0)
    this._UIinventory17[17][2].set_alpha(0)
    this._UIinventory17[17][3].set_alpha(0)
    this._UIinventory17[17][4].set_alpha(0)
    this._UIinventory17[17][5].set_alpha(0)
    if this._UIinventory17On[18][0] == 1:
        this._UIinventory17[18][0].set_alpha(0)
    if this._UIinventory17On[18][1] == 1:
        this._UIinventory17[18][1].set_alpha(0)
    if this._UIinventory17On[18][2] == 1:
        this._UIinventory17[18][2].set_alpha(0)
    if this._UIinventory17On[18][3] == 1:
        this._UIinventory17[18][3].set_alpha(0)
    if this._UIinventory17On[18][4] == 1:
        this._UIinventory17[18][4].set_alpha(0)
    if this._UIinventory17On[18][5] == 1:
        this._UIinventory17[18][5].set_alpha(0)
if "d" in this._TRIGGEREDtext:
    this._GenINFO[26] = -1
    this._GenINFO[27] = -1
    this._UIinventory17[19].set_alpha(1)
    this._UIinventory17[17][0].set_alpha(1)
    this._UIinventory17[17][1].set_alpha(1)
    this._UIinventory17[17][2].set_alpha(1)
    this._UIinventory17[17][3].set_alpha(1)
    this._UIinventory17[17][4].set_alpha(1)
    this._UIinventory17[17][5].set_alpha(1)
if "e" in this._TRIGGEREDtext:
    for index2 in range(32):
        this._UIinventory17[20][index2].set_alpha(0)
if "f" in this._TRIGGEREDtext:
    this._GenINFO[26] = -1
    this._GenINFO[27] = -1
    for index3 in range(floor(min(32, save.Research[7][4]))):
        this._UIinventory17[20][index3].set_alpha(1)
if "g" in this._TRIGGEREDtext:
    for index4 in range(6):
        if this._UIinventory17On[18][index4] == 1:
            removeImage(this._UIinventory17[18][index4])
            this._UIinventory17On[18][index4] = 0
        this._UIinventory17[18][index4] = addImgInst("MineUpg"
          + round(this._GenINFO[23] + index4)
          + ".png")
        if save.Lv0[20] < Minehead("UpgLvREQ", round(this._GenINFO[23] + index4), 0):
            this._UIinventory17[18][index4] = addImgInst("Blank.png")
        attachImageToActor(
            this._UIinventory17[18][index4],
            save.PixelHelperActor[27], 132, round(147 + 52 * index4), 1
        )
        this._UIinventory17On[18][index4] = 1
if "h" in this._TRIGGEREDtext:
    for index5 in range(6):
        this._DRI = index5
        if Minehead("CanWeBuyUpg", round(this._DRI + this._GenINFO[23]), 0) == 1
            and IsXYmouseWithinBounds(599, 697, 148 + 52 * this._DRI, 189 + 52 * this._DRI) == 1
            and save.Lv0[20] >= Minehead("UpgLvREQ", round(this._DRI + this._GenINFO[23]), 0):
            save.Research[7][5] -= Minehead("UpgCost", round(this._DRI
              + this._GenINFO[23]), 0)
            save.Research[8][round(this._DRI
              + this._GenINFO[23])] = round(save.Research[8][round(this._DRI
              + this._GenINFO[23])] + 1)
            if this._GenINFO[37] < 90:
                this._GenINFO[37] = 180 - this._GenINFO[37]
            break
if "i" in this._TRIGGEREDtext:
    GrowImgInstREAL(this._UIinventory17[11], 115, 100, 1.5, "None")
    AdjustImgInst("width", this._UIinventory17[26], 87)
    GrowImgInstREAL(this._UIinventory17[26], 100, 100, 1.5, "None")
    fadeImageTo(this._UIinventory17[26], 1, 1.5, Easing.expoIn)
    spinImageTo(this._UIinventory17[31], 160, 1, Easing.backIn)
    moveImageBy(this._UIinventory17[31], 0, -20, 0.3, Easing.linear)
    moveImageBy(this._UIinventory17[16], 246, -69, 1.3, Easing.backIn)
    spinImageTo(this._UIinventory17[16], -30, 0.6, Easing.quadOut)
    runLater(1500, this.actor) given i:
        runLater(0, this.actor):
            this._UIinventory17[25][0].set_alpha(1)
            moveImageBy(this._UIinventory17[25][0], 0, 260, 1, Easing.linear)
        runLater(70, this.actor):
            this._UIinventory17[25][1].set_alpha(1)
            moveImageBy(this._UIinventory17[25][1], 0, 160, 1, Easing.linear)
        runLater(140, this.actor):
            this._UIinventory17[25][2].set_alpha(1)
            moveImageBy(this._UIinventory17[25][2], 0, 60, 1, Easing.linear)
    runLater(1300, this.actor):
        if this._UIinventory17On[16] == 1:
            spinImageTo(this._UIinventory17[16], 0, 0.5, Easing.elasticOut)
    for s in range(22):
        this._DN1 = s + 11
        if str(this._DN1) not in "11 21 22 23 16 30 31".split(" "):
            if str(this._DN1) in "11 12 14 15 16 19 21 22 23 24 26 30 31".split(" "):
                if this._UIinventory17On[floor(this._DN1)] == 1:
                    this._UIinventory17[floor(this._DN1)].set_alpha(0)
            else:
                for index6 in range(len(this._UIinventory17[floor(this._DN1)])):
                    if this._UIinventory17On[floor(this._DN1)][index6] == 1:
                        this._UIinventory17[floor(this._DN1)][index6].set_alpha(0)
    for s in range(floor(Minehead("Mines_Opp", this._GenINFO[20], 0) + 1)):
        if this._UIinventory17On[29][s] == 1:
            removeImage(this._UIinventory17[29][s])
        if s < Minehead("Mines_Opp", this._GenINFO[20], 0):
            this._UIinventory17[29][s] = addImgInst("MineTile0.png")
            GrowImgInstREAL(this._UIinventory17[29][s], 0, 0, 0, "OriginCentered")
            attachImageToActor(this._UIinventory17[29][s], this.actor, randomInt(170, 550), randomInt(130, 380), 1)
            AdjustImgInst("width", this._UIinventory17[29][s], 0)
            AdjustImgInst("height", this._UIinventory17[29][s], 0)
            GrowImgInstREAL(
                this._UIinventory17[29][s], 100, 100, 1.1 + s
                * (0.5 / Minehead("Mines_Opp", this._GenINFO[20], 0)), "None"
            )
            moveImageTo(
                this._UIinventory17[29][s], this._GenINFO[40], this._GenINFO[41], 1.5
                  + s
                * (0.5 / Minehead("Mines_Opp", this._GenINFO[20], 0)), Easing.backIn
            )
            runLater(
                1000
                * (1.5 + s / Minehead("Mines_Opp", this._GenINFO[20], 0)
                  * 0.5), this.actor
            ):
                if this._UIinventory17On[16] == 1:
                    AdjustImgInst("width", this._UIinventory17[16], 2.2
                      * Research_entry)
                    AdjustImgInst("height", this._UIinventory17[16], 2.2
                      * Research_entry)
                    GrowImgInstREAL(this._UIinventory17[16], 2
                      * Research_entry, 2 * Research_entry, 0.2, "Back In")
        else:
            this._UIinventory17[29][s] = addImgInst("MineTileTop0.png")
            GrowImgInstREAL(this._UIinventory17[29][s], 0, 0, 0, "OriginCentered")
            attachImageToActor(this._UIinventory17[29][s], this.actor, floor(this._GenINFO[40]), floor(this._GenINFO[41]), 1)
            this._UIinventory17[29][s].set_alpha(0)
        this._UIinventory17On[29][s] = 1
if "j" in this._TRIGGEREDtext:
    this._GenINFO[29] = 0
    this._GenINFO[45] = 0
    this._GenINFO[46] = 0
    this._GenINFO[50] = 0
    this._GenINFO[136] = 1
    this._GenINFO[51] = []
    this._DN1 = 27
    for temp in range(len(this._UIinventory17On[floor(this._DN1)])):
        if this._UIinventory17On[floor(this._DN1)][temp] == 1:
            removeImage(this._UIinventory17[floor(this._DN1)][temp])
            this._UIinventory17On[floor(this._DN1)][temp] = 0
    this._DN1 = 28
    for temp in range(len(this._UIinventory17On[floor(this._DN1)])):
        if this._UIinventory17On[floor(this._DN1)][temp] == 1:
            removeImage(this._UIinventory17[floor(this._DN1)][temp])
            this._UIinventory17On[floor(this._DN1)][temp] = 0
    this._DN1 = 29
    for temp in range(len(this._UIinventory17On[floor(this._DN1)])):
        if this._UIinventory17On[floor(this._DN1)][temp] == 1:
            removeImage(this._UIinventory17[floor(this._DN1)][temp])
            this._UIinventory17On[floor(this._DN1)][temp] = 0
    for s in range(72):
        this._DN1 = floor(
            1
            + min(
                min(12, Minehead("UpgradeQTY", 3, 0) / 150) + randomFloat(),
                Minehead("UpgradeQTY", 1, 0)
            )
        )
        for index7 in range(17):
            if not (round(this._DN1) <= round(Minehead("UpgradeQTY", 1, 0))
                and randomFloat() < 0.14 + min(0.06, Minehead("UpgradeQTY", 3, 0) / 2000) + min(0.5, Minehead("UpgradeQTY", 3, 0) / (Minehead("UpgradeQTY", 3, 0) + 1500) * 0.5)):
                break
            this._DN1 = round(this._DN1 + 1)
        this._GenINFO[32][s] = this._DN1
        if Minehead("UpgradeQTY", 3, 0) > 10 and randomInt(1, 5000) == 1:
            this._GenINFO[32][s] = 19
        this._GenINFO[33][s] = 0
        this._GenINFO[48][s] = 0
    for s in range(floor(Minehead("TotalTiles", 0, 0))):
        if randomFloat() < 0.05 + Minehead("UpgradeQTY", 13, 0) / (Minehead("UpgradeQTY", 13, 0) + 1000) * 0.08
            and Minehead("UpgradeQTY", 12, 0) > 0:
            this._DN1 = floor(min(3, Minehead("UpgradeQTY", 13, 0) / 400)
              + randomFloat())
            for index8 in range(9):
                if not (round(this._DN1 + 1) < round(Minehead("UpgradeQTY", 12, 0))
                    and randomFloat() < 0.18 + min(0.07, Minehead("UpgradeQTY", 13, 0) / 2000) + Minehead("UpgradeQTY", 13, 0) / (Minehead("UpgradeQTY", 13, 0) + 1200) * 0.3):
                    break
                this._DN1 = round(this._DN1 + 1)
            this._GenINFO[32][s] = round(min(29, 20 + this._DN1))
        if randomFloat() < Minehead("JackpotOdds", 0, 0)
            and 30 not in this._GenINFO[32]:
            this._GenINFO[32][s] = 30
        if randomFloat() < 0.07 + Minehead("UpgradeQTY", 18, 0) / (Minehead("UpgradeQTY", 18, 0) + 1000) * 0.1
            and Minehead("UpgradeQTY", 17, 0) > 0:
            this._DN1 = floor(min(3, Minehead("UpgradeQTY", 18, 0) / 400)
              + randomFloat())
            r = 0
            while r < 9
                and (r++, round(this._DN1 + 1) < round(Minehead("UpgradeQTY", 17, 0)) and randomFloat() < 0.14 + min(0.06, Minehead("UpgradeQTY", 18, 0) / 2000) + Minehead("UpgradeQTY", 18, 0) / (Minehead("UpgradeQTY", 18, 0) + 1200) * 0.25):
                this._DN1 = round(this._DN1 + 1)
            this._GenINFO[32][s] = round(min(49, 40 + this._DN1))
    for s in range(floor(min(Minehead("TotalTiles", 0, 0), Minehead("Mines_Opp", this._GenINFO[20], 0)))):
        this._DN1 = randomInt(0, round(Minehead("TotalTiles", 0, 0) - 1))
        while this._GenINFO[32][floor(this._DN1)] == 0:
            this._DN1 = randomInt(0, round(Minehead("TotalTiles", 0, 0) - 1))
        this._GenINFO[32][floor(this._DN1)] = 0
    this._DN7 = this._GenINFO[38]
    this._GenINFO[42] = []
    for s in range(floor(Minehead("TotalTiles", 0, 0))):
        this._UIinventory17[27][s] = addImgInst("MineTileBG.png")
        if randomFloat() < Minehead("BluecrownOdds", 0, 0)
            and this._GenINFO[32][s] != 0:
            this._GenINFO[48][s] = 1
            this._UIinventory17[27][s] = addImgInst("MineTileBGb.png")
        this._UIinventory17[28][s] = addImgInst("MineTile"
          + this._GenINFO[32][s] + ".png")
        this._UIinventory17[29][s] = addImgInst("MineTileTop0.png")
        if this._DN7 > 0
            and this._GenINFO[32][s] != 0
            and randomFloat() < max(2, randomFloatBetween(0.12, 0.4) * Minehead("GoldTilesTotal", 0, 0)) / Minehead("TotalTiles", 0, 0):
            this._UIinventory17[29][s] = addImgInst("MineTileTop1.png")
            this._GenINFO[42].push(s)
            this._DN7 = round(this._DN7 - 1)
        GrowImgInstREAL(this._UIinventory17[27][s], 0, 0, 0, "OriginCentered")
        GrowImgInstREAL(this._UIinventory17[28][s], 0, 0, 0, "OriginCentered")
        GrowImgInstREAL(this._UIinventory17[29][s], 0, 0, 0, "OriginCentered")
    for s in range(floor(Minehead("TotalTiles", 0, 0))):
        this._DN1 = s
        attachImageToActor(this._UIinventory17[27][floor(this._DN1)], this.actor, floor(this._GenINFO[40]), floor(this._GenINFO[41]), 1)
        this._UIinventory17[27][floor(this._DN1)].set_alpha(0)
        this._UIinventory17On[27][floor(this._DN1)] = 1
        attachImageToActor(this._UIinventory17[28][floor(this._DN1)], this.actor, floor(this._GenINFO[40]), floor(this._GenINFO[41]), 1)
        this._UIinventory17[28][floor(this._DN1)].set_alpha(0)
        this._UIinventory17On[28][floor(this._DN1)] = 1
        attachImageToActor(this._UIinventory17[29][floor(this._DN1)], this.actor, floor(this._GenINFO[40]), floor(this._GenINFO[41]), 1)
        this._UIinventory17[29][floor(this._DN1)].set_alpha(0)
        this._UIinventory17On[29][floor(this._DN1)] = 1
    n = floor(Minehead("TotalTiles", 0, 0))
    for s in range(n):
        this._DN1 = s
        for index9 in range(3):
            moveImageTo(
                this._UIinventory17[round(27 + index9)][floor(this._DN1)],
                Minehead("Tiles_XY", this._DN1, 0),
                Minehead("Tiles_XY", this._DN1, 1), 0.2 + 1
                / Minehead("TotalTiles", 0, 0) * this._DN1, Easing.quadInOut
            )
            if index9 == 2:
                fadeImageTo(
                    this._UIinventory17[round(27 + index9)][floor(this._DN1)], 1, 0.2
                      + 1
                    / Minehead("TotalTiles", 0, 0) * this._DN1, Easing.quadInOut
                )
        bringImageToFront(this._UIinventory17[27][floor(Minehead("TotalTiles", 0, 0)
          - (this._DN1 + 1))])
        bringImageToFront(this._UIinventory17[28][floor(Minehead("TotalTiles", 0, 0)
          - (this._DN1 + 1))])
        bringImageToFront(this._UIinventory17[29][floor(Minehead("TotalTiles", 0, 0)
          - (this._DN1 + 1))])
    runLater(1600, this.actor) given t:
        if this._GenINFO[29] == 0:
            this._GenINFO[29] = 1
            for index10 in range(floor(Minehead("TotalTiles", 0, 0))):
                this._DN1 = index10
                this._UIinventory17[27][floor(this._DN1)].set_alpha(1)
                this._UIinventory17[28][floor(this._DN1)].set_alpha(1)
if "k" in this._TRIGGEREDtext:
    this._DN1 = StringTools.replace(this._TRIGGEREDtext, "k", "")
    if this._GenINFO[33][floor(this._DN1)] == 0:
        this._DN6 = 0
        if this._GenINFO[32][floor(this._DN1)] == 0
            and randomFloat() < 0.6
            and this._GenINFO[135] < ResearchStuff("Grid_Bonus", 166, 1)
            and this._GenINFO[136] == 0.5:
            this._DN6 = 1
        this._DN2 = randomInt(4, 6) * pow(-1, randomInt(1, 2))
        if this._DN6 == 0:
            spinImageBy(this._UIinventory17[29][floor(this._DN1)], 72
              * this._DN2, 1, Easing.linear)
        this._DN2 = randomInt(1, 360)
        if this._DN6 == 0:
            moveImageBy(
                this._UIinventory17[29][floor(this._DN1)], 50
                * Math.cos(0.01745329251994278 * this._DN2), 50
                * Math.sin(0.01745329251994278
                  * this._DN2), randomFloatBetween(0.3, 0.5), Easing.linear
            )
            fadeImageTo(this._UIinventory17[29][floor(this._DN1)], 0, randomFloatBetween(0.2, 0.3), Easing.linear)
            bringImageToFront(this._UIinventory17[29][floor(this._DN1)])
            this._GenINFO[33][floor(this._DN1)] = 1
        if this._GenINFO[48][floor(this._DN1)] == 1:
            this._GenINFO[49] = round(this._GenINFO[49] + 1)
            if this._GenINFO[49] >= 3:
                this._GenINFO[49] = 0
                this._GenINFO[50] = round(this._GenINFO[50] + 1)
        if this._DN1 in this._GenINFO[42]:
            this._GenINFO[38] -= 1
        if this._GenINFO[32][floor(this._DN1)] == 0:
            if this._GenINFO[47] == 0:
                if this._DN6 == 1:
                    this._GenINFO[135] = round(this._GenINFO[135] + 1)
                    this._UIinventory17[29][floor(this._DRI)].set_rotation(60)
                    spinImageTo(this._UIinventory17[29][floor(this._DRI)], 0, 2, Easing.elasticOut)
                elif this._GenINFO[43] > 0:
                    this._GenINFO[43] = round(this._GenINFO[43] - 1)
                else:
                    if Minehead("CurrentOutgoingDMG", 0, 0) == 0:
                        save.OptionsListAccount[596] = round(save.OptionsListAccount[596]
                          + 1)
                    this._GenINFO[30] = round(this._GenINFO[30] - 1)
                    for index11 in range(floor(Minehead("TotalTiles", 0, 0))):
                        this._DRI = index11
                        this._DN2 = randomInt(15, 40) * pow(-1, randomInt(1, 2))
                        this._DN3 = randomFloatBetween(0.3, 0.42)
                        this._UIinventory17[27][floor(this._DRI)].set_rotation(this._DN2)
                        spinImageTo(this._UIinventory17[27][floor(this._DRI)], 0, this._DN3, Easing.backOut)
                        this._UIinventory17[28][floor(this._DRI)].set_rotation(this._DN2)
                        spinImageTo(this._UIinventory17[28][floor(this._DRI)], 0, this._DN3, Easing.backOut)
                        this._UIinventory17[29][floor(this._DRI)].set_rotation(this._DN2)
                        spinImageTo(this._UIinventory17[29][floor(this._DRI)], 0, this._DN3, Easing.backOut)
                    this._UIinventory17[33].set_alpha(1)
                    fadeImageTo(this._UIinventory17[33], 0, 1, Easing.quadIn)
                    this._TRIGGEREDtext = "l"
                    this._customEvent_MineheadStuff()
                    if this._GenINFO[30] == 1 and Minehead("UpgradeQTY", 19, 0) >= 1:
                        this._GenINFO[43] = 1
        elif this._GenINFO[32][floor(this._DN1)] == 30:
            this._DN7 = Minehead("JackpotTiles", 0, 0)
            for index12 in range(1000):
                if this._DN7 <= 0:
                    break
                this._DN6 = randomInt(0, floor(Minehead("TotalTiles", 0, 0) - 1))
                if this._GenINFO[32][floor(this._DN6)] != 0
                    and this._GenINFO[33][floor(this._DN6)] == 0:
                    this._TRIGGEREDtext = "k" + this._DN6
                    this._customEvent_MineheadStuff()
                    this._DN7 -= 1
        elif this._GenINFO[32][floor(this._DN1)] >= 40
            and this._GenINFO[32][floor(this._DN1)] < 50:
            this._GenINFO[39] += "10 20 50 100 200 500 1000 2000 5000 10000".split(" ")[round(this._GenINFO[32][floor(this._DN1)]
              - 40)]
elif "l" in this._TRIGGEREDtext:
    this._GenINFO[29] = 2
    if this._GenINFO[30] <= 0:
        moveImageBy(this._UIinventory17[21], randomInt(60, 100)
          * pow(-1, randomInt(1, 2)), randomInt(60, 100)
          * pow(-1, randomInt(1, 2)), 2, Easing.quadOut)
        fadeImageTo(this._UIinventory17[21], 0, 2, Easing.quadIn)
        moveImageBy(this._UIinventory17[22], randomInt(60, 100)
          * pow(-1, randomInt(1, 2)), randomInt(60, 100)
          * pow(-1, randomInt(1, 2)), 2, Easing.quadOut)
        fadeImageTo(this._UIinventory17[22], 0, 2, Easing.quadIn)
        moveImageBy(this._UIinventory17[23], randomInt(60, 100)
          * pow(-1, randomInt(1, 2)), randomInt(60, 100)
          * pow(-1, randomInt(1, 2)), 2, Easing.quadOut)
        fadeImageTo(this._UIinventory17[23], 0, 2, Easing.quadIn)
        runLater(3000, this.actor) given t:
            save.MenuType2 = 0
            save.DummyText3 = "KillDialogueOnClick"
            if this._GenINFO[20] == 30:
                this._DT1 = "Face_it_kid,_you'll_never_win_against_me._I'm_unbreakable,_unmistakeable,_highly_capable,_and_you_ain't_nonna_that."
            elif randomInt(1, 4) == 1:
                this._DT1 = "Oh_leave_me_out_of_it,_don't_blame_the_RNG!temp"
                  + (Research_entry2 + "_has_beaten_many_a_player_better_than_yourself.")
            elif randomInt(1, 3) == 2:
                this._DT1 = "I_guess_Ol'temp"
                  + (Research_entry2 + "_was_a_bit_too_much_for_ya._You're_gonna_need_a_few_more_upgrades_I_reckon.")
            elif randomInt(1, 3) == 3:
                this._DT1 = "..._and_here_I_was_thinking_that_I'd_never_see_"
                  + (Research_entry2 + "_win_another_game!_Hah!")
            else:
                this._DT1 = "Looks_like_"
                  + (Research_entry2 + "'s_still_got_it!_Well,_for_now_at_least.")
            save.DummyText = str(DialogueETC("Mr._Minehead", this._DT1, 268, getScreenY()
              + 117))
    elif this._GenINFO[31] <= 0:
        this._GenINFO[37] = 1800
        runLater(3000, this.actor) given t:
            save.MenuType2 = 0
            save.DummyText3 = "KillDialogueOnClick"
            this._DT1 = "Down_goes_" + (Research_entry2
              + "!_Your_next_opponent_won't_be_so_easy...")
            save.DummyText = str(DialogueETC("Mr._Minehead", this._DT1, 268, getScreenY()
              + 117))
        save.Research[7][4] = round(save.Research[7][4] + 1)
        save.Research[7][8] = min(round(Minehead("DailyTries", 0, 0)), round(save.Research[7][8]
          + 1))
        spinImageBy(this._UIinventory17[16], 2600, 3, Easing.linear)
        fadeImageTo(this._UIinventory17[16], 0, 3, Easing.linear)
        moveImageBy(this._UIinventory17[16], randomInt(-200, -60), randomInt(-100, 100), 4, Easing.quadOut)
        fadeImageTo(this._UIinventory17[25][0], 0, randomFloatBetween(2, 3), Easing.linear)
        spinImageBy(this._UIinventory17[25][0], pow(-1, randomInt(1, 2))
          * randomInt(2, 5) * 360, 3, Easing.linear)
        moveImageBy(this._UIinventory17[25][0], randomInt(-200, -60), randomInt(-100, 100), 4, Easing.quadOut)
        fadeImageTo(this._UIinventory17[25][1], 0, randomFloatBetween(2, 3), Easing.linear)
        spinImageBy(this._UIinventory17[25][1], pow(-1, randomInt(1, 2))
          * randomInt(2, 5) * 360, 3, Easing.linear)
        moveImageBy(this._UIinventory17[25][1], randomInt(-200, -60), randomInt(-100, 100), 4, Easing.quadOut)
        fadeImageTo(this._UIinventory17[25][2], 0, randomFloatBetween(2, 3), Easing.linear)
        spinImageBy(this._UIinventory17[25][2], pow(-1, randomInt(1, 2))
          * randomInt(2, 5) * 360, 3, Easing.linear)
        moveImageBy(this._UIinventory17[25][2], randomInt(-200, -60), randomInt(-100, 100), 4, Easing.quadOut)
    else:
        runLater(1300, this.actor) given i:
            for index13 in range(floor(Minehead("TotalTiles", 0, 0))):
                this._DN1 = index13
                for index14 in range(3):
                    if index14 == 2:
                        spinImageTo(
                            this._UIinventory17[round(27
                              + index14)][floor(this._DN1)], 0, 0.6
                              + 1
                            / Minehead("TotalTiles", 0, 0) * this._DN1, Easing.expoIn
                        )
                    fadeImageTo(
                        this._UIinventory17[round(27
                          + index14)][floor(this._DN1)], 0, 0.6
                          + 1
                        / Minehead("TotalTiles", 0, 0) * this._DN1, Easing.quadIn
                    )
                    moveImageTo(
                        this._UIinventory17[round(27
                          + index14)][floor(this._DN1)], this._GenINFO[40], this._GenINFO[41], 0.6
                          + 1
                        / Minehead("TotalTiles", 0, 0) * this._DN1, Easing.quadOut
                    )
        runLater(3000, this.actor):
            this._TRIGGEREDtext = "j"
            this._customEvent_MineheadStuff()
if "m" in this._TRIGGEREDtext:
    this._DT1 = StringTools.replace(this._DT1, "{", str(round(Minehead("BonusQTY", StringTools.replace(this._TRIGGEREDtext, "m", ""), 99))))
    this._DT1 = StringTools.replace(
        this._DT1, "}",
        StringTools.replace(
            str(NotateNumber(1 + Minehead("BonusQTY", StringTools.replace(this._TRIGGEREDtext, "m", ""), 99)
              / 100, "MultiplierInfo")), "#", ""
        )
    )
    if StringTools.replace(this._TRIGGEREDtext, "m", "") == 1:
        this._DT1 = StringTools.replace(this._DT1, "$", str(floor(100
          * AFKgainrates("Research"))))
    if StringTools.replace(this._TRIGGEREDtext, "m", "") == 4:
        this._DT1 = StringTools.replace(
            this._DT1, "$",
            StringTools.replace(
                str(NotateNumber(1 + Minehead("WepPowDmgPCT", 0, 0)
                  / 100, "MultiplierInfo")), "#", ""
            )
        )
    if StringTools.replace(this._TRIGGEREDtext, "m", "") == 18:
        this._DT1 = StringTools.replace(
            this._DT1, "$",
            StringTools.replace(
                str(NotateNumber(WorkbenchStuff("TotalGildedBoostio", 0, 0), "MultiplierInfo")), "#", ""
            )
        )
```

**Uses:** `AFKgainrates`, `AdjustImgInst`, `DialogueETC`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `Minehead`, `NotateNumber`, `ResearchStuff`, `WorkbenchStuff`, `_customEvent_MineheadStuff`, `addImgInst`, `charAt`, `clone`, `push`, `set_alpha`, `set_rotation`, `split`, `toUpperCase`  
**Reads:** `CustomLists`, `DummyText`, `DummyText3`, `Lv0`, `MenuType2`, `OptionsListAccount`, `PixelHelperActor`, `Research`  

### _customEvent_RG_Stuff

**Tables:** `ArmoryUpg[*][3]`, `Research[43][*]`

```python
ArmoryUpgradeOrder_entry = CustomLists.Research[43 = ArmoryUpgradeOrder][floor(this._GenINFO[204])]
entry_entry = floor(ArmoryUpgradeOrder_entry)
ArmoryUpg_entry = round(CustomLists.ArmoryUpg[floor(this._GenINFO[204])][3])
if "a" in this._TRIGGEREDtext and this._GenINFO[187] >= 0:
    if save.RoyalG[0][floor(this._GenINFO[187])] == 0:
        if RoyalG("Statue_CanAfford", this._GenINFO[187], 0) == 1:
            removeitems(
                "RGshard" + this._GenINFO[187],
                RoyalG("Statue_Cost", this._GenINFO[187], 0), "InventoryStorage"
            )
            if randomFloat() < RoyalG("StatueUpgOdds", this._GenINFO[187], 0):
                save.RoyalG[0][floor(this._GenINFO[187])] = 1
                runLater(20, this.actor):
                    this._GenINFO[187] = -1
                    save.MenuType2 = 0
                this._GenINFO[13] = 120
                this._GenINFO[14] = 30
            else:
                save.PopupType = 11
                save.DummyNumber = 0
                save.DummyText2 = "SF2"
                save.DummyNumber4 = 2
                createRecycledActor(
                    getActorType(40), 558, 32, 0
                )
                getLastCreatedActor().moveBy(
                    0, -30, 1.2, Easing.quadOut
                )
    elif RoyalG("Statue_CanAfford", this._GenINFO[187], 0) == 1:
        if randomFloat() >= RoyalG("ParchmentRecycle", 0, 0):
            removeitems(
                "RGenh",
                RoyalG("Statue_Cost", this._GenINFO[187], 0), "InventoryStorage"
            )
        if randomFloat() < RoyalG("StatueUpgOdds", this._GenINFO[187], 0):
            save.RoyalG[0][floor(this._GenINFO[187])] = round(save.RoyalG[0][floor(this._GenINFO[187])]
              + 1)
            save.PopupType = 112
            createRecycledActor(
                getActorType(40), 650, 53, 0
            )
            this._GenINFO[13] = 120
            this._GenINFO[14] = 30
        else:
            save.PopupType = 11
            save.DummyNumber = 0
            save.DummyText2 = "SF2"
            save.DummyNumber4 = 2
            createRecycledActor(
                getActorType(40), 558, 32, 0
            )
            getLastCreatedActor().moveBy(
                0, -30, 1.2, Easing.quadOut
            )
    save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
    save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
if "b" in this._TRIGGEREDtext:
    save.RoyalG[1][ArmoryUpg_entry] -= RoyalG("ArmoryUpgCost", this._GenINFO[204], 0)
    save.RoyalG[2][entry_entry] = round(save.RoyalG[2][entry_entry] + 1)
    save.OptionsListAccount[480] += 1
    if ArmoryUpgradeOrder_entry == 30 and save.RoyalG[3][3] == 0:
        save.RoyalG[3][3] = 1
    if ArmoryUpgradeOrder_entry == 80:
        save.OptionsListAccount[383] = round(save.OptionsListAccount[383] + 1)
    if ArmoryUpgradeOrder_entry >= 60 and ArmoryUpgradeOrder_entry <= 67:
        save.RoyalG[round(6 + 2 * round(ArmoryUpgradeOrder_entry - 60))].push(4)
        save.RoyalG[round(7 + 2 * round(ArmoryUpgradeOrder_entry
          - 60))].push(round(1 + 50 * round(ArmoryUpgradeOrder_entry - 60)))
    if ArmoryUpgradeOrder_entry == 68:
        this._DT2 = "0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,1,1,1,1,0,2,2,2,1,2,2,2,2,2,2,2,0,1,2,2"
        this._DN6 = round(this._DT2.split(",")[round(save.RoyalG[2][entry_entry] + -1)])
        this._DT3 = "1,2,1,2,1,2,3,1,2,3,1,2,3,3,4,3,4,1,2,3,4,1,2,3,4,1,2,3,4,1,2,3,4,4,4,4"
        this._DN7 = round(-1 + this._DT3.split(",")[round(save.RoyalG[2][entry_entry]
          + -1)])
        if len(save.RoyalMaps[round(1 + 50 * this._DN7)]) < 2:
            ActionBlock("MakeOutpost_RG", "nah", round(1 + 50 * this._DN7), 0)
        save.RoyalG[round(6 + 2 * round(this._DN7))].push(round(this._DN6 + 5))
        save.RoyalG[round(7 + 2 * round(this._DN7))].push(round(1 + 50 * this._DN7))
    if save.RoyalG[1][ArmoryUpg_entry] < 0.1:
        save.RoyalG[1][ArmoryUpg_entry] = 0.1
    if cache.DNSM.rArmoryTotLV is set:
        if cache.DNSM.rArmoryTotLV is set:
            deletei.rArmoryTotLV
```

**Uses:** `ActionBlock`, `RoyalG`, `moveBy`, `push`, `removeitems`, `shout`, `split`  
**Reads:** `CustomLists`, `DNSM`, `DummyNumber`, `DummyNumber4`, `DummyText2`, `MenuType2`, `OptionsListAccount`, `PixelHelperActor`, `PopupType`, `RoyalG`, `RoyalMaps`  

### _customEvent_ResearchStuffs

**Tables:** `Research[0][*]`, `Research[1][*]`

```python
Research_entry = str(CustomLists.Research[1][floor(this._DRI)])
if "Z" == this._TRIGGEREDtext:
    if save.MenuType2 == 99:
        this._GenINFO[124] = max(45, min(437, floor(this._GenINFO[124]
          + (this._GenINFO[34] - save.NONdummies[0])
          * (392 / this._GenINFO[128])
          * 2)))
        this._GenINFO[125] = floor(this._GenINFO[128]
          * ((this._GenINFO[124] - 45) / 392))
    if save.MenuType2 == 98:
        if this._GenINFO[54] == 0 and IsXYmouseWithinBounds(17, 408, 163, 456) == 1:
            this._GenINFO[69] = max(183, min(374, this._GenINFO[69]
              + 10.61111111111111 * (this._GenINFO[34] - save.NONdummies[0])))
            this._GenINFO[70] = floor((this._GenINFO[69] - 183) / 191 * 92)
        elif this._GenINFO[54] == 0 and IsXYmouseWithinBounds(417, 943, 141, 456) == 1:
            this._GenINFO[59] = max(183, min(426, this._GenINFO[59]
              + (this._GenINFO[34] - save.NONdummies[0])
              * (243 / max(1, ceil(max(120, FirebaseStorage.getStorage()) / 2) - 10))
              * 2))
            this._GenINFO[60] = floor((this._GenINFO[59] - 183) / 243 * 90)
        elif this._GenINFO[54] == 1
            and this._GenINFO[77] == 0
            and IsXYmouseWithinBounds(0, 960, 20, 471) == 1:
            this._GenINFO[79] = max(66, min(435, this._GenINFO[79]
              + (this._GenINFO[34] - save.NONdummies[0])
              * (369 / 31)))
            this._GenINFO[80] = floor((this._GenINFO[79] - 66) / 369 * 31)
    if save.MenuType2 == 97 and this._GenINFO[19] == 1 and this._GenINFO[28] == 0:
        this._GenINFO[22] = max(116, min(430, this._GenINFO[22]
          + (this._GenINFO[34] - save.NONdummies[0])
          * (314 / (1 + this._GenINFO[25]))))
        this._GenINFO[23] = floor(min(this._GenINFO[25], (this._GenINFO[22] - 116)
          / (314 / (1 + this._GenINFO[25]))))
    if save.MenuType2 == 102 and this._GenINFO[142] == 1:
        this._GenINFO[144] = max(36, min(379, this._GenINFO[144]
          + (this._GenINFO[34] - save.NONdummies[0])
          * (314 / (1 + this._GenINFO[147]))))
        this._GenINFO[145] = floor(min(this._GenINFO[147], (this._GenINFO[144] - 36)
          / (343 / (1 + this._GenINFO[147]))))
    elif save.MenuType2 == 106:
        this._GenINFO[195] = max(0, min(371, this._GenINFO[195]
          + 2 * (this._GenINFO[34] - save.NONdummies[0])
          * (371 / (1 + this._GenINFO[199]))))
        this._GenINFO[196] = floor(min(this._GenINFO[199], this._GenINFO[195]
          / (371 / (1 + this._GenINFO[199]))))
    if save.MenuType2 == 108 and this._GenINFO[212] == 1:
        this._GenINFO[214] = max(49, min(426, this._GenINFO[214]
          + (this._GenINFO[34] - save.NONdummies[0])
          * (377 / (1 + this._GenINFO[217]))))
        this._GenINFO[215] = floor(min(this._GenINFO[217], (this._GenINFO[214] - 49)
          / (377 / (1 + this._GenINFO[217]))))
    this._GenINFO[34] = save.NONdummies[0]
if "a" in this._TRIGGEREDtext:
    for index in range(240):
        this._DN1 = round(
            save.Research[0][index] + 100
            * ResearchStuff("Grid_MaxLV", index, 0)
        )
        if this._GenINFO[4][index] != this._DN1:
            this._GenINFO[4][index] = this._DN1
            if this._UIinventory17On[1][index] == 1:
                removeImage(this._UIinventory17[1][index])
            this._UIinventory17[1][index] = addImgInst("ResSq"
              + ResearchStuff("Grid_MaxLV", index, 0)
              + "temp" + round(save.Research[0][index])
              + ".png")
            if ResearchStuff("Grid_CanWeSelect", index, 0) == 0:
                this._UIinventory17[1][index] = addImgInst("Blank.png")
            attachImageToActor(this._UIinventory17[1][index], this.actor, round(14
              + 30 * (index - 20 * floor(index / 20))), round(23
              + 30 * floor(index / 20)), 1)
            setOrderForImage(
                this._UIinventory17[1][index],
                getOrderForImage(this._UIinventory17[0]) + 1
            )
            this._UIinventory17On[1][index] = 1
if "c" in this._TRIGGEREDtext:
    this._GenINFO[15] = 1
if "b" in this._TRIGGEREDtext:
    for index2 in range(240):
        this._DN1 = save.Research[1][index2]
        if this._GenINFO[5][index2] != this._DN1:
            this._GenINFO[5][index2] = this._DN1
            if this._UIinventory17On[2][index2] == 1:
                removeImage(this._UIinventory17[2][index2])
            this._UIinventory17[2][index2] = if this._DN1 >= 0
                then addImgInst("ResSqH" + this._DN1 + ".png")
                else addImgInst("Blank.png")
            attachImageToActor(this._UIinventory17[2][index2], this.actor, round(14
              + 30 * (index2 - 20 * floor(index2 / 20))), round(23
              + 30 * floor(index2 / 20)), 1)
            setOrderForImage(
                this._UIinventory17[2][index2],
                getOrderForImage(this._UIinventory17[1][index2]) + 1
            )
            this._UIinventory17On[2][index2] = 1
if "d" in this._TRIGGEREDtext:
    for index3 in range(80):
        if this._UIinventory17On[4][index3] == 1:
            removeImage(this._UIinventory17[4][index3])
        if save.Research[2][index3] >= 1:
            this._UIinventory17[4][index3] = getExternalImage("ResObj"
              + index3 + ".png").clone()
            this._DN2 = save.Research[4][index3]
            this._DT1 = "149,148,148;152,116,99;116,187,207;204,167,93;77,115,239;202,47,225;225,47,47;44,151,69;255,138,195;255,137,46;118,104,121"
            i = this._UIinventory17[4][index3]
            n = 149
            s = 148
            r = 148
            if null == r:
                r = 0
            if null == s:
                s = 0
            if null == n:
                n = 0
            temp = round(max(0, str(this._DT1.split(";")[floor(min(10, this._DN2))]).split(",")[0]
              - 8 * max(0, this._DN2 - 10)))
            o = floor(max(0, str(this._DT1.split(";")[floor(min(10, this._DN2))]).split(",")[1]
              - 8 * max(0, this._DN2 - 10)))
            g = floor(max(0, str(this._DT1.split(";")[floor(min(10, this._DN2))]).split(",")[2]
              - 8 * max(0, this._DN2 - 10)))
            if null == g:
                g = 0
            if null == o:
                o = 0
            if null == temp:
                temp = 0
            imageSwapColor(i, n << 16 | s << 8 | r, temp << 16 | o << 8 | g)
        elif index3 < ResearchStuff("OccurrencesToBeFound", 0, 0):
            this._UIinventory17[4][index3] = getExternalImage("ResObjQ.png").clone()
        else:
            this._UIinventory17[4][index3] = getExternalImage("Blank.png").clone()
        this._UIinventory17[4][index3] = new BitmapWrapper(new Bitmap(this._UIinventory17[4][index3]))
        GrowImgInstREAL(this._UIinventory17[4][index3], 0, 0, 0, "OriginCentered")
        attachImageToActor(
            this._UIinventory17[4][index3], this.actor, round(640
              + 38 * (index3 - 8 * floor(index3 / 8))),
            round(37 + ResearchStuff("OccurrenceYspacing", 0, 0) * floor(index3 / 8)), 1
        )
        setOrderForImage(
            this._UIinventory17[4][index3],
            getOrderForImage(this._UIinventory17[0]) + 1
        )
        this._UIinventory17On[4][index3] = 1
if "e" in this._TRIGGEREDtext:
    e = cache.DNSM
    if cache.DNSM.ResearchKalMap is set:
        deletee.ResearchKalMap
    this._DL1 = []
    this._DL2 = []
    e = 0
    while e < 80:
        e += 1
        this._DL1.push(0)
        this._DL2.push(0)
    for t in range(floor(ResearchStuff("MagnifiersOwned", 0, 0))):
        this._DN1 = save.Research[5][round(4 * t + 2)]
        if this._DN1 >= 0:
            this._DL1[floor(this._DN1)] = round(this._DL1[floor(this._DN1)] + 1)
    for t in range(floor(ResearchStuff("MagnifiersOwned", 0, 0))):
        this._DN1 = save.Research[5][round(4 * t + 2)]
        if this._DN1 >= 0:
            if this._DL1[floor(this._DN1)] == 2:
                this._DN4 = 82
                this._DT1 = "-6,-6;6,6"
            elif this._DL1[floor(this._DN1)] == 3:
                this._DN4 = 74
                this._DT1 = "-8,-4;7,-6;6,7"
            elif this._DL1[floor(this._DN1)] == 4:
                this._DN4 = 70
                this._DT1 = "-9,-8;7,-8;-9,8;7,8"
            else:
                this._DN4 = 100
                this._DT1 = "0,0"
            if t == round(this._GenINFO[3] - 100):
                GrowImgInstREAL(this._UIinventory17[7][t], this._DN4, this._DN4, 0.6, "Back In")
            else:
                AdjustImgInst("width", this._UIinventory17[7][t], this._DN4)
                AdjustImgInst("height", this._UIinventory17[7][t], this._DN4)
            save.Research[5][round(4 * t)] = round(640
              + str(this._DT1.split(";")[floor(this._DL2[floor(this._DN1)])]).split(",")[0]
              + 38 * (this._DN1 - 8 * floor(this._DN1 / 8)))
            save.Research[5][round(4 * t
              + 1)] = round(37 + str(this._DT1.split(";")[floor(this._DL2[floor(this._DN1)])]).split(",")[1]
              + ResearchStuff("OccurrenceYspacing", 0, 0)
              * floor(this._DN1 / 8))
            setXForImage(
                this._UIinventory17[7][t],
                save.Research[5][round(4 * t)]
            )
            setYForImage(
                this._UIinventory17[7][t],
                save.Research[5][round(4 * t + 1)]
            )
            this._DL2[floor(this._DN1)] = round(this._DL2[floor(this._DN1)] + 1)
if "f" in this._TRIGGEREDtext:
    this._DN5 = 0
    for index4 in range(240):
        this._DN1 = index4
        if ResearchStuff("Grid_CanWeSelect", this._DN1, 0) == 1
            and (save.Research[1][floor(this._DN1)] == -1 or save.Research[1][floor(this._DN1)] == this._GenINFO[6]):
            this._DN6 = 0
            for index5 in range(4):
                this._DN7 = index5
                this._DN2 = round(15 + 30
                  * (this._DN1 - 20 * floor(this._DN1 / 20))
                  + (3 + 21 * (index5 - 2 * floor(index5 / 2))))
                this._DN3 = round(24 + 30
                  * floor(this._DN1 / 20) + (3 + 21 * floor(index5 / 2)))
                this._DRI = 0
                while this._DRI < ResearchStuff("ShapesOwned", 0, 0):
                    if (this._GenINFO[6] == this._DRI or this._GenINFO[11][floor(this._DN1)] > 0)
                        and (save.Research[1][floor(this._DN1)] != -1 or DistanceEqn(this._DN2, this._DN3, save.Research[6][round(4 * this._DRI)] + Research_entry.split(",")[0] / 2, save.Research[6][round(4 * this._DRI + 1)] + Research_entry.split(",")[1] / 2) < max(Research_entry.split(",")[0], Research_entry.split(",")[1]) / 2 * 1.45 + 30):
                        this._DN5 += 1
                        this._DT1 = this._DN2 + ("," + this._DN3)
                        this._DT2 = ""
                        for index6 in range(len(str(CustomLists.Research[0][floor(this._DRI)]).split(";"))):
                            this._DT2 += ResearchStuff("Grid_ShapeVertices"
                              + this._DRI, index6, 0)
                              + ("," + ResearchStuff("Grid_ShapeVertices"
                              + this._DRI, index6, 1))
                            if index6 < round(len(str(CustomLists.Research[0][floor(this._DRI)]).split(";")) - 1):
                                this._DT2 += ";"
                        if IsPointInPolygon(this._DT1, this._DT2) == 1:
                            save.Research[1][floor(this._DN1)] = this._DRI
                            this._DN6 = 1
                        elif this._DN6 == 0
                            and this._DN7 == 3
                            and this._GenINFO[6] == this._DRI
                            and save.Research[1][floor(this._DN1)] == this._DRI
                            and this._GenINFO[11][floor(this._DN1)] == 0:
                            save.Research[1][floor(this._DN1)] = -1
                            this._GenINFO[11][floor(this._DN1)] = 2
                            this._DRI = 0
                            continue
                    this._DRI = round(this._DRI + 1)
            this._GenINFO[11][floor(this._DN1)] = max(0, this._GenINFO[11][floor(this._DN1)]
              - 1)
if "g" in this._TRIGGEREDtext and save.Research[7][3] > 0:
    giveEXP(
        20,
        ResearchStuff("ResearchEXPrateTOT", 0, 0)
        * (save.Research[7][3] / 3600)
    )
    for t in range(floor(ResearchStuff("OccurrencesToBeFound", 0, 0))):
        save.Research[3][t] += ResearchStuff("ObservationInsightExpRate", t, 0)
            * (save.Research[7][3] / 3600)
        if save.Research[3][t] >= ResearchStuff("ObservationInsightExpREQ", t, 0):
            save.Research[3][t] -= ResearchStuff("ObservationInsightExpREQ", t, 0)
            save.Research[4][t] += 1
    save.Research[7][5] += Minehead("CurrencyGain", 0, 0)
        * (save.Research[7][3] / 3600)
    if ResearchStuff("Grid_Bonus", 189, 1) >= 1
        or SushiStuff("CurrencyperHR", 0, 0) > 0:
        save.Sushi[4][3] += SushiStuff("CurrencyperHR", 0, 0)
            * (save.Research[7][3] / 3600)
    save.Sushi[4][0] += SushiStuff("FuelGen", 0, 0)
        * (save.Research[7][3] / 3600)
    for t in range(15):
        if save.Sushi[3][t] == 4:
            save.Sushi[4][2] += save.Research[7][3]
    save.Research[7][3] = 0
if "h" in this._TRIGGEREDtext:
    this._DN2 = 0
    this._DN1 = 0
    for index7 in range(floor(ResearchStuff("MagnifiersOwned", 0, 0))):
        if round(index7 + 1) <= save.Research[7][7]:
            if save.Research[5][4 * index7 + 3] == 1:
                this._DN1 = round(this._DN1 + 1)
            if save.Research[5][4 * index7 + 3] == 2:
                this._DN2 = round(this._DN2 + 1)
        else:
            if this._DN1 < ResearchStuff("OpticalMonocleOwned", 0, 0):
                save.Research[5][4 * index7 + 3] = 1
                this._DN1 = round(this._DN1 + 1)
            elif this._DN2 < ResearchStuff("KaleidoscopeOwned", 0, 0):
                save.Research[5][4 * index7 + 3] = 2
                this._DN2 = round(this._DN2 + 1)
            else:
                save.Research[5][4 * index7 + 3] = 0
            save.Research[7][7] = round(index7 + 1)
```

**Uses:** `AdjustImgInst`, `DistanceEqn`, `GrowImgInstREAL`, `IsPointInPolygon`, `IsXYmouseWithinBounds`, `Minehead`, `ResearchStuff`, `SushiStuff`, `addImgInst`, `clone`, `giveEXP`, `push`, `split`  
**Reads:** `CustomLists`, `DNSM`, `MenuType2`, `NONdummies`, `Research`, `Sushi`  

### _customEvent_TournyStuff

**Tables:** `CompanionDB[*][0]`, `EvolvingBundles[*][0]`, `EvolvingBundles[*][4]`, `TournyStuff[17][*]`

```python
TournyStuff_entry = CustomLists.TournyStuff[17][floor(this._GenINFO[65])]
if "d" in this._TRIGGEREDtext:
    if this._GenINFO[181] == 0:
        this._GenINFO[179].enableActorDrawing()
    this._GenINFO[179].ActorEvents_1._LeashSize = 0
    this._UIinventory17[34].set_alpha(1)
    this._GenINFO[54] = 0
    attachImageToActor(this._UIinventory17[39], this.actor, 10, 10, 1)
    this._UIinventory17On[39] = 1
    this._TRIGGEREDtext += "ab"
    save.OptionsListAccount[495] = this._GenINFO[76]
    if this._GenINFO[76] >= save.OptionsListAccount[519]:
        save.OptionsListAccount[519] = this._GenINFO[76]
    if len(this._UIinventory17[61]) < 3:
        this._UIinventory17[61].push(addImgInst("TournyPbox0.png"))
        GrowImgInstREAL(this._UIinventory17[61][0], 0, 0, 0, "OriginCentered")
        this._UIinventory17On[61].push(0)
        this._UIinventory17[61].push(addImgInst("TournyPbox1.png"))
        GrowImgInstREAL(this._UIinventory17[61][1], 0, 0, 0, "OriginCentered")
        this._UIinventory17On[61].push(0)
        this._UIinventory17[61].push(addImgInst("TournyPbox2.png"))
        GrowImgInstREAL(this._UIinventory17[61][2], 0, 0, 0, "OriginCentered")
        this._UIinventory17On[61].push(0)
    attachImageToActor(this._UIinventory17[61][0], this.actor, 7, 8, 1)
    this._UIinventory17On[61][0] = 1
    AdjustImgInst("width", this._UIinventory17[61][0], 100)
    AdjustImgInst("height", this._UIinventory17[61][0], 100)
    attachImageToActor(this._UIinventory17[61][1], this.actor, 7, 8, 1)
    this._UIinventory17On[61][1] = 1
    AdjustImgInst("width", this._UIinventory17[61][1], 100)
    AdjustImgInst("height", this._UIinventory17[61][1], 100)
    attachImageToActor(this._UIinventory17[61][2], this.actor, 7, 8, 1)
    this._UIinventory17On[61][2] = 1
    AdjustImgInst("width", this._UIinventory17[61][2], 100)
    AdjustImgInst("height", this._UIinventory17[61][2], 100)
if "a" in this._TRIGGEREDtext:
    if this._UIinventory17On[35] == 1:
        removeImage(this._UIinventory17[35])
    this._UIinventory17[35] = addImgInst("TournyLeaderboard"
      + this._GenINFO[63] + ".png")
    attachImageToActor(this._UIinventory17[35], this.actor, 12, 77, 1)
    this._UIinventory17On[35] = 1
    if this._UIinventory17On[38] == 1:
        removeImage(this._UIinventory17[38])
    this._UIinventory17[38] = addImgInst("TournyDiv" + this._GenINFO[63] + ".png")
    if this._GenINFO[181] == 1:
        this._UIinventory17[38] = addImgInst("TournyDivR" + this._GenINFO[63] + ".png")
    GrowImgInstREAL(this._UIinventory17[38], 0, 0, 0, "OriginCentered")
    attachImageToActor(this._UIinventory17[38], this.actor, 56, 86, 1)
    AdjustImgInst("width", this._UIinventory17[38], 80)
    AdjustImgInst("height", this._UIinventory17[38], 80)
    GrowImgInstREAL(this._UIinventory17[38], 100, 100, 0.3, "Back Out")
    this._UIinventory17On[38] = 1
if "b" in this._TRIGGEREDtext:
    if this._UIinventory17On[36] == 1:
        removeImage(this._UIinventory17[36])
    this._UIinventory17[36] = addImgInst("TournyRoster" + this._GenINFO[65] + ".png")
    attachImageToActor(this._UIinventory17[36], this.actor, 412, 77, 1)
    this._UIinventory17On[36] = 1
    if this._UIinventory17On[37] == 1:
        removeImage(this._UIinventory17[37])
    this._UIinventory17[37] = addImgInst("TournyRank" + this._GenINFO[65] + ".png")
    if this._GenINFO[181] == 1:
        this._UIinventory17[37] = addImgInst("TournyRankR" + this._GenINFO[63] + ".png")
    GrowImgInstREAL(this._UIinventory17[37], 0, 0, 0, "OriginCentered")
    attachImageToActor(
        this._UIinventory17[37], this.actor,
        floor(492 - this._UIinventory17[37].get_width() / Engine.SCALE / 2),
        floor(133 - this._UIinventory17[37].get_height() / Engine.SCALE / 2), 1
    )
    AdjustImgInst("width", this._UIinventory17[37], 25)
    AdjustImgInst("height", this._UIinventory17[37], 25)
    GrowImgInstREAL(this._UIinventory17[37], TournyStuff_entry, TournyStuff_entry, 0.5, "Back Out")
    this._UIinventory17[37].set_rotation(45)
    spinImageTo(this._UIinventory17[37], 0, 0.4, Easing.backOut)
    this._UIinventory17On[37] = 1
if "c" in this._TRIGGEREDtext:
    this._GenINFO[72].disableActorDrawing()
    this._GenINFO[62] = 0
    this._GenINFO[107].disableActorDrawing()
    this._GenINFO[179].disableActorDrawing()
    for s in range(len(this._GenINFO[122])):
        this._GenINFO[122][s].disableActorDrawing()
    for s in range(len(this._GenINFO[184])):
        this._GenINFO[184][s].disableActorDrawing()
    this._UIinventory17[34].set_alpha(0)
    for s in range(7):
        this._DN1 = s + 35
        if s == 5:
            this._DN1 = 61
        elif s == 6:
            this._DN1 = 62
        if str(this._DN1) in ["35", "36", "37", "38", "39"]:
            if this._UIinventory17On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)])
                this._UIinventory17On[floor(this._DN1)] = 0
        else:
            for index in range(len(this._UIinventory17[floor(this._DN1)])):
                if this._UIinventory17On[floor(this._DN1)][index] == 1:
                    removeImage(this._UIinventory17[floor(this._DN1)][index])
                    this._UIinventory17On[floor(this._DN1)][index] = 0
if "e" in this._TRIGGEREDtext:
    for index2 in range(3):
        this._DN1 = index2 + 40
        if str(this._DN1) in ["40", "41", "42"]:
            if this._UIinventory17On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)])
                this._UIinventory17On[floor(this._DN1)] = 0
        else:
            for index3 in range(len(this._UIinventory17[floor(this._DN1)])):
                if this._UIinventory17On[floor(this._DN1)][index3] == 1:
                    removeImage(this._UIinventory17[floor(this._DN1)][index3])
                    this._UIinventory17On[floor(this._DN1)][index3] = 0
if "g" in this._TRIGGEREDtext:
    for s in range(len(this._GenINFO[96])):
        recycleActor(this._GenINFO[96][s])
    this._GenINFO[96] = []
    for s in range(len(this._GenINFO[95])):
        removeImage(this._GenINFO[95][s][0])
    this._GenINFO[95] = []
    for s in range(len(this._GenINFO[82])):
        recycleActor(this._GenINFO[82][s][0])
    for s in range(len(this._GenINFO[83])):
        recycleActor(this._GenINFO[83][s][0])
    this._GenINFO[82] = []
    this._GenINFO[83] = []
    for s in range(8):
        this._DN1 = s + 43
        if str(this._DN1) in ["46", "47", "48", "49", "50"]:
            if this._UIinventory17On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)])
                this._UIinventory17On[floor(this._DN1)] = 0
        else:
            for index4 in range(len(this._UIinventory17[floor(this._DN1)])):
                if this._UIinventory17On[floor(this._DN1)][index4] == 1:
                    removeImage(this._UIinventory17[floor(this._DN1)][index4])
                    this._UIinventory17On[floor(this._DN1)][index4] = 0
if "f" in this._TRIGGEREDtext:
    if round(this._GenINFO[100][floor(this._GenINFO[63])]) == 0:
        this._GenINFO[100][floor(this._GenINFO[63])] = 1
        FirebaseStorage.fetchFinalsMatches(round(this._GenINFO[63]), 0)
        FirebaseStorage.fetchFinalsMatches(round(this._GenINFO[63]), 1)
        FirebaseStorage.fetchFinalsMatches(round(this._GenINFO[63]), 2)
        FirebaseStorage.fetchFinalsMatches(round(this._GenINFO[63]), 3)
        FirebaseStorage.fetchFinalsMatches(round(this._GenINFO[63]), 4)
        FirebaseStorage.fetchFinalsMatches(round(this._GenINFO[63]), 5)
        FirebaseStorage.fetchFinalsMatches(round(this._GenINFO[63]), 6)
        FirebaseStorage.fetchFinalsMatches(round(this._GenINFO[63]), 7)
        FirebaseStorage.fetchFinalsMatches(round(this._GenINFO[63]), 8)
        FirebaseStorage.fetchFinalsMatches(round(this._GenINFO[63]), 9)
        FirebaseStorage.fetchFinalsMatches(round(this._GenINFO[63]), 10)
    this._GenINFO[54] = 1
    if this._UIinventory17On[40] == 1:
        removeImage(this._UIinventory17[40])
    if this._UIinventory17On[41] == 1:
        removeImage(this._UIinventory17[41])
    if this._UIinventory17On[42] == 1:
        removeImage(this._UIinventory17[42])
    if this._UIinventory17On[37] == 1:
        removeImage(this._UIinventory17[37])
    if this._UIinventory17On[38] == 1:
        removeImage(this._UIinventory17[38])
    this._UIinventory17[40] = addImgInst("TournyBracket" + this._GenINFO[63] + ".png")
    attachImageToActor(this._UIinventory17[40], this.actor, 0, 0, 1)
    this._UIinventory17On[40] = 1
    this._UIinventory17[41] = addImgInst("TournyBracketB" + this._GenINFO[63] + ".png")
    attachImageToActor(this._UIinventory17[41], this.actor, 0, 0, 1)
    this._UIinventory17On[41] = 1
    this._UIinventory17[38] = addImgInst("TournyDiv" + this._GenINFO[63] + ".png")
    GrowImgInstREAL(this._UIinventory17[38], 0, 0, 0, "OriginCentered")
    attachImageToActor(this._UIinventory17[38], this.actor, 354, 3, 1)
    AdjustImgInst("width", this._UIinventory17[38], 80)
    AdjustImgInst("height", this._UIinventory17[38], 80)
    GrowImgInstREAL(this._UIinventory17[38], 100, 100, 0.3, "Back Out")
    this._UIinventory17On[38] = 1
    this._UIinventory17[37] = addImgInst("TournyRank" + this._GenINFO[63] + ".png")
    GrowImgInstREAL(this._UIinventory17[37], 0, 0, 0, "OriginCentered")
    attachImageToActor(
        this._UIinventory17[37], this.actor,
        round(341 - this._UIinventory17[37].get_width() / Engine.SCALE / 2),
        floor(25 - this._UIinventory17[37].get_height() / Engine.SCALE / 2), 1
    )
    AdjustImgInst("width", this._UIinventory17[37], 25)
    AdjustImgInst("height", this._UIinventory17[37], 25)
    GrowImgInstREAL(this._UIinventory17[37], TournyStuff_entry
      / 2, TournyStuff_entry / 2, 0.5, "Back Out")
    this._UIinventory17[37].set_rotation(45)
    spinImageTo(this._UIinventory17[37], 0, 0.4, Easing.backOut)
    this._UIinventory17On[37] = 1
    this._UIinventory17[42] = addImgInst("TournyBracketTitle"
      + this._GenINFO[63] + "temp" + this._GenINFO[77]
      + ".png")
    attachImageToActor(this._UIinventory17[42], this.actor, 0, 46, 1)
    this._UIinventory17On[42] = 1
if "h" in this._TRIGGEREDtext:
    this._GenINFO[88] = 0
    this._GenINFO[89] = 0
    this._GenINFO[54] = 2
    this._GenINFO[87] = 0
    this._GenINFO[105][0] = 0
    this._GenINFO[105][1] = 0
    this._UIinventory17[46] = addImgInst("TournyBracket" + this._GenINFO[63] + ".png")
    attachImageToActor(this._UIinventory17[46], this.actor, 0, 0, 1)
    this._UIinventory17On[46] = 1
    while len(this._UIinventory17[43]) < 2:
        this._UIinventory17[43].push(addImgInst("Blank.png"))
        this._UIinventory17On[43].push(0)
    this._UIinventory17[43][1] = addImgInst("TournyMatchBG"
      + this._GenINFO[101][1][1] + "_1.png")
    attachImageToActor(this._UIinventory17[43][1], this.actor, 480, 11, 1)
    this._UIinventory17On[43][1] = 1
    this._UIinventory17[43][0] = addImgInst("TournyMatchBG"
      + this._GenINFO[101][0][1] + "_0.png")
    attachImageToActor(this._UIinventory17[43][0], this.actor, 11, 11, 1)
    this._UIinventory17On[43][0] = 1
    this._UIinventory17[47] = if this._GenINFO[181] == 0
        then addImgInst("TournyDiv" + this._GenINFO[63] + ".png")
        else addImgInst("TournyDivR" + this._GenINFO[63] + ".png")
    GrowImgInstREAL(this._UIinventory17[47], 0, 0, 0, "OriginCentered")
    attachImageToActor(this._UIinventory17[47], this.actor, 323, 8, 1)
    this._UIinventory17On[47] = 1
    AdjustImgInst("width", this._UIinventory17[47], 30)
    AdjustImgInst("height", this._UIinventory17[47], 30)
    GrowImgInstREAL(this._UIinventory17[47], 100, 100, 0.5, "Back Out")
    this._UIinventory17[48] = if this._GenINFO[181] == 0
        then addImgInst("TournyBracketSubTitle"
          + this._GenINFO[63] + "temp"
          + round(this._GenINFO[97] + 1)
          + ".png")
        else addImgInst("Blank.png")
    GrowImgInstREAL(this._UIinventory17[48], 0, 0, 0, "OriginCentered")
    attachImageToActor(this._UIinventory17[48], this.actor, 371, 48, 1)
    this._UIinventory17On[48] = 1
    AdjustImgInst("width", this._UIinventory17[48], 30)
    AdjustImgInst("height", this._UIinventory17[48], 30)
    GrowImgInstREAL(this._UIinventory17[48], 100, 100, 0.8, "Back Out")
    this._UIinventory17[50] = addImgInst("TournyReward" + this._GenINFO[63] + ".png")
    attachImageToActor(this._UIinventory17[50], this.actor, 413, 88, 1)
    this._UIinventory17[50].set_alpha(0)
    AdjustImgInst("width", this._UIinventory17[50], 0)
    this._UIinventory17On[50] = 1
    this._UIinventory17[49] = if this._GenINFO[181] == 0
        then addImgInst("TournyRank" + this._GenINFO[63] + ".png")
        else addImgInst("TournyRankR" + this._GenINFO[63] + ".png")
    GrowImgInstREAL(this._UIinventory17[49], 0, 0, 0, "OriginCentered")
    attachImageToActor(
        this._UIinventory17[49], this.actor,
        round(388 - this._UIinventory17[49].get_width() / Engine.SCALE / 2),
        floor(113 - this._UIinventory17[49].get_height() / Engine.SCALE / 2), 1
    )
    this._UIinventory17[49].set_alpha(0)
    this._UIinventory17On[49] = 1
    AdjustImgInst("width", this._UIinventory17[49], 0)
    AdjustImgInst("height", this._UIinventory17[49], 0)
if "i" in this._TRIGGEREDtext:
    if this._UIinventory17On[44][0] == 0:
        for index5 in range(len(this._UIinventory17[44])):
            attachImageToActor(this._UIinventory17[44][index5], this.actor, 0, 0, 1)
            this._UIinventory17On[44][index5] = 1
    this._DN2 = 0
    this._DN1 = 0
    for s in range(len(this._GenINFO[82])):
        if this._GenINFO[82][s][1] == 0:
            this._DN2 = round(this._DN2 + 1)
    this._DN2 = floor(max(1, sqrt(max(0, this._DN2 - 1) / 32) + 1))
    for s in range(len(this._UIinventory17[44])):
        if this._GenINFO[82][s][1] == 0:
            setXForImage(this._UIinventory17[44][s], round(14
              + 39 / this._DN2 * (this._DN1
              - 8 * this._DN2 * floor(this._DN1 / (8 * this._DN2)))))
            setYForImage(this._UIinventory17[44][s], round(54
              + 39 / this._DN2 * floor(this._DN1 / (8 * this._DN2))))
            AdjustImgInst("width", this._UIinventory17[44][s], 100 / this._DN2)
            AdjustImgInst("height", this._UIinventory17[44][s], 100 / this._DN2)
            this._DN1 = round(this._DN1 + 1)
            this._UIinventory17[44][s].set_alpha(1)
        else:
            this._UIinventory17[44][s].set_alpha(0)
if "j" in this._TRIGGEREDtext:
    if this._UIinventory17On[45][0] == 0:
        for index6 in range(len(this._UIinventory17[45])):
            attachImageToActor(this._UIinventory17[45][index6], this.actor, 0, 0, 1)
            this._UIinventory17On[45][index6] = 1
    this._DN2 = 0
    this._DN1 = 0
    for s in range(len(this._GenINFO[83])):
        if this._GenINFO[83][s][1] == 0:
            this._DN2 = round(this._DN2 + 1)
    this._DN2 = floor(max(1, sqrt(max(0, this._DN2 - 1) / 32) + 1))
    for s in range(len(this._UIinventory17[45])):
        if this._GenINFO[83][s][1] == 0:
            setXForImage(this._UIinventory17[45][s], round(946
              + -39 / this._DN2 * (this._DN1
              - 8 * this._DN2 * floor(this._DN1 / (8 * this._DN2)))))
            setYForImage(this._UIinventory17[45][s], round(54
              + 39 / this._DN2 * floor(this._DN1 / (8 * this._DN2))))
            AdjustImgInst("width", this._UIinventory17[45][s], -100 / this._DN2)
            AdjustImgInst("height", this._UIinventory17[45][s], 100 / this._DN2)
            this._DN1 = round(this._DN1 + 1)
            this._UIinventory17[45][s].set_alpha(1)
        else:
            this._UIinventory17[45][s].set_alpha(0)
if "k" in this._TRIGGEREDtext:
    this._DL3 = []
    this._DL3.push(addImgInst("TournyPow" + randomInt(0, 2) + ".png"))
    this._GenINFO[132] = min(5, this._GenINFO[132] + 1)
    GrowImgInstREAL(this._DL3[0], 0, 0, 0, "OriginCentered")
    attachImageToActor(this._DL3[0], this.actor, randomInt(440, 460), randomInt(230, 280)
      - -20, 1)
    moveImageBy(this._DL3[0], randomInt(22, 75)
      * pow(-1, this._DN7), randomInt(-60, -180), 1.3, Easing.quadOut)
    AdjustImgInst("width", this._DL3[0], 25)
    AdjustImgInst("height", this._DL3[0], 25)
    this._DN1 = 10 * randomInt(10, 15)
    GrowImgInstREAL(this._DL3[0], this._DN1, this._DN1, 0.8, "Back Out")
    this._DL3[0].set_rotation(randomInt(20, 50) * pow(-1, randomInt(1, 2)))
    spinImageTo(this._DL3[0], 0, 0.6, Easing.backOut)
    fadeImageTo(this._DL3[0], 0, 1.3, Easing.expoIn)
    this._DL3.push(800)
    this._GenINFO[95].push(this._DL3)
    if this._GenINFO[105][0] == 0:
        this._DN1 = 0
        if this._DN1 == 0:
            for index7 in range(len(this._GenINFO[82])):
                if this._GenINFO[82][index7][1] == 0:
                    break
                if index7 == round(len(this._GenINFO[82]) - 1):
                    this._DN1 = 1
                    this._GenINFO[105][0] = 1
                    this._GenINFO[105][1] = 1
                    if this._GenINFO[97] == -1:
                        this._GenINFO[101][0][2] = round(this._GenINFO[101][0][2] - 1)
        if this._DN1 == 0:
            for index8 in range(len(this._GenINFO[83])):
                if this._GenINFO[83][index8][1] == 0:
                    break
                if index8 == round(len(this._GenINFO[83]) - 1):
                    this._DN1 = 1
                    this._GenINFO[105][0] = 1
                    this._GenINFO[105][1] = 0
                    if this._GenINFO[97] == -1:
                        this._GenINFO[101][1][2] = round(this._GenINFO[101][1][2] - 1)
        if this._DN1 == 1
            and (save.PopupType = 0, save.DummyText2 = if this._GenINFO[105][1] == 0 then "Victory" else "Defeat", save.DummyNumber2 = 0, createRecycledActor(getActorType(262), 172, 190, 0), this._GenINFO[96].push(getLastCreatedActor()), save.PopupType = 0, save.DummyText2 = if this._GenINFO[105][1] == 1 then "Victory" else "Defeat", save.DummyNumber2 = 0, createRecycledActor(getActorType(262), 779, 190, 0), this._GenINFO[96].push(getLastCreatedActor()), if this._GenINFO[101][0][0] != save.GetPlayersUsernames[floor(save.OptionsListAccount[494])] or this._GenINFO[105][1] != 1 then PlaySound("aTournyWin") else PlaySound("aTournyLoss"), bringImageToFront(this._UIinventory17[50]), bringImageToFront(this._UIinventory17[49]), GrowImgInstREAL(this._UIinventory17[50], 100, 100, 3, "Strong In"), this._UIinventory17[50].set_alpha(0), this._UIinventory17[49].set_alpha(0), this._GenINFO[101][0][0] != save.GetPlayersUsernames[floor(save.OptionsListAccount[494])] or this._GenINFO[105][1] != 1):
            this._UIinventory17[50].set_alpha(1)
            this._UIinventory17[49].set_alpha(1)
            this._DN1 = CustomLists.TournyStuff[17][floor(this._GenINFO[63])]
            GrowImgInstREAL(this._UIinventory17[49], this._DN1, this._DN1, 1.7, "Bounce Out")
            this._UIinventory17[49].set_rotation(randomInt(20, 50)
              * pow(-1, randomInt(1, 2)))
            spinImageTo(this._UIinventory17[49], 0, 2, Easing.backOut)
if "l" in this._TRIGGEREDtext:
    this._DL3 = []
    if round(3 - round(this._GenINFO[90] / 10)) == 3:
        this._DL3.push(addImgInst("TournyCDf" + this._GenINFO[63] + ".png"))
        PlaySound("aGongStart" + round(this._GenINFO[63] + 1))
    else:
        this._DL3.push(addImgInst("TournyCD"
          + this._GenINFO[63] + "temp"
          + round(3 - round(this._GenINFO[90] / 10))
          + ".png"))
        PlaySound("aGongStartCD")
    GrowImgInstREAL(this._DL3[0], 0, 0, 0, "OriginCentered")
    attachImageToActor(
        this._DL3[0], this.actor,
        round(480 - this._DL3[0].get_width() / Engine.SCALE / 2),
        round(192 - this._DL3[0].get_height() / Engine.SCALE / 2), 1
    )
    AdjustImgInst("width", this._DL3[0], 25)
    AdjustImgInst("height", this._DL3[0], 25)
    this._DN1 = 10 * randomInt(10, 10)
    GrowImgInstREAL(this._DL3[0], this._DN1, this._DN1, 0.3, "Back Out")
    this._DL3[0].set_rotation(randomInt(30, 55) * pow(-1, randomInt(1, 2)))
    spinImageTo(this._DL3[0], 0, 0.5, Easing.backOut)
    if round(3 - round(this._GenINFO[90] / 10)) == 3:
        fadeImageTo(this._DL3[0], 0, 2.2, Easing.quadIn)
    else:
        fadeImageTo(this._DL3[0], 0, 0.85, Easing.quadIn)
    this._DL3.push(800)
    this._GenINFO[95].push(this._DL3)
if "m" in this._TRIGGEREDtext:
    this._GenINFO[111][0].disableActorDrawing()
    this._GenINFO[111][1].disableActorDrawing()
    this._GenINFO[111][2].disableActorDrawing()
    this._GenINFO[111][3].disableActorDrawing()
    this._GenINFO[111][4].disableActorDrawing()
    this._GenINFO[111][5].disableActorDrawing()
    for index9 in range(4):
        this._DN1 = index9 + 51
        if str(this._DN1) in ["51", "999"]:
            if this._UIinventory17On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)])
                this._UIinventory17On[floor(this._DN1)] = 0
        else:
            for index10 in range(len(this._UIinventory17[floor(this._DN1)])):
                if this._UIinventory17On[floor(this._DN1)][index10] == 1:
                    removeImage(this._UIinventory17[floor(this._DN1)][index10])
                    this._UIinventory17On[floor(this._DN1)][index10] = 0
if "n" in this._TRIGGEREDtext:
    this._GenINFO[118] = -1
    i = len(FirebaseStorage.getServerVarLoadString("GemEvoOrder").split(","))
    for s in range(i):
        if CustomLists.EvolvingBundles[floor(FirebaseStorage.getServerVarLoadString("GemEvoOrder").split(",")[s])][0] in this._GenINFO[194]:
            r = false
        else:
            r = save.BundlesReceived
            r = r[str(CustomLists.EvolvingBundles[floor(FirebaseStorage.getServerVarLoadString("GemEvoOrder").split(",")[s])][4])] != 1
        if r:
            this._GenINFO[118] = FirebaseStorage.getServerVarLoadString("GemEvoOrder").split(",")[s]
            break
    this._GenINFO[54] = -1
    this._GenINFO[110] = -1
    this._GenINFO[119] = 0
    this._GenINFO[121] = 0
    this._GenINFO[113] = FirebaseStorage.getShopDay()
    this._UIinventory17[51] = if this._GenINFO[192] == 0
        then addImgInst("TournyPetMart.png")
        else addImgInst("TournyPetMart2.png")
    attachImageToActor(this._UIinventory17[51], this.actor, 242, 11, 1)
    this._UIinventory17On[51] = 1
    this._UIinventory17[34].set_alpha(1)
    while len(this._UIinventory17[52]) < 6:
        this._UIinventory17[52].push(addImgInst("Blank.png"))
        this._UIinventory17On[52].push(0)
    while len(this._UIinventory17[53]) < 6:
        this._UIinventory17[53].push(addImgInst("Blank.png"))
        this._UIinventory17On[53].push(0)
    for s in range(6):
        this._UIinventory17[52][s] = addImgInst("TournyPetBG" + min(2, s) + ".png")
        attachImageToActor(this._UIinventory17[52][s], this.actor, floor(this._GenINFO[112][s][0]), floor(this._GenINFO[112][s][1]), 1)
        this._UIinventory17On[52][s] = 1
    for s in range(5):
        this._DN1 = if this._GenINFO[192] == 1
            then round(
                FirebaseStorage.getLevelUpData()[s][2]
                / FirebaseStorage.getLevelUpData()[s][1] * 100
            )
            else round(
                FirebaseStorage.getShopData()[s][2]
                / FirebaseStorage.getShopData()[s][1] * 100
            )
        if str(this._DN1) in ["90", "85", "80", "70", "50"]:
            this._UIinventory17[53][s + 1] = addImgInst("TournyPetDiscount"
              + ["90", "85", "80", "70", "50"].indexOf(str(this._DN1))
              + ".png")
            GrowImgInstREAL(this._UIinventory17[53][s + 1], 0, 0, 0, "OriginCentered")
        else:
            this._UIinventory17[53][s + 1] = addImgInst("Blank.png")
        attachImageToActor(this._UIinventory17[53][s
          + 1], this.actor, floor(this._GenINFO[112][s
          + 1][0] + (205 - 77 * floor((99 + s) / 100))), floor(this._GenINFO[112][s
          + 1][1] + 20), 1)
        this._UIinventory17On[53][s + 1] = 1
    if this._GenINFO[118] == -1:
        this._GenINFO[109][0] = 0
        this._GenINFO[111][0].disableActorDrawing()
    else:
        this._GenINFO[109][0] = CustomLists.EvolvingBundles[floor(this._GenINFO[118])][0]
    for s in range(5):
        this._GenINFO[109][round(s + 1)] = if this._GenINFO[192] == 1
            then FirebaseStorage.getLevelUpData()[s][0]
            else FirebaseStorage.getShopData()[s][0]
    for s in range(6):
        this._GenINFO[111][s].setAnimation(str(CustomLists.CompanionDB[floor(this._GenINFO[109][s])][0]))
        this._GenINFO[111][s].ActorEvents_1._MonsterType = str(CustomLists.CompanionDB[floor(this._GenINFO[109][s])][0])
        r = save.MonsterDefinitionsGET
        i = r[this._GenINFO[111][s].ActorEvents_1._MonsterType].DeathFrame
        this._GenINFO[111][s].ActorEvents_1._DeathFrame = i
        i = save.MonsterDefinitionsGET
        i = i[this._GenINFO[111][s].ActorEvents_1._MonsterType].MovingFrame
        this._GenINFO[111][s].ActorEvents_1._MovingFrame = i
        this._GenINFO[111][s].ActorEvents_1._LeashSize = 0
        this._GenINFO[111][s].setXCenter(this._GenINFO[112][s][0]
          + (134 - 38 * floor((98 + s) / 100)))
        this._GenINFO[111][s].setY(this._GenINFO[112][s][1]
          + (315 - 185 * floor((98 + s) / 100)
          + -1 * this._GenINFO[111][s].getHeight()))
        this._GenINFO[111][s].growTo(0, 0, 0, Easing.linear)
        if s < 2:
            this._GenINFO[111][s].growTo(3, 3, 0.25 + 0.05 * s, Easing.expoOut)
        else:
            this._GenINFO[111][s].growTo(2, 2, 0.25 + 0.05 * s, Easing.expoOut)
        this._GenINFO[111][s].enableActorDrawing()
        if this._GenINFO[118] == -1:
            this._GenINFO[111][0].disableActorDrawing()
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `PlaySound`, `addImgInst`, `disableActorDrawing`, `enableActorDrawing`, `getHeight`, `get_height`, `get_width`, `growTo`, `indexOf`, `push`, `setAnimation`, `setXCenter`, `setY`, `set_alpha`, `set_rotation`, `split`  
**Reads:** `BundlesReceived`, `CustomLists`, `DummyNumber2`, `DummyText2`, `GetPlayersUsernames`, `MonsterDefinitionsGET`, `OptionsListAccount`, `PopupType`  

### _customEvent_TournyStuff2

**Tables:** `CompanionDB[*][0]`

```python
if "a" in this._TRIGGEREDtext:
    this._GenINFO[106] = 1
    save.OptionsListAccount[493] = FirebaseStorage.getPlayerMatchDay()
    this._GenINFO[103] = 0
    this._GenINFO[101] = FirebaseStorage.getPlayerMatch(round(this._GenINFO[103]))
    if "temp" in str(this._GenINFO[101][0][2]):
        this._GenINFO[97] = str(this._GenINFO[101][0][2]).split("temp")[0]
        this._GenINFO[98] = str(this._GenINFO[101][0][2]).split("temp")[1]
    else:
        this._GenINFO[97] = -1
        this._GenINFO[98] = 0
    this._TRIGGEREDtext = "cegh"
    this._customEvent_TournyStuff()
if "b" in this._TRIGGEREDtext
    and this._GenINFO[103] < round(FirebaseStorage.countAllPlayerMatches() - 1):
    this._GenINFO[103] = round(this._GenINFO[103] + 1)
    this._GenINFO[101] = FirebaseStorage.getPlayerMatch(round(this._GenINFO[103]))
    if "temp" in str(this._GenINFO[101][0][2]):
        this._GenINFO[97] = str(this._GenINFO[101][0][2]).split("temp")[0]
        this._GenINFO[98] = str(this._GenINFO[101][0][2]).split("temp")[1]
    else:
        this._GenINFO[97] = -1
        this._GenINFO[98] = 0
    this._TRIGGEREDtext = "cegh"
    this._customEvent_TournyStuff()
if "c" in this._TRIGGEREDtext and "cegh" != this._TRIGGEREDtext:
    this._GenINFO[57] = "zzyzxRAID"
    this._GenINFO[65] = this._GenINFO[63]
    this._DL2 = FirebaseStorage.getRaidLineupList()
    this._GenINFO[56] = []
    for index in range(round(len(str(this._DL2[floor(this._GenINFO[63])]).split(";")))):
        this._GenINFO[56].push(str(this._DL2[floor(this._GenINFO[63])]).split(";")[index])
if "d" in this._TRIGGEREDtext:
    for index2 in range(3):
        this._GenINFO[184][index2].setAnimation(str(CustomLists.CompanionDB[floor(str(this._GenINFO[185]).split(",")[index2])][0]))
        this._GenINFO[184][index2].ActorEvents_1._MonsterType = str(CustomLists.CompanionDB[floor(str(this._GenINFO[185]).split(",")[index2])][0])
        i = save.MonsterDefinitionsGET
        i = i[this._GenINFO[184][index2].ActorEvents_1._MonsterType].DeathFrame
        this._GenINFO[184][index2].ActorEvents_1._DeathFrame = i
        i = save.MonsterDefinitionsGET
        i = i[this._GenINFO[184][index2].ActorEvents_1._MonsterType].MovingFrame
        this._GenINFO[184][index2].ActorEvents_1._MovingFrame = i
        this._GenINFO[184][index2].ActorEvents_1._LeashSize = 0
        this._GenINFO[184][index2].setXCenter(502 + 173 * index2)
        this._GenINFO[184][index2].setY(356
          + -1 * this._GenINFO[184][index2].getHeight())
        this._GenINFO[184][index2].growTo(0, 0, 0, Easing.linear)
        this._GenINFO[184][index2].growTo(-2, 2, 0.25 + 0.05 * index2, Easing.expoOut)
        this._GenINFO[184][index2].enableActorDrawing()
if "e" in this._TRIGGEREDtext and "cegh" != this._TRIGGEREDtext:
    this._GenINFO[184][0].disableActorDrawing()
    this._GenINFO[184][1].disableActorDrawing()
    this._GenINFO[184][2].disableActorDrawing()
if "f" in this._TRIGGEREDtext:
    this._GenINFO[106] = 1
    save.OptionsListAccount[610] = FirebaseStorage.getPlayerRaidDay()
    this._GenINFO[103] = 0
    this._GenINFO[101] = FirebaseStorage.getPlayerRaid()
    this._GenINFO[97] = this._GenINFO[101][0][2]
    this._GenINFO[98] = 99
    this._TRIGGEREDtext = "cegh"
    this._customEvent_TournyStuff()
```

**Uses:** `_customEvent_TournyStuff`, `disableActorDrawing`, `enableActorDrawing`, `getHeight`, `growTo`, `push`, `setAnimation`, `setXCenter`, `setY`, `split`  
**Reads:** `CustomLists`, `MonsterDefinitionsGET`, `OptionsListAccount`  

### _customEvent_sushistuff

**Tables:** `Research[32][*]`

```python
SushiUpgradeOrder_entry = CustomLists.Research[32 = SushiUpgradeOrder][round(this._DRI
  + this._GenINFO[145])]
if "a" in this._TRIGGEREDtext:
    for i in range(120):
        this._UIinventory17[65][i].set_alpha(0)
        this._UIinventory17[66][i].set_alpha(0)
    for i in range(len(this._UIinventory17[68])):
        if str(i) in ["0", "99"]:
            this._UIinventory17[68][i].set_alpha(0)
if "b" in this._TRIGGEREDtext:
    for index in range(120):
        this._UIinventory17[65][index].set_alpha(1)
        this._UIinventory17[66][index].set_alpha(1)
if "c" in this._TRIGGEREDtext:
    this._UIinventory17[69].set_alpha(0)
    this._UIinventory17[70][0].set_alpha(0)
    this._UIinventory17[70][1].set_alpha(0)
    this._UIinventory17[70][2].set_alpha(0)
    this._UIinventory17[70][3].set_alpha(0)
    this._UIinventory17[70][4].set_alpha(0)
    this._UIinventory17[70][5].set_alpha(0)
if "d" in this._TRIGGEREDtext:
    this._UIinventory17[69].set_alpha(1)
    this._UIinventory17[70][0].set_alpha(1)
    this._UIinventory17[70][1].set_alpha(1)
    this._UIinventory17[70][2].set_alpha(1)
    this._UIinventory17[70][3].set_alpha(1)
    this._UIinventory17[70][4].set_alpha(1)
    this._UIinventory17[70][5].set_alpha(1)
if "e" in this._TRIGGEREDtext:
    for i in range(len(this._UIinventory17[71])):
        this._UIinventory17[71][i].set_alpha(0)
    for i in range(len(this._UIinventory17[72])):
        this._UIinventory17[72][i].set_alpha(0)
if "f" in this._TRIGGEREDtext:
    for index2 in range(len(this._UIinventory17[71])):
        if save.Sushi[5][index2] >= 0:
            this._UIinventory17[71][index2].set_alpha(1)
if "g" in this._TRIGGEREDtext:
    for index3 in range(6):
        if this._UIinventory17On[70][index3] == 1:
            removeImage(this._UIinventory17[70][index3])
            this._UIinventory17On[70][index3] = 0
        this._UIinventory17[70][index3] = addImgInst("SushiUpg"
          + CustomLists.Research[32 = SushiUpgradeOrder][round(this._GenINFO[145]
          + index3)] + ".png")
        if save.Lv0[20] < SushiStuff("UpgLvREQ", round(this._GenINFO[145] + index3), 0):
            this._UIinventory17[70][index3] = addImgInst("Blank.png")
        if round(this._GenINFO[145] + index3) >= 1
            and save.Sushi[2][floor(CustomLists.Research[32 = SushiUpgradeOrder][round(this._GenINFO[145] + index3 - 1)])] == 0:
            this._UIinventory17[70][index3] = addImgInst("Blank.png")
        attachImageToActor(this._UIinventory17[70][index3], this.actor, 28, round(39
          + 61 * index3), 1)
        this._UIinventory17On[70][index3] = 1
if "h" in this._TRIGGEREDtext:
    this._DN1 = StringTools.replace(this._TRIGGEREDtext, "h", "")
    if this._UIinventory17On[65][floor(this._DN1)] == 1:
        removeImage(this._UIinventory17[65][floor(this._DN1)])
        this._UIinventory17On[65][floor(this._DN1)] = 0
    if this._UIinventory17On[66][floor(this._DN1)] == 1:
        removeImage(this._UIinventory17[66][floor(this._DN1)])
        this._UIinventory17On[66][floor(this._DN1)] = 0
    if save.Sushi[1][floor(this._DN1)] >= 0:
        this._UIinventory17[65][floor(this._DN1)] = addImgInst("SushiSlot"
          + round(save.Sushi[1][floor(this._DN1)])
          + ".png")
    else:
        this._UIinventory17[65][floor(this._DN1)] = addImgInst("Blank.png")
    if save.Sushi[0][floor(this._DN1)] >= 0:
        this._UIinventory17[66][floor(this._DN1)] = addImgInst("Sushi"
          + round(save.Sushi[0][floor(this._DN1)])
          + ".png")
    else:
        this._UIinventory17[66][floor(this._DN1)] = addImgInst("Blank.png")
    for index4 in range(2):
        GrowImgInstREAL(this._UIinventory17[round(65
          + index4)][floor(this._DN1)], 0, 0, 0, "OriginCentered")
        attachImageToActor(this._UIinventory17[round(65
          + index4)][floor(this._DN1)], this.actor, round(26
          + 47 * (this._DN1 - 15 * floor(this._DN1 / 15))), round(30
          + 47 * floor(this._DN1 / 15)), 1)
        this._UIinventory17On[round(65 + index4)][floor(this._DN1)] = 1
        if index4 == 0:
            setOrderForImage(
                this._UIinventory17[round(65 + index4)][floor(this._DN1)],
                getOrderForImage(this._UIinventory17[64]) + 1
            )
if "i" in this._TRIGGEREDtext:
    this._DN1 = StringTools.replace(this._TRIGGEREDtext, "i", "")
    if this._UIinventory17On[66][floor(this._DN1)] == 1:
        removeImage(this._UIinventory17[66][floor(this._DN1)])
        this._UIinventory17On[66][floor(this._DN1)] = 0
    save.Sushi[0][floor(this._DN1)] = round(min(SushiStuff("MaxTier", 0, 0), save.Sushi[0][floor(this._DN1)]
      + 1))
    if randomFloat() < SushiStuff("FireplaceEffect", 2, 0) / 100
        and save.Sushi[3][floor(this._DN1 % 15)] == 2
        and save.Sushi[5][floor(save.Sushi[0][floor(this._DN1)])] != -1:
        save.Sushi[0][floor(this._DN1)] = round(min(SushiStuff("MaxTier", 0, 0), save.Sushi[0][floor(this._DN1)]
          + 1))
    if SushiStuff("ComboSysUnlocked", 0, 0) == 1:
        if this._GenINFO[211] > 0:
            this._GenINFO[210] += (save.Sushi[0][floor(this._DN1)] + 1)
            if this._GenINFO[210] >= save.Sushi[4][8]:
                save.Sushi[4][8] = this._GenINFO[210]
        else:
            this._GenINFO[210] = 0
            this._GenINFO[210] += (save.Sushi[0][floor(this._DN1)] + 1)
        this._GenINFO[211] = 180
    save.Sushi[4][3] += SushiStuff("NewSushiInstaMoney", 0, 0)
        * SushiStuff("CurrencyPerSlot", this._DN1, 0)
    if SushiStuff("UpgradeQTY", 29, 0) >= 1
        and this._GenINFO[158] == 0
        and save.Sushi[0][floor(this._DN1)] < SushiStuff("UniqueSushi", 0, 0) - 5:
        this._DL1 = []
        for index5 in range(25):
            if not (save.Sushi[0][floor(this._DN1 + (1 + index5))] < save.Sushi[0][floor(this._DN1 + index5)]
                and save.Sushi[0][floor(this._DN1 + (1 + index5))] >= 0
                and save.Sushi[1][floor(this._DN1 + (1 + index5))] > -1):
                break
            this._DL1.push(this._DN1 + (1 + index5))
        if len(this._DL1) > 0:
            this._GenINFO[157].push(this._DL1)
    this._GenINFO[158] = 0
    this._UIinventory17[66][floor(this._DN1)] = addImgInst("Sushi"
      + round(save.Sushi[0][floor(this._DN1)])
      + ".png")
    if save.Sushi[5][floor(save.Sushi[0][floor(this._DN1)])] == -1:
        save.Sushi[4][3] += 5 * pow(2, save.Sushi[0][floor(this._DN1)])
        e = 0
        save.Sushi[5][floor(save.Sushi[0][floor(this._DN1)])] = 0
        while e < 20:
            e += 1
            this._DL1 = []
            this._DL1.push(addImgInst("SushiNEWegg" + randomInt(0, 2) + ".png"))
            this._DL1.push(randomInt(30, 70))
            this._DL1.push(randomInt(0, 360))
            GrowImgInstREAL(this._DL1[0], 1, 1, 1, "OriginCentered")
            attachImageToActor(this._DL1[0], this.actor, round(41
              + 47 * (this._DN1 - 15 * floor(this._DN1 / 15))), round(46
              + 47 * floor(this._DN1 / 15)), 1)
            moveImageBy(
                this._DL1[0],
                Math.cos(0.01745329251994278 * this._DL1[2]) * this._DL1[1],
                Math.sin(0.01745329251994278 * this._DL1[2])
                  * this._DL1[1], randomFloatBetween(1.4, 1.7), Easing.expoOut
            )
            fadeImageTo(this._DL1[0], 0, randomFloatBetween(1.95, 2.4), Easing.expoIn)
            GrowImgInstREAL(this._DL1[0], 130, 130, 0.3, "Back Out")
            this._DL1[1] = 3
            this._DL1[2] = 500
            this._GenINFO[160].push(this._DL1)
        this._DL1 = []
        this._DL1.push(addImgInst("SushiNEW.png"))
        GrowImgInstREAL(this._DL1[0], 1, 1, 1, "OriginCentered")
        attachImageToActor(this._DL1[0], this.actor, round(5
          + 47 * (this._DN1 - 15 * floor(this._DN1 / 15))), round(10
          + 47 * floor(this._DN1 / 15)), 1)
        this._DL1[0].set_rotation(45)
        spinImageTo(this._DL1[0], 0, 0.75, Easing.backOut)
        AdjustImgInst("width", this._DL1[0], 15)
        AdjustImgInst("height", this._DL1[0], 15)
        GrowImgInstREAL(this._DL1[0], 100, 100, 1.5, "Bounce Out")
        moveImageBy(this._DL1[0], 0, -20, 4, Easing.quadOut)
        fadeImageTo(this._DL1[0], 0, 4, Easing.expoIn)
        this._DL1.push(1)
        this._DL1.push(800)
        this._GenINFO[160].push(this._DL1)
        this._DN7 = SushiStuff("UniqueSushi", -1, 0)
    if SushiStuff("KnowledgeLVunlocked", 0, 0) == 1:
        save.Sushi[6][floor(save.Sushi[0][floor(this._DN1)])] += SushiStuff("KnowledgeXP_base", 0, 0)
            * SushiStuff("KnowledgeXP_multi", this._DN1, 0)
    GrowImgInstREAL(this._UIinventory17[66][floor(this._DN1)], 0, 0, 0, "OriginCentered")
    attachImageToActor(this._UIinventory17[66][floor(this._DN1)], this.actor, round(26
      + 47 * (this._DN1 - 15 * floor(this._DN1 / 15))), round(30
      + 47 * floor(this._DN1 / 15)), 1)
    if this._GenINFO[142] != 0:
        this._UIinventory17[66][floor(this._DN1)].set_alpha(0)
    this._UIinventory17On[66][floor(this._DN1)] = 1
    AdjustImgInst("width", this._UIinventory17[66][floor(this._DN1)], 15)
    AdjustImgInst("height", this._UIinventory17[66][floor(this._DN1)], 15)
    GrowImgInstREAL(this._UIinventory17[66][floor(this._DN1)], 100, 100, 1.7, "Bounce Out")
if "j" in this._TRIGGEREDtext:
    for index6 in range(6):
        this._DRI = index6
        if SushiStuff("CanWeBuyUpg", round(this._DRI + this._GenINFO[145]), 0) == 1
            and IsXYmouseWithinBounds(606, 711, 38 + 61 * this._DRI, 91 + 61 * this._DRI) == 1
            and save.Lv0[20] >= SushiStuff("UpgLvREQ", round(this._DRI + this._GenINFO[145]), 0):
            save.Sushi[4][3] -= SushiStuff("UpgCost", round(this._DRI
              + this._GenINFO[145]), 0)
            save.Sushi[2][floor(SushiUpgradeOrder_entry)] = round(save.Sushi[2][floor(SushiUpgradeOrder_entry)]
              + 1)
            if SushiUpgradeOrder_entry == 0:
                this._TRIGGEREDtext = "k0"
                this._customEvent_sushistuff()
            elif SushiUpgradeOrder_entry == 14:
                this._TRIGGEREDtext = "k1"
                this._customEvent_sushistuff()
            elif SushiUpgradeOrder_entry == 15:
                this._TRIGGEREDtext = "k2"
                this._customEvent_sushistuff()
            elif SushiUpgradeOrder_entry == 16:
                this._TRIGGEREDtext = "k3"
                this._customEvent_sushistuff()
            elif SushiUpgradeOrder_entry == 23:
                for index7 in range(15):
                    if save.Sushi[3][round(7 + (1 - index7 % 2 * 2) * floor((index7 + 1) / 2))] == -1:
                        save.Sushi[3][round(7 + (1 - index7 % 2 * 2)
                          * floor((index7 + 1) / 2))] = 0
                        break
            elif not (SushiUpgradeOrder_entry != 17
                and SushiUpgradeOrder_entry != 18
                and SushiUpgradeOrder_entry != 19):
                save.Sushi[4][round(SushiUpgradeOrder_entry
                  - 12)] = round(4 + save.Sushi[4][round(SushiUpgradeOrder_entry - 12)])
            this._DN7 = SushiStuff("CurrencyperHR", -1, 0)
            break
if "k" in this._TRIGGEREDtext:
    this._DN1 = StringTools.replace(this._TRIGGEREDtext, "k", "")
    this._DL1 = "7 1 8 2 9 3 10 4 11 5 12 6 13 7 14 7".split(" ")
    this._DN2 = 49
    this._GenINFO[155] = 1
    e = 0
    while e < len(this._DL1) and (this._DRI = i = e++, this._GenINFO[155] == 1):
        r = 0
        while r < floor(this._DL1[floor(this._DRI)]):
            r += 1
            if save.Sushi[1][floor(this._DN2)] == -1:
                save.Sushi[1][floor(this._DN2)] = this._DN1
                this._TRIGGEREDtext = "h" + this._DN2
                this._customEvent_sushistuff()
                this._UIinventory17[65][floor(this._DN2)].set_alpha(0)
                this._UIinventory17[66][floor(this._DN2)].set_alpha(0)
                this._GenINFO[155] = 0
                break
            if this._DRI % 4 == 0:
                this._DN2 = round(this._DN2 + 1)
            elif this._DRI % 4 == 1:
                this._DN2 = round(this._DN2 + 15)
            elif this._DRI % 4 == 2:
                this._DN2 = round(this._DN2 + -1)
            elif this._DRI % 4 == 3:
                this._DN2 = round(this._DN2 + -15)
if "l" in this._TRIGGEREDtext:
    for index8 in range(120):
        this._DRI = index8
        if save.Sushi[1][floor(this._DRI)] == 2
            and save.Sushi[0][floor(this._DRI)] >= 0:
            for index9 in range(floor(save.Sushi[0][floor(this._DRI)])):
                save.Sushi[6][index9] += SushiStuff("SlotEffect", 2, 0)
                    * SushiStuff("KnowledgeXP_multi", this._DRI, 0)
        if save.Sushi[1][floor(this._DRI)] == 3
            and save.Sushi[0][floor(this._DRI)] >= 0:
            save.Sushi[6][floor(save.Sushi[0][floor(this._DRI)])] += SushiStuff("SlotEffect", 3, 0)
                * SushiStuff("KnowledgeXP_multi", index8, 0)
    if SushiStuff("isButtonUnlocked", 1, 0) == 1:
        save.Sushi[4][5] = round(save.Sushi[4][5]
          + (1 + ResearchStuff("Grid_Bonus", 188, 1)))
    if SushiStuff("isButtonUnlocked", 2, 0) == 1:
        save.Sushi[4][6] = round(save.Sushi[4][6]
          + (1 + ResearchStuff("Grid_Bonus", 188, 1)))
    if SushiStuff("isButtonUnlocked", 3, 0) == 1:
        save.Sushi[4][7] = round(save.Sushi[4][7]
          + (1 + ResearchStuff("Grid_Bonus", 188, 1)))
if "m" in this._TRIGGEREDtext:
    this._GenINFO[154] = 0
    this._DN1 = 1
    for index10 in range(120):
        if save.Sushi[1][index10] >= 0 and save.Sushi[0][index10] == -1:
            this._DN1 = 0
            break
    if this._DN1 == 1:
        this._GenINFO[154] = 1
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `ResearchStuff`, `SushiStuff`, `_customEvent_sushistuff`, `addImgInst`, `push`, `set_alpha`, `set_rotation`, `split`  
**Reads:** `CustomLists`, `Lv0`, `Sushi`  

### _event_

**Tables:** `GamingBoxes[8][3]`, `Occurrences[*][1]`, `Research[2]`, `Research[2][*]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 96:
        if IsXYmouseWithinBounds(891, 956, 6, 31) == 1:
            save.MenuType2 = 0
        if this._GenINFO[0] == 0
            and this._GenINFO[3] == -1
            and IsXYmouseWithinBounds(15, 609, 26, 378) == 1:
            this._DN1 = round(
                floor((getMouseX() - 14) / 30) + 20
                * floor((getMouseY() - 23) / 30)
            )
            if ResearchStuff("Grid_CanWeSelect", this._DN1, 0) == 1:
                this._GenINFO[1] = if this._DN1 == this._GenINFO[1] then -1 else this._DN1
        if IsXYmouseWithinBounds(507, 602, 411, 448) == 1
            and this._GenINFO[1] >= 0
            and this._GenINFO[3] == -1
            and ResearchStuff("Grid_CanWeUpgrade", this._GenINFO[1], 0) == 1
            and save.OptionsListAccount[512] >= 2:
            save.OptionsListAccount[512] = max(3, save.OptionsListAccount[512])
            if save.QuestComplete.Toobus_Goobus4 == 0:
                save.QuestStatus.Toobus_Goobus4[2] = 1
            save.Research[0][floor(this._GenINFO[1])] = round(save.Research[0][floor(this._GenINFO[1])]
              + 1)
            for i in range(9):
                this._GenINFO[4][floor(max(0, min(239, this._GenINFO[1]
                  - 21 + (i + 17 * floor(i / 3)))))] = -2
            if this._GenINFO[1] == 90:
                save.Research[7][2] = round(save.Research[7][2] + 1)
            if this._GenINFO[1] == 147:
                save.Research[7][8] = round(save.Research[7][8] + 1)
            if this._GenINFO[1] == 186:
                save.Research[7][10] = round(save.Research[7][10] + 1)
            this._TRIGGEREDtext = "a"
            this._customEvent_ResearchStuffs()
            this._DN1 = ResearchStuff("Grid_PTSspent", -1, 0)
            if this._GenINFO[1] == 112:
                this._DN1 = ResearchStuff("TotalOccurrencesFound", -1, 0)
            if this._GenINFO[1] == 108:
                CustomLists.GamingBoxes[8][3] = "409"
            if not (this._GenINFO[1] != 72 and this._GenINFO[1] != 91):
                save.MenuType2 = 0
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 4
                if this._GenINFO[1] == 72:
                    i = str(DialogueETC("Lava_Flame2", "You're_looking_for_a_brand_new_Kaleidoscope?_It's_all_yours,_enjoy!", getScreenX()
                      + 70, getScreenY() + 50))
                else:
                    i = str(DialogueETC("Lava_Flame2", "Hey_"
                      + save.UserInfo[0] + ",_you're_after_a_new_Optical_Monocle?_You've_got_it!", getScreenX()
                      + 70, getScreenY() + 50))
                save.DummyText = i
        if IsXYmouseWithinBounds(20, 72, 387, 451) == 1
            and ResearchStuff("Grid_CanWeUseButton", 0, 0) == 1
            and this._GenINFO[0] != 1.5
            and this._GenINFO[0] != 2.5
            and this._GenINFO[1] == -1
            or IsXYmouseWithinBounds(73, 126, 387, 451) == 1
            and ResearchStuff("Grid_CanWeUseButton", 1, 0) == 1
            and this._GenINFO[0] == 2:
            if this._GenINFO[0] != 2:
                this._GenINFO[0] = 2
                this._GenINFO[6] = -1
                this._GenINFO[1] = -1
                this._GenINFO[17] = -1
                AdjustImgInst("width", this._UIinventory17[9][0], 93)
                AdjustImgInst("height", this._UIinventory17[9][0], 93)
                GrowImgInstREAL(this._UIinventory17[9][0], 100, 100, 0.15, "Back In")
                e = 0
                while e < len(CustomLists.Research[2]):
                    i = e
                    e += 1
                    if i < ResearchStuff("PostyNotesOwned", 0, 0):
                        this._UIinventory17[5][i].set_alpha(1)
                    moveImageTo(
                        this._UIinventory17[5][i],
                        str(CustomLists.Research[2][i]).split(",")[3],
                        str(CustomLists.Research[2][i]).split(",")[4], 0.7
                          + 0.07 * i, Easing.quadOut
                    )
                    this._UIinventory17[5][i].set_rotation(-14
                      * str(CustomLists.Research[2][i]).split(",")[2])
                    spinImageTo(
                        this._UIinventory17[5][i],
                        str(CustomLists.Research[2][i]).split(",")[2], 0.9
                          + 0.07 * i, Easing.expoOut
                    )
            elif this._GenINFO[0] == 2:
                this._GenINFO[0] = 0
                this._GenINFO[17] = -1
                for index in range(14):
                    moveImageTo(
                        this._UIinventory17[5][index],
                        str(CustomLists.Research[2][index]).split(",")[0],
                        str(CustomLists.Research[2][index]).split(",")[1], 1.2, Easing.expoOut
                    )
        if IsXYmouseWithinBounds(12, 610, 20, 381) == 1 and this._GenINFO[0] == 2:
            e = 0
            while e < len(CustomLists.Research[2]):
                i = e
                e += 1
                if i < ResearchStuff("PostyNotesOwned", 0, 0)
                    and DistanceEqn(getMouseX(), getMouseY(), 55 + str(CustomLists.Research[2][i]).split(",")[3], 55 + str(CustomLists.Research[2][i]).split(",")[4]) < 60:
                    this._GenINFO[17] = if this._GenINFO[17] == i then -1 else i
                    break
        if IsXYmouseWithinBounds(73, 126, 387, 451) == 1
            and ResearchStuff("Grid_CanWeUseButton", 1, 0) == 1
            and this._GenINFO[0] != 1.5
            and this._GenINFO[0] != 2.5
            and this._GenINFO[1] == -1:
            if this._GenINFO[0] == 0:
                this._GenINFO[0] = 1
                this._GenINFO[6] = -1
                this._GenINFO[1] = -1
                AdjustImgInst("width", this._UIinventory17[9][1], 93)
                AdjustImgInst("height", this._UIinventory17[9][1], 93)
                GrowImgInstREAL(this._UIinventory17[9][1], 100, 100, 0.15, "Back In")
            elif this._GenINFO[0] == 1:
                this._GenINFO[0] = 0
                this._GenINFO[3] = -1
                this._GenINFO[6] = -1
        if this._GenINFO[0] == 1
            and this._GenINFO[6] >= 0
            and ResearchStuff("CanRotateShapes", 0, 0) == 1
            and this._GenINFO[14] == 30:
            if IsXYmouseWithinBounds(547, 602, 395, 447) == 1:
                save.Research[6][round(4 * this._GenINFO[6] + 2)] += 5
                this._UIinventory17[10][2].set_rotation(27)
                spinImageTo(this._UIinventory17[10][2], 0, 0.25, Easing.backOut)
            elif IsXYmouseWithinBounds(136, 191, 395, 447) == 1:
                save.Research[6][round(4 * this._GenINFO[6] + 2)] += -5
                this._UIinventory17[10][1].set_rotation(-27)
                spinImageTo(this._UIinventory17[10][1], 0, 0.25, Easing.backOut)
            this._TRIGGEREDtext = "cb"
            this._customEvent_ResearchStuffs()
        if this._GenINFO[3] >= 100 and this._GenINFO[3] < 200:
            this._DN1 = round(this._GenINFO[3] - 100)
            if IsXYmouseWithinBounds(642, 940, 39, 365) == 1:
                this._DN2 = round(
                    floor((getMouseX() - 642) / 38) + 8
                    * floor(
                        (getMouseY() - 39)
                        / ResearchStuff("OccurrenceYspacing", 0, 0)
                    )
                )
                if this._DN2 < ResearchStuff("OccurrencesToBeFound", 0, 0):
                    if save.Research[2][floor(this._DN2)] >= 1
                        and save.Lv0[20] >= CustomLists.Occurrences[floor(this._DN2)][1]:
                        save.OptionsListAccount[512] = max(2, save.OptionsListAccount[512])
                        if save.QuestComplete.Toobus_Goobus4 == 0:
                            save.QuestStatus.Toobus_Goobus4[1] = 1
                        save.Research[5][round(4
                          * this._DN1)] = round(640
                          + 38 * (this._DN2 - 8 * floor(this._DN2 / 8)))
                        save.Research[5][round(4
                          * this._DN1 + 1)] = round(37
                          + ResearchStuff("OccurrenceYspacing", 0, 0)
                          * floor(this._DN2 / 8))
                        save.Research[5][round(4 * this._DN1 + 2)] = this._DN2
                        this._DN3 = 0
                        for i in range(floor(ResearchStuff("MagnifiersOwned", 0, 0))):
                            if save.Research[5][round(4 * i + 2)] == this._DN2:
                                this._DN3 = round(this._DN3 + 1)
                        if this._DN3 > ResearchStuff("MagnifiersPerSlot", 0, 0):
                            this._DN5 = 0
                            while this._DN5 < 998:
                                this._DN4 = randomInt(0, round(ResearchStuff("MagnifiersPerSlot", 0, 0)
                                  - 1))
                                this._DN5 = 0
                                for index2 in range(floor(ResearchStuff("MagnifiersOwned", 0, 0))):
                                    if save.Research[5][round(4 * index2 + 2)] == this._DN2:
                                        if index2 != this._DN1
                                            and this._DN5 == this._DN4:
                                            this._DN5 = 999
                                            save.Research[5][round(4
                                              * index2)] = randomInt(680, 900)
                                            save.Research[5][round(4
                                              * index2 + 1)] = randomInt(100, 300)
                                            save.Research[5][round(4 * index2 + 2)] = -1
                                            moveImageTo(
                                                this._UIinventory17[7][index2],
                                                save.Research[5][round(4 * index2)],
                                                save.Research[5][round(4
                                                  * index2 + 1)], 0.9, Easing.quadOut
                                            )
                                            GrowImgInstREAL(this._UIinventory17[7][index2], 100, 100, 0.4, "Strong In")
                                            break
                                        this._DN5 = min(round(this._DN5 + 1), this._DN4)
                    else:
                        this._UIinventory17[7][floor(this._DN1)].set_rotation(80)
                        spinImageTo(this._UIinventory17[7][floor(this._DN1)], 0, 1.4, Easing.elasticOut)
                        GrowImgInstREAL(this._UIinventory17[7][floor(this._DN1)], 100, 100, 0.4, "Strong In")
                        save.Research[5][round(4 * this._DN1)] = randomInt(680, 900)
                        save.Research[5][round(4 * this._DN1 + 1)] = randomInt(100, 300)
                        moveImageTo(
                            this._UIinventory17[7][floor(this._DN1)],
                            save.Research[5][round(4 * this._DN1)],
                            save.Research[5][round(4
                              * this._DN1 + 1)], 0.9, Easing.quadOut
                        )
            if save.Research[5][round(4 * (this._GenINFO[3] - 100) + 2)] == -1:
                GrowImgInstREAL(this._UIinventory17[7][round(this._GenINFO[3]
                  - 100)], 100, 100, 0.12, "None")
            this._TRIGGEREDtext = "e"
            this._customEvent_ResearchStuffs()
        this._GenINFO[3] = -1
    this._GenINFO[13] = 30
    this._GenINFO[14] = 30
```

**Uses:** `AdjustImgInst`, `DialogueETC`, `DistanceEqn`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `ResearchStuff`, `_customEvent_ResearchStuffs`, `set_alpha`, `set_rotation`, `split`  
**Reads:** `CustomLists`, `DummyNumber`, `DummyText`, `DummyText3`, `Lv0`, `MenuType2`, `OptionsListAccount`, `QuestComplete`, `QuestStatus`, `Research`, `UserInfo`  

### _event_10

**Inputs:** `graphics`, `t`, `i`

**Tables:** `ButtonTasks[*][0]`, `CompanionDB[*][0]`, `CompanionDB[*][7]`, `Research[26][*]`, `Research[27][*]`, `Research[29][*]`, `UpgradeVault[*][0]`, `UpgradeVault[*][4]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 104:
        graphics.setFont(getFont(746))
        for index in range(3):
            if IsXYmouseWithinBounds(115 + 285 * index, 230 + 285 * index, 393, 465) == 1
                and isMouseDown():
                this._DT1 = str(["残", "蒸", "蒲"][index])
            elif IsXYmouseWithinBounds(109 + 285 * index, 375 + 285 * index, 30, 470) == 1:
                this._DT1 = str(["疯", "疫", "疗"][index])
            else:
                this._DT1 = str(["箔", "策", "答"][index])
            if this._GenINFO[168] == index:
                graphics.setFont(getFont(472))
                this._DT1 = "Verifying"
                if this._GenINFO[171] >= 2:
                    this._DT1 = "Purchase"
                graphics.drawString(
                    this._DT1,
                    round(174 + 285 * index
                      - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 422
                )
                this._DT1 = "Purchase"
                if this._GenINFO[171] >= 2:
                    this._DT1 = "SUCCESS!"
                else:
                    s = 0
                    while s < floor(3.5 * abs(Trigg("sin", 0, 1))):
                        s += 1
                        this._DT1 += "."
                graphics.drawString(
                    this._DT1,
                    round(174 + 285 * index
                      - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 443
                )
            else:
                graphics.setFont(getFont(746))
                graphics.drawString(
                    this._DT1, 136 + 285 * index,
                    round(this._UIinventory17[75][index].get_y() / Engine.SCALE + 396)
                )
        graphics.drawString(
            "诉", 507,
            round(this._UIinventory17[75][1].get_y() / Engine.SCALE + 35)
        )
        graphics.drawString(
            "忘", 938,
            round(this._UIinventory17[75][2].get_y() / Engine.SCALE - 25)
        )
        graphics.drawString(
            "急",
            round(this._UIinventory17[79].get_x() / Engine.SCALE + 111),
            round(this._UIinventory17[79].get_y() / Engine.SCALE - 180)
        )
        graphics.drawString(
            "怠",
            round(this._UIinventory17[79].get_x() / Engine.SCALE + 111),
            round(this._UIinventory17[79].get_y() / Engine.SCALE - 95)
        )
        graphics.drawString(
            "怒",
            round(this._UIinventory17[79].get_x() / Engine.SCALE + 111),
            round(this._UIinventory17[79].get_y() / Engine.SCALE - 48)
        )
    if save.MenuType2 == 103:
        this._DN1 = this._UIinventory17[74].get_x()
            / Engine.SCALE - getScreenX()
        this._DN2 = this._UIinventory17[74].get_y()
            / Engine.SCALE - getScreenY()
        graphics.setFont(getFont(137))
        graphics.drawString(
            "Press_#"
            + round(save.OptionsListAccount[594]
              + 1), round(this._DN1 + 12), round(this._DN2
              + 12)
        )
        if this._GenINFO[162] == 1:
            this._DT1 = "}x_Res._XP割,}x_Minehead@薄,}x_Sushi@蔵,}x_Arti.@Odds,}x_Xtra明,}x_Spelunk@番,}x_Cooking_SPD,}x_Crop_Evo,+{%_Class_XP,"
            for index2 in range(9):
                if Minehead("Button_Bonuses", index2, 0) > 0:
                    graphics.setFont(getFont(109))
                    this._DT2 = str(this._DT1.split(",")[index2])
                    this._DT2 = StringTools.replace(
                        this._DT2, "{",
                        str(CommaNotation(Minehead("Button_Bonuses", index2, 0)))
                    )
                    this._DT2 = StringTools.replace(
                        this._DT2, "}",
                        StringTools.replace(
                            str(NotateNumber(1 + Minehead("Button_Bonuses", index2, 0)
                              / 100, "MultiplierInfo")), "#", ""
                        )
                    )
                    graphics.drawString(
                        this._DT2,
                        round(this._DN1 + 68.5
                          + (125 * (index2 - 3 * floor(index2 / 3))
                          - graphics.font.getTextWidth(this._DT2)
                          / Engine.SCALE / 2)), round(this._DN2
                          + 40 + 20 * floor(index2
                          / 3))
                    )
        else:
            this._DT1 = str(CustomLists.ButtonTasks[floor(Minehead("Button_Task", 0, 0))][0])
            this._DN3 = Minehead(
                "Button_REQ",
                Minehead("Button_Task", 0, 0), 0
            )
            this._DT1 = if this._DN3 < 1000000
                then StringTools.replace(this._DT1, "{", str(CommaNotation(this._DN3)))
                else StringTools.replace(this._DT1, "{", str(NotateNumber(this._DN3, "Big")))
            this._DT1 += "temp@_You_have:{"
            this._DN3 = Minehead(
                "Button_uHave",
                Minehead("Button_Task", 0, 0), 0
            )
            this._DT1 = if this._DN3 < 1000000
                then StringTools.replace(this._DT1, "{", str(CommaNotation(this._DN3)))
                else StringTools.replace(this._DT1, "{", str(NotateNumber(this._DN3, "Big")))
            this._DL1 = []
            this._DL1.push(340)
            this._DL1.push(0)
            this._DL1.push("")
            if Minehead("Button_uHave", Minehead("Button_Task", 0, 0), 0) < Minehead("Button_REQ", Minehead("Button_Task", 0, 0), 0):
                this._Fonto = getFont(109)
            else:
                this._Fonto = getFont(137)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            graphics.setFont(this._Fonto)
            for index3 in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[index3]),
                    round(this._DN1 + 193 + -graphics.font.getTextWidth(str(this._DL2[index3]))
                      / Engine.SCALE / 2), round(this._DN2
                      + 62 + 4 * floor(index3 / max(1, len(this._DL2) - 1))
                      + 15 * index3 - 7.5 * (len(this._DL2) - 1))
                )
        if this._GenINFO[162] == 0:
            graphics.setFont(getFont(352))
            this._DT1 = round(save.OptionsListAccount[595]) + "_left"
            graphics.drawString(
                this._DT1,
                round(this._DN1 + 343 + -graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), round(this._DN2
                  + 94)
            )
        graphics.setFont(getFont(746))
        if IsXYmouseWithinBounds(this._DN1 + 304, this._DN1 + 380, this._DN2 + 110, this._DN2 + 147) == 1
            and isMouseDown()
            or round(save.OptionsListAccount[595]) < 1:
            this._DT1 = "되"
        else:
            this._DT1 = "됐"
        graphics.drawString(this._DT1, round(this._DN1 + 309), round(this._DN2 + 109))
        graphics.setFont(getFont(746))
        if IsXYmouseWithinBounds(this._DN1 + 143, this._DN1 + 246, this._DN2 + 110, this._DN2 + 147) == 1
            and isMouseDown()
            or Minehead("Button_uHave", Minehead("Button_Task", 0, 0), 0) < Minehead("Button_REQ", Minehead("Button_Task", 0, 0), 0):
            this._DT1 = "针"
        else:
            this._DT1 = "钉"
        graphics.drawString(
            this._DT1,
            round(this._DN1 + 193 + -graphics.font.getTextWidth(this._DT1)
              / Engine.SCALE / 2), round(this._DN2
              + 109)
        )
        this._DT1 = if this._GenINFO[162] == 1 then "释" else "酿"
        graphics.drawString(this._DT1, round(this._DN1 + 5), round(this._DN2 + 107))
    if save.MenuType2 == 99:
        for i in range(6):
            Research_entry2 = save.Research[12][round(i + this._GenINFO[125])]
            Research_entry = floor(CustomLists.Research[26][round(i
              + this._GenINFO[125])])
            this._DRI = i
            graphics.setFont(getFont(746))
            graphics.drawString("Ü", 245, round(52 + 70 * i))
            graphics.drawString("Ç", 584, round(50 + 70 * i))
            graphics.setFont(getFont(472))
            if Minehead("Glimbo_CanAfford", round(i + this._GenINFO[125]), 0) == 0:
                graphics.setFont(getFont(473))
            this._DN1 = ceil(Minehead("Glimbo_Cost", round(i + this._GenINFO[125]), 0))
            this._DT2 = if this._DN1 < 10000000
                then str(CommaNotation(this._DN1))
                else str(NotateNumber(this._DN1, "Big"))
            temp = this._DT2
            s = save.ItemDefinitionsGET
            this._DT1 = temp + "|" + s[str(CustomLists.Research[27 = Glimbo_CanAfford][round(i
              + this._GenINFO[125])])].displayName
            graphics.drawString(
                str(this._DT1.split("|")[0]),
                round(302 - graphics.font.getTextWidth(str(this._DT1.split("|")[0]))
                  / Engine.SCALE / 2), round(72
                  + 70 * this._DRI)
            )
            graphics.drawString(
                str(this._DT1.split("|")[1]),
                round(302 - graphics.font.getTextWidth(str(this._DT1.split("|")[1]))
                  / Engine.SCALE / 2), round(17
                  + 70 * this._DRI + 72)
            )
            graphics.setFont(getFont(472))
            this._DT2 = StringTools.replace(str(CustomLists.UpgradeVault[Research_entry][0]), "_製", "")
            if graphics.font.getTextWidth(this._DT2) / Engine.SCALE > 149:
                while graphics.font.getTextWidth(this._DT2) / Engine.SCALE > 140:
                    this._DT2 = this._DT2.substring(0, round(len(this._DT2) - 1))
                this._DT2 += "..."
            if CustomLists.Research[29][round(i + this._GenINFO[125])] == 1:
                this._DT1 = "Max_LV_of_" + round(
                    CustomLists.UpgradeVault[Research_entry][4]
                    + max(0, min(10, 10 * save.BundlesReceived.bon_u))
                    + (1 + (ResearchStuff("Grid_Bonus", 169, 1)
                      + Summoning("EventShopOwned", 40, 0)))
                      * (Research_entry2 + 1)
                ) + "_for_|" + this._DT2
            else:
                this._DT1 = "Max_LV_of_" + round(
                    CustomLists.UpgradeVault[Research_entry][4]
                    + max(0, min(10, 10 * save.BundlesReceived.bon_u))
                      + Research_entry2 + 1
                ) + "_for_|" + this._DT2
            graphics.drawString(
                str(this._DT1.split("|")[0]),
                round(653 - graphics.font.getTextWidth(str(this._DT1.split("|")[0]))
                  / Engine.SCALE / 2), round(72
                  + 70 * this._DRI)
            )
            graphics.drawString(
                str(this._DT1.split("|")[1]),
                round(653 - graphics.font.getTextWidth(str(this._DT1.split("|")[1]))
                  / Engine.SCALE / 2), round(17
                  + 70 * this._DRI + 72)
            )
            graphics.setFont(getFont(746))
            if Minehead("Glimbo_CanAfford", round(i + this._GenINFO[125]), 0) != 1
                or isMouseDown()
                and IsXYmouseWithinBounds(430, 526, 65 + 70 * i, 110 + 70 * i) == 1:
                this._DT1 = "Œ"
            else:
                this._DT1 = "Æ"
            graphics.drawString(this._DT1, 432, round(70 + 70 * i))
            graphics.setFont(getFont(223))
            graphics.alpha = (60 + 12 * Trigg("sin", -0.03 * i, 1.3)) / 100
            this._DT1 = "You've_traded_" + Research_entry2 + "_times"
            graphics.drawString(
                this._DT1,
                round(478 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), round(52
                  + 70 * i)
            )
            graphics.alpha = 1
            temp = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED
            this._DN1 = temp[str(CustomLists.Research[27 = Glimbo_CanAfford][round(i
              + this._GenINFO[125])])]
            if this._DN1 > 9999999.9:
                graphics.setFont(getFont(151))
                this._DT1 = floor(this._DN1 / 1000000) + "M"
                getFont(151).set_letterSpacing(-1)
            else:
                graphics.setFont(getFont(33))
                this._DT1 = str(round(this._DN1))
                getFont(33).set_letterSpacing(-1)
            graphics.drawString(
                this._DT1,
                round(222 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE), round(100
                  + 70 * i)
            )
            getFont(151).set_letterSpacing(0)
            getFont(33).set_letterSpacing(0)
        graphics.setFont(getFont(746))
        graphics.drawString("Ë", 807, round(this._GenINFO[124]))
        if this._GenINFO[127] == 1:
            graphics.setFont(getFont(739))
            graphics.drawString("[", 148, 9)
            graphics.drawString(",", 3, 9)
            this._DN1 = round(3 + max(0, min(1, ceil(Minehead("GlimboDRmulti", 0, 0) - 1.001))))
            for index4 in range(floor(this._DN1)):
                graphics.drawString(".", 3, round(23 + 50 * index4))
                if index4 == round(this._DN1 - 1):
                    graphics.drawString("\\", 3, round(73 + 50 * index4))
            graphics.drawString("%", 21, 20)
            graphics.setFont(getFont(222))
            graphics.drawString(
                "|",
                round(68 - graphics.font.getTextWidth("|") / Engine.SCALE / 2), 143
            )
            this._DT1 = "`" + CommaNotation(Minehead("GlimboTotalTrades", 0, 0)) + "~"
            graphics.drawString(
                this._DT1,
                round(68 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 157
            )
            if Minehead("GlimboDRmulti", 0, 0) > 1:
                graphics.setFont(getFont(221))
                graphics.drawString(
                    "\\",
                    round(68 - graphics.font.getTextWidth("\\") / Engine.SCALE / 2), 188
                )
                this._DT1 = "," + StringTools.replace(str(NotateNumber(Minehead("GlimboDRmulti", 0, 0), "MultiplierInfo")), "#", "x")
                  + "]"
                graphics.drawString(
                    this._DT1,
                    round(68 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 202
                )
    if save.MenuType2 == 101:
        this._DL1 = this._GenINFO[141]
        for index5 in range(48):
            if len(this._DL1) > index5:
                graphics.setFont(getFont(109))
                temp = if index5 == 0 then "1_hour_ago:temp" else if index5 < 10 then round(index5
                  + 1) + "hrs_ago:" else round(index5
                  + 1) + "hr_ago:"
                this._DT1 = if index5 == 0 then "1_hour_ago:temp" else if index5 < 10 then round(index5
                  + 1) + "hrs_ago:" else round(index5
                  + 1) + "hr_ago:"
                s = save.MonsterDefinitionsGET
                this._DT1 = temp + (str(str(this._DL1[index5]).split(",")[0]) + "temp-temp")
                  + s[str(CustomLists.CompanionDB[floor(str(this._DL1[index5]).split(",")[1])][0])].Name
                this._DT1 = StringTools.replace(this._DT1, "Santas_Little_Helper", "Santas_Helper")
                graphics.drawString(this._DT1, round(158
                  + 303 * floor(index5 / 24)), round(77
                  + 16 * (index5 - 24 * floor(index5 / 24))))
                graphics.setFont(getFont(222))
                this._DT2 = "T"
                if index5 == this._GenINFO[138]:
                    this._DT2 = "U"
                graphics.drawString(
                    this._DT2,
                    round(getFont(109).getTextWidth(this._DT1)
                      / Engine.SCALE + 303 * floor(index5 / 24)
                      + 161), round(74 + 16 * (index5 - 24 * floor(index5 / 24)))
                )
        if this._GenINFO[138] >= 0:
            graphics.setFont(getFont(259))
            getFont(259).set_letterSpacing(-1)
            s = save.MonsterDefinitionsGET
            this._DT1 = str(s[str(CustomLists.CompanionDB[floor(str(this._GenINFO[141][floor(this._GenINFO[138])]).split(",")[1])][0])].Name).toUpperCase()
            this._DT1 = StringTools.replace(this._DT1, "Santas_Little_Helper", "Santas_Helper")
            graphics.drawString(
                this._DT1,
                round(859 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 147
            )
            getFont(259).set_letterSpacing(0)
            graphics.setFont(getFont(753))
            this._DT1 = "*temp" + CommaNotation(CustomLists.CompanionDB[floor(str(this._GenINFO[141][floor(this._GenINFO[138])]).split(",")[1])][7])
            graphics.drawString(
                this._DT1,
                round(859 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 171
            )
            s = CustomMaps.PetIDtoBundle
            if str(str(this._GenINFO[141][floor(this._GenINFO[138])]).split(",")[1]) in CustomMaps.PetIDtoBundle:
                s = save.BundlesReceived
                temp = CustomMaps.PetIDtoBundle
                if s[str(temp[str(str(this._GenINFO[141][floor(this._GenINFO[138])]).split(",")[1])])] != 1:
                    graphics.setFont(getFont(222))
                    graphics.drawString("V", 768, 189)
```

**Uses:** `CommaNotation`, `IsXYmouseWithinBounds`, `Minehead`, `NotateNumber`, `ResearchStuff`, `Summoning`, `Trigg`, `drawString`, `getTextWidth`, `get_x`, `get_y`, `linesofText`, `push`, `setFont`, `set_letterSpacing`, `split`, `substring`, `toUpperCase`  
**Reads:** `BundlesReceived`, `CustomLists`, `CustomMaps`, `ItemDefinitionsGET`, `MenuType2`, `MonsterDefinitionsGET`, `OptionsListAccount`, `PixelHelperActor`, `Research`  

### _event_11

**Tables:** `Research[27][*]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 104:
        if IsXYmouseWithinBounds(935, 960, 0, 23) == 1:
            runLater(20, this.actor):
                save.MenuType2 = 0
        for index in range(3):
            if IsXYmouseWithinBounds(115 + 285 * index, 230 + 285 * index, 393, 465) == 1
                and this._GenINFO[168] == -1:
                if FirebaseStorage.getServerVarLoad("PCpurchases") == 1:
                    FirebaseStorage.startBuy(str(["bon_w", "bon_x", "bon_y"][index]))
                this._GenINFO[168] = index
                this._GenINFO[169] = 1
                this._GenINFO[170] = round(FirebaseStorage.getMyStars())
                this._GenINFO[172] = round(max(0, len(FirebaseStorage.getCompanionInfoMe())))
    if save.MenuType2 == 103:
        this._DN1 = this._UIinventory17[74].get_x()
            / Engine.SCALE - getScreenX()
        this._DN2 = this._UIinventory17[74].get_y()
            / Engine.SCALE - getScreenY()
        if not (IsXYmouseWithinBounds(this._DN1 + 356, this._DN1 + 388, this._DN2, this._DN2 + 30) != 1
            and IsXYmouseWithinBounds(this._DN1, this._DN1 + 388, this._DN2, this._DN2 + 155) != 0):
            runLater(20, this.actor):
                save.MenuType2 = 0
        if IsXYmouseWithinBounds(this._DN1, this._DN1 + 70, this._DN2 + 97, this._DN2 + 152) == 1:
            if this._GenINFO[162] == 1:
                this._GenINFO[162] = 0
            else:
                this._GenINFO[162] = 1
                this._DN3 = Minehead("Button_Bonuses", 0, -1)
        if IsXYmouseWithinBounds(this._DN1 + 304, this._DN1 + 380, this._DN2 + 110, this._DN2 + 147) == 1
            and round(save.OptionsListAccount[595]) >= 1:
            save.OptionsListAccount[595] = round(save.OptionsListAccount[595] + -1)
            startShakingScreen(0.005, 0.3)
            runLater(300, this.actor):
                startShakingScreen(0.001, 0.5)
            save.OptionsListAccount[594] = round(save.OptionsListAccount[594] + 1)
            e = 0
            t = getActorsOfType(getActorType(672))
            while e < len(t):
                i = t[e]
                e += 1
                if not (null == i or i.dead or i.recycled):
                    if "ButtonG" == i.getAnimation():
                        i.setCurrentFrame(1)
            this._DN3 = Minehead("Button_Bonuses", 0, -1)
        if IsXYmouseWithinBounds(this._DN1 + 143, this._DN1 + 246, this._DN2 + 110, this._DN2 + 147) == 1
            and Minehead("Button_uHave", Minehead("Button_Task", 0, 0), 0) >= Minehead("Button_REQ", Minehead("Button_Task", 0, 0), 0):
            startShakingScreen(0.005, 0.3)
            runLater(300, this.actor):
                startShakingScreen(0.001, 0.5)
            save.OptionsListAccount[594] = round(save.OptionsListAccount[594] + 1)
            e = 0
            t = getActorsOfType(getActorType(672))
            while e < len(t):
                i = t[e]
                e += 1
                if not (null == i or i.dead or i.recycled):
                    if "ButtonG" == i.getAnimation():
                        i.setCurrentFrame(1)
            this._DN3 = Minehead("Button_Bonuses", 0, -1)
    if save.MenuType2 == 99:
        if not (IsXYmouseWithinBounds(781, 817, 5, 42) != 1
            and IsXYmouseWithinBounds(135, 842, 0, 540) != 0
            or this._GenINFO[123] != 0):
            save.MenuType2 = 0
        if IsXYmouseWithinBounds(142, 184, 7, 45) == 1:
            this._GenINFO[127] = if this._GenINFO[127] == 1 then 0 else 1
        for index2 in range(6):
            if Minehead("Glimbo_CanAfford", round(index2 + this._GenINFO[125]), 0) == 1
                and IsXYmouseWithinBounds(430, 526, 65 + 70 * index2, 110 + 70 * index2) == 1:
                removeitems(
                    str(CustomLists.Research[27 = Glimbo_CanAfford][round(index2
                      + this._GenINFO[125])]),
                    Minehead("Glimbo_Cost", round(index2
                      + this._GenINFO[125]), 0), "InventoryStorage"
                )
                save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
                save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
                save.Research[12][round(index2
                  + this._GenINFO[125])] = round(save.Research[12][round(index2
                  + this._GenINFO[125])] + 1)
                AdjustImgInst("width", this._UIinventory17[57][index2], 40)
                AdjustImgInst("height", this._UIinventory17[57][index2], 40)
                GrowImgInstREAL(this._UIinventory17[57][index2], 100, 100, 1.5, "Bounce Out")
                this._DN1 = Minehead("GlimboTotalTrades", -1, 0)
        this._GenINFO[123] = 0
    if save.MenuType2 == 101:
        if IsXYmouseWithinBounds(740, 775, 5, 40) == 1:
            save.MenuType2 = 0
        for index3 in range(48):
            if len(this._GenINFO[141]) > index3
                and IsXYmouseWithinBounds(round(158 + 303 * floor(index3 / 24)), round(158 + 303 * floor(index3 / 24)) + 323, round(74 + 16 * (index3 - 24 * floor(index3 / 24))), round(74 + 16 * (index3 - 24 * floor(index3 / 24))) + 16) == 1:
                this._GenINFO[138] = index3
        if IsXYmouseWithinBounds(875, 953, 192, 237) == 1 and this._GenINFO[138] >= 0:
            e = CustomMaps.PetIDtoBundle
            if str(str(this._GenINFO[141][floor(this._GenINFO[138])]).split(",")[1]) in CustomMaps.PetIDtoBundle:
                e = save.BundlesReceived
                i = CustomMaps.PetIDtoBundle
                if e[str(i[str(str(this._GenINFO[141][floor(this._GenINFO[138])]).split(",")[1])])] != 1:
                    i = save.MTXpreSelect
                    e = CustomMaps.PetIDtoBundle
                    i[3] = e[str(str(this._GenINFO[141][floor(this._GenINFO[138])]).split(",")[1])]
                    GemShop(3, -1, -1)
```

**Uses:** `AdjustImgInst`, `GemShop`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `Minehead`, `getAnimation`, `get_x`, `get_y`, `removeitems`, `setCurrentFrame`, `shout`, `split`  
**Reads:** `BundlesReceived`, `CustomLists`, `CustomMaps`, `MTXpreSelect`, `MenuType2`, `OptionsListAccount`, `PixelHelperActor`, `Research`  

### _event_12

**Inputs:** `graphics`, `t`, `i`

**Tables:** `Research[30][*]`, `Research[32][*]`, `Research[33][*]`, `Research[34][*]`, `Research[36][*]`, `SushiUPG[*][0]`, `SushiUPG[*][1]`, `SushiUPG[*][5]`

```python
entry_entry = floor(CustomLists.Research[32 = SushiUpgradeOrder][round(this._DRI
  + this._GenINFO[145])])
SushiUPG_entry = CustomLists.SushiUPG[entry_entry][1]
if this.wrapper.enabled and save.MenuType2 == 102:
    graphics.setFont(getFont(336))
    graphics.drawString("歳", 755, 52)
    this._DN1 = save.Sushi[4][3]
    this._DT1 = if this._DN1 < 100000000
        then str(CommaNotation(this._DN1))
        else str(NotateNumber(this._DN1, "Big"))
    graphics.drawString(
        this._DT1,
        round(946 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE), 59
    )
    if SushiStuff("MoneyHRdispUnlocked", 0, 0) == 1:
        this._DN1 = SushiStuff("CurrencyperHR", 0, 0)
        this._DT1 = if this._DN1 < 100000000
            then str(CommaNotation(this._DN1))
            else str(NotateNumber(this._DN1, "Big"))
        graphics.setFont(getFont(472))
        graphics.drawString("毎", 527, 2)
        graphics.drawString(
            (this._DT1 += "/hr"),
            round(650 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 33)
              / 2), 10
        )
        graphics.drawString(
            "滞",
            round(617 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 33)
              / 2), 5
        )
    if SushiStuff("ViewTiersUnlocked", 0, 0) == 1:
        graphics.setFont(getFont(746))
        if save.OptionsListAccount[522] == 0:
            this._DT1 = "末"
        else:
            this._DT1 = "未"
        graphics.drawString(this._DT1, 167, 3)
    for i in range(3):
        if SushiStuff("isButtonUnlocked", round(i + 1), 0) == 1:
            if i == 0:
                graphics.setFont(getFont(651))
            elif i == 1:
                graphics.setFont(getFont(650))
            else:
                graphics.setFont(getFont(752))
            this._DT1 = str(round(save.Sushi[4][round(i + 5)]))
            graphics.drawString(
                this._DT1,
                round(857 + 48 * i - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE), 130
            )
    if save.Sushi[4][0] > SushiStuff("FuelCap", 0, 0):
        if SushiStuff("UpgradeQTY", 28, 0) >= 1:
            save.Sushi[4][1] += (save.Sushi[4][0] - SushiStuff("FuelCap", 0, 0))
        save.Sushi[4][0] = SushiStuff("FuelCap", 0, 0)
    graphics.setFont(getFont(472))
    this._DN1 = SushiStuff(
        "FuelCost",
        save.Sushi[4][4], 0
    )
    this._DT1 = if this._DN1 < 1000
        then "Cost:@" + NotateNumber(ceil(100 * this._DN1)
          / 100, "Small") else if this._DN1 < 1000000
        then "Cost:@" + CommaNotation(this._DN1)
        else "Cost:@" + NotateNumber(this._DN1, "Big")
    graphics.drawString(
        this._DT1,
        round(854 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 16)
          / 2), 159
    )
    graphics.drawString(
        "借",
        round(
            857
            + graphics.font.getTextWidth(this._DT1) / Engine.SCALE
            - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 16) / 2
        ), 157
    )
    graphics.setFont(getFont(223))
    this._DN1 = save.Sushi[4][0]
    this._DT1 = if this._DN1 < 1000
        then "Fuel:@" + NotateNumber(floor(100 * this._DN1)
          / 100, "Small") else if this._DN1 < 1000000
        then "Fuel:@" + CommaNotation(this._DN1)
        else "Fuel:@" + NotateNumber(this._DN1, "Big")
    graphics.drawString(
        this._DT1,
        round(854 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 15)
          / 2), 178
    )
    graphics.drawString(
        "借",
        round(
            857
            + graphics.font.getTextWidth(this._DT1) / Engine.SCALE
            - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 15) / 2
        ), 176
    )
    graphics.setFont(getFont(746))
    if this._GenINFO[154] == 1:
        this._DT1 = "歳"
    elif save.Sushi[4][0] >= SushiStuff("FuelCost", save.Sushi[4][4], 0)
        and (not isMouseDown() or IsXYmouseWithinBounds(909, 956, 152, 195) != 1):
        this._DT1 = "力"
    else:
        this._DT1 = "創"
    graphics.drawString(this._DT1, 913, 154)
    if save.OptionsListAccount[522] == 1:
        graphics.setFont(fontorealz("SushiTiers", round(save.Sushi[4][4] + 1)))
        this._DT1 = str(round(save.Sushi[4][4] + 1))
        graphics.drawString(
            this._DT1,
            round(798 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE), 178
        )
    if save.Sushi[2][41] == 0
        and save.Sushi[4][3] >= 6
        and SushiStuff("UniqueSushi", 0, 0) >= 2:
        if this._GenINFO[142] == 0:
            graphics.setFont(getFont(472))
            this._DT1 = "Your_sushi_makes_BUCKS_over_time._I_also_gave_you_some_extra,_go_spend_it!"
            graphics.drawString(
                this._DT1,
                round(378 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 80
            )
            graphics.drawString("滞", 232, 56)
            graphics.setFont(getFont(6))
            this._DT1 = "逊"
            graphics.drawString(
                this._DT1,
                round(788 + 30 * abs(Trigg("sin", 0, 2))),
                round(60 + -30 * abs(Trigg("sin", 0, 2)))
            )
    elif SushiStuff("UniqueSushi", 0, 0) < 3
        and save.Sushi[2][8] == 1
        and this._GenINFO[142] == 1:
        graphics.setFont(getFont(6))
        this._DT1 = "逊"
        graphics.drawString(
            this._DT1,
            round(718 + 30 * abs(Trigg("sin", 0, 2))),
            round(60 + -30 * abs(Trigg("sin", 0, 2)))
        )
    elif SushiStuff("UniqueSushi", 0, 0) < 3
        and save.Sushi[4][0] >= 10
        and this._GenINFO[142] == 0:
        graphics.setFont(getFont(472))
        this._DT1 = "You've_got_fuel_to_cook_with,_go_make_some_sushi!_Hit_that_button!"
        graphics.drawString(
            this._DT1,
            round(378 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 80
        )
        graphics.setFont(getFont(6))
        this._DT1 = "逊"
        graphics.drawString(
            this._DT1,
            round(863 + 30 * abs(Trigg("sin", 0, 2))),
            round(201 + -30 * abs(Trigg("sin", 0, 2)))
        )
    elif SushiStuff("UniqueSushi", 0, 0) < 2
        and save.Sushi[4][0] < 21
        and this._GenINFO[142] == 0:
        graphics.setFont(getFont(472))
        this._DT1 = "Fish_Eggs?_That's_it??_We_need_better!_Hmm..._try_dragging_the_fish_eggs_together...?"
        graphics.drawString(
            this._DT1,
            round(378 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 80
        )
        graphics.setFont(getFont(6))
        this._DT1 = "逊"
        graphics.alpha = 100 * Trigg("cos", 0, 2) / 100
        if Trigg("sin", 0, 2) < 0:
            graphics.alpha = 0
        graphics.drawString(
            this._DT1,
            round(249 + 47 * abs(Trigg("sin", 0, 2))), 190
        )
        graphics.alpha = 1
    elif SushiStuff("UniqueSushi", 0, 0) < 3 and this._GenINFO[142] == 0:
        graphics.setFont(getFont(472))
        this._DT1 = "Remember_your_ABCs...__Always__Be__Combining!_Go_on_then,_combine!"
        graphics.drawString(
            this._DT1,
            round(378 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 80
        )
    if SushiStuff("ComboSysUnlocked", 0, 0) == 1:
        graphics.setFont(getFont(784))
        graphics.drawString("触", 756, 208)
        graphics.setFont(getFont(336))
        graphics.drawString(
            CommaNotation(this._GenINFO[210]) + "覚", 763, 218
        )
        graphics.setFont(getFont(109))
        this._DT1 = str(CommaNotation(save.Sushi[4][8]))
        graphics.drawString(
            this._DT1,
            round(945 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE), 216
        )
        graphics.setFont(getFont(784))
        graphics.drawString(
            "解",
            round(
                923
                - getFont(109).getTextWidth(this._DT1) / Engine.SCALE
            ), 212
        )
        graphics.setFont(getFont(109))
        this._DT1 = StringTools.replace(
            NotateNumber(
                SushiStuff("ComboMulti", 0, 0), "MultiplierInfo"
            ) + "x", "#", ""
        )
        graphics.drawString(
            this._DT1,
            round(947 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE), 233
        )
        graphics.setFont(getFont(784))
        graphics.drawString(
            "疑",
            round(
                925
                - getFont(109).getTextWidth(this._DT1) / Engine.SCALE
            ), 229
        )
        if this._GenINFO[211] > 0:
            if this._GenINFO[210] > 25000:
                t = 200
                i = 91
                n = 255
            elif this._GenINFO[210] > 10000:
                t = 255
                i = 51
                n = 255
            elif this._GenINFO[210] > 5000:
                t = 252
                i = 112
                n = 171
            elif this._GenINFO[210] > 1000:
                t = 255
                i = 148
                n = 137
            elif this._GenINFO[210] > 100:
                t = 255
                i = 174
                n = 50
            else:
                t = 255
                i = 215
                n = 110
            if null == n:
                n = 0
            if null == i:
                i = 0
            if null == t:
                t = 0
            graphics.strokeColor = t << 16 | i << 8 | n
            graphics.strokeSize = 4
            graphics.drawLine(769, 250, 769
              + 169 * max(0, this._GenINFO[211] / 180), 250)
    if this._GenINFO[142] == 0 and save.OptionsListAccount[522] == 1:
        for index in range(120):
            if save.Sushi[0][index] >= 0:
                graphics.setFont(fontorealz("SushiTiers", round(save.Sushi[0][index]
                  + 1)))
                this._DT1 = str(round(save.Sushi[0][index] + 1))
                if len(this._UIinventory17On[66]) != 0
                    and this._UIinventory17On[66][index] == 1
                    and this._UIinventory17[66][index].get_alpha() == 0.25:
                    graphics.alpha = 0.25
                graphics.drawString(
                    this._DT1,
                    round(70 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE + 47 * (index - 15 * floor(index / 15))), round(59
                      + 47 * floor(index / 15))
                )
                graphics.alpha = 1
        if this._GenINFO[151] >= 0
            and this._UIinventory17On[68][0] == 1
            and this._GenINFO[150] == 0:
            graphics.setFont(fontorealz("SushiTiers", round(save.Sushi[0][floor(this._GenINFO[151])]
              + 1)))
            this._DT1 = str(round(save.Sushi[0][floor(this._GenINFO[151])] + 1))
            graphics.drawString(
                this._DT1,
                round(
                    42
                    - graphics.font.getTextWidth(this._DT1) / Engine.SCALE
                    + (getMouseX() - 21)
                ),
                round(getMouseY() - 26 + 30)
            )
    if this._GenINFO[142] == 1:
        graphics.setFont(getFont(746))
        graphics.drawString("耐", 718, 34)
        graphics.drawString("職", 718, 38)
        graphics.drawString("職", 718, 98)
        graphics.drawString("職", 718, 158)
        graphics.drawString("職", 718, 218)
        graphics.drawString("職", 718, 278)
        graphics.drawString("職", 718, 338)
        graphics.drawString("者", 718, 398)
        graphics.drawString("箱", 720, round(this._GenINFO[144]))
        for index2 in range(6):
            Research_entry2 = CustomLists.Research[32 = SushiUpgradeOrder][round(this._GenINFO[145]
              + index2)]
            entry_entry = floor(Research_entry2)
            this._DRI = index2
            if save.Lv0[20] < SushiStuff("UpgLvREQ", round(this._GenINFO[145] + index2), 0):
                graphics.setFont(getFont(746))
                graphics.drawString("肥", 252, round(38 + 61 * index2))
                graphics.setFont(getFont(651))
                getFont(651).set_letterSpacing(-1)
                this._DT1 = "RESEARCH_LV_"
                  + SushiStuff("UpgLvREQ", round(this._GenINFO[145] + index2), 0)
                graphics.drawString(
                    this._DT1,
                    round(375 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(51
                      + 61 * index2)
                )
                this._DT1 = "REQUIRED"
                graphics.drawString(
                    this._DT1,
                    round(375 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(65
                      + 61 * index2)
                )
                getFont(651).set_letterSpacing(0)
            elif round(this._GenINFO[145] + index2) >= 1
                and save.Sushi[2][floor(CustomLists.Research[32 = SushiUpgradeOrder][round(max(0, this._GenINFO[145] + index2 - 1))])] == 0:
                graphics.setFont(getFont(472))
                this._DT1 = "绚_LOCKED_绚"
                graphics.drawString(
                    this._DT1,
                    round(370 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(50
                      + 61 * index2)
                )
                graphics.setFont(getFont(109))
                this._DT1 = "Buy_the_previous_upgrade_first"
                graphics.drawString(
                    this._DT1,
                    round(370 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(70
                      + 61 * index2)
                )
            else:
                this._DT1 = str(CustomLists.SushiUPG[entry_entry][5])
                this._DT1 = StringTools.replace(
                    this._DT1, "{",
                    str(CommaNotation(SushiStuff("UpgradeQTY", Research_entry2, 0)))
                )
                this._DT1 = StringTools.replace(
                    this._DT1, "}",
                    StringTools.replace(
                        str(NotateNumber(1 + SushiStuff("UpgradeQTY", Research_entry2, 0)
                          / 100, "MultiplierInfo")), "#", ""
                    )
                )
                if Research_entry2 in "2 3 4 5 9 10 11 12".split(" "):
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(100
                      * (1 + save.Sushi[2][entry_entry] / 100))
                      / 100))
                if Research_entry2 == 1:
                    if SushiStuff("FuelCap", 0, 0) < 10000000:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            str(CommaNotation(SushiStuff("FuelCap", 0, 0)))
                        )
                    else:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            str(NotateNumber(SushiStuff("FuelCap", 0, 0), "Big"))
                        )
                if Research_entry2 == 6:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(SushiStuff("MaxCookTier", 0, 0)
                      + 1)))
                if Research_entry2 == 8:
                    if SushiStuff("FuelGen", 0, 0) < 10000000:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$", CommaNotation(SushiStuff("FuelGen", 0, 0))
                              + "_Fuel/hr._Max_Cap_is_"
                            + CommaNotation(SushiStuff("FuelCap", 0, 0))
                        )
                    else:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$", NotateNumber(
                                SushiStuff("FuelGen", 0, 0), "Big"
                            ) + "_Fuel/hr._Max_Cap_is_"
                            + NotateNumber(
                                SushiStuff("FuelCap", 0, 0), "Big"
                            )
                        )
                if Research_entry2 == 14:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(100
                      * (1 + SushiStuff("SlotEffect", 1, 0) / 100))
                      / 100))
                if Research_entry2 == 15:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(SushiStuff("SlotEffect", 2, 0)
                      * 100) / 100))
                if Research_entry2 == 16:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(SushiStuff("SlotEffect", 3, 0)
                      * 100) / 100))
                if Research_entry2 == 22:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(10
                      * SushiStuff("SaffronHRS", 3, 0))
                      / 10))
                if Research_entry2 == 36:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(10000
                      * (1 - 1 / (1 + SushiStuff("UpgradeQTY", 36, 0) / 100)))
                      / 100))
                if Research_entry2 == 37:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(10
                      * SushiStuff("KnowledgeXP_base", 0, 0))
                      / 10))
                if Research_entry2 == 26:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(100
                      * (1 + SushiStuff("FireplaceEffect", 3, 0) / 100))
                      / 100))
                if Research_entry2 == 27:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(100
                      * (1 + SushiStuff("FireplaceEffect", 1, 0) / 100))
                      / 100))
                if Research_entry2 == 28:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$", "You_have:"
                        + NotateNumber(
                            save.Sushi[4][1], "Big"
                        ) + "_识___This_boosts_all_Bucks_gained_by_"
                        + round(100 * (1 + SushiStuff("OvertunedMulti", 0, 0) / 100))
                          / 100 + "x"
                    )
                if Research_entry2 == 25:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$", "You_have:"
                        + NotateNumber(
                            save.Sushi[4][2], "Big"
                        ) + "_蒲___This_boosts_all_Fireplace_bonuses_by_"
                        + round(100 * (1 + SushiStuff("FireplaceSparkMulti", 0, 0)
                          / 100)) / 100 + "x"
                    )
                if Research_entry2 == 29:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(SushiStuff("UniqueSushi", 0, 0)
                      - 6)))
                this._DL1 = []
                this._DL1.push(407)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL2 = linesofText(this._DT1, this._DL1)
                graphics.setFont(this._Fonto)
                for index3 in range(len(this._DL2)):
                    graphics.drawString(str(this._DL2[index3]), 84, round(73
                      + 61 * this._DRI + 2 * floor(len(this._DL2) / 3)
                      + (14 * index3 + -4 * floor((11 - len(this._DL2)) / 10))
                      - 11 * (len(this._DL2) - 1)))
                graphics.setFont(getFont(472))
                this._DT1 = str(CustomLists.SushiUPG[entry_entry][0])
                graphics.drawString(this._DT1, 84, round(61
                  * index2 + -6 * (len(this._DL2) - 1)
                  + -2 * floor((11 - len(this._DL2)) / 10)
                  + 50))
                graphics.setFont(getFont(746))
                if SushiStuff("CanWeBuyUpg", round(this._DRI + this._GenINFO[145]), 0) == 1:
                    if isMouseDown()
                        and IsXYmouseWithinBounds(606, 711, 38 + 61 * this._DRI, 91 + 61 * this._DRI) == 1:
                        this._DT1 = "肖"
                    else:
                        this._DT1 = "肢"
                else:
                    this._DT1 = "肋"
                graphics.drawString(this._DT1, 611, round(45 + 61 * index2))
                graphics.setFont(getFont(472))
                this._DT1 = "Lv_" + save.Sushi[2][entry_entry]
                if SushiUPG_entry < 999:
                    this._DT1 += "/" + SushiUPG_entry
                    if save.Sushi[2][entry_entry] >= SushiUPG_entry:
                        graphics.setFont(getFont(324))
                        this._DT1 = "MAX_LV"
                graphics.drawString(
                    this._DT1,
                    round(551 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(50
                      + 61 * index2 + 11 * min(1, max(0, this._DT1.indexOf("MAX_LV")
                      + 1)))
                )
                if not (SushiUPG_entry < 999
                    and save.Sushi[2][entry_entry] >= SushiUPG_entry):
                    this._DN1 = save.Sushi[4][3]
                    this._DT1 = if this._DN1 < 1000
                        then str(CommaNotation(this._DN1))
                        else str(NotateNumber(this._DN1, "Big"))
                    this._DN2 = SushiStuff("UpgCost", round(this._DRI
                      + this._GenINFO[145]), 0)
                    this._Fonto = if this._DN1 < this._DN2
                        then getFont(315)
                        else getFont(137)
                    graphics.setFont(this._Fonto)
                    graphics.drawString(
                        (this._DT1 += "/" + NotateNumber(this._DN2, "Big")),
                        round(577 - (graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE + 27) / 2), round(72
                          + 61 * index2)
                    )
                    graphics.setFont(getFont(472))
                    graphics.drawString(
                        "筒",
                        round(549 - (this._Fonto.getTextWidth(this._DT1)
                          / Engine.SCALE + 27) / 2), round(66
                          + 61 * index2)
                    )
    if this._GenINFO[142] == 2:
        _GenINFO_value = max(25, min(398, round(48
          * (this._GenINFO[148] - 15 * floor(this._GenINFO[148] / 15))
          - 125)))
        _GenINFO_value2 = 61 * floor(this._GenINFO[148] / 15)
        graphics.alpha = (70 + 15 * Trigg("sin", 0, 1.3)) / 100
        graphics.setFont(getFont(223))
        this._DT1 = "You've_cooked_up_"
          + SushiStuff("UniqueSushi", 0, 0)
          + "_unique_piece_of_sushi"
        if SushiStuff("UniqueSushi", 0, 0) != 1:
            this._DT1 = StringTools.replace(this._DT1, "piece", "pieces")
        graphics.drawString(
            this._DT1,
            round(375 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 34
        )
        graphics.alpha = 1
        if SushiStuff("KnowledgeLVunlocked", 0, 0) == 1:
            for index4 in range(floor(SushiStuff("UniqueSushi", 0, 0))):
                this._DN3 = 1
                this._DT1 = 44 + 48 * (index4 - 15 * floor(index4 / 15))
                  + ("," + round(90 + 61 * floor(index4 / 15)))
                if this._GenINFO[148] >= 0:
                    this._DN1 = _GenINFO_value
                    this._DN2 = round(101 + _GenINFO_value2)
                    if this._GenINFO[148] >= 45:
                        this._DN2 = round(_GenINFO_value2 - 117)
                    this._DT2 = this._DN1 + ("," + this._DN2)
                      + ";" + (this._DN1 + 336)
                      + "," + this._DN2 + ";"
                      + (this._DN1 + 336) + ","
                      + (this._DN2 + 166) + ";"
                      + this._DN1 + "," + (this._DN2 + 166)
                    if IsPointInPolygon(this._DT1, this._DT2) == 1:
                        this._DN3 = 0
                if this._DN3 == 1:
                    graphics.setFont(fontorealz("SushiLVs", save.Sushi[7][index4]))
                    this._DT1 = "誠" + save.Sushi[7][index4]
                    graphics.drawString(
                        this._DT1,
                        round(44 + 48 * (index4 - 15 * floor(index4 / 15))
                          - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), round(85
                          + 61 * floor(index4 / 15))
                    )
        for i in range(floor(SushiStuff("UniqueSushi", 0, 0))):
            if save.Sushi[5][i] >= 1:
                this._DN3 = 1
                this._DT1 = 58 + 48 * (i - 15 * floor(i / 15))
                  + ("," + round(56 + 61 * floor(i / 15)))
                if this._GenINFO[148] >= 0:
                    this._DN1 = _GenINFO_value
                    this._DN2 = round(101 + _GenINFO_value2)
                    if this._GenINFO[148] >= 45:
                        this._DN2 = round(_GenINFO_value2 - 117)
                    this._DT2 = this._DN1 + ("," + this._DN2)
                      + ";" + (this._DN1 + 336)
                      + "," + this._DN2 + ";"
                      + (this._DN1 + 336) + ","
                      + (this._DN2 + 166) + ";"
                      + this._DN1 + "," + (this._DN2 + 166)
                    if IsPointInPolygon(this._DT1, this._DT2) == 1:
                        this._DN3 = 0
                if this._DN3 == 1:
                    graphics.setFont(getFont(650))
                    this._DT1 = "職"
                    graphics.drawString(this._DT1, round(47
                      + 48 * (i - 15 * floor(i / 15))), round(45
                      + 61 * floor(i / 15)))
        for i in range(len(this._UIinventory17[72])):
            this._UIinventory17[72][i].set_alpha(0)
        if this._GenINFO[148] >= 0:
            this._UIinventory17[72][0].set_alpha(1)
            if SushiStuff("KnowledgeLVunlocked", 0, 0) == 1:
                for index5 in range(len(this._UIinventory17[72])):
                    this._UIinventory17[72][index5].set_alpha(1)
            graphics.setFont(getFont(746))
            this._DN1 = _GenINFO_value
            this._DN2 = round(101 + _GenINFO_value2)
            if this._GenINFO[148] >= 45:
                this._DN2 = round(_GenINFO_value2 - 117)
            setXForImage(this._UIinventory17[72][0], round(this._DN1 + -1))
            setYForImage(this._UIinventory17[72][0], round(this._DN2))
            setXForImage(this._UIinventory17[72][1], round(this._DN1 + -1))
            setYForImage(this._UIinventory17[72][1], round(this._DN2))
            setXForImage(this._UIinventory17[72][2], round(this._DN1 + 141))
            setYForImage(this._UIinventory17[72][2], round(this._DN2 + 121))
            AdjustImgInst(
                "width", this._UIinventory17[72][2], 10100
                * min(
                    1,
                    max(
                        0,
                        save.Sushi[6][floor(this._GenINFO[148])]
                        / SushiStuff(
                            "KnowledgeXP_req",
                            save.Sushi[7][floor(this._GenINFO[148])], 0
                        )
                    )
                )
            )
            graphics.setFont(getFont(336))
            graphics.drawString("脂", round(this._DN1 + 14), round(this._DN2 + 4))
            graphics.setFont(getFont(472))
            this._DT1 = str(CustomLists.Research[30 = SushiNames][floor(this._GenINFO[148])])
            graphics.drawString(
                this._DT1,
                round(this._DN1 + 166 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), round(this._DN2
                  + 12)
            )
            this._DT1 = str(CustomLists.Research[36 = SushiUnlockBonus][floor(this._GenINFO[148])])
            this._DT1 = StringTools.replace(this._DT1, "{", str(round(SushiStuff("RoG_BonusQTY", this._GenINFO[148], 0))))
            this._DT1 = StringTools.replace(
                this._DT1, "}",
                StringTools.replace(
                    str(NotateNumber(1 + SushiStuff("RoG_BonusQTY", this._GenINFO[148], 0)
                      / 100, "MultiplierInfo")), "#", ""
                )
            )
            this._DL1 = []
            this._DL1.push(292)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(223)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            graphics.setFont(this._Fonto)
            for i in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[i]),
                    round(this._DN1 + 166 + -graphics.font.getTextWidth(str(this._DL2[i]))
                      / Engine.SCALE / 2), round(this._DN2
                      + 40 + 15 * i - 0 * (len(this._DL2) - 1))
                )
            graphics.setFont(fontorealz("SushiTiers", round(this._GenINFO[148] + 1)))
            this._DT1 = "诉@" + round(this._GenINFO[148] + 1)
            graphics.drawString(
                this._DT1,
                round(this._DN1 + 324 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE), round(this._DN2
                  + 10)
            )
            if SushiStuff("KnowledgeLVunlocked", 0, 0) == 1:
                graphics.setFont(fontorealz("SushiLVs", save.Sushi[7][floor(this._GenINFO[148])]))
                this._DT1 = "誠" + round(save.Sushi[7][floor(this._GenINFO[148])])
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 + 132 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE), round(this._DN2
                      + 110)
                )
                graphics.setFont(getFont(80))
                if SushiStuff("KnowledgeXP_req", save.Sushi[7][floor(this._GenINFO[148])], 0) >= 100000:
                    this._DT1 = NotateNumber(save.Sushi[6][floor(this._GenINFO[148])], "Big")
                      + ("/" + NotateNumber(SushiStuff("KnowledgeXP_req", save.Sushi[7][floor(this._GenINFO[148])], 0), "Big"))
                else:
                    this._DT1 = CommaNotation(save.Sushi[6][floor(this._GenINFO[148])])
                      + ("/" + CommaNotation(SushiStuff("KnowledgeXP_req", save.Sushi[7][floor(this._GenINFO[148])], 0)))
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 + 192 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(this._DN2
                      + 108)
                )
                graphics.setFont(getFont(352))
                this._DN3 = SushiStuff("KnowledgeBonusSpecific", this._GenINFO[148], 0)
                this._DT1 = str(CustomLists.Research[34][floor(CustomLists.Research[33][floor(this._GenINFO[148])])])
                this._DT1 = StringTools.replace(this._DT1, "{", str(CommaNotation(this._DN3)))
                this._DT1 = StringTools.replace(this._DT1, "}", StringTools.replace(str(NotateNumber(1 + this._DN3 / 100, "MultiplierInfo")), "#", ""))
                this._DT1 = StringTools.replace(this._DT1, "^", str(NotateNumber(this._DN3, "Small")))
                this._DT1 = StringTools.replace(this._DT1, "+", "{")
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 + 169 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(this._DN2
                      + 136)
                )
```

**Uses:** `AdjustImgInst`, `CommaNotation`, `IsPointInPolygon`, `IsXYmouseWithinBounds`, `NotateNumber`, `SushiStuff`, `Trigg`, `drawLine`, `drawString`, `fontorealz`, `getTextWidth`, `get_alpha`, `indexOf`, `linesofText`, `push`, `setFont`, `set_alpha`, `set_letterSpacing`, `split`  
**Reads:** `CustomLists`, `Lv0`, `MenuType2`, `OptionsListAccount`, `Sushi`  

### _event_13

**Inputs:** `graphics`, `t`, `i`

**Tables:** `ArmoryUpg[*]`, `ArmoryUpg[*][0]`, `ArmoryUpg[*][3]`, `ArmoryUpg[*][4]`, `ArmoryUpg[*][6]`, `ArmoryUpg[*][9]`, `Research[40][*]`, `Research[43][*]`

```python
RoyalG_entry = save.RoyalG[0][floor(this._GenINFO[187])]
entry_entry = CustomLists.Research[43 = ArmoryUpgradeOrder][round(this._GenINFO[200])]
if this.wrapper.enabled:
    if RoyalG("KingdomEnabled", 0, 0) == 1:
        MenuType_value = save.MenuType == 0
            and save.MenuType2 == 0
        if save.RoyalG[3][3] == 0:
            this._DN7 = 0
            for index in range(len(save.AttackLoadout)):
                if 226 in save.AttackLoadout[index]:
                    this._DN7 = 1
            if this._DN7 == 0 and save.MenuType == 2 and save.SkillTabSelected == 16:
                graphics.setFont(getFont(496))
                graphics.drawString(
                    "费", 680, 86 + 6
                    * Trigg("sin", 1, 2)
                )
                graphics.setFont(getFont(33))
                graphics.drawString("USE_THIS_TALENT_TO_OPEN", 737, 120)
                graphics.drawString("THE_ROYAL_ARMORY", 737, 132)
            elif this._DN7 == 1 and save.MenuType == 0 and save.MenuType2 == 0:
                graphics.setFont(getFont(496))
                graphics.drawString(
                    "费", 482, 416 + 6
                    * Trigg("sin", 1, 2)
                )
                graphics.setFont(getFont(33))
                graphics.drawString("GO_OPEN_THAT_ARMORY", 531, 435)
            elif save.MenuType2 == 106 and save.RoyalG[2][30] == 0:
                graphics.setFont(getFont(496))
                graphics.drawString(
                    "o", 820, 102 + 6
                    * Trigg("sin", 1, 2)
                )
        else:
            PixelHelperActor_value = save.PixelHelperActor[3].ActorEvents_201._GenINFO[19] != 0
            if save.RoyalG[3][3] == 1:
                if save.MenuType != 4:
                    if MenuType_value:
                        graphics.setFont(getFont(496))
                        graphics.drawString(
                            "费", 752, 416 + 6
                            * Trigg("sin", 1, 2)
                        )
                elif PixelHelperActor_value:
                    graphics.setFont(getFont(496))
                    graphics.drawString(
                        "o", 17, 260 + 6
                        * Trigg("sin", 1, 2)
                    )
                    graphics.setFont(getFont(33))
                    graphics.drawString("LETS_START_EXPANDING_YOUR", 65, 274)
                    graphics.drawString("KINGDOM_IN_WORLD_1", 65, 288)
                elif save.PixelHelperActor[3].ActorEvents_201._GenINFO[81] != 0:
                    graphics.setFont(getFont(496))
                    graphics.drawString(
                        "o", 470, 36 + 6
                        * Trigg("sin", 1, 2)
                    )
                    graphics.setFont(getFont(33))
                    graphics.drawString("ENABLE_RESOURCE_COLLECTION_MODE", 515, 56)
                elif save.RoyalMaps[1][8] == -1:
                    graphics.alpha = max(min(300 * Trigg("sin", 1, 3), 100), 0) / 100
                    graphics.setFont(getFont(496))
                    graphics.drawString(
                        "o", 602
                        + -29 * abs(Trigg("sin", 1, 1.5)), 197
                        + 49 * abs(Trigg("sin", 1, 1.5))
                    )
                    graphics.alpha = 1
                    graphics.setFont(getFont(784))
                    graphics.drawString("效", 189, 51)
                else:
                    graphics.setFont(getFont(33))
                    graphics.drawString("WHILE_THAT_COLLECTS_SOME_WHEAT,_LETS_GO", 317, 45)
                    graphics.drawString("BUILD_A_NEW_OUTPOST_ON_THE_FROGGY_MAP!", 320, 59)
            elif save.RoyalG[3][3] == 2:
                if save.RoyalG[2][58] < 1:
                    if save.MenuType2 != 106:
                        if MenuType_value:
                            graphics.setFont(getFont(496))
                            graphics.drawString(
                                "费", 482, 416 + 6
                                * Trigg("sin", 1, 2)
                            )
                            graphics.setFont(getFont(33))
                            graphics.drawString("GO_OPEN_THAT_ARMORY_AND_KEEP_BUYING", 531, 435)
                            graphics.drawString("UPGRADES_UNTIL_YOU_GET_'SOLO_MILITIA_STATUS'", 531, 449)
                    elif RoyalG("ArmoryUpgUNLOCKED", 0, 0) < 3:
                        graphics.setFont(getFont(496))
                        graphics.drawString(
                            "o", 815, 157 + 6
                            * Trigg("sin", 1, 2)
                        )
                    else:
                        graphics.setFont(getFont(496))
                        graphics.drawString(
                            "o", 815, 217 + 6
                            * Trigg("sin", 1, 2)
                        )
                elif save.CurrentMap != 2:
                    if save.MenuType != 4:
                        if MenuType_value:
                            graphics.setFont(getFont(496))
                            graphics.drawString(
                                "费", 752, 416 + 6
                                * Trigg("sin", 1, 2)
                            )
                    elif PixelHelperActor_value:
                        graphics.setFont(getFont(496))
                        graphics.drawString(
                            "o", 17, 260 + 6
                            * Trigg("sin", 1, 2)
                        )
                        graphics.setFont(getFont(33))
                        graphics.drawString("WE_NEED_TO_BUILD_NEW", 65, 274)
                        graphics.drawString("OUTPOSTS_IN_WORLD_1", 65, 288)
                    else:
                        graphics.setFont(getFont(496))
                        graphics.drawString(
                            "o", 517, 230 + 6
                            * Trigg("sin", 1, 2)
                        )
                else:
                    graphics.setFont(getFont(496))
                    graphics.drawString(
                        "o", 24, 35 + 6
                        * Trigg("sin", 1, 2)
                    )
                    if RoyalG("OutpostKillsReq", save.CurrentMap, 0) - save.RoyalMaps[floor(save.CurrentMap)][0] > 0:
                        graphics.setFont(getFont(33))
                        graphics.drawString("YOU_MUST_CLEAR_OUT_ENOUGH_MOBS", 74, 56)
                        graphics.drawString("BEFORE_YOU_CAN_BUILD_AN_OUTPOST", 74, 70)
                    else:
                        graphics.setFont(getFont(33))
                        graphics.drawString("THE_AREA_IS_SECURED!", 65, 56)
                        graphics.drawString("BUILD_YOUR_NEW_OUTPOST", 65, 70)
            elif save.RoyalG[3][3] == 3:
                if save.RoyalG[2][31] < 1:
                    if save.MenuType2 != 106:
                        if MenuType_value:
                            graphics.setFont(getFont(496))
                            graphics.drawString(
                                "费", 482, 416 + 6
                                * Trigg("sin", 1, 2)
                            )
                            graphics.setFont(getFont(33))
                            graphics.drawString("NOW_OPEN_YOUR_ARMORY_AND_BUY_UPGRADES", 531, 435)
                            graphics.drawString("IN_ORDER_TO_UNLOCK_'OUTPOST_UPGRADING'", 531, 449)
                    elif RoyalG("ArmoryUpgUNLOCKED", 0, 0) < 4:
                        graphics.setFont(getFont(496))
                        graphics.drawString(
                            "o", 815, 217 + 6
                            * Trigg("sin", 1, 2)
                        )
                    else:
                        graphics.setFont(getFont(496))
                        graphics.drawString(
                            "o", 815, 277 + 6
                            * Trigg("sin", 1, 2)
                        )
                elif save.MenuType != 4:
                    if MenuType_value:
                        graphics.setFont(getFont(496))
                        graphics.drawString(
                            "费", 752, 416 + 6
                            * Trigg("sin", 1, 2)
                        )
                elif PixelHelperActor_value:
                    graphics.setFont(getFont(496))
                    graphics.drawString(
                        "o", 17, 260 + 6
                        * Trigg("sin", 1, 2)
                    )
                    graphics.setFont(getFont(33))
                    graphics.drawString("LETS_GO_UPGRADE_YOUR", 65, 274)
                    graphics.drawString("OUTPOSTS_IN_WORLD_1", 65, 288)
                elif save.RoyalMaps[2][8] == -1:
                    if save.PixelHelperActor[3].ActorEvents_201._GenINFO[81] != 0:
                        graphics.setFont(getFont(496))
                        graphics.drawString(
                            "o", 470, 36 + 6
                            * Trigg("sin", 1, 2)
                        )
                        graphics.setFont(getFont(33))
                        graphics.drawString("BEFORE_YOU_START_UPGRADING,", 515, 56)
                        graphics.drawString("LETS_GET_YOUR_NEW_OUTPOST", 515, 70)
                        graphics.drawString("COLLECTING_RESOURCES_TOO!", 65, 84)
                    else:
                        graphics.alpha = max(min(300 * Trigg("sin", 1, 3), 100), 0)
                          / 100
                        graphics.setFont(getFont(496))
                        graphics.drawString(
                            "o", 518
                            + -30 * abs(Trigg("sin", 1, 1.5)), 218
                            + 51 * abs(Trigg("sin", 1, 1.5))
                        )
                        graphics.alpha = 1
                elif save.PixelHelperActor[3].ActorEvents_201._GenINFO[81] != 1:
                    graphics.setFont(getFont(496))
                    graphics.drawString(
                        "o", 583, 34 + 6
                        * Trigg("sin", 1, 2)
                    )
                elif save.PixelHelperActor[3].ActorEvents_201._GenINFO[19] == 0
                    and save.PixelHelperActor[3].ActorEvents_201._GenINFO[20] < 1:
                    graphics.setFont(getFont(496))
                    graphics.drawString(
                        "o", 602, 209 + 6
                        * Trigg("sin", 1, 2)
                    )
                    graphics.drawString(
                        "o", 517, 230 + 6
                        * Trigg("sin", 1, 2)
                    )
                    graphics.setFont(getFont(33))
                    graphics.drawString("OUTPOSTS_ALL_HAVE_THEIR_OWN_PTS_TO_SPEND!", 318, 48)
    if save.MenuType2 == 106:
        graphics.setFont(getFont(650))
        this._DT1 = "褪@" + round(RoyalG("TotalStatz", 4, 0)) + "@褓"
        graphics.drawString(this._DT1, 186, 13)
        if RoyalG("ResNodes_LVUP", 0, 0) == 1:
            graphics.setFont(getFont(652))
            this._DT1 = "褪@" + round(RoyalG("TotalStatz", 0, 0)) + "@褓"
            graphics.drawString(this._DT1, 186, 30)
        graphics.setFont(getFont(734))
        this._DT1 = "와,옳,옮,올,옛,옙,예,옆"
        graphics.drawString(str(this._DT1.split(",")[floor(this._GenINFO[203])]), 34, 88)
        graphics.setFont(getFont(360))
        this._DT1 = if this._GenINFO[203] == 0 then "{" else "<"
        graphics.drawString(this._DT1, 13, 89)
        if this._GenINFO[203] >= round(RoyalG("MapWorldsUnlocked", 0, 0) - 1):
            this._DT1 = "}"
        else:
            this._DT1 = ">"
        graphics.drawString(this._DT1, 110, 89)
        for s in range(10):
            graphics.setFont(getFont(95))
            this._DN1 = save.RoyalG[1][round(s + 10 * this._GenINFO[203])]
            this._UIinventory17[86][s].set_alpha(1)
            if this._DN1 >= 10000000:
                this._DT1 = str(NotateNumber(this._DN1, "Big"))
            elif this._DN1 > 0:
                this._DT1 = str(CommaNotation(floor(this._DN1)))
            else:
                this._DT1 = "???___"
                this._UIinventory17[86][s].set_alpha(0)
            graphics.drawString(
                this._DT1,
                round(72 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 24)
                  / 2 + 24), round(119 + 27
                  * s)
            )
            setXForImage(
                this._UIinventory17[86][s],
                round(72 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 24)
                  / 2 - 4)
            )
        graphics.setFont(getFont(650))
        graphics.drawString("링", 897, round(max(50, this._GenINFO[195] - -47)))
        if RoyalG("ArmoryUpgUNLOCKED", 0, 0) != this._GenINFO[202]:
            this._GenINFO[197] = -1
        this._GenINFO[202] = RoyalG("ArmoryUpgUNLOCKED", 0, 0)
        for s in range(7):
            Research_entry2 = CustomLists.Research[43 = ArmoryUpgradeOrder][round(s
              + this._GenINFO[196])]
            entry_entry = floor(Research_entry2)
            this._DRI = s
            if s + this._GenINFO[196] < this._GenINFO[202]:
                this._DL2 = CustomLists.ArmoryUpg[entry_entry]
                graphics.setFont(getFont(472))
                this._DT1 = str(this._DL2[0])
                if Research_entry2 == 77:
                    this._DT1 += "______"
                    if save.RoyalG[3][7] == 0:
                        this._DT1 += "밥"
                    else:
                        this._DT1 += "밝"
                    this._DT1 = (this._DT1 += "temp")
                      + ["@TRADING@", "__INTEL__", "_COMMAND_", "MILITARY", "temp@PURITY@temp"][floor(save.RoyalG[3][7])]
                    this._DT1 += "temp"
                    if save.RoyalG[3][7] == 4:
                        this._DT1 += "발"
                    else:
                        this._DT1 += "밤"
                if Research_entry2 == 79:
                    this._DT1 += "______"
                    if save.RoyalG[3][2] == 0:
                        this._DT1 += "밥"
                    else:
                        this._DT1 += "밝"
                    this._DT1 = (this._DT1 += "temp")
                      + ["___CONSTRUCTION___", "____RESEARCH_EXP____", "___STAMINA_REGEN___", "MINEHEAD_CURRENCY"][floor(save.RoyalG[3][2])]
                    this._DT1 += "temp"
                    if save.RoyalG[3][2] == 3:
                        this._DT1 += "발"
                    else:
                        this._DT1 += "밤"
                graphics.drawString(this._DT1, 246, round(56 + 60 * s))
                graphics.setFont(getFont(109))
                this._DT1 = str(this._DL2[9])
                this._DN3 = RoyalG("ArmoryUpgBonus", Research_entry2, 0)
                if this._DN3 < 1000000000:
                    this._DT1 = StringTools.replace(this._DT1, "{", str(CommaNotation(this._DN3)))
                    this._DT1 = if this._DN3 < 1000
                        then StringTools.replace(this._DT1, "}", StringTools.replace(str(NotateNumber(1 + this._DN3 / 100, "MultiplierInfo")), "#", ""))
                        else StringTools.replace(this._DT1, "}", str(CommaNotation(floor(1 + this._DN3 / 100))))
                else:
                    this._DT1 = StringTools.replace(this._DT1, "{", str(NotateNumber(this._DN3, "Big")))
                    this._DT1 = StringTools.replace(this._DT1, "}", str(NotateNumber(1
                      + this._DN3 / 100, "Big")))
                if Research_entry2 == 0:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(RoyalG("ResNodes_LVUPbon", 0, 0)))
                    )
                if Research_entry2 == 1:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(100
                      * (1 + RoyalG("OutpostPurifyBonus", 0, 0) / 100))
                      / 100))
                if Research_entry2 == 17:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(NotateNumber(RoyalG("BarExpRate_Base", 3, 0) / 2, "Small"))
                    )
                if Research_entry2 == 18:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(RoyalG("TotalStatz", 0, 0)
                          * RoyalG("ArmoryUpgBonus", 18, 0)))
                    )
                if Research_entry2 == 19:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(RoyalG("UnitSpecEffect", 0, 0)))
                    )
                if Research_entry2 == 23:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(RoyalG("UnitSpecEffect", 4, 0)))
                    )
                elif Research_entry2 == 21:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(RoyalG("UnitSpecEffect", 2, 0)))
                    )
                elif Research_entry2 >= 20 and Research_entry2 <= 26:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        StringTools.replace(
                            str(NotateNumber(RoyalG("BarExpRate_Base", "0011234".split("")[round(Research_entry2 - 20)], 0), "MultiplierInfo")), "#", ""
                        )
                    )
                if Research_entry2 == 37:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(1 / RoyalG("ParchmentDrop", 0, 0)))
                    )
                if Research_entry2 == 39:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(NotateNumber(100 * RoyalG("ParchmentDouble", 0, 0), "Small"))
                    )
                if Research_entry2 == 40:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(NotateNumber(100 * RoyalG("ParchmentRecycle", 0, 0), "Small"))
                    )
                if Research_entry2 == 41:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(1 / RoyalG("MarbleDrop", 0, 0)))
                    )
                if Research_entry2 == 42:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$", StringTools.replace(
                            str(NotateNumber(1 + RoyalG("SupportEXP", 0, 0)
                              / 100, "MultiplierInfo")), "#", ""
                        ) + "x_EXP_&temp"
                        + StringTools.replace(
                            str(NotateNumber(1 + RoyalG("SupportCollection", 0, 0)
                              / 100, "MultiplierInfo")), "#", ""
                        ) + "x_Collection_Rate!"
                    )
                if Research_entry2 == 44:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        StringTools.replace(
                            str(NotateNumber(RoyalG("SavageCollection", 0, 0), "MultiplierInfo")), "#", ""
                        )
                    )
                if Research_entry2 == 50:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(RoyalG("TotalStatz", 1, 0)
                          * RoyalG("ArmoryUpgBonus", 50, 0)))
                    )
                if Research_entry2 == 51:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(RoyalG("TotalStatz", 2, 0)
                          * RoyalG("ArmoryUpgBonus", 51, 0)))
                    )
                if Research_entry2 == 52:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(floor(max(0, save.Lv0[0] - 1000) / 100)
                          * RoyalG("ArmoryUpgBonus", 52, 0)))
                    )
                if Research_entry2 == 53:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(RoyalG("TotalStatz", 3, 0)
                          * RoyalG("ArmoryUpgBonus", 53, 0)))
                    )
                if Research_entry2 >= 60 and Research_entry2 <= 67:
                    if RoyalG("UnitSpecEffect", 4, 0) > 10000000:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            str(NotateNumber(RoyalG("UnitSpecEffect", 4, 0), "Big"))
                        )
                    else:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            str(CommaNotation(RoyalG("UnitSpecEffect", 4, 0)))
                        )
                if Research_entry2 == 68:
                    if save.RoyalG[2][68] == 36:
                        this._DT1 = StringTools.replace(this._DT1, "$", "None._You've_recruited_them_all!")
                    else:
                        this._DT2 = "0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,1,1,1,1,0,2,2,2,1,2,2,2,2,2,2,2,0,1,2,2"
                        this._DT3 = "1,2,1,2,1,2,3,1,2,3,1,2,3,3,4,3,4,1,2,3,4,1,2,3,4,1,2,3,4,1,2,3,4,4,4,4"
                        this._DT1 = StringTools.replace(
                            this._DT1, "$", ["Commander", "Knight", "Priest"][floor(this._DT2.split(",")[floor(save.RoyalG[2][68])])]
                              + "_for_World_"
                            + this._DT3.split(",")[floor(save.RoyalG[2][68])]
                        )
                if Research_entry2 == 71:
                    if RoyalG("ArmoryUpgBonus", 71, 0) >= 1:
                        this._DT1 = StringTools.replace(this._DT1, "$", "temp@_You_now_get_+1_additional_PTS_every_"
                          + round(11 - RoyalG("ArmoryUpgBonus", 71, 0))
                          + "_Ranks")
                    else:
                        this._DT1 = StringTools.replace(this._DT1, "$", "")
                if Research_entry2 == 79:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(StringTools.replace(str(NotateNumber(RoyalG("OutpostROGbon", save.RoyalG[3][2], 0), "MultiplierInfo")), "#", ""))
                        + ["x_Construction_Build_Rate", "x_Research_EXP_Gain", "x_Spelunking_Stamina_Regen", "x_Minehead_Currency_Gain"][floor(save.RoyalG[3][2])]
                    )
                this._DL1 = []
                this._DL1.push(421)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL2 = linesofText(this._DT1, this._DL1)
                graphics.setFont(this._Fonto)
                for temp in range(len(this._DL2)):
                    graphics.drawString(str(this._DL2[temp]), 245, round(83
                      + 60 * this._DRI + (14 * temp + -7 * (len(this._DL2) - 1))))
                this._DL2 = CustomLists.ArmoryUpg[entry_entry]
                this._DN3 = 0
                graphics.setFont(getFont(472))
                this._DN1 = save.RoyalG[2][entry_entry]
                if this._DL2[4] < 999:
                    if this._DN1 >= this._DL2[4]:
                        graphics.setFont(getFont(324))
                        this._DT1 = "MAX_LV"
                        this._DN3 = 16
                    else:
                        this._DT1 = "Lv@" + this._DN1 + "/" + this._DL2[4]
                else:
                    this._DT1 = "LV@" + this._DN1
                graphics.drawString(
                    this._DT1,
                    round(731 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(58
                      + this._DN3 + 60 * s)
                )
                this._UIinventory17[85][s].set_alpha(0)
                if this._DN3 == 0:
                    this._UIinventory17[85][s].set_alpha(1)
                    this._DN1 = save.RoyalG[1][round(CustomLists.ArmoryUpg[round(s
                      + this._GenINFO[196])][3])]
                    this._DN2 = RoyalG("ArmoryUpgCost", round(s
                      + this._GenINFO[196]), 0)
                    graphics.setFont(getFont(109))
                    if this._DN1 < this._DN2:
                        graphics.setFont(getFont(315))
                    this._DT1 = NotateNumber(this._DN1, "Big")
                      + ("/" + NotateNumber(this._DN2, "Big"))
                    this._DN3 = 729 - (graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE + 24) / 2
                    graphics.drawString(this._DT1, round(this._DN3
                      + 24), round(82 + 60 * s))
                    setXForImage(this._UIinventory17[85][s], round(this._DN3 + -4))
                    graphics.setFont(getFont(650))
                    if this._DN1 < this._DN2
                        or isMouseDown()
                        and IsXYmouseWithinBounds(800, 900, round(56 + 60 * s), round(93 + 60 * s)) == 1:
                        this._DT1 = "纹"
                    else:
                        this._DT1 = "线"
                    graphics.drawString(this._DT1, 782, round(60 + 60 * s))
            else:
                this._DN7 = 0
                if Research_entry2 in "41 78 79 80 81 82 45 76".split(" "):
                    this._DN7 = -9
                    graphics.setFont(getFont(784))
                    graphics.drawString(
                        "<",
                        round(531 - graphics.font.getTextWidth("<")
                          / Engine.SCALE / 2), round(91
                          + this._DN7 + 60 * s)
                    )
                graphics.setFont(getFont(591))
                this._DN1 = CustomLists.ArmoryUpg[round(s + this._GenINFO[196])][6]
                  - RoyalG("ArmoryUpgTotal", 0, 0)
                this._DT1 = "Shelf_#" + round(s + this._GenINFO[196] + 1)
                  + "_of_the_Armory_requires_"
                  + CommaNotation(this._DN1)
                  + "_more_upgrades"
                graphics.drawString(
                    this._DT1,
                    round(531 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(73
                      + this._DN7 + 60 * s)
                )
        if this._GenINFO[200] >= 0:
            graphics.setFont(getFont(784))
            graphics.drawString("\\", 1, 60)
            this._DT1 = ""
            if entry_entry == 9:
                this._DT1 = "This_isn't_the_only_way_to_earn_Outpost_PTS!_Once_you_unlock_the_Trader,_you_can_earn_PTS_for_each_Outpost_by_increasing_their_respective_TRADE_Ranks!"
            elif entry_entry == 0:
                this._DT1 = "A_resource's_Grade_is_shown_by_its_border,_and_its_Collection_Rate_bonus_is_applied_to_all_Outposts_connected_to_it!"
            elif entry_entry == 17:
                this._DT1 = "This_peacetime_militia_EXP_rate_is_based_on_the_EXP_rate_of_the_Knight_unit._More_specifically,_it's_exactly_half!"
            elif entry_entry == 37:
                this._DT1 = "Parchments_do_not_drop_from_AFK_Gains,_only_from_active_kills_while_online._Fighting_on_AUTO_works_of_course!"
            elif entry_entry == 46:
                this._DT1 = "Royal_Guardians_only_get_Talent_Points_from_the_Royal_Armory,_other_Masterclasses,_and_several_other_small_sources._@_Importantly,_Class_LV_does_not_give_any_talent_points."
            elif entry_entry == 53:
                this._DT1 = "Top_of_list_resources_are_literally_the_resources_at_the_top_of_each_World_list,_like_Wheat_for_World_1!"
            elif entry_entry == 73:
                this._DT1 = "Each_rank_adds_a_new_stationary_unit!_These_are_not_adjustable,_and_the_type_of_unit_you_get_is_in_the_order_of_Worker,_Trader,_Guard,_then_Surveyor"
            elif entry_entry == 75:
                RoyalG("OutpostPurifyBonus", 0, 0)
                this._DT1 = "temp@temp*Regal_Intervention_spawns_+10_Regal_Mobs_when_triggered."
            elif entry_entry == 79:
                this._DT1 = "Original_Masterclasses_are_the_Death_Bringer,_Windwalker,_and_Arcane_Cultist!"
            this._DL1 = []
            this._DL1.push(140)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            graphics.setFont(this._Fonto)
            for index2 in range(len(this._DL2)):
                graphics.drawString(str(this._DL2[index2]), 9, round(88 + 16 * index2))
    if save.MenuType2 == 105 and this._GenINFO[187] >= 0:
        graphics.setFont(getFont(734))
        this._DT1 = "毒,毎,殻,殺,段,殖,残,歳"
        graphics.drawString(str(this._DT1.split(",")[floor(this._GenINFO[187])]), 176, 0)
        if RoyalG_entry >= 1:
            graphics.setFont(getFont(223))
            this._DT1 = "Permaboost_this_Royal_Statue_by_using"
            graphics.drawString(
                this._DT1,
                round(427 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 63
            )
            this._DT1 = "Parchments_of_Enchantment"
            graphics.drawString(
                this._DT1,
                round(427 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 78
            )
            graphics.setFont(getFont(734))
            this._DT1 = "臭"
            graphics.drawString(
                this._DT1,
                round(427 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 99
            )
            graphics.setFont(getFont(472))
            this._DT1 = "1_in_" + CommaNotation(
                1
                / RoyalG("StatueUpgOdds", this._GenINFO[187], 0)
            )
            graphics.drawString(
                this._DT1,
                round(427 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 116
            )
            graphics.setFont(getFont(734))
            this._DN7 = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.RGenh
            this._DT1 = "脅"
            if RoyalG("Statue_CanAfford", this._GenINFO[187], 0) == 0
                or isMouseDown()
                and IsXYmouseWithinBounds(576, 723, 65, 113) == 1:
                this._DT1 = "脈"
            graphics.drawString(this._DT1, 578, 68)
            graphics.setFont(getFont(109))
            this._DT1 = if this._DN7 < 1000000000
                then "You_have:" + CommaNotation(this._DN7)
                else "You_have:" + NotateNumber(this._DN7, "Big")
            graphics.drawString(
                this._DT1,
                round(650 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 119
            )
            graphics.setFont(getFont(652))
            this._DT1 = str(CustomLists.Research[40][floor(this._GenINFO[187])])
            this._DT1 = StringTools.replace(
                this._DT1, "{",
                str(CommaNotation(RoyalG("StatueBon", this._GenINFO[187], 0)))
            )
            this._DT1 = StringTools.replace(
                this._DT1, "}",
                StringTools.replace(
                    str(NotateNumber(1 + RoyalG("StatueBon", this._GenINFO[187], 0)
                      / 100, "MultiplierInfo")), "#", ""
                )
            )
            graphics.drawString(
                this._DT1,
                round(457 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 35
            )
            graphics.setFont(getFont(652))
            this._DT1 = ""
            t = 0
            while t < round(RoyalG_entry - 1):
                t += 1
                this._DT1 += "칩"
            getFont(652).set_letterSpacing(floor(-2
              * max(0, floor((RoyalG_entry - 11) / 3))))
            graphics.drawString(
                this._DT1,
                round(649 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 55
            )
            getFont(652).set_letterSpacing(0)
        else:
            graphics.setFont(getFont(109))
            this._DT1 = "Unlock_this_Royal_Statue_by_contributing"
            graphics.drawString(
                this._DT1,
                round(427 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 63
            )
            this._DT1 = str(save.ItemDefinitionsGET["RGshard"
              + this._GenINFO[187]].displayName)
            graphics.drawString(
                this._DT1,
                round(427 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 78
            )
            graphics.setFont(getFont(734))
            this._DT1 = "舌"
            graphics.drawString(
                this._DT1,
                round(427 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 99
            )
            graphics.setFont(getFont(472))
            this._DT1 = "1_in_" + CommaNotation(
                1
                / RoyalG("StatueUpgOdds", this._GenINFO[187], 0)
            )
            graphics.drawString(
                this._DT1,
                round(427 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 116
            )
            graphics.setFont(getFont(734))
            this._DN7 = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED["RGshard"
              + this._GenINFO[187]]
            this._DT1 = "脚"
            if RoyalG("Statue_CanAfford", this._GenINFO[187], 0) == 0
                or isMouseDown()
                and IsXYmouseWithinBounds(576, 723, 65, 113) == 1:
                this._DT1 = "脱"
            graphics.drawString(this._DT1, 578, 68)
            graphics.setFont(getFont(109))
            this._DT1 = "You_have:" + NotateNumber(this._DN7, "Big")
            graphics.drawString(
                this._DT1,
                round(650 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 119
            )
```

**Uses:** `CommaNotation`, `IsXYmouseWithinBounds`, `NotateNumber`, `RoyalG`, `Trigg`, `drawString`, `getTextWidth`, `linesofText`, `push`, `setFont`, `set_alpha`, `set_letterSpacing`, `split`  
**Reads:** `AttackLoadout`, `CurrentMap`, `CustomLists`, `ItemDefinitionsGET`, `Lv0`, `MenuType`, `MenuType2`, `PixelHelperActor`, `RoyalG`, `RoyalMaps`, `SkillTabSelected`  

### _event_14

**Inputs:** `graphics`, `t`, `i`

**Tables:** `JellyUPG[*][0]`, `JellyUPG[*][1]`, `JellyUPG[*][5]`, `Research[44][*]`, `Research[45][*]`, `Research[46][*]`, `Research[48][*]`, `Research[50]`, `Research[50][*]`

```python
SlotUnlocked_entry = str(CustomLists.Research[50 = SlotUnlocked][floor(this._GenINFO[228])])
entry_entry = floor(CustomLists.Research[44 = JellyUpgradeOrder][round(this._DRI
  + this._GenINFO[215])])
JellyUPG_entry = CustomLists.JellyUPG[entry_entry][1]
if this.wrapper.enabled and save.MenuType2 == 108:
    if this._GenINFO[221] == 0:
        if save.Research[7][9] == 0:
            if save.Research[17][0] == 0:
                if this._GenINFO[212] == 0:
                    graphics.setFont(getFont(33))
                    graphics.drawString("THIS_JELLY_IS_IN_DIRE_NEED_OF_MEDICAL_INTERVENTION,_WE_NEED_UPGRADES!", 203, 42)
                    graphics.setFont(getFont(496))
                    graphics.drawString(
                        "漏", 800 + 15
                        * Trigg("sin", 0, 3), 67
                    )
                if this._GenINFO[212] == 1:
                    graphics.setFont(getFont(496))
                    graphics.drawString(
                        "o", 760, 120 + 15
                        * Trigg("sin", 0, 3)
                    )
            elif save.Research[17][23] == 0:
                if this._GenINFO[212] == 1:
                    graphics.setFont(getFont(496))
                    graphics.drawString(
                        "漏", 800 + 15
                        * Trigg("sin", 0, 3), 17
                    )
                elif this._GenINFO[212] == 0:
                    this._DN1 = 0
                    for index in range(180):
                        if save.Research[14][index] >= 0:
                            this._DN1 += 1
                    if this._DN1 < 4:
                        graphics.alpha = max(min(300 * Trigg("sin", 1, 3), 100), 0)
                          / 100
                        graphics.setFont(getFont(496))
                        graphics.drawString(
                            "o", 68
                            + 301 * abs(Trigg("sin", 1, 1.5)), 65
                            + 158 * abs(Trigg("sin", 1, 1.5))
                        )
                        graphics.alpha = 1
                        graphics.setFont(getFont(33))
                        graphics.drawString("DRAG_4_AMOEBA_CELLS_INTO_THE_JELLY,_THEY_WILL_ATTACK_THE_OBSTRUCTION!", 200, 42)
                    elif this._GenINFO[221] == 0:
                        graphics.setFont(getFont(496))
                        graphics.drawString(
                            "漏", 320 + 15
                            * Trigg("sin", 0, 3), 427
                        )
        elif save.Research[7][9] == 1:
            if save.Research[17][23] == 0:
                if this._GenINFO[212] == 0:
                    graphics.setFont(getFont(33))
                    graphics.drawString("YOU_EARNED_BLOODCELLS_FROM_DOING_DAMAGE,_GO_SPEND_THEM_ON_UPGRADES!", 210, 42)
                    graphics.setFont(getFont(496))
                    graphics.drawString(
                        "漏", 800 + 15
                        * Trigg("sin", 0, 3), 67
                    )
                if this._GenINFO[212] == 1:
                    graphics.setFont(getFont(496))
                    graphics.drawString(
                        "o", 760, 187 + 15
                        * Trigg("sin", 0, 3)
                    )
            elif this._GenINFO[212] == 0:
                this._DN1 = 0
                for index2 in range(180):
                    if save.Research[14][index2] >= 0:
                        this._DN1 += 1
                if this._DN1 < 6:
                    graphics.setFont(getFont(33))
                    graphics.drawString("YOU_HAVE_SOME_EMPTY_SLOTS,_FILL_THEM_WITH_AMOEBA_CELLS!", 250, 42)
                    graphics.alpha = max(min(300 * Trigg("sin", 1, 3), 100), 0) / 100
                    graphics.setFont(getFont(496))
                    graphics.drawString(
                        "o", 68
                        + 261 * abs(Trigg("sin", 1, 1.5)), 65
                        + 158 * abs(Trigg("sin", 1, 1.5))
                    )
                    graphics.alpha = 1
                elif this._GenINFO[221] == 0:
                    graphics.setFont(getFont(496))
                    graphics.drawString(
                        "漏", 320 + 15
                        * Trigg("sin", 0, 3), 427
                    )
            elif this._GenINFO[212] == 1:
                graphics.setFont(getFont(496))
                graphics.drawString(
                    "漏", 800 + 15
                    * Trigg("sin", 0, 3), 17
                )
    this._DN1 = this._UIinventory17[88].get_x() / Engine.SCALE
    graphics.setFont(getFont(336))
    if save.Research[7][11] < 1000000000:
        this._DT1 = str(CommaNotation(save.Research[7][11]))
    else:
        this._DT1 = str(NotateNumber(save.Research[7][11], "Big"))
    graphics.drawString(
        "镇",
        round(738 - round(graphics.font.getTextWidth("镇" + this._DT1)
          / Engine.SCALE / 2)), 8
    )
    graphics.drawString(
        this._DT1,
        round(
            738
            - round(graphics.font.getTextWidth("镇" + this._DT1) / Engine.SCALE / 2)
            + graphics.font.getTextWidth("镇") / Engine.SCALE
        ), 10
    )
    graphics.setFont(fontorealz("JellyName", floor(save.Research[7][9] / 12)))
    this._DT1 = str(CustomLists.Research[45 = JellyObstructionNames][floor(save.Research[7][9])])
    if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 145:
        fontorealz("JellyName", floor(save.Research[7][9] / 12)).set_letterSpacing(-1)
    graphics.drawString(
        this._DT1, 263
        - round(graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 13
    )
    fontorealz("JellyName", floor(save.Research[7][9] / 12)).set_letterSpacing(0)
    for i in range(9):
        if JellyOperation("UnitsOwned", 0, 0) > i:
            graphics.setFont(getFont(784))
            graphics.drawString(
                str(CustomLists.Research[48 = JellyCellGlyphs][i]), round(this._DN1
                  + 1), round(43 + 45 * i)
            )
            if JellyOperation("CanLvUpUnits", 0, 0) == 1:
                graphics.setFont(getFont(80))
                this._DT1 = "汚" + save.Research[16][i]
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 + 78 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(60
                      + 45 * i)
                )
                n = 0
                s = 0
                r = 0
                if null == r:
                    r = 0
                if null == s:
                    s = 0
                if null == n:
                    n = 0
                temp = n << 16 | s << 8 | r
                graphics.fillColor = if temp < 0 then temp + 16777216 else temp
                graphics.fillRect(
                    round(this._DN1 + 124), round(74 + 45 * i), -90
                    * min(
                        1,
                        max(
                            0, 1
                            - save.Research[15][i]
                            / JellyOperation("CellExpREQ", i, 0)
                        )
                    ), 6
                )
            if i == 5:
                graphics.setFont(getFont(80))
                this._DT1 = str(round(JellyOperation("VirusesAllowed", 0, 0)
                  - this._GenINFO[233][5]))
                if round(JellyOperation("VirusesAllowed", 0, 0) - this._GenINFO[233][5]) == 0:
                    this._DT1 = "狂"
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 + 7 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(270
                      + 0 * i)
                )
    if JellyOperation("DPSunlocked", 0, 0) == 1:
        graphics.setFont(getFont(746))
        graphics.drawString("番", 869, 153)
        graphics.drawString("章", 875, 176)
        graphics.setFont(getFont(319))
        this._DN1 = 0
        if len(this._GenINFO[236]) > 3:
            this._DN1 = (this._GenINFO[236][1]
              + (this._GenINFO[236][2] + this._GenINFO[236][3]))
              / 3
        this._DT1 = if this._DN1 < 1000000
            then CommaNotation(this._DN1) + "端"
            else NotateNumber(this._DN1, "Big") + "端"
        if this._DN1 > save.Research[7][12]:
            save.Research[7][12] = this._DN1
        graphics.drawString(
            this._DT1,
            round(914 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 161
        )
        graphics.setFont(getFont(109))
        this._DN1 = save.Research[7][12]
        this._DT1 = if this._DN1 < 1000000
            then CommaNotation(this._DN1) + "端"
            else NotateNumber(this._DN1, "Big") + "端"
        graphics.drawString(this._DT1, 895, 179)
        this._DT1 = StringTools.replace(
            str(NotateNumber(JellyOperation("DPSmulti", 0, 0), "MultiplierInfo")), "#", ""
        ) + "x"
        graphics.drawString(this._DT1, 895, 197)
    if JellyOperation("FEVERunlocked", 0, 0) == 1:
        graphics.setFont(getFont(746))
        graphics.drawString("略", 868, 228)
        if this._GenINFO[221] == 0:
            graphics.setFont(getFont(472))
            this._DT1 = "밝"
            if save.Research[7][13] == 0:
                this._DT1 = "밥"
            graphics.drawString(this._DT1, 873, 236)
            this._DT1 = "밤"
            if save.Research[7][13] >= round(JellyOperation("UpgradeQTY", 16, 0) - 1):
                this._DT1 = "발"
            graphics.drawString(this._DT1, 943, 236)
        graphics.setFont(getFont(137))
        this._DT1 = str("COLD RASH SEPSIS NAUSEA RABIES PLAGUE".split(" ")[floor(save.Research[7][13])])
        graphics.drawString(
            this._DT1,
            round(915 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 239
        )
        this._DT1 = str("{1.01x_DMG|every_second 2.00x_DMG 2.00x_all|Bloodcell|gains 2.00x_EXP|gains_for|all_Cells 1.50x_DMG|and|1.25x_SPD 1.40x_SPD".split(" ")[floor(save.Research[7][13])])
        this._DL2 = this._DT1.split("|")
        for index3 in range(len(this._DL2)):
            graphics.drawString(
                str(this._DL2[index3]),
                round(915 + -graphics.font.getTextWidth(str(this._DL2[index3]))
                  / Engine.SCALE / 2), round(14
                  * index3 + 256)
            )
    if JellyOperation("ROIDunlocked", 0, 0) == 1:
        graphics.setFont(getFont(746))
        graphics.drawString("留", 868, 333)
        if this._GenINFO[221] == 0:
            graphics.setFont(getFont(109))
            this._DT1 = StringTools.replace(
                str(NotateNumber(JellyOperation("RoidMulti", 0, 0), "MultiplierInfo")), "#", ""
            ) + "x_all_SPD"
            graphics.drawString(
                this._DT1,
                round(915 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 343
            )
            this._DT1 = "when_active"
            graphics.drawString(
                this._DT1,
                round(915 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 358
            )
        elif this._GenINFO[237] == 0:
            graphics.setFont(getFont(746))
            this._DT1 = "竜"
            if isMouseDown() and IsXYmouseWithinBounds(881, 948, 341, 370) == 1:
                this._DT1 = "突"
            graphics.drawString(this._DT1, 881, 341)
        elif this._GenINFO[238] > 0:
            r = 255
            s = 255
            if null == s:
                s = 0
            temp = 51 << 16 | s << 8 | r
            graphics.fillColor = if temp < 0 then temp + 16777216 else temp
            graphics.fillRect(
                873, 367,
                max(0, this._GenINFO[238]
                  / JellyOperation("SteroidTimeTOT", 0, 0)
                  * 85), 5
            )
            graphics.alpha = (80 + 20 * Trigg("sin", 0, 3)) / 100
            graphics.setFont(getFont(472))
            this._DT1 = "ACTIVE"
            graphics.drawString(
                this._DT1,
                round(915 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 339
            )
            graphics.alpha = 1
            graphics.setFont(getFont(109))
            this._DT1 = StringTools.replace(
                str(NotateNumber(JellyOperation("RoidMulti", 0, 0), "MultiplierInfo")), "#", ""
            ) + "x_SPD"
            graphics.drawString(
                this._DT1,
                round(915 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 355
            )
        else:
            graphics.alpha = 0.6
            graphics.setFont(getFont(109))
            this._DT1 = "Effect_has"
            graphics.drawString(
                this._DT1,
                round(915 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 342
            )
            this._DT1 = "worn_off"
            graphics.drawString(
                this._DT1,
                round(915 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 358
            )
            graphics.alpha = 1
    if JellyOperation("RevivesTotal", 0, 0) > 0:
        graphics.setFont(getFont(746))
        graphics.drawString("畑", 868, 390)
        getFont(746).set_letterSpacing(floor(min(0, 4
          * (4 - JellyOperation("RevivesTotal", 0, 0)))))
        this._DT1 = ""
        for index4 in range(floor(JellyOperation("RevivesTotal", 0, 0))):
            if this._GenINFO[239] > index4:
                this._DT1 += "疲"
            else:
                this._DT1 += "疑"
        graphics.drawString(
            this._DT1,
            round(915 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 397
        )
        getFont(746).set_letterSpacing(0)
    if this._GenINFO[212] == 0:
        graphics.setFont(getFont(749))
        if this._GenINFO[220] < 1000000000:
            this._DT1 = str(CommaNotation(max(0, this._GenINFO[220])))
        else:
            this._DT1 = str(NotateNumber(this._GenINFO[220], "Big"))
        graphics.drawString(
            "<", 502
            - round(graphics.font.getTextWidth("<" + this._DT1) / Engine.SCALE / 2), 293
        )
        graphics.drawString(
            this._DT1, 502
            - round(graphics.font.getTextWidth("<" + this._DT1) / Engine.SCALE / 2)
            + graphics.font.getTextWidth("<") / Engine.SCALE, 297
        )
        if this._GenINFO[221] == 0:
            graphics.setFont(getFont(784))
            graphics.drawString("膊", 156, 437)
            this._DT1 = ""
            t = 0
            while t < floor(save.Research[7][10]):
                t += 1
                this._DT1 += "腾"
            t = 0
            while t < floor(max(0, JellyOperation("DailyTries", 0, 0) - save.Research[7][10])):
                t += 1
                this._DT1 += "腻"
            if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 143:
                getFont(784).set_letterSpacing(-1)
            if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 143:
                getFont(784).set_letterSpacing(-2)
            if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 143:
                getFont(784).set_letterSpacing(-3)
            if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 143:
                getFont(784).set_letterSpacing(-4)
            if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 143:
                getFont(784).set_letterSpacing(-5)
            if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 143:
                getFont(784).set_letterSpacing(-6)
            if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 143:
                getFont(784).set_letterSpacing(-7)
            if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 143:
                getFont(784).set_letterSpacing(-8)
            if save.Research[7][10] <= 0:
                graphics.drawString("腺", 263, 431)
            else:
                graphics.drawString(this._DT1, 261, 434)
            getFont(784).set_letterSpacing(0)
            if save.Research[7][9] > 1:
                this._DN1 = 0
                graphics.setFont(getFont(33))
                getFont(33).set_letterSpacing(-1)
                graphics.drawString("", 153 + this._DN1, 40)
                if JellyOperation("UnitSumAtk", 0, 0) > 1
                    or 1 / JellyOperation("UnitSumAtkCD", 0, 0) > 1
                    or len(this._GenINFO[235]) > 0:
                    graphics.drawString("TOTAL_PASSIVES;", 158 + this._DN1, 41)
                this._DN1 += graphics.font.getTextWidth("TOTAL_PASSIVES;")
                  / Engine.SCALE + 10
                getFont(33).set_letterSpacing(0)
                if JellyOperation("UnitSumAtk", 0, 0) > 1:
                    graphics.setFont(getFont(107))
                    graphics.drawString("섭", 153 + this._DN1, 40)
                    graphics.drawString(
                        StringTools.replace(
                            str(NotateNumber(JellyOperation("UnitSumAtk", 0, 0), "MultiplierInfo")), "#", "千"
                        ), 170 + this._DN1, 41
                    )
                    this._DN1 += graphics.font.getTextWidth(
                        "섭"
                        + StringTools.replace(
                            str(NotateNumber(JellyOperation("UnitSumAtk", 0, 0), "MultiplierInfo")), "#", "千"
                        )
                    ) / Engine.SCALE + 10
                if 1 / JellyOperation("UnitSumAtkCD", 0, 0) > 1:
                    graphics.setFont(getFont(151))
                    graphics.drawString("섭", 153 + this._DN1, 40)
                    graphics.drawString(
                        StringTools.replace(
                            str(NotateNumber(1 / JellyOperation("UnitSumAtkCD", 0, 0), "MultiplierInfo")), "#", "千"
                        ), 170 + this._DN1, 41
                    )
                    this._DN1 += graphics.font.getTextWidth(
                        "섭"
                        + StringTools.replace(
                            str(NotateNumber(JellyOperation("UnitSumAtkCD", 0, 0), "MultiplierInfo")), "#", "千"
                        )
                    ) / Engine.SCALE + 10
                if len(this._GenINFO[235]) > 0:
                    graphics.setFont(getFont(244))
                    graphics.drawString("섭", 153 + this._DN1, 40)
                    graphics.drawString(str(len(this._GenINFO[235])), 170
                      + this._DN1, 41)
                    this._DN1 += graphics.font.getTextWidth("섭"
                      + len(this._GenINFO[235]))
                      / Engine.SCALE + 10
            graphics.setFont(getFont(784))
            for index5 in range(180):
                this._DT1 = ""
                if index5 in this._GenINFO[234] and save.Research[14][index5] >= 0:
                    this._DT1 += "섯"
                if index5 in this._GenINFO[235]:
                    this._DT1 += "섭"
                if index5 in this._GenINFO[243]:
                    this._DT1 += "漁"
                if "" != this._DT1:
                    graphics.drawString(this._DT1, round(2
                      + 37 * (index5 - 18 * floor(index5 / 18))
                      + 170), round(63 + 37 * floor(index5 / 18)))
        if (this._GenINFO[230] == 1 or this._GenINFO[230] == 2)
            and save.Research[7][9] > 1:
            graphics.setFont(getFont(784))
            if this._GenINFO[230] == 1:
                this._DT1 = "私秀秀秀秀秀秀秀秀秀秀秀秀秀离"
                this._DT2 = "Operational_failure._Jelly_has_been_restabilized,_but_the_"
                  + CustomLists.Research[45 = JellyObstructionNames][floor(save.Research[7][9])]
                  + "_obstruction_remains."
            else:
                this._DT1 = "瓜璃璃璃璃璃璃璃璃璃璃璃璃璃瑰"
                this._DT2 = "The_operation_was_a_success!_The_"
                  + CustomLists.Research[45 = JellyObstructionNames][floor(max(0, round(save.Research[7][9]
                  - 1)))] + "_obstruction_was_fully_removed_from_the_Jelly."
            graphics.drawString(
                this._DT1, 502
                - round(graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 35
            )
            graphics.setFont(getFont(109))
            graphics.drawString(
                this._DT2, 502
                - round(graphics.font.getTextWidth(this._DT2) / Engine.SCALE / 2), 42
            )
        if IsXYmouseWithinBounds(0, 133, 47, 442) == 1 and this._GenINFO[221] == 0:
            this._DN1 = floor((getMouseY() - 45) / 45)
            if JellyOperation("UnitsOwned", 0, 0) > this._DN1:
                graphics.setFont(getFont(784))
                graphics.drawString("欲次次次次次次次次次次次次次欠", 154, 35)
                graphics.setFont(getFont(472))
                this._DT1 = str("Amoeba Plasmid Ribosome Organelle Immunoid Virus Mitochondria Gigacyst Bruhollio".split(" ")[floor(this._DN1)])
                if JellyOperation("MainAtkCD", this._DN1, 0) * (60 / JellyOperation("MainAtkDMG", this._DN1, 0)) < 1000000:
                    this._DT2 = str(CommaNotation(JellyOperation("MainAtkDMG", this._DN1, 0)
                      * (60 / JellyOperation("MainAtkCD", this._DN1, 0))))
                else:
                    this._DT2 = str(NotateNumber(JellyOperation("MainAtkDMG", this._DN1, 0)
                      * (60 / JellyOperation("MainAtkCD", this._DN1, 0)), "Big"))
                this._DT1 += "__滝__DPS:temp" + this._DT2
                this._DT2 = str(("temp,temp,temp,Boosts_SPD_of_Adjacent_Cells_by_"
                  + JellyOperation("OrganelleSPD", 0, 99)
                  + "x,Takes_Aggro_during_Critical_Condition,Each_狙_multiplies_all_DMG_by_+0.1x,temp,temp,temp").split(",")[floor(this._DN1)])
                if "temp" != this._DT2:
                    this._DT1 += "temp~temp" + this._DT2
                graphics.drawString(this._DT1, 161, 42)
                graphics.setFont(getFont(564))
                this._DT1 = str("+10%_All_DMG +15%_All_SPD temp+50%_All_DMG +25%_All_SPD None None 1.5x_All_SPD 3x_All_DMG".split(" ")[floor(this._DN1)])
                this._DT1 = "PASSIVE;" + this._DT1
                graphics.drawString(
                    this._DT1, 838
                    - round(graphics.font.getTextWidth(this._DT1) / Engine.SCALE), 42
                )
        if this._GenINFO[221] == 1:
            r = 0
            s = 0
            n = 0
            if null == s:
                s = 0
            if null == n:
                n = 0
            temp = n << 16 | s << 8 | r
            graphics.fillColor = if temp < 0 then temp + 16777216 else temp
            graphics.fillRect(422, 441, -271 * max(0, min(1, this._OpTime / 272)), 8)
            graphics.fillRect(151, 448, 8, -404
              * max(0, min(1, (this._OpTime - 272) / 405)))
            graphics.fillRect(151, 44, 701
              * max(0, min(1, (this._OpTime - 677) / 701)), 8)
            graphics.fillRect(844, 44, 8, 405
              * max(0, min(1, (this._OpTime - 1378) / 405)))
            graphics.fillRect(851, 441, -272
              * max(0, min(1, (this._OpTime - 1783) / 272)), 8)
            r = 210
            s = 227
            temp = 231 << 16 | s << 8 | r
            graphics.fillColor = if temp < 0 then temp + 16777216 else temp
            graphics.fillRect(421, 442, -269
              * max(0, min(1, (this._OpTime - 300) / 270)), 6)
            graphics.fillRect(152, 447, 6, -402
              * max(0, min(1, (this._OpTime - 570) / 403)))
            graphics.fillRect(152, 45, 699
              * max(0, min(1, (this._OpTime - 973) / 699)), 6)
            graphics.fillRect(845, 45, 6, 403
              * max(0, min(1, (this._OpTime - 1672) / 403)))
            graphics.fillRect(850, 442, -270
              * max(0, min(1, (this._OpTime - 2075) / 270)), 6)
            r = 70
            s = 70
            if null == s:
                s = 0
            temp = 77 << 16 | s << 8 | r
            graphics.fillColor = if temp < 0 then temp + 16777216 else temp
            this._DN1 = 2055
                * min(
                    1,
                    max(
                        0, 1 - this._GenINFO[222]
                        / JellyOperation(
                            "BossTime",
                            save.Research[7][9], 0
                        )
                    )
                )
            graphics.fillRect(421, 442, -269 * max(0, min(1, this._DN1 / 270)), 6)
            graphics.fillRect(152, 447, 6, -402
              * max(0, min(1, (this._DN1 - 270) / 403)))
            graphics.fillRect(152, 45, 699 * max(0, min(1, (this._DN1 - 673) / 699)), 6)
            graphics.fillRect(845, 45, 6, 403
              * max(0, min(1, (this._DN1 - 1372) / 403)))
            graphics.fillRect(850, 442, -270
              * max(0, min(1, (this._DN1 - 1775) / 270)), 6)
            graphics.setFont(getFont(784))
            for index6 in range(180):
                if this._GenINFO[223][index6] == 1:
                    graphics.drawString("纷", round(170
                      + 37 * (index6 - 18 * floor(index6 / 18))), round(61
                      + 37 * floor(index6 / 18)))
            graphics.setFont(getFont(784))
            if JellyOperation("CritConditionUnlocked", 0, 0) == 1
                and this._GenINFO[222] < 0:
                graphics.drawString(
                    "瑞",
                    round(502 + randomInt(-4, 4)
                      - round(graphics.font.getTextWidth("瑞")
                      / Engine.SCALE / 2)), round(435
                      + randomInt(-2, 2))
                )
            else:
                graphics.drawString(
                    "球",
                    round(502 - round(graphics.font.getTextWidth("球")
                      / Engine.SCALE / 2)), 436
                )
            if JellyOperation("UpgradeQTY", 28, 0) >= 1:
                graphics.setFont(getFont(33))
                graphics.drawString(
                    "借@"
                    + NotateNumber(1 + this._GenINFO[241] / 100, "MultiplierInfo")
                      + "_DMG", 161, 30
                )
        elif JellyOperation("CanBuySlots", 0, 0) == 1:
            graphics.setFont(getFont(784))
            this._DT1 = if this._GenINFO[227] == 1 then "迹" else "追"
            graphics.drawString(this._DT1, 715, 430)
        if this._GenINFO[227] == 1:
            graphics.setFont(getFont(784))
            graphics.drawString("欲次次次次次次次次次次欠", 156, 431)
            if this._GenINFO[228] >= 0:
                if JellyOperation("SlotPurchasesLeft", 0, 0) >= 1:
                    this._DT1 = "迷"
                else:
                    this._DT1 = "迫"
                graphics.drawString(this._DT1, 598, 436)
            graphics.setFont(getFont(109))
            if this._GenINFO[228] >= 0:
                this._DT1 = "Plot_议" + round(this._GenINFO[228] + 1)
                  + "temp-_This_" + ["upper", "middle", "lower"][floor(JellyOperation("updown", floor(SlotUnlocked_entry.split(",")[0] / 18), 0))]
                  + "temp" + ["west", "central", "east"][floor(JellyOperation("leftright", SlotUnlocked_entry.split(",")[0] % 18, 0))]
                  + "_area_comes_with_" + round(SlotUnlocked_entry.split(",")[1] * SlotUnlocked_entry.split(",")[2])
                  + "_slots!"
            else:
                this._DT1 = "Select_a_plot_of_slots_to_unlock_them_permanently!__________________"
                  + len(save.Research[18]) + "/"
                  + len(CustomLists.Research[50 = SlotUnlocked])
                  + "_Purchased"
            graphics.drawString(this._DT1, 165, 439)
            graphics.alpha = 0.75
            for index7 in range(len(CustomLists.Research[50 = SlotUnlocked])):
                entry_entry = str(CustomLists.Research[50 = SlotUnlocked][index7])
                if index7 not in save.Research[18]:
                    this._DN1 = entry_entry.split(",")[0]
                    this._DL1 = []
                    this._DL1.push(170 + 37 * (this._DN1 - 18 * floor(this._DN1 / 18)))
                    this._DL1.push(61 + 37 * floor(this._DN1 / 18))
                    if index7 == this._GenINFO[228]:
                        r = 0
                        s = 204
                        graphics.strokeColor = 51 << 16 | s << 8 | r
                        if JellyOperation("SlotPurchasesLeft", 0, 0) < 1:
                            r = 38
                            s = 38
                            if null == s:
                                s = 0
                            graphics.strokeColor = 235 << 16 | s << 8 | r
                    else:
                        r = 255
                        s = 255
                        n = 255
                        if null == s:
                            s = 0
                        if null == n:
                            n = 0
                        graphics.strokeColor = n << 16 | s << 8 | r
                    graphics.strokeSize = 2
                    graphics.drawRoundRect(this._DL1[0]
                      + 1, this._DL1[1] + 1, 37
                      * entry_entry.split(",")[1]
                      - 3, 37 * entry_entry.split(",")[2]
                      - 3, 2)
            graphics.alpha = 1
    elif this._GenINFO[212] == 1:
        graphics.setFont(getFont(95))
        getFont(95).set_letterSpacing(-1)
        this._DT1 = ""
        this._DN1 = JellyOperation("CurrencyMulti", 0, 0)
        if this._DN1 > 1:
            this._DT1 = if this._DN1 < 1000
                then "笑_BLOODCELL_GAIN;temp"
                  + StringTools.replace(str(NotateNumber(this._DN1, "MultiplierInfo")), "#", "")
                  + "$_____"
                else "笑_BLOODCELL_GAIN;temp" + CommaNotation(this._DN1) + "$_____"
            graphics.drawString(this._DT1, 151, 37)
        this._DN1 = JellyOperation("CellDMG", 0, 0)
        if this._DN1 > 1:
            this._DT1 = if this._DN1 < 1000
                then "竿_CELL_DAMAGE;temp"
                  + StringTools.replace(str(NotateNumber(this._DN1, "MultiplierInfo")), "#", "")
                  + "$_____"
                else "竿_CELL_DAMAGE;temp" + CommaNotation(this._DN1) + "$_____"
            graphics.drawString(this._DT1, 400, 37)
        this._DN1 = JellyOperation("EXPMulti", 0, 0)
        if this._DN1 > 1:
            this._DT1 = if this._DN1 < 1000
                then "竹_CELL_EXP;temp" + StringTools.replace(str(NotateNumber(this._DN1, "MultiplierInfo")), "#", "")
                  + "$_____"
                else "竹_CELL_EXP;temp" + CommaNotation(this._DN1) + "$_____"
            graphics.drawString(this._DT1, 650, 37)
        getFont(95).set_letterSpacing(0)
        graphics.setFont(getFont(746))
        graphics.drawString("刑", 839, 47)
        graphics.setFont(getFont(746))
        graphics.drawString("刑", 839, 47)
        graphics.drawString("划", 839, 75)
        graphics.drawString("划", 839, 144)
        graphics.drawString("划", 839, 213)
        graphics.drawString("划", 839, 282)
        graphics.drawString("划", 839, 351)
        graphics.drawString("分", 839, 420)
        graphics.drawString("击", 841, round(this._GenINFO[214]))
        for index8 in range(6):
            SlotUnlocked_entry = CustomLists.Research[44 = JellyUpgradeOrder][round(this._GenINFO[215]
              + index8)]
            entry_entry = floor(SlotUnlocked_entry)
            this._DRI = index8
            if save.Lv0[20] < JellyOperation("UpgLvREQ", round(this._GenINFO[215] + index8), 0):
                graphics.setFont(getFont(746))
                graphics.drawString("或", 381, round(61 + 67 * index8))
                graphics.setFont(getFont(651))
                getFont(651).set_letterSpacing(-1)
                this._DT1 = "RESEARCH_LV_"
                  + JellyOperation("UpgLvREQ", round(this._GenINFO[215] + index8), 0)
                graphics.drawString(
                    this._DT1,
                    round(510 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(74
                      + 67 * index8)
                )
                this._DT1 = "REQUIRED"
                graphics.drawString(
                    this._DT1,
                    round(510 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(88
                      + 67 * index8)
                )
                getFont(651).set_letterSpacing(0)
            elif round(this._GenINFO[215] + index8) >= 1
                and save.Research[17][floor(CustomLists.Research[44 = JellyUpgradeOrder][round(max(0, this._GenINFO[215] + index8 - 1))])] == 0:
                graphics.setFont(getFont(472))
                this._DT1 = "绚_LOCKED_绚"
                graphics.drawString(
                    this._DT1,
                    round(493 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(74
                      + 67 * index8)
                )
                graphics.setFont(getFont(109))
                this._DT1 = "Buy_the_previous_upgrade_first"
                graphics.drawString(
                    this._DT1,
                    round(493 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(94
                      + 67 * index8)
                )
            else:
                this._DT1 = str(CustomLists.JellyUPG[entry_entry][5])
                this._DT1 = StringTools.replace(
                    this._DT1, "{",
                    str(CommaNotation(JellyOperation("UpgradeQTY", SlotUnlocked_entry, 0)))
                )
                this._DT1 = StringTools.replace(
                    this._DT1, "}",
                    StringTools.replace(
                        str(NotateNumber(1 + JellyOperation("UpgradeQTY", SlotUnlocked_entry, 0)
                          / 100, "MultiplierInfo")), "#", ""
                    )
                )
                if SlotUnlocked_entry == 9:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(JellyOperation("SlotPurchasesLeft", 0, 0)))
                if SlotUnlocked_entry == 10:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(floor(100
                      * JellyOperation("EXPMulti", 0, 0))
                      / 100))
                    if JellyOperation("UpgradeQTY", 17, 0) >= 1:
                        this._DT1 = StringTools.replace(this._DT1, "1.01x", "1.0"
                          + round(1 + JellyOperation("UpgradeQTY", 17, 0))
                          + "x")
                if SlotUnlocked_entry == 15:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(JellyOperation("VirusesAllowed", 0, 0)))
                if SlotUnlocked_entry == 17:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(1
                      + JellyOperation("UpgradeQTY", 17, 0))))
                if SlotUnlocked_entry == 23:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(100
                      * JellyOperation("CurrencyMulti", 0, 0))
                      / 100))
                if SlotUnlocked_entry == 29:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        StringTools.replace(
                            str(NotateNumber(JellyOperation("RoidMulti", 0, 0), "MultiplierInfo")), "#", ""
                        )
                    )
                if SlotUnlocked_entry == 32:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(JellyOperation("UpgradeQTY", 32, 0)
                          * floor(JellyOperation("CellLV_tot", 0, 0) / 10)))
                    )
                if SlotUnlocked_entry == 33:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(JellyOperation("UpgradeQTY", 33, 0)
                          * JellyOperation("CellLV_tot", 0, 0)))
                    )
                if SlotUnlocked_entry == 34:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(10000
                      * (1 - 1 / (1 + JellyOperation("UpgradeQTY", 34, 0) / 100)))
                      / 100))
                if SlotUnlocked_entry == 38:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(NotateNumber(JellyOperation("BloodcellDaily", 0, 0), "Big"))
                    )
                if SlotUnlocked_entry in ["999", "9999"]:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(100
                      * (1 + save.Research[17][entry_entry] / 100))
                      / 100))
                this._DL1 = []
                this._DL1.push(400)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL2 = linesofText(this._DT1, this._DL1)
                graphics.setFont(this._Fonto)
                for index9 in range(len(this._DL2)):
                    graphics.drawString(str(this._DL2[index9]), 206, round(97
                      + 67 * this._DRI + 2 * floor(len(this._DL2) / 3)
                      + (14 * index9 + -4 * floor((11 - len(this._DL2)) / 10))
                      - 11 * (len(this._DL2) - 1)))
                graphics.setFont(getFont(472))
                this._DT1 = str(CustomLists.JellyUPG[entry_entry][0])
                graphics.drawString(this._DT1, 206, round(67
                  * index8 + -6 * (len(this._DL2) - 1)
                  + -2 * floor((11 - len(this._DL2)) / 10)
                  + 72))
                graphics.setFont(getFont(746))
                if JellyOperation("CanWeBuyUpg", round(this._DRI + this._GenINFO[215]), 0) == 1:
                    if isMouseDown()
                        and IsXYmouseWithinBounds(726, 830, 56 + 67 * this._DRI, 106 + 67 * this._DRI) == 1:
                        this._DT1 = "戚"
                    else:
                        this._DT1 = "弊"
                else:
                    this._DT1 = "战"
                graphics.drawString(this._DT1, 732, round(68 + 67 * index8))
                graphics.setFont(getFont(472))
                this._DT1 = "Lv_" + save.Research[17][entry_entry]
                if JellyUPG_entry < 999:
                    this._DT1 += "/" + JellyUPG_entry
                    if save.Research[17][entry_entry] >= JellyUPG_entry:
                        graphics.setFont(getFont(324))
                        this._DT1 = "MAX_LV"
                graphics.drawString(
                    this._DT1,
                    round(672 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(73
                      + 67 * index8 + 11 * min(1, max(0, this._DT1.indexOf("MAX_LV")
                      + 1)))
                )
                if not (JellyUPG_entry < 999
                    and save.Research[17][entry_entry] >= JellyUPG_entry):
                    this._DN1 = save.Research[7][11]
                    this._DT1 = if this._DN1 < 1000
                        then str(CommaNotation(this._DN1))
                        else str(NotateNumber(this._DN1, "Big"))
                    this._DN2 = JellyOperation("UpgCost", round(this._DRI
                      + this._GenINFO[215]), 0)
                    this._Fonto = if this._DN1 < this._DN2
                        then getFont(315)
                        else getFont(137)
                    graphics.setFont(this._Fonto)
                    graphics.drawString(
                        (this._DT1 += "/" + NotateNumber(this._DN2, "Big")),
                        round(694 - (graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE + 27) / 2), round(95
                          + 67 * index8)
                    )
                    graphics.setFont(getFont(472))
                    graphics.drawString(
                        "薄",
                        round(671 - (this._Fonto.getTextWidth(this._DT1)
                          / Engine.SCALE + 27) / 2), round(89
                          + 67 * index8)
                    )
    elif this._GenINFO[212] == 2:
        graphics.alpha = (85 + 15 * Trigg("sin", 0, 1.3)) / 100
        graphics.setFont(getFont(223))
        this._DT1 = "You've_successfully_removed_"
          + save.Research[7][9] + "_obstructions_from_"
          + ceil(save.Research[7][9] / 12)
          + "_different_Jelly!"
        graphics.drawString(
            this._DT1,
            round(502 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 39
        )
        graphics.alpha = 1
        this._UIinventory17[95].set_alpha(0)
        if this._GenINFO[218] >= 0:
            this._UIinventory17[95].set_alpha(1)
            graphics.setFont(getFont(746))
            this._DN1 = max(147, min(515, round(15
              + 58 * (this._GenINFO[218] - 12 * floor(this._GenINFO[218] / 12)))))
            this._DN2 = round(110 + 58 * floor(this._GenINFO[218] / 12))
            if this._GenINFO[218] >= 60:
                this._DN2 = round(7 + 58 * floor(this._GenINFO[218] / 15))
            setXForImage(this._UIinventory17[95], round(this._DN1))
            setYForImage(this._UIinventory17[95], round(this._DN2))
            graphics.setFont(getFont(336))
            graphics.drawString("脂", round(this._DN1 + 14), round(this._DN2 + 4))
            graphics.setFont(getFont(472))
            this._DT1 = str(CustomLists.Research[45 = JellyObstructionNames][floor(this._GenINFO[218])])
            graphics.drawString(
                this._DT1,
                round(this._DN1 + 166 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), round(this._DN2
                  + 12)
            )
            this._DT1 = str(CustomLists.Research[46 = JellyObstructionBonuses][floor(this._GenINFO[218])])
            this._DT1 = StringTools.replace(this._DT1, "{", str(round(JellyOperation("RoG_BonusQTY", this._GenINFO[218], 0))))
            this._DT1 = StringTools.replace(
                this._DT1, "}",
                StringTools.replace(
                    str(NotateNumber(1 + JellyOperation("RoG_BonusQTY", this._GenINFO[218], 0)
                      / 100, "MultiplierInfo")), "#", ""
                )
            )
            this._DL1 = []
            this._DL1.push(292)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(223)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            graphics.setFont(this._Fonto)
            for index10 in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[index10]),
                    round(this._DN1 + 166 + -graphics.font.getTextWidth(str(this._DL2[index10]))
                      / Engine.SCALE / 2), round(this._DN2
                      + 40 + 15 * index10 - 0
                      * (len(this._DL2) - 1))
                )
```

**Uses:** `CommaNotation`, `IsXYmouseWithinBounds`, `JellyOperation`, `NotateNumber`, `Trigg`, `drawRoundRect`, `drawString`, `fillRect`, `fontorealz`, `getTextWidth`, `get_x`, `indexOf`, `linesofText`, `push`, `setFont`, `set_alpha`, `set_letterSpacing`, `split`  
**Reads:** `CustomLists`, `Lv0`, `MenuType2`, `Research`  

### _event_15

**Tables:** `Research[49][*]`, `Research[50]`, `Research[50][*]`

```python
if this.wrapper.enabled and save.MenuType2 == 108:
    for n in range(3):
        if IsXYmouseWithinBounds(875, 960, 10 + 47 * n, 57 + 47 * n) == 1
            and this._GenINFO[221] != 1:
            if this._GenINFO[212] == 0:
                this._TRIGGEREDtext = "a"
            if this._GenINFO[212] == 1:
                this._TRIGGEREDtext = "b"
            if this._GenINFO[212] == 2:
                this._TRIGGEREDtext = "c"
            if n == 0:
                this._TRIGGEREDtext += "d"
            if n == 1:
                this._TRIGGEREDtext += "eg"
            if n == 2:
                this._TRIGGEREDtext += "f"
            this._GenINFO[212] = n
            this._customEvent_JellyStuff()
            GrowImgInstREAL(this._UIinventory17[92][n], 100, 100, 0.14, "Back Out")
    if this._GenINFO[221] == 0 and IsXYmouseWithinBounds(868, 960, 229, 255) == 1:
        if getMouseX() < 915:
            save.Research[7][13] = max(0, round(save.Research[7][13] - 1))
        else:
            save.Research[7][13] = min(round(JellyOperation("UpgradeQTY", 16, 0)
              - 1), round(save.Research[7][13]
              + 1))
    if this._GenINFO[212] == 0:
        if this._GenINFO[221] == 1:
            if JellyOperation("ROIDunlocked", 0, 0) == 1
                and IsXYmouseWithinBounds(881, 948, 341, 370) == 1
                and this._GenINFO[237] == 0:
                this._GenINFO[237] = 1
                this._GenINFO[238] = JellyOperation("SteroidTimeTOT", 0, 0)
            if this._GenINFO[239] > 0
                and IsXYmouseWithinBounds(172, 832, 63, 427) == 1
                and IsXYmouseWithinBounds(425, 579, 168, 322) == 0:
                this._DN1 = round(
                    floor((getMouseX() - 170) / 37) + 18
                    * floor((getMouseY() - 61) / 37)
                )
                if this._GenINFO[223][floor(this._DN1)] == 1:
                    this._GenINFO[239] = round(this._GenINFO[239] - 1)
                    this._GenINFO[223][floor(this._DN1)] = 0
        elif IsXYmouseWithinBounds(715, 856, 430, 455) == 1
            and JellyOperation("CanBuySlots", 0, 0) == 1:
            if this._GenINFO[227] == 0:
                this._GenINFO[227] = 1
                this._GenINFO[228] = -1
            else:
                this._GenINFO[227] = 0
        if this._GenINFO[227] == 1:
            for index in range(len(CustomLists.Research[50 = SlotUnlocked])):
                if index not in save.Research[18]:
                    this._DN1 = str(CustomLists.Research[50 = SlotUnlocked][index]).split(",")[0]
                    this._DL1 = []
                    this._DL1.push(170 + 37 * (this._DN1 - 18 * floor(this._DN1 / 18)))
                    this._DL1.push(61 + 37 * floor(this._DN1 / 18))
                    if not (IsXYmouseWithinBounds(this._DL1[0], this._DL1[0] + 37 * str(CustomLists.Research[50 = SlotUnlocked][index]).split(",")[1], this._DL1[1], this._DL1[1] + 37 * str(CustomLists.Research[50 = SlotUnlocked][index]).split(",")[2]) != 1
                        or index in save.Research[18]):
                        this._GenINFO[228] = index
            if this._GenINFO[228] >= 0
                and this._GenINFO[228] not in save.Research[18]
                and JellyOperation("SlotPurchasesLeft", 0, 0) >= 1
                and IsXYmouseWithinBounds(603, 693, 434, 460) == 1:
                save.Research[18].push(this._GenINFO[228])
                i = cache.DNSM
                if cache.DNSM.JellySlotz is set:
                    deletei.JellySlotz
                this._TRIGGEREDtext = "hi"
                this._customEvent_JellyStuff()
        elif IsXYmouseWithinBounds(409, 597, 423, 461) == 1
            and save.Research[7][10] > 0:
            if save.Research[7][9] > 1:
                save.Research[7][10] = round(save.Research[7][10] - 1)
            this._GenINFO[220] = JellyOperation("BossHP", save.Research[7][9], 0)
            this._GenINFO[221] = 1
            this._GenINFO[222] = JellyOperation("BossTime", save.Research[7][9], 0)
            this._GenINFO[229] = 0
            this._GenINFO[230] = 0
            this._GenINFO[236] = []
            this._GenINFO[237] = 0
            this._GenINFO[238] = 0
            this._GenINFO[239] = JellyOperation("RevivesTotal", 0, 0)
            this._GenINFO[240] = 0
            this._GenINFO[241] = 0
            this._GenINFO[244] = 0
            this._GenINFO[236].push(0)
            this._OpTime = 0
            r = this.attributeTweens._OpTime
            if null == r:
                (r = new TweenFloat()).doOnUpdate():
                    this._OpTime = r.value
                this.attributeTweens._OpTime = r
            r.tween(this._OpTime, 2355, Easing.quadOut, 2000)
            for index2 in range(180):
                this._GenINFO[223][index2] = 0
                if save.Research[14][index2] >= 0:
                    this._GenINFO[231][index2] = randomInt(0, floor(max(5, JellyOperation("MainAtkCD", save.Research[14][index2], 0)
                      - 1)))
                else:
                    this._GenINFO[231][index2] = 0
                this._GenINFO[232][index2] = randomInt(0, 140)
            moveImageTo(this._UIinventory17[88], -135, 0, 0.5, Easing.quadOut)
            JellyOperation("CanLvUpUnits", 0, 0)
    if this._GenINFO[225] >= 0
        and IsXYmouseWithinBounds(172, 832, 63, 427) == 1
        and IsXYmouseWithinBounds(425, 579, 168, 322) == 0:
        this._DN1 = round(
            floor((getMouseX() - 170) / 37) + 18
            * floor((getMouseY() - 61) / 37)
        )
        this._DN7 = 1
        this._DL1 = str(CustomLists.Research[49 = JellyCellShapes][floor(this._GenINFO[225])]).split(",")
        for n in range(len(this._DL1)):
            if JellyOperation("SlotUnlocked", round(this._DN1 + this._DL1[n]), 0) == 0:
                this._DN7 = 0
            if round(this._DN1 + this._DL1[n]) < 0
                or round(this._DN1 + this._DL1[n]) > 179:
                this._DN7 = 0
            if str(round(this._DN1 + this._DL1[n])) in "61 62 63 64 79 80 81 82 97 98 99 100 115 116 117 118".split(" "):
                this._DN7 = 0
            if this._DL1[n] > -3
                and this._DL1[n] < 3
                and (this._DN1 % 18 + this._DL1[n] % 18 < 0 or this._DN1 % 18 + this._DL1[n] % 18 > 17):
                this._DN7 = 0
        if this._DN7 == 1:
            save.Research[14][floor(this._DN1)] = this._GenINFO[225]
            this._DL1 = str(CustomLists.Research[49 = JellyCellShapes][floor(this._GenINFO[225])]).split(",")
            for index3 in range(len(this._DL1)):
                this._DRI = index3
                for index4 in range(180):
                    this._DRI2 = index4
                    if save.Research[14][floor(this._DRI2)] >= 0
                        and this._DRI2 != this._DN1:
                        this._DL2 = str(CustomLists.Research[49 = JellyCellShapes][floor(save.Research[14][floor(this._DRI2)])]).split(",")
                        for index5 in range(len(this._DL2)):
                            if round(this._DRI2 + this._DL2[index5]) == round(this._DN1 + this._DL1[floor(this._DRI)]):
                                save.Research[14][floor(this._DRI2)] = -1
            this._TRIGGEREDtext = "i"
            this._customEvent_JellyStuff()
    if this._GenINFO[226] >= 0
        and IsXYmouseWithinBounds(172, 832, 63, 427) == 1
        and IsXYmouseWithinBounds(425, 579, 168, 322) == 0:
        this._DN1 = round(
            floor((getMouseX() - 170) / 37) + 18
            * floor((getMouseY() - 61) / 37)
        )
        if this._DN1 != this._GenINFO[226]:
            this._DN7 = 1
            this._DL1 = str(CustomLists.Research[49 = JellyCellShapes][floor(save.Research[14][floor(this._GenINFO[226])])]).split(",")
            for n in range(len(this._DL1)):
                if JellyOperation("SlotUnlocked", round(this._DN1 + this._DL1[n]), 0) == 0:
                    this._DN7 = 0
                if round(this._DN1 + this._DL1[n]) < 0
                    or round(this._DN1 + this._DL1[n]) > 179:
                    this._DN7 = 0
                if str(round(this._DN1 + this._DL1[n])) in "61 62 63 64 79 80 81 82 97 98 99 100 115 116 117 118".split(" "):
                    this._DN7 = 0
                if this._DL1[n] > -3
                    and this._DL1[n] < 3
                    and (this._DN1 % 18 + this._DL1[n] % 18 < 0 or this._DN1 % 18 + this._DL1[n] % 18 > 17):
                    this._DN7 = 0
            if this._DN7 == 1:
                save.Research[14][floor(this._DN1)] = save.Research[14][floor(this._GenINFO[226])]
                this._DL1 = str(CustomLists.Research[49 = JellyCellShapes][floor(save.Research[14][floor(this._GenINFO[226])])]).split(",")
                for index6 in range(len(this._DL1)):
                    this._DRI = index6
                    for index7 in range(180):
                        this._DRI2 = index7
                        if save.Research[14][floor(this._DRI2)] >= 0
                            and this._DRI2 != this._DN1:
                            this._DL2 = str(CustomLists.Research[49 = JellyCellShapes][floor(save.Research[14][floor(this._DRI2)])]).split(",")
                            for index8 in range(len(this._DL2)):
                                if round(this._DRI2 + this._DL2[index8]) == round(this._DN1 + this._DL1[floor(this._DRI)]):
                                    save.Research[14][floor(this._DRI2)] = -1
                save.Research[14][floor(this._GenINFO[226])] = -1
                this._TRIGGEREDtext = "i"
                this._customEvent_JellyStuff()
    if this._GenINFO[212] == 1:
        this._TRIGGEREDtext = "k"
        this._customEvent_JellyStuff()
        this._TRIGGEREDtext = "g"
        this._customEvent_JellyStuff()
    this._GenINFO[213] = 0
    this._GenINFO[225] = -1
    this._GenINFO[226] = -1
    this._GenINFO[230] = 0
    if this._UIinventory17On[97] == 1:
        removeImage(this._UIinventory17[97])
        this._UIinventory17On[97] = 0
        for index9 in range(180):
            this._UIinventory17[98][index9].set_alpha(1)
```

**Uses:** `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `JellyOperation`, `_customEvent_JellyStuff`, `doOnUpdate`, `push`, `set_alpha`, `split`, `tween`  
**Reads:** `CustomLists`, `DNSM`, `MenuType2`, `Research`  

### _event_2

**Inputs:** `graphics`, `t`, `i`

**Tables:** `Occurrences[*][0]`, `Occurrences[*][1]`, `Occurrences[*][7]`, `ResGridSquares[*][0]`, `ResGridSquares[*][5]`, `Research[3][*]`, `Research[5][*]`, `Research[6][*]`, `Research[7][*]`, `Research[8][*]`

```python
Occurrences_entry2 = CustomLists.Occurrences[floor(this._GenINFO[2])][1]
Occurrences_entry = str(CustomLists.Occurrences[floor(this._GenINFO[2])][0])
if this.wrapper.enabled and save.MenuType2 == 96:
    if save.OptionsListAccount[512] < 3:
        if save.OptionsListAccount[512] == 0:
            graphics.setFont(getFont(746))
            graphics.drawString("Ö", 148, 110)
        elif save.OptionsListAccount[512] == 1:
            graphics.setFont(getFont(746))
            graphics.drawString("Ï", 148, 110)
        elif save.OptionsListAccount[512] == 2:
            graphics.setFont(getFont(746))
            graphics.drawString("替", 141, 23)
    if this._GenINFO[1] >= 0:
        graphics.setFont(getFont(746))
        this._DN1 = 0
        getFont(746).set_letterSpacing(floor(this._DN1))
        graphics.drawString("[", 22, 392)
        this._DT1 = save.Number2Letter[round(27
          + round(this._GenINFO[1] - 20 * floor(this._GenINFO[1] / 20)))]
          + str(round(12 - floor(this._GenINFO[1] / 20)))
        while graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 54:
            this._DN1 -= 1
            getFont(746).set_letterSpacing(floor(this._DN1))
        graphics.drawString(
            this._DT1,
            round(52 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 399
        )
        getFont(746).set_letterSpacing(0)
        graphics.setFont(getFont(746))
        graphics.drawString("}", 95, 389)
        graphics.setFont(getFont(472))
        this._DT1 = str(CustomLists.ResGridSquares[floor(this._GenINFO[1])][0])
        graphics.drawString(
            this._DT1,
            round(297 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 393
        )
        this._DT1 = str(CustomLists.ResGridSquares[floor(this._GenINFO[1])][5])
        this._DN1 = round(100 * ResearchStuff("Grid_Bonus", this._GenINFO[1], 0)) / 100
        this._DT1 = if this._DN1 > 100
            then StringTools.replace(this._DT1, "{", str(CommaNotation(this._DN1)))
            else StringTools.replace(this._DT1, "{", str(NotateNumber(this._DN1, "Small")))
        this._DT1 = StringTools.replace(this._DT1, "}", StringTools.replace(str(NotateNumber(1 + this._DN1 / 100, "MultiplierInfo")), "#", ""))
        this._DT1 = StringTools.replace(
            this._DT1, "$",
            str(CommaNotation(ResearchStuff("Grid_Bonus", this._GenINFO[1], 2)))
        )
        this._DT1 = StringTools.replace(
            this._DT1, "^",
            StringTools.replace(
                str(NotateNumber(1 + ResearchStuff("Grid_Bonus", this._GenINFO[1], 2)
                  / 100, "MultiplierInfo")), "#", ""
            )
        )
        this._DT1 = StringTools.replace(this._DT1, "&", str(floor(10000
          * (1 - 1 / (1 + save.OptionsListAccount[499] / 100)))
          / 100))
        this._DT1 = StringTools.replace(this._DT1, "|", str(round(ResearchStuff("Grid_Bonus", this._GenINFO[1], 1))))
        if this._GenINFO[1] == 173:
            if Companions(0 = King Doot) == 1:
                this._DT1 = StringTools.replace(this._DT1, "<", "Arctis_nods_in_approval..._all_Research_Grid_bonuses_are_1.05x_higher")
            else:
                this._DT1 = StringTools.replace(this._DT1, "<", "You_are_now_permanently_linked_to_Arctis_on_all_characters.")
        this._DL1 = []
        this._DL1.push(387)
        this._DL1.push(0)
        this._DL1.push("")
        this._Fonto = getFont(109)
        this._DL1.push(this._Fonto)
        this._DL2 = linesofText(this._DT1, this._DL1)
        graphics.setFont(this._Fonto)
        for index in range(len(this._DL2)):
            graphics.drawString(
                str(this._DL2[index]),
                round(297 + -graphics.font.getTextWidth(str(this._DL2[index]))
                  / Engine.SCALE / 2), round(424
                  + 15 * index - 7.5 * (len(this._DL2) - 1))
            )
        graphics.setFont(getFont(746))
        graphics.drawString("]", 510, 388)
        this._DN1 = save.Research[0][floor(this._GenINFO[1])]
        this._DN2 = ResearchStuff("Grid_MaxLV", this._GenINFO[1], 0)
        this._DT1 = "钥@" + this._DN1 + "]" + this._DN2
        if this._DN1 == this._DN2:
            graphics.setFont(getFont(324))
        elif this._DN1 > 0:
            graphics.setFont(getFont(323))
        else:
            graphics.setFont(getFont(319))
        graphics.drawString(
            this._DT1,
            round(555 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 393
        )
        graphics.setFont(getFont(746))
        if isMouseDown()
            and IsXYmouseWithinBounds(507, 602, 411, 448) == 1
            or ResearchStuff("Grid_CanWeUpgrade", this._GenINFO[1], 0) == 0:
            this._DT2 = ")"
        else:
            this._DT2 = "("
        graphics.drawString(this._DT2, 507, 411)
    elif this._GenINFO[0] == 1:
        if this._GenINFO[6] >= 0:
            if this._GenINFO[6] == 1:
                graphics.setFont(getFont(108))
            elif this._GenINFO[6] == 2:
                graphics.setFont(getFont(151))
            elif this._GenINFO[6] == 3:
                graphics.setFont(getFont(108))
            elif this._GenINFO[6] == 4:
                graphics.setFont(getFont(251))
            elif this._GenINFO[6] == 5:
                graphics.setFont(getFont(107))
            elif this._GenINFO[6] == 6:
                graphics.setFont(getFont(74))
            elif this._GenINFO[6] == 7:
                graphics.setFont(getFont(33))
            elif this._GenINFO[6] == 8:
                graphics.setFont(getFont(244))
            elif this._GenINFO[6] == 9:
                graphics.setFont(getFont(323))
            else:
                graphics.setFont(getFont(244))
            this._DT1 = str(CustomLists.Research[3][floor(this._GenINFO[6])])
            graphics.drawString(
                this._DT1,
                round(371 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 393
            )
            graphics.alpha = 0.6
            graphics.setFont(getFont(109))
            this._DT1 = "Located_at_("
              + save.Research[6][round(4 * this._GenINFO[6])]
              + "," + save.Research[6][round(1 + 4 * this._GenINFO[6])]
              + ")_with_a_" + (save.Research[6][round(2 + 4 * this._GenINFO[6])]
              - 360 * floor(save.Research[6][round(2 + 4 * this._GenINFO[6])] / 360))
              + "溝_rotation"
            graphics.drawString(
                this._DT1,
                round(371 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 409
            )
            graphics.alpha = 1
            graphics.setFont(getFont(472))
            this._DT1 = "Multiplies_Grid_Bonuses_by_" + StringTools.replace(
                str(NotateNumber(1 + CustomLists.Research[5 = Grid_Bonus][floor(this._GenINFO[6])]
                  / 100, "MultiplierInfo")), "#", ""
            ) + "x"
            graphics.drawString(
                this._DT1,
                round(371 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 427
            )
        else:
            graphics.setFont(getFont(472))
            this._DT1 = "SELECT_A_SHAPE"
            graphics.drawString(
                this._DT1,
                round(371 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 393
            )
            graphics.setFont(getFont(109))
            this._DT1 = "Drag_shapes_around_to_boost_your_grid_bonuses!"
            graphics.drawString(
                this._DT1,
                round(371 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 411
            )
            if IsXYmouseWithinBounds(258, 504, 428, 456) == 1 and isMouseDown():
                save.Research[7][1] = max(0, min(100, (getMouseX() - 300) / 1.54))
            graphics.setFont(getFont(746))
            graphics.drawString("?", 275, 435)
            graphics.drawString(
                "/",
                round(300 + 1.54 * save.Research[7][1]), 433
            )
    elif this._GenINFO[0] == 2:
        if this._GenINFO[17] >= 0:
            graphics.setFont(getFont(472))
            this._DT1 = "Posty_Note_福" + round(this._GenINFO[17] + 1)
            graphics.drawString(
                this._DT1,
                round(371 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 393
            )
            this._DT1 = str(CustomLists.Research[6][floor(this._GenINFO[17])])
            this._DL1 = []
            this._DL1.push(460)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            graphics.setFont(this._Fonto)
            for index2 in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[index2]),
                    round(371 + -graphics.font.getTextWidth(str(this._DL2[index2]))
                      / Engine.SCALE / 2), round(421
                      + 15 * index2 - 7.5 * (len(this._DL2) - 1))
                )
        else:
            graphics.setFont(getFont(472))
            this._DT1 = "POSTY_NOTES_COLLECTION"
            graphics.drawString(
                this._DT1,
                round(371 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 393
            )
            graphics.setFont(getFont(109))
            this._DT1 = "Click_a_Posty_Note_to_see_what_permanent_bonus_it_gives_you!"
            graphics.drawString(
                this._DT1,
                round(371 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 411
            )
            this._DT1 = "You'll_unlock_a_new_Posty_Note_at_Research_LV.@"
              + round(10 * floor(save.Lv0[20] / 10 + 1))
            graphics.drawString(
                this._DT1,
                round(371 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 427
            )
    else:
        graphics.setFont(getFont(746))
        graphics.drawString('"', 136, 389)
        graphics.setFont(getFont(109))
        this._DT1 = "Available_Points:" + ResearchStuff("Grid_PTSavailable", 0, 0)
        graphics.drawString(
            this._DT1,
            round(314 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 417
        )
        this._DN1 = round(1 + floor(save.Lv0[20] % 10 / 9))
        this._DT1 = if this._DN1 > 1
            then "You'll_get_+" + this._DN1
              + "_Points_when_you_reach_Research_LV._"
              + round(save.Lv0[20] + 1)
            else "You'll_get_+" + this._DN1
              + "_Point_when_you_reach_Research_LV._"
              + round(save.Lv0[20] + 1)
        graphics.drawString(
            this._DT1,
            round(314 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 438
        )
    getFont(651).set_letterSpacing(-1)
    if this._GenINFO[2] >= 0:
        if this._GenINFO[2] >= 1000:
            graphics.setFont(getFont(747))
            this._DT1 = str(CustomLists.Research[7][floor(save.Research[5][round(4
              * (this._GenINFO[2] - 1000)
              + 3)])])
            graphics.drawString(
                this._DT1,
                round(820 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 373
            )
            this._DT1 = str(CustomLists.Research[8][floor(save.Research[5][round(4
              * (this._GenINFO[2] - 1000)
              + 3)])])
            this._DT1 = StringTools.replace(this._DT1, "{", str(round(100
              * ResearchStuff("Kalei_MultiBase", 0, 0))))
            this._DL1 = []
            this._DL1.push(208)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(169)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            graphics.setFont(this._Fonto)
            for index3 in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[index3]),
                    round(820 + -graphics.font.getTextWidth(str(this._DL2[index3]))
                      / Engine.SCALE / 2), round(392
                      + 15 * index3 - 0 * (len(this._DL2) - 1))
                )
        else:
            graphics.setFont(getFont(747))
            this._DT1 = Occurrences_entry
            if not (save.Research[2][floor(this._GenINFO[2])] >= 1):
                this._DT1 = ""
                for index4 in range(len(Occurrences_entry)):
                    if "temp" == Occurrences_entry.charAt(index4):
                        this._DT1 += "temp"
                    else:
                        this._DT1 += "?"
            graphics.drawString(
                this._DT1,
                round(820 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 373
            )
            if save.Research[2][floor(this._GenINFO[2])] >= 1:
                if save.Lv0[20] >= Occurrences_entry2:
                    this._DN2 = 0
                    if ResearchStuff("CanWeLevelUpObservations", 0, 0) == 1:
                        this._DN3 = save.Research[3][floor(this._GenINFO[2])]
                        this._DN4 = ResearchStuff("ObservationInsightExpREQ", this._GenINFO[2], 0)
                        graphics.setFont(getFont(746))
                        graphics.drawString("*", 765, 388)
                        this._DN2 = round(save.Research[4][floor(this._GenINFO[2])] + 1)
                        this._DT1 = "149,148,148;152,116,99;116,187,207;204,167,93;77,115,239;202,47,225;225,47,47;44,151,69;255,138,195;255,137,46;118,104,121"
                        t = round(max(0, str(this._DT1.split(";")[floor(min(10, this._DN2))]).split(",")[0]
                          - 8 * max(0, this._DN2 - 10)))
                        i = floor(max(0, str(this._DT1.split(";")[floor(min(10, this._DN2))]).split(",")[1]
                          - 8 * max(0, this._DN2 - 10)))
                        n = floor(max(0, str(this._DT1.split(";")[floor(min(10, this._DN2))]).split(",")[2]
                          - 8 * max(0, this._DN2 - 10)))
                        if null == n:
                            n = 0
                        if null == i:
                            i = 0
                        if null == t:
                            t = 0
                        t = t << 16 | i << 8 | n
                        graphics.fillColor = if t < 0 then t + 16777216 else t
                        graphics.fillRect(766, 389, floor(178
                          * min(1, this._DN3 / this._DN4)), 28)
                        graphics.drawString("^", round(max(767, 762
                          + floor(178 * min(1, this._DN3 / this._DN4)))), 388)
                        graphics.drawString("&", 765, 388)
                        graphics.drawString(
                            "=",
                            round(857 - graphics.font.getTextWidth("=")
                              / Engine.SCALE / 2), 397
                        )
                        graphics.setFont(getFont(259))
                        this._DT1 = "接" + save.Research[4][floor(this._GenINFO[2])]
                        graphics.drawString(
                            this._DT1,
                            round(734 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), 386
                        )
                        graphics.setFont(getFont(169))
                        this._DT1 = if this._DN3 < 1000
                            then str(NotateNumber(this._DN3, "Small")) else if this._DN3 < 1000000
                            then str(CommaNotation(this._DN3))
                            else str(NotateNumber(this._DN3, "Big"))
                        graphics.drawString(
                            this._DT1,
                            round(734 - graphics.font.getTextWidth(this._DT1 + "桷")
                              / Engine.SCALE / 2), 407
                        )
                        graphics.drawString(
                            "桷",
                            round(
                                734
                                - graphics.font.getTextWidth(this._DT1 + "桷")
                                  / Engine.SCALE / 2
                                + graphics.font.getTextWidth(this._DT1) / Engine.SCALE
                            ), 405
                        )
                        graphics.setFont(getFont(108))
                        this._DN1 = ResearchStuff("ObservationInsightExpRate", this._GenINFO[2], 0)
                            * ResearchStuff("ResearchEXPmulti", 0, 0)
                        this._DT1 = "INSIGHT_RATE;@"
                        this._DT1 = if this._DN1 > 1000000000
                            then str(this._DT1) + NotateNumber(this._DN1, "Big")
                            else str(this._DT1) + CommaNotation(this._DN1)
                        graphics.drawString((this._DT1 += "]HR"), round(820
                          - graphics.font.getTextWidth(this._DT1 + "织")
                          / Engine.SCALE / 2), 440)
                        graphics.drawString(
                            "织",
                            round(
                                820
                                - graphics.font.getTextWidth(this._DT1 + "织")
                                  / Engine.SCALE / 2
                                + graphics.font.getTextWidth(this._DT1) / Engine.SCALE
                            ), 436
                        )
                        this._DN2 = 26
                else:
                    this._DN2 = 0
                    graphics.setFont(getFont(95))
                    graphics.drawString("援", 734, 419)
                    this._DT1 = "握" + Occurrences_entry2
                    graphics.drawString(
                        this._DT1,
                        round(835 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 417
                    )
                    this._DT1 = "提"
                    graphics.drawString(
                        this._DT1,
                        round(835 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 434
                    )
                graphics.setFont(getFont(651))
                this._DN1 = ResearchStuff("ResearchEXPrateObj", this._GenINFO[2], 0)
                    * ResearchStuff("ResearchEXPmulti", 0, 0)
                this._DT1 = "RESEARCH_RATE;@"
                this._DT1 = if this._DN1 > 1000000000
                    then str(this._DT1) + NotateNumber(this._DN1, "Big")
                    else str(this._DT1) + CommaNotation(this._DN1)
                graphics.drawString((this._DT1 += "_XP]HR"), round(820
                  - graphics.font.getTextWidth(this._DT1 + "Ÿ")
                  / Engine.SCALE / 2), round(394
                  + this._DN2))
                graphics.drawString(
                    "Ÿ",
                    round(820 - graphics.font.getTextWidth(this._DT1 + "Ÿ")
                      / Engine.SCALE / 2 + graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE), round(391
                      + this._DN2)
                )
            else:
                this._DT1 = str(CustomLists.Occurrences[floor(this._GenINFO[2])][7])
                this._DL1 = []
                this._DL1.push(208)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(169)
                this._DL1.push(this._Fonto)
                this._DL2 = linesofText(this._DT1, this._DL1)
                graphics.setFont(this._Fonto)
                for index5 in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[index5]),
                        round(820 + -graphics.font.getTextWidth(str(this._DL2[index5]))
                          / Engine.SCALE / 2), round(392
                          + 15 * index5 - 0 * (len(this._DL2) - 1))
                    )
                this._DT1 = "Will_require_Research_Lv.@"
                  + Occurrences_entry2 + "_to_study"
                this._DT2 = ""
                if save.Lv0[20] >= Occurrences_entry2:
                    this._DT2 = "掷"
                    graphics.drawString(
                        this._DT2,
                        round(
                            820
                            - graphics.font.getTextWidth(this._DT1 + this._DT2)
                              / Engine.SCALE / 2
                            + graphics.font.getTextWidth(this._DT1) / Engine.SCALE
                        ), 440
                    )
                graphics.drawString(
                    this._DT1,
                    round(820 - graphics.font.getTextWidth(this._DT1 + this._DT2)
                      / Engine.SCALE / 2), 443
                )
    else:
        graphics.setFont(getFont(746))
        this._DT1 = "+"
        graphics.drawString(
            this._DT1,
            round(792 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 373
        )
        graphics.setFont(getFont(651))
        this._DN1 = ResearchStuff("ResearchEXPrateTOT", 0, 0)
        this._DT1 = "Current_Research;temp"
        this._DT1 = if this._DN1 > 1000000000
            then str(this._DT1) + NotateNumber(this._DN1, "Big")
            else str(this._DT1) + CommaNotation(this._DN1)
        graphics.drawString((this._DT1 += "_XP]hr"), round(792
          - graphics.font.getTextWidth(this._DT1 + "Ÿ")
          / Engine.SCALE / 2), 398)
        graphics.drawString(
            "Ÿ",
            round(
                792
                - graphics.font.getTextWidth(this._DT1 + "Ÿ") / Engine.SCALE / 2
                + graphics.font.getTextWidth(this._DT1) / Engine.SCALE
            ), 395
        )
        graphics.setFont(getFont(169))
        this._DT1 = "You've_found_"
          + ResearchStuff("TotalOccurrencesFound", 0, 0)
          + "_Observation"
        if ResearchStuff("TotalOccurrencesFound", 0, 0) == 0:
            this._DT1 = "Go_to_Bored_Beans_map,_click_the_Sparkle!"
        elif ResearchStuff("TotalOccurrencesFound", 0, 0) == 1:
            this._DT1 += "!"
        else:
            this._DT1 += "s!"
        this._DN1 = 0
        for index6 in range(len(this._DT1)):
            graphics.drawString(
                this._DT1.charAt(index6),
                round(792 + this._DN1 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 423 - 3
                * Trigg("sin", -0.06 * index6, 1.3)
            )
            this._DN1 += graphics.font.getTextWidth(this._DT1.charAt(index6))
              / Engine.SCALE
        graphics.setFont(getFont(486))
        this._DT1 = "New_observations_unlocked_at_Research_LV._"
          + round(10 * floor(save.Lv0[20] / 10 + 1))
        graphics.drawString(
            this._DT1,
            round(792 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 443
        )
    getFont(651).set_letterSpacing(0)
    if ResearchStuff("Grid_CanWeUseButton", 0, 0) == 0:
        graphics.alpha = 100 * this._UIinventory17[9][0].get_alpha() / 100
        graphics.setFont(getFont(746))
        graphics.drawString("!", 21, 390)
        graphics.alpha = 1
    if ResearchStuff("Grid_CanWeUseButton", 1, 0) == 0:
        graphics.alpha = 100 * this._UIinventory17[9][1].get_alpha() / 100
        graphics.setFont(getFont(746))
        graphics.drawString("@", 75, 390)
        graphics.alpha = 1
    if this._GenINFO[0] == 1 or this._GenINFO[0] == 2:
        this._UIinventory17[10][0].set_alpha(1)
    else:
        this._UIinventory17[10][0].set_alpha(0)
    if this._GenINFO[6] >= 0:
        if ResearchStuff("CanRotateShapes", 0, 0) == 1:
            this._UIinventory17[10][1].set_alpha(1)
        if ResearchStuff("CanRotateShapes", 0, 0) == 1:
            this._UIinventory17[10][2].set_alpha(1)
    else:
        this._UIinventory17[10][1].set_alpha(0)
        this._UIinventory17[10][2].set_alpha(0)
```

**Uses:** `CommaNotation`, `Companions`, `IsXYmouseWithinBounds`, `NotateNumber`, `ResearchStuff`, `Trigg`, `charAt`, `drawString`, `fillRect`, `getTextWidth`, `get_alpha`, `linesofText`, `push`, `setFont`, `set_alpha`, `set_letterSpacing`, `split`  
**Reads:** `CustomLists`, `Lv0`, `MenuType2`, `Number2Letter`, `OptionsListAccount`, `Research`  

### _event_3

**Inputs:** `graphics`, `t`, `i`

**Tables:** `MineheadUPG`, `MineheadUPG[*][0]`, `MineheadUPG[*][1]`, `MineheadUPG[*][5]`, `Research[11][*]`, `Research[15][*]`, `Research[16][*]`, `Research[19][*]`, `Research[9][*]`

```python
Research_entry2 = save.Research[8][round(this._DRI + this._GenINFO[23])]
TotalTiles_entry = str(CustomLists.Research[9 = TotalTiles][floor(save.Research[8][2]
  + 1)])
MineheadUPG_entry = CustomLists.MineheadUPG[round(this._DRI + this._GenINFO[23])][1]
if this.wrapper.enabled and save.MenuType2 == 97:
    if this._GenINFO[28] == 0:
        graphics.setFont(getFont(746))
        graphics.drawString("및", 715, 21)
        if this._GenINFO[19] == 0:
            graphics.setFont(getFont(109))
            graphics.alpha = 0.6
            this._DT1 = "Mr._Minehead_proudly_presents_your_"
              + CustomLists.Research[15][floor(this._GenINFO[20])]
              + "_opponent,temp" + CustomLists.Research[16][floor(this._GenINFO[20])]
              + ":"
            graphics.drawString(
                this._DT1,
                round(430 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 152
            )
            graphics.alpha = 1
            graphics.setFont(getFont(336))
            this._DT1 = CommaNotation(Minehead("Mines_Opp", this._GenINFO[20], 0))
              + "_Depth_Charges"
            graphics.drawString(
                this._DT1,
                round(393 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 50)
                  / 2), 251
            )
            graphics.drawString(
                "褐",
                round(343 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 50)
                  / 2), 240
            )
            graphics.setFont(getFont(749))
            this._DN1 = Minehead("MaxHP_Opp", this._GenINFO[20], 0)
            this._DT1 = if this._DN1 < 100000000
                then str(CommaNotation(this._DN1))
                else str(NotateNumber(this._DN1, "Big"))
            graphics.drawString(
                (this._DT1 += ">"),
                round(375 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 32)
                  / 2), 282
            )
            graphics.drawString(
                "<",
                round(343 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 32)
                  / 2), 278
            )
            this._DT1 = str(CustomLists.Research[19][floor(this._GenINFO[20])])
            this._TRIGGEREDtext = "m" + this._GenINFO[20]
            this._customEvent_MineheadStuff()
            this._DL1 = []
            this._DL1.push(315)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(223)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            graphics.setFont(this._Fonto)
            this._DN1 = 999
            for index in range(len(this._DL2)):
                if round(389 - (graphics.font.getTextWidth(str(this._DL2[index])) / Engine.SCALE + 50) / 2) < this._DN1:
                    this._DN1 = round(389 - (graphics.font.getTextWidth(str(this._DL2[index]))
                      / Engine.SCALE + 50) / 2)
                graphics.drawString(
                    str(this._DL2[index]),
                    round(389 - (graphics.font.getTextWidth(str(this._DL2[index]))
                      / Engine.SCALE + 50) / 2), round(323
                      + 16 * index - 8 * (len(this._DL2)
                      - 1))
                )
            graphics.setFont(getFont(336))
            graphics.drawString("褓", round(this._DN1 - 50), 298)
            graphics.setFont(getFont(746))
            graphics.drawString("'", 157, 373)
            if save.Research[7][8] >= 1:
                this._DT1 = str(round(save.Research[7][8]))
                graphics.drawString(
                    this._DT1,
                    round(214 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 379
                )
            else:
                graphics.setFont(getFont(472))
                this._DT1 = "None!"
                graphics.drawString(
                    this._DT1,
                    round(214 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 386
                )
                graphics.setFont(getFont(109))
                this._DT1 = "Come_back_in_" + TimerDisplay(save.TimeAway.ShopRestock)
                graphics.drawString(this._DT1, 146, 404)
        if this._GenINFO[19] == 1:
            graphics.setFont(getFont(746))
            graphics.drawString("<", 722, 114)
            graphics.drawString(">", 722, 143)
            graphics.drawString(">", 722, 203)
            graphics.drawString(">", 722, 263)
            graphics.drawString(">", 722, 323)
            graphics.drawString(">", 722, 383)
            graphics.drawString(".", 722, 443)
            graphics.drawString(",", 724, round(this._GenINFO[22]))
            graphics.setFont(getFont(746))
            this._DL1 = ["137", "225", "348", "518"]
            graphics.drawString("賭", this._DL1[0], 115)
            graphics.drawString("質", this._DL1[1], 115)
            graphics.drawString("費", this._DL1[2], 115)
            this._DT1 = "貸"
            this._DN2 = 0
            for n in range(len(CustomLists.MineheadUPG)):
                if save.Lv0[20] >= Minehead("UpgLvREQ", n, 0)
                    and Minehead("CanWeBuyUpg", n, 0) == 1:
                    this._DT1 = "貴"
                    this._DN2 = round(this._DN2 + 1)
            graphics.drawString(this._DT1, this._DL1[3], 115)
            graphics.setFont(getFont(472))
            graphics.drawString(
                Minehead("MaxHP_You", 0, 0) + "_Lives", round(this._DL1[0] + 24), 122
            )
            this._DN1 = Minehead("CurrencyGain", 0, 0)
            this._DT1 = str(CommaNotation(this._DN1))
            if this._DN1 > 100000000:
                this._DT1 = str(NotateNumber(this._DN1, "Big"))
            graphics.drawString(this._DT1 + "/hr", round(this._DL1[1] + 24), 122)
            this._DN1 = Minehead("BaseDMG", 0, 0)
            this._DT1 = if this._DN1 < 100000000
                then str(CommaNotation(this._DN1))
                else str(NotateNumber(this._DN1, "Big"))
            graphics.drawString(this._DT1 + "_Base_DMG", round(this._DL1[2] + 29), 122)
            graphics.drawString(this._DN2
              + "_Available_Upgrades", round(this._DL1[3] + 24), 122)
            for n in range(6):
                this._DRI = n
                if save.Lv0[20] < Minehead("UpgLvREQ", round(this._GenINFO[23] + n), 0):
                    graphics.setFont(getFont(746))
                    graphics.drawString("\\", 325, round(141 + 52 * n))
                    graphics.setFont(getFont(651))
                    getFont(651).set_letterSpacing(-1)
                    this._DT1 = "RESEARCH_LV_"
                      + Minehead("UpgLvREQ", round(this._GenINFO[23] + n), 0)
                    graphics.drawString(
                        this._DT1,
                        round(448 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), round(153
                          + 52 * n)
                    )
                    this._DT1 = "REQUIRED"
                    graphics.drawString(
                        this._DT1,
                        round(448 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), round(167
                          + 52 * n)
                    )
                    getFont(651).set_letterSpacing(0)
                else:
                    this._DT1 = str(CustomLists.MineheadUPG[round(this._GenINFO[23]
                      + n)][5])
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(CommaNotation(Minehead("UpgradeQTY", round(this._GenINFO[23] + n), 0)))
                    )
                    this._DT1 = StringTools.replace(
                        this._DT1, "}",
                        StringTools.replace(
                            str(NotateNumber(1 + Minehead("UpgradeQTY", round(this._GenINFO[23] + n), 0)
                              / 100, "MultiplierInfo")), "#", ""
                        )
                    )
                    if round(this._GenINFO[23] + n) == 1:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            str(round(1 + (Minehead("UpgradeQTY", 1, 0)
                              + 1 + min(1, floor((Minehead("UpgradeQTY", 1, 0) + 1) / 9)))))
                        )
                        if save.Research[8][1] == 17:
                            this._DT1 = "Your_max_possible_number_is_19,_that's_the_MAXIMUM_max_number_there_is!!!"
                    if round(this._GenINFO[23] + n) == 2:
                        if save.Research[8][2] == 16:
                            this._DT1 = "Your_grid_is_12x6,_that's_a_full_grid_right_there!_Rock_on!"
                        else:
                            this._DT1 = StringTools.replace(
                                this._DT1, "$", "Expands_your_grid_to_"
                                  + StringTools.replace(TotalTiles_entry, ",", "x")
                                  + "_tiles,_that's_"
                                  + TotalTiles_entry.split(",")[0]
                                  * TotalTiles_entry.split(",")[1]
                                  + "_total_tiles!_Way_more_than_your_current_"
                                + StringTools.replace(
                                    str(CustomLists.Research[9 = TotalTiles][floor(save.Research[8][2])]), ",", "x"
                                ) + "_grid."
                            )
                    if round(this._GenINFO[23] + n) == 12:
                        this._DT1 = StringTools.replace(this._DT1, "$", "1.0 1.2 1.4 1.6 2 3 4 5 6 7 8 8 8 8".split(" ")[floor(Minehead("UpgradeQTY", 12, 0))]
                          + "x")
                        if Minehead("UpgradeQTY", 12, 0) == 0:
                            this._DT1 = "Unlocks_the_chance_to_reveal_Multiplier_Tiles_instead_of_boring_Number_Tiles!"
                    if round(this._GenINFO[23] + n) == 14:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            StringTools.replace(
                                str(NotateNumber(Minehead("BluecrownMulti", 0, 0), "MultiplierInfo")), "#", ""
                            ) + "x"
                        )
                    if round(this._GenINFO[23] + n) == 17:
                        this._DT1 = StringTools.replace(this._DT1, "$", "0 10 20 50 100 200 500 1000 2000 5000 10000".split(" ")[floor(Minehead("UpgradeQTY", 17, 0))]
                          + "%")
                        if Minehead("UpgradeQTY", 17, 0) == 0:
                            this._DT1 = "Unlocks_the_chance_to_reveal_Additive_Tiles!"
                    if round(this._GenINFO[23] + n) == 23:
                        this._DT1 = StringTools.replace(this._DT1, "$", str(ceil(1
                          / Minehead("JackpotOdds", 0, 0))))
                        if Minehead("UpgradeQTY", 23, 0) == 0:
                            this._DT1 = "Unlocks_the_chance_to_reveal_JACKPOT_Tiles!_These_are_awesome!"
                    if round(this._GenINFO[23] + n) == 24:
                        this._DT1 = StringTools.replace(this._DT1, "$", str(ceil(Minehead("JackpotTiles", 0, 0))))
                    if round(this._GenINFO[23] + n) == 26:
                        this._DT1 = StringTools.replace(this._DT1, "$", str(round(10000
                          * (1 - 1 / (1 + Minehead("UpgradeQTY", 26, 0) / 100)))
                          / 100))
                    if round(this._GenINFO[23] + n) == 28:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$", "+"
                            + CommaNotation(Minehead("UpgradeQTY", round(this._GenINFO[23]
                              + n), 0)) + "%_Mine_Currency_per_POW_10_of_your_best_ever_hit,_so_+"
                            + NotateNumber(
                                Minehead("UpgradeQTY", 28, 0)
                                * getLOG(save.Research[7][6]), "Big"
                            ) + "%_total."
                        )
                    this._DL1 = []
                    this._DL1.push(315)
                    this._DL1.push(0)
                    this._DL1.push("")
                    this._Fonto = getFont(109)
                    this._DL1.push(this._Fonto)
                    this._DL2 = linesofText(this._DT1, this._DL1)
                    graphics.setFont(this._Fonto)
                    for index2 in range(len(this._DL2)):
                        graphics.drawString(str(this._DL2[index2]), 180, round(175
                          + 52 * this._DRI + 14 * index2
                          - 11 * (len(this._DL2) - 1)))
                    graphics.setFont(getFont(472))
                    this._DT1 = str(CustomLists.MineheadUPG[round(this._GenINFO[23]
                      + n)][0])
                    if "Numbahs" == this._DT1:
                        this._DN1 = round(
                            1
                            + Minehead("UpgradeQTY", 1, 0)
                            + min(1, floor(Minehead("UpgradeQTY", 1, 0) / 9))
                        )
                        if str(this._DN1) in "1 2 3 4 5 6 7 9 12 13 14 15 16 17 19".split(" "):
                            this._DT1 = "Numbas_(Current_max_is_a_" + this._DN1 + ")"
                        else:
                            this._DT1 = "Numbas_(Current_max_is_an_" + this._DN1 + ")"
                    graphics.drawString(this._DT1, 180, round(52
                      * n + -6 * (len(this._DL2) - 1)
                      + 153))
                    graphics.setFont(getFont(746))
                    if Minehead("CanWeBuyUpg", round(this._DRI + this._GenINFO[23]), 0) == 0
                        or isMouseDown()
                        and IsXYmouseWithinBounds(599, 697, 148 + 52 * this._DRI, 189 + 52 * this._DRI) == 1:
                        this._DT1 = "%"
                    else:
                        this._DT1 = "#"
                    graphics.drawString(this._DT1, 605, round(149 + 52 * n))
                    graphics.setFont(getFont(472))
                    this._DT1 = "Lv_" + Research_entry2
                    if MineheadUPG_entry < 999:
                        this._DT1 += "/" + MineheadUPG_entry
                        if Research_entry2 >= MineheadUPG_entry:
                            graphics.setFont(getFont(324))
                            this._DT1 = "MAX_LV"
                    graphics.drawString(
                        this._DT1,
                        round(550 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), round(152
                          + 52 * n + 11 * min(1, max(0, this._DT1.indexOf("MAX_LV")
                          + 1)))
                    )
                    if not (MineheadUPG_entry < 999
                        and Research_entry2 >= MineheadUPG_entry):
                        this._DN1 = save.Research[7][5]
                        this._DN2 = Minehead("UpgCost", round(this._DRI
                          + this._GenINFO[23]), 0)
                        this._Fonto = if this._DN1 < this._DN2
                            then getFont(315)
                            else getFont(109)
                        graphics.setFont(this._Fonto)
                        this._DT1 = NotateNumber(this._DN1, "Big")
                          + ("/" + NotateNumber(this._DN2, "Big"))
                        graphics.drawString(
                            this._DT1,
                            round(573 - (graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE + 23) / 2), round(174
                              + 52 * n)
                        )
                        graphics.setFont(getFont(472))
                        graphics.drawString(
                            "科",
                            round(550 - (this._Fonto.getTextWidth(this._DT1)
                              / Engine.SCALE + 23) / 2), round(169
                              + 52 * n)
                        )
        if this._GenINFO[19] == 2:
            graphics.alpha = (70 + 15 * Trigg("sin", 0, 1.3)) / 100
            graphics.setFont(getFont(223))
            this._DT1 = "You_have_beaten_" + save.Research[7][4] + "_opponent"
            if save.Research[7][4] != 1:
                this._DT1 += "s"
            graphics.drawString(
                this._DT1,
                round(432 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 115
            )
            graphics.alpha = 1
            if this._GenINFO[26] >= 0:
                graphics.setFont(getFont(746))
                this._DN1 = max(25, min(600, round(1
                  + 76 * (this._GenINFO[26] - 8 * floor(this._GenINFO[26] / 8)))))
                this._DN2 = round(28 + 80 * floor(this._GenINFO[26] / 8))
                graphics.drawString("{", round(this._DN1), round(this._DN2))
                graphics.setFont(getFont(336))
                graphics.drawString("脂", round(this._DN1 + 14), round(this._DN2 + 4))
                graphics.setFont(getFont(472))
                this._DT1 = str(CustomLists.Research[11][floor(Minehead("MineheadID", this._GenINFO[26], 0))])
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 + 166 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(this._DN2
                      + 12)
                )
                this._DT1 = str(CustomLists.Research[19][floor(this._GenINFO[26])])
                this._TRIGGEREDtext = "m" + this._GenINFO[26]
                this._customEvent_MineheadStuff()
                this._DL1 = []
                this._DL1.push(292)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(223)
                this._DL1.push(this._Fonto)
                this._DL2 = linesofText(this._DT1, this._DL1)
                graphics.setFont(this._Fonto)
                for index3 in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[index3]),
                        round(this._DN1 + 166 + -graphics.font.getTextWidth(str(this._DL2[index3]))
                          / Engine.SCALE / 2), round(this._DN2
                          + 40 + 15 * index3 - 0
                          * (len(this._DL2) - 1))
                    )
        graphics.alpha = max(0, 5 * (this._GenINFO[36] - 30)) / 100
        graphics.setFont(getFont(336))
        this._DN1 = save.Research[7][5]
        this._DT1 = if this._DN1 < 100000
            then str(CommaNotation(this._DN1))
            else str(NotateNumber(this._DN1, "Big"))
        graphics.drawString(
            "ß", round(-48 + this._GenINFO[36]),
            round(0 * Math.sin(0.01745329251994278 * this._GenINFO[37]) - 9 + 290)
        )
        this._DT2 = ""
        for n in range(len(this._DT1)):
            graphics.drawString(
                this._DT1.charAt(n),
                round(
                    8 + this._GenINFO[36]
                    + graphics.font.getTextWidth(this._DT2)
                      / Engine.SCALE - graphics.font.getTextWidth(this._DT1 + "ç")
                      / Engine.SCALE / 2
                    + graphics.font.getTextWidth("ç") / Engine.SCALE
                ),
                round(
                    3 * Trigg("sin", -0.04 * (n + 1), 1.3) + 290
                    + 0 * Math.sin(0.01745329251994278 * this._GenINFO[37])
                )
            )
            this._DT2 += this._DT1.charAt(n)
        graphics.drawString(
            "ç",
            round(8 + this._GenINFO[36]
              - graphics.font.getTextWidth(this._DT1 + "ç")
              / Engine.SCALE / 2),
            round(
                0 * Math.sin(0.01745329251994278 * this._GenINFO[37]) - 5 + 290
                + 3 * Trigg("sin", 0, 1.3)
            )
        )
        graphics.alpha = 1
    elif this._GenINFO[28] == 1:
        this._DN7 = (115 - 100 * this._UIinventory17[11].get_scaleX()) / 15 * -95
        graphics.setFont(getFont(746))
        for n in range(floor(Minehead("MaxHP_You", 0, 0))):
            if this._GenINFO[43] > n:
                this._DT1 = "脆"
            elif this._GenINFO[30] > n:
                this._DT1 = "著"
            else:
                this._DT1 = "蒂"
            graphics.drawString(this._DT1, round(13
              + floor(2 * n / 5) % 2 * 18
              + 36 * (n - 5 * floor(n / 5)
              - 3 * floor((n - 5 * floor(n / 5)) / 3))), round(299
              - 27 * floor(2 * n / 5)))
        for n in range(floor(Minehead("GoldTilesTotal", 0, 0))):
            if this._GenINFO[38] > n:
                this._DT1 = "窮"
            else:
                this._DT1 = "窟"
            graphics.drawString(
                this._DT1,
                round(67 + 28 * (n - 4 * floor(n
                  / 4)) - 14 * max(0, min(4, Minehead("GoldTilesTotal", 0, 0)
                  - 4 * floor(n / 4)))),
                round(291 - 30 * floor(n / 4)
                  - 27 * floor((2 * Minehead("MaxHP_You", 0, 0) + 3) / 5))
            )
        if Minehead("InstaRevealsTotal", 0, 0) > 0:
            graphics.setFont(getFont(746))
            graphics.drawString("音", 180, 24)
            if this._GenINFO[45] == 1:
                this._DT1 = "羊"
            elif this._GenINFO[44] <= 0
                or isMouseDown()
                and IsXYmouseWithinBounds(130, 175, 23, 67) == 1:
                this._DT1 = "美"
            else:
                this._DT1 = "羨"
            graphics.drawString(this._DT1, 127, 20)
            graphics.setFont(getFont(251))
            this._DT1 = if this._GenINFO[45] == 1 then "BUTTON_BROKE" else this._GenINFO[44]
              + "_USES_LEFT"
            graphics.drawString(
                this._DT1,
                round(248 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 29
            )
        if Minehead("UpgradeQTY", 17, 0) > 0:
            graphics.setFont(getFont(746))
            graphics.drawString("音", 180, 48)
            graphics.setFont(getFont(244))
            this._DT1 = "+" + CommaNotation(this._GenINFO[39]) + "%_DMG"
            graphics.drawString(
                this._DT1,
                round(248 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 53
            )
        if Minehead("UpgradeQTY", 14, 0) > 0:
            graphics.setFont(getFont(746))
            graphics.drawString("音", round(636 + this._DN7), 48)
            graphics.setFont(getFont(108))
            this._DT1 = ""
            if this._GenINFO[49] > 0:
                this._DT1 += "球"
            else:
                this._DT1 += "珠"
            if this._GenINFO[49] > 1:
                this._DT1 += "球"
            else:
                this._DT1 += "珠"
            if this._GenINFO[49] > 2:
                this._DT1 += "球"
            else:
                this._DT1 += "珠"
            graphics.drawString(this._DT1, round(640 + this._DN7), 49)
            this._DT1 = StringTools.replace(
                str(NotateNumber(pow(Minehead("BluecrownMulti", 0, 0), this._GenINFO[50]), "MultiplierInfo")), "#", "千"
            )
            graphics.drawString(
                this._DT1,
                round(775 + this._DN7 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE), 52
            )
        if Minehead("UpgradeQTY", 20, 0) > 0:
            graphics.setFont(getFont(746))
            graphics.drawString("音", round(636 + this._DN7), 24)
            this._DT1 = if this._GenINFO[53] == 1 then "玲" else "率"
            graphics.drawString(this._DT1, round(783 + this._DN7), 21)
            graphics.setFont(getFont(151))
            this._DT1 = this._GenINFO[52] + "_FLAGS_LEFT"
            graphics.drawString(
                this._DT1,
                round(707 + this._DN7 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 29
            )
            if this._GenINFO[29] == 1:
                for index4 in range(floor(Minehead("TotalTiles", 0, 0))):
                    this._DRI = index4
                    if this._DRI in this._GenINFO[51]:
                        this._DT1 = if this._GenINFO[33][floor(this._DRI)] == 1 then "欲" else "歩"
                        graphics.drawString(
                            this._DT1,
                            round(Minehead("Tiles_XY", this._DRI, 0) - 2),
                            round(Minehead("Tiles_XY", this._DRI, 1) - 1)
                        )
                        this._DN1 = 0
                        if this._DRI % Minehead("Tiles_RowCol", 0, 0) != 0:
                            if this._GenINFO[32][round(this._DRI - 1)] == 0:
                                this._DN1 = round(this._DN1 + 1)
                            if this._DRI >= Minehead("Tiles_RowCol", 0, 0)
                                and this._GenINFO[32][round(this._DRI - (Minehead("Tiles_RowCol", 0, 0) + 1))] == 0:
                                this._DN1 = round(this._DN1 + 1)
                        if this._DRI % Minehead("Tiles_RowCol", 0, 0) != round(Minehead("Tiles_RowCol", 0, 0) - 1):
                            if this._GenINFO[32][round(this._DRI + 1)] == 0:
                                this._DN1 = round(this._DN1 + 1)
                            if this._DRI >= Minehead("Tiles_RowCol", 0, 0)
                                and this._GenINFO[32][round(this._DRI - Minehead("Tiles_RowCol", 0, 0) + 1)] == 0:
                                this._DN1 = round(this._DN1 + 1)
                        if this._DRI >= Minehead("Tiles_RowCol", 0, 0)
                            and this._GenINFO[32][round(this._DRI - Minehead("Tiles_RowCol", 0, 0))] == 0:
                            this._DN1 = round(this._DN1 + 1)
                        if this._DRI < round(Minehead("Tiles_RowCol", 0, 0) * (Minehead("Tiles_RowCol", 0, 0) - 1)):
                            if this._GenINFO[32][round(this._DRI + Minehead("Tiles_RowCol", 0, 0))] == 0:
                                this._DN1 = round(this._DN1 + 1)
                            if this._DRI % Minehead("Tiles_RowCol", 0, 0) != 0
                                and this._GenINFO[32][round(this._DRI + (Minehead("Tiles_RowCol", 0, 0) - 1))] == 0:
                                this._DN1 = round(this._DN1 + 1)
                            if this._DRI % Minehead("Tiles_RowCol", 0, 0) != round(Minehead("Tiles_RowCol", 0, 0) - 1)
                                and this._GenINFO[32][round(this._DRI + (Minehead("Tiles_RowCol", 0, 0) + 1))] == 0:
                                this._DN1 = round(this._DN1 + 1)
                        graphics.drawString(
                            str(round(this._DN1)), Minehead("Tiles_XY", this._DRI, 0)
                            + 47, Minehead("Tiles_XY", this._DRI, 1) + 46
                        )
        graphics.setFont(getFont(746))
        this._DT1 = "-"
        if 1 not in this._GenINFO[33]
            or this._GenINFO[29] != 1
            or isMouseDown()
            and IsXYmouseWithinBounds(528, 630, 22, 65) == 1:
            this._DT1 += "`"
        else:
            this._DT1 += "~"
        graphics.alpha = min(100, 10
          * (100 * this._UIinventory17[11].get_scaleX() - 105))
          / 100
        graphics.drawString(this._DT1, round(321 + this._DN7), 24)
        if save.Research[7][4] == 0:
            graphics.setFont(getFont(336))
            this._DT1 = "蓬"
            graphics.drawString(
                this._DT1,
                round(425 - graphics.font.getTextWidth("WAIT,_WHAT??")
                  / Engine.SCALE / 2 + this._DN7), 70
            )
            this._DT1 = "WAIT,_WHAT??"
            graphics.drawString(
                this._DT1,
                round(475 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2 + this._DN7), 83
            )
            graphics.setFont(getFont(472))
            this._DT1 = "What're_you_doing??_You_can't_just_make_MINESWEEPER!!??!"
            graphics.drawString(
                this._DT1,
                round(475 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2 + this._DN7), 123
            )
            graphics.setFont(getFont(109))
            this._DT1 = "That's_Trademarked_property_of_Microsoft,_originally_developed_by_Robert_Donner_and_Curt_Johnson!!"
            graphics.drawString(
                this._DT1,
                round(475 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2 + this._DN7), 140
            )
            this._DT1 = "Look..._thanks_for_helping_me_Research_new_content_and_all_that,_but_we_gotta_change_this_ASAP!"
            graphics.drawString(
                this._DT1,
                round(475 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2 + this._DN7), 160
            )
            graphics.setFont(getFont(472))
            this._DT1 = "Ok_ok,_how_about_this..._this_DOESN'T_play_like_Minesweeper..._no..."
            graphics.drawString(
                this._DT1,
                round(475 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2 + this._DN7), 367
            )
            graphics.setFont(getFont(109))
            this._DT1 = "Instead_of_numbers_signifying_nearby_mines,_they_simply_do_Damage_when_you_hit_the_ATTACK_Button."
            graphics.drawString(
                this._DT1,
                round(475 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2 + this._DN7), 388
            )
            this._DT1 = "You_need_to_balance_the_reward_of_more_Numbers,_with_the_risk_of_revealing_a_Mine_which_means_-1_life!"
            graphics.drawString(
                this._DT1,
                round(475 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2 + this._DN7), 405
            )
            this._DT1 = "Ok,_phew,_that_was_a_close_call..._I_think_we_are_in_the_clear._Have_fun_playing!"
            graphics.drawString(
                this._DT1,
                round(475 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2 + this._DN7), 436
            )
            if this._GenINFO[29] == 1:
                graphics.setFont(getFont(6))
                graphics.drawString(
                    "病",
                    round(8 * Trigg("sin", 0, 3) + 325 + this._DN7), 253
                )
                graphics.setFont(getFont(109))
                this._DT1 = "Click_the_tiles!"
                graphics.drawString(
                    this._DT1,
                    round(340 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2 + this._DN7), 292
                )
                if Minehead("CurrentOutgoingDMG", 0, 0) > 0.7:
                    graphics.setFont(getFont(6))
                    graphics.drawString(
                        "薄",
                        round(10 * Trigg("sin", 0, 4) + 645), 28
                    )
        graphics.setFont(getFont(749))
        this._DN1 = max(1, this._GenINFO[31])
        this._DT1 = if this._DN1 < 100000000
            then str(CommaNotation(ceil(this._DN1)))
            else str(NotateNumber(this._DN1, "Big"))
        this._DN1 = min(878, 960 - graphics.font.getTextWidth("<" + this._DT1)
          / Engine.SCALE / 2)
        this._DT1 += ">"
        graphics.setFont(getFont(336))
        graphics.drawString(
            "ß",
            round(this._DN1 - graphics.font.getTextWidth("ß") / Engine.SCALE / 2), 85
        )
        graphics.setFont(getFont(749))
        if this._GenINFO[31] > 0:
            graphics.drawString(
                this._DT1,
                round(
                    this._DN1
                    - graphics.font.getTextWidth("<" + this._DT1) / Engine.SCALE / 2
                    + graphics.font.getTextWidth("<") / Engine.SCALE
                ), 98
            )
            graphics.drawString(
                "<",
                round(this._DN1 - graphics.font.getTextWidth("<" + this._DT1)
                  / Engine.SCALE / 2), 94
            )
        graphics.alpha = 1
        graphics.setFont(getFont(336))
        this._DN1 = Minehead("CurrentOutgoingDMG", 0, 0)
        this._DT1 = if this._DN1 < 100000000
            then str(CommaNotation(this._DN1))
            else str(NotateNumber(this._DN1, "Big"))
        this._DT1 += "迫"
        this._DN3 = min(1, this._DN1 / Minehead("MaxHP_Opp", this._GenINFO[20], 0))
        this._DT2 = ""
        for n in range(len(this._DT1)):
            graphics.drawString(
                this._DT1.charAt(n),
                round(
                    435
                    + graphics.font.getTextWidth(this._DT2) / Engine.SCALE
                    - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2
                ),
                round(35 + 2 * Trigg("sin", -0.07 * (n + 1), 0.8 + 2 * this._DN3)
                  * this._DN3)
            )
            this._DT2 += this._DT1.charAt(n)
```

**Uses:** `CommaNotation`, `IsXYmouseWithinBounds`, `Minehead`, `NotateNumber`, `TimerDisplay`, `Trigg`, `_customEvent_MineheadStuff`, `charAt`, `drawString`, `getLOG`, `getTextWidth`, `get_scaleX`, `indexOf`, `linesofText`, `push`, `setFont`, `set_letterSpacing`, `split`  
**Reads:** `CustomLists`, `Lv0`, `MenuType2`, `Research`, `TimeAway`  

### _event_5

**Inputs:** `e`

**Tables:** `CompanionDB[*][3]`, `EvolvingBundles`

```python
if this.wrapper.enabled and save.MenuType2 == 98:
    e = 0
    while e < len(CustomLists.EvolvingBundles):
        e += 1
    if this._GenINFO[54] == 1:
        this._GenINFO[108] -= 0.1
        if this._GenINFO[108] < 0
            and FirebaseStorage.statusFinalsMatches(round(this._GenINFO[63]), 10) != 1:
            for index in range(11):
                if FirebaseStorage.statusFinalsMatches(round(this._GenINFO[63]), round(index)) < 0:
                    FirebaseStorage.fetchFinalsMatches(round(this._GenINFO[63]), round(index))
                    break
            this._GenINFO[108] = 8
    if this._GenINFO[54] == 2 and this._GenINFO[87] == 1:
        if this._GenINFO[90] % 10 == 1 and this._GenINFO[84] == -1:
            this._TRIGGEREDtext = "l"
            this._customEvent_TournyStuff()
        this._GenINFO[90] = round(this._GenINFO[90] - 1)
        for s in range(len(this._GenINFO[82])):
            if this._GenINFO[82][s][2] < 999:
                if round(this._GenINFO[82][s][2]) == round((this._GenINFO[91] - 30 - this._GenINFO[82][s][3]) / this._GenINFO[94]):
                    this._GenINFO[82][s][0].moveTo(this._GenINFO[91]
                      - 30, this._GenINFO[93]
                      + CustomLists.CompanionDB[floor(this._GenINFO[82][s][6])][3], round((this._GenINFO[91]
                      - 30 - this._GenINFO[82][s][3])
                      / this._GenINFO[94]) / 10, Easing.linear)
                    this._GenINFO[82][s][0].ActorEvents_1._LeashSize = 1
                if round(this._GenINFO[82][s][2]) == 0:
                    if this._GenINFO[82][s][5] == 1:
                        this._GenINFO[82][s][0].ActorEvents_1._LeashSize = 2
                        this._GenINFO[82][s][0].fadeTo(0, 3, Easing.expoIn)
                        this._GenINFO[82][s][0].moveBy(randomInt(-40, -25), (this._GenINFO[82][s][4]
                          - (this._GenINFO[93] - CustomLists.CompanionDB[floor(this._GenINFO[82][s][6])][3]))
                          / 3, 0.9, Easing.quadOut)
                        this._GenINFO[82][s][2] = 999999
                        this._GenINFO[82][s][1] = 1
                        this._DN7 = 1
                        this._GenINFO[88] = 1
                        this._TRIGGEREDtext = "k"
                        this._customEvent_TournyStuff()
                    else:
                        this._GenINFO[82][s][0].growTo(-1, 1, 0.5, Easing.linear)
                        this._GenINFO[82][s][0].moveTo(this._GenINFO[82][s][3], this._GenINFO[82][s][4], round((this._GenINFO[91]
                          - 30 - this._GenINFO[82][s][3])
                          / this._GenINFO[94]) / 10, Easing.linear)
                if round(this._GenINFO[82][s][2]) == -1 * round((this._GenINFO[91] - 30 - this._GenINFO[82][s][3]) / this._GenINFO[94]):
                    this._GenINFO[82][s][0].growTo(0.3, 0.3, 0, Easing.linear)
                    this._GenINFO[82][s][0].growTo(1, 1, 1.5, Easing.elasticOut)
                    this._GenINFO[82][s][0].ActorEvents_1._LeashSize = 0
                this._GenINFO[82][s][2] = round(this._GenINFO[82][s][2] - 1)
        for s in range(len(this._GenINFO[83])):
            if this._GenINFO[83][s][2] != 999:
                if round(this._GenINFO[83][s][2]) == round((this._GenINFO[83][s][3] - this._GenINFO[91]) / this._GenINFO[94]):
                    this._GenINFO[83][s][0].moveTo(this._GenINFO[91], this._GenINFO[93]
                      + CustomLists.CompanionDB[floor(this._GenINFO[83][s][6])][3], round((this._GenINFO[83][s][3]
                      - this._GenINFO[91]) / this._GenINFO[94])
                      / 10, Easing.linear)
                    this._GenINFO[83][s][0].ActorEvents_1._LeashSize = 1
                if round(this._GenINFO[83][s][2]) == 0:
                    if this._GenINFO[83][s][5] == 1:
                        this._GenINFO[83][s][0].ActorEvents_1._LeashSize = 2
                        this._GenINFO[83][s][0].fadeTo(0, 3, Easing.expoIn)
                        this._GenINFO[83][s][0].moveBy(randomInt(40, 25), (this._GenINFO[83][s][4]
                          - (this._GenINFO[93] - CustomLists.CompanionDB[floor(this._GenINFO[83][s][6])][3]))
                          / 3, 0.9, Easing.quadOut)
                        this._GenINFO[83][s][2] = 999999
                        this._GenINFO[83][s][1] = 1
                        this._GenINFO[89] = 1
                        this._DN7 = 2
                        this._TRIGGEREDtext = "k"
                        this._customEvent_TournyStuff()
                    else:
                        this._GenINFO[83][s][0].growTo(1, 1, 0.5, Easing.linear)
                        this._GenINFO[83][s][0].moveTo(this._GenINFO[83][s][3], this._GenINFO[83][s][4], round((this._GenINFO[83][s][3]
                          - this._GenINFO[91]) / this._GenINFO[94])
                          / 10, Easing.linear)
                if round(this._GenINFO[83][s][2]) == -1 * round((this._GenINFO[83][s][3] - this._GenINFO[91]) / this._GenINFO[94]):
                    this._GenINFO[83][s][0].growTo(-0.3, 0.3, 0, Easing.linear)
                    this._GenINFO[83][s][0].growTo(-1, 1, 1.5, Easing.elasticOut)
                    this._GenINFO[83][s][0].ActorEvents_1._LeashSize = 0
                this._GenINFO[83][s][2] = round(this._GenINFO[83][s][2] - 1)
```

**Uses:** `_customEvent_TournyStuff`, `fadeTo`, `growTo`, `moveBy`, `moveTo`  
**Reads:** `CustomLists`, `MenuType2`  

### _event_6

**Inputs:** `graphics`, `t`, `i`

**Tables:** `CompanionDB`, `CompanionDB[*][0]`, `CompanionDB[*][7]`, `TournyStuff[0][*]`, `TournyStuff[10][*]`, `TournyStuff[11][*]`, `TournyStuff[12][*]`, `TournyStuff[13][*]`, `TournyStuff[14][*]`, `TournyStuff[15][*]`, `TournyStuff[16][*]`, `TournyStuff[18][*]`, `TournyStuff[19][*]`, `TournyStuff[1][*]`, `TournyStuff[20][*]`, `TournyStuff[21][*]`, `TournyStuff[22][*]`, `TournyStuff[23][*]`, `TournyStuff[26][*]`, `TournyStuff[2][*]`, `TournyStuff[30][*]`, `TournyStuff[31][*]`, `TournyStuff[32][*]`, `TournyStuff[33][*]`, `TournyStuff[34][*]`, `TournyStuff[35][*]`, `TournyStuff[36][*]`, `TournyStuff[37][*]`, `TournyStuff[38][*]`, `TournyStuff[39][*]`, `TournyStuff[3][*]`, `TournyStuff[40][*]`, `TournyStuff[41][*]`, `TournyStuff[4][*]`, `TournyStuff[5][*]`, `TournyStuff[6][*]`, `TournyStuff[7][*]`, `TournyStuff[8][*]`, `TournyStuff[9][*]`

```python
TournyStuff_entry5 = CustomLists.TournyStuff[13][floor(this._GenINFO[63])]
TournyStuff_entry4 = str(CustomLists.TournyStuff[8][floor(this._GenINFO[63])])
TournyStuff_entry3 = str(CustomLists.TournyStuff[12][floor(this._GenINFO[63])])
TournyStuff_entry2 = str(CustomLists.TournyStuff[31][floor(this._GenINFO[63])])
TournyStuff_entry = str(CustomLists.TournyStuff[32][floor(this._GenINFO[63])])
if this.wrapper.enabled and save.MenuType2 == 98 and this._UIinventory17On[34] == 1:
    GlobalTime_value = FirebaseStorage.getServerVarLoad("tgt_EoS")
      - save.TimeAway.GlobalTime
    value = FirebaseStorage.statusAllPlayerMatches() == 1
    if this._GenINFO[54] != 1:
        graphics.setFont(getFont(80))
        if GlobalTime_value < 60 and GlobalTime_value > -86400:
            this._DT1 = "绘"
        else:
            this._DT1 = "競" + FirebaseStorage.getServerVarLoadString("tgt_season")
        graphics.drawString(
            this._DT1,
            round(481 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 3
        )
    if this._GenINFO[54] == 0:
        graphics.setFont(getFont(80))
        this._DT1 = max(1, floor(GlobalTime_value / 86400)) + "_蔵"
        if floor(GlobalTime_value / 86400) < -1:
            this._DT1 = "稳"
        elif floor(GlobalTime_value / 86400) < 1:
            this._DT1 = "感"
        graphics.drawString(
            this._DT1,
            round(39 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 68
        )
        graphics.setFont(getFont(750))
        graphics.drawString("验", 0, 395)
        this._DT1 = if this._GenINFO[181] == 0
            then str(CustomLists.TournyStuff[35][floor(this._GenINFO[63])])
            else str(CustomLists.TournyStuff[36][floor(this._GenINFO[63])])
        graphics.drawString(this._DT1, 165, 434)
        if this._GenINFO[181] == 0:
            graphics.setFont(getFont(750))
            graphics.drawString(
                "散",
                round(890 - graphics.font.getTextWidth("散") / Engine.SCALE / 2), 67
            )
        graphics.setFont(getFont(750))
        graphics.drawString("=", 926, 12)
        graphics.setFont(getFont(750))
        if this._GenINFO[63] > 0:
            graphics.drawString(
                str(CustomLists.TournyStuff[11][floor(this._GenINFO[63])]), 32, 94
            )
        if this._GenINFO[63] < round(this._GenINFO[75] - 1):
            graphics.drawString(
                str(CustomLists.TournyStuff[10][floor(this._GenINFO[63])]), 367, 94
            )
        if this._GenINFO[181] == 0
            and value
            and this._GenINFO[63] == this._GenINFO[76]
            and save.OptionsListAccount[493] != FirebaseStorage.getPlayerMatchDay():
            this._DT1 = TournyStuff_entry4
            graphics.drawString(
                this._DT1,
                round(212 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 134
            )
        elif this._GenINFO[181] == 1
            and FirebaseStorage.statusPlayerRaid() == 1
            and this._GenINFO[63] == FirebaseStorage.getPlayerRaidDifficulty()
            and save.OptionsListAccount[610] != FirebaseStorage.getPlayerRaidDay():
            this._DT1 = str(CustomLists.TournyStuff[40][floor(this._GenINFO[63])])
            graphics.drawString(
                this._DT1,
                round(212 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 134
            )
        elif this._GenINFO[181] == 0
            and this._GenINFO[63] == this._GenINFO[76]
            and FirebaseStorage.isRegisteredForCurrentTournament() == 0
            and FirebaseStorage.isTournamentRegisterationClosed() == 0:
            graphics.drawString(
                str(CustomLists.TournyStuff[6][floor(this._GenINFO[63])]), 75, 133
            )
            if isMouseDown() and IsXYmouseWithinBounds(238, 351, 134, 175) == 1:
                graphics.drawString(
                    str(CustomLists.TournyStuff[2][floor(this._GenINFO[63])]), 239, 131
                )
            else:
                graphics.drawString(
                    str(CustomLists.TournyStuff[1][floor(this._GenINFO[63])]), 239, 131
                )
            graphics.setFont(getFont(109))
            this._DN1 = 14400
            this._DN2 = save.TimeAway.GlobalTime
            this._DT1 = str(TimerDisplay(86400
              * floor((this._DN1 + this._DN2) / 86400)
              + 86400 - (this._DN1 + this._DN2)))
            if this._GenINFO[117] == 1:
                this._DT1 = "Registering,_Please_Wait"
                t = 0
                while t < floor(3.5 * abs(Trigg("sin", 0, 1))):
                    t += 1
                    this._DT1 += "."
            graphics.drawString(
                this._DT1,
                round(156 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 152
            )
        elif this._GenINFO[181] == 1
            and FirebaseStorage.isRegisteredForCurrentRaid() == 0
            and FirebaseStorage.isRaidRegisterationClosed() == 0:
            graphics.drawString(
                str(CustomLists.TournyStuff[37][floor(this._GenINFO[63])]), 75, 133
            )
            if this._GenINFO[63] <= FirebaseStorage.getHighestUnlockedRaid():
                if isMouseDown() and IsXYmouseWithinBounds(238, 351, 134, 175) == 1:
                    graphics.drawString(
                        str(CustomLists.TournyStuff[2][floor(this._GenINFO[63])]), 239, 131
                    )
                else:
                    graphics.drawString(
                        str(CustomLists.TournyStuff[1][floor(this._GenINFO[63])]), 239, 131
                    )
            else:
                graphics.drawString("卵", 239, 131)
            graphics.setFont(getFont(109))
            this._DN1 = 18000
            this._DN2 = save.TimeAway.GlobalTime
            this._DT1 = str(TimerDisplay(86400
              * floor((this._DN1 + this._DN2) / 86400)
              + 86400 - (this._DN1 + this._DN2)))
            if this._GenINFO[191] == 1:
                this._DT1 = "Registering,_Please_Wait"
                t = 0
                while t < floor(3.5 * abs(Trigg("sin", 0, 1))):
                    t += 1
                    this._DT1 += "."
            graphics.drawString(
                this._DT1,
                round(156 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 152
            )
        elif this._GenINFO[181] == 1:
            if FirebaseStorage.getPlayerRaidDifficulty() == this._GenINFO[63]:
                graphics.drawString(
                    str(CustomLists.TournyStuff[38][floor(this._GenINFO[63])]), 46, 138
                )
                this._DN3 = 217
            else:
                this._DN3 = 133
            graphics.drawString(
                str(CustomLists.TournyStuff[37][floor(this._GenINFO[63])]), this._DN3, 133
            )
            graphics.setFont(getFont(109))
            this._DN1 = 18000
            this._DN2 = save.TimeAway.GlobalTime
            this._DT1 = str(TimerDisplay(86400
              * floor((this._DN1 + this._DN2) / 86400)
              + 86400 - (this._DN1 + this._DN2)))
            graphics.drawString(
                this._DT1,
                round(this._DN3 + 81 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 152
            )
        else:
            if FirebaseStorage.getTournamentDay() != 0:
                if FirebaseStorage.isTournamentRegisterationClosed() == 1:
                    this._DT1 = str(CustomLists.TournyStuff[30][floor(this._GenINFO[63])])
                    graphics.drawString(
                        this._DT1,
                        round(115 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 138
                    )
                    graphics.alpha = max(0, min(100, round(100
                      * pow(abs(Trigg("sin", 0, 3)), 1.5))))
                      / 100
                    graphics.drawString(TournyStuff_entry, 20, 136)
                    graphics.alpha = max(0, min(100, round(100
                      * pow(abs(Trigg("sin", 0.03, 3)), 1.5))))
                      / 100
                    graphics.drawString(TournyStuff_entry, 26, 136)
                    graphics.alpha = max(0, min(100, round(100
                      * pow(abs(Trigg("sin", 0.06, 3)), 1.5))))
                      / 100
                    graphics.drawString(TournyStuff_entry, 32, 136)
                    graphics.alpha = max(0, min(100, round(100
                      * pow(abs(Trigg("sin", 0, 3)), 1.5))))
                      / 100
                    graphics.drawString(TournyStuff_entry2, 193, 136)
                    graphics.alpha = max(0, min(100, round(100
                      * pow(abs(Trigg("sin", 0.03, 3)), 1.5))))
                      / 100
                    graphics.drawString(TournyStuff_entry2, 187, 136)
                    graphics.alpha = max(0, min(100, round(100
                      * pow(abs(Trigg("sin", 0.06, 3)), 1.5))))
                      / 100
                    graphics.drawString(TournyStuff_entry2, 181, 136)
                    graphics.alpha = 1
                else:
                    graphics.drawString(
                        str(CustomLists.TournyStuff[7][floor(this._GenINFO[63])]), 38, 138
                    )
            graphics.drawString(
                str(CustomLists.TournyStuff[6][floor(this._GenINFO[63])]), 217, 133
            )
            graphics.setFont(getFont(109))
            this._DN1 = 14400
            this._DN2 = save.TimeAway.GlobalTime
            this._DT1 = str(TimerDisplay(86400
              * floor((this._DN1 + this._DN2) / 86400)
              + 86400 - (this._DN1 + this._DN2)))
            graphics.drawString(
                this._DT1,
                round(298 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 152
            )
        graphics.setFont(getFont(750))
        this._DT1 = str(CustomLists.TournyStuff[23][floor(this._GenINFO[63])])
        graphics.drawString(
            this._DT1,
            round(212 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 172
        )
        if this._GenINFO[181] == 1:
            if round(FirebaseStorage.statusRaidLeaderboard(round(this._GenINFO[63]))) == 1
                or round(FirebaseStorage.statusRaidLeaderboard(round(this._GenINFO[63]))) == -2:
                if FirebaseStorage.isRaidRegisterationClosed():
                    graphics.setFont(getFont(472))
                    this._DT1 = "Raid_is_ongoing,_come_back_soon!"
                    graphics.drawString(
                        this._DT1,
                        round(201 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 210
                    )
                elif len(FirebaseStorage.getRaidLeaderboard(round(this._GenINFO[63]))) == 0:
                    graphics.setFont(getFont(472))
                    this._DT1 = "No_results_yet,_come_back_once"
                    graphics.drawString(
                        this._DT1,
                        round(201 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 210
                    )
                    this._DT1 = "the_next_Raid_is_over!"
                    graphics.drawString(
                        this._DT1,
                        round(201 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 231
                    )
                else:
                    for index in range(8):
                        this._DRI = this._GenINFO[70] + index
                        if this._DRI < len(FirebaseStorage.getRaidLeaderboard(round(this._GenINFO[63]))):
                            graphics.setFont(getFont(750))
                            graphics.drawString(TournyStuff_entry3, 21, round(194
                              + 26 * index))
                            graphics.drawString(
                                str(CustomLists.TournyStuff[9][floor(this._GenINFO[63])]), 27, round(199
                                  + 26 * index)
                            )
                            this._Fonto = getFont(109)
                            if this._DRI < 3:
                                this._DT1 = "______"
                                graphics.drawString(str(["!", "@", "#"][floor(this._DRI)]), 53, round(190
                                  + 26 * index))
                                this._Fonto = getFont(472)
                            else:
                                this._DT1 = if this._DRI < 10 then "1st 2nd 3rd 4th 5th 6th 7th 8th 9th 10th".split(" ")[floor(this._DRI)]
                                  + "temp-temp" else round(1 + this._DRI)
                                  + "._"
                            this._DT2 = str(FirebaseStorage.getRaidLeaderboard(round(this._GenINFO[63]))[floor(this._DRI)][0])
                            if this._DT2 == this._GenINFO[57]:
                                graphics.drawString(
                                    str(CustomLists.TournyStuff[16][floor(this._GenINFO[63])]), 20, round(193
                                      + 26 * index)
                                )
                            this._DT1 += this._DT2
                            if this._DRI < 3:
                                graphics.drawString(
                                    str(["$", "%", "^"][floor(this._DRI)]),
                                    round(58 + this._Fonto.getTextWidth(this._DT1)
                                      / Engine.SCALE), round(196
                                      + 26 * index)
                                )
                            graphics.setFont(this._Fonto)
                            graphics.drawString(this._DT1, 55, round(201 + 26 * index))
                            this._DT1 = round(FirebaseStorage.getRaidLeaderboard(round(this._GenINFO[63]))[floor(this._DRI)][1])
                              + "_Pets_Survived"
                            graphics.drawString(
                                this._DT1,
                                round(369 - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE), round(201
                                  + 26 * index)
                            )
            else:
                graphics.setFont(getFont(750))
                graphics.drawString(TournyStuff_entry3, 21, 194)
                graphics.setFont(getFont(472))
                this._DT1 = "Loading_data"
                t = 0
                while t < floor(3.5 * abs(Trigg("sin", 0, 1))):
                    t += 1
                    this._DT1 += "."
                graphics.drawString(
                    this._DT1,
                    round(201 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 200
                )
        elif round(FirebaseStorage.statusTournamentLeaderboard(round(this._GenINFO[63]))) == 1
            or round(FirebaseStorage.statusTournamentLeaderboard(round(this._GenINFO[63]))) == -2:
            if FirebaseStorage.isTournamentRegisterationClosed():
                graphics.setFont(getFont(472))
                this._DT1 = "Tournament_is_ongoing,_come_back_soon!"
                graphics.drawString(
                    this._DT1,
                    round(201 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 210
                )
            elif len(FirebaseStorage.getTournamentLeaderboard(round(this._GenINFO[63]))) == 0:
                graphics.setFont(getFont(472))
                this._DT1 = "No_results_yet,_come_back_once"
                graphics.drawString(
                    this._DT1,
                    round(201 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 210
                )
                this._DT1 = "the_next_Tournament_is_over!"
                graphics.drawString(
                    this._DT1,
                    round(201 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 231
                )
            else:
                for index2 in range(8):
                    this._DRI = this._GenINFO[70] + index2
                    if this._DRI < len(FirebaseStorage.getTournamentLeaderboard(round(this._GenINFO[63]))):
                        graphics.setFont(getFont(750))
                        graphics.drawString(TournyStuff_entry3, 21, round(194
                          + 26 * index2))
                        graphics.drawString(
                            str(CustomLists.TournyStuff[9][floor(this._GenINFO[63])]), 27, round(199
                              + 26 * index2)
                        )
                        this._Fonto = getFont(109)
                        if this._DRI < 3:
                            this._DT1 = "______"
                            graphics.drawString(str(["!", "@", "#"][floor(this._DRI)]), 53, round(190
                              + 26 * index2))
                            this._Fonto = getFont(472)
                        else:
                            this._DT1 = if this._DRI < 10 then "1st 2nd 3rd 4th 5th 6th 7th 8th 9th 10th".split(" ")[floor(this._DRI)]
                              + "temp-temp" else round(1 + this._DRI)
                              + "._"
                        this._DT2 = str(FirebaseStorage.getTournamentLeaderboard(round(this._GenINFO[63]))[floor(this._DRI)][0])
                        if this._DT2 == this._GenINFO[57]:
                            graphics.drawString(
                                str(CustomLists.TournyStuff[16][floor(this._GenINFO[63])]), 20, round(193
                                  + 26 * index2)
                            )
                        this._DT1 += this._DT2
                        if this._DRI < 3:
                            graphics.drawString(
                                str(["$", "%", "^"][floor(this._DRI)]),
                                round(58 + this._Fonto.getTextWidth(this._DT1)
                                  / Engine.SCALE), round(196
                                  + 26 * index2)
                            )
                        graphics.setFont(this._Fonto)
                        graphics.drawString(this._DT1, 55, round(201 + 26 * index2))
                        this._DT1 = CommaNotation(FirebaseStorage.getTournamentLeaderboard(round(this._GenINFO[63]))[floor(this._DRI)][1])
                          + "_PTS"
                        graphics.drawString(
                            this._DT1,
                            round(369 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE), round(201
                              + 26 * index2)
                        )
        else:
            graphics.setFont(getFont(750))
            graphics.drawString(TournyStuff_entry3, 21, 194)
            graphics.setFont(getFont(472))
            this._DT1 = "Loading_data"
            t = 0
            while t < floor(3.5 * abs(Trigg("sin", 0, 1))):
                t += 1
                this._DT1 += "."
            graphics.drawString(
                this._DT1,
                round(201 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 200
            )
        graphics.setFont(getFont(750))
        graphics.drawString(
            str(CustomLists.TournyStuff[34][floor(this._GenINFO[63])]), 386, 181
        )
        graphics.drawString(
            str(CustomLists.TournyStuff[5][floor(this._GenINFO[63])]), 388, round(this._GenINFO[69])
        )
        graphics.setFont(getFont(750))
        if not (this._GenINFO[57] != save.GetPlayersUsernames[floor(save.OptionsListAccount[494])]
            and "zzyzxRAID" != this._GenINFO[57]):
            if this._GenINFO[62] == 1:
                graphics.drawString("[", 922, 42)
            else:
                graphics.drawString("]", 922, 42)
        if save.OptionsListAccount[513] == 0
            and len(FirebaseStorage.getCompanionInfoMe()) != 0:
            graphics.setFont(getFont(6))
            graphics.drawString(
                "病",
                round(8 * Trigg("sin", 0, 4) + 862), 45
            )
            if round(this._GenINFO[116] + 1) >= 3:
                save.OptionsListAccount[513] = 1
        if this._GenINFO[181] == 1 and this._GenINFO[62] == 0:
            graphics.setFont(getFont(750))
            if isMouseDown() and IsXYmouseWithinBounds(842, 943, 112, 152) == 1:
                this._DT1 = "果"
            else:
                this._DT1 = "查"
            graphics.drawString(this._DT1, 850, 115)
        if this._GenINFO[62] == 0:
            if this._GenINFO[181] == 0:
                GlobalTime_value2 = FirebaseStorage.getFreeCompanionRemainingTime(
                    1000
                    * save.TimeAway.GlobalTime
                ) < 1
                graphics.setFont(getFont(750))
                if isMouseDown() and IsXYmouseWithinBounds(780, 955, 84, 126) == 1:
                    this._DT1 = if this._GenINFO[192] == 1 then "町" else "{"
                else:
                    this._DT1 = if this._GenINFO[192] == 1 then "野" else "}"
                graphics.drawString(this._DT1, 790, 87)
                graphics.setFont(getFont(750))
                if isMouseDown() and IsXYmouseWithinBounds(830, 935, 133, 157) == 1:
                    if GlobalTime_value2:
                        this._DT1 = "Ç"
                    else:
                        this._DT1 = "Ö"
                elif GlobalTime_value2:
                    this._DT1 = "Ü"
                else:
                    this._DT1 = "Ï"
                graphics.drawString(this._DT1, 824, 130)
                if GlobalTime_value2:
                    graphics.alpha = max(0, 100
                      * min(1, pow(abs(Trigg("sin", 0, 2)), 2)))
                      / 100
                    graphics.drawString("Æ", 814, 124)
                    graphics.alpha = max(0, 100
                      * min(1, pow(abs(Trigg("cos", 0, 2)), 2)))
                      / 100
                    graphics.drawString("Œ", 814, 124)
                    graphics.alpha = 1
            if this._GenINFO[66] == -1:
                this._UIinventory17[37].set_alpha(1)
                graphics.setFont(getFont(259))
                this._DT1 = str(this._GenINFO[57]).toUpperCase() + "'S_TEAM"
                if this._GenINFO[57] == save.GetPlayersUsernames[floor(save.OptionsListAccount[494])]:
                    this._DT1 = "YOUR_TEAM"
                if "zzyzxRAID" == this._GenINFO[57]:
                    this._DT1 = str(str(this._GenINFO[182]).split("|")[floor(this._GenINFO[63])]).toUpperCase()
                if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 230:
                    getFont(259).set_letterSpacing(-1)
                if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 230:
                    getFont(259).set_letterSpacing(-2)
                if this._GenINFO[181] == 1:
                    getFont(259).set_letterSpacing(0)
                    if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 320:
                        getFont(259).set_letterSpacing(-1)
                    if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 345:
                        getFont(259).set_letterSpacing(-2)
                    graphics.drawString(
                        this._DT1,
                        round(708 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 94
                    )
                else:
                    graphics.drawString(
                        this._DT1,
                        round(670 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 94
                    )
                getFont(259).set_letterSpacing(0)
                if this._GenINFO[181] == 1:
                    if "zzyzxRAID" == this._GenINFO[57]:
                        if FirebaseStorage.getMyBestAttempt(round(this._GenINFO[65]))[0] == 0:
                            graphics.alpha = 0.7
                            graphics.setFont(getFont(95))
                            getFont(95).set_letterSpacing(-1)
                            this._DT1 = "NO_BEST_RAID_RECORDED"
                            graphics.drawString(
                                this._DT1,
                                round(708 - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE / 2), 114
                            )
                            getFont(95).set_letterSpacing(0)
                            graphics.setFont(getFont(109))
                            this._DT1 = "Beat_this_raid_to_submit_a_score!"
                            graphics.drawString(
                                this._DT1,
                                round(708 - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE / 2), 131
                            )
                            graphics.alpha = 1
                        else:
                            graphics.setFont(fontorealz("TournyRank", round(this._GenINFO[65])))
                            fontorealz("TournyRank", round(this._GenINFO[65])).set_letterSpacing(-1)
                            this._DT1 = "YOUR_BEST;@"
                              + round(FirebaseStorage.getMyBestAttempt(round(this._GenINFO[65]))[0])
                              + "_PETS_SURVIVED"
                            graphics.drawString(
                                this._DT1,
                                round(708 - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE / 2), 114
                            )
                            fontorealz("TournyRank", round(this._GenINFO[65])).set_letterSpacing(0)
                            graphics.setFont(getFont(750))
                            this._DT1 = "엊*" + CommaNotation(round(FirebaseStorage.getMyBestAttempt(round(this._GenINFO[65]))[1]))
                            graphics.drawString(
                                this._DT1,
                                round(708 - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE / 2), 131
                            )
                    else:
                        graphics.setFont(fontorealz("TournyRank", round(this._GenINFO[65])))
                        fontorealz("TournyRank", round(this._GenINFO[65])).set_letterSpacing(-1)
                        this._DT1 = "SURVIVED_WITH_"
                          + round(str(this._GenINFO[206]).split(",")[0])
                          + "_PETS"
                        graphics.drawString(
                            this._DT1,
                            round(708 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), 114
                        )
                        fontorealz("TournyRank", round(this._GenINFO[65])).set_letterSpacing(0)
                        graphics.setFont(getFont(750))
                        this._DT1 = "엊*" + CommaNotation(round(str(this._GenINFO[206]).split(",")[1]))
                        graphics.drawString(
                            this._DT1,
                            round(708 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), 131
                        )
                elif FirebaseStorage.isTournamentRegisterationClosed() == 1:
                    graphics.setFont(fontorealz("TournyRank", round(this._GenINFO[65])))
                    this._DT1 = "TOURNAMENT_IN_PROGRESS..."
                    graphics.drawString(
                        this._DT1,
                        round(670 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 114
                    )
                    graphics.setFont(getFont(750))
                    this._DT1 = str(CustomLists.TournyStuff[14][round(this._GenINFO[65])])
                    graphics.drawString(
                        this._DT1,
                        round(670 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 132
                    )
                else:
                    if this._GenINFO[57] == save.GetPlayersUsernames[floor(save.OptionsListAccount[494])]
                        and abs(Trigg("sin", 0, 0.25)) > 0.8
                        and this._GenINFO[65] < round(this._GenINFO[75] - 1):
                        graphics.alpha = max(0, min(100, 800
                          * (abs(Trigg("sin", 0, 0.25)) - 0.8)))
                          / 100
                        graphics.setFont(fontorealz("TournyRank", round(this._GenINFO[65]
                          + 1)))
                        this._DN1 = FirebaseStorage.getTournamentDivReqs()[round(this._GenINFO[65]
                          + 1)]
                        this._DT1 = CommaNotation(this._DN1) + "_PTS"
                        graphics.drawString(
                            this._DT1,
                            round(670 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), 114
                        )
                        graphics.setFont(getFont(750))
                        this._DT1 = str(CustomLists.TournyStuff[26][round(this._GenINFO[65]
                          + 1)])
                        graphics.drawString(
                            this._DT1,
                            round(670 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), 132
                        )
                    else:
                        if this._GenINFO[57] == save.GetPlayersUsernames[floor(save.OptionsListAccount[494])]
                            and this._GenINFO[65] < round(this._GenINFO[75] - 1):
                            graphics.alpha = max(0, min(100, 800
                              * (0.8 - abs(Trigg("sin", 0, 0.25)))))
                              / 100
                        else:
                            graphics.alpha = 1
                        graphics.setFont(fontorealz("TournyRank", this._GenINFO[65]))
                        if this._GenINFO[57] == save.GetPlayersUsernames[floor(save.OptionsListAccount[494])]:
                            this._DN1 = FirebaseStorage.getTournamentRankPoints()
                            this._DT1 = "YOU_HAVE_" + CommaNotation(this._DN1) + "_PTS"
                        else:
                            this._DN1 = this._GenINFO[104]
                            this._DT1 = CommaNotation(this._DN1) + "_PTS"
                        graphics.drawString(
                            this._DT1,
                            round(670 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), 114
                        )
                        if this._GenINFO[57] == save.GetPlayersUsernames[floor(save.OptionsListAccount[494])]:
                            graphics.setFont(getFont(750))
                            this._DT1 = str(CustomLists.TournyStuff[14][floor(this._GenINFO[65])])
                            graphics.drawString(
                                this._DT1,
                                round(670 - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE / 2), 132
                            )
                    graphics.alpha = 1
            else:
                graphics.setFont(getFont(109))
                graphics.alpha = 0.6
                this._DT1 = this._GenINFO[57] + "'s"
                if this._GenINFO[57] == save.GetPlayersUsernames[floor(save.OptionsListAccount[494])]:
                    this._DT1 = "Your_very_own"
                if "zzyzxRAID" == this._GenINFO[57]:
                    this._DT1 = "Raid_Enemy"
                graphics.drawString(
                    this._DT1,
                    round(670 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 87
                )
                graphics.alpha = 1
                graphics.setFont(getFont(259))
                i = save.MonsterDefinitionsGET
                this._DT1 = str(i[str(CustomLists.CompanionDB[floor(this._GenINFO[66])][0])].Name).toUpperCase()
                if this._GenINFO[193] == 1:
                    this._DT1 += "+"
                graphics.drawString(
                    this._DT1,
                    round(670 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 103
                )
                graphics.setFont(getFont(753))
                this._DT1 = "*temp" + CommaNotation(Stuff2("PetTournyPOW", this._GenINFO[66], this._GenINFO[193]))
                graphics.drawString(
                    this._DT1,
                    round(670 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 127
                )
            if this._GenINFO[181] == 1 and this._GenINFO[183] == 1:
                this._DL2 = FirebaseStorage.getRaidRewards()
                graphics.setFont(getFont(750))
                graphics.drawString("拳", 421, 179)
                this._DL1 = []
                i = len(str(this._DL2[floor(this._GenINFO[65])]).split(";"))
                for n in range(i):
                    this._DL1.push(str(str(this._DL2[floor(this._GenINFO[65])]).split(";")[n]).split(",")[0])
                for n in range(3):
                    this._DRI = n
                    graphics.setFont(getFont(750))
                    this._DT1 = str(CustomLists.TournyStuff[39][floor(this._GenINFO[65])])
                    graphics.drawString(this._DT1, round(424 + 173 * n), 361)
                    if str(this._GenINFO[185]).split(",")[n] in this._DL1:
                        graphics.setFont(getFont(319))
                        this._DT1 = "1>" + str(str(this._DL2[floor(this._GenINFO[65])]).split(";")[floor(this._DRI)]).split(",")[1]
                        graphics.drawString(
                            this._DT1,
                            round(173 * n + 530 - (graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE + 23) / 2), 367
                        )
                        graphics.drawString(
                            "林",
                            round(507 + 173 * n - (graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE + 23) / 2), 364
                        )
                        graphics.setFont(getFont(259))
                        i = save.MonsterDefinitionsGET
                        this._DT1 = str(i[str(CustomLists.CompanionDB[floor(str(this._GenINFO[185]).split(",")[n])][0])].Name).toUpperCase()
                        if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 160:
                            getFont(259).set_letterSpacing(-1)
                        if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 162:
                            getFont(259).set_letterSpacing(-2)
                        graphics.drawString(
                            this._DT1,
                            round(507 + 173 * n - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), 386
                        )
                        getFont(259).set_letterSpacing(0)
                        graphics.setFont(getFont(753))
                        this._DT1 = "*temp" + CustomLists.CompanionDB[floor(str(this._GenINFO[185]).split(",")[n])][7]
                        graphics.drawString(
                            this._DT1,
                            round(507 + 173 * n - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), 408
                        )
                    else:
                        graphics.setFont(getFont(109))
                        this._DT1 = "_Pet_only_drops_from:"
                        graphics.drawString(
                            this._DT1,
                            round(507 + 173 * n - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), 367
                        )
                        this._DL3 = []
                        for s in range(len(this._DL2)):
                            this._DRI2 = s
                            for index3 in range(len(str(this._DL2[floor(this._DRI2)]).split(";"))):
                                if str(str(this._DL2[floor(this._DRI2)]).split(";")[index3]).split(",")[0] == str(this._GenINFO[185]).split(",")[floor(this._DRI)]:
                                    this._DL3.push(this._DRI2)
                        for s in range(len(this._DL3)):
                            graphics.setFont(fontorealz("TournyRank", round(this._DL3[s])))
                            this._DT1 = str(this._GenINFO[186]).split("|")[floor(this._DL3[s])]
                              + "海"
                            graphics.drawString(
                                this._DT1,
                                round(507 + 173 * this._DRI
                                  - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE / 2), round(16
                                  * s - 8 * (len(this._DL3) - 1)
                                  + 396)
                            )
            else:
                graphics.setFont(getFont(750))
                this._DT1 = str(CustomLists.TournyStuff[15][floor(this._GenINFO[65])])
                graphics.drawString(
                    this._DT1,
                    round(670 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 172
                )
                if this._GenINFO[57] == save.GetPlayersUsernames[floor(save.OptionsListAccount[494])]
                    and len(FirebaseStorage.getCompanionInfoMe()) == 0:
                    graphics.setFont(getFont(336))
                    this._DT1 = "You_have_no_pets!"
                    graphics.drawString(
                        this._DT1,
                        round(670 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 213
                    )
                    graphics.setFont(getFont(472))
                    this._DT1 = "Don't_worry!_You_can_get_one_for_FREE_every_week!"
                    graphics.drawString(
                        this._DT1,
                        round(670 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 260
                    )
                    this._DT1 = "You'll_need_one_to_register_for_the_Tournament_and_compete!"
                    graphics.drawString(
                        this._DT1,
                        round(670 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 279
                    )
                    graphics.setFont(getFont(109))
                    this._DT1 = "Let's_go_get_that_free_pet..._then_we'll_come_back_and_REGISTER!"
                    graphics.drawString(
                        this._DT1,
                        round(670 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 309
                    )
                    graphics.setFont(getFont(496))
                    graphics.drawString(
                        "o", 866,
                        round(173 + 15 * abs(Trigg("sin", 0, 1.2)))
                    )
                else:
                    for index4 in range(20):
                        this._DRI = round(2 * this._GenINFO[60] + index4)
                        if "zzyzxRAID" == this._GenINFO[57]:
                            this._DRI = round(len(this._GenINFO[56])
                              - (2 * this._GenINFO[60] + index4 + 1))
                        if this._DRI < len(this._GenINFO[56]) and this._DRI >= 0:
                            graphics.setFont(getFont(750))
                            graphics.drawString(
                                str(CustomLists.TournyStuff[0][floor(this._GenINFO[65])]), round(423
                                  + 248 * (index4 - 2 * floor(index4 / 2))), round(194
                                  + 26 * floor(index4 / 2))
                            )
                            graphics.drawString(
                                str(CustomLists.TournyStuff[9][floor(this._GenINFO[65])]), round(427
                                  + 248 * (index4 - 2 * floor(index4 / 2))), round(199
                                  + 26 * floor(index4 / 2))
                            )
                            graphics.setFont(getFont(472))
                            this._DN1 = str(this._GenINFO[56][floor(this._DRI)]).split(",")[0]
                            if str(this._GenINFO[56][floor(this._DRI)]).split(",")[1] == 1:
                                graphics.setFont(getFont(782))
                                i = save.MonsterDefinitionsGET
                                graphics.drawString(
                                    i[str(CustomLists.CompanionDB[floor(this._DN1)][0])].Name
                                      + "+", round(455 + 248
                                      * (index4 - 2 * floor(index4 / 2))), round(200
                                      + 26 * floor(index4 / 2))
                                )
                            else:
                                i = save.MonsterDefinitionsGET
                                graphics.drawString(
                                    str(i[str(CustomLists.CompanionDB[floor(this._DN1)][0])].Name), round(455
                                      + 248 * (index4 - 2 * floor(index4 / 2))), round(200
                                      + 26 * floor(index4 / 2))
                                )
                            graphics.setFont(getFont(750))
                            this._DT1 = "*" + CommaNotation(Stuff2("PetTournyPOW", this._DN1, str(this._GenINFO[56][floor(this._DRI)]).split(",")[1]))
                            graphics.drawString(
                                this._DT1,
                                round(663 - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE + 248
                                  * (index4 - 2 * floor(index4 / 2))), round(198
                                  + 26 * floor(index4 / 2))
                            )
                            if this._GenINFO[66] == this._DN1:
                                graphics.drawString(
                                    str(CustomLists.TournyStuff[3][floor(this._GenINFO[65])]), round(422
                                      + 248 * (index4 - 2 * floor(index4 / 2))), round(193
                                      + 26 * floor(index4 / 2))
                                )
                    graphics.setFont(getFont(750))
                    graphics.drawString(
                        str(CustomLists.TournyStuff[4][floor(this._GenINFO[65])]), 923, 181
                    )
                    graphics.drawString(
                        str(CustomLists.TournyStuff[5][floor(this._GenINFO[65])]), 925, round(this._GenINFO[59])
                    )
        else:
            this._UIinventory17[37].set_alpha(0)
            graphics.setFont(getFont(259))
            this._DT1 = "PG._" + round(this._GenINFO[116] + 1) + "/3"
            if this._GenINFO[116] != 3 and this._GenINFO[181] == 0:
                graphics.drawString(this._DT1, 421, 88)
                graphics.setFont(getFont(750))
                graphics.drawString("\\", 870, 86)
            graphics.setFont(getFont(109))
            if this._GenINFO[116] == 0:
                if this._GenINFO[181] == 0:
                    this._DT1 = "I_am_Dog,_I_give_you_Tournament_knowledge!temp@temp*The_Grand_Tournament_is_a_massive_contest_between_all_IdleOn_players_to_see_who_has_the_best_Pet_Collection!temp@temp*There's_a_new_tournament_EVERY_DAY,_make_sure_to_Register!temp@temp*Matches_play_out_automatically,_your_entire_collection_VS_your_opponent!_Also,_duplicate_pets_DON'T_COUNT,_only_1_of_each_make_the_Roster!temp@temp*Win_a_match,_earn_PTS..._these_last_all_season!_Earn_enough_PTS,_and_you'll_advance_to_the_next_division!temp@temp*Lose_a_match,_lose_a_life..._lose_all_3_lives,_and_you're_eliminated!temp@temp*After_many_eliminations,_the_final_1024_players_make_the_BRACKET!_All_IdleOn_players_can_watch_these_Bracket_Matches_until_the_next_tournament_starts!temp@temp*Bracket_matches_are_single_elimination..._winner_advances,_loser_goes_home!temp@temp*The_winner_of_the_tournament_is_awarded_a_CHAMPION_PET!temp@temp*At_the_end_of_the_season,_you'll_be_rewarded_with_@_cosmetics_based_on_your_best_Rank_achieved!"
                else:
                    this._DT1 = "The_Grand_Raids_@temp*Raids_are_a_daily_battles_not_against_other_players,_but_against_special_NPC_armies!temp@temp*You_can_register_for_a_raid_EVERY_DAY!temp@temp*Participating_in_a_raid_at_least_once_will_reward_you_with_a_new_Tournament_Background,_which_you_can_select_in_the_'REWARDS'_section_in_the_top_left._@temp*Winning_a_raid_gets_you_one_roll_at_the_LOOT_TABLE,_full_of_unique_pets!temp@temp*Leaderboards_are_based_on_who_won_the_raid_with_the_most_amount_of_pets_still_alive_at_the_end._Tiebreakers_are_based_on_whoever's_remaining_pets_had_the_most_Pet_Power_combined!temp@temp*The_1st_place_winner_of_each_Raid_at_the_end__________________@_of_the_season_will_win_a_permanent_BIG_CHARACTER,___________________@_the_same_one_given_to_Major_Champions!____________________________________________"
                    graphics.setFont(getFont(734))
                    graphics.drawString("~", 820, 302)
            elif this._GenINFO[116] == 1:
                this._DT1 = "You_seek_more_knowledge?_Here_you_go!temp@temp*When_pets_fight,_the_winning_pet_is_determined_by_a_simple_formula:temp@___@_For_example,_consider_a_150_power_Cool_Bird_fighting_a_50_power_Quenchie:temp@_由産_@___@___@___@___@temp*In_summary,_more_pets_will_help_you_win..._but_not_all_pets_are_created_equal,_and_upsets_are_VERY_possible!temp@temp*PTS_Required_for_Division_Promotion_are_based_on_the_entire_IdleOn_playerbase,_similar_to_how_Tome_scoring_works._@___@_You're_currently_using_the_username:temp@___@temp*This_name_will_show_up_publicly_for_others_to_see_in_@_Matches,_Brackets,_and_Leaderboards!temp@_Use_the_arrows_to_change_to_a_different_name."
                graphics.setFont(getFont(472))
                if save.OptionsListAccount[494] == 0:
                    this._DT2 = "밥"
                else:
                    this._DT2 = "밝"
                this._DT2 += "__" + save.GetPlayersUsernames[floor(save.OptionsListAccount[494])]
                  + "__"
                if save.OptionsListAccount[494] == round(len(save.GetPlayersUsernames) - 1):
                    this._DT2 += "발"
                else:
                    this._DT2 += "밤"
                graphics.drawString(
                    this._DT2,
                    round(741 - graphics.font.getTextWidth(this._DT2)
                      / Engine.SCALE / 2), 380
                )
            elif this._GenINFO[116] == 2:
                this._DT1 = "Behold,_the_hightly_coveted_Champion_Pets!temp@temp*The_winner_of_each_daily_tournament_gets_their_very_own_Champion_Pet!temp@___@___@___@___@___@___@___@temp*Winners_also_receive_lower_division_Champion_Pets!_For_example,_the_Gold_Division_winner_gets_the_Bronze,_Silver,_AND_Gold_Champion_Pets!temp@temp*Champion_Pets_give_no_IdleOn_bonuses._You_gotta_want_'em_for_the_GLORY!temp@___@temp*Each_season_ends_with_a_Major_Championship,_which_takes_place____@_in_the_Gold_Division_on_the_final_day._@temp*The_Major_Championship_winner,_and_the_player_with______________@_the_most_PTS_in_Gold_Division,_both_win______________@_a_permanent_BIG_CHARACTER!______________"
                graphics.setFont(getFont(734))
                graphics.drawString("~", 853, 378)
            else:
                graphics.setFont(getFont(472))
                graphics.drawString("널", 419, 339)
                this._DL1 = FirebaseStorage.getAvailableTournamentBackgrounds()
                this._DT1 = str(CustomLists.TournyStuff[41][floor(this._DL1[floor(this._GenINFO[209])])])
                graphics.drawString(
                    this._DT1,
                    round(680 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 345
                )
                if this._GenINFO[209] == 0:
                    graphics.drawString(
                        "밥",
                        round(657 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 343
                    )
                else:
                    graphics.drawString(
                        "밝",
                        round(657 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 343
                    )
                if this._GenINFO[209] == this._DL1[round(len(this._DL1) - 1)]:
                    graphics.drawString(
                        "발",
                        round(686 + graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 343
                    )
                else:
                    graphics.drawString(
                        "밤",
                        round(686 + graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 343
                    )
                this._DT1 = "__@___@___@___@___@___@___@___@___@___@___@___@___@___@___@___@___@temp*Claim_a_reward_by_clicking_on_it!temp@temp*Rewards_are_given_at_end_of_the_Season_based_on__@_the_best_division_you_reach,_which_is_currently_"
                  + CustomLists.TournyStuff[13][floor(save.OptionsListAccount[519])]
                graphics.setFont(getFont(336))
                graphics.drawString(
                    "糕",
                    round(680 - graphics.font.getTextWidth("糕") / Engine.SCALE / 2), 90
                )
                graphics.setFont(getFont(472))
                this._DT2 = "Major_Championship_~_End@of@Season_in_"
                  + timeDisp2(GlobalTime_value)
                if GlobalTime_value > 864000:
                    this._DT2 = StringTools.replace(this._DT2, "min", "m")
                if GlobalTime_value < -86400:
                    this._DT2 = "Season_" + FirebaseStorage.getServerVarLoadString("tgt_season")
                      + "_is_over._New_Season_~_Rewards_coming_soon!"
                elif GlobalTime_value < 0:
                    this._DT2 = "Major_Championship_~_End@of@Season_is_TODAY!"
                this._DT2 = StringTools.replace(this._DT2, "day", "@day")
                graphics.drawString(
                    this._DT2,
                    round(736 - graphics.font.getTextWidth(this._DT2)
                      / Engine.SCALE / 2), 370
                )
            graphics.setFont(getFont(109))
            this._DL1 = []
            this._DL1.push(500)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            graphics.setFont(this._Fonto)
            this._DN1 = 0
            for index5 in range(len(this._DL2)):
                if "*" in str(this._DL2[index5]):
                    this._DN1 += 8
                if index5 == 0:
                    graphics.setFont(getFont(472))
                else:
                    graphics.setFont(getFont(109))
                graphics.drawString(
                    str(this._DL2[index5]),
                    round(678 - graphics.font.getTextWidth(str(this._DL2[index5]))
                      / Engine.SCALE / 2 + 65
                      * floor(round(100 + this._DN1
                      + 17 * index5 - 0 * (len(this._DL2) - 1))
                      / 347)), round(100 + this._DN1
                      + 17 * index5 - 0 * (len(this._DL2)
                      - 1))
                )
    elif this._GenINFO[54] == 1:
        if FirebaseStorage.statusFinalsMatches(round(this._GenINFO[63]), 0) == 1:
            if this._GenINFO[77] == 0:
                this._DL1 = FirebaseStorage.getFinalsList(round(this._GenINFO[63]), 0)
                if save.GetPlayersUsernames[floor(save.OptionsListAccount[494])] in this._DL1:
                    graphics.setFont(getFont(750))
                    graphics.drawString(
                        str(CustomLists.TournyStuff[0][floor(this._GenINFO[63])]), 700, 437
                    )
                    graphics.drawString(
                        str(CustomLists.TournyStuff[19][floor(this._GenINFO[63])]), 688, 438
                    )
                    graphics.setFont(getFont(137))
                    graphics.drawString(
                        "You_made_it!_You're_on_PG._"
                        + floor(
                            this._DL1.indexOf(save.GetPlayersUsernames[floor(save.OptionsListAccount[494])])
                              / 32 + 1
                        ), 739, 444
                    )
            this._UIinventory17[41].set_alpha(1)
            graphics.setFont(getFont(109))
            for n in range(6):
                this._DRI = n
                if FirebaseStorage.statusFinalsMatches(round(this._GenINFO[63]), round(this._DRI + 5 * this._GenINFO[77])) == 1:
                    this._DL1 = FirebaseStorage.getFinalsList(round(this._GenINFO[63]), round(this._DRI
                      + 5 * this._GenINFO[77]))
                    this._DT1 = "16,16,8,4,2,1"
                    this._DT2 = "109,70,25;294,73,25;440,86,50;588,111,100;736,161,198;882,260,0"
                    for index6 in range(floor(this._DT1.split(",")[floor(this._DRI)])):
                        if this._DRI == 0:
                            graphics.setFont(getFont(109))
                            this._DT3 = str(this._DL1[round(2
                              * index6 + 32 * this._GenINFO[80])])
                            if "Lava_Flame2" == this._DT3:
                                this._DT3 = "蒸"
                            elif this._DT3 == save.GetPlayersUsernames[floor(save.OptionsListAccount[494])]:
                                graphics.setFont(getFont(137))
                            if graphics.font.getTextWidth(this._DT3) / Engine.SCALE > 82 + 10 * this._GenINFO[77]:
                                while graphics.font.getTextWidth(this._DT3) / Engine.SCALE > 73 + 4 * this._GenINFO[77]:
                                    this._DT3 = this._DT3.substring(0, round(len(this._DT3)
                                      - 1))
                                this._DT3 += "..."
                            graphics.drawString(
                                this._DT3,
                                round(-4 * this._GenINFO[77]
                                  + round(str(this._DT2.split(";")[floor(this._DRI)]).split(",")[0]
                                  - graphics.font.getTextWidth(this._DT3)
                                  / Engine.SCALE)), round(str(this._DT2.split(";")[floor(this._DRI)]).split(",")[1]
                                  + str(this._DT2.split(";")[floor(this._DRI)]).split(",")[2]
                                  * index6)
                            )
                            graphics.drawString("次", round(-4
                              * this._GenINFO[77] + round(3
                              + str(this._DT2.split(";")[floor(this._DRI)]).split(",")[0])), round(-2
                              + str(this._DT2.split(";")[floor(this._DRI)]).split(",")[1]
                              + str(this._DT2.split(";")[floor(this._DRI)]).split(",")[2]
                              * index6))
                            graphics.setFont(getFont(109))
                            this._DT3 = str(this._DL1[round(2
                              * index6 + 32 * this._GenINFO[80]
                              + 1)])
                            if "Lava_Flame2" == this._DT3:
                                this._DT3 = "蒸"
                            elif this._DT3 == save.GetPlayersUsernames[floor(save.OptionsListAccount[494])]:
                                graphics.setFont(getFont(137))
                            if graphics.font.getTextWidth(this._DT3) / Engine.SCALE > 78 + 5 * this._GenINFO[77]:
                                while graphics.font.getTextWidth(this._DT3) / Engine.SCALE > 69 + 5 * this._GenINFO[77]:
                                    this._DT3 = this._DT3.substring(0, round(len(this._DT3)
                                      - 1))
                                this._DT3 += "..."
                            graphics.drawString(this._DT3, round(-5
                              * this._GenINFO[77] + round(15
                              + str(this._DT2.split(";")[floor(this._DRI)]).split(",")[0])), round(5
                              + str(this._DT2.split(";")[floor(this._DRI)]).split(",")[1]
                              + str(this._DT2.split(";")[floor(this._DRI)]).split(",")[2]
                              * index6))
                        else:
                            graphics.setFont(getFont(109))
                            this._DT3 = str(this._DL1[round(index6
                              + this._GenINFO[80] * this._DT1.split(",")[floor(this._DRI)])])
                            if "Lava_Flame2" == this._DT3:
                                this._DT3 = "蒸"
                            elif this._DT3 == save.GetPlayersUsernames[floor(save.OptionsListAccount[494])]:
                                graphics.setFont(getFont(137))
                            if graphics.font.getTextWidth(this._DT3) / Engine.SCALE > 110:
                                while graphics.font.getTextWidth(this._DT3) / Engine.SCALE > 101:
                                    this._DT3 = this._DT3.substring(0, round(len(this._DT3)
                                      - 1))
                                this._DT3 += "..."
                            graphics.drawString(
                                this._DT3,
                                round(round(str(this._DT2.split(";")[floor(this._DRI)]).split(",")[0]
                                  - graphics.font.getTextWidth(this._DT3)
                                  / Engine.SCALE / 2)), round(str(this._DT2.split(";")[floor(this._DRI)]).split(",")[1]
                                  + str(this._DT2.split(";")[floor(this._DRI)]).split(",")[2]
                                  * index6)
                            )
            graphics.setFont(getFont(750))
            for n in range(5):
                this._DRI = n
                if FirebaseStorage.statusFinalsMatches(round(this._GenINFO[63]), round(this._DRI + 5 * this._GenINFO[77])) == 1:
                    this._DT1 = "16,8,4,2,1"
                    this._DT2 = "204,66,25;352,79,50;498,104,100;646,154,198;793,253,0"
                    for index7 in range(floor(this._DT1.split(",")[floor(this._DRI)])):
                        graphics.drawString(
                            str(CustomLists.TournyStuff[19][floor(this._GenINFO[63])]), round(round(str(this._DT2.split(";")[floor(this._DRI)]).split(",")[0])), round(str(this._DT2.split(";")[floor(this._DRI)]).split(",")[1]
                              + str(this._DT2.split(";")[floor(this._DRI)]).split(",")[2]
                              * index7)
                        )
            if this._GenINFO[77] == 0:
                graphics.setFont(getFont(750))
                graphics.drawString(
                    str(CustomLists.TournyStuff[18][floor(this._GenINFO[63])]), 10, 65
                )
                graphics.drawString(
                    str(CustomLists.TournyStuff[5][floor(this._GenINFO[63])]), 12, round(max(67, min(434, this._GenINFO[79]
                      + 1)))
                )
                graphics.setFont(getFont(80))
                graphics.drawString("腹", 10, 44)
                this._DT1 = str(round(this._GenINFO[80] + 1))
                graphics.drawString(
                    this._DT1,
                    round(18 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 53
                )
            graphics.setFont(getFont(750))
            if this._GenINFO[77] == 0:
                this._DT1 = str(CustomLists.TournyStuff[21][floor(this._GenINFO[63])])
            else:
                this._DT1 = str(CustomLists.TournyStuff[22][floor(this._GenINFO[63])])
                if save.OptionsListAccount[round(503 + this._GenINFO[63])] < FirebaseStorage.getTournamentDay()
                    and FirebaseStorage.statusFinalsMatches(round(this._GenINFO[63]), 10) == 1:
                    graphics.drawString(
                        str(CustomLists.TournyStuff[33][floor(this._GenINFO[63])]), 824, 232
                    )
            graphics.drawString(
                this._DT1, 736,
                round(87 + 4 * Trigg("sin", 0, 1.2))
            )
            if value and this._GenINFO[63] == this._GenINFO[76]:
                this._DT1 = TournyStuff_entry4
                graphics.drawString(
                    this._DT1,
                    round(119 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 10
                )
            if save.OptionsListAccount[502] == 0:
                graphics.drawString("씩", 689, 70)
        elif FirebaseStorage.statusFinalsMatches(round(this._GenINFO[63]), 0) == -3:
            this._UIinventory17[41].set_alpha(0)
            graphics.setFont(getFont(336))
            this._DT1 = TournyStuff_entry5 + "_Open_Qualificion_matches_in_progress"
            t = 0
            while t < floor(3.5 * abs(Trigg("sin", 0, 1))):
                t += 1
                this._DT1 += "."
            graphics.drawString(
                this._DT1,
                round(484 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 78
            )
            if value and this._GenINFO[63] == this._GenINFO[76]:
                graphics.setFont(getFont(750))
                this._DT1 = TournyStuff_entry4
                graphics.drawString(
                    this._DT1,
                    round(119 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 10
                )
        elif FirebaseStorage.statusFinalsMatches(round(this._GenINFO[63]), 0) == -2:
            this._UIinventory17[41].set_alpha(0)
            graphics.setFont(getFont(336))
            this._DT1 = "There_was_no_"
              + TournyStuff_entry5 + "_Tournament_yesterday..."
            graphics.drawString(
                this._DT1,
                round(484 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 78
            )
            this._DT1 = "Come_back_tomorrow!"
            graphics.drawString(
                this._DT1,
                round(484 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 120
            )
        else:
            this._UIinventory17[41].set_alpha(0)
            graphics.setFont(getFont(336))
            this._DT1 = "Loading_" + TournyStuff_entry5 + "_Bracket_matches"
            t = 0
            while t < floor(3.5 * abs(Trigg("sin", 0, 1))):
                t += 1
                this._DT1 += "."
            graphics.drawString(
                this._DT1,
                round(484 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 78
            )
        graphics.setFont(getFont(750))
        graphics.drawString(
            str(CustomLists.TournyStuff[20][floor(this._GenINFO[63])]), 869, 12
        )
```

**Uses:** `CommaNotation`, `IsXYmouseWithinBounds`, `Stuff2`, `TimerDisplay`, `Trigg`, `drawString`, `fontorealz`, `getTextWidth`, `indexOf`, `linesofText`, `push`, `setFont`, `set_alpha`, `set_letterSpacing`, `split`, `substring`, `timeDisp2`, `toUpperCase`  
**Reads:** `CustomLists`, `GetPlayersUsernames`, `MenuType2`, `MonsterDefinitionsGET`, `OptionsListAccount`, `TimeAway`  

### _event_7

**Inputs:** `graphics`, `t`, `i`

**Tables:** `CompanionDB[*][0]`, `CompanionDB[*][10]`, `CompanionDB[*][1]`, `CompanionDB[*][7]`, `CompanionDB[*][9]`, `EvolvingBundles[*][1]`, `EvolvingBundles[*][2]`, `EvolvingBundles[*][3]`, `EvolvingBundles[*][5]`, `TournyStuff[13][*]`, `TournyStuff[20][*]`, `TournyStuff[24][*]`, `TournyStuff[27][*]`, `TournyStuff[29][*]`, `TournyStuff[9][*]`

```python
if this.wrapper.enabled
    and save.MenuType2 == 98
    and this._UIinventory17On[34] == 1
    and this._GenINFO[54] != 0
    and this._GenINFO[54] != 1:
    if this._GenINFO[54] == 2:
        if this._GenINFO[87] == 0:
            graphics.setFont(getFont(336))
            this._DT1 = "Loading_Match"
            t = 0
            while t < floor(3.5 * abs(Trigg("sin", 0, 1))):
                t += 1
                this._DT1 += "."
            graphics.drawString(
                this._DT1,
                round(484 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 78
            )
        else:
            for index in range(2):
                this._DRI = index
                graphics.setFont(getFont(750))
                graphics.drawString(
                    str(CustomLists.TournyStuff[24][floor(this._GenINFO[63])]), round(11
                      + 624 * index), 11
                )
                graphics.setFont(getFont(336))
                this._DT1 = str(this._GenINFO[86][floor(this._DRI)])
                if "Lava_Flame2" == this._DT1:
                    this._DT1 = "残"
                if this._GenINFO[97] == -1 and this._GenINFO[181] == 0:
                    this._DT1 += "æ"
                    if this._GenINFO[101][floor(this._DRI)][2] > 0:
                        this._DT1 += "次"
                    else:
                        this._DT1 += "欠"
                    if this._GenINFO[101][floor(this._DRI)][2] > 1:
                        this._DT1 += "次"
                    else:
                        this._DT1 += "欠"
                    if this._GenINFO[101][floor(this._DRI)][2] > 2:
                        this._DT1 += "次"
                    else:
                        this._DT1 += "欠"
                if index == 1 and this._GenINFO[181] == 1:
                    this._DT1 = str(str(this._GenINFO[182]).split("|")[floor(this._GenINFO[63])])
                if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 304:
                    getFont(336).set_letterSpacing(-1)
                graphics.drawString(
                    this._DT1,
                    round(round(168 + 624 * index)
                      - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 22
                )
                getFont(336).set_letterSpacing(0)
            if this._GenINFO[181] == 0
                and this._GenINFO[97] >= 0
                and this._GenINFO[86][0] == save.GetPlayersUsernames[floor(save.OptionsListAccount[494])]:
                graphics.setFont(getFont(750))
                graphics.drawString(
                    str(CustomLists.TournyStuff[9][floor(this._GenINFO[63])]), 17, 448
                )
                if this._GenINFO[97] < 5:
                    this._DT1 = "16,8,4,2,1"
                    graphics.setFont(getFont(109))
                    graphics.drawString(
                        "Your_match_is_live_on_PG._"
                          + floor(1 + this._GenINFO[98]
                          / this._DT1.split(",")[floor(this._GenINFO[97])])
                          + "_of_the_"
                        + CustomLists.TournyStuff[13][floor(this._GenINFO[63])]
                          + "_Bracket", 41, 450
                    )
                else:
                    graphics.setFont(getFont(109))
                    graphics.drawString(
                        "Your_match_is_live_on_the_Last_32_of_the_"
                        + CustomLists.TournyStuff[13][floor(this._GenINFO[63])]
                          + "_Bracket", 41, 450
                    )
            if not (this._GenINFO[105][0] != 1
                or this._GenINFO[101][0][0] == save.GetPlayersUsernames[floor(save.OptionsListAccount[494])]
                and this._GenINFO[105][1] == 1):
                graphics.alpha = max(0, 2
                  * (100 * this._UIinventory17[50].get_scaleX() - 50))
                  / 100
                if this._GenINFO[181] == 0:
                    graphics.setFont(getFont(109))
                    this._DT1 = str(this._GenINFO[86][floor(this._GenINFO[105][1])])
                    graphics.drawString(
                        this._DT1,
                        round(521 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 93
                    )
                    graphics.alpha = max(0, 2
                      * (100 * this._UIinventory17[50].get_scaleX() - 63))
                      / 100
                    this._DT1 = "has_been_awarded|"
                    graphics.drawString(
                        this._DT1,
                        round(521 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 107
                    )
                    graphics.alpha = max(0, 2
                      * (100 * this._UIinventory17[50].get_scaleX() - 50))
                      / 100
                    graphics.setFont(fontorealz("TournyRank", round(this._GenINFO[63])))
                    if this._GenINFO[97] >= 0:
                        this._DN1 = CustomLists.TournyStuff[27][floor(this._GenINFO[97])]
                    else:
                        this._DN1 = 1
                    this._DT1 = "+" + CommaNotation(this._DN1) + "_PTS"
                    graphics.drawString(
                        this._DT1,
                        round(521 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 121
                    )
                else:
                    graphics.setFont(fontorealz("TournyRank", round(this._GenINFO[63])))
                    this._DT1 = "RAID_DEFEATED"
                    graphics.drawString(
                        this._DT1,
                        round(526 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 90
                    )
                    this._DT3 = FirebaseStorage.getPlayerRaidWinnings()
                    graphics.setFont(getFont(472))
                    this._DT1 = if "" == this._DT3 then "漏" else "漁"
                    graphics.drawString(
                        this._DT1,
                        round(526 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 105
                    )
                    if "" == this._DT3:
                        graphics.alpha = max(0, 2
                          * (100 * this._UIinventory17[50].get_scaleX() - 63))
                          / 100
                        this._DT1 = "Nothing..."
                    else:
                        this._DT1 = str(["You_shouldn't_see_this...", "A_unique_raid_pet!", "TWO_Raid_Pets!!", "ALL_3_RAID_PETS!!!"][len(this._DT3.split(","))])
                    graphics.drawString(
                        this._DT1,
                        round(526 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 126
                    )
                graphics.alpha = 1
            if this._GenINFO[181] == 0
                and this._GenINFO[106] == 1
                and this._GenINFO[103] < round(FirebaseStorage.countAllPlayerMatches() - 1):
                this._DN1 = 0
                if not FirebaseStorage.isTournamentRegisterationClosed()
                    and this._GenINFO[97] == -1
                    and this._GenINFO[101][0][2] > 1:
                    this._DN1 = 1
                if this._DN1 == 1:
                    graphics.setFont(getFont(750))
                    this._DT1 = str(CustomLists.TournyStuff[29][floor(this._GenINFO[63])])
                    graphics.drawString(
                        this._DT1,
                        round(480 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 413
                    )
                elif this._GenINFO[105][0] == 1:
                    graphics.alpha = max(0, min(100, 2
                      * (100 * this._UIinventory17[50].get_scaleX() - 25)))
                      / 100
                    graphics.setFont(getFont(750))
                    this._DT1 = str(CustomLists.TournyStuff[29][floor(this._GenINFO[63])])
                    graphics.drawString(
                        this._DT1,
                        round(480 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2),
                        round(400 + 13 * max(0, min(1, 0.02
                          * (100 * this._UIinventory17[50].get_scaleX() - 25))))
                    )
                    graphics.alpha = 1
        graphics.setFont(getFont(750))
        graphics.drawString(
            str(CustomLists.TournyStuff[20][floor(this._GenINFO[63])]), 858, 435
        )
    elif this._GenINFO[54] == -1:
        graphics.setFont(getFont(750))
        if this._GenINFO[113] != FirebaseStorage.getShopDay():
            this._TRIGGEREDtext = "md"
            this._customEvent_TournyStuff()
        if save.OptionsListAccount[516] < FirebaseStorage.getShopDay()
            and FirebaseStorage.getShopDay() >= 1:
            if isMouseDown() and IsXYmouseWithinBounds(153, 278, 12, 53) == 1:
                this._DT1 = "春"
            else:
                this._DT1 = "映"
            graphics.drawString(this._DT1, 161, 17)
        elif FirebaseStorage.getShopDay() >= 1:
            if this._GenINFO[131] == 0:
                this._GenINFO[131] = Stuff2("GemRewardfromPetMart", FirebaseStorage.getShopDay(), 0)
            graphics.drawString("昔", 147, 13)
            graphics.setFont(getFont(564))
            graphics.drawString("/", 170, 23)
            graphics.drawString(this._GenINFO[131] + "_GEMS", 194, 28)
        graphics.setFont(getFont(750))
        graphics.drawString("=", 926, 12)
        graphics.setFont(getFont(220))
        graphics.drawString("[|||||]", 15, 15)
        graphics.drawString("*", 21, 19)
        graphics.drawString(
            str(CommaNotation(FirebaseStorage.getMyStars())), 47, 22
        )
        graphics.setFont(getFont(109))
        graphics.drawString("팸", 15, 58)
        this._DN1 = 86400
            * floor((14400 + save.TimeAway.GlobalTime) / 86400)
              + 86400 - (14400 + save.TimeAway.GlobalTime)
        this._DT1 = if this._DN1 > 3600 then "New_Pets_in_"
          + ceil(this._DN1 / 3600) + "_Hours" else "New_Pets_in_"
          + ceil(this._DN1 / 60) + "_Minutes"
        graphics.drawString(this._DT1, 37, 65)
        graphics.setFont(getFont(750))
        graphics.drawString("飽", 676, 12)
        if this._GenINFO[114] == 1:
            if this._GenINFO[192] == 1:
                graphics.setFont(getFont(336))
                this._DT1 = "Upgrading_Pet"
                t = 0
                while t < floor(3.5 * abs(Trigg("sin", 0, 1))):
                    t += 1
                    this._DT1 += "."
                graphics.drawString(
                    this._DT1,
                    round(800 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 23
                )
                graphics.setFont(getFont(109))
                this._DT1 = "PetMart+_shipment_en_route!"
                graphics.drawString(
                    this._DT1,
                    round(800 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 55
                )
                this._DL2 = FirebaseStorage.getCompanionInfoMe()
                this._DN7 = 0
                for index2 in range(len(this._DL2)):
                    this._DN7 = round(this._DN7 + str(this._DL2[index2]).split(",")[4])
                if this._DN7 > this._GenINFO[115]:
                    PlaySound("aBuyPet")
                    this._GenINFO[114] = 0
                    this._GenINFO[115] = this._DN7
                    this._GenINFO[110] = -1
            else:
                graphics.setFont(getFont(336))
                this._DT1 = "Buying_Pet"
                t = 0
                while t < floor(3.5 * abs(Trigg("sin", 0, 1))):
                    t += 1
                    this._DT1 += "."
                graphics.drawString(
                    this._DT1,
                    round(800 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 23
                )
                graphics.setFont(getFont(109))
                this._DT1 = "PetMart_shipment_en_route!"
                graphics.drawString(
                    this._DT1,
                    round(800 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 55
                )
                if len(FirebaseStorage.getCompanionInfoMe()) > this._GenINFO[115]:
                    PlaySound("aBuyPet")
                    this._GenINFO[114] = 0
                    this._GenINFO[115] = len(FirebaseStorage.getCompanionInfoMe())
                    this._GenINFO[110] = -1
        else:
            if this._GenINFO[110] == -1:
                if Trigg("sin", 0, 0.42) > -0.1:
                    graphics.alpha = max(0, min(100, 800
                      * (Trigg("sin", 0, 0.42) - -0.1)))
                      / 100
                    if this._GenINFO[192] == 1:
                        graphics.drawString("彷", 712, 18)
                    else:
                        graphics.drawString("養", 732, 18)
                else:
                    graphics.alpha = max(0, min(100, 800
                      * (-0.1 - Trigg("sin", 0, 0.42))))
                      / 100
                    if this._GenINFO[192] == 1:
                        graphics.drawString("届", 695, 15)
                    else:
                        graphics.drawString("赞", 695, 15)
                graphics.alpha = 1
            elif FirebaseStorage.getMyStars() < FirebaseStorage.getShopData()[floor(this._GenINFO[110])][2]
                and this._GenINFO[192] == 0
                or FirebaseStorage.getMyStars() < FirebaseStorage.getLevelUpData()[floor(this._GenINFO[110])][2]
                and this._GenINFO[192] == 1:
                graphics.drawString("씨", 741, 19)
            elif this._GenINFO[192] == 1:
                if this._GenINFO[109][round(this._GenINFO[110] + 1)] in this._GenINFO[194]:
                    if this._GenINFO[109][round(this._GenINFO[110] + 1)] in this._GenINFO[207]:
                        graphics.drawString("悩", 715, 14)
                    else:
                        graphics.drawString("祈", 733, 15)
                        graphics.setFont(getFont(259))
                        i = save.MonsterDefinitionsGET
                        this._DT1 = str(i[str(CustomLists.CompanionDB[floor(this._GenINFO[109][round(this._GenINFO[110] + 1)])][0])].Name).toUpperCase()
                        graphics.drawString(
                            (this._DT1 += "+"),
                            round(803 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), 29
                        )
                else:
                    graphics.drawString("爵", 715, 21)
            elif this._GenINFO[109][round(this._GenINFO[110] + 1)] in this._GenINFO[194]:
                graphics.drawString("館", 715, 14)
            else:
                graphics.drawString("首", 733, 15)
                graphics.setFont(getFont(259))
                i = save.MonsterDefinitionsGET
                this._DT1 = str(i[str(CustomLists.CompanionDB[floor(this._GenINFO[109][round(this._GenINFO[110] + 1)])][0])].Name).toUpperCase()
                graphics.drawString(
                    this._DT1,
                    round(803 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 29
                )
            graphics.setFont(getFont(750))
            if this._GenINFO[110] == 0:
                graphics.drawString("申", 286, 80)
            elif this._GenINFO[110] > 0:
                graphics.drawString("由", round(558
                  + 195 * (this._GenINFO[110]
                  - 1 - 2 * floor((this._GenINFO[110] - 1) / 2))), round(80
                  + 193 * floor((this._GenINFO[110] - 1)
                  / 2)))
        if this._GenINFO[118] == -1:
            graphics.setFont(getFont(754))
            graphics.drawString("\\", 30, 87)
        else:
            if this._GenINFO[121] == 1:
                graphics.setFont(getFont(220))
                graphics.drawString("\\", 166, 186)
            else:
                graphics.setFont(getFont(756))
                getFont(756).set_letterSpacing(-1)
                this._DT1 = str(CustomLists.EvolvingBundles[floor(this._GenINFO[118])][5])
                for index3 in range(5):
                    if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 254 - getFont(755).getTextWidth("$" + round(CustomLists.EvolvingBundles[floor(this._GenINFO[118])][3] - 1) + "*") / Engine.SCALE:
                        getFont(756).set_letterSpacing(round(-1 * (index3 + 1)))
                graphics.drawString(this._DT1, 22, 87)
                getFont(756).set_letterSpacing(0)
                graphics.setFont(getFont(755))
                this._DT1 = "$" + round(CustomLists.EvolvingBundles[floor(this._GenINFO[118])][3]
                  - 1) + "*"
                graphics.drawString(
                    this._DT1,
                    round(278 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE), 85
                )
            graphics.setFont(getFont(754))
            this._DN1 = CustomLists.EvolvingBundles[floor(this._GenINFO[118])][2]
            this._DT1 = str(round(this._DN1))
            this._DT2 = "["
            t = 0
            while t < floor(max(0, round(len(this._DT1) - 3))):
                t += 1
                this._DT2 += "|"
            this._DT2 += "]"
            graphics.drawString(this._DT2, 22, 116)
            getFont(754).set_letterSpacing(-2)
            graphics.drawString(this._DT1, 59, 120)
            getFont(754).set_letterSpacing(0)
            graphics.setFont(getFont(261))
            this._DN1 = CustomLists.EvolvingBundles[floor(this._GenINFO[118])][1]
            this._DT1 = str(round(this._DN1))
            this._DT2 = "<"
            t = 0
            while t < floor(max(0, round(len(this._DT1) - 4))):
                t += 1
                this._DT2 += "="
            this._DT2 += ">"
            graphics.drawString(this._DT2, 22, 151)
            getFont(261).set_letterSpacing(-2)
            graphics.drawString(this._DT1, 59, 155)
            getFont(261).set_letterSpacing(0)
        if this._GenINFO[119] == 1:
            graphics.setFont(getFont(754))
            graphics.drawString("-", 18, 84)
            graphics.setFont(getFont(336))
            getFont(336).set_letterSpacing(-1)
            this._DT1 = "Verifying_Purchase"
            t = 0
            while t < floor(3.5 * abs(Trigg("sin", 0, 1))):
                t += 1
                this._DT1 += "."
            graphics.drawString(
                this._DT1,
                round(149 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 87
            )
            getFont(336).set_letterSpacing(0)
        t = 0
        while t < 6:
            n = t
            t += 1
            if n == 0 and this._GenINFO[118] == -1:
                graphics.setFont(getFont(259))
                this._DT1 = "YOU_BOUGHT_'EM_ALL"
                graphics.drawString(
                    this._DT1,
                    round(this._GenINFO[112][n][0]
                      + (134 - 38 * floor((98 + n) / 100))
                      - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(this._GenINFO[112][n][1]
                      + (334 - 193 * floor((98 + n) / 100)))
                )
                graphics.setFont(getFont(109))
                this._DT1 = "..._now_go_win_the_Tournament!"
                graphics.drawString(
                    this._DT1,
                    round(this._GenINFO[112][n][0]
                      + (134 - 38 * floor((98 + n) / 100))
                      - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(this._GenINFO[112][n][1]
                      + (358 - 193 * floor((98 + n) / 100)))
                )
            else:
                this._DRI = n
                if Trigg("sin", -0.009 * n, 0.42) > -0.1:
                    graphics.alpha = max(0, min(100, 800
                      * (Trigg("sin", -0.009 * n, 0.42) - -0.1)))
                      / 100
                    graphics.setFont(getFont(259))
                    i = save.MonsterDefinitionsGET
                    this._DT1 = str(i[str(CustomLists.CompanionDB[floor(this._GenINFO[109][n])][0])].Name).toUpperCase()
                    if this._GenINFO[192] == 1 and n != 0:
                        this._DT1 += "+"
                    if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 177:
                        getFont(259).set_letterSpacing(-1)
                    graphics.drawString(
                        this._DT1,
                        round(this._GenINFO[112][n][0]
                          + (134 - 38 * floor((98 + n) / 100))
                          - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), round(this._GenINFO[112][n][1]
                          + (334 - 193 * floor((98 + n) / 100)))
                    )
                    getFont(259).set_letterSpacing(0)
                    graphics.setFont(getFont(753))
                    this._DT1 = if this._GenINFO[192] == 1 and n != 0
                        then "*temp" + CustomLists.CompanionDB[floor(this._GenINFO[109][n])][7]
                          + "__>temp" + CustomLists.CompanionDB[floor(this._GenINFO[109][n])][9]
                        else "*temp" + CustomLists.CompanionDB[floor(this._GenINFO[109][n])][7]
                    graphics.drawString(
                        this._DT1,
                        round(this._GenINFO[112][n][0]
                          + (134 - 38 * floor((98 + n) / 100))
                          - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), round(this._GenINFO[112][n][1]
                          + (356 - 193 * floor((98 + n) / 100)))
                    )
                else:
                    graphics.alpha = max(0, min(100, 800
                      * (-0.1 - Trigg("sin", -0.009 * n, 0.42))))
                      / 100
                    graphics.setFont(getFont(336))
                    graphics.drawString("褓", round(this._GenINFO[112][n][0]
                      + 3), round(this._GenINFO[112][n][1]
                      + (327 - 193 * floor((98 + n) / 100))))
                    graphics.setFont(getFont(223))
                    this._DT1 = if this._GenINFO[192] == 1 and n != 0
                        then str(CustomLists.CompanionDB[floor(this._GenINFO[109][n])][10])
                        else str(CustomLists.CompanionDB[floor(this._GenINFO[109][n])][1])
                    this._DT1 = StringTools.replace(this._DT1, "{", "+")
                    this._DL1 = []
                    this._DL1.push(210 - 77 * floor((98 + n) / 100))
                    this._DL1.push(0)
                    this._DL1.push("")
                    this._Fonto = getFont(223)
                    this._DL1.push(this._Fonto)
                    this._DL2 = linesofText(this._DT1, this._DL1)
                    graphics.setFont(this._Fonto)
                    for index4 in range(len(this._DL2)):
                        graphics.drawString(
                            str(this._DL2[index4]),
                            round(this._GenINFO[112][floor(this._DRI)][0]
                              + (158 - 38 * floor((98 + this._DRI) / 100))
                              + -graphics.font.getTextWidth(str(this._DL2[index4]))
                              / Engine.SCALE / 2), round(round(this._GenINFO[112][floor(this._DRI)][1]
                              + (349 - 193 * floor((98 + this._DRI) / 100)))
                              + 16 * index4 - 8 * (len(this._DL2)
                              - 1))
                        )
                graphics.alpha = 1
        graphics.alpha = 1
        for n in range(5):
            this._DRI = n
            if FirebaseStorage.hasPurchasedItem(round(n))
                and this._GenINFO[192] == 0
                or FirebaseStorage.hasPurchasedLevelUp(round(n))
                and this._GenINFO[192] == 1:
                graphics.setFont(getFont(220))
                this._DT1 = "\\"
                graphics.drawString(
                    this._DT1,
                    round(this._GenINFO[112][round(this._DRI + 1)][0]
                      + (264 - 77 * floor((99 + this._DRI) / 100))
                      - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE), round(this._GenINFO[112][round(this._DRI + 1)][1]
                      + (4 - 0 * floor((99 + n) / 100)))
                )
                if this._UIinventory17On[53][n + 1] == 1:
                    this._UIinventory17[53][n + 1].set_alpha(0)
            else:
                this._DL1 = if this._GenINFO[192] == 1
                    then FirebaseStorage.getLevelUpData()[floor(this._DRI)]
                    else FirebaseStorage.getShopData()[floor(this._DRI)]
                graphics.setFont(getFont(220))
                this._DT1 = CommaNotation(this._DL1[2]) + "^"
                graphics.drawString(
                    this._DT1,
                    round(this._GenINFO[112][round(this._DRI + 1)][0]
                      + (264 - 77 * floor((99 + this._DRI) / 100))
                      - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE), round(this._GenINFO[112][round(this._DRI + 1)][1]
                      + (6 - 0 * floor((99 + n) / 100)))
                )
                if this._DL1[1] != this._DL1[2]:
                    graphics.alpha = 0.75
                    this._DT2 = str(CommaNotation(this._DL1[1]))
                    graphics.drawString(
                        this._DT2,
                        round(this._GenINFO[112][round(this._DRI
                          + 1)][0] + (264 - 77 * floor((99 + this._DRI)
                          / 100)) - (graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE + (graphics.font.getTextWidth(this._DT2)
                          / Engine.SCALE + 6))), round(this._GenINFO[112][round(this._DRI
                          + 1)][1] + (6 - 0 * floor((99 + n)
                          / 100)))
                    )
                    graphics.alpha = 1
                    graphics.drawString(
                        "$",
                        round(this._GenINFO[112][round(this._DRI
                          + 1)][0] + (264 - 77 * floor((99 + this._DRI)
                          / 100)) - (graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE + (graphics.font.getTextWidth(this._DT2)
                          / Engine.SCALE + 6) + graphics.font.getTextWidth("$")
                          / Engine.SCALE / 2) + graphics.font.getTextWidth(this._DT2)
                          / Engine.SCALE / 2), round(this._GenINFO[112][round(this._DRI
                          + 1)][1] + (6 - 0 * floor((99 + n)
                          / 100)))
                    )
                if this._UIinventory17On[53][n + 1] == 1:
                    this._UIinventory17[53][n + 1].set_alpha(1)
                    this._UIinventory17[53][n
                      + 1].set_rotation(12 * Trigg("sin", 0 * n, 0.7))
```

**Uses:** `CommaNotation`, `IsXYmouseWithinBounds`, `PlaySound`, `Stuff2`, `Trigg`, `_customEvent_TournyStuff`, `drawString`, `fontorealz`, `getTextWidth`, `get_scaleX`, `linesofText`, `push`, `setFont`, `set_alpha`, `set_letterSpacing`, `set_rotation`, `split`, `toUpperCase`  
**Reads:** `CustomLists`, `GetPlayersUsernames`, `MenuType2`, `MonsterDefinitionsGET`, `OptionsListAccount`, `TimeAway`  

### _event_8

**Tables:** `CompanionDB[*][0]`, `EvolvingBundles[*][4]`, `TournyRewards`, `TournyRewards[*]`, `TournyRewards[*][*]`

```python
if this.wrapper.enabled and save.MenuType2 == 98 and this._UIinventory17On[34] == 1:
    if this._GenINFO[54] == 0:
        if IsXYmouseWithinBounds(924, 960, 0, 35) == 1:
            save.MenuType2 = 0
        if IsXYmouseWithinBounds(588, 914, 366, 410) == 1
            and this._GenINFO[62] == 1
            and this._GenINFO[116] == 1:
            if save.OptionsListAccount[494] > 0 and getMouseX() < 742:
                save.OptionsListAccount[494] = round(save.OptionsListAccount[494] - 1)
            elif save.OptionsListAccount[494] < round(len(save.GetPlayersUsernames) - 1)
                and getMouseX() > 741:
                save.OptionsListAccount[494] = round(save.OptionsListAccount[494] + 1)
            this._GenINFO[57] = save.GetPlayersUsernames[floor(save.OptionsListAccount[494])]
        if IsXYmouseWithinBounds(422, 535, 362, 452) == 1 and this._GenINFO[62] == 1:
            this._GenINFO[107].growTo(4, 2.3, 0, Easing.linear)
            this._GenINFO[107].growTo(3, 3, 2.2, Easing.elasticOut)
        if (IsXYmouseWithinBounds(918, 950, 45, 81) == 1 or IsXYmouseWithinBounds(0, 75, 0, 75) == 1 and this._GenINFO[181] == 0 or IsXYmouseWithinBounds(868, 914, 30, 85) == 1 or IsXYmouseWithinBounds(864, 947, 79, 115) == 1 and this._GenINFO[62] == 1)
            and (this._GenINFO[57] == save.GetPlayersUsernames[floor(save.OptionsListAccount[494])] or "zzyzxRAID" == this._GenINFO[57]):
            this._DN7 = 1
            if this._GenINFO[181] == 1:
                if this._GenINFO[62] == 0:
                    this._GenINFO[62] = 1
                    this._GenINFO[116] = 0
                    this._GenINFO[184][0].disableActorDrawing()
                    this._GenINFO[184][1].disableActorDrawing()
                    this._GenINFO[184][2].disableActorDrawing()
                else:
                    this._GenINFO[62] = 0
            else:
                if this._GenINFO[62] == 0:
                    this._DN7 = 0
                    this._GenINFO[62] = 1
                    this._GenINFO[66] = -1
                    this._GenINFO[67] = -1
                    this._GenINFO[116] = 0
                    if IsXYmouseWithinBounds(0, 75, 0, 75) == 1:
                        this._GenINFO[116] = 3
                        AdjustImgInst("width", this._UIinventory17[61][0], 60)
                        AdjustImgInst("height", this._UIinventory17[61][0], 60)
                        GrowImgInstREAL(this._UIinventory17[61][0], 115, 115, 1.3, "Bounce Out")
                        AdjustImgInst("width", this._UIinventory17[61][1], 60)
                        AdjustImgInst("height", this._UIinventory17[61][1], 60)
                        GrowImgInstREAL(this._UIinventory17[61][1], 115, 115, 1.3, "Bounce Out")
                        setXForImage(this._UIinventory17[61][1], 8)
                        moveImageTo(this._UIinventory17[61][1], 7, -3, 0.8, Easing.backOut)
                        this._GenINFO[134] = []
                        for s in range(len(this._UIinventory17[62])):
                            if this._UIinventory17On[62][s] == 1:
                                removeImage(this._UIinventory17[62][s])
                                this._UIinventory17On[62][s] = 0
                        this._UIinventory17[62] = []
                        this._UIinventory17On[62] = []
                        for s in range(len(CustomLists.TournyRewards)):
                            this._DRI = s
                            for s in range(floor(min(len(CustomLists.TournyRewards[floor(this._DRI)]), round(save.Research[13][floor(this._DRI)] + 1)))):
                                this._GenINFO[134].push(CustomLists.TournyRewards[floor(this._DRI)][s])
                                this._UIinventory17[62].push(addImgInst(CustomLists.TournyRewards[floor(this._DRI)][s]
                                  + "_x1.png"))
                                this._UIinventory17On[62].push(0)
                                GrowImgInstREAL(this._UIinventory17[62][round(len(this._UIinventory17[62])
                                  - 1)], 0, 0, 0, "OriginCentered")
                        for s in range(len(this._UIinventory17[62])):
                            AdjustImgInst("width", this._UIinventory17[62][s], 30)
                            AdjustImgInst("height", this._UIinventory17[62][s], 30)
                            attachImageToActor(this._UIinventory17[62][s], this.actor, round(440
                              + 72 * round(s - 7 * floor(s / 7))), round(140
                              + 72 * floor(s / 7)), 1)
                            GrowImgInstREAL(this._UIinventory17[62][s], 200, 200, 0.3
                              + 0.03 * s, "Back Out")
                            this._UIinventory17On[62][s] = 1
                    this._GenINFO[107].setAnimation("Pet9")
                    this._GenINFO[107].ActorEvents_1._MonsterType = "Pet9"
                    this._GenINFO[107].ActorEvents_1._MovingFrame = 6
                    this._GenINFO[107].ActorEvents_1._LeashSize = 0
                    this._GenINFO[107].growTo(1.3, 1.3, 0, Easing.linear)
                    this._GenINFO[107].growTo(3, 3, 0.25, Easing.expoOut)
                    this._GenINFO[107].enableActorDrawing()
                    this._GenINFO[72].disableActorDrawing()
                if IsXYmouseWithinBounds(868, 914, 30, 85) == 1:
                    this._DN7 = 1
                if this._DN7 == 1:
                    if IsXYmouseWithinBounds(868, 914, 30, 85) == 1:
                        if this._GenINFO[116] != 2:
                            this._GenINFO[116] = 1
                            this._GenINFO[179].growTo(-1.7, 0.6, 0, Easing.linear)
                            this._GenINFO[179].growTo(-1, 1, 1.3, Easing.elasticOut)
                        else:
                            this._GenINFO[116] = 2
                    if IsXYmouseWithinBounds(0, 75, 0, 75) == 1
                        and this._GenINFO[116] != 3:
                        this._GenINFO[116] = 3
                    elif this._GenINFO[116] == 0:
                        this._GenINFO[116] = 1
                    elif this._GenINFO[116] == 1:
                        this._GenINFO[116] = 2
                        this._GenINFO[179].ActorEvents_1._LeashSize = 1
                        for index in range(3):
                            this._DN1 = round(this._GenINFO[177] + index)
                            this._GenINFO[122][index].setAnimation(str(CustomLists.CompanionDB[floor(this._DN1)][0]))
                            this._GenINFO[122][index].ActorEvents_1._MonsterType = str(CustomLists.CompanionDB[floor(this._DN1)][0])
                            temp = save.MonsterDefinitionsGET
                            temp = temp[this._GenINFO[122][index].ActorEvents_1._MonsterType].MovingFrame
                            this._GenINFO[122][index].ActorEvents_1._MovingFrame = temp
                            o = save.MonsterDefinitionsGET
                            o = o[this._GenINFO[122][index].ActorEvents_1._MonsterType].DeathFrame
                            this._GenINFO[122][index].ActorEvents_1._DeathFrame = o
                            this._GenINFO[122][index].ActorEvents_1._LeashSize = 0
                            this._GenINFO[122][index].setXCenter(513 + 160 * index)
                            this._GenINFO[122][index].setY(260
                              + -1 * this._GenINFO[122][index].getHeight())
                            this._GenINFO[122][index].setCurrentFrame(floor(max(0, 2
                              - index)))
                            this._GenINFO[122][index].growTo(1.3, 1.3, 0, Easing.linear)
                            this._GenINFO[122][index].growTo(2, 2, 0.25, Easing.expoOut)
                            this._GenINFO[122][index].enableActorDrawing()
                    elif this._GenINFO[116] == 2 or this._GenINFO[116] == 3:
                        this._GenINFO[179].ActorEvents_1._LeashSize = 0
                        GrowImgInstREAL(this._UIinventory17[61][0], 100, 100, 1.25, "Strong Out")
                        GrowImgInstREAL(this._UIinventory17[61][1], 100, 100, 1.25, "Strong Out")
                        moveImageTo(this._UIinventory17[61][1], 7, 8, 0.1, Easing.backIn)
                        this._GenINFO[62] = 0
                        this._GenINFO[107].disableActorDrawing()
                        if this._GenINFO[66] >= 0:
                            this._GenINFO[72].disableActorDrawing()
                        this._GenINFO[122][0].disableActorDrawing()
                        this._GenINFO[122][1].disableActorDrawing()
                        this._GenINFO[122][2].disableActorDrawing()
                        this._GenINFO[122][3].disableActorDrawing()
                        this._GenINFO[122][4].disableActorDrawing()
                        this._GenINFO[122][5].disableActorDrawing()
                        this._GenINFO[122][6].disableActorDrawing()
                        this._GenINFO[122][7].disableActorDrawing()
                        for index2 in range(len(this._UIinventory17[62])):
                            if this._UIinventory17On[62][index2] == 1:
                                this._UIinventory17[62][index2].set_alpha(0)
        if IsXYmouseWithinBounds(842, 943, 112, 152) == 1 and this._GenINFO[181] == 1:
            this._GenINFO[66] = -1
            this._GenINFO[57] = "zzyzxRAID"
            if this._GenINFO[183] == 0:
                this._GenINFO[183] = 1
                this._TRIGGEREDtext = "d"
            else:
                this._GenINFO[183] = 0
                this._TRIGGEREDtext = "e"
            this._customEvent_TournyStuff2()
        if IsXYmouseWithinBounds(161, 303, 432, 468) == 1:
            if this._GenINFO[181] == 0:
                this._GenINFO[183] = 0
                this._GenINFO[181] = 1
                this._TRIGGEREDtext = "c"
            else:
                this._GenINFO[181] = 0
                this._GenINFO[57] = save.GetPlayersUsernames[floor(save.OptionsListAccount[494])]
                this._GenINFO[65] = this._GenINFO[76]
                this._GenINFO[56] = this._GenINFO[99]
                this._GenINFO[183] = 0
                this._TRIGGEREDtext = "e"
            this._customEvent_TournyStuff2()
            this._GenINFO[66] = -1
            this._TRIGGEREDtext = "c"
            this._customEvent_TournyStuff()
            this._TRIGGEREDtext = "d"
            this._customEvent_TournyStuff()
            if this._GenINFO[181] == 1:
                this._GenINFO[179].disableActorDrawing()
            else:
                this._GenINFO[179].enableActorDrawing()
        if this._GenINFO[63] > 0 and IsXYmouseWithinBounds(21, 72, 86, 130) == 1:
            this._GenINFO[63] = round(this._GenINFO[63] - 1)
            if this._GenINFO[181] == 1:
                this._GenINFO[65] = this._GenINFO[63]
                this._TRIGGEREDtext = "c"
                this._customEvent_TournyStuff2()
                this._GenINFO[74] = "clearname"
        if this._GenINFO[63] < round(this._GenINFO[75] - 1)
            and IsXYmouseWithinBounds(363, 403, 87, 130) == 1:
            this._GenINFO[63] = round(this._GenINFO[63] + 1)
            if this._GenINFO[181] == 1:
                this._GenINFO[65] = this._GenINFO[63]
                this._TRIGGEREDtext = "c"
                this._customEvent_TournyStuff2()
                this._GenINFO[74] = "clearname"
        if this._GenINFO[62] == 1 and this._GenINFO[116] == 3:
            if IsXYmouseWithinBounds(419, 943, 335, 368) == 1:
                this._DL1 = FirebaseStorage.getAvailableTournamentBackgrounds()
                if getMouseX() < 680 and this._GenINFO[209] != 0:
                    this._GenINFO[209] = this._DL1[round(this._DL1.indexOf(this._GenINFO[209])
                      - 1)]
                elif this._GenINFO[209] != this._DL1[round(len(this._DL1) - 1)]:
                    this._GenINFO[209] = this._DL1[round(this._DL1.indexOf(this._GenINFO[209])
                      - -1)]
                save.OptionsListAccount[614] = round(this._GenINFO[209])
                FirebaseStorage.setTournamentBackground(round(this._GenINFO[209]))
            else:
                for s in range(len(this._UIinventory17[62])):
                    if this._UIinventory17On[62][s] == 1:
                        this._DN1 = this._UIinventory17[62][s].get_x() / Engine.SCALE
                        this._DN2 = this._UIinventory17[62][s].get_y() / Engine.SCALE
                        if IsXYmouseWithinBounds(this._DN1 + -36, this._DN1 + 36, this._DN2 + -36, this._DN2 + 36) == 1:
                            r = str(this._GenINFO[134][s])
                            temp = save.OtherPlayers
                            temp = temp[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                            o = save.OtherPlayers
                            o = o[str(save.UserInfo[0])].getXCenter() - 16
                            s = save.OtherPlayers
                            DropSomething(
                                r, 1, 0, 0, 2, temp, 0, o,
                                s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                            )
                            save.MenuType2 = 0
        if this._GenINFO[181] == 0
            and FirebaseStorage.statusAllPlayerMatches() == 1
            and this._GenINFO[63] == this._GenINFO[76]
            and save.OptionsListAccount[493] != FirebaseStorage.getPlayerMatchDay():
            if IsXYmouseWithinBounds(116, 300, 135, 170) == 1:
                this._TRIGGEREDtext = "a"
                this._customEvent_TournyStuff2()
        elif this._GenINFO[181] == 1
            and FirebaseStorage.statusPlayerRaid() == 1
            and this._GenINFO[63] == FirebaseStorage.getPlayerRaidDifficulty()
            and save.OptionsListAccount[610] != FirebaseStorage.getPlayerRaidDay():
            if IsXYmouseWithinBounds(116, 300, 135, 170) == 1:
                this._TRIGGEREDtext = "f"
                this._customEvent_TournyStuff2()
        elif this._GenINFO[181] == 0
            and this._GenINFO[63] == this._GenINFO[76]
            and FirebaseStorage.isRegisteredForCurrentTournament() == 0
            and FirebaseStorage.isTournamentRegisterationClosed() == 0:
            if IsXYmouseWithinBounds(238, 351, 134, 175) == 1:
                FirebaseStorage.registerForTournament(
                    round(save.OptionsListAccount[494]), 0
                )
                this._GenINFO[117] = 1
                if save.OptionsListAccount[511] < round(FirebaseStorage.getTournamentDay() + 1):
                    save.OptionsListAccount[511] = round(FirebaseStorage.getTournamentDay()
                      + 1)
                    save.OptionsListAccount[498] = round(save.OptionsListAccount[498]
                      + 1)
                    if Summoning("EventShopOwned", 41, 0) == 1:
                        save.OptionsListAccount[75] = round(save.OptionsListAccount[75]
                          + 1000)
                    if Summoning("EventShopOwned", 46, 0) == 1:
                        save.Research[7][3] += 43200
        elif this._GenINFO[181] == 1
            and this._GenINFO[63] <= FirebaseStorage.getHighestUnlockedRaid()
            and FirebaseStorage.isRegisteredForCurrentRaid() == 0
            and FirebaseStorage.isRaidRegisterationClosed() == 0:
            if IsXYmouseWithinBounds(238, 351, 134, 175) == 1:
                FirebaseStorage.registerForRaid(
                    round(save.OptionsListAccount[494]), round(this._GenINFO[63])
                )
                this._GenINFO[191] = 1
                if save.OptionsListAccount[611] < round(round(FirebaseStorage.getCurrentRaidDay()) + 1):
                    save.OptionsListAccount[611] = round(round(FirebaseStorage.getCurrentRaidDay())
                      + 1)
                    save.OptionsListAccount[612] = round(save.OptionsListAccount[498]
                      + 1)
        elif IsXYmouseWithinBounds(32, 206, 136, 170) == 1:
            if this._GenINFO[181] == 0:
                if FirebaseStorage.getTournamentDay() != 0:
                    this._GenINFO[108] = 0
                    this._TRIGGEREDtext = "cegf"
                    this._customEvent_TournyStuff()
            elif this._GenINFO[181] == 1
                and round(FirebaseStorage.getCurrentRaidDay()) != 0:
                this._TRIGGEREDtext = "f"
                this._customEvent_TournyStuff2()
        if IsXYmouseWithinBounds(20, 371, 194, 398) == 1 and this._GenINFO[62] == 0:
            if this._GenINFO[181] == 1:
                if FirebaseStorage.statusRaidLeaderboard(round(this._GenINFO[63])) == 1
                    and not FirebaseStorage.isRaidRegisterationClosed()
                    and len(FirebaseStorage.getRaidLeaderboard(round(this._GenINFO[63]))) != 0:
                    this._DN1 = round(floor((getMouseY() - 193) / 26)
                      + this._GenINFO[70])
                    if this._DN1 < len(FirebaseStorage.getRaidLeaderboard(round(this._GenINFO[63]))):
                        this._DL1 = FirebaseStorage.deepCopyList(FirebaseStorage.getRaidLeaderboard(round(this._GenINFO[63]))[floor(this._DN1)])
                        this._DT1 = str(this._DL1[0])
                        if this._GenINFO[57] == this._DT1:
                            this._TRIGGEREDtext = "c"
                            this._customEvent_TournyStuff2()
                        else:
                            this._GenINFO[57] = this._DT1
                            this._GenINFO[65] = this._GenINFO[63]
                            this._GenINFO[206] = this._DL1[1]
                            this._GenINFO[56] = []
                            for index3 in range(len(str(this._DL1[2]).split(";"))):
                                this._GenINFO[56].push(str(this._DL1[2]).split(";")[index3])
                        if this._GenINFO[181] == 1:
                            this._GenINFO[66] = -1
                            this._GenINFO[183] = 0
                            this._TRIGGEREDtext = "e"
                            this._customEvent_TournyStuff2()
            elif FirebaseStorage.statusTournamentLeaderboard(round(this._GenINFO[63])) == 1
                and not FirebaseStorage.isTournamentRegisterationClosed()
                and len(FirebaseStorage.getTournamentLeaderboard(round(this._GenINFO[63]))) != 0:
                this._DN1 = round(floor((getMouseY() - 193) / 26) + this._GenINFO[70])
                this._DL1 = FirebaseStorage.deepCopyList(FirebaseStorage.getTournamentLeaderboard(round(this._GenINFO[63]))[floor(this._DN1)])
                this._DT1 = str(this._DL1[0])
                if this._GenINFO[57] == this._DT1:
                    this._GenINFO[57] = save.GetPlayersUsernames[floor(save.OptionsListAccount[494])]
                    this._GenINFO[65] = this._GenINFO[76]
                    this._GenINFO[56] = this._GenINFO[99]
                else:
                    this._GenINFO[57] = this._DT1
                    this._GenINFO[65] = this._GenINFO[63]
                    this._GenINFO[104] = this._DL1[1]
                    this._GenINFO[56] = []
                    for index4 in range(round(len(this._DL1) - 2)):
                        if "," in str(this._DL1[index4 + 2]):
                            this._GenINFO[56].push(str(this._DL1[index4 + 2]))
                        else:
                            this._GenINFO[56].push(this._DL1[index4 + 2] + ",0")
                if this._GenINFO[181] == 1:
                    this._GenINFO[66] = -1
                    this._GenINFO[183] = 0
                    this._TRIGGEREDtext = "e"
                    this._customEvent_TournyStuff2()
        if not (IsXYmouseWithinBounds(423, 900, 194, 450) != 1
            or this._GenINFO[62] != 0
            or this._GenINFO[181] == 1
            and this._GenINFO[183] == 1):
            this._DN1 = round(
                floor((getMouseX() - 420) / 244) + 2
                * (floor((getMouseY() - 193) / 26) + this._GenINFO[60])
            )
            if "zzyzxRAID" == this._GenINFO[57]:
                this._DN1 = round(len(this._GenINFO[56]) - (this._DN1 + 1))
            if this._DN1 < len(this._GenINFO[56]) and this._DN1 >= 0:
                if str(this._GenINFO[56][floor(this._DN1)]).split(",")[0] == this._GenINFO[66]:
                    this._GenINFO[66] = -1
                    this._GenINFO[193] = 0
                else:
                    this._GenINFO[66] = str(this._GenINFO[56][floor(this._DN1)]).split(",")[0]
                    this._GenINFO[193] = str(this._GenINFO[56][floor(this._DN1)]).split(",")[1]
        if IsXYmouseWithinBounds(780, 955, 84, 126) == 1
            and this._GenINFO[62] == 0
            and this._GenINFO[181] == 0:
            this._TRIGGEREDtext = "cmn"
            this._customEvent_TournyStuff()
        if not (IsXYmouseWithinBounds(830, 935, 133, 157) != 1
            or this._GenINFO[181] != 0
            or this._GenINFO[58] != 0
            or this._GenINFO[62] != 0
            or "GrasslandsF" == getCurrentSceneName()
            or isTransitioning()):
            r = GameModel.get().scenes[111].getID()
            s = 0
            i = 0
            e = 0
            if null == i:
                i = 0
            if null == e:
                e = 0
            temp = createFadeOut(0.4, e << 16 | i << 8 | s)
            s = 0
            i = 0
            e = 0
            if null == i:
                i = 0
            if null == e:
                e = 0
            switchScene(
                r, temp,
                createFadeIn(0.4, e << 16 | i << 8 | s)
            )
    elif this._GenINFO[54] == 1:
        if IsXYmouseWithinBounds(862, 956, 2, 41) == 1:
            this._TRIGGEREDtext = "deg"
            this._customEvent_TournyStuff()
        if IsXYmouseWithinBounds(40, 200, 0, 42) == 1
            and this._GenINFO[78] == 0
            and FirebaseStorage.statusAllPlayerMatches() == 1
            and this._GenINFO[63] == this._GenINFO[76]:
            this._TRIGGEREDtext = "a"
            this._customEvent_TournyStuff2()
        if IsXYmouseWithinBounds(679, 726, 430, 468) == 1 and this._GenINFO[77] == 0:
            this._DL1 = FirebaseStorage.getFinalsList(round(this._GenINFO[63]), 0)
            if save.GetPlayersUsernames[floor(save.OptionsListAccount[494])] in this._DL1:
                this._GenINFO[80] = floor(this._DL1.indexOf(save.GetPlayersUsernames[floor(save.OptionsListAccount[494])])
                  / 32)
                this._GenINFO[79] = max(66, min(435, 69
                  + 11.903225806451612 * this._GenINFO[80]))
        if IsXYmouseWithinBounds(736, 887, 85, 120) == 1:
            this._GenINFO[80] = 0
            this._GenINFO[77] = if this._GenINFO[77] == 0 then 1 else 0
            if this._UIinventory17On[42] == 1:
                removeImage(this._UIinventory17[42])
            this._UIinventory17[42] = addImgInst("TournyBracketTitle"
              + this._GenINFO[63] + "temp"
              + this._GenINFO[77] + ".png")
            attachImageToActor(this._UIinventory17[42], this.actor, 0, 46, 1)
            this._UIinventory17On[42] = 1
        if IsXYmouseWithinBounds(852, 960, 226, 294) == 1:
            save.OptionsListAccount[round(503
              + min(7, max(0, this._GenINFO[63])))] = FirebaseStorage.getTournamentDay()
        this._DN3 = 0
        for index5 in range(5):
            this._DRI = index5
            if FirebaseStorage.statusFinalsMatches(round(this._GenINFO[63]), round(this._DRI + 5 * this._GenINFO[77])) == 1:
                this._DT1 = "16,8,4,2,1"
                this._DT2 = "204,66,25;352,79,50;498,104,100;646,154,198;793,253,0"
                for index6 in range(floor(this._DT1.split(",")[floor(this._DRI)])):
                    this._DN1 = round(round(str(this._DT2.split(";")[floor(this._DRI)]).split(",")[0]))
                    this._DN2 = round(str(this._DT2.split(";")[floor(this._DRI)]).split(",")[1]
                      + str(this._DT2.split(";")[floor(this._DRI)]).split(",")[2]
                      * index6)
                    if IsXYmouseWithinBounds(this._DN1 - 9, this._DN1 + 48, this._DN2 - 2, this._DN2 + 22) == 1:
                        this._DN3 = 1
                        this._GenINFO[97] = round(this._DRI + 5 * this._GenINFO[77])
                        this._GenINFO[98] = round(index6
                          + this._GenINFO[80] * this._DT1.split(",")[floor(this._DRI)])
                        this._GenINFO[103] = -1
                        this._GenINFO[101] = FirebaseStorage.getFinalsMatch(round(this._GenINFO[63]), round(this._DRI
                          + 5 * this._GenINFO[77]), round(index6
                          + this._GenINFO[80] * this._DT1.split(",")[floor(this._DRI)]))
        if this._DN3 == 1:
            save.OptionsListAccount[502] = 1
            this._TRIGGEREDtext = "cegh"
            this._customEvent_TournyStuff()
    elif this._GenINFO[54] == 2:
        if IsXYmouseWithinBounds(858, 950, 435, 470) == 1:
            this._TRIGGEREDtext = "g"
            this._TRIGGEREDtext = if this._GenINFO[55] == 0 then this._TRIGGEREDtext
              + "d" else this._TRIGGEREDtext
              + "f"
            this._customEvent_TournyStuff()
        if this._GenINFO[181] == 0
            and this._GenINFO[106] == 1
            and IsXYmouseWithinBounds(380, 570, 410, 460) == 1:
            this._DN1 = 0
            if not FirebaseStorage.isTournamentRegisterationClosed()
                and this._GenINFO[97] == -1
                and this._GenINFO[101][0][2] > 1:
                this._DN1 = 1
            if this._GenINFO[105][0] == 1
                and 100 * this._UIinventory17[50].get_scaleX() > 50:
                this._DN1 = 1
            if this._DN1 == 1:
                this._TRIGGEREDtext = "b"
                this._customEvent_TournyStuff2()
    elif this._GenINFO[54] == -1:
        if save.OptionsListAccount[516] < FirebaseStorage.getShopDay()
            and FirebaseStorage.getShopDay() >= 1
            and FirebaseStorage.getServerVarLoad("GemPM_x") >= 0.1
            and IsXYmouseWithinBounds(153, 278, 12, 53) == 1:
            this._GenINFO[131] = Stuff2("GemRewardfromPetMart", FirebaseStorage.getShopDay(), 0)
            save.OptionsListAccount[516] = FirebaseStorage.getShopDay()
            save.GemsOwned = round(save.GemsOwned + this._GenINFO[131])
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[26] = save.GemsOwned
        if IsXYmouseWithinBounds(924, 960, 0, 35) == 1:
            this._TRIGGEREDtext = "md"
            this._customEvent_TournyStuff()
        if this._GenINFO[114] == 0
            and this._GenINFO[118] >= 0
            and this._GenINFO[121] == 0:
            this._DRI = 0
            if IsXYmouseWithinBounds(this._GenINFO[112][floor(this._DRI)][0], this._GenINFO[112][floor(this._DRI)][0] + 267, this._GenINFO[112][floor(this._DRI)][1], this._GenINFO[112][floor(this._DRI)][1] + 380) == 1:
                if FirebaseStorage.getServerVarLoad("PCpurchases") == 1:
                    FirebaseStorage.startBuy(str(CustomLists.EvolvingBundles[floor(this._GenINFO[118])][4]))
                this._GenINFO[110] = -1
                this._GenINFO[119] = 1
                this._GenINFO[120] = round(FirebaseStorage.getMyStars())
        if this._GenINFO[114] == 0 and this._GenINFO[119] == 0:
            for s in range(5):
                if not FirebaseStorage.hasPurchasedItem(round(s))
                    and this._GenINFO[192] == 0
                    or not FirebaseStorage.hasPurchasedLevelUp(round(s))
                    and this._GenINFO[192] == 1:
                    this._DRI = round(s + 1)
                    if IsXYmouseWithinBounds(this._GenINFO[112][floor(this._DRI)][0], this._GenINFO[112][floor(this._DRI)][0] + (191 + 77 * floor(round(5 - s) / 5)), this._GenINFO[112][floor(this._DRI)][1], this._GenINFO[112][floor(this._DRI)][1] + (189 + 193 * floor(round(5 - s) / 5))) == 1:
                        this._DN1 = s
                        if this._DN1 == this._GenINFO[110]:
                            this._GenINFO[111][round(this._GenINFO[110]
                              + 1)].ActorEvents_1._LeashSize = 0
                            this._GenINFO[110] = -1
                        else:
                            if this._GenINFO[110] != -1:
                                this._GenINFO[111][round(this._GenINFO[110]
                                  + 1)].ActorEvents_1._LeashSize = 0
                            this._GenINFO[110] = this._DN1
                            this._GenINFO[111][round(this._GenINFO[110]
                              + 1)].ActorEvents_1._LeashSize = 1
            if this._GenINFO[110] >= 0 and IsXYmouseWithinBounds(731, 868, 43, 78) == 1:
                if this._GenINFO[192] == 1:
                    if FirebaseStorage.getMyStars() >= FirebaseStorage.getLevelUpData()[floor(this._GenINFO[110])][2]:
                        this._GenINFO[114] = 1
                        this._DL2 = FirebaseStorage.getCompanionInfoMe()
                        this._DN7 = 0
                        for index7 in range(len(this._DL2)):
                            this._DN7 = round(this._DN7
                              + str(this._DL2[index7]).split(",")[4])
                        this._GenINFO[115] = this._DN7
                        FirebaseStorage.purchaseLevelUp(round(this._GenINFO[110]), round(this._GenINFO[113]))
                elif FirebaseStorage.getMyStars() >= FirebaseStorage.getShopData()[floor(this._GenINFO[110])][2]:
                    this._GenINFO[114] = 1
                    this._GenINFO[115] = len(FirebaseStorage.getCompanionInfoMe())
                    FirebaseStorage.purchaseShopItem(round(this._GenINFO[110]), round(this._GenINFO[113]))
    this._GenINFO[58] = 0
    this._GenINFO[68] = 0
    this._GenINFO[78] = 0
```

**Uses:** `AdjustImgInst`, `DropSomething`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `Stuff2`, `Summoning`, `_customEvent_TournyStuff`, `_customEvent_TournyStuff2`, `addImgInst`, `disableActorDrawing`, `enableActorDrawing`, `getHeight`, `getID`, `getXCenter`, `get_scaleX`, `get_x`, `get_y`, `growTo`, `indexOf`, `push`, `setAnimation`, `setCurrentFrame`, `setXCenter`, `setY`, `set_alpha`, `split`  
**Reads:** `CustomLists`, `GemsOwned`, `GetPlayersUsernames`, `MenuType2`, `MonsterDefinitionsGET`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `Research`, `UserInfo`  

### _event_GlimboTrading

**Inputs:** `e`

**Tables:** `CompanionDB[*][0]`, `Research[26]`, `Research[26][*]`, `Research[27][*]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 104:
        if this._UIinventory17On[79] == 0:
            if len(this._UIinventory17[75]) < 1:
                for index in range(3):
                    this._UIinventory17[75].push(addImgInst("OffersBG"
                      + index + ".png"))
                    this._UIinventory17On[75].push(0)
                    this._UIinventory17[76].push(addImgInst("OffersBGb"
                      + index + ".png"))
                    this._UIinventory17On[76].push(0)
                    this._UIinventory17[77].push(addImgInst("OffersBGc"
                      + index + ".png"))
                    this._UIinventory17On[77].push(0)
                    this._UIinventory17[78].push(addImgInst("OffersTop"
                      + index + ".png"))
                    this._UIinventory17On[78].push(0)
                this._UIinventory17[78].push(addImgInst("OffersD0.png"))
                this._UIinventory17On[78].push(0)
                this._UIinventory17[78].push(addImgInst("OffersD1.png"))
                this._UIinventory17On[78].push(0)
                GrowImgInstREAL(this._UIinventory17[78][0], 0, 0, 0, "OriginCentered")
                GrowImgInstREAL(this._UIinventory17[78][1], 0, 0, 0, "OriginCentered")
                GrowImgInstREAL(this._UIinventory17[78][2], 0, 0, 0, "OriginCentered")
                GrowImgInstREAL(this._UIinventory17[78][3], 0, 0, 0, "OriginCentered")
                GrowImgInstREAL(this._UIinventory17[78][4], 0, 0, 0, "OriginCentered")
            for i in range(2):
                this._DRI = i
                for i in range(3):
                    save.DummyText = "a"
                    save.DummyText3 = "PetInTerritoryBattle"
                    createRecycledActor(
                        getActorType(1), str(["218,519,803", "270,540,828"][floor(this._DRI)]).split(",")[i], str(["273,270,263", "404,390,395"][floor(this._DRI)]).split(",")[i]
                          - 472, 0
                    )
                    this._GenINFO[round(this._DRI + 163)].push(getLastCreatedActor())
                    this._GenINFO[round(this._DRI
                      + 163)][i].setAnimation(str(CustomLists.CompanionDB[floor(["128", "38", "49"][i])][0]))
                    r = this._GenINFO
                    temp = round(this._DRI + 163)
                    r[temp][i].ActorEvents_1._MonsterType = str(CustomLists.CompanionDB[floor(["128", "38", "49"][i])][0])
                    r = this._GenINFO
                    temp = round(this._DRI + 163)
                    o = save.MonsterDefinitionsGET
                    o = o[this._GenINFO[round(this._DRI
                      + 163)][i].ActorEvents_1._MonsterType].DeathFrame
                    r[temp][i].ActorEvents_1._DeathFrame = o
                    r = this._GenINFO
                    temp = round(this._DRI + 163)
                    o = save.MonsterDefinitionsGET
                    o = o[this._GenINFO[round(this._DRI
                      + 163)][i].ActorEvents_1._MonsterType].MovingFrame
                    r[temp][i].ActorEvents_1._MovingFrame = o
                    this._GenINFO[round(this._DRI
                      + 163)][i].ActorEvents_1._LeashSize = round(this._DRI)
                    this._GenINFO[round(this._DRI
                      + 163)][i].growTo(1, 1, 0, Easing.linear)
                    this._GenINFO[round(this._DRI
                      + 163)][i].growTo(round(100 * (3 - 2 * this._DRI))
                      / 100, round(100 * (3 - 2 * this._DRI))
                      / 100, 0.02, Easing.expoOut)
                    this._GenINFO[round(this._DRI
                      + 163)][i].moveBy(0, 472, 2.4
                      - i % 2 * 0.8, Easing.expoOut)
            this._GenINFO[165] = -1
            this._GenINFO[166] = -1
            this._GenINFO[167] = -209
            this._GenINFO[168] = -1
            this._GenINFO[169] = 0
            this._GenINFO[170] = round(FirebaseStorage.getMyStars())
            this._UIinventory17[80] = addImgInst("MineDark.png")
            attachImageToActor(this._UIinventory17[80], this.actor, 0, 0, 1)
            this._UIinventory17On[80] = 1
            this._UIinventory17[80].set_alpha(0)
            fadeImageTo(this._UIinventory17[80], 1, 1, Easing.linear)
            AdjustImgInst("width", this._UIinventory17[80], 96000)
            this._UIinventory17[79] = addImgInst("Lavaflame2.png")
            attachImageToActor(this._UIinventory17[79], this.actor, -209, 275, 1)
            this._UIinventory17On[79] = 1
            for i in range(3):
                this._DRI = i
                for i in range(3):
                    attachImageToActor(this._UIinventory17[round(this._DRI
                      + 75)][i], this.actor, round(109
                      + 289 * i), -445, 1)
                    this._UIinventory17On[round(this._DRI + 75)][i] = 1
                    moveImageTo(this._UIinventory17[round(this._DRI
                      + 75)][i], round(109 + 289
                      * i), 27, 2.4 - i % 2 * 0.8, Easing.expoOut)
            this._DRI = 0
            for i in range(3):
                attachImageToActor(this._UIinventory17[round(this._DRI
                  + 78)][i], this.actor, round(157
                  + 289 * i), -472, 1)
                this._UIinventory17On[round(this._DRI + 78)][i] = 1
                moveImageTo(this._UIinventory17[round(this._DRI
                  + 78)][i], round(157 + 289
                  * i), 0, 2.4 - i % 2 * 0.8, Easing.expoOut)
            attachImageToActor(this._UIinventory17[round(this._DRI
              + 78)][3], this.actor, 318, -379, 1)
            this._UIinventory17On[round(this._DRI + 78)][3] = 1
            moveImageTo(this._UIinventory17[round(this._DRI
              + 78)][3], 318, 93, 2.4, Easing.expoOut)
            attachImageToActor(this._UIinventory17[round(this._DRI
              + 78)][4], this.actor, 607, -379, 1)
            this._UIinventory17On[round(this._DRI + 78)][4] = 1
            moveImageTo(this._UIinventory17[round(this._DRI + 78)][4], 607, 93, 2.4
              - 0.8, Easing.expoOut)
        if this._GenINFO[167] < -109:
            this._GenINFO[167] += 0.7
        setXForImage(this._UIinventory17[79], this._GenINFO[167])
        setYForImage(
            this._UIinventory17[79], 275 + -11
            * abs(Math.sin(0.01745329251994278 * (9 * this._GenINFO[167] + 280)))
        )
        if this._UIinventory17[75][0].get_y() / Engine.SCALE >= 26:
            this._GenINFO[165] = -1
            if IsXYmouseWithinBounds(109, 375, 30, 470) == 1
                and this._GenINFO[168] == -1:
                this._GenINFO[165] = 0
            if IsXYmouseWithinBounds(394, 660, 30, 470) == 1
                and this._GenINFO[168] == -1:
                this._GenINFO[165] = 1
            if IsXYmouseWithinBounds(679, 945, 30, 470) == 1
                and this._GenINFO[168] == -1:
                this._GenINFO[165] = 2
        if this._GenINFO[165] != this._GenINFO[166]:
            if this._GenINFO[165] >= 0:
                this._GenINFO[164][floor(this._GenINFO[165])].moveTo(["210", "490", "767"][floor(this._GenINFO[165])], ["413", "374", "397"][floor(this._GenINFO[165])], 0.7, Easing.quadOut)
                this._GenINFO[164][floor(this._GenINFO[165])].growTo(-1, 1, 0.1, Easing.linear)
                GrowImgInstREAL(this._UIinventory17[78][floor(this._GenINFO[165])], 135, 135, 0.5, "Normal Out")
            if this._GenINFO[166] >= 0:
                this._GenINFO[164][floor(this._GenINFO[166])].moveTo(["265", "518", "795"][floor(this._GenINFO[166])], ["404", "362", "385"][floor(this._GenINFO[166])], 0.7, Easing.linear)
                this._GenINFO[164][floor(this._GenINFO[166])].growTo(1, 1, 0.1, Easing.linear)
                GrowImgInstREAL(this._UIinventory17[78][floor(this._GenINFO[166])], 100, 100, 0.5, "Normal Out")
            this._GenINFO[166] = this._GenINFO[165]
        if this._GenINFO[164][0].getX() < "210" - -1:
            this._GenINFO[164][0].ActorEvents_1._LeashSize = 0
        else:
            this._GenINFO[164][0].ActorEvents_1._LeashSize = 1
        if this._GenINFO[164][1].getX() < "490" - -1:
            this._GenINFO[164][1].ActorEvents_1._LeashSize = 0
        else:
            this._GenINFO[164][1].ActorEvents_1._LeashSize = 1
        if this._GenINFO[164][2].getX() < "767" - -1:
            this._GenINFO[164][2].ActorEvents_1._LeashSize = 0
        else:
            this._GenINFO[164][2].ActorEvents_1._LeashSize = 1
        if this._UIinventory17On[76][0] == 1:
            if this._GenINFO[165] == 0:
                this._UIinventory17[76][0].set_alpha(1)
            else:
                this._UIinventory17[76][0].set_alpha((50 + 20 * Trigg("sin", 0, 1.4))
                  / 100)
        if this._UIinventory17On[76][1] == 1:
            if this._GenINFO[165] == 1:
                this._UIinventory17[76][1].set_alpha(1)
            else:
                this._UIinventory17[76][1].set_alpha((50 + 30 * Trigg("sin", 0.2, 1.4))
                  / 100)
        if this._UIinventory17On[76][2] == 1:
            if this._GenINFO[165] == 2:
                this._UIinventory17[76][2].set_alpha(1)
            else:
                this._UIinventory17[76][2].set_alpha((50 + 20 * Trigg("sin", 0.4, 1.4))
                  / 100)
        if this._UIinventory17On[78][3] == 1:
            this._UIinventory17[78][3].set_rotation(9 * Trigg("sin", -0, 1.6))
        if this._UIinventory17On[78][4] == 1:
            this._UIinventory17[78][4].set_rotation(18 * Trigg("sin", -0.1, 1.6))
    elif this._UIinventory17On[79] == 1:
        for i in range(len(this._GenINFO[163])):
            recycleActor(this._GenINFO[163][i])
        this._GenINFO[163] = []
        for i in range(len(this._GenINFO[164])):
            recycleActor(this._GenINFO[164][i])
        this._GenINFO[164] = []
        for i in range(6):
            this._DN1 = i + 75
            if str(this._DN1) in ["79", "80", "999", "999"]:
                if this._UIinventory17On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory17[floor(this._DN1)])
                    this._UIinventory17On[floor(this._DN1)] = 0
            else:
                for index2 in range(len(this._UIinventory17[floor(this._DN1)])):
                    if this._UIinventory17On[floor(this._DN1)][index2] == 1:
                        removeImage(this._UIinventory17[floor(this._DN1)][index2])
                        this._UIinventory17On[floor(this._DN1)][index2] = 0
    if save.MenuType2 == 103:
        if this._UIinventory17On[74] == 0:
            this._UIinventory17[74] = addImgInst("ButtonBG.png")
            attachImageToActor(
                this._UIinventory17[74],
                save.OriginPixelActor[2], 6, 390, 1
            )
            moveImageTo(this._UIinventory17[74], 6, 380, 0.4, Easing.quadOut)
            this._UIinventory17On[74] = 1
    elif this._UIinventory17On[74] == 1:
        this._DN1 = 74
        if this._UIinventory17On[floor(this._DN1)] == 1:
            removeImage(this._UIinventory17[floor(this._DN1)])
            this._UIinventory17On[floor(this._DN1)] = 0
    if save.MenuType2 == 99:
        if this._UIinventory17On[55] == 0:
            if len(this._UIinventory17[13]) < 1:
                this._GenINFO[127] = 1
                this._UIinventory17[55] = addImgInst("GlimboBG.png")
                this._UIinventory17[58] = addImgInst("GlimboBG2.png")
                e = 0
                while e < 6:
                    e += 1
                    this._UIinventory17[56].push(addImgInst("Refinery9.png"))
                    this._UIinventory17On[56].push(0)
                    this._UIinventory17[57].push(addImgInst("VaultUpg0.png"))
                    this._UIinventory17On[57].push(0)
                e = 0
                while e < 12:
                    e += 1
                    this._UIinventory17[59].push(addImgInst("GlimboHg.png"))
                    this._UIinventory17On[59].push(0)
            this._GenINFO[124] = 45
            this._GenINFO[126] = -1
            this._GenINFO[128] = round(len(CustomLists.Research[26]) - 6)
            attachImageToActor(this._UIinventory17[58], this.actor, 377, 47, 1)
            this._UIinventory17On[58] = 1
            for index3 in range(12):
                attachImageToActor(this._UIinventory17[59][index3], this.actor, round(300
                  + 229 * (index3 - 2 * floor(index3 / 2))), round(75
                  + 70 * floor(index3 / 2)), 1)
                this._UIinventory17On[59][index3] = 1
            attachImageToActor(this._UIinventory17[55], this.actor, 137, 0, 1)
            this._UIinventory17On[55] = 1
        if this._GenINFO[123] == 1:
            this._GenINFO[124] = max(45, min(437, floor(getMouseY() - 11)))
            this._GenINFO[125] = floor(this._GenINFO[128]
              * ((this._GenINFO[124] - 45) / 392))
        this._GenINFO[129] += 0.4
        if this._GenINFO[129] > 50:
            this._GenINFO[129] = 0
        for i in range(6):
            if Minehead("Glimbo_CanAfford", round(i + this._GenINFO[125]), 0) == 1:
                setXForImage(this._UIinventory17[59][round(2
                  * i)], round(300 + 88 * max(0, min(1, (this._GenINFO[129] + -2 * i) / 35))))
                setXForImage(this._UIinventory17[59][round(2
                  * i + 1)], round(529 - 84
                  * max(0, min(1, (this._GenINFO[129] + -2 * i) / 35))))
            else:
                setXForImage(this._UIinventory17[59][round(2 * i)], 300)
                setXForImage(this._UIinventory17[59][round(2 * i + 1)], 529)
        for i in range(6):
            this._UIinventory17[56][i].set_rotation(19
              * Trigg("sin", -0.03 * round(i + this._GenINFO[125]), 1))
            this._UIinventory17[57][i].set_rotation(19
              * Trigg("sin", -0.03 * (round(i + this._GenINFO[125]) + 12), 1))
        if this._GenINFO[125] != this._GenINFO[126]:
            this._GenINFO[126] = this._GenINFO[125]
            this._DN1 = 56
            if this._UIinventory17On[floor(this._DN1)][0] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)][0])
            if this._UIinventory17On[floor(this._DN1)][1] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)][1])
            if this._UIinventory17On[floor(this._DN1)][2] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)][2])
            if this._UIinventory17On[floor(this._DN1)][3] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)][3])
            if this._UIinventory17On[floor(this._DN1)][4] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)][4])
            if this._UIinventory17On[floor(this._DN1)][5] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)][5])
            this._DN1 = 57
            if this._UIinventory17On[floor(this._DN1)][0] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)][0])
            if this._UIinventory17On[floor(this._DN1)][1] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)][1])
            if this._UIinventory17On[floor(this._DN1)][2] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)][2])
            if this._UIinventory17On[floor(this._DN1)][3] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)][3])
            if this._UIinventory17On[floor(this._DN1)][4] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)][4])
            if this._UIinventory17On[floor(this._DN1)][5] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)][5])
            for i in range(6):
                this._UIinventory17[56][i] = addImgInst(CustomLists.Research[27 = Glimbo_CanAfford][round(i
                  + this._GenINFO[125])] + ".png")
                GrowImgInstREAL(this._UIinventory17[56][i], 0, 0, 0, "OriginCentered")
                attachImageToActor(this._UIinventory17[56][i], this.actor, 155, round(43
                  + 70 * i), 1)
                this._UIinventory17On[56][i] = 1
            for i in range(6):
                this._UIinventory17[57][i] = addImgInst("VaultUpg"
                  + CustomLists.Research[26][round(i + this._GenINFO[125])]
                  + ".png")
                GrowImgInstREAL(this._UIinventory17[57][i], 0, 0, 0, "OriginCentered")
                attachImageToActor(this._UIinventory17[57][i], this.actor, 741, round(52
                  + 70 * i), 1)
                this._UIinventory17On[57][i] = 1
    elif this._UIinventory17On[55] == 1:
        for index4 in range(5):
            this._DN1 = index4 + 55
            if str(this._DN1) in ["55", "58"]:
                if this._UIinventory17On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory17[floor(this._DN1)])
                    this._UIinventory17On[floor(this._DN1)] = 0
            else:
                for index5 in range(len(this._UIinventory17[floor(this._DN1)])):
                    if this._UIinventory17On[floor(this._DN1)][index5] == 1:
                        removeImage(this._UIinventory17[floor(this._DN1)][index5])
                        this._UIinventory17On[floor(this._DN1)][index5] = 0
    if save.MenuType2 == 101:
        if this._GenINFO[137] == 0:
            if len(this._UIinventory17[63]) < 1:
                this._UIinventory17[63].push(addImgInst("HourlyWinBG.png"))
                this._UIinventory17[63].push(addImgInst("Quest109_x1.png"))
                GrowImgInstREAL(this._UIinventory17[63][1], 0, 0, 0, "OriginCentered")
                this._UIinventory17[63].push(addImgInst("Quest111_x1.png"))
                GrowImgInstREAL(this._UIinventory17[63][2], 0, 0, 0, "OriginCentered")
                this._UIinventory17[63].push(addImgInst("HourlyWinBGb.png"))
                e = 0
                while e < len(this._UIinventory17[63]):
                    e += 1
                    this._UIinventory17On[63].push(0)
            this._GenINFO[138] = -1
            this._GenINFO[140] = -1
            this._DL1 = FirebaseStorage.getServerVarLoadList("hr_w")
            this._GenINFO[141] = this._DL1
            attachImageToActor(this._UIinventory17[63][0], this.actor, 146, 7, 1)
            this._UIinventory17On[63][0] = 1
            attachImageToActor(this._UIinventory17[63][1], this.actor, 214, 12, 1)
            this._UIinventory17On[63][1] = 1
            attachImageToActor(this._UIinventory17[63][2], this.actor, 664, 11, 1)
            this._UIinventory17On[63][2] = 1
            attachImageToActor(this._UIinventory17[63][3], this.actor, 768, 7, 1)
            this._UIinventory17On[63][3] = 1
            this._UIinventory17[63][3].set_alpha(0)
            this._GenINFO[137] = 1
            save.DummyText = "a"
            save.DummyText3 = "PetInTerritoryBattle"
            createRecycledActor(
                getActorType(1), 0, 0, 0
            )
            this._GenINFO[139] = getLastCreatedActor()
            this._GenINFO[139].disableActorDrawing()
        this._UIinventory17[63][1].set_rotation(30 * Trigg("sin", 0, 1.2))
        this._UIinventory17[63][2].set_rotation(30 * Trigg("sin", 0.6, 1.08))
        if this._GenINFO[138] != this._GenINFO[140]:
            this._UIinventory17[63][3].set_alpha(1)
            this._GenINFO[140] = this._GenINFO[138]
            this._DN1 = str(this._GenINFO[141][floor(this._GenINFO[138])]).split(",")[1]
            this._GenINFO[139].setAnimation(str(CustomLists.CompanionDB[floor(this._DN1)][0]))
            this._GenINFO[139].ActorEvents_1._MonsterType = str(CustomLists.CompanionDB[floor(this._DN1)][0])
            o = save.MonsterDefinitionsGET
            r = o[this._GenINFO[139].ActorEvents_1._MonsterType].DeathFrame
            this._GenINFO[139].ActorEvents_1._DeathFrame = r
            o = save.MonsterDefinitionsGET
            r = o[this._GenINFO[139].ActorEvents_1._MonsterType].MovingFrame
            this._GenINFO[139].ActorEvents_1._MovingFrame = r
            this._GenINFO[139].ActorEvents_1._LeashSize = 0
            this._GenINFO[139].setXCenter(858)
            this._GenINFO[139].setY(-1 * this._GenINFO[139].getHeight() - 58 + 200)
            this._GenINFO[139].growTo(0, 0, 0, Easing.linear)
            this._GenINFO[139].growTo(-2, 2, 0.3, Easing.expoOut)
            this._GenINFO[139].enableActorDrawing()
    elif this._GenINFO[137] == 1:
        this._DN1 = 63
        for index6 in range(len(this._UIinventory17[floor(this._DN1)])):
            if this._UIinventory17On[floor(this._DN1)][index6] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)][index6])
                this._UIinventory17On[floor(this._DN1)][index6] = 0
        this._GenINFO[137] = 0
        recycleActor(this._GenINFO[139])
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `Minehead`, `Trigg`, `addImgInst`, `disableActorDrawing`, `enableActorDrawing`, `getHeight`, `getX`, `get_y`, `growTo`, `moveBy`, `moveTo`, `push`, `setAnimation`, `setXCenter`, `setY`, `set_alpha`, `set_rotation`, `split`  
**Reads:** `CustomLists`, `DummyText`, `DummyText3`, `MenuType2`, `MonsterDefinitionsGET`, `OriginPixelActor`  

### _event_Jelly

**Inputs:** `e`

**Tables:** `Research[45]`, `Research[49][*]`, `Research[51][*]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 108:
        if this._UIinventory17On[87] == 0:
            if len(this._UIinventory17[89]) < 1:
                for n in range(180):
                    this._GenINFO[223].push(0)
                    this._GenINFO[231].push(0)
                    this._GenINFO[232].push(0)
                this._GenINFO[233].push(0)
                this._GenINFO[233].push(0)
                this._GenINFO[233].push(0)
                this._GenINFO[233].push(0)
                this._GenINFO[233].push(0)
                this._GenINFO[233].push(0)
                this._GenINFO[233].push(0)
                this._GenINFO[233].push(0)
                this._GenINFO[233].push(0)
                this._UIinventory17[87] = addImgInst("JellyBG_"
                  + floor(save.Research[7][9] / 12)
                  + ".png")
                this._UIinventory17[88] = addImgInst("JellyCellBG.png")
                for n in range(180):
                    this._UIinventory17[89].push(addImgInst("Blank.png"))
                    this._UIinventory17On[89].push(0)
                this._UIinventory17[90] = addImgInst("JellyOp"
                  + save.Research[7][9] + ".png")
                GrowImgInstREAL(this._UIinventory17[90], 0, 0, 0, "OriginCentered")
                this._UIinventory17[91] = addImgInst("JellyBut3.png")
                GrowImgInstREAL(this._UIinventory17[91], 0, 0, 0, "OriginCentered")
                this._UIinventory17[92].push(addImgInst("JellyBut0_"
                  + floor(save.Research[7][9] / 12)
                  + ".png"))
                this._UIinventory17On[92].push(0)
                this._UIinventory17[92].push(addImgInst("JellyBut1.png"))
                this._UIinventory17On[92].push(0)
                this._UIinventory17[92].push(addImgInst("JellyBut2.png"))
                this._UIinventory17On[92].push(0)
                GrowImgInstREAL(this._UIinventory17[92][0], 0, 0, 0, "OriginCentered")
                GrowImgInstREAL(this._UIinventory17[92][1], 0, 0, 0, "OriginCentered")
                GrowImgInstREAL(this._UIinventory17[92][2], 0, 0, 0, "OriginCentered")
                this._UIinventory17[93] = addImgInst("JellyUpgBG_"
                  + floor(save.Research[7][9] / 12)
                  + ".png")
                this._UIinventory17[94].push(addImgInst("JellyUpg0.png"))
                this._UIinventory17On[94].push(0)
                this._UIinventory17[94].push(addImgInst("JellyUpg1.png"))
                this._UIinventory17On[94].push(0)
                this._UIinventory17[94].push(addImgInst("JellyUpg2.png"))
                this._UIinventory17On[94].push(0)
                this._UIinventory17[94].push(addImgInst("JellyUpg3.png"))
                this._UIinventory17On[94].push(0)
                this._UIinventory17[94].push(addImgInst("JellyUpg4.png"))
                this._UIinventory17On[94].push(0)
                this._UIinventory17[94].push(addImgInst("JellyUpg5.png"))
                this._UIinventory17On[94].push(0)
                this._UIinventory17[95] = addImgInst("JellyInfo_"
                  + floor(save.Research[7][9] / 12)
                  + ".png")
                for n in range(72):
                    this._UIinventory17[96].push(addImgInst("JellyOp" + n + ".png"))
                    this._UIinventory17On[96].push(0)
                    GrowImgInstREAL(this._UIinventory17[96][n], 0, 0, 0, "OriginCentered")
                for n in range(180):
                    this._UIinventory17[98].push(addImgInst("Blank.png"))
                    this._UIinventory17On[98].push(0)
            this._UIinventory17[87] = addImgInst("JellyBG_"
              + floor(save.Research[7][9] / 12)
              + ".png")
            this._UIinventory17[88] = addImgInst("JellyCellBG.png")
            this._UIinventory17[90] = addImgInst("JellyOp"
              + save.Research[7][9] + ".png")
            GrowImgInstREAL(this._UIinventory17[90], 0, 0, 0, "OriginCentered")
            this._UIinventory17[93] = addImgInst("JellyUpgBG_"
              + floor(save.Research[7][9] / 12)
              + ".png")
            this._UIinventory17[99] = []
            this._UIinventory17On[99] = []
            this._OpTime = 0
            this._GenINFO[212] = 0
            this._GenINFO[227] = 0
            this._GenINFO[220] = JellyOperation("BossHP", save.Research[7][9], 0)
            this._GenINFO[239] = JellyOperation("RevivesTotal", 0, 0)
            attachImageToActor(this._UIinventory17[87], this.actor, 132, 2, 1)
            this._UIinventory17On[87] = 1
            attachImageToActor(this._UIinventory17[88], this.actor, -15, 0, 1)
            this._UIinventory17On[88] = 1
            moveImageTo(this._UIinventory17[88], 0, 0, 0.5, Easing.quadOut)
            attachImageToActor(this._UIinventory17[92][0], this.actor, 877, 11, 1)
            this._UIinventory17On[92][0] = 1
            attachImageToActor(this._UIinventory17[92][1], this.actor, 877, 58, 1)
            this._UIinventory17On[92][1] = 1
            attachImageToActor(this._UIinventory17[92][2], this.actor, 877, 105, 1)
            this._UIinventory17On[92][2] = 1
            attachImageToActor(this._UIinventory17[90], this.actor, 476, 222, 1)
            this._UIinventory17On[90] = 1
            GrowImgInstREAL(this._UIinventory17[90], 300, 300, 0.5, "Back Out")
            attachImageToActor(this._UIinventory17[91], this.actor, 410, 431, 1)
            this._UIinventory17On[91] = 1
            attachImageToActor(this._UIinventory17[93], this.actor, 150, 50, 1)
            this._UIinventory17On[93] = 1
            for n in range(6):
                attachImageToActor(this._UIinventory17[94][round(n)], this.actor, 154, round(61
                  + 67 * floor(n)), 1)
                this._UIinventory17On[94][round(n)] = 1
            for n in range(len(this._UIinventory17[96])):
                attachImageToActor(this._UIinventory17[96][n], this.actor, round(158
                  + 58 * (n - 12 * floor(n / 12))), round(54
                  + 58 * floor(n / 12)), 1)
                this._UIinventory17On[96][round(n)] = 1
            attachImageToActor(this._UIinventory17[95], this.actor, 150, 50, 1)
            this._UIinventory17On[95] = 1
            this._UIinventory17[95].set_alpha(0)
            this._TRIGGEREDtext = "h"
            this._customEvent_JellyStuff()
            this._TRIGGEREDtext = "bcdi"
            this._customEvent_JellyStuff()
        this._GenINFO[242] -= 1
        if this._GenINFO[242] <= 0
            and this._UIinventory17[88].get_x() / Engine.SCALE > -5:
            for index in range(9):
                if this._GenINFO[242] <= 0
                    and save.Research[15][index] >= JellyOperation("CellExpREQ", index, 0):
                    save.Research[15][index] -= JellyOperation("CellExpREQ", index, 0)
                    save.Research[16][index] = round(save.Research[16][index] + 1)
                    this._GenINFO[242] = 20
                    this._UIinventory17[99].push(addImgInst("JellyLV_"
                      + index + ".png"))
                    GrowImgInstREAL(this._UIinventory17[99][round(len(this._UIinventory17[99])
                      - 1)], 0, 0, 0, "OriginCentered")
                    AdjustImgInst("width", this._UIinventory17[99][round(len(this._UIinventory17[99])
                      - 1)], 0)
                    AdjustImgInst("height", this._UIinventory17[99][round(len(this._UIinventory17[99])
                      - 1)], 0)
                    attachImageToActor(this._UIinventory17[99][round(len(this._UIinventory17[99])
                      - 1)], this.actor, 55, 36
                      + 45 * index, 1)
                    this._UIinventory17On[99].push(1)
                    GrowImgInstREAL(this._UIinventory17[99][round(len(this._UIinventory17[99])
                      - 1)], 100, 100, 0.6, "Back Out")
                    fadeImageTo(this._UIinventory17[99][round(len(this._UIinventory17[99])
                      - 1)], 0, 3.5, Easing.expoIn)
                    moveImageBy(this._UIinventory17[99][round(len(this._UIinventory17[99])
                      - 1)], 70, 0, 1.2, Easing.backOut)
                    this._UIinventory17[99][round(len(this._UIinventory17[99])
                      - 1)].set_rotation(-45)
                    spinImageTo(this._UIinventory17[99][round(len(this._UIinventory17[99])
                      - 1)], 0, 1.05, Easing.backInOut)
        if this._GenINFO[221] == 1:
            this._GenINFO[238] -= 1
            for n in range(180):
                if save.Research[14][n] >= 0 and this._GenINFO[223][n] == 0:
                    this._GenINFO[231][n] += 0.65
                        * max(1, JellyOperation("RoidMulti", 0, 0)
                          * max(0, ceil(this._GenINFO[238] / 10000)))
                        * JellyOperation("OrganelleSPD", n, 0)
                        * JellyOperation("ObstAdj", n, 1)
                    if this._GenINFO[231][n] >= JellyOperation("MainAtkCD", save.Research[14][n], 0):
                        this._GenINFO[231][n] = 0
                        this._DL1 = []
                        this._DL1.push(addImgInst("JellyBullet"
                          + save.Research[14][n]
                          + ".png"))
                        this._DL1.push(0.6 + DistanceEqn(round(171
                          + 37 * (n - 18 * floor(n / 18))), round(61
                          + 37 * floor(n / 18)), 501, 245)
                          / 400)
                        this._DL1.push(
                            JellyOperation(
                                "MainAtkDMG",
                                save.Research[14][n], 0
                            )
                            * JellyOperation("ObstAdj", n, 0)
                        )
                        this._DL1.push(1)
                        this._DL1.push(save.Research[14][n])
                        this._GenINFO[224].push(this._DL1)
                        GrowImgInstREAL(this._DL1[0], 0, 0, 0, "OriginCentered")
                        attachImageToActor(
                            this._DL1[0], this.actor,
                            round(
                                171 + 37 * (n - 18 * floor(n / 18))
                                + 18 * str(CustomLists.Research[51 = JellyCellBulletOffsets][floor(save.Research[14][n])]).split(",")[0]
                                + str(CustomLists.Research[51 = JellyCellBulletOffsets][floor(save.Research[14][n])]).split(",")[2]
                                  * randomFloatBetween(-1, 1)
                            ),
                            round(
                                61 + 37 * floor(n / 18)
                                + 18 * str(CustomLists.Research[51 = JellyCellBulletOffsets][floor(save.Research[14][n])]).split(",")[1]
                                + str(CustomLists.Research[51 = JellyCellBulletOffsets][floor(save.Research[14][n])]).split(",")[2]
                                  * randomFloatBetween(-1, 1)
                            ), 1
                        )
                        moveImageTo(this._DL1[0], 484, 228, this._DL1[1], Easing.backIn)
                        GrowImgInstREAL(this._DL1[0], 133, 80, this._DL1[1]
                          - 0.1, "Strong In")
                        this._DL1[0].set_rotation(57.29577951308402
                          * Math.atan2(245 - this._DL1[0].get_y()
                          / Engine.SCALE, 502 - this._DL1[0].get_x()
                          / Engine.SCALE))
                        this._DL1 = []
            this._DRI = len(this._GenINFO[224])
            for n in range(floor(this._DRI)):
                if this._GenINFO[224][round(this._DRI - (n + 1))][3] == 1
                    and abs(504 - this._GenINFO[224][round(this._DRI - (n + 1))][0].get_x() / Engine.SCALE) < 25
                    and abs(243 - this._GenINFO[224][round(this._DRI - (n + 1))][0].get_y() / Engine.SCALE) < 25:
                    this._DN4 = this._GenINFO[224][round(this._DRI - (n + 1))][2]
                    this._GenINFO[220] -= this._DN4
                    this._GenINFO[236][0] += this._DN4
                    save.Research[7][11] += this._DN4
                      * JellyOperation("CurrencyMulti", 0, 0)
                    this._GenINFO[244] += this._DN4
                      * JellyOperation("CurrencyMulti", 0, 0)
                    if this._GenINFO[244] > save.Research[7][14]:
                        save.Research[7][14] = this._GenINFO[244]
                    if JellyOperation("UpgradeQTY", 28, 0) >= 1
                        and this._GenINFO[224][round(this._DRI - (n + 1))][4] == 0:
                        this._GenINFO[241] += 1
                    if JellyOperation("CanLvUpUnits", 0, 0) == 1:
                        save.Research[15][floor(this._GenINFO[224][round(this._DRI
                          - (n + 1))][4])] += JellyOperation("EXPMulti", this._GenINFO[224][round(this._DRI
                          - (n + 1))][4], 0)
                    removeImage(this._GenINFO[224][round(this._DRI - (n + 1))][0])
                    this._GenINFO[224].splice(round(this._DRI - (n + 1)), 1)
                    AdjustImgInst("width", this._UIinventory17[90], 275)
                    AdjustImgInst("height", this._UIinventory17[90], 275)
                    GrowImgInstREAL(this._UIinventory17[90], 300, 300, 0.25, "Back Out")
            this._GenINFO[222] -= 0.016666666666666666
            if this._GenINFO[220] <= 0:
                save.Research[7][10] = round(save.Research[7][10] + 1)
                save.Research[7][9] = min(round(save.Research[7][9]
                  + 1), round(len(CustomLists.Research[45 = JellyObstructionNames])
                  - 1))
                this._GenINFO[221] = 0
                this._GenINFO[230] = 2
                this._GenINFO[239] = JellyOperation("RevivesTotal", 0, 0)
                this._GenINFO[240] = 0
                this._GenINFO[241] = 0
                removeImage(this._UIinventory17[87])
                this._UIinventory17[87] = addImgInst("JellyBG_"
                  + floor(save.Research[7][9] / 12)
                  + ".png")
                attachImageToActor(this._UIinventory17[87], this.actor, 132, 2, 1)
                setOrderForImage(this._UIinventory17[87], 0)
                removeImage(this._UIinventory17[90])
                this._UIinventory17[90] = addImgInst("JellyOp"
                  + save.Research[7][9] + ".png")
                GrowImgInstREAL(this._UIinventory17[90], 0, 0, 0, "OriginCentered")
                attachImageToActor(this._UIinventory17[90], this.actor, 476, 222, 1)
                AdjustImgInst("width", this._UIinventory17[90], 0)
                AdjustImgInst("height", this._UIinventory17[90], 0)
                GrowImgInstREAL(this._UIinventory17[90], 300, 300, 3, "Bounce InOut")
                for n in range(10):
                    runLater(1000 * (2 + 0.08 * n), this.actor):
                        this._GenINFO[220] = min(JellyOperation("BossHP", save.Research[7][9], 0), this._GenINFO[220]
                          + JellyOperation("BossHP", save.Research[7][9], 0)
                          / 8)
                this._UIinventory17[90].set_rotation(-1080)
                spinImageTo(this._UIinventory17[90], 0, 3, Easing.expoOut)
                moveImageTo(this._UIinventory17[88], 0, 0, 1.8, Easing.backIn)
                e = cache.DNSM
                if cache.DNSM.JellySlotz is set:
                    deletee.JellySlotz
                this._TRIGGEREDtext = "hi"
                this._customEvent_JellyStuff()
                this._TRIGGEREDtext = "j"
                this._customEvent_JellyStuff()
                for n in range(40):
                    this._UIinventory17[99].push(addImgInst("CavePopup1.png"))
                    GrowImgInstREAL(this._UIinventory17[99][round(len(this._UIinventory17[99])
                      - 1)], 0, 0, 0, "OriginCentered")
                    attachImageToActor(this._UIinventory17[99][round(len(this._UIinventory17[99])
                      - 1)], this.actor, randomInt(435, 565), randomInt(180, 309), 1)
                    spinImageBy(this._UIinventory17[99][round(len(this._UIinventory17[99])
                      - 1)], 1080 * pow(-1, randomInt(1, 2)), 3, Easing.linear)
                    fadeImageTo(this._UIinventory17[99][round(len(this._UIinventory17[99])
                      - 1)], 0, randomFloatBetween(0.5, 2), Easing.linear)
                    moveImageBy(this._UIinventory17[99][round(len(this._UIinventory17[99])
                      - 1)], randomInt(-60, 60), randomInt(-60, 60), 3, Easing.quadOut)
                    this._UIinventory17On[99].push(1)
            elif this._GenINFO[222] < 0:
                this._GenINFO[229] += 1
                if JellyOperation("CritConditionUnlocked", 0, 0) == 0:
                    this._GenINFO[229] += 9999
                if this._GenINFO[229] >= JellyOperation("BossAtkCD", save.Research[7][9], 0):
                    this._GenINFO[229] = 0
                    this._DL2 = []
                    this._DL3 = []
                    this._DN7 = 0
                    for n in range(180):
                        this._DRI = n
                        if save.Research[14][floor(this._DRI)] >= 0:
                            this._DL1 = str(CustomLists.Research[49 = JellyCellShapes][floor(save.Research[14][floor(this._DRI)])]).split(",")
                            for index2 in range(len(this._DL1)):
                                if this._GenINFO[223][round(this._DRI + this._DL1[index2])] == 0:
                                    this._DL2.push(round(this._DRI + this._DL1[index2]))
                                    if save.Research[14][floor(this._DRI)] == 4:
                                        this._DL3.push(round(this._DRI
                                          + this._DL1[index2]))
                    if JellyOperation("CritConditionUnlocked", 0, 0) == 0:
                        this._DL2 = []
                    if len(this._DL2) != 0:
                        if len(this._DL3) != 0:
                            this._GenINFO[223][floor(this._DL3[randomInt(0, round(len(this._DL3)
                              - 1))])] = 1
                            this._GenINFO[229] = -2
                                * JellyOperation(
                                    "BossAtkCD",
                                    save.Research[7][9], 0
                                )
                        else:
                            this._GenINFO[223][floor(this._DL2[randomInt(0, round(len(this._DL2)
                              - 1))])] = 1
                    else:
                        this._GenINFO[221] = 0
                        this._GenINFO[230] = 1
                        this._GenINFO[239] = JellyOperation("RevivesTotal", 0, 0)
                        this._GenINFO[240] = 0
                        this._GenINFO[241] = 0
                        for index3 in range(10):
                            runLater(50 * index3, this.actor):
                                this._GenINFO[220] = min(JellyOperation("BossHP", save.Research[7][9], 0), this._GenINFO[220]
                                  + JellyOperation("BossHP", save.Research[7][9], 0)
                                  / 8)
                        AdjustImgInst("width", this._UIinventory17[90], 100)
                        AdjustImgInst("height", this._UIinventory17[90], 100)
                        GrowImgInstREAL(this._UIinventory17[90], 300, 300, 2, "Back InOut")
                        this._UIinventory17[90].set_rotation(90)
                        spinImageTo(this._UIinventory17[90], 0, 2.2, Easing.elasticOut)
                        moveImageTo(this._UIinventory17[88], 0, 0, 1.5, Easing.backIn)
                        this._TRIGGEREDtext = "j"
                        this._customEvent_JellyStuff()
        if this._GenINFO[212] == 0:
            for index4 in range(180):
                if this._UIinventory17On[98][index4] == 1:
                    AdjustImgInst(
                        "width", this._UIinventory17[98][index4], 100 + 8
                        * Trigg("sin", 0.73 * index4, 1.42)
                    )
                    AdjustImgInst(
                        "height", this._UIinventory17[98][index4], 100 + 8
                        * Trigg("cos", 0.93 * index4, 1.3)
                    )
        for n in range(3):
            if IsXYmouseWithinBounds(875, 960, 10 + 47 * n, 57 + 47 * n) == 1
                and 100 * this._UIinventory17[92][n].get_scaleX() == 100
                and n != this._GenINFO[212]:
                AdjustImgInst("width", this._UIinventory17[92][n], 101)
                GrowImgInstREAL(this._UIinventory17[92][n], 117, 117, 0.14, "none")
                GrowImgInstREAL(this._UIinventory17[92][n], 117, 117, 0.14, "none")
            elif IsXYmouseWithinBounds(875, 960, 10 + 47 * n, 57 + 47 * n) == 0
                and 100 * this._UIinventory17[92][n].get_scaleX() == 117:
                GrowImgInstREAL(this._UIinventory17[92][n], 100, 100, 0.14, "none")
                GrowImgInstREAL(this._UIinventory17[92][n], 100, 100, 0.14, "none")
            if n == this._GenINFO[212]:
                this._UIinventory17[92][round(n)].set_alpha(1)
            else:
                this._UIinventory17[92][round(n)].set_alpha(0.7)
            if n == 2 and save.Research[17][39] == 0:
                this._UIinventory17[92][round(n)].set_alpha(0)
        if this._GenINFO[212] == 0:
            if IsXYmouseWithinBounds(409, 597, 423, 462) == 1
                and save.Research[7][10] > 0
                and 100 * this._UIinventory17[91].get_scaleX() == 100:
                AdjustImgInst("width", this._UIinventory17[91], 101)
                GrowImgInstREAL(this._UIinventory17[91], 117, 117, 0.14, "none")
                GrowImgInstREAL(this._UIinventory17[91], 117, 117, 0.14, "none")
            elif IsXYmouseWithinBounds(409, 597, 423, 462) == 0
                and 100 * this._UIinventory17[91].get_scaleX() == 117:
                GrowImgInstREAL(this._UIinventory17[91], 100, 100, 0.14, "none")
                GrowImgInstREAL(this._UIinventory17[91], 100, 100, 0.14, "none")
            this._UIinventory17[91].set_alpha(1)
            if save.Research[7][10] <= 0:
                this._UIinventory17[91].set_alpha(0.25)
            if this._GenINFO[221] == 1:
                this._UIinventory17[91].set_alpha(0)
        if this._GenINFO[212] == 2:
            isMouseDown()
            this._DN1 = round(
                floor((getMouseX() - 154) / 58) + 12
                * floor((getMouseY() - 50) / 58)
            )
            if IsXYmouseWithinBounds(156, 847, 52, 453) == 0
                or this._DN1 >= len(this._UIinventory17[96])
                or save.Research[7][9] <= this._DN1:
                this._GenINFO[218] = -1
            elif this._DN1 != this._GenINFO[218]:
                this._GenINFO[218] = this._DN1
            if this._GenINFO[218] != this._GenINFO[219]:
                if this._GenINFO[218] >= 0:
                    if this._UIinventory17On[95] == 1:
                        removeImage(this._UIinventory17[95])
                    this._UIinventory17[95] = addImgInst("JellyInfo_"
                      + floor(this._GenINFO[218] / 12)
                      + ".png")
                    this._UIinventory17On[95] = 1
                    attachImageToActor(this._UIinventory17[95], this.actor, 0, 0, 1)
                    this._UIinventory17[95].set_alpha(0)
                if this._GenINFO[218] >= 0:
                    GrowImgInstREAL(this._UIinventory17[96][floor(this._GenINFO[218])], 132, 132, 0.26, "Normal Out")
                if this._GenINFO[219] >= 0:
                    GrowImgInstREAL(this._UIinventory17[96][floor(this._GenINFO[219])], 100, 100, 0.2, "Normal Out")
                this._GenINFO[219] = this._GenINFO[218]
        if this._GenINFO[213] == 1:
            this._GenINFO[214] = max(49, min(426, floor(getMouseY() - 11)))
        this._GenINFO[215] = floor(this._GenINFO[217]
          * ((this._GenINFO[214] - 49) / 377))
        if this._GenINFO[215] != this._GenINFO[216]:
            this._GenINFO[216] = this._GenINFO[215]
            this._TRIGGEREDtext = "g"
            this._customEvent_JellyStuff()
        if this._GenINFO[225] >= 0:
            setXForImage(
                this._UIinventory17[97],
                round(
                    getMouseX() - 18 + 37
                    * JellyOperation("UnitOffset", this._GenINFO[225], 0)
                )
            )
            setYForImage(
                this._UIinventory17[97],
                round(
                    getMouseY() - 18 + 37
                    * JellyOperation("UnitOffset", this._GenINFO[225], 0)
                )
            )
        elif this._GenINFO[226] >= 0:
            setXForImage(
                this._UIinventory17[97],
                round(
                    getMouseX() - 18 + 37
                    * JellyOperation(
                        "UnitOffset",
                        save.Research[14][floor(this._GenINFO[226])], 0
                    )
                )
            )
            setYForImage(
                this._UIinventory17[97],
                round(
                    getMouseY() - 18 + 37
                    * JellyOperation(
                        "UnitOffset",
                        save.Research[14][floor(this._GenINFO[226])], 0
                    )
                )
            )
    elif this._UIinventory17On[87] == 1:
        for n in range(13):
            this._DN1 = n + 87
            if str(this._DN1) in "87 88 90 91 93 95 97".split(" "):
                if this._UIinventory17On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory17[floor(this._DN1)])
                    this._UIinventory17On[floor(this._DN1)] = 0
            else:
                for index5 in range(len(this._UIinventory17[floor(this._DN1)])):
                    if this._UIinventory17On[floor(this._DN1)][index5] == 1:
                        removeImage(this._UIinventory17[floor(this._DN1)][index5])
                        this._UIinventory17On[floor(this._DN1)][index5] = 0
        for n in range(len(this._GenINFO[224])):
            removeImage(this._GenINFO[224][n][0])
        this._GenINFO[224] = []
```

**Uses:** `AdjustImgInst`, `DistanceEqn`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `JellyOperation`, `Trigg`, `_customEvent_JellyStuff`, `addImgInst`, `get_scaleX`, `get_x`, `get_y`, `push`, `set_alpha`, `set_rotation`, `splice`, `split`  
**Reads:** `CustomLists`, `DNSM`, `MenuType2`, `Research`  

### _event_Minehead

**Inputs:** `e`

**Tables:** `Research[12][*]`, `Research[13][*]`, `Research[14][*]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 97:
        if this._UIinventory17On[11] == 0:
            if len(this._UIinventory17[13]) < 1:
                this._UIinventory17[11] = addImgInst("MineBG.png")
                this._UIinventory17[12] = addImgInst("MineBGt.png")
                this._UIinventory17[14] = addImgInst("MineBGb.png")
                this._UIinventory17[15] = addImgInst("MineBut3.png")
                GrowImgInstREAL(this._UIinventory17[15], 0, 0, 0, "OriginCentered")
                this._UIinventory17[16] = addImgInst("Blank.png")
                this._UIinventory17[19] = addImgInst("MineBgc.png")
                this._UIinventory17[21] = addImgInst("Blank.png")
                this._UIinventory17[22] = addImgInst("Blank.png")
                this._UIinventory17[23] = addImgInst("Blank.png")
                this._UIinventory17[24] = addImgInst("Blank.png")
                this._UIinventory17[26] = addImgInst("MineBGd.png")
                this._UIinventory17[30] = addImgInst("MineDark.png")
                this._UIinventory17[31] = addImgInst("MineHead0.png")
                this._UIinventory17[33] = addImgInst("MineBoom.png")
                AdjustImgInst("width", this._UIinventory17[31], 150)
                AdjustImgInst("height", this._UIinventory17[31], 150)
                this._UIinventory17[13].push(addImgInst("MineBut0.png"))
                GrowImgInstREAL(this._UIinventory17[13][0], 0, 0, 0, "OriginCentered")
                this._UIinventory17On[13].push(0)
                this._UIinventory17[13].push(addImgInst("MineBut1.png"))
                GrowImgInstREAL(this._UIinventory17[13][1], 0, 0, 0, "OriginCentered")
                this._UIinventory17On[13].push(0)
                this._UIinventory17[13].push(addImgInst("MineBut2.png"))
                GrowImgInstREAL(this._UIinventory17[13][2], 0, 0, 0, "OriginCentered")
                this._UIinventory17On[13].push(0)
                this._UIinventory17[13].push(addImgInst("MineButSel.png"))
                GrowImgInstREAL(this._UIinventory17[13][3], 0, 0, 0, "OriginCentered")
                this._UIinventory17On[13].push(0)
                this._UIinventory17[17].push(addImgInst("MineUpgBG.png"))
                this._UIinventory17On[17].push(0)
                this._UIinventory17[17].push(addImgInst("MineUpgBG.png"))
                this._UIinventory17On[17].push(0)
                this._UIinventory17[17].push(addImgInst("MineUpgBG.png"))
                this._UIinventory17On[17].push(0)
                this._UIinventory17[17].push(addImgInst("MineUpgBG.png"))
                this._UIinventory17On[17].push(0)
                this._UIinventory17[17].push(addImgInst("MineUpgBG.png"))
                this._UIinventory17On[17].push(0)
                this._UIinventory17[17].push(addImgInst("MineUpgBG.png"))
                this._UIinventory17On[17].push(0)
                this._UIinventory17[18].push(addImgInst("Blank.png"))
                this._UIinventory17On[18].push(0)
                this._UIinventory17[18].push(addImgInst("Blank.png"))
                this._UIinventory17On[18].push(0)
                this._UIinventory17[18].push(addImgInst("Blank.png"))
                this._UIinventory17On[18].push(0)
                this._UIinventory17[18].push(addImgInst("Blank.png"))
                this._UIinventory17On[18].push(0)
                this._UIinventory17[18].push(addImgInst("Blank.png"))
                this._UIinventory17On[18].push(0)
                this._UIinventory17[18].push(addImgInst("Blank.png"))
                this._UIinventory17On[18].push(0)
                for s in range(32):
                    this._UIinventory17[20].push(addImgInst("MineH"
                      + Minehead("MineheadID", s, 0)
                      + ".png"))
                    GrowImgInstREAL(this._UIinventory17[20][s], 0, 0, 0, "OriginCentered")
                    this._UIinventory17On[20].push(0)
                this._UIinventory17[25].push(addImgInst("MineHeada.png"))
                this._UIinventory17On[25].push(0)
                this._UIinventory17[25].push(addImgInst("MineHeada.png"))
                this._UIinventory17On[25].push(0)
                this._UIinventory17[25].push(addImgInst("MineHeada.png"))
                this._UIinventory17On[25].push(0)
                for s in range(72):
                    this._UIinventory17[27].push(addImgInst("Blank.png"))
                    this._UIinventory17On[27].push(0)
                for s in range(72):
                    this._UIinventory17[28].push(addImgInst("Blank.png"))
                    this._UIinventory17On[28].push(0)
                for s in range(72):
                    this._UIinventory17[29].push(addImgInst("Blank.png"))
                    this._UIinventory17On[29].push(0)
                for s in range(72):
                    this._GenINFO[32].push(0)
                    this._GenINFO[33].push(0)
                    this._GenINFO[48].push(0)
            save.dummyActor = []
            e = save.dummyActor
            s = save.OtherPlayers
            e.push(s[str(save.UserInfo[0])])
            save.DummyList = []
            save.DummyList.push(save.dummyActor[0].getAnimation())
            save.DummyList.push(save.dummyActor[0].getCurrentFrame())
            save.dummyActor[0].setAnimation("0")
            save.dummyActor[0].setCurrentFrame(0)
            this._UIinventory17[21] = new BitmapWrapper(new Bitmap(getImageForActor(save.dummyActor[0])))
            save.dummyActor[0].setAnimation(str(save.DummyList[0]))
            save.dummyActor[0].setCurrentFrame(floor(save.DummyList[1]))
            save.dummyActor = []
            e = save.dummyActor
            s = save.OtherPlayers
            e.push(s[str(save.UserInfo[0])].ActorEvents_20._HelmetActor)
            save.DummyList = []
            save.DummyList.push(save.dummyActor[0].getCurrentFrame())
            save.dummyActor[0].setAnimation("1")
            save.dummyActor[0].setCurrentFrame(floor(save.DummyList[0]))
            this._UIinventory17[23] = new BitmapWrapper(new Bitmap(getImageForActor(save.dummyActor[0])))
            save.dummyActor = []
            e = save.dummyActor
            s = save.OtherPlayers
            e.push(s[str(save.UserInfo[0])].ActorEvents_20._ShirtActor)
            s = []
            save.DummyList = s
            save.DummyList.push(save.dummyActor[0].getCurrentFrame())
            save.dummyActor[0].setCurrentFrame(0)
            this._UIinventory17[22] = new BitmapWrapper(new Bitmap(getImageForActor(save.dummyActor[0])))
            save.dummyActor[0].setCurrentFrame(floor(save.DummyList[0]))
            AdjustImgInst("width", this._UIinventory17[21], 600)
            AdjustImgInst("height", this._UIinventory17[21], 600)
            AdjustImgInst("width", this._UIinventory17[22], 600)
            AdjustImgInst("height", this._UIinventory17[22], 600)
            AdjustImgInst("width", this._UIinventory17[23], 600)
            AdjustImgInst("height", this._UIinventory17[23], 600)
            AdjustImgInst("width", this._UIinventory17[30], 96000)
            this._GenINFO[20] = min(31, save.Research[7][4])
            this._UIinventory17[30].set_alpha(0)
            attachImageToActor(
                this._UIinventory17[30],
                save.PixelHelperActor[27], 0, 0, 1
            )
            fadeImageTo(this._UIinventory17[30], 1, 0.3, Easing.linear)
            this._UIinventory17On[30] = 1
            attachImageToActor(
                this._UIinventory17[11],
                save.PixelHelperActor[27], 114, 8, 1
            )
            this._UIinventory17On[11] = 1
            attachImageToActor(
                this._UIinventory17[12],
                save.PixelHelperActor[27], 155, 19, 1
            )
            this._UIinventory17On[12] = 1
            attachImageToActor(
                this._UIinventory17[26],
                save.PixelHelperActor[27], 114, 8, 1
            )
            this._UIinventory17On[26] = 1
            attachImageToActor(
                this._UIinventory17[33],
                save.PixelHelperActor[27], 125, 76, 1
            )
            this._UIinventory17On[33] = 1
            this._UIinventory17[33].set_alpha(0)
            this._UIinventory17[26].set_alpha(0)
            for s in range(4):
                attachImageToActor(
                    this._UIinventory17[13][s],
                    save.PixelHelperActor[27], floor(["139", "369", "572", "132"][s]), round(78
                      + 28 * floor(s / 3)), 1
                )
                this._UIinventory17On[13][s] = 1
                this._UIinventory17[13][s].set_alpha(0.5)
            fadeImageTo(this._UIinventory17[13][0], 1, 0.3, Easing.linear)
            GrowImgInstREAL(this._UIinventory17[13][3], 100, 100, 0.14, "Back In")
            fadeImageTo(this._UIinventory17[13][3], 1, 0.3, Easing.linear)
            attachImageToActor(
                this._UIinventory17[14],
                save.PixelHelperActor[27], 134, 138, 1
            )
            this._UIinventory17On[14] = 1
            attachImageToActor(
                this._UIinventory17[15],
                save.PixelHelperActor[27], 297, 381, 1
            )
            this._UIinventory17[15].set_alpha(0.5)
            this._UIinventory17On[15] = 1
            for s in range(6):
                attachImageToActor(
                    this._UIinventory17[17][s],
                    save.PixelHelperActor[27], 126, round(144 + 52 * s), 1
                )
                this._UIinventory17On[17][s] = 1
            attachImageToActor(
                this._UIinventory17[19],
                save.PixelHelperActor[27], 124, 111, 1
            )
            this._UIinventory17On[19] = 1
            for s in range(32):
                Research_entry = floor(CustomLists.Research[12][floor(Minehead("MineheadID", s, 0))])
                attachImageToActor(
                    this._UIinventory17[20][s],
                    save.PixelHelperActor[27],
                    round(144 + 76 * (s - 8 * floor(s / 8))
                      + str(CustomLists.Research[14][Research_entry]).split(",")[0]),
                    round(152 + 80 * floor(s / 8)
                      + str(CustomLists.Research[14][Research_entry]).split(",")[1]), 1
                )
                this._UIinventory17On[20][s] = 1
                GrowImgInstREAL(
                    this._UIinventory17[20][s],
                    CustomLists.Research[13][Research_entry],
                    CustomLists.Research[13][Research_entry], 0.01, "None"
                )
            this._GenINFO[37] = 0
            e = 0
            this._GenINFO[36] = 0
            while e < 50:
                s = [e++]
                runLater(20 * s[0], this.actor) with e = s:
                    if this._GenINFO[36] == e[0]:
                        this._GenINFO[36] = e[0] + 1
            this._DT1 = "0,6;0,6;192,12"
            this._DN1 = -280
            this._DN2 = 222
            attachImageToActor(
                this._UIinventory17[21],
                save.PixelHelperActor[27], round(this._DN1
                  + str(this._DT1.split(";")[0]).split(",")[0]), round(this._DN2
                  + str(this._DT1.split(";")[0]).split(",")[1]), 1
            )
            this._UIinventory17On[21] = 1
            attachImageToActor(
                this._UIinventory17[22],
                save.PixelHelperActor[27], round(this._DN1
                  + str(this._DT1.split(";")[1]).split(",")[0]), round(this._DN2
                  + str(this._DT1.split(";")[1]).split(",")[1]), 1
            )
            this._UIinventory17On[22] = 1
            attachImageToActor(
                this._UIinventory17[23],
                save.PixelHelperActor[27], round(this._DN1
                  + str(this._DT1.split(";")[2]).split(",")[0]), round(this._DN2
                  + str(this._DT1.split(";")[2]).split(",")[1]), 1
            )
            this._UIinventory17On[23] = 1
            GrowImgInstREAL(this._UIinventory17[31], 0, 0, 0, "OriginBotCenter")
            attachImageToActor(
                this._UIinventory17[31],
                save.PixelHelperActor[27], 815, 342, 1
            )
            this._UIinventory17On[31] = 1
            this._UIinventory17[31].set_rotation(30)
            spinImageTo(this._UIinventory17[31], 0, 2, Easing.elasticOut)
            runLater(100, this.actor):
                this._GenINFO[35] = 0
            this._UIinventory17[12].set_alpha(1)
            AdjustImgInst("width", this._UIinventory17[11], 100)
            AdjustImgInst("height", this._UIinventory17[11], 100)
            this._GenINFO[19] = 0
            this._GenINFO[21] = 0
            this._GenINFO[28] = 0
            this._TRIGGEREDtext = "bce"
            this._customEvent_MineheadStuff()
        if this._GenINFO[28] == 0:
            if this._GenINFO[21] == 1:
                this._GenINFO[22] = max(116, min(430, floor(getMouseY() - 11)))
            this._GenINFO[23] = floor(this._GenINFO[25]
              * ((this._GenINFO[22] - 114) / 314))
            if this._GenINFO[23] != this._GenINFO[24]:
                this._GenINFO[24] = this._GenINFO[23]
                this._TRIGGEREDtext = "g"
                this._customEvent_MineheadStuff()
            this._DT1 = "132,334;362,542;567,720"
            e = 0
            while e < 3:
                s = e
                e += 1
                if s != this._GenINFO[19]:
                    if this._UIinventory17[13][s].get_alpha() == 0.5
                        and IsXYmouseWithinBounds(str(this._DT1.split(";")[s]).split(",")[0], str(this._DT1.split(";")[s]).split(",")[1], 74, 106) == 1:
                        fadeImageTo(this._UIinventory17[13][s], 0.75, 0.17, Easing.linear)
                    elif this._UIinventory17[13][s].get_alpha() == 0.75
                        and IsXYmouseWithinBounds(str(this._DT1.split(";")[s]).split(",")[0], str(this._DT1.split(";")[s]).split(",")[1], 74, 106) == 0:
                        fadeImageTo(this._UIinventory17[13][s], 0.5, 0.17, Easing.linear)
            e = this._GenINFO[28] == 1
            if this._GenINFO[19] == 0:
                if this._UIinventory17[15].get_alpha() == 0.5:
                    if save.Research[7][8] >= 1:
                        AdjustImgInst(
                            "width", this._UIinventory17[15], 100 + 3
                            * Trigg("sin", 0, 1.2)
                        )
                        AdjustImgInst(
                            "height", this._UIinventory17[15], 100 + 3
                            * Trigg("sin", 0, 1.2)
                        )
                    else:
                        AdjustImgInst(
                            "width", this._UIinventory17[15], 75 + 0
                            * Trigg("sin", 0, 1.2)
                        )
                        AdjustImgInst(
                            "height", this._UIinventory17[15], 75 + 0
                            * Trigg("sin", 0, 1.2)
                        )
                if this._UIinventory17[15].get_alpha() == 0.5
                    and IsXYmouseWithinBounds(296, 565, 378, 409) == 1
                    and save.Research[7][8] >= 1:
                    fadeImageTo(this._UIinventory17[15], 0.9, 0.17, Easing.linear)
                    GrowImgInstREAL(this._UIinventory17[15], 110, 110, 0.15, "None")
                elif this._UIinventory17[15].get_alpha() == 0.9
                    and IsXYmouseWithinBounds(296, 565, 378, 409) == 0:
                    fadeImageTo(this._UIinventory17[15], 0.5, 0.17, Easing.linear)
                    GrowImgInstREAL(this._UIinventory17[15], 100, 100, 0.17, "Back Out")
            else:
                this._UIinventory17[15].set_alpha(0)
            if this._GenINFO[19] == 2:
                isMouseDown()
                this._DN1 = round(
                    floor((getMouseX() - 134) / 76) + 8
                    * floor((getMouseY() - 128) / 80)
                )
                if IsXYmouseWithinBounds(134, 740, 128, 430) != 0
                    and this._DN1 < save.Research[7][4]:
                    if this._DN1 != this._GenINFO[26]:
                        this._GenINFO[26] = this._DN1
                else:
                    this._GenINFO[26] = -1
                if this._GenINFO[26] != this._GenINFO[27]:
                    if this._GenINFO[26] >= 0:
                        GrowImgInstREAL(
                            this._UIinventory17[20][floor(this._GenINFO[26])], 1.2
                            * CustomLists.Research[13][floor(CustomLists.Research[12][floor(Minehead("MineheadID", this._GenINFO[26], 0))])], 1.2
                            * CustomLists.Research[13][floor(CustomLists.Research[12][floor(Minehead("MineheadID", this._GenINFO[26], 0))])], 0.23, "Normal Out"
                        )
                    if this._GenINFO[27] >= 0:
                        GrowImgInstREAL(
                            this._UIinventory17[20][floor(this._GenINFO[27])],
                            CustomLists.Research[13][floor(CustomLists.Research[12][floor(Minehead("MineheadID", this._GenINFO[27], 0))])],
                            CustomLists.Research[13][floor(CustomLists.Research[12][floor(Minehead("MineheadID", this._GenINFO[27], 0))])], 0.18, "Normal Out"
                        )
                    this._GenINFO[27] = this._GenINFO[26]
        else:
            if this._GenINFO[30] == 1:
                this._UIinventory17[33].set_alpha((26 + 15 * Trigg("sin", 0, 1.9))
                  / 100)
            bringImageToFront(this._UIinventory17[16])
            this._UIinventory17[13][0].set_alpha(0)
            this._UIinventory17[13][1].set_alpha(0)
            this._UIinventory17[13][2].set_alpha(0)
            this._UIinventory17[15].set_alpha(0)
        if not (this._GenINFO[28] == 1 and this._GenINFO[30] <= 0):
            this._DT1 = "0,6;0,6;192,12"
            this._DN1 = round(-280 + this._GenINFO[36])
            this._DN2 = round(
                -10 * abs(Math.sin(0.01745329251994278
                  * (11 * this._GenINFO[36] - 190)))
                + -40 * abs(Math.sin(0.01745329251994278 * this._GenINFO[37])) + 222
            )
            setXForImage(this._UIinventory17[21], round(this._DN1
              + str(this._DT1.split(";")[0]).split(",")[0]))
            setYForImage(this._UIinventory17[21], round(this._DN2
              + str(this._DT1.split(";")[0]).split(",")[1]))
            setXForImage(this._UIinventory17[22], round(this._DN1
              + str(this._DT1.split(";")[1]).split(",")[0]))
            setYForImage(this._UIinventory17[22], round(this._DN2
              + str(this._DT1.split(";")[1]).split(",")[1]))
            setXForImage(this._UIinventory17[23], round(this._DN1
              + str(this._DT1.split(";")[2]).split(",")[0]))
            setYForImage(this._UIinventory17[23], round(this._DN2
              + str(this._DT1.split(";")[2]).split(",")[1]))
            this._GenINFO[37] = max(0, this._GenINFO[37] - 5)
    elif this._UIinventory17On[11] == 1:
        this._GenINFO[35] = 1
        for index in range(23):
            this._DN1 = index + 11
            if str(this._DN1) in "11 12 14 15 16 19 21 22 23 24 26 30 31 33".split(" "):
                if this._UIinventory17On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory17[floor(this._DN1)])
                    this._UIinventory17On[floor(this._DN1)] = 0
            else:
                for index2 in range(len(this._UIinventory17[floor(this._DN1)])):
                    if this._UIinventory17On[floor(this._DN1)][index2] == 1:
                        removeImage(this._UIinventory17[floor(this._DN1)][index2])
                        this._UIinventory17On[floor(this._DN1)][index2] = 0
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `Minehead`, `Trigg`, `_customEvent_MineheadStuff`, `addImgInst`, `getAnimation`, `getCurrentFrame`, `get_alpha`, `push`, `setAnimation`, `setCurrentFrame`, `set_alpha`, `set_rotation`, `split`  
**Reads:** `CustomLists`, `DummyList`, `MenuType2`, `OtherPlayers`, `PixelHelperActor`, `Research`, `UserInfo`, `dummyActor`  

### _event_RGroyalguardian

**Inputs:** `e`

**Tables:** `ArmoryUpg`, `ArmoryUpg[*][3]`, `Research[43][*]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 105:
        if this._UIinventory17On[81] == 0:
            if this._GenINFO[188] == 0:
                this._GenINFO[188] = 1
            this._GenINFO[189] = -1
            this._GenINFO[190] = 0
        if this._GenINFO[187] != this._GenINFO[189]:
            this._DN1 = 81
            if this._UIinventory17On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)])
                this._UIinventory17On[floor(this._DN1)] = 0
            this._DN1 = 82
            if this._UIinventory17On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)])
                this._UIinventory17On[floor(this._DN1)] = 0
            if save.RoyalG[0][floor(this._GenINFO[187])] == 0:
                this._UIinventory17[81] = addImgInst("RGstatBG0.png")
                this._UIinventory17[82] = addImgInst("RGshard"
                  + this._GenINFO[187] + ".png")
            else:
                this._UIinventory17[81] = addImgInst("RGstatBG1.png")
                this._UIinventory17[82] = addImgInst("RGenh.png")
            GrowImgInstREAL(this._UIinventory17[82], 1, 1, 1, "OriginCentered")
            attachImageToActor(this._UIinventory17[81], this.actor, 176, 2, 1)
            this._UIinventory17On[81] = 1
            attachImageToActor(this._UIinventory17[82], this.actor, 197, 60, 1)
            this._UIinventory17On[82] = 1
            this._GenINFO[189] = this._GenINFO[187]
        if this._UIinventory17On[82] == 1:
            this._UIinventory17[82].set_rotation(12 * Trigg("sin", 0, 1.5))
    elif this._UIinventory17On[81] == 1:
        this._DN1 = 81
        if this._UIinventory17On[floor(this._DN1)] == 1:
            removeImage(this._UIinventory17[floor(this._DN1)])
            this._UIinventory17On[floor(this._DN1)] = 0
        this._DN1 = 82
        if this._UIinventory17On[floor(this._DN1)] == 1:
            removeImage(this._UIinventory17[floor(this._DN1)])
            this._UIinventory17On[floor(this._DN1)] = 0
    if save.MenuType == 4:
        this._GenINFO[208] -= 1
        if this._GenINFO[208] < -40:
            this._GenINFO[208] = 0
            save.PixelHelperActor[3].shout("_customEvent_CollectAll")
    if save.MenuType2 == 106:
        if this._UIinventory17On[83] == 0:
            if len(this._UIinventory17[84]) < 1:
                this._UIinventory17[83] = addImgInst("RAbg.png")
                this._UIinventory17[84].push(addImgInst("Blank.png"))
                this._UIinventory17On[84].push(0)
                this._UIinventory17[84].push(addImgInst("Blank.png"))
                this._UIinventory17On[84].push(0)
                this._UIinventory17[84].push(addImgInst("Blank.png"))
                this._UIinventory17On[84].push(0)
                this._UIinventory17[84].push(addImgInst("Blank.png"))
                this._UIinventory17On[84].push(0)
                this._UIinventory17[84].push(addImgInst("Blank.png"))
                this._UIinventory17On[84].push(0)
                this._UIinventory17[84].push(addImgInst("Blank.png"))
                this._UIinventory17On[84].push(0)
                this._UIinventory17[84].push(addImgInst("Blank.png"))
                this._UIinventory17On[84].push(0)
                this._UIinventory17[85].push(addImgInst("Blank.png"))
                this._UIinventory17On[85].push(0)
                this._UIinventory17[85].push(addImgInst("Blank.png"))
                this._UIinventory17On[85].push(0)
                this._UIinventory17[85].push(addImgInst("Blank.png"))
                this._UIinventory17On[85].push(0)
                this._UIinventory17[85].push(addImgInst("Blank.png"))
                this._UIinventory17On[85].push(0)
                this._UIinventory17[85].push(addImgInst("Blank.png"))
                this._UIinventory17On[85].push(0)
                this._UIinventory17[85].push(addImgInst("Blank.png"))
                this._UIinventory17On[85].push(0)
                this._UIinventory17[85].push(addImgInst("Blank.png"))
                this._UIinventory17On[85].push(0)
                this._UIinventory17[86].push(addImgInst("Blank.png"))
                this._UIinventory17On[86].push(0)
                this._UIinventory17[86].push(addImgInst("Blank.png"))
                this._UIinventory17On[86].push(0)
                this._UIinventory17[86].push(addImgInst("Blank.png"))
                this._UIinventory17On[86].push(0)
                this._UIinventory17[86].push(addImgInst("Blank.png"))
                this._UIinventory17On[86].push(0)
                this._UIinventory17[86].push(addImgInst("Blank.png"))
                this._UIinventory17On[86].push(0)
                this._UIinventory17[86].push(addImgInst("Blank.png"))
                this._UIinventory17On[86].push(0)
                this._UIinventory17[86].push(addImgInst("Blank.png"))
                this._UIinventory17On[86].push(0)
                this._UIinventory17[86].push(addImgInst("Blank.png"))
                this._UIinventory17On[86].push(0)
                this._UIinventory17[86].push(addImgInst("Blank.png"))
                this._UIinventory17On[86].push(0)
                this._UIinventory17[86].push(addImgInst("Blank.png"))
                this._UIinventory17On[86].push(0)
            attachImageToActor(this._UIinventory17[83], this.actor, 0, 0, 1)
            this._UIinventory17On[83] = 1
            this._GenINFO[197] = -1
            this._GenINFO[198] = 0
            this._GenINFO[199] = round(len(CustomLists.ArmoryUpg) - 7)
            this._GenINFO[200] = -1
            this._GenINFO[201] = -1
            this._GenINFO[205] = -1
            save.PixelHelperActor[3].shout("_customEvent_CollectAll")
        this._GenINFO[208] -= 1
        if this._GenINFO[208] < -40:
            this._GenINFO[208] = 0
            save.PixelHelperActor[3].shout("_customEvent_CollectAll")
        if this._GenINFO[198] == 1:
            this._GenINFO[195] = max(0, min(371, getMouseY() - 57))
            this._GenINFO[196] = floor(min(this._GenINFO[199], this._GenINFO[195]
              / (371 / (1 + this._GenINFO[199]))))
        if this._GenINFO[200] != this._GenINFO[201]:
            this._GenINFO[201] = floor(this._GenINFO[200])
        if this._GenINFO[196] != this._GenINFO[197]:
            this._GenINFO[197] = floor(this._GenINFO[196])
            for t in range(7):
                if this._UIinventory17On[84][t] == 1:
                    removeImage(this._UIinventory17[84][t])
                if t + this._GenINFO[196] < RoyalG("ArmoryUpgUNLOCKED", 0, 0):
                    this._UIinventory17[84][t] = addImgInst("RAupg"
                      + CustomLists.Research[43 = ArmoryUpgradeOrder][round(t
                      + this._GenINFO[196])] + ".png")
                else:
                    this._UIinventory17[84][t] = addImgInst("Blank.png")
                attachImageToActor(this._UIinventory17[84][t], this.actor, 195, round(55
                  + 60 * t), 1)
                this._UIinventory17On[84][t] = 1
            for t in range(7):
                if this._UIinventory17On[85][t] == 1:
                    removeImage(this._UIinventory17[85][t])
                this._UIinventory17[85][t] = addImgInst("RGres"
                  + round(CustomLists.ArmoryUpg[round(t + this._GenINFO[196])][3])
                  + ".png")
                this._UIinventory17[85][t].set_alpha(0)
                attachImageToActor(this._UIinventory17[85][t], this.actor, 713, round(73
                  + 60 * t), 1)
                this._UIinventory17On[85][t] = 1
        if this._GenINFO[203] != this._GenINFO[205]:
            this._GenINFO[205] = floor(this._GenINFO[203])
            for index in range(10):
                if this._UIinventory17On[86][index] == 1:
                    removeImage(this._UIinventory17[86][index])
                this._UIinventory17[86][index] = addImgInst("RGres"
                  + round(index + 10 * this._GenINFO[203])
                  + ".png")
                this._UIinventory17[86][index].set_alpha(0)
                attachImageToActor(this._UIinventory17[86][index], this.actor, 195, round(112
                  + 27 * index), 1)
                this._UIinventory17On[86][index] = 1
    elif this._UIinventory17On[83] == 1:
        for index2 in range(4):
            this._DN1 = index2 + 83
            if str(this._DN1) in ["83", "999"]:
                if this._UIinventory17On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory17[floor(this._DN1)])
                    this._UIinventory17On[floor(this._DN1)] = 0
            else:
                for index3 in range(len(this._UIinventory17[floor(this._DN1)])):
                    if this._UIinventory17On[floor(this._DN1)][index3] == 1:
                        removeImage(this._UIinventory17[floor(this._DN1)][index3])
                        this._UIinventory17On[floor(this._DN1)][index3] = 0
```

**Uses:** `GrowImgInstREAL`, `RoyalG`, `Trigg`, `addImgInst`, `push`, `set_alpha`, `set_rotation`, `shout`  
**Reads:** `CustomLists`, `MenuType`, `MenuType2`, `PixelHelperActor`, `RoyalG`  

### _event_Research

**Inputs:** `e`

**Tables:** `Research[0]`, `Research[1][*]`, `Research[2]`, `Research[2][*]`

```python
if this.wrapper.enabled:
    if this._GenINFO[12] == 1:
        if isMouseDown():
            this._GenINFO[13] -= 1
            if this._GenINFO[13] <= 0:
                this._GenINFO[14] = max(3, this._GenINFO[14] / 1.15)
                this._GenINFO[13] = this._GenINFO[14]
                this._customEvent_HoldDownLol()
        else:
            this._GenINFO[12] = 0
    if save.MenuType2 == 96:
        if this._UIinventory17On[0] == 0:
            if len(this._UIinventory17[1]) < 10:
                this._UIinventory17[0] = addImgInst("ResearchBG.png")
                e = 0
                while e < 240:
                    e += 1
                    this._UIinventory17[1].push(addImgInst("Blank.png"))
                    this._UIinventory17On[1].push(0)
                e = 0
                while e < 240:
                    e += 1
                    this._UIinventory17[2].push(addImgInst("Blank.png"))
                    this._UIinventory17On[2].push(0)
                e = 0
                while e < 20:
                    e += 1
                    this._UIinventory17[3].push(addImgInst("Blank.png"))
                    this._UIinventory17On[3].push(0)
                e = 0
                while e < 80:
                    e += 1
                    this._UIinventory17[4].push(addImgInst("Blank.png"))
                    this._UIinventory17On[4].push(0)
                for index in range(len(CustomLists.Research[2])):
                    this._UIinventory17[5].push(addImgInst("ResPosty" + index + ".png"))
                    this._UIinventory17On[5].push(0)
                this._UIinventory17[6] = addImgInst("ResSqSel.png")
                e = 0
                while e < 80:
                    e += 1
                    this._UIinventory17[7].push(addImgInst("Blank.png"))
                    this._UIinventory17On[7].push(0)
                this._UIinventory17[9].push(addImgInst("Blank.png"))
                this._UIinventory17On[9].push(0)
                this._GenINFO[10].push(0)
                this._UIinventory17[9].push(addImgInst("Blank.png"))
                this._UIinventory17On[9].push(0)
                this._GenINFO[10].push(0)
                this._UIinventory17[10].push(addImgInst("ResDesc.png"))
                this._UIinventory17On[10].push(0)
                this._UIinventory17[10].push(addImgInst("ResRotBut0.png"))
                this._UIinventory17On[10].push(0)
                this._UIinventory17[10].push(addImgInst("ResRotBut1.png"))
                this._UIinventory17On[10].push(0)
                e = 0
                while e < 240:
                    e += 1
                    this._GenINFO[4].push(-1)
                    this._GenINFO[5].push(-2)
                    this._GenINFO[11].push(0)
                e = 0
                while e < len(CustomLists.Research[2]):
                    e += 1
                    this._GenINFO[18].push(0)
            this._TRIGGEREDtext = "h"
            this._customEvent_ResearchStuffs()
            this._DN1 = ResearchStuff("TotalOccurrencesFound", -1, 0)
            this._DN1 = ResearchStuff("TotalObsLVs", -1, 0)
            this._GenINFO[0] = 0
            this._GenINFO[1] = -1
            this._GenINFO[2] = -1
            this._GenINFO[3] = -1
            for i in range(240):
                this._GenINFO[4][i] = -1
                this._GenINFO[5][i] = -2
            attachImageToActor(this._UIinventory17[0], this.actor, 0, 0, 1)
            this._UIinventory17On[0] = 1
            attachImageToActor(this._UIinventory17[6], this.actor, 0, 0, 1)
            this._UIinventory17On[6] = 1
            this._UIinventory17[6].set_scaleX(0)
            for i in range(len(this._UIinventory17[9])):
                this._UIinventory17[9][i] = addImgInst("ResBut" + i + ".png")
                GrowImgInstREAL(this._UIinventory17[9][i], 0, 0, 0, "OriginCentered")
                attachImageToActor(this._UIinventory17[9][i], this.actor, round(20
                  + 54 * i + 373 * floor((98 + i) / 100)), 385, 1)
                this._UIinventory17On[9][i] = 1
            attachImageToActor(this._UIinventory17[10][0], this.actor, 132, 389, 1)
            this._UIinventory17[10][1] = addImgInst("ResRotBut0.png")
            GrowImgInstREAL(this._UIinventory17[10][1], 0, 0, 0, "OriginCentered")
            attachImageToActor(this._UIinventory17[10][1], this.actor, 139, 399, 1)
            this._UIinventory17[10][2] = addImgInst("ResRotBut1.png")
            GrowImgInstREAL(this._UIinventory17[10][2], 0, 0, 0, "OriginCentered")
            attachImageToActor(this._UIinventory17[10][2], this.actor, 547, 399, 1)
            this._UIinventory17[10][0].set_alpha(0)
            this._UIinventory17On[10][0] = 1
            this._UIinventory17[10][1].set_alpha(0)
            this._UIinventory17On[10][1] = 1
            this._UIinventory17[10][2].set_alpha(0)
            this._UIinventory17On[10][2] = 1
            this._TRIGGEREDtext = "g"
            this._customEvent_ResearchStuffs()
            for i in range(20):
                this._UIinventory17[3][i] = addImgInst("ResShape"
                  + min(i, round(len(CustomLists.Research[0]) - 1))
                  + ".png")
                GrowImgInstREAL(this._UIinventory17[3][i], 0, 0, 0, "OriginCentered")
                attachImageToActor(this._UIinventory17[3][i], this.actor, 70, 70, 1)
                this._UIinventory17On[3][i] = 1
                if i >= ResearchStuff("ShapesOwned", 0, 0):
                    this._UIinventory17[3][i].set_alpha(0)
            e = 0
            while e < 80:
                i = e
                e += 1
                if i < ResearchStuff("MagnifiersOwned", 0, 0):
                    this._UIinventory17[7][i] = addImgInst("ResMagni"
                      + save.Research[5][round(4 * i + 3)]
                      + ".png")
                else:
                    this._UIinventory17[7][i] = addImgInst("ResMagni0.png")
                GrowImgInstREAL(this._UIinventory17[7][i], 0, 0, 0, "OriginCentered")
                attachImageToActor(this._UIinventory17[7][i], this.actor, 0, 0, 1)
                setXForImage(
                    this._UIinventory17[7][i],
                    save.Research[5][round(4 * i)]
                )
                setYForImage(
                    this._UIinventory17[7][i],
                    save.Research[5][round(4 * i + 1)]
                )
                this._UIinventory17On[7][i] = 1
                if i >= ResearchStuff("MagnifiersOwned", 0, 0):
                    this._UIinventory17[7][i].set_alpha(0)
            for i in range(len(CustomLists.Research[2])):
                this._UIinventory17[5][i] = addImgInst("ResPosty" + i + ".png")
                GrowImgInstREAL(this._UIinventory17[5][i], 0, 0, 0, "OriginCentered")
                attachImageToActor(
                    this._UIinventory17[5][i], this.actor,
                    floor(str(CustomLists.Research[2][i]).split(",")[0]),
                    floor(str(CustomLists.Research[2][i]).split(",")[1]), 1
                )
                this._UIinventory17On[5][i] = 1
                if i >= ResearchStuff("PostyNotesOwned", 0, 0):
                    this._UIinventory17[5][i].set_alpha(0)
            this._TRIGGEREDtext = "abde"
            this._customEvent_ResearchStuffs()
        this._GenINFO[16] += 1
        if this._GenINFO[16] >= 10 and this._GenINFO[15] == 1:
            this._GenINFO[15] = 0
            this._GenINFO[16] = 0
            this._TRIGGEREDtext = "f"
            this._customEvent_ResearchStuffs()
        if this._GenINFO[1] >= 0:
            bringImageToFront(this._UIinventory17[6])
            this._UIinventory17[6].set_scaleX(1)
            setXForImage(this._UIinventory17[6], round(9
              + 30 * (this._GenINFO[1] - 20 * floor(this._GenINFO[1] / 20))))
            setYForImage(this._UIinventory17[6], round(18
              + 30 * floor(this._GenINFO[1] / 20)))
        else:
            this._UIinventory17[6].set_scaleX(0)
        if this._GenINFO[6] >= 0 and this._GenINFO[3] == this._GenINFO[6]:
            if save.Research[6][round(4 * this._GenINFO[6])] + (getMouseX() - this._GenINFO[7]) >= 10
                and save.Research[6][round(4 * this._GenINFO[6])] + (getMouseX() - this._GenINFO[7] + str(CustomLists.Research[1][floor(this._GenINFO[6])]).split(",")[0]) <= 616:
                save.Research[6][round(4 * this._GenINFO[6])] += (getMouseX()
                  - this._GenINFO[7])
                this._GenINFO[7] = getMouseX()
            if save.Research[6][round(4 * this._GenINFO[6] + 1)] + (getMouseY() - this._GenINFO[8]) >= 20
                and save.Research[6][round(4 * this._GenINFO[6] + 1)] + (getMouseY() - this._GenINFO[8] + str(CustomLists.Research[1][floor(this._GenINFO[6])]).split(",")[1]) <= 375:
                save.Research[6][round(4 * this._GenINFO[6]
                  + 1)] += (getMouseY() - this._GenINFO[8])
                this._GenINFO[8] = getMouseY()
            this._TRIGGEREDtext = "cb"
            this._customEvent_ResearchStuffs()
        for i in range(floor(min(floor(len(save.Research[6]) / 4), ResearchStuff("ShapesOwned", 0, 0)))):
            this._UIinventory17[3][i].set_alpha(round(save.Research[7][1]) / 100)
            bringImageToFront(this._UIinventory17[3][i])
            setXForImage(
                this._UIinventory17[3][i],
                save.Research[6][round(4 * i)]
            )
            setYForImage(
                this._UIinventory17[3][i],
                save.Research[6][round(4 * i + 1)]
            )
            this._UIinventory17[3][i].set_rotation(save.Research[6][round(4 * i + 2)])
        for i in range(len(this._UIinventory17[9])):
            if this._GenINFO[1] >= 0:
                this._UIinventory17[9][i].set_alpha(0)
            else:
                this._UIinventory17[9][i].set_alpha(1)
            if i == 0:
                if this._GenINFO[0] != 1.5
                    and this._GenINFO[0] != 2
                    or this._GenINFO[10][i] != 0:
                    if this._GenINFO[0] != 1.5
                        and this._GenINFO[0] != 2
                        and this._GenINFO[10][i] == 1:
                        this._GenINFO[10][i] = 0
                        clearFiltersForImage(this._UIinventory17[9][i])
                else:
                    this._GenINFO[10][i] = 1
                    setFilterForImage(
                        this._UIinventory17[9][i],
                        createBrightnessFilter(25)
                    )
            elif i == 1:
                if this._GenINFO[0] == 1 and this._GenINFO[10][i] == 0:
                    this._GenINFO[10][i] = 1
                    setFilterForImage(
                        this._UIinventory17[9][i],
                        createBrightnessFilter(25)
                    )
                elif this._GenINFO[0] != 1 and this._GenINFO[10][i] == 1:
                    this._GenINFO[10][i] = 0
                    clearFiltersForImage(this._UIinventory17[9][i])
        e = 0
        t = len(this._UIinventory17[5])
        while e < t:
            i = e
            e += 1
            if i == this._GenINFO[17] and this._GenINFO[18][i] == 0:
                this._GenINFO[18][i] = 1
                setFilterForImage(
                    this._UIinventory17[5][i],
                    createBrightnessFilter(17)
                )
            elif i != this._GenINFO[17] and this._GenINFO[18][i] == 1:
                this._GenINFO[18][i] = 0
                clearFiltersForImage(this._UIinventory17[5][i])
        isMouseDown()
        this._GenINFO[2] = -1
        if IsXYmouseWithinBounds(642, 940, 39, 365) == 1:
            this._DN1 = round(
                floor((getMouseX() - 642) / 38) + 8
                * floor(
                    (getMouseY() - 39)
                    / ResearchStuff("OccurrenceYspacing", 0, 0)
                )
            )
            if this._DN1 < ResearchStuff("OccurrencesToBeFound", 0, 0):
                this._GenINFO[2] = this._DN1
        if this._GenINFO[2] == -1 and this._GenINFO[3] >= 100:
            this._GenINFO[2] = round(this._GenINFO[3] + 900)
        if this._GenINFO[2] != this._GenINFO[9]:
            for i in range(80):
                if this._UIinventory17On[4][i] == 1:
                    if i == this._GenINFO[2]:
                        GrowImgInstREAL(this._UIinventory17[4][i], 130, 130, 0.15, "None")
                    elif i == this._GenINFO[9]:
                        GrowImgInstREAL(this._UIinventory17[4][i], 100, 100, 0.15, "None")
            this._GenINFO[9] = this._GenINFO[2]
            if this._UIinventory17On[8] == 1:
                removeImage(this._UIinventory17[8])
                this._UIinventory17On[8] = 0
            if this._GenINFO[2] >= 0:
                if this._GenINFO[2] >= 1000:
                    this._UIinventory17[8] = addImgInst("ResMagni"
                      + save.Research[5][round(4 * round(this._GenINFO[2] - 1000) + 3)]
                      + ".png")
                elif save.Research[2][floor(this._GenINFO[2])] >= 1:
                    this._UIinventory17[8] = getExternalImage("ResObj"
                      + this._GenINFO[2] + ".png").clone()
                    this._DN2 = save.Research[4][floor(this._GenINFO[2])]
                    this._DT1 = "149,148,148;152,116,99;116,187,207;204,167,93;77,115,239;202,47,225;225,47,47;44,151,69;255,138,195;255,137,46;118,104,121"
                    e = this._UIinventory17[8]
                    n = 148
                    i = 148
                    if null == n:
                        n = 0
                    if null == i:
                        i = 0
                    t = 149
                    s = round(max(0, str(this._DT1.split(";")[floor(min(10, this._DN2))]).split(",")[0]
                      - 8 * max(0, this._DN2 - 10)))
                    r = floor(max(0, str(this._DT1.split(";")[floor(min(10, this._DN2))]).split(",")[1]
                      - 8 * max(0, this._DN2 - 10)))
                    temp = floor(max(0, str(this._DT1.split(";")[floor(min(10, this._DN2))]).split(",")[2]
                      - 8 * max(0, this._DN2 - 10)))
                    if null == temp:
                        temp = 0
                    if null == r:
                        r = 0
                    if null == s:
                        s = 0
                    imageSwapColor(e, t << 16 | i << 8 | n, s << 16 | r << 8 | temp)
                    this._UIinventory17[8] = new BitmapWrapper(new Bitmap(this._UIinventory17[8]))
                else:
                    this._UIinventory17[8] = addImgInst("ResObjQ.png")
                GrowImgInstREAL(this._UIinventory17[8], 0, 0, 0, "OriginCentered")
                AdjustImgInst("width", this._UIinventory17[8], 130)
                AdjustImgInst("height", this._UIinventory17[8], 130)
                GrowImgInstREAL(this._UIinventory17[8], 200, 200, 0.3, "None")
                attachImageToActor(this._UIinventory17[8], this.actor, 655, 395, 1)
                setOrderForImage(
                    this._UIinventory17[8],
                    getOrderForImage(this._UIinventory17[0]) + 1
                )
                this._UIinventory17On[8] = 1
        if this._UIinventory17On[8] == 1:
            this._UIinventory17[8].set_rotation(14 * Trigg("sin", 0, 1.3))
        if this._GenINFO[3] >= 100 and this._GenINFO[3] < 200:
            this._DN1 = round(this._GenINFO[3] - 100)
            if save.Research[5][round(4 * this._DN1)] + (getMouseX() - this._GenINFO[7]) >= 637
                and save.Research[5][round(4 * this._DN1)] + (getMouseX() - this._GenINFO[7]) <= 913:
                save.Research[5][round(4 * this._DN1)] += (getMouseX()
                  - this._GenINFO[7])
                this._GenINFO[7] = getMouseX()
            if save.Research[5][round(4 * this._DN1 + 1)] + (getMouseY() - this._GenINFO[8]) >= 35
                and save.Research[5][round(4 * this._DN1 + 1)] + (getMouseY() - this._GenINFO[8]) <= 420:
                save.Research[5][round(4 * this._DN1
                  + 1)] += (getMouseY() - this._GenINFO[8])
                this._GenINFO[8] = getMouseY()
        for i in range(floor(ResearchStuff("MagnifiersOwned", 0, 0))):
            this._UIinventory17[7][i].set_alpha(1)
            bringImageToFront(this._UIinventory17[7][i])
        if this._GenINFO[3] >= 100 and this._GenINFO[3] < 200:
            bringImageToFront(this._UIinventory17[7][round(this._GenINFO[3] - 100)])
            setXForImage(
                this._UIinventory17[7][round(this._GenINFO[3] - 100)],
                save.Research[5][round(4 * round(this._GenINFO[3] - 100))]
            )
            setYForImage(
                this._UIinventory17[7][round(this._GenINFO[3] - 100)],
                save.Research[5][round(4 * round(this._GenINFO[3] - 100) + 1)]
            )
        for i in range(len(this._UIinventory17[5])):
            bringImageToFront(this._UIinventory17[5][i])
    elif this._UIinventory17On[0] == 1:
        this._DN5 = Minehead("Button_Bonuses", 0, -1)
        for index2 in range(11):
            this._DN1 = index2
            if str(this._DN1) in ["0", "6", "8"]:
                if this._UIinventory17On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory17[floor(this._DN1)])
                    this._UIinventory17On[floor(this._DN1)] = 0
            else:
                for index3 in range(len(this._UIinventory17[floor(this._DN1)])):
                    if this._UIinventory17On[floor(this._DN1)][index3] == 1:
                        removeImage(this._UIinventory17[floor(this._DN1)][index3])
                        this._UIinventory17On[floor(this._DN1)][index3] = 0
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `Minehead`, `ResearchStuff`, `Trigg`, `_customEvent_HoldDownLol`, `_customEvent_ResearchStuffs`, `addImgInst`, `clone`, `push`, `set_alpha`, `set_rotation`, `set_scaleX`, `split`  
**Reads:** `CustomLists`, `MenuType2`, `Research`  

### _event_SushiandRG

**Tables:** `ArmoryUpg[*][0]`, `ArmoryUpg[*][3]`, `ArmoryUpg[*][4]`, `Research[43][*]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 105:
        if this._GenINFO[190] == 1:
            if IsXYmouseWithinBounds(711, 740, 5, 35) == 1
                or IsXYmouseWithinBounds(170, 740, 0, 150) == 0:
                runLater(20, this.actor):
                    this._GenINFO[187] = -1
                    save.MenuType2 = 0
            elif IsXYmouseWithinBounds(576, 723, 65, 113) == 1:
                this._TRIGGEREDtext = "a"
                this._customEvent_RG_Stuff()
        this._GenINFO[190] = 1
    if save.MenuType2 == 106:
        if IsXYmouseWithinBounds(868, 960, 0, 46) == 1 and this._GenINFO[198] != 1:
            runLater(40, this.actor):
                save.MenuType2 = 0
        else:
            for index in range(7):
                ArmoryUpgradeOrder_entry = floor(CustomLists.Research[43 = ArmoryUpgradeOrder][round(index
                  + this._GenINFO[196])])
                if index + this._GenINFO[196] < RoyalG("ArmoryUpgUNLOCKED", 0, 0)
                    and save.RoyalG[1][round(CustomLists.ArmoryUpg[round(index + this._GenINFO[196])][3])] >= RoyalG("ArmoryUpgCost", round(index + this._GenINFO[196]), 0)
                    and save.RoyalG[2][ArmoryUpgradeOrder_entry] < CustomLists.ArmoryUpg[ArmoryUpgradeOrder_entry][4]
                    and IsXYmouseWithinBounds(800, 900, round(56 + 60 * index), round(102 + 60 * index)) == 1:
                    this._GenINFO[204] = round(index + this._GenINFO[196])
                    this._TRIGGEREDtext = "b"
                    this._customEvent_RG_Stuff()
                elif index + this._GenINFO[196] < RoyalG("ArmoryUpgUNLOCKED", 0, 0)
                    and IsXYmouseWithinBounds(212, 720, round(50 + 60 * index), round(78 + 60 * index)) == 1:
                    if "製" in str(CustomLists.ArmoryUpg[ArmoryUpgradeOrder_entry][0]):
                        if this._GenINFO[200] == round(index + this._GenINFO[196]):
                            this._GenINFO[200] = -1
                        else:
                            this._GenINFO[200] = round(index + this._GenINFO[196])
                    else:
                        this._GenINFO[200] = -1
                    if CustomLists.Research[43 = ArmoryUpgradeOrder][round(index + this._GenINFO[196])] == 77:
                        if getMouseX() < 500:
                            if save.RoyalG[3][7] >= 1:
                                save.RoyalG[3][7] = round(save.RoyalG[3][7] - 1)
                        elif save.RoyalG[3][7] < 4:
                            save.RoyalG[3][7] = round(save.RoyalG[3][7] + 1)
                    if CustomLists.Research[43 = ArmoryUpgradeOrder][round(index + this._GenINFO[196])] == 79:
                        if getMouseX() < 500:
                            if save.RoyalG[3][2] >= 1:
                                save.RoyalG[3][2] = round(save.RoyalG[3][2] - 1)
                        elif save.RoyalG[3][2] < 3:
                            save.RoyalG[3][2] = round(save.RoyalG[3][2] + 1)
            if this._GenINFO[203] != 0 and IsXYmouseWithinBounds(0, 50, 78, 114) == 1:
                this._GenINFO[203] = round(this._GenINFO[203] - 1)
            if not (this._GenINFO[203] >= round(RoyalG("MapWorldsUnlocked", 0, 0) - 1)
                or IsXYmouseWithinBounds(93, 143, 78, 114) != 1):
                this._GenINFO[203] = round(this._GenINFO[203] + 1)
            this._GenINFO[198] = 0
    if save.MenuType2 == 102:
        for n in range(3):
            if IsXYmouseWithinBounds(750 + 69 * n, 819 + 69 * n, 0, 48) == 1:
                if this._GenINFO[142] == 0:
                    this._TRIGGEREDtext = "a"
                if this._GenINFO[142] == 1:
                    this._TRIGGEREDtext = "c"
                if this._GenINFO[142] == 2:
                    this._TRIGGEREDtext = "e"
                if n == 0:
                    this._TRIGGEREDtext += "b"
                if n == 1:
                    this._TRIGGEREDtext += "dg"
                if n == 2:
                    this._TRIGGEREDtext += "f"
                    this._DN1 = SushiStuff("UniqueSushi", -1, 0)
                this._GenINFO[142] = n
                this._customEvent_sushistuff()
                AdjustImgInst("width", this._UIinventory17[67][n], 117)
                AdjustImgInst("height", this._UIinventory17[67][n], 117)
                GrowImgInstREAL(this._UIinventory17[67][n], 100, 100, 0.14, "none")
        if IsXYmouseWithinBounds(909, 956, 152, 195) == 1:
            this._TRIGGEREDtext = "A"
            this._customEvent_sushistuff2()
        if IsXYmouseWithinBounds(752, 800, 149, 192) == 1:
            this._TRIGGEREDtext = "B"
            this._customEvent_sushistuff2()
        if SushiStuff("ViewTiersUnlocked", 0, 0) == 1
            and IsXYmouseWithinBounds(171, 226, 0, 32) == 1:
            if save.OptionsListAccount[522] == 0:
                save.OptionsListAccount[522] = 1
            else:
                save.OptionsListAccount[522] = 0
        for n in range(15):
            if IsXYmouseWithinBounds(26 + 47 * n, 72 + 47 * n, 410, 462) == 1:
                if save.Sushi[3][n] >= 0:
                    if save.Sushi[3][n] < SushiStuff("FireTypesUnlocked", 0, 0):
                        save.Sushi[3][n] = round(save.Sushi[3][n] + 1)
                    else:
                        save.Sushi[3][n] = 0
                    this._GenINFO[156][n].setCurrentFrame(round(10 * save.Sushi[3][n]))
                    this._GenINFO[156][n].growTo(1.4, 0.7, 0, Easing.linear)
                    this._GenINFO[156][n].growTo(1, 1, 1.2, Easing.elasticOut)
                break
        if this._GenINFO[151] >= 0:
            if this._UIinventory17On[68][0] == 1:
                removeImage(this._UIinventory17[68][0])
                this._UIinventory17On[68][0] = 0
            if this._GenINFO[142] == 0 and IsXYmouseWithinBounds(28, 728, 32, 403) == 1:
                this._DN2 = round(
                    floor((getMouseX() - 26) / 47) + 15
                    * floor((getMouseY() - 30) / 47)
                )
                if this._GenINFO[151] != this._DN2:
                    if this._GenINFO[150] == 0:
                        if save.Sushi[1][floor(this._DN2)] >= 0:
                            if save.Sushi[0][floor(this._DN2)] == save.Sushi[0][floor(this._GenINFO[151])]:
                                save.Sushi[0][floor(this._GenINFO[151])] = -1
                                this._TRIGGEREDtext = "i" + this._DN2
                            else:
                                this._DN3 = save.Sushi[0][floor(this._GenINFO[151])]
                                save.Sushi[0][floor(this._GenINFO[151])] = round(save.Sushi[0][floor(this._DN2)])
                                save.Sushi[0][floor(this._DN2)] = round(this._DN3)
                                this._TRIGGEREDtext = "h" + this._DN2
                            this._customEvent_sushistuff()
                            this._TRIGGEREDtext = "h" + this._GenINFO[151]
                            this._customEvent_sushistuff()
                    else:
                        this._DN3 = save.Sushi[1][floor(this._GenINFO[151])]
                        save.Sushi[1][floor(this._GenINFO[151])] = round(save.Sushi[1][floor(this._DN2)])
                        save.Sushi[1][floor(this._DN2)] = round(this._DN3)
                        this._TRIGGEREDtext = "h" + this._DN2
                        this._customEvent_sushistuff()
                        this._TRIGGEREDtext = "h" + this._GenINFO[151]
                        this._customEvent_sushistuff()
            for index2 in range(120):
                if this._UIinventory17[65][index2].get_alpha() == 0.25:
                    this._UIinventory17[65][index2].set_alpha(1)
                if this._UIinventory17[66][index2].get_alpha() == 0.25:
                    this._UIinventory17[66][index2].set_alpha(1)
        this._GenINFO[151] = -1
        if this._GenINFO[142] == 1:
            this._TRIGGEREDtext = "j"
            this._customEvent_sushistuff()
            this._TRIGGEREDtext = "g"
            this._customEvent_sushistuff()
        if SushiStuff("isButtonUnlocked", 0, 0) == 1
            and IsXYmouseWithinBounds(749, 807, 87, 148) == 1:
            if this._GenINFO[150] == 0:
                this._GenINFO[150] = 1
                setFilterForImage(
                    this._UIinventory17[67][6],
                    createBrightnessFilter(25)
                )
                this._UIinventory17[67][6].set_rotation(25)
                spinImageTo(this._UIinventory17[67][6], 0, 0.4, Easing.backOut)
            else:
                this._GenINFO[150] = 0
                clearFiltersForImage(this._UIinventory17[67][6])
                AdjustImgInst("width", this._UIinventory17[67][6], 90)
                AdjustImgInst("height", this._UIinventory17[67][6], 90)
                GrowImgInstREAL(this._UIinventory17[67][6], 100, 100, 0.2, "none")
        i = 0
        while i < 3:
            n = i++
            if SushiStuff("isButtonUnlocked", round(n + 1), 0) == 1
                and IsXYmouseWithinBounds(810 + 48 * n, 857 + 48 * n, 87, 148) == 1
                and save.Sushi[4][round(n + 5)] >= 1:
                this._UIinventory17[67][round(n + 7)].set_rotation(-70)
                spinImageTo(this._UIinventory17[67][round(n
                  + 7)], 0, 2, Easing.elasticOut)
                AdjustImgInst("width", this._UIinventory17[67][round(n + 7)], 50)
                AdjustImgInst("height", this._UIinventory17[67][round(n + 7)], 50)
                GrowImgInstREAL(this._UIinventory17[67][round(n
                  + 7)], 100, 100, 0.6, "Back Out")
                if randomFloat() >= SushiStuff("FreeShaker", n, 0):
                    save.Sushi[4][round(n + 5)] = round(save.Sushi[4][round(n + 5)] - 1)
                if n == 0:
                    this._GenINFO[210] = 0
                    this._GenINFO[211] = 0
                    for index3 in range(120):
                        if save.Sushi[0][index3] >= 0
                            and randomFloat() < pow(0.5, max(0, save.Sushi[0][index3] - (min(SushiStuff("UniqueSushi", 0, 0), SushiStuff("MaxTier", 0, 0) - 10) - 8))):
                            this._GenINFO[158] = 1
                            this._TRIGGEREDtext = "i" + index3
                            this._customEvent_sushistuff()
                    this._GenINFO[210] = 0
                    this._GenINFO[211] = 0
                if n == 1:
                    for index4 in range(120):
                        if save.Sushi[0][index4] >= 0
                            and save.Sushi[5][floor(save.Sushi[0][index4])] == 0:
                            if randomFloat() < SushiStuff("PerfectOdds", save.Sushi[0][index4], 0):
                                save.Sushi[5][floor(save.Sushi[0][index4])] = 1
                                this._DL1 = []
                                this._DL1.push(addImgInst("SushiPerfecto.png"))
                                GrowImgInstREAL(this._DL1[0], 1, 1, 1, "OriginCentered")
                                attachImageToActor(this._DL1[0], this.actor, round(47
                                  * (index4 - 15 * floor(index4 / 15))
                                  - 11), round(16 + 47
                                  * floor(index4 / 15)), 1)
                                AdjustImgInst("width", this._DL1[0], 15)
                                AdjustImgInst("height", this._DL1[0], 15)
                                GrowImgInstREAL(this._DL1[0], 100, 100, 1.5, "Bounce Out")
                                moveImageBy(this._DL1[0], 0, -20, 3, Easing.quadOut)
                                fadeImageTo(this._DL1[0], 0, 3, Easing.expoIn)
                                this._DL1.push(2)
                                this._DL1.push(500)
                                this._GenINFO[160].push(this._DL1)
                                this._DN7 = SushiStuff("KnowledgeBonusTOT", 0, -1)
                            else:
                                this._DL1 = []
                                this._DL1.push(addImgInst("SushiNope.png"))
                                GrowImgInstREAL(this._DL1[0], 1, 1, 1, "OriginCentered")
                                attachImageToActor(this._DL1[0], this.actor, round(28
                                  + 47 * (index4 - 15 * floor(index4 / 15))), round(22
                                  + 47 * floor(index4 / 15)), 1)
                                moveImageBy(this._DL1[0], 0, -5, 1, Easing.quadOut)
                                fadeImageTo(this._DL1[0], 0, 1, Easing.expoIn)
                                this._DL1.push(2)
                                this._DL1.push(500)
                                this._GenINFO[160].push(this._DL1)
                if n == 2:
                    save.Sushi[4][3] += SushiStuff("SaffronHRS", 0, 0)
                        * SushiStuff("CurrencyGain", 0, 0)
                if SushiStuff("UpgradeQTY", 20, 0) >= 1:
                    save.Sushi[4][0] += SushiStuff("FuelGen", 0, 0)
                    if randomFloat() < SushiStuff("UpgradeQTY", 20, 0) / 100:
                        save.Sushi[4][0] += 9 * SushiStuff("FuelGen", 0, 0)
        this._GenINFO[143] = 0
        this._DN7 = SushiStuff("CurrencyperHR", -1, 0)
        this._DN7 = SushiStuff("OrangeFireSum", -1, 0)
        this._TRIGGEREDtext = "m"
        this._customEvent_sushistuff()
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `RoyalG`, `SushiStuff`, `_customEvent_RG_Stuff`, `_customEvent_sushistuff`, `_customEvent_sushistuff2`, `addImgInst`, `get_alpha`, `growTo`, `push`, `setCurrentFrame`, `set_alpha`, `set_rotation`  
**Reads:** `CustomLists`, `MenuType2`, `OptionsListAccount`, `RoyalG`, `Sushi`  

### _event_Tournament

**Inputs:** `e`

**Tables:** `CompanionDB[*][0]`, `CompanionDB[*][3]`, `TournyStuff[25][1]`, `TournyStuff[25][2]`, `TournyStuff[25][6]`

```python
CompanionDB_entry = str(CustomLists.CompanionDB[floor(this._DN1)][0])
if this.wrapper.enabled:
    if save.MenuType2 == 98:
        if FirebaseStorage.statusAllPlayerMatches() != 0
            and FirebaseStorage.statusAllPlayerMatches() != -1
            or this._UIinventory17On[34] != 0:
            if FirebaseStorage.statusPlayerRaid() != 0
                and FirebaseStorage.statusPlayerRaid() != -1
                or this._UIinventory17On[34] != 0:
                if this._UIinventory17On[34] == 0:
                    if this._GenINFO[73] == 1:
                        this._GenINFO[73] = 0
                        this._UIinventory17[34] = addImgInst("TournyBG.png")
                        this._UIinventory17[39] = addImgInst("TournyTitle.png")
                        GrowImgInstREAL(this._UIinventory17[39], 0, 0, 0, "OriginCentered")
                        this._GenINFO[85].push(0)
                        this._GenINFO[85].push(0)
                        this._GenINFO[85].push(0)
                        this._GenINFO[85].push(0)
                        this._GenINFO[85].push(0)
                        this._GenINFO[85].push(0)
                        this._GenINFO[85].push(0)
                        this._GenINFO[85].push(0)
                        for s in range(floor(this._GenINFO[75])):
                            FirebaseStorage.fetchTournamentLeaderboard(round(s))
                            FirebaseStorage.fetchRaidLeaderboard(round(s))
                            this._GenINFO[100].push(0)
                        this._GenINFO[86].push("Nobody")
                        this._GenINFO[105].push(0)
                        this._GenINFO[86].push("Nobody")
                        this._GenINFO[105].push(0)
                        this._GenINFO[109].push(0)
                        this._GenINFO[111].push(0)
                        this._GenINFO[109].push(0)
                        this._GenINFO[111].push(0)
                        this._GenINFO[109].push(0)
                        this._GenINFO[111].push(0)
                        this._GenINFO[109].push(0)
                        this._GenINFO[111].push(0)
                        this._GenINFO[109].push(0)
                        this._GenINFO[111].push(0)
                        this._GenINFO[109].push(0)
                        this._GenINFO[111].push(0)
                        this._GenINFO[122].push(0)
                        this._GenINFO[122].push(0)
                        this._GenINFO[122].push(0)
                        this._GenINFO[122].push(0)
                        this._GenINFO[122].push(0)
                        this._GenINFO[122].push(0)
                        this._GenINFO[122].push(0)
                        this._GenINFO[122].push(0)
                        for s in range(6):
                            this._DL1 = []
                            this._DL1.push(str(str(CustomLists.TournyStuff[25][6]).split(";")[s]).split(",")[0])
                            this._DL1.push(str(str(CustomLists.TournyStuff[25][6]).split(";")[s]).split(",")[1])
                            this._GenINFO[112].push(this._DL1)
                        this._GenINFO[184].push(0)
                        this._GenINFO[184].push(0)
                        this._GenINFO[184].push(0)
                        this._GenINFO[185] = FirebaseStorage.getServerVarLoadString("RaidLoot")
                        this._GenINFO[209] = FirebaseStorage.getTournamentBackground()
                        this._GenINFO[194] = []
                        this._GenINFO[207] = []
                        this._DL1 = []
                        this._DL2 = FirebaseStorage.getCompanionInfoMe()
                        for s in range(len(this._DL2)):
                            if not (str(this._DL2[s]).split(",")[4] != 1
                                or str(this._DL2[s]).split(",")[0] in this._GenINFO[194]):
                                this._DL1.push(str(this._DL2[s]).split(",")[0]
                                  + ("," + str(this._DL2[s]).split(",")[4]))
                                this._GenINFO[194].push(str(this._DL2[s]).split(",")[0])
                                this._GenINFO[207].push(str(this._DL2[s]).split(",")[0])
                        for s in range(len(this._DL2)):
                            if str(this._DL2[s]).split(",")[0] not in this._GenINFO[194]:
                                this._DL1.push(str(this._DL2[s]).split(",")[0]
                                  + ("," + str(this._DL2[s]).split(",")[4]))
                                this._GenINFO[194].push(str(this._DL2[s]).split(",")[0])
                        this._GenINFO[99] = this._DL1
                        this._GenINFO[56] = FirebaseStorage.deepCopyList(this._DL1)
                    attachImageToActor(this._UIinventory17[34], this.actor, 0, 0, 1)
                    this._UIinventory17On[34] = 1
                    this._GenINFO[54] = 0
                    this._GenINFO[63] = this._GenINFO[76]
                    this._GenINFO[64] = -1
                    this._GenINFO[65] = this._GenINFO[76]
                    this._GenINFO[57] = save.GetPlayersUsernames[floor(save.OptionsListAccount[494])]
                    this._GenINFO[56] = FirebaseStorage.deepCopyList(this._GenINFO[99])
                    this._GenINFO[74] = "Nz-"
                    this._GenINFO[58] = 0
                    this._GenINFO[59] = 183
                    this._GenINFO[60] = 0
                    this._GenINFO[62] = 0
                    this._GenINFO[66] = -1
                    this._GenINFO[67] = -1
                    this._GenINFO[68] = 0
                    this._GenINFO[69] = 183
                    this._GenINFO[70] = 0
                    this._GenINFO[78] = 0
                    this._GenINFO[79] = 66
                    this._GenINFO[80] = 0
                    this._GenINFO[181] = 0
                    this._GenINFO[183] = 0
                    this._GenINFO[193] = 0
                    this._GenINFO[192] = 1
                    if FirebaseStorage.getShopData()[0][0] not in this._GenINFO[194]:
                        this._GenINFO[192] = 0
                    if FirebaseStorage.getShopData()[1][0] not in this._GenINFO[194]:
                        this._GenINFO[192] = 0
                    if FirebaseStorage.getShopData()[2][0] not in this._GenINFO[194]:
                        this._GenINFO[192] = 0
                    if FirebaseStorage.getShopData()[3][0] not in this._GenINFO[194]:
                        this._GenINFO[192] = 0
                    if FirebaseStorage.getShopData()[4][0] not in this._GenINFO[194]:
                        this._GenINFO[192] = 0
                    if len(FirebaseStorage.getCompanionInfoMe()) < 50:
                        this._GenINFO[192] = 0
                    save.DummyText = "a"
                    save.DummyText3 = "PetInTerritoryBattle"
                    createRecycledActor(
                        getActorType(1), 462, 127, 0
                    )
                    getLastCreatedActor().disableActorDrawing()
                    this._GenINFO[72] = getLastCreatedActor()
                    save.DummyText = "a"
                    save.DummyText3 = "PetInTerritoryBattle"
                    createRecycledActor(
                        getActorType(1), 452, 405, 0
                    )
                    getLastCreatedActor().disableActorDrawing()
                    this._GenINFO[107] = getLastCreatedActor()
                    save.DummyText = "a"
                    save.DummyText3 = "PetInTerritoryBattle"
                    createRecycledActor(
                        getActorType(1), 868, 100, 0
                    )
                    getLastCreatedActor().disableActorDrawing()
                    this._GenINFO[179] = getLastCreatedActor()
                    this._GenINFO[179].setAnimation(str(this._GenINFO[180]))
                    this._GenINFO[179].ActorEvents_1._MonsterType = str(this._GenINFO[180])
                    r = save.MonsterDefinitionsGET
                    r = r[this._GenINFO[179].ActorEvents_1._MonsterType].MovingFrame
                    this._GenINFO[179].ActorEvents_1._MovingFrame = r
                    r = save.MonsterDefinitionsGET
                    r = r[this._GenINFO[179].ActorEvents_1._MonsterType].DeathFrame
                    this._GenINFO[179].ActorEvents_1._DeathFrame = r
                    this._GenINFO[179].ActorEvents_1._LeashSize = 0
                    this._GenINFO[179].setY(78 + -1 * this._GenINFO[179].getHeight())
                    this._GenINFO[179].growTo(0.5, 0.5, 0, Easing.linear)
                    this._GenINFO[179].growTo(-1, 1, 0.25, Easing.expoOut)
                    this._GenINFO[179].enableActorDrawing()
                    save.DummyText = "a"
                    save.DummyText3 = "PetInTerritoryBattle"
                    createRecycledActor(
                        getActorType(1), 457, 405, 0
                    )
                    getLastCreatedActor().disableActorDrawing()
                    this._GenINFO[111][0] = getLastCreatedActor()
                    save.DummyText = "a"
                    save.DummyText3 = "PetInTerritoryBattle"
                    createRecycledActor(
                        getActorType(1), 457, 405, 0
                    )
                    getLastCreatedActor().disableActorDrawing()
                    this._GenINFO[111][1] = getLastCreatedActor()
                    save.DummyText = "a"
                    save.DummyText3 = "PetInTerritoryBattle"
                    createRecycledActor(
                        getActorType(1), 457, 405, 0
                    )
                    getLastCreatedActor().disableActorDrawing()
                    this._GenINFO[111][2] = getLastCreatedActor()
                    save.DummyText = "a"
                    save.DummyText3 = "PetInTerritoryBattle"
                    createRecycledActor(
                        getActorType(1), 457, 405, 0
                    )
                    getLastCreatedActor().disableActorDrawing()
                    this._GenINFO[111][3] = getLastCreatedActor()
                    save.DummyText = "a"
                    save.DummyText3 = "PetInTerritoryBattle"
                    createRecycledActor(
                        getActorType(1), 457, 405, 0
                    )
                    getLastCreatedActor().disableActorDrawing()
                    this._GenINFO[111][4] = getLastCreatedActor()
                    save.DummyText = "a"
                    save.DummyText3 = "PetInTerritoryBattle"
                    createRecycledActor(
                        getActorType(1), 457, 405, 0
                    )
                    getLastCreatedActor().disableActorDrawing()
                    this._GenINFO[111][5] = getLastCreatedActor()
                    for s in range(8):
                        save.DummyText = "a"
                        save.DummyText3 = "PetInTerritoryBattle"
                        createRecycledActor(
                            getActorType(1), 0, 0, 0
                        )
                        getLastCreatedActor().disableActorDrawing()
                        this._GenINFO[122][s] = getLastCreatedActor()
                    save.DummyText = "a"
                    save.DummyText3 = "PetInTerritoryBattle"
                    createRecycledActor(
                        getActorType(1), 0, 0, 0
                    )
                    getLastCreatedActor().disableActorDrawing()
                    this._GenINFO[184][0] = getLastCreatedActor()
                    save.DummyText = "a"
                    save.DummyText3 = "PetInTerritoryBattle"
                    createRecycledActor(
                        getActorType(1), 0, 0, 0
                    )
                    getLastCreatedActor().disableActorDrawing()
                    this._GenINFO[184][1] = getLastCreatedActor()
                    save.DummyText = "a"
                    save.DummyText3 = "PetInTerritoryBattle"
                    createRecycledActor(
                        getActorType(1), 0, 0, 0
                    )
                    getLastCreatedActor().disableActorDrawing()
                    this._GenINFO[184][2] = getLastCreatedActor()
                    if save.OptionsListAccount[493] < FirebaseStorage.getPlayerMatchDay():
                        this._GenINFO[63] = save.OptionsListAccount[495]
                        this._TRIGGEREDtext = "a"
                        this._customEvent_TournyStuff2()
                    else:
                        this._TRIGGEREDtext = "d"
                        this._customEvent_TournyStuff()
                if save.OptionsListAccount[496] != FirebaseStorage.getTournamentDay():
                    save.OptionsListAccount[496] = FirebaseStorage.getTournamentDay()
                    FirebaseStorage.fetchAllPlayerMatches()
                if save.OptionsListAccount[613] != FirebaseStorage.getCurrentRaidDay():
                    save.OptionsListAccount[613] = FirebaseStorage.getCurrentRaidDay()
                    FirebaseStorage.fetchPlayerRaid()
                if this._GenINFO[54] < 2:
                    this._GenINFO[106] = 0
                    this._GenINFO[55] = this._GenINFO[54]
                if this._GenINFO[54] == 0:
                    if this._GenINFO[68] == 1:
                        this._GenINFO[69] = max(183, min(374, floor(getMouseY() - 11)))
                    this._GenINFO[70] = floor((this._GenINFO[69] - 183) / 191 * 92)
                    if this._GenINFO[58] == 1:
                        this._GenINFO[59] = max(183, min(426, floor(getMouseY() - 11)))
                    this._GenINFO[60] = floor(max(1, ceil(max(120, FirebaseStorage.getStorage())
                      / 2) - 10) * ((this._GenINFO[59]
                      - 183) / 243))
                    if IsXYmouseWithinBounds(0, 75, 0, 75) == 1
                        and 100 * this._UIinventory17[61][0].get_scaleX() == 100:
                        GrowImgInstREAL(this._UIinventory17[61][0], 120, 120, 0.35, "none")
                        GrowImgInstREAL(this._UIinventory17[61][1], 120, 120, 0.35, "none")
                        moveImageTo(this._UIinventory17[61][1], 7, 2, 0.35, Easing.backOut)
                    elif IsXYmouseWithinBounds(0, 75, 0, 75) != 1
                        and 100 * this._UIinventory17[61][0].get_scaleX() == 120:
                        GrowImgInstREAL(this._UIinventory17[61][0], 100, 100, 0.25, "none")
                        GrowImgInstREAL(this._UIinventory17[61][1], 100, 100, 0.25, "none")
                        moveImageTo(this._UIinventory17[61][1], 7, 8, 0.25, Easing.backIn)
                    if this._GenINFO[62] == 1 and this._GenINFO[116] == 3:
                        for index in range(len(this._UIinventory17[62])):
                            if this._UIinventory17On[62][index] == 1:
                                this._UIinventory17[62][index].set_rotation(8
                                  * Trigg("sin", -0.05 * index, 1.2))
                                this._DN1 = this._UIinventory17[62][index].get_x()
                                  / Engine.SCALE
                                this._DN2 = this._UIinventory17[62][index].get_y()
                                  / Engine.SCALE
                                if IsXYmouseWithinBounds(this._DN1 + -36, this._DN1 + 36, this._DN2 + -36, this._DN2 + 36) == 1
                                    and 100 * this._UIinventory17[62][index].get_scaleX() == 200:
                                    GrowImgInstREAL(this._UIinventory17[62][index], 240, 240, 0.1, "none")
                                elif IsXYmouseWithinBounds(this._DN1 + -36, this._DN1 + 36, this._DN2 + -36, this._DN2 + 36) != 1
                                    and 100 * this._UIinventory17[62][index].get_scaleX() == 240:
                                    GrowImgInstREAL(this._UIinventory17[62][index], 200, 200, 0.15, "none")
                    if this._GenINFO[63] != this._GenINFO[64]:
                        if this._GenINFO[181] == 1:
                            this._GenINFO[66] = -1
                        this._TRIGGEREDtext = "a"
                        this._customEvent_TournyStuff()
                        this._GenINFO[64] = this._GenINFO[63]
                    if this._GenINFO[57] != this._GenINFO[74]:
                        this._TRIGGEREDtext = "b"
                        this._customEvent_TournyStuff()
                        this._GenINFO[74] = this._GenINFO[57]
                        this._GenINFO[66] = -1
                    if this._GenINFO[66] != this._GenINFO[67]:
                        if this._GenINFO[66] == -1:
                            this._GenINFO[72].disableActorDrawing()
                            this._UIinventory17[37].set_alpha(1)
                        else:
                            this._GenINFO[72].setAnimation(str(CustomLists.CompanionDB[floor(this._GenINFO[66])][0]))
                            this._GenINFO[72].ActorEvents_1._MonsterType = str(CustomLists.CompanionDB[floor(this._GenINFO[66])][0])
                            r = save.MonsterDefinitionsGET
                            r = r[this._GenINFO[72].ActorEvents_1._MonsterType].DeathFrame
                            this._GenINFO[72].ActorEvents_1._DeathFrame = r
                            r = save.MonsterDefinitionsGET
                            r = r[this._GenINFO[72].ActorEvents_1._MonsterType].MovingFrame
                            this._GenINFO[72].ActorEvents_1._MovingFrame = r
                            this._GenINFO[72].ActorEvents_1._LeashSize = 0
                            this._GenINFO[72].growTo(1, 1, 0, Easing.linear)
                            this._GenINFO[72].growTo(2, 2, 0.25, Easing.expoOut)
                            this._GenINFO[72].enableActorDrawing()
                            this._UIinventory17[37].set_alpha(0)
                        this._GenINFO[67] = this._GenINFO[66]
                elif this._GenINFO[54] == 1:
                    if this._GenINFO[77] == 0:
                        if this._GenINFO[78] == 1:
                            this._GenINFO[79] = max(66, min(435, floor(getMouseY()
                              - 11)))
                        this._GenINFO[80] = floor((this._GenINFO[79] - 66) / 369 * 31)
                elif this._GenINFO[54] == 2:
                    if this._GenINFO[87] == 0 and randomFloat() < 1:
                        if "temp" not in str(this._GenINFO[101][0][2]):
                            this._GenINFO[97] = -1
                        this._GenINFO[86][0] = this._GenINFO[101][0][0]
                        this._GenINFO[86][1] = this._GenINFO[101][1][0]
                        for s in range(len(this._GenINFO[82])):
                            recycleActor(this._GenINFO[82][s][0])
                        for s in range(len(this._GenINFO[83])):
                            recycleActor(this._GenINFO[83][s][0])
                        this._GenINFO[82] = []
                        this._GenINFO[83] = []
                        this._UIinventory17[44] = []
                        this._UIinventory17On[44] = []
                        this._UIinventory17[45] = []
                        this._UIinventory17On[45] = []
                        this._DN5 = round(len(this._GenINFO[101][0]) - 3)
                        for s in range(floor(this._DN5)):
                            this._DN1 = this._GenINFO[101][0][round(3 + s)]
                            this._DL1 = []
                            save.DummyText = "a"
                            save.DummyText3 = "PetInTerritoryBattle"
                            createRecycledActor(
                                getActorType(1),
                                round(16 + CustomLists.TournyStuff[25][1]
                                  / (2 * ceil(sqrt(this._DN5)))
                                  * (s - 2 * floor(s / (2 * ceil(sqrt(this._DN5))))
                                  * ceil(sqrt(this._DN5))
                                  + floor(s / (2 * ceil(sqrt(this._DN5)))) % 2
                                  * 0.5)), 0, 0
                            )
                            this._DL1.push(getLastCreatedActor())
                            this._DL1[0].setAnimation(CompanionDB_entry)
                            this._DL1[0].ActorEvents_1._MonsterType = CompanionDB_entry
                            r = save.MonsterDefinitionsGET
                            r = r[this._DL1[0].ActorEvents_1._MonsterType].DeathFrame
                            this._DL1[0].ActorEvents_1._DeathFrame = r
                            r = save.MonsterDefinitionsGET
                            r = r[this._DL1[0].ActorEvents_1._MonsterType].MovingFrame
                            this._DL1[0].ActorEvents_1._MovingFrame = r
                            this._DL1[0].ActorEvents_1._LeashSize = 0
                            this._DL1[0].setY(round(round(320
                              + CustomLists.TournyStuff[25][2]
                              / ceil(this._DN5 / (2 * ceil(sqrt(this._DN5))))
                              * (-0.5 * ceil(this._DN5 / (2 * ceil(sqrt(this._DN5)))) + floor(s / (2 * ceil(sqrt(this._DN5))))))
                              + CustomLists.CompanionDB[floor(this._DN1)][3]))
                            this._DL1.push(0)
                            this._DL1.push(999)
                            this._DL1.push(this._DL1[0].getX())
                            this._DL1.push(this._DL1[0].getY())
                            this._DL1.push(0)
                            this._DL1.push(this._DN1)
                            this._GenINFO[82].push(this._DL1)
                            this._UIinventory17[44].push(addImgInst("MfaceT"
                              + this._DN1 + ".png"))
                            this._UIinventory17On[44].push(0)
                        this._DN5 = round(len(this._GenINFO[101][1]) - 3)
                        for s in range(floor(this._DN5)):
                            this._DN1 = this._GenINFO[101][1][round(3 + s)]
                            this._DL1 = []
                            save.DummyText = "a"
                            save.DummyText3 = "PetInTerritoryBattle"
                            createRecycledActor(
                                getActorType(1),
                                round(900 + CustomLists.TournyStuff[25][1]
                                  / (2 * ceil(sqrt(this._DN5)))
                                  * -1 * (s - 2 * floor(s / (2 * ceil(sqrt(this._DN5))))
                                  * ceil(sqrt(this._DN5))
                                  + floor(s / (2 * ceil(sqrt(this._DN5)))) % 2
                                  * 0.5)), 0, 0
                            )
                            this._DL1.push(getLastCreatedActor())
                            this._DL1[0].setAnimation(CompanionDB_entry)
                            this._DL1[0].ActorEvents_1._MonsterType = CompanionDB_entry
                            r = save.MonsterDefinitionsGET
                            r = r[this._DL1[0].ActorEvents_1._MonsterType].DeathFrame
                            this._DL1[0].ActorEvents_1._DeathFrame = r
                            r = save.MonsterDefinitionsGET
                            r = r[this._DL1[0].ActorEvents_1._MonsterType].MovingFrame
                            this._DL1[0].ActorEvents_1._MovingFrame = r
                            this._DL1[0].ActorEvents_1._LeashSize = 0
                            this._DL1[0].setY(round(round(320
                              + CustomLists.TournyStuff[25][2]
                              / ceil(this._DN5 / (2 * ceil(sqrt(this._DN5))))
                              * (-0.5 * ceil(this._DN5 / (2 * ceil(sqrt(this._DN5)))) + floor(s / (2 * ceil(sqrt(this._DN5))))))
                              + CustomLists.CompanionDB[floor(this._DN1)][3]))
                            this._DL1[0].growTo(-1, 1, 0, Easing.linear)
                            this._DL1.push(0)
                            this._DL1.push(999)
                            this._DL1.push(this._DL1[0].getX())
                            this._DL1.push(this._DL1[0].getY())
                            this._DL1.push(0)
                            this._DL1.push(this._DN1)
                            this._GenINFO[83].push(this._DL1)
                            this._UIinventory17[45].push(addImgInst("MfaceT"
                              + this._DN1 + ".png"))
                            this._UIinventory17On[45].push(0)
                        this._GenINFO[88] = 0
                        this._GenINFO[89] = 0
                        this._GenINFO[87] = 1
                        this._GenINFO[90] = 35
                        this._GenINFO[84] = -1
                        this._TRIGGEREDtext = "ij"
                        this._customEvent_TournyStuff()
                    if this._GenINFO[87] == 1:
                        if this._GenINFO[132] > 0:
                            this._GenINFO[132] = max(0, this._GenINFO[132] + -1)
                            PlaySound("aTournyPow" + randomInt(1, 4))
                        if this._GenINFO[88] == 1:
                            this._GenINFO[88] = 0
                            this._TRIGGEREDtext = "i"
                            this._customEvent_TournyStuff()
                        if this._GenINFO[89] == 1:
                            this._GenINFO[89] = 0
                            this._TRIGGEREDtext = "j"
                            this._customEvent_TournyStuff()
                        this._DN1 = len(this._GenINFO[95])
                        for s in range(floor(this._DN1)):
                            this._GenINFO[95][round(this._DN1 - (s + 1))][1] -= 1
                            if this._GenINFO[95][round(this._DN1 - (s + 1))][1] <= 0:
                                removeImage(this._GenINFO[95][round(this._DN1
                                  - (s + 1))][0])
                                this._GenINFO[95].splice(round(this._DN1 - (s + 1)), 1)
                        if this._GenINFO[90] <= 0 and this._GenINFO[105][0] == 0:
                            this._GenINFO[84] = round(this._GenINFO[84] + 1)
                            if round(this._GenINFO[84]) < len(this._GenINFO[101][2]):
                                this._DL1 = this._GenINFO[101][2][round(this._GenINFO[84])]
                                this._DN4 = 0
                                for index2 in range(len(this._DL1)):
                                    if "x" not in str(this._DL1[index2]):
                                        if "+" in str(this._DL1[index2]):
                                            this._DN1 = str(this._DL1[index2]).split("+")[0]
                                            this._DN2 = str(this._DL1[index2]).split("+")[1]
                                            this._GenINFO[83][floor(this._DN2)][5] = 1
                                        else:
                                            this._DN1 = str(this._DL1[index2]).split("-")[0]
                                            this._DN2 = str(this._DL1[index2]).split("-")[1]
                                            this._GenINFO[82][floor(this._DN1)][5] = 1
                                    else:
                                        this._DN1 = StringTools.replace(StringTools.replace(str(this._DL1[index2]), "-", ""), "+", "").split("x")[0]
                                        this._DN2 = StringTools.replace(StringTools.replace(str(this._DL1[index2]), "-", ""), "+", "").split("x")[1]
                                        if "+" in str(this._DL1[index2]):
                                            this._GenINFO[83][floor(this._DN2)][5] = 1
                                        else:
                                            this._GenINFO[82][floor(this._DN1)][5] = 1
                                    this._DN3 = round(10
                                      * (0.1 * index2 + max(round((this._GenINFO[91] - 30 - this._GenINFO[82][floor(this._DN1)][3]) / this._GenINFO[94])
                                      / 10, round((this._GenINFO[83][floor(this._DN2)][3] - this._GenINFO[91]) / this._GenINFO[94])
                                      / 10)))
                                    this._GenINFO[82][floor(this._DN1)][2] = this._DN3
                                    this._GenINFO[83][floor(this._DN2)][2] = this._DN3
                                    this._DN4 = max(2 * this._DN3 - index2, this._DN4)
                                this._GenINFO[90] = this._DN4 + 2
            elif FirebaseStorage.statusPlayerRaid() != 0:
                FirebaseStorage.fetchPlayerRaid()
        elif FirebaseStorage.statusAllPlayerMatches() != 0:
            FirebaseStorage.fetchAllPlayerMatches()
    elif this._UIinventory17On[34] == 1:
        if null != this._GenINFO[72]:
            recycleActor(this._GenINFO[72])
        if null != this._GenINFO[107]:
            recycleActor(this._GenINFO[107])
        if null != this._GenINFO[179]:
            recycleActor(this._GenINFO[179])
        for s in range(len(this._GenINFO[96])):
            recycleActor(this._GenINFO[96][s])
        this._GenINFO[96] = []
        for s in range(len(this._GenINFO[122])):
            recycleActor(this._GenINFO[122][s])
        for s in range(len(this._GenINFO[184])):
            recycleActor(this._GenINFO[184][s])
        for s in range(len(this._GenINFO[82])):
            recycleActor(this._GenINFO[82][s][0])
        for s in range(len(this._GenINFO[83])):
            recycleActor(this._GenINFO[83][s][0])
        this._GenINFO[82] = []
        this._GenINFO[83] = []
        for s in range(len(this._GenINFO[95])):
            removeImage(this._GenINFO[95][s][0])
        this._GenINFO[95] = []
        for s in range(len(this._GenINFO[111])):
            recycleActor(this._GenINFO[111][s])
        for s in range(21):
            this._DN1 = s + 34
            if str(this._DN1) in "34 35 36 37 38 39 40 41 42 46 47 48 49 50 51".split(" "):
                if this._UIinventory17On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory17[floor(this._DN1)])
                    this._UIinventory17On[floor(this._DN1)] = 0
            else:
                for index3 in range(len(this._UIinventory17[floor(this._DN1)])):
                    if this._UIinventory17On[floor(this._DN1)][index3] == 1:
                        removeImage(this._UIinventory17[floor(this._DN1)][index3])
                        this._UIinventory17On[floor(this._DN1)][index3] = 0
        this._DN1 = 61
        for r in range(len(this._UIinventory17[floor(this._DN1)])):
            if this._UIinventory17On[floor(this._DN1)][r] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)][r])
                this._UIinventory17On[floor(this._DN1)][r] = 0
        this._DN1 = 62
        for r in range(len(this._UIinventory17[floor(this._DN1)])):
            if this._UIinventory17On[floor(this._DN1)][r] == 1:
                removeImage(this._UIinventory17[floor(this._DN1)][r])
                this._UIinventory17On[floor(this._DN1)][r] = 0
```

**Uses:** `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `PlaySound`, `Trigg`, `_customEvent_TournyStuff`, `_customEvent_TournyStuff2`, `addImgInst`, `disableActorDrawing`, `enableActorDrawing`, `getHeight`, `getX`, `getY`, `get_scaleX`, `get_x`, `get_y`, `growTo`, `push`, `setAnimation`, `setY`, `set_alpha`, `set_rotation`, `splice`, `split`  
**Reads:** `CustomLists`, `DummyText`, `DummyText3`, `GetPlayersUsernames`, `MenuType2`, `MonsterDefinitionsGET`, `OptionsListAccount`  

### _event_pressed

**Tables:** `Research[0][*]`, `Research[49][*]`

```python
Sushi_entry = save.Sushi[0][floor(this._DN2)]
if this.wrapper.enabled:
    if save.MenuType2 in (102, 106, 108, 105, 96, 97)
        or save.MenuType2 == 35
        and IsXYmouseWithinBounds(696, 811, 96, 135) == 1:
        this._GenINFO[12] = 1
        this._GenINFO[13] = 30
        this._GenINFO[14] = 30
    if this._LoadServerVar >= 2
        and IsXYmouseWithinBounds(0, 200, 0, 68) == 1
        and this._UIinventory17On[60] == 1:
        if this._LoadServerVar == 2:
            if save.OptionsListAccount[444] <= 0:
                save.OptionsListAccount[443] = round(save.OptionsListAccount[443] + 1)
                save.OptionsListAccount[444] = 2
                PlaySound("aBling")
                save.DummyPixelType = 10
                save.DummyNumber = 250
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
            removeImage(this._UIinventory17[60])
            this._UIinventory17On[60] = 0
        elif this._LoadServerVar == 3:
            removeImage(this._UIinventory17[60])
            this._UIinventory17On[60] = 0
        save.BlockMovement = 2
    if save.MenuType2 == 108:
        if this._GenINFO[212] == 1 and IsXYmouseWithinBounds(835, 874, 42, 456) == 1:
            this._GenINFO[213] = 1
        if this._GenINFO[212] == 0
            and this._GenINFO[227] == 0
            and this._GenINFO[221] == 0:
            if IsXYmouseWithinBounds(0, 133, 45, 442) == 1:
                this._DN1 = floor((getMouseY() - 43) / 45)
                if JellyOperation("UnitsOwned", 0, 0) > this._DN1
                    and not (this._DN1 == 5 and this._GenINFO[233][5] >= JellyOperation("VirusesAllowed", 0, 0)):
                    this._GenINFO[225] = this._DN1
                    if this._UIinventory17On[97] == 1:
                        removeImage(this._UIinventory17[97])
                    this._UIinventory17[97] = addImgInst("JellyUnit"
                      + this._DN1 + ".png")
                    this._UIinventory17On[97] = 1
                    attachImageToActor(
                        this._UIinventory17[97], this.actor,
                        round(
                            getMouseX() + 37
                            * JellyOperation("UnitOffset", this._DN1, 0) - 18
                        ),
                        round(
                            getMouseY() + 37
                            * JellyOperation("UnitOffset", this._DN1, 0) - 18
                        ), 1
                    )
                    this._UIinventory17[97].set_alpha(0.75)
            if IsXYmouseWithinBounds(172, 832, 63, 427) == 1
                and IsXYmouseWithinBounds(425, 579, 168, 322) == 0:
                this._DN1 = round(
                    floor((getMouseX() - 170) / 37) + 18
                    * floor((getMouseY() - 61) / 37)
                )
                if save.Research[14][floor(this._DN1)] == -1:
                    this._DN2 = this._DN1
                    for index in range(180):
                        this._DRI = index
                        if save.Research[14][floor(this._DRI)] >= 0:
                            this._DL1 = str(CustomLists.Research[49 = JellyCellShapes][floor(save.Research[14][floor(this._DRI)])]).split(",")
                            for index2 in range(len(this._DL1)):
                                if round(this._DRI + this._DL1[index2]) == this._DN2:
                                    this._DN1 = this._DRI
                if save.Research[14][floor(this._DN1)] != -1:
                    this._GenINFO[226] = this._DN1
                    if this._UIinventory17On[97] == 1:
                        removeImage(this._UIinventory17[97])
                    this._UIinventory17[97] = addImgInst("JellyUnit"
                      + save.Research[14][floor(this._DN1)]
                      + ".png")
                    this._UIinventory17On[97] = 1
                    attachImageToActor(
                        this._UIinventory17[97], this.actor,
                        round(
                            getMouseX() + 37
                            * JellyOperation(
                                "UnitOffset",
                                save.Research[14][floor(this._DN1)], 0
                            ) - 18
                        ),
                        round(
                            getMouseY() + 37
                            * JellyOperation(
                                "UnitOffset",
                                save.Research[14][floor(this._DN1)], 0
                            ) - 18
                        ), 1
                    )
                    this._UIinventory17[98][floor(this._DN1)].set_alpha(0.3)
                    this._UIinventory17[97].set_alpha(1)
    if save.MenuType2 == 106 and IsXYmouseWithinBounds(897, 960, 48, 440) == 1:
        this._GenINFO[198] = 1
    if save.MenuType2 == 102:
        if this._GenINFO[142] == 1 and IsXYmouseWithinBounds(708, 747, 22, 411) == 1:
            this._GenINFO[143] = 1
        if this._GenINFO[142] == 0 and IsXYmouseWithinBounds(28, 728, 32, 403) == 1:
            this._DN2 = round(
                floor((getMouseX() - 26) / 47) + 15
                * floor((getMouseY() - 30) / 47)
            )
            if this._UIinventory17On[68][0] == 1:
                removeImage(this._UIinventory17[68][0])
                this._UIinventory17On[68][0] = 0
            this._DN3 = 0
            if this._GenINFO[150] == 0:
                if Sushi_entry >= 0:
                    this._UIinventory17[68][0] = addImgInst("Sushi"
                      + Sushi_entry + ".png")
                    this._UIinventory17[66][floor(this._DN2)].set_alpha(0.25)
                    this._DN3 = 1
            elif save.Sushi[1][floor(this._DN2)] >= 0 and Sushi_entry == -1:
                this._UIinventory17[68][0] = addImgInst("SushiSlot"
                  + save.Sushi[1][floor(this._DN2)]
                  + ".png")
                this._UIinventory17[65][floor(this._DN2)].set_alpha(0.25)
                this._DN3 = 1
            if this._DN3 == 1:
                this._GenINFO[157] = []
                GrowImgInstREAL(this._UIinventory17[68][0], 0, 0, 0, "OriginCentered")
                attachImageToActor(
                    this._UIinventory17[68][0], this.actor,
                    floor(getMouseX() - 21),
                    floor(getMouseY() - 26), 1
                )
                GrowImgInstREAL(this._UIinventory17[68][0], 125, 125, 0.2, "none")
                this._UIinventory17On[68][0] = 1
                this._GenINFO[151] = this._DN2
    if save.MenuType2 == 99 and IsXYmouseWithinBounds(795, 833, 44, 466) == 1:
        this._GenINFO[123] = 1
    if save.MenuType2 == 98:
        if this._GenINFO[54] == 0 and IsXYmouseWithinBounds(377, 408, 170, 405) == 1:
            this._GenINFO[68] = 1
        if this._GenINFO[54] == 0 and IsXYmouseWithinBounds(914, 949, 170, 457) == 1:
            this._GenINFO[58] = 1
        if this._GenINFO[54] == 1 and IsXYmouseWithinBounds(0, 29, 61, 466) == 1:
            this._GenINFO[78] = 1
    if save.MenuType2 == 97
        and this._GenINFO[19] == 1
        and this._GenINFO[28] == 0
        and IsXYmouseWithinBounds(709, 746, 110, 459) == 1:
        this._GenINFO[21] = 1
    if save.MenuType2 == 96:
        if this._GenINFO[0] == 1:
            for index3 in range(floor(ResearchStuff("ShapesOwned", 0, 0))):
                this._DRI = index3
                this._DT1 = getMouseX() + (
                    ","
                    + getMouseY()
                )
                this._DT2 = ""
                for index4 in range(len(str(CustomLists.Research[0][floor(this._DRI)]).split(";"))):
                    this._DT2 += ResearchStuff("Grid_ShapeVertices"
                      + this._DRI, index4, 0)
                      + ("," + ResearchStuff("Grid_ShapeVertices"
                      + this._DRI, index4, 1))
                    if index4 < round(len(str(CustomLists.Research[0][floor(this._DRI)]).split(";")) - 1):
                        this._DT2 += ";"
                if IsPointInPolygon(this._DT1, this._DT2) == 1:
                    this._GenINFO[6] = this._DRI
                    this._GenINFO[3] = round(this._DRI)
                    this._GenINFO[7] = getMouseX()
                    this._GenINFO[8] = getMouseY()
        if getMouseX() > 620:
            for index5 in range(floor(ResearchStuff("MagnifiersOwned", 0, 0))):
                if DistanceEqn(save.Research[5][round(4 * index5)] + 18, 18 + save.Research[5][round(1 + 4 * index5)], getMouseX(), getMouseY()) < 100 * this._UIinventory17[7][index5].get_scaleX() / 100 * 17:
                    this._GenINFO[3] = round(100 + index5)
                    this._GenINFO[7] = getMouseX()
                    this._GenINFO[8] = getMouseY()
                    GrowImgInstREAL(this._UIinventory17[7][index5], 135, 135, 0.12, "none")
                    save.Research[5][round(4 * index5 + 2)] = -1
                    break
```

**Uses:** `DistanceEqn`, `GrowImgInstREAL`, `IsPointInPolygon`, `IsXYmouseWithinBounds`, `JellyOperation`, `PlaySound`, `ResearchStuff`, `addImgInst`, `get_scaleX`, `set_alpha`, `split`  
**Reads:** `BlockMovement`, `CustomLists`, `DummyNumber`, `DummyPixelType`, `MenuType2`, `OptionsListAccount`, `Research`, `Sushi`  

### init

**Tables:** `Occurrences[*][2]`, `Occurrences[*][3]`, `Occurrences[*][4]`, `Research[38][*]`

```python
this.actor.anchorToScreen()
save.PixelHelperActor[27] = this.actor
showCursor()
runLater(100, this.actor) given e:
    if save.Lv0[20] >= 1:
        for index in range(floor(ResearchStuff("OccurrencesToBeFound", 0, 0))):
            if CustomLists.Occurrences[index][2] == save.CurrentMap
                and save.Research[2][index] == 0:
                save.DummyText3 = "Obs"
                save.DummyNumber2 = index
                createRecycledActor(
                    getActorType(672),
                    CustomLists.Occurrences[index][3] - 25,
                    CustomLists.Occurrences[index][4] - 35, 0
                )
runLater(20, this.actor) given t:
    if RoyalG("KingdomEnabled", 0, 0) == 1
        and RoyalG("HasOutpost", save.CurrentMap, 0) == 1:
        for i in range(9):
            if str(save.RoyalMaps[floor(save.CurrentMap)][11]).charAt(i) >= 2:
                save.DummyText3 = "KngUnit"
                save.DummyNumber5 = ["0", "2", "3", "4"][round(str(save.RoyalMaps[floor(save.CurrentMap)][11]).charAt(i)
                  - 2)]
                n = Engine.engine
                save.DummyNumber4 = randomInt(
                    1,
                    round(
                        getValueForScene(
                            save.SceneEvents_n, "_NumberOfNodes"
                        ) - 1
                    )
                )
                createRecycledActor(
                    getActorType(672),
                    randomInt(
                        floor(
                            save.NodeX[floor(save.DummyNumber4)] + 10
                        ),
                        floor(
                            save.NodeLength[floor(save.DummyNumber4)] - 10
                        )
                    ),
                    round(
                        save.NodeY[floor(save.DummyNumber4)] - 58
                    ), 0
                )
        r = len(save.RoyalG[round(7 + 2 * floor(save.CurrentMap / 50))])
        for i in range(r):
            if save.RoyalG[round(7 + 2 * floor(save.CurrentMap / 50))][i] == save.CurrentMap:
                save.DummyText3 = "KngUnit"
                save.DummyNumber5 = "00001567".split("")[round(save.RoyalG[round(6
                  + 2 * floor(save.CurrentMap / 50))][i])]
                n = Engine.engine
                save.DummyNumber4 = randomInt(
                    1,
                    round(
                        getValueForScene(
                            save.SceneEvents_n, "_NumberOfNodes"
                        ) - 1
                    )
                )
                createRecycledActor(
                    getActorType(672),
                    randomInt(
                        floor(
                            save.NodeX[floor(save.DummyNumber4)] + 10
                        ),
                        floor(
                            save.NodeLength[floor(save.DummyNumber4)] - 10
                        )
                    ),
                    round(
                        save.NodeY[floor(save.DummyNumber4)] - 58
                    ), 0
                )
        for i in range(4):
            this._DRI = i
            r = 0
            while r < floor(RoyalG("PassiveUnitsz", save.CurrentMap, this._DRI)):
                r += 1
                save.DummyText3 = "KngUnit"
                save.DummyNumber5 = ["0", "2", "3", "4"][round(this._DRI)]
                n = Engine.engine
                save.DummyNumber4 = randomInt(
                    1,
                    round(
                        getValueForScene(
                            save.SceneEvents_n, "_NumberOfNodes"
                        ) - 1
                    )
                )
                createRecycledActor(
                    getActorType(672),
                    randomInt(
                        floor(
                            save.NodeX[floor(save.DummyNumber4)] + 10
                        ),
                        floor(
                            save.NodeLength[floor(save.DummyNumber4)] - 10
                        )
                    ),
                    round(
                        save.NodeY[floor(save.DummyNumber4)] - 58
                    ), 0
                )
this._SceneryIMG = []
runLater(20, this.actor) given i:
    i = 0
    s = getActorsOfType(getActorType(67))
    while i < len(s):
        r = s[i]
        i += 1
        if not (null == r or r.dead or r.recycled):
            this._GenINFO[178] = r
    if "Tutorial" in getCurrentSceneName()
        or str(save.CurrentMap) in "1 2 14 16 19 24 26 27 322 324".split(" "):
        if "Tutorial" in getCurrentSceneName():
            if "TutorialA" == getCurrentSceneName():
                for index2 in range(72):
                    this._SceneryIMG.push([])
                    if index2 < 7:
                        this._SceneryIMG[index2].push(addImgInst("Grass_P"
                          + floor(randomInt(5, 5))
                          + ".png"))
                    elif index2 < 27:
                        this._SceneryIMG[index2].push(addImgInst("Grass_P"
                          + floor(randomInt(3, 4))
                          + ".png"))
                    else:
                        this._SceneryIMG[index2].push(addImgInst("Grass_P"
                          + floor(randomInt(0, 2))
                          + ".png"))
                    this._SceneryIMG[index2].push(0)
                    this._SceneryIMG[index2].push(floor(randomFloatBetween(0.67, 1.98)))
                    this._SceneryIMG[index2].push(floor(randomInt(floor(save.NodeX[floor(this._SceneryIMG[index2][2])] + 10), floor(save.NodeLength[floor(this._SceneryIMG[index2][2])] - 10))))
                    attachImageToActor(
                        this._SceneryIMG[index2][0], this._GenINFO[178], floor(this._SceneryIMG[index2][3]),
                        round(
                            -1
                            * (randomInt(-6, -2) + this._SceneryIMG[index2][0].get_height()
                              / Engine.SCALE)
                            + (save.NodeY[floor(this._SceneryIMG[index2][2])] - 343)
                        ), 1
                    )
                    GrowImgInstREAL(this._SceneryIMG[index2][0], 1, 1, 1, "OriginBotCenter")
                    AdjustImgInst("width", this._SceneryIMG[index2][0], 100
                      * pow(-1, randomInt(1, 2)))
            elif "TutorialB" == getCurrentSceneName():
                for index3 in range(110):
                    this._SceneryIMG.push([])
                    if index3 < 15:
                        this._SceneryIMG[index3].push(addImgInst("Grass_P"
                          + floor(randomInt(5, 5))
                          + ".png"))
                    elif index3 < 49:
                        this._SceneryIMG[index3].push(addImgInst("Grass_P"
                          + floor(randomInt(3, 4))
                          + ".png"))
                    else:
                        this._SceneryIMG[index3].push(addImgInst("Grass_P"
                          + floor(randomInt(0, 2))
                          + ".png"))
                    this._SceneryIMG[index3].push(0)
                    if randomFloat() < 0.026:
                        this._SceneryIMG[index3].push(1)
                    elif randomFloat() < 0.04:
                        this._SceneryIMG[index3].push(2)
                    elif randomFloat() < 0.5:
                        this._SceneryIMG[index3].push(0)
                    else:
                        this._SceneryIMG[index3].push(3)
                    this._SceneryIMG[index3].push(floor(randomInt(floor(save.NodeX[floor(this._SceneryIMG[index3][2])] + 10), floor(save.NodeLength[floor(this._SceneryIMG[index3][2])] - 10))))
                    attachImageToActor(
                        this._SceneryIMG[index3][0], this._GenINFO[178], floor(this._SceneryIMG[index3][3]),
                        round(
                            -1
                            * (randomInt(0, 2) + this._SceneryIMG[index3][0].get_height()
                              / Engine.SCALE)
                            + (save.NodeY[floor(this._SceneryIMG[index3][2])] - 155)
                        ), 1
                    )
                    GrowImgInstREAL(this._SceneryIMG[index3][0], 1, 1, 1, "OriginBotCenter")
                    AdjustImgInst("width", this._SceneryIMG[index3][0], 100
                      * pow(-1, randomInt(1, 2)))
        else:
            this._DN6 = 0
            if save.CurrentMap == 322:
                this._DN6 = 120
            if save.CurrentMap == 324:
                this._DN6 = -160
            for index4 in range(round(20 * getValueForScene(save.SceneEvents_n, "_NumberOfNodes") + this._DN6)):
                this._SceneryIMG.push([])
                FirebaseStorage.makeRandom(round(10000
                  * (5 + save.CurrentMap + 0.0081 * index4 * (5 + save.CurrentMap))))
                if save.CurrentMap == 322:
                    if index4 < 5 * getValueForScene(save.SceneEvents_n, "_NumberOfNodes"):
                        this._SceneryIMG[index4].push(addImgInst("Grass"
                          + floor(18 + floor(1.8 * FirebaseStorage.getRandom()))
                          + ".png"))
                    elif index4 < 9 * getValueForScene(save.SceneEvents_n, "_NumberOfNodes"):
                        this._SceneryIMG[index4].push(addImgInst("Grass"
                          + floor(floor(20 + floor(2.8 * FirebaseStorage.getRandom())))
                          + ".png"))
                    else:
                        this._SceneryIMG[index4].push(addImgInst("Grass"
                          + floor(23 + floor(2.8 * FirebaseStorage.getRandom()))
                          + ".png"))
                elif save.CurrentMap == 324:
                    this._SceneryIMG[index4].push(addImgInst("Grass"
                      + floor(28 + floor(2.25 * FirebaseStorage.getRandom()))
                      + ".png"))
                elif save.CurrentMap >= 26:
                    if index4 < 5 * getValueForScene(save.SceneEvents_n, "_NumberOfNodes"):
                        this._SceneryIMG[index4].push(addImgInst("Grass"
                          + floor(12 + floor(1.6 * FirebaseStorage.getRandom()))
                          + ".png"))
                    else:
                        this._SceneryIMG[index4].push(addImgInst("Grass"
                          + floor(14 + floor(2.8 * FirebaseStorage.getRandom()))
                          + ".png"))
                elif save.CurrentMap >= 16:
                    if index4 < 4 * getValueForScene(save.SceneEvents_n, "_NumberOfNodes"):
                        this._SceneryIMG[index4].push(addImgInst("Grass9.png"))
                    else:
                        this._SceneryIMG[index4].push(addImgInst("Grass"
                          + floor(10 + floor(1.9 * FirebaseStorage.getRandom()))
                          + ".png"))
                elif index4 < 3 * getValueForScene(save.SceneEvents_n, "_NumberOfNodes"):
                    this._SceneryIMG[index4].push(addImgInst("Grass6.png"))
                elif index4 < 5 * getValueForScene(save.SceneEvents_n, "_NumberOfNodes"):
                    this._SceneryIMG[index4].push(addImgInst("Grass7.png"))
                else:
                    this._SceneryIMG[index4].push(addImgInst("Grass"
                      + floor(5.4 * FirebaseStorage.getRandom())
                      + ".png"))
                this._SceneryIMG[index4].push(0)
                this._DL1 = []
                this._DN1 = 0
                for index5 in range(floor(getValueForScene(save.SceneEvents_n, "_NumberOfNodes"))): # walks save.NodeLength[0..floor(getValueForScene(save.SceneEvents_n, "_NumberOfNodes")) - 1], save.NodeX[0..floor(getValueForScene(save.SceneEvents_n, "_NumberOfNodes")) - 1]
                    this._DL1.push(
                        this._DN1
                        + (
                            save.NodeLength[index5]
                            - save.NodeX[index5]
                        )
                    )
                    h = this._DN1
                    this._DN1 = h + (
                        save.NodeLength[index5]
                        - save.NodeX[index5]
                    )
                FirebaseStorage.makeRandom(round(20000
                  * (5 + save.CurrentMap + 0.0081 * index4 * (5 + save.CurrentMap))))
                this._DN2 = round(FirebaseStorage.getRandom() * (this._DN1 - 5))
                for h in range(len(this._DL1)):
                    if this._DN2 < this._DL1[h]:
                        this._DN3 = h
                        break
                this._SceneryIMG[index4].push(this._DN3)
                FirebaseStorage.makeRandom(round(30001
                  * (5 + save.CurrentMap + 0.0081 * index4 * (5 + save.CurrentMap))))
                this._SceneryIMG[index4].push(floor(FirebaseStorage.getRandom()
                  * (save.NodeLength[floor(this._SceneryIMG[index4][2])]
                  - 10 - (save.NodeX[floor(this._SceneryIMG[index4][2])] + 10))
                  + (save.NodeX[floor(this._SceneryIMG[index4][2])]
                  + 10)))
                attachImageToActor(
                    this._SceneryIMG[index4][0], this._GenINFO[178], floor(this._SceneryIMG[index4][3]),
                    round(
                        -1
                        * (randomInt(1, 5) + this._SceneryIMG[index4][0].get_height()
                          / Engine.SCALE)
                        + save.NodeY[floor(this._SceneryIMG[index4][2])]
                    ), 1
                )
                if save.CurrentMap == 2
                    and this._SceneryIMG[index4][2] == 0
                    or save.CurrentMap == 24
                    and (this._SceneryIMG[index4][2] == 0 or this._SceneryIMG[index4][2] == 1)
                    or save.CurrentMap == 2
                    and this._SceneryIMG[index4][2] == 5
                    and this._SceneryIMG[index4][3] > 690
                    or save.CurrentMap == 16
                    and (this._SceneryIMG[index4][2] == 2 or this._SceneryIMG[index4][2] == 5)
                    or save.CurrentMap == 14
                    and (this._SceneryIMG[index4][2] == 2 or this._SceneryIMG[index4][2] == 7):
                    this._SceneryIMG[index4][0].set_alpha(0)
                if save.CurrentMap == 1
                    and "On" == str(eventStatus())
                    and this._SceneryIMG[index4][2] == 3
                    and this._SceneryIMG[index4][3] < 440:
                    this._SceneryIMG[index4][0].set_alpha(0)
                GrowImgInstREAL(this._SceneryIMG[index4][0], 1, 1, 1, "OriginBotCenter")
                FirebaseStorage.makeRandom(index4)
                AdjustImgInst("width", this._SceneryIMG[index4][0], 100
                  * pow(-1, floor(2 * FirebaseStorage.getRandom())))
        runPeriodically(100, this.actor) given i:
            for index6 in range(len(this._SceneryIMG)):
                if this._SceneryIMG[index6][1] == 0
                    and Player("node")[0] == this._SceneryIMG[index6][2]
                    and DistanceEqn(this._SceneryIMG[index6][3], 0, Player("actor")[0].getXCenter(), 0) < 23
                    and Player("actor")[0].getXVelocity() != 0:
                    this._SceneryIMG[index6][1] = 8
                    spinImageTo(
                        this._SceneryIMG[index6][0], randomInt(20, 32)
                        * pow(-1, round(1 + Player("actor")[0].ActorEvents_20._PlayerDirection)), 0.2, Easing.backOut
                    )
                if this._SceneryIMG[index6][1] > 0 and this._SceneryIMG[index6][1] < 99:
                    this._SceneryIMG[index6][1] = max(0, round(this._SceneryIMG[index6][1]
                      - 1))
                    if round(this._SceneryIMG[index6][1]) == 5:
                        spinImageTo(this._SceneryIMG[index6][0], 0, 0.55, Easing.backOut)
if "Tutorial" not in getCurrentSceneName():
    runLater(500, this.actor) given i:
        i = 0
        while i < 6:
            n = [i++]
            if not (save.KillsLeft2Advance[round(50 * n[0])][0] < 1
                or save.CurrentMap % 50 == 0):
                runPeriodically(2000, this.actor) with i = n given n:
                    if "Crystal" + round(1 + i[0]) in save.InventoryOrder
                        and this._GenINFO[174] == 0:
                        this._GenINFO[174] = round(1 + i[0])
                        this._GenINFO[175] = addImgInst("Bird" + i[0] + ".png")
                        this._GenINFO[176] = addImgInst("BirdWord" + i[0] + ".png")
                        GrowImgInstREAL(this._GenINFO[175], 0, 0, 0, "OriginLeftCenterBotCenter")
                        this._GenINFO[175].set_rotation(-40)
                        this._GenINFO[176].set_alpha(0)
                        attachImageToActor(
                            this._GenINFO[176],
                            save.OriginPixelActor[5], 32, 236, 1
                        )
                        moveImageTo(this._GenINFO[176], 106, 236, 1.2, Easing.quadOut)
                        fadeImageTo(this._GenINFO[176], 1, 0.6, Easing.quadIn)
                        attachImageToActor(
                            this._GenINFO[175],
                            save.OriginPixelActor[5], -40, 250, 1
                        )
                        spinImageTo(this._GenINFO[175], 0, 0.7, Easing.backOut)
                        runPeriodically(10, this.actor) given t:
                            if this._GenINFO[174] >= 1
                                and not isTransitioning()
                                and IsXYmouseWithinBounds(140, 280, 350, 450) == 1
                                and isMouseDown():
                                if this._GenINFO[174] == 1:
                                    t = GameModel.get().scenes[3].getID()
                                    i = 0
                                    n = 0
                                    a = 0
                                    if null == a:
                                        a = 0
                                    if null == n:
                                        n = 0
                                    if null == i:
                                        i = 0
                                    s = createFadeOut(1, i << 16 | n << 8 | a)
                                    a = 0
                                    n = 0
                                    i = 0
                                    if null == n:
                                        n = 0
                                    if null == i:
                                        i = 0
                                    switchScene(
                                        t, s,
                                        createFadeIn(1, i << 16 | n << 8 | a)
                                    )
                                elif this._GenINFO[174] == 2:
                                    t = GameModel.get().scenes[29].getID()
                                    a = 0
                                    n = 0
                                    i = 0
                                    if null == n:
                                        n = 0
                                    if null == i:
                                        i = 0
                                    s = createFadeOut(1, i << 16 | n << 8 | a)
                                    a = 0
                                    n = 0
                                    i = 0
                                    if null == n:
                                        n = 0
                                    if null == i:
                                        i = 0
                                    switchScene(
                                        t, s,
                                        createFadeIn(1, i << 16 | n << 8 | a)
                                    )
                                elif this._GenINFO[174] == 3:
                                    t = GameModel.get().scenes[53].getID()
                                    a = 0
                                    n = 0
                                    i = 0
                                    if null == n:
                                        n = 0
                                    if null == i:
                                        i = 0
                                    s = createFadeOut(1, i << 16 | n << 8 | a)
                                    a = 0
                                    n = 0
                                    i = 0
                                    if null == n:
                                        n = 0
                                    if null == i:
                                        i = 0
                                    switchScene(
                                        t, s,
                                        createFadeIn(1, i << 16 | n << 8 | a)
                                    )
                                elif this._GenINFO[174] == 4:
                                    t = GameModel.get().scenes[78].getID()
                                    a = 0
                                    n = 0
                                    i = 0
                                    if null == n:
                                        n = 0
                                    if null == i:
                                        i = 0
                                    s = createFadeOut(1, i << 16 | n << 8 | a)
                                    a = 0
                                    n = 0
                                    i = 0
                                    if null == n:
                                        n = 0
                                    if null == i:
                                        i = 0
                                    switchScene(
                                        t, s,
                                        createFadeIn(1, i << 16 | n << 8 | a)
                                    )
                                elif this._GenINFO[174] == 5:
                                    t = GameModel.get().scenes[95].getID()
                                    a = 0
                                    n = 0
                                    i = 0
                                    if null == n:
                                        n = 0
                                    if null == i:
                                        i = 0
                                    s = createFadeOut(1, i << 16 | n << 8 | a)
                                    a = 0
                                    n = 0
                                    i = 0
                                    if null == n:
                                        n = 0
                                    if null == i:
                                        i = 0
                                    switchScene(
                                        t, s,
                                        createFadeIn(1, i << 16 | n << 8 | a)
                                    )
                                elif this._GenINFO[174] == 6:
                                    t = GameModel.get().scenes[115].getID()
                                    a = 0
                                    n = 0
                                    i = 0
                                    if null == n:
                                        n = 0
                                    if null == i:
                                        i = 0
                                    s = createFadeOut(1, i << 16 | n << 8 | a)
                                    a = 0
                                    n = 0
                                    i = 0
                                    if null == n:
                                        n = 0
                                    if null == i:
                                        i = 0
                                    switchScene(
                                        t, s,
                                        createFadeIn(1, i << 16 | n << 8 | a)
                                    )
if save.Lv0[20] > 0:
    if save.CurrentMap == 300:
        runPeriodically(100, this.actor):
            save.Research[7][3] += 0.1
            this._TRIGGEREDtext = "g"
            this._customEvent_ResearchStuffs()
        runPeriodically(3000, this.actor):
            save.MenuType2
    else:
        runPeriodically(1000, this.actor):
            save.Research[7][3] += 1
            this._TRIGGEREDtext = "g"
            this._customEvent_ResearchStuffs()
runLater(1000, this.actor) given t:
    runPeriodically(200, this.actor):
        this._GenINFO[130] = 0
this._LoadServerVar = 0
runLater(50, this.actor) given t:
    if save.CurrentMap == 0
        and FirebaseStorage.getServerVarLoad("0TwitchLive") == 1
        and save.FamilyValuesMap.WorldSelected >= 80
        and save.FamilyValuesMap.WorldSelected < 100:
        FirebaseStorage.startServerVarLoad()
        this._LoadServerVar = 1
        runPeriodically(100, this.actor):
            if this._LoadServerVar == 1
                and FirebaseStorage.getServerVarLoad("0TwitchLiveDrops") == round(save.FamilyValuesMap.WorldSelected - 79):
                if save.OptionsListAccount[444] <= 0:
                    this._UIinventory17[60] = addImgInst("TwitchTap3.png")
                    attachImageToActor(this._UIinventory17[60], this.actor, 2, 2, 1)
                    this._UIinventory17On[60] = 1
                    this._LoadServerVar = 2
                else:
                    this._UIinventory17[60] = addImgInst("TwitchTap4.png")
                    attachImageToActor(this._UIinventory17[60], this.actor, 2, 2, 1)
                    this._UIinventory17On[60] = 1
                    this._LoadServerVar = 3
                if save.PixelHelperActor[2].ActorEvents_167._UIinventoryOn3[11] == 1:
                    removeImage(save.PixelHelperActor[2].ActorEvents_167._UIinventory3[11])
                    save.NONdummies[11] = 1
                    save.PixelHelperActor[2].ActorEvents_167._UIinventoryOn3[11] = 0
runLater(60, this.actor) given i:
    if save.CurrentMap == 300:
        this._UIinventory17[73].push(addImgInst("ResearchQuickB.png"))
        this._UIinventory17[73].push(addImgInst("ResearchQuick0.png"))
        this._UIinventory17[73].push(addImgInst("ResearchQuick1.png"))
        this._UIinventory17[73].push(addImgInst("ResearchQuick2.png"))
        this._UIinventory17[73].push(addImgInst("ResearchQuick3.png"))
        for n in range(5):
            GrowImgInstREAL(this._UIinventory17[73][round(n)], 0, 0, 0, "OriginCentered")
            if n == 0:
                attachImageToActor(
                    this._UIinventory17[73][n],
                    save.OriginPixelActor[4], 1213, 546, 1
                )
            else:
                attachImageToActor(
                    this._UIinventory17[73][n],
                    save.OriginPixelActor[4], 1158, 527, 1
                )
            if n >= 1:
                AdjustImgInst("width", this._UIinventory17[73][n], 0)
                AdjustImgInst("height", this._UIinventory17[73][n], 0)
        runPeriodically(30, this.actor) given i:
            if 100 * this._UIinventory17[73][0].get_scaleX() == 100
                and MovementBlocker() == 1
                and IsXYmouseWithinBounds(1083 - getScreenX(), 1083 - getScreenX() + 330, 484 - getScreenY(), 484 - getScreenY() + 150) == 1:
                GrowImgInstREAL(this._UIinventory17[73][0], 0, 0, 0.3, "Normal Out")
                for index7 in range(4):
                    this._UIinventory17[73][round(index7 + 1)].set_alpha(1)
                    if not ((index7 != 0 or ResearchStuff("Grid_Bonus", 129, 0) >= 1)
                        and (index7 != 1 or ResearchStuff("Grid_Bonus", 189, 1) >= 1)
                        and (index7 != 2 or ResearchStuff("Grid_Bonus", 187, 1) >= 1)
                        and (index7 != 3 or ResearchStuff("Grid_Bonus", 189, 1) >= 1)):
                        this._UIinventory17[73][round(index7 + 1)].set_alpha(0)
                    GrowImgInstREAL(this._UIinventory17[73][round(index7
                      + 1)], 100, 100, 0.3, "Normal Out")
                    moveImageTo(
                        this._UIinventory17[73][round(index7
                          + 1)], str(CustomLists.Research[38][index7]).split(",")[0]
                          + 1163, 492
                        + str(CustomLists.Research[38][index7]).split(",")[1], 0.3, Easing.backOut
                    )
            elif not (100 * this._UIinventory17[73][0].get_scaleX() != 0
                or MovementBlocker() == 1
                and IsXYmouseWithinBounds(1083 - getScreenX(), 1083 - getScreenX() + 330, 484 - getScreenY(), 484 - getScreenY() + 150) == 1):
                GrowImgInstREAL(this._UIinventory17[73][0], 100, 100, 0.3, "Normal Out")
                GrowImgInstREAL(this._UIinventory17[73][1], 0, 0, 0.3, "Normal Out")
                moveImageTo(this._UIinventory17[73][1], 1178, 534, 0.3, Easing.backOut)
                GrowImgInstREAL(this._UIinventory17[73][2], 0, 0, 0.3, "Normal Out")
                moveImageTo(this._UIinventory17[73][2], 1178, 534, 0.3, Easing.backOut)
                GrowImgInstREAL(this._UIinventory17[73][3], 0, 0, 0.3, "Normal Out")
                moveImageTo(this._UIinventory17[73][3], 1178, 534, 0.3, Easing.backOut)
                GrowImgInstREAL(this._UIinventory17[73][4], 0, 0, 0.3, "Normal Out")
                moveImageTo(this._UIinventory17[73][4], 1178, 534, 0.3, Easing.backOut)
            if isMouseDown() and MovementBlocker() == 1 and save.MenuType2 == 0:
                for index8 in range(4):
                    if this._UIinventory17[73][round(index8 + 1)].get_alpha() == 1:
                        this._DN1 = str(CustomLists.Research[38][index8]).split(",")[0]
                        this._DN2 = str(CustomLists.Research[38][index8]).split(",")[1]
                        if IsXYmouseWithinBounds(1163 - getScreenX() + this._DN1, 1163 - getScreenX() + 100 + this._DN1, 492 - getScreenY() + this._DN2, 492 - getScreenY() + 60 + this._DN2) == 1:
                            if index8 == 0:
                                save.MenuType2 = 97
                            elif index8 == 1:
                                save.MenuType2 = 102
                            elif index8 == 2:
                                save.MenuType2 = 108
                            break
this._GenINFO = []
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(50)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(116)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(24)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(save.NONdummies[0])
this._GenINFO.push(1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(860)
this._GenINFO.push(150)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push("lol")
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(null)
this._GenINFO.push(1)
this._GenINFO.push("lol")
this._GenINFO.push(len(FirebaseStorage.getTournamentDivReqs()))
this._GenINFO.push(0)
this._DN1 = FirebaseStorage.getTournamentRankPoints()
this._DN2 = 0
for r in range(round(this._GenINFO[75] - 1)):
    if this._DN1 >= FirebaseStorage.getTournamentDivReqs()[round(r + 1)]
        and FirebaseStorage.getTournamentDivReqs()[round(r + 1)] > -1:
        this._DN2 = round(r + 1)
this._GenINFO[76] = this._DN2
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(455)
this._GenINFO.push(30)
this._GenINFO.push(306)
this._GenINFO.push(14)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(null)
this._GenINFO.push(15)
this._GenINFO.push([])
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(36)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(40)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(1)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-100)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(175)
this._GenINFO.push(0)
this._GenINFO.push(null)
this._GenINFO.push("T3c")
this._GenINFO.push(0)
this._GenINFO.push("Molten_Mayhem|The_Burning_Tribunal|Hellfire_and_Fury|FILLER|FILLER|FILLER|FILLER|FILLER")
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push("10,9,8")
this._GenINFO.push("BEGINNER_RAID|VETERAN_RAID|NIGHTMARE_RAID")
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(3)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push("0,0")
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(49)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(34)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(999)
this._GenINFO.push(0)
this._GenINFO.push(99)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO[236].push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
runPeriodically(1000, this.actor):
    if save.MenuType2 == 108 and this._GenINFO[221] == 1 and save.Research[17][12] >= 1:
        this._GenINFO[236].splice(0, 0, 0)
        if len(this._GenINFO[236]) >= 6:
            this._GenINFO[236].splice(4, 1)
        this._GenINFO[240] += 1
this._UIinventory17 = []
this._UIinventory17On = []
for r in range(100):
    if str(r) in "0 6 8 11 12 14 15 16 19 21 22 23 24 26 30 31 33 34 35 36 37 38 39 40 41 42 46 47 48 49 50 51 55 58 60 64 69 74 79 80 81 82 83 87 88 90 91 93 95 97".split(" "):
        this._UIinventory17.push(addImgInst("Blank.png"))
        this._UIinventory17On.push(0)
    else:
        this._DL1 = []
        this._DL2 = []
        this._UIinventory17.push(this._DL1)
        this._UIinventory17On.push(this._DL2)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Research)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_pressed)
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
    v(this, this._event_Minehead)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_3)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_4)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Tournament)
)
runPeriodically(
    100,
    v(this, this._event_5), this.actor
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_6)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_7)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_8)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_9)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_GlimboTrading)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_10)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_11)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Sushi)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_12)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_SushiandRG)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_RGroyalguardian)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_13)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Jelly)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_14)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_15)
)
```

**Uses:** `AdjustImgInst`, `DistanceEqn`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `MovementBlocker`, `Player`, `ResearchStuff`, `RoyalG`, `_customEvent_ResearchStuffs`, `addImgInst`, `addListener`, `anchorToScreen`, `charAt`, `eventStatus`, `getID`, `getXCenter`, `getXVelocity`, `get_alpha`, `get_height`, `get_scaleX`, `push`, `set_alpha`, `set_rotation`, `splice`, `split`, `v`  
**Reads:** `CurrentMap`, `CustomLists`, `DummyNumber2`, `DummyNumber4`, `DummyNumber5`, `DummyText3`, `FamilyValuesMap`, `InventoryOrder`, `KillsLeft2Advance`, `Lv0`, `MenuType2`, `NONdummies`, `NodeLength`, `NodeX`, `NodeY`, `OptionsListAccount`, `OriginPixelActor`, `PixelHelperActor`, `Research`, `RoyalG`, `RoyalMaps`, `SceneEvents_n`  
