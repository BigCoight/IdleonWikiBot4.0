# SceneEvents_139

2 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_event_Bigfish](#_event_bigfish)
- [_event_Bigfish2](#_event_bigfish2)

---

### _event_Bigfish

**Inputs:** `graphics`, `t`, `i`

**Tables:** `Spelunky[18]`, `Spelunky[18][*]`

```python
if this.wrapper.enabled:
    setYForImage(this._FishImg[0], round(1200 - 227 * this._BigFish))
    setYForImage(this._FishImg[1], round(1240 - 296 * this._BigFish))
    for i in range(15):
        this._FishImg[3 + i].set_alpha(max(0, 100 * Trigg("cos", 0.71 * i, 1.15)) / 100)
        setYForImage(
            this._FishImg[3 + i],
            round(892 - 20 * Trigg("sin", 0.71 * i, 1.15)
              + ["0", "75", "130", "164", "190"][floor(i / 3)])
        )
    if this._BigFish > 0:
        setDrawingLayerToActorLayer(save.OriginPixelActor[6])
        graphics.translateToActor(save.OriginPixelActor[6])
        graphics.setFont(getFont(319))
        this._DT = if this._FishImg[2] == -1 then "NO_ADVICE_SELECTED" else str(str(CustomLists.Spelunky[18 = BigFishCost][floor(this._FishImg[2])]).split(",")[0])
        graphics.drawString(
            this._DT,
            round(742 - graphics.font.getTextWidth(this._DT)
              / Engine.SCALE / 2), round(1371
              - 285 * this._BigFish)
        )
        graphics.setFont(getFont(109))
        if this._FishImg[2] == -1:
            this._DT1 = "Select_some_advice_above,_and_spend_money_for_a_higher_bonus!"
        elif Spelunk("isBigFishUpgUnlocked", this._FishImg[2], 0) == 0:
            save.DummyNumber4 = 0
            t = save.PlayerDATABASE
            t = keys(t)
            i = len(t)
            n = 0
            while n < i:
                s = t[n++]
                save.DummyNumber4 += save.PlayerDATABASE[str(s)].Lv0[0]
            this._DT1 = "Account_LV_" + CommaNotation(Spelunk("BigFishUpgLVREQ", this._FishImg[2], 0))
              + "_Required_@temp(Your_Account_LV_is_" + CommaNotation(save.DummyNumber4) + ")"
        else:
            this._DT1 = str(str(CustomLists.Spelunky[18 = BigFishCost][floor(this._FishImg[2])]).split(",")[1])
            this._DT1 = StringTools.replace(this._DT1, "{", str(ceil(100
              * Spelunk("BigFishBonuses", this._FishImg[2], 0))
              / 100))
            this._DT1 = StringTools.replace(this._DT1, "}", str(ceil(100
              * (1 + Spelunk("BigFishBonuses", this._FishImg[2], 0) / 100))
              / 100))
        this._DL1 = []
        this._DL1.push(270)
        this._DL1.push(0)
        this._DL1.push("")
        this._Fonto = getFont(109)
        this._DL1.push(this._Fonto)
        this._DL3 = linesofText(this._DT1, this._DL1)
        for i in range(len(this._DL3)):
            graphics.drawString(
                str(this._DL3[i]),
                round(742 - graphics.font.getTextWidth(str(this._DL3[i]))
                  / Engine.SCALE / 2), round(round(1403 - 285 * this._BigFish)
                  + 15 * i - 7.5 * len(this._DL3))
            )
        if this._FishImg[2] >= 0:
            graphics.setFont(getFont(724))
            graphics.drawString("R", round(599
              + 57 * (this._FishImg[2] - 5 * floor(this._FishImg[2] / 5))), round(1258
              + 54 * floor(this._FishImg[2] / 5)
              - 285 * this._BigFish))
            if Spelunk("isBigFishUpgUnlocked", this._FishImg[2], 0) == 1:
                graphics.drawString("P", 803, round(1417 - 285 * this._BigFish))
                if save.Money < Spelunk("BigFishCost", this._FishImg[2], 0):
                    graphics.drawString("Q", 803, round(1417 - 285 * this._BigFish))
                save.DummyList = organizeCoinTXT(Spelunk("BigFishCost", this._FishImg[2], 0))
                for index in range(len(save.DummyList[0])):
                    graphics.setFont(getFont(33))
                    graphics.drawString(
                        str(save.DummyList[0][index]),
                        round(697 + (30 - 4 * floor(len(save.DummyList[0]) / 5))
                          * (len(save.DummyList[0]) / 2 - (index + 1))), round(1416
                          - 285 * this._BigFish)
                    )
                    if save.Money < Spelunk("BigFishCost", this._FishImg[2], 0):
                        graphics.setFont(getFont(74))
                    graphics.drawString(
                        str(save.DummyList[1][index]),
                        round(707 + (30 - 4 * floor(len(save.DummyList[0]) / 5))
                          * (len(save.DummyList[0]) / 2 - (index + 1))), round(1416
                          - 285 * this._BigFish + 17)
                    )
        graphics.setFont(getFont(80))
        for i in range(len(CustomLists.Spelunky[18 = BigFishCost])):
            if Spelunk("isBigFishUpgUnlocked", i, 0) == 1:
                this._DT = "汚" + round(save.Spelunk[11][i])
            else:
                this._DT = round(Spelunk("BigFishUpgLVREQ", i, 0)) + "汝"
            graphics.drawString(
                this._DT,
                round(626 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2 + 57 * (i - 5 * floor(i / 5))), round(1297
                  + 54 * floor(i / 5) - 285
                  * this._BigFish)
            )
        graphics.translateToScreen()
```

**Uses:** `CommaNotation`, `Spelunk`, `Trigg`, `drawString`, `getTextWidth`, `linesofText`, `organizeCoinTXT`, `push`, `setFont`, `set_alpha`, `split`, `translateToActor`, `translateToScreen`  
**Reads:** `CustomLists`, `DummyList`, `DummyNumber4`, `Money`, `OriginPixelActor`, `PlayerDATABASE`, `Spelunk`  

### _event_Bigfish2

**Tables:** `Spelunky[18]`

```python
if this.wrapper.enabled
    and this._BigFish == 1
    and save.MenuType == 0
    and save.MenuType2 == 0:
    if IsXYmouseWithinBounds(600, 879, 266, 370) == 1:
        this._DN1 = round(
            floor((getMouseX() - 600) / 57) + 5
            * floor((getMouseY() - 266) / 53)
        )
        if this._DN1 < len(CustomLists.Spelunky[18 = BigFishCost]):
            this._FishImg[2] = this._DN1
    if IsXYmouseWithinBounds(780, 880, 420, 465) == 1
        and this._FishImg[2] >= 0
        and Spelunk("isBigFishUpgUnlocked", this._FishImg[2], 0) == 1
        and save.Money >= Spelunk("BigFishCost", this._FishImg[2], 0):
        save.Money -= Spelunk("BigFishCost", this._FishImg[2], 0)
        save.Spelunk[11][floor(this._FishImg[2])] = round(save.Spelunk[11][floor(this._FishImg[2])]
          + 1)
        this._DN1 = Spelunk("BigFishBonuses", -1, 0)
```

**Uses:** `IsXYmouseWithinBounds`, `Spelunk`  
**Reads:** `CustomLists`, `MenuType`, `MenuType2`, `Money`, `Spelunk`  
