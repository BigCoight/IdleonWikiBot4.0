# ActorEvents_91

3 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_NewGuildName](#_customevent_newguildname)
- [_event_changingGuildCopy](#_event_changingguildcopy)
- [init](#init)

---

### _customEvent_NewGuildName

**Tables:** `GuildIcons`, `GuildIcons[*][2]`

```python
OtherPlayers_entry = save.OtherPlayers[this._PlayerIDattach]
if len(this._UnderDisp) > 2:
    removeImage(this._UnderDisp[2])
    for i in range(round(len(this._UnderDisp[5]) - 2)):
        removeImage(this._UnderDisp[5][i + 2])
    for i in range(round(len(this._UnderDisp[4]))):
        removeImage(this._UnderDisp[4][i])
    e = 0
    while e < (len(this._UnderDisp) - 2):
        e += 1
        this._UnderDisp.splice(2, 1)
if "" != this._DummyTexto
    and "a" != this._DummyTexto
    and save.OptionsListAccount[36] == 0:
    if OtherPlayers_entry.ActorEvents_20._Pinfo[3] > 0:
        this._UnderDisp.push(addImgInst("Gicon"
          + min(CustomLists.GuildIcons[round(len(CustomLists.GuildIcons) - 1)][2], min(123, max(0, round(OtherPlayers_entry.ActorEvents_20._Pinfo[3]))))
          + ".png"))
    else:
        this._UnderDisp.push(addImgInst("Gicon0.png"))
    this._UnderDisp.push(this._DummyTexto)
    this._DummyList2 = []
    for i in range(len(str(this._UnderDisp[3]))):
        if str(this._UnderDisp[3]).charAt(i) in save.MiscText:
            this._DummyList2.push(addImgInst(save.MiscText[str(this._UnderDisp[3]).charAt(i)]
              + "_i.png"))
        else:
            this._DummyList2.push(addImgInst(str(this._UnderDisp[3]).charAt(i)
              + "_i.png"))
    this._UnderDisp.push(this._DummyList2)
    this._DummyList2 = []
    this._DummyList2.push("_default")
    this._DummyList2.push(
        getFont(75).getTextWidth(str(this._UnderDisp[3])) / Engine.SCALE
    )
    this._DummyList2.push(addImgInst("NametagLeft" + this._DummyList2[0] + ".png"))
    e = 0
    while e < (ceil(this._DummyList2[1] / 7) + 1):
        i = e
        e += 1
        if i != ceil(this._DummyList2[1] / 7):
            this._DummyList2.push(addImgInst("NametagMiddle"
              + this._DummyList2[0] + ".png"))
        else:
            this._DummyList2.push(addImgInst("NametagRight"
              + this._DummyList2[0] + ".png"))
    this._UnderDisp.push(this._DummyList2)
    this._DummyList2 = []
    this._DummyList2.push("_default")
    this._DummyList2.push(this._UnderDisp[3])
    this._DummyList2.push(
        getFont(75).getTextWidth(str(this._UnderDisp[3])) / Engine.SCALE
    )
    this._DummyList2.push(49)
    if "EquipmentNametag7" == OtherPlayers_entry.ActorEvents_20._PlayerEquipmentOrder[0][14]:
        this._DummyList2.push(56)
    else:
        this._DummyList2.push(54)
    attachImageToActor(this._UnderDisp[5][2], this.actor, round(this._DummyList2[3]
      - 7 * (ceil(this._DummyList2[2] / 7) + 2)
      / 2), floor(this._DummyList2[4]
      - 5 + 15), 1)
    bringImageBack(this._UnderDisp[5][2])
    for i in range((ceil(this._DummyList2[2] / 7) + 1)):
        this._DummyList2[2]
        attachImageToActor(this._UnderDisp[5][3
          + i], this.actor, round(this._DummyList2[3]
          - 7 * ceil(this._DummyList2[2] / 7)
          / 2 + 7 * i), floor(this._DummyList2[4]
          - 5 + 15), 1)
        bringImageBack(this._UnderDisp[5][3 + i])
    for i in range(len(this._UnderDisp[4])):
        attachImageToActor(
            this._UnderDisp[4][i], this.actor,
            round(this._DummyList2[3] - this._DummyList2[2]
              / 2 + getFont(75).getTextWidth(str(this._UnderDisp[3]).substring(0, i))
              / Engine.SCALE), floor(15 + (this._DummyList2[4] + 2)), 1
        )
        bringImageBack(this._UnderDisp[4][i])
    attachImageToActor(this._UnderDisp[2], this.actor, round(this._DummyList2[3]
      - 7 * (ceil(this._DummyList2[2] / 7) + 2)
      / 2 - 14), floor(20 + (this._DummyList2[4] + -6)), 1)
    setYForImage(this._UnderDisp[0], round(this._DummyList2[4] - 53 + 85))
    this._UnderDisp.push(save.OptionsListAccount[36])
    this._UnderDisp.push(1)
else:
    this._UnderDisp.push(addImgInst("Blank.png"))
    this._UnderDisp.push(0)
    this._DummyList2 = []
    this._DummyList2.push(addImgInst("Blank.png"))
    this._UnderDisp.push(this._DummyList2)
    this._DummyList2 = []
    this._DummyList2.push("_default")
    this._DummyList2.push(
        getFont(75).getTextWidth(str(this._UnderDisp[3])) / Engine.SCALE
    )
    this._DummyList2.push(addImgInst("Blank.png"))
    this._UnderDisp.push(this._DummyList2)
    this._DummyList2 = []
    this._DummyList2.push("_default")
    this._DummyList2.push(this._UnderDisp[3])
    this._DummyList2.push(
        getFont(75).getTextWidth(str(this._UnderDisp[3])) / Engine.SCALE
    )
    this._DummyList2.push(49)
    if "EquipmentNametag7" == OtherPlayers_entry.ActorEvents_20._PlayerEquipmentOrder[0][14]:
        this._DummyList2.push(55)
    else:
        this._DummyList2.push(53)
    attachImageToActor(this._UnderDisp[5][2], this.actor, 0, floor(this._DummyList2[4]
      - 5 + 15), 1)
    attachImageToActor(this._UnderDisp[4][0], this.actor, 0, floor(15
      + (this._DummyList2[4] + 2)), 1)
    attachImageToActor(this._UnderDisp[2], this.actor, 0, floor(20
      + (this._DummyList2[4] + -6)), 1)
    setYForImage(this._UnderDisp[0], 70)
    this._UnderDisp.push(save.OptionsListAccount[36])
    this._UnderDisp.push(0)
```

**Uses:** `addImgInst`, `charAt`, `getTextWidth`, `push`, `splice`, `substring`  
**Reads:** `CustomLists`, `MiscText`, `OptionsListAccount`, `OtherPlayers`  

### _event_changingGuildCopy

**Inputs:** `e`

**Tables:** `RANDOlist[24]`

```python
OtherPlayers_entry = save.OtherPlayers[this._PlayerIDattach]
if this.wrapper.enabled:
    e = save.OtherPlayers
    if this._PlayerIDattach in save.OtherPlayers and null != this._PlayerAttach:
        if this._PlayerIDattach == save.UserInfo[0]
            and "PlayerSelect" != getCurrentSceneName():
            this._DummyTexto = str(save.OptionsListAccount[37])
            this._DummyTexto2 = str(save.NONdummies[33])
        else:
            if null == OtherPlayers_entry.ActorEvents_20._Pinfo[2]:
                this._DummyTexto = "Gummy_Bearz"
            elif len(str(OtherPlayers_entry.ActorEvents_20._Pinfo[2])) > 13
                or "," in str(OtherPlayers_entry.ActorEvents_20._Pinfo[2])
                or "." in str(OtherPlayers_entry.ActorEvents_20._Pinfo[2]):
                this._DummyTexto = "Gummi_Bear"
            elif "www" in str(OtherPlayers_entry.ActorEvents_20._Pinfo[2])
                or "vvv" in str(OtherPlayers_entry.ActorEvents_20._Pinfo[2])
                or "wv" in str(OtherPlayers_entry.ActorEvents_20._Pinfo[2])
                or "vw" in str(OtherPlayers_entry.ActorEvents_20._Pinfo[2])
                or len(str(OtherPlayers_entry.ActorEvents_20._Pinfo[2])) > 1
                and str(OtherPlayers_entry.ActorEvents_20._Pinfo[2]) in FirebaseStorage.getServerVarLoadString("A_divArc"):
                this._DummyTexto = "Gummy_Bear"
            else:
                this._DummyTexto = str(OtherPlayers_entry.ActorEvents_20._Pinfo[2])
            if str(OtherPlayers_entry.ActorEvents_20._Pinfo[1][5]) in CustomLists.RANDOlist[24]
                and null != OtherPlayers_entry.ActorEvents_20._Pinfo[1][5]:
                this._DummyTexto2 = str(OtherPlayers_entry.ActorEvents_20._Pinfo[1][5])
            else:
                this._DummyTexto2 = "0"
        if this._DummyTexto2 != str(this._NewDisp[0])
            or this._NewDisp[0] != str(save.NONdummies[33])
            and "PlayerSelect" != getCurrentSceneName()
            and this._PlayerIDattach == save.UserInfo[0]:
            if this._PlayerIDattach == save.UserInfo[0]:
                save.displayData.SAWLFstats[5] = save.NONdummies[33]
                FirebaseStorage.setPlayerStatic(save.displayData)
            removeImage(this._NewDisp[1])
            this._NewDisp[0] = this._DummyTexto2
            this._NewDisp[1] = addImgInst("Dung_Rank"
              + min(75, max(1, round(this._DummyTexto2)))
              + ".png")
            attachImageToActor(
                this._NewDisp[1], this.actor,
                floor(
                    55
                    + getFont(75).getTextWidth(str(this._PlayerIDattach))
                      / Engine.SCALE / 2
                ), 50, 1
            )
            if Dungon() == -1:
                this._NewDisp[1].set_alpha(0)
        if this._DummyTexto != this._UnderDisp[3]
            or this._UnderDisp[6] != save.OptionsListAccount[36]
            and "PlayerSelect" != getCurrentSceneName():
            if this._DummyTexto != this._UnderDisp[3]
                and this._PlayerIDattach == save.UserInfo[0]:
                e = save.displayData
                e.GN = save.OptionsListAccount[37]
                e = save.displayData
                e.Gi = save.OptionsListAccount[38]
                save.displayData
                FirebaseStorage.setPlayerStatic(save.displayData)
            this._UnderDisp[6] = save.OptionsListAccount[36]
            this._customEvent_NewGuildName()
            this._UnderDisp[3] = this._DummyTexto
```

**Uses:** `Dungon`, `_customEvent_NewGuildName`, `addImgInst`, `getTextWidth`, `set_alpha`  
**Reads:** `CustomLists`, `NONdummies`, `OptionsListAccount`, `OtherPlayers`, `UserInfo`, `displayData`  

### init

**Tables:** `RANDOlist[24]`

```python
OtherPlayers_entry = save.OtherPlayers[this._PlayerIDattach]
ItemDefinitionsGET_entry = save.ItemDefinitionsGET[this._DummyTexto]
this.actor.makeAlwaysSimulate()
this.actor.moveToLayer(Script.engine.getLayerByName("Middlee"))
this._PlayerIDattach = save.DummyText
this._ChatIndex2 = 0
this._ChatIndex = 0
this._ChatBubbleTextTEMP = ""
this._ChatBubbleText = ""
this._NameImgInst = []
if this._PlayerIDattach != save.UserInfo[0]:
    this.actor.moveToBottom()
this._NameImgInst = []
this._DummyList2 = []
this._DummyList2.push("_default")
if _PlayerIDattach_value and "PlayerSelect" != getCurrentSceneName():
    this._DummyTexto = str(save.EquipmentOrder[0][14])
else:
    this._DummyTexto = str(OtherPlayers_entry.ActorEvents_20._PlayerEquipmentOrder[0][14])
e = save.ItemDefinitionsGET
if this._DummyTexto in save.ItemDefinitionsGET
    and "aNametag" == ItemDefinitionsGET_entry.typeGen:
    this._DummyList2[0] = "temp" + ItemDefinitionsGET_entry.ID
this._NameTg = this._DummyTexto
this._DummyList2.push(
    getFont(75).getTextWidth(str(this._PlayerIDattach)) / Engine.SCALE
)
this._DummyList2.push(addImgInst("NametagLeft" + this._DummyList2[0] + ".png"))
for s in range((ceil(this._DummyList2[1] / 7) + 1)):
    if s != ceil(this._DummyList2[1] / 7):
        this._DummyList2.push(addImgInst("NametagMiddle"
          + this._DummyList2[0] + ".png"))
    else:
        this._DummyList2.push(addImgInst("NametagRight" + this._DummyList2[0] + ".png"))
this._NameImgInst.push(this._DummyList2)
this._DummyList2 = []
for s in range(len(this._PlayerIDattach)):
    e = save.MiscText
    if this._PlayerIDattach.charAt(s) in save.MiscText:
        this._DummyList2.push(addImgInst(save.MiscText[this._PlayerIDattach.charAt(s)]
          + "_i.png"))
    else:
        this._DummyList2.push(addImgInst(this._PlayerIDattach.charAt(s) + "_i.png"))
this._NameImgInst.push(this._DummyList2)
this._DummyList2 = []
this._DummyList2.push("_default")
if _PlayerIDattach_value and "PlayerSelect" != getCurrentSceneName():
    this._DummyTexto = str(save.EquipmentOrder[0][14])
else:
    this._DummyTexto = str(OtherPlayers_entry.ActorEvents_20._PlayerEquipmentOrder[0][14])
e = save.ItemDefinitionsGET
if this._DummyTexto in save.ItemDefinitionsGET
    and "aNametag" == ItemDefinitionsGET_entry.typeGen:
    this._DummyList2[0] = "temp" + ItemDefinitionsGET_entry.ID
this._DummyList2.push(this._PlayerIDattach)
this._DummyList2.push(
    getFont(75).getTextWidth(str(this._PlayerIDattach)) / Engine.SCALE
)
this._DummyList2.push(49)
this._DummyList2.push(53)
attachImageToActor(
    this._NameImgInst[0][2], this.actor,
    round(this._DummyList2[3] - (this._NameImgInst[0][2].get_width() / Engine.SCALE - 7)
      - 7 * (ceil(this._DummyList2[2] / 7) + 2)
      / 2),
    round(this._DummyList2[4] - 5
      - (this._NameImgInst[0][2].get_height() / Engine.SCALE - 24)
      / 5), 1
)
bringImageBack(this._NameImgInst[0][2])
t = 0
_PlayerIDattach_value = this._PlayerIDattach == save.UserInfo[0]
while t < (ceil(this._DummyList2[2] / 7) + 1):
    s = t
    t += 1
    if s != ceil(this._DummyList2[2] / 7):
        attachImageToActor(this._NameImgInst[0][3
          + s], this.actor, round(this._DummyList2[3]
          - 7 * ceil(this._DummyList2[2] / 7)
          / 2 + 7 * s), floor(this._DummyList2[4]
          - 5), 1)
    else:
        attachImageToActor(
            this._NameImgInst[0][3 + s], this.actor, round(this._DummyList2[3]
              - 7 * ceil(this._DummyList2[2] / 7)
              / 2 + 7 * s),
            round(this._DummyList2[4] - 5
              - (this._NameImgInst[0][3 + s].get_height() / Engine.SCALE - 24)
              / 5), 1
        )
    bringImageBack(this._NameImgInst[0][3 + s])
for s in range(len(this._NameImgInst[1])):
    attachImageToActor(
        this._NameImgInst[1][s], this.actor,
        round(this._DummyList2[3] - this._DummyList2[2]
          / 2 + getFont(75).getTextWidth(this._PlayerIDattach.substring(0, s))
          / Engine.SCALE), floor(this._DummyList2[4]
          + 2), 1
    )
    bringImageBack(this._NameImgInst[1][s])
this._UnderDisp = []
if _PlayerIDattach_value and "PlayerSelect" != getCurrentSceneName():
    this._DummyTexto = str(save.EquipmentOrder[0][10])
else:
    this._DummyTexto = str(OtherPlayers_entry.ActorEvents_20._PlayerEquipmentOrder[0][10])
e = save.ItemDefinitionsGET
if this._DummyTexto in save.ItemDefinitionsGET
    and "aTrophy" == ItemDefinitionsGET_entry.typeGen:
    this._UnderDisp.push(addImgInst("Trophy"
      + ItemDefinitionsGET_entry.ID
      + "disp.png"))
    this._UnderDisp.push("Trophy" + ItemDefinitionsGET_entry.ID + "disp")
else:
    this._UnderDisp.push(addImgInst("Blank.png"))
    this._UnderDisp.push("Blankdisp")
attachImageToActor(
    this._UnderDisp[0], this.actor,
    round(49 - this._UnderDisp[0].get_width() / Engine.SCALE / 2), 70, 1
)
if _PlayerIDattach_value and "PlayerSelect" != getCurrentSceneName():
    this._DummyTexto = str(save.OptionsListAccount[37])
elif null == OtherPlayers_entry.ActorEvents_20._Pinfo[2]
    or len(str(OtherPlayers_entry.ActorEvents_20._Pinfo[2])) > 13:
    this._DummyTexto = "Gummy_Bears"
else:
    this._DummyTexto = str(OtherPlayers_entry.ActorEvents_20._Pinfo[2])
this._customEvent_NewGuildName()
this._NewDisp = []
if _PlayerIDattach_value and "PlayerSelect" != getCurrentSceneName():
    this._DummyTexto2 = str(save.NONdummies[33])
else:
    this._DummyTexto2 = str(OtherPlayers_entry.ActorEvents_20._Pinfo[1][5])
    if not (str(OtherPlayers_entry.ActorEvents_20._Pinfo[1][5]) in CustomLists.RANDOlist[24]
        and null != OtherPlayers_entry.ActorEvents_20._Pinfo[1][5]):
        this._DummyTexto2 = "0"
this._NewDisp.push(this._DummyTexto2)
if Dungon() == -1:
    this._NewDisp.push(addImgInst("Blank.png"))
else:
    this._NewDisp.push(addImgInst("Dung_Rank"
      + min(75, max(1, round(this._DummyTexto2)))
      + ".png"))
attachImageToActor(
    this._NewDisp[1], this.actor,
    floor(
        55
        + getFont(75).getTextWidth(str(this._PlayerIDattach)) / Engine.SCALE / 2
    ), 50, 1
)
if Dungon() == -1:
    this._NewDisp[1].set_alpha(0)
this._NewDisp.push(addImgInst("PartyNT.png"))
this._NewDisp.push(0)
if "PlayerSelect" != getCurrentSceneName()
    and "Tutorial" not in getCurrentSceneName()
    and this._PlayerIDattach != save.UserInfo[0]:
    this._customEvent_CheckPartyStatus()
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Updating)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_changingGuildCopy)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Updating2)
)
```

**Uses:** `Dungon`, `_customEvent_CheckPartyStatus`, `_customEvent_NewGuildName`, `addImgInst`, `addListener`, `charAt`, `getLayerByName`, `getTextWidth`, `get_height`, `get_width`, `makeAlwaysSimulate`, `moveToBottom`, `moveToLayer`, `push`, `set_alpha`, `substring`, `v`  
**Reads:** `CustomLists`, `DummyText`, `EquipmentOrder`, `ItemDefinitionsGET`, `MiscText`, `NONdummies`, `OptionsListAccount`, `OtherPlayers`, `UserInfo`  
