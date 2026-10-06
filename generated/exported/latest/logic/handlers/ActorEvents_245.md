# ActorEvents_245

2 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_event_](#_event_)
- [_event_Click](#_event_click)

---

### _event_

**Inputs:** `graphics`, `t`, `i`

**Tables:** `ClassNames[*]`

```python
UserInfo_entry = str(save.UserInfo[0])
if this.wrapper.enabled and null != save.UserInfo[0]:
    if this._CharClass < 6:
        if this._CharClass == 3:
            graphics.setFont(getFont(555))
        elif this._CharClass == 4:
            graphics.setFont(getFont(33))
        else:
            graphics.setFont(getFont(108))
    elif this._CharClass == 16:
        graphics.setFont(getFont(108))
    elif this._CharClass < 18:
        graphics.setFont(getFont(107))
    elif this._CharClass < 30:
        graphics.setFont(getFont(151))
    else:
        graphics.setFont(getFont(244))
    this._DummyList = str(CustomLists.ClassNames[floor(this._CharClass)]).split("temp")
    if len(this._DummyList) == 2:
        this._DummyText = str(this._DummyList[0])
        graphics.drawString(
            this._DummyText,
            round(882 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 206
        )
        this._DummyText = str(this._DummyList[1])
        graphics.drawString(
            this._DummyText,
            round(882 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 217
        )
        this._DN = 810
    else:
        this._DummyText = str(CustomLists.ClassNames[floor(this._CharClass)])
        graphics.drawString(
            this._DummyText,
            round(882 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 212
        )
        this._DN = 800
    n = save.PlayerDATABASE
    this._DummyText = "LV." + round(n[UserInfo_entry].Lv0[0])
    graphics.drawString(
        this._DummyText,
        round(this._DN - graphics.font.getTextWidth(this._DummyText)
          / Engine.SCALE / 2), 212
    )
    graphics.setFont(getFont(472))
    this._DummyText = UserInfo_entry
    graphics.drawString(
        this._DummyText,
        round(848 - graphics.font.getTextWidth(this._DummyText) / Engine.SCALE / 2), 189
    )
    graphics.setFont(getFont(33))
    for i in range(4):
        n = save.PlayerDATABASE
        if "StatList" in n[UserInfo_entry].PersonalValuesMap:
            r = save.PlayerDATABASE
            if r[UserInfo_entry].Lv0[0] > 1:
                r = true
            else:
                r = save.PlayerDATABASE
                r = r[UserInfo_entry].Exp0[0] > 1
        else:
            r = false
        if r:
            r = save.PlayerDATABASE
            if r[UserInfo_entry].PersonalValuesMap.StatList[i] < 100000:
                r = save.PlayerDATABASE
                this._DummyText = str(CommaNotation(round(r[UserInfo_entry].PersonalValuesMap.StatList[i])))
            else:
                r = save.PlayerDATABASE
                if r[UserInfo_entry].PersonalValuesMap.StatList[i] < 1000000:
                    r = save.PlayerDATABASE
                    this._DummyText = round(r[UserInfo_entry].PersonalValuesMap.StatList[i]
                      / 1000) + "K"
                else:
                    r = save.PlayerDATABASE
                    this._DummyText = str(NotateNumber(r[UserInfo_entry].PersonalValuesMap.StatList[i], "Big"))
        else:
            r = save.PlayerDATABASE
            if "StarSign" in r[UserInfo_entry].PersonalValuesMap:
                if i == 0:
                    r = save.PlayerDATABASE
                    r = r[UserInfo_entry].PersonalValuesMap.StarSign == 0
                else:
                    r = false
                if r:
                    this._DummyText = "3"
                else:
                    if i == 1:
                        r = save.PlayerDATABASE
                        r = r[UserInfo_entry].PersonalValuesMap.StarSign == 1
                    else:
                        r = false
                    if r:
                        this._DummyText = "3"
                    else:
                        if i == 2:
                            r = save.PlayerDATABASE
                            r = r[UserInfo_entry].PersonalValuesMap.StarSign == 2
                        else:
                            r = false
                        if r:
                            this._DummyText = "3"
                        else:
                            if i == 3:
                                r = save.PlayerDATABASE
                                r = r[UserInfo_entry].PersonalValuesMap.StarSign == 3
                            else:
                                r = false
                            this._DummyText = if r then "3" else "0"
            else:
                this._DummyText = "0"
        graphics.drawString(this._DummyText, 799, round(235 + 14 * i))
    n = save.MonsterDefinitionsGET
    r = save.PlayerDATABASE
    this._DummyText = str(n[str(r[UserInfo_entry].AFKtarget)].AFKtype)
    if "Paying_Respect" == this._DummyText:
        this._DummyText = "Respecting"
    graphics.drawString(
        this._DummyText,
        round(893 - graphics.font.getTextWidth(this._DummyText) / Engine.SCALE / 2), 235
    )
    graphics.setFont(getFont(75))
    this._DN = 764
    graphics.drawString("=", round(this._DN), 190)
    this._DN = 931
    graphics.drawString("=", round(this._DN), 190)
    t = 0
    while t < 5
        and 770 + 14 * ((i = t++) + 1) < round(848 - getFont(472).getTextWidth(UserInfo_entry) / Engine.SCALE / 2):
        graphics.drawString("+", 768 + 14 * i, 190)
        graphics.drawString("+", 913 - 14 * i, 190)
    n = save.MonsterDefinitionsGET
    r = save.PlayerDATABASE
    s = UserInfo_entry
    this._DummyText = str(n[str(r[s].AFKtarget)].Name)
    if Language() >= 2:
        graphics.setFont(LANGUAGEfont())
    else:
        n = save.MonsterDefinitionsGET
        r = save.PlayerDATABASE
        s = UserInfo_entry
        if "FIGHTING" == n[str(r[s].AFKtarget)].AFKtype:
            this._DummyText += "s"
    for i in range(len(this._DummyText)):
        if getFont(109).getTextWidth(this._DummyText.substring(0, i)) / Engine.SCALE > 87:
            this._DummyText = this._DummyText.substring(0, i - 2) + "..."
            break
    graphics.drawString(
        this._DummyText,
        round(893 - graphics.font.getTextWidth(this._DummyText) / Engine.SCALE / 2), 280
    )
```

**Uses:** `CommaNotation`, `LANGUAGEfont`, `Language`, `NotateNumber`, `drawString`, `getTextWidth`, `setFont`, `split`, `substring`  
**Reads:** `CustomLists`, `MonsterDefinitionsGET`, `PlayerDATABASE`, `UserInfo`  

### _event_Click

**Tables:** `BGselectOrder`, `BGselectOrder[*]`

```python
if this.wrapper.enabled and null != save.GetPlayersUsernames:
    if IsXYmouseWithinBounds(this._GenInfoz[2] + 5, this._GenInfoz[2] + 738, 2, 240) == 1:
        this._DN = floor((getMouseX() - (this._GenInfoz[2] + 5)) / 62) + 12
            * floor(getMouseY() / 61)
        if this._GenInfoz[3] == 0:
            if this._DN == 0:
                this._GenInfoz[3] = 0.5
                removeImage(this._UIinventoryz[4][0])
                this._UIinventoryz[4][0] = addImgInst("BGselectIcon0.png")
                attachImageToActor(this._UIinventoryz[4][0], this.actor, 2, 2, 1)
                i = 0
                while i < 48:
                    n = i++
                    this._RepeatIndex = 0
                    this._RepeatIndex2 = 0
                    runLater(1000 * (round(1.3 * n) / 100 + 0.02), this.actor) given i:
                        fadeImageTo(this._UIinventoryz[4][floor(this._RepeatIndex2)], 1, 0.35, Easing.linear)
                        if this._RepeatIndex == 47:
                            runLater(400, this.actor):
                                this._GenInfoz[3] = 1
                        this._RepeatIndex += 1
                        this._RepeatIndex2 = CustomLists.BGselectOrder[floor(this._RepeatIndex)]
        elif this._GenInfoz[3] == 1:
            if save.BGunlocked[floor(this._DN)] == 1:
                save.BGselected = this._DN
            for index in range(48):
                this._UIinventoryz[4][index].set_alpha(0)
            this._GenInfoz[3] = 0
            removeImage(this._UIinventoryz[4][0])
            this._UIinventoryz[4][0] = addImgInst("BGselectIcon"
              + round(save.BGselected) + ".png")
            attachImageToActor(this._UIinventoryz[4][0], this.actor, 2, 2, 1)
    elif this._GenInfoz[3] == 1:
        for index2 in range(48):
            this._UIinventoryz[4][index2].set_alpha(0)
        this._GenInfoz[3] = 0
        removeImage(this._UIinventoryz[4][0])
        this._UIinventoryz[4][0] = addImgInst("BGselectIcon"
          + round(save.BGselected) + ".png")
        attachImageToActor(this._UIinventoryz[4][0], this.actor, 2, 2, 1)
```

**Uses:** `IsXYmouseWithinBounds`, `addImgInst`, `set_alpha`  
**Reads:** `BGselected`, `BGunlocked`, `CustomLists`, `GetPlayersUsernames`  
