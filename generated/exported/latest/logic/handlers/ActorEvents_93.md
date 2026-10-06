# ActorEvents_93

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_ChatSend](#_customevent_chatsend)

---

### _customEvent_ChatSend

**Tables:** `RANDOlist[5]`, `RANDOlist[5][*]`

```python
UserInfo_entry = str(save.UserInfo[0])
this._ChannelText = str(cache.DNSM.ChatChnlSEL)
if "" != StringTools.replace(str(this._TextMap.chat), "temp", "")
    and "" != this._TextMap.chat:
    if "Map" == this._ChannelText or "Server" == this._ChannelText:
        FirebaseStorage.sendChat(str(this._UserInputto))
        e = save.OtherPlayers
        t = UserInfo_entry
        i = this._TextMap.chat
        e[t].ActorEvents_20._ChatText = str(i)
        FriendsListREALz("Map", UserInfo_entry, str(this._TextMap.chat))
        if ("/dance" == str(this._UserInputto) or "dance" == str(this._UserInputto))
            and Player("actor")[0].getXVelocity() == 0
            and Player("actor")[0].getYVelocity() == 0
            and "0" == Player("actor")[0].getAnimation():
            save.displayData.P0 = 900
            FirebaseStorage.setPlayerStatic(save.displayData)
            Player("actor")[0].setAnimation("Za")
            e = save.PlayerMoveMaps[0]
            e[Player("actor")[0].ActorEvents_20._PlayerID] = 1
            e = save.PlayerMoveMaps[2]
            t = Player("actor")[0].ActorEvents_20._PlayerID
            e[t] = Player("actor")[0].ActorEvents_20._PlayerNode
            e = save.PlayerMoveMaps[3]
            t = Player("actor")[0].ActorEvents_20._PlayerID
            e[t] = []
        if "Lava_Flame2" == save.UserInfo[0]:
            save.NONdummies[8] = 12
            if isCtrlDown():
                save.NONdummies[64] = 100
                save.NONdummies[65] = str(this._UserInputto)
            if "a" == str(this._UserInputto):
                e = save.OtherPlayers
                i = e[UserInfo_entry].ActorEvents_20._PlayerNode
                e = save.OtherPlayers
                CreateMonster(
                    "babaMummy", i,
                    e[UserInfo_entry].getXCenter() - 16
                )
            elif "b" == str(this._UserInputto):
                e = save.OtherPlayers
                i = e[UserInfo_entry].ActorEvents_20._PlayerNode
                e = save.OtherPlayers
                CreateMonster(
                    "babayaga", i,
                    e[UserInfo_entry].getXCenter() - 16
                )
            elif "c" == str(this._UserInputto):
                e = save.OtherPlayers
                i = e[UserInfo_entry].ActorEvents_20._PlayerNode
                e = save.OtherPlayers
                CreateMonster(
                    "babaHour", i,
                    e[UserInfo_entry].getXCenter() - 16
                )
            elif "d" == str(this._UserInputto):
                s = 0
                while s < 3:
                    s += 1
                    e = save.OtherPlayers
                    i = e[UserInfo_entry].ActorEvents_20._PlayerNode
                    t = save.OtherPlayers
                    CreateMonster(
                        "Crystal0", i,
                        t[UserInfo_entry].getXCenter() - 16
                    )
                    i = save.OtherPlayers
                    e = UserInfo_entry
                    e = i[e].ActorEvents_20._PlayerNode
                    i = save.OtherPlayers
                    CreateMonster(
                        "Crystal1", e,
                        i[UserInfo_entry].getXCenter() - 16
                    )
                    i = save.OtherPlayers
                    i = i[UserInfo_entry].ActorEvents_20._PlayerNode
                    e = save.OtherPlayers
                    CreateMonster(
                        "Crystal2", i,
                        e[UserInfo_entry].getXCenter() - 16
                    )
            elif "e" == str(this._UserInputto):
                e = save.OtherPlayers
                i = e[UserInfo_entry].ActorEvents_20._PlayerNode
                e = save.OtherPlayers
                CreateMonster(
                    "poopBig", i,
                    e[UserInfo_entry].getXCenter() - 16
                )
            elif "f" == str(this._UserInputto):
                s = 0
                while s < 10:
                    s += 1
                    i = str(CustomLists.RANDOlist[5 = AddChatMessage][randomInt(0, len(CustomLists.RANDOlist[5 = AddChatMessage])
                      - 2)])
                    e = save.OtherPlayers
                    e = e[UserInfo_entry].ActorEvents_20._PlayerNode
                    t = save.OtherPlayers
                    CreateMonster(
                        i, e,
                        t[UserInfo_entry].getXCenter() - 16
                    )
            elif "g" == str(this._UserInputto):
                s = 0
                while s < 25:
                    s += 1
                    i = randomInt(0, 960)
                    e = save.OtherPlayers
                    DropSomething("PremiumGem", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(e[UserInfo_entry].ActorEvents_20._PlayerNode)))
            elif "h" == str(this._UserInputto):
                s = 0
                while s < 50:
                    s += 1
                    i = randomInt(0, 960)
                    e = save.OtherPlayers
                    DropSomething("PremiumGem", 2, 0, 0, 0, 0, 0, i, randomInt(0, floor(e[UserInfo_entry].ActorEvents_20._PlayerNode)))
            elif "i" == str(this._UserInputto):
                e = save.OtherPlayers
                i = e[UserInfo_entry].ActorEvents_20._PlayerNode
                e = save.OtherPlayers
                CreateMonster(
                    "mini3a", i,
                    e[UserInfo_entry].getXCenter() - 16
                )
            elif "j" == str(this._UserInputto):
                e = save.OtherPlayers
                i = e[UserInfo_entry].ActorEvents_20._PlayerNode
                e = save.OtherPlayers
                CreateMonster(
                    "mini4a", i,
                    e[UserInfo_entry].getXCenter() - 16
                )
            elif "k" == str(this._UserInputto):
                if randomFloat() < 0.17:
                    e = save.OtherPlayers
                    i = e[UserInfo_entry].ActorEvents_20._PlayerNode
                    e = save.OtherPlayers
                    CreateMonster(
                        "babaHour", i,
                        e[UserInfo_entry].getXCenter() - 16
                    )
                elif randomFloat() < 0.1:
                    e = save.OtherPlayers
                    i = e[UserInfo_entry].ActorEvents_20._PlayerNode
                    e = save.OtherPlayers
                    CreateMonster(
                        "babaMummy", i,
                        e[UserInfo_entry].getXCenter() - 16
                    )
                elif randomFloat() < 0.11:
                    e = save.OtherPlayers
                    i = e[UserInfo_entry].ActorEvents_20._PlayerNode
                    e = save.OtherPlayers
                    CreateMonster(
                        "mini4a", i,
                        e[UserInfo_entry].getXCenter() - 16
                    )
                elif randomFloat() < 0.23:
                    e = save.OtherPlayers
                    i = e[UserInfo_entry].ActorEvents_20._PlayerNode
                    e = save.OtherPlayers
                    CreateMonster(
                        "poopBig", i,
                        e[UserInfo_entry].getXCenter() - 16
                    )
                elif randomFloat() < 0.2:
                    e = save.OtherPlayers
                    i = e[UserInfo_entry].ActorEvents_20._PlayerNode
                    e = save.OtherPlayers
                    CreateMonster(
                        "mini3a", i,
                        e[UserInfo_entry].getXCenter() - 16
                    )
                elif randomFloat() < 0.35:
                    e = save.OtherPlayers
                    i = e[UserInfo_entry].ActorEvents_20._PlayerNode
                    e = save.OtherPlayers
                    CreateMonster(
                        "babayaga", i,
                        e[UserInfo_entry].getXCenter() - 16
                    )
                else:
                    e = save.OtherPlayers
                    i = e[UserInfo_entry].ActorEvents_20._PlayerNode
                    e = save.OtherPlayers
                    CreateMonster(
                        "mushG", i,
                        e[UserInfo_entry].getXCenter() - 16
                    )
            elif "l" == str(this._UserInputto):
                if save.TimeAway.GlobalTime % 200 == 1:
                    i = randomInt(0, 960)
                    e = save.OtherPlayers
                    DropSomething("Timecandy6", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(e[UserInfo_entry].ActorEvents_20._PlayerNode)))
                elif save.TimeAway.GlobalTime % 200 < 10:
                    i = randomInt(0, 960)
                    e = save.OtherPlayers
                    DropSomething("Timecandy5", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(e[UserInfo_entry].ActorEvents_20._PlayerNode)))
                elif save.TimeAway.GlobalTime % 200 < 30:
                    i = randomInt(0, 960)
                    e = save.OtherPlayers
                    DropSomething("Timecandy4", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(e[UserInfo_entry].ActorEvents_20._PlayerNode)))
                elif save.TimeAway.GlobalTime % 200 < 75:
                    i = randomInt(0, 960)
                    e = save.OtherPlayers
                    DropSomething("Timecandy3", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(e[UserInfo_entry].ActorEvents_20._PlayerNode)))
                else:
                    i = randomInt(0, 960)
                    e = save.OtherPlayers
                    DropSomething("Timecandy2", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(e[UserInfo_entry].ActorEvents_20._PlayerNode)))
            elif "m" == str(this._UserInputto):
                if "JungleGAME" != getCurrentSceneName():
                    i = GameModel.get().scenes[48].getID()
                    r = 0
                    t = 0
                    s = 0
                    if null == t:
                        t = 0
                    if null == s:
                        s = 0
                    e = createFadeOut(1, s << 16 | t << 8 | r)
                    r = 0
                    t = 0
                    s = 0
                    if null == t:
                        t = 0
                    if null == s:
                        s = 0
                    switchScene(
                        i, e,
                        createFadeIn(1, s << 16 | t << 8 | r)
                    )
            elif "n" == str(this._UserInputto):
                i = randomInt(0, 960)
                e = save.OtherPlayers
                DropSomething("Quest71", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(e[UserInfo_entry].ActorEvents_20._PlayerNode)))
                i = randomInt(0, 960)
                e = save.OtherPlayers
                DropSomething("Quest71", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(e[UserInfo_entry].ActorEvents_20._PlayerNode)))
                i = randomInt(0, 960)
                e = save.OtherPlayers
                DropSomething("Quest71", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(e[UserInfo_entry].ActorEvents_20._PlayerNode)))
                i = randomInt(0, 960)
                e = save.OtherPlayers
                DropSomething("Quest71", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(e[UserInfo_entry].ActorEvents_20._PlayerNode)))
            elif "SteamC" == str(this._UserInputto):
                if FirebaseStorage.isElectron() == 1:
                    i = randomInt(0, 960)
                    e = save.OtherPlayers
                    DropSomething("Timecandy7", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(e[UserInfo_entry].ActorEvents_20._PlayerNode)))
            elif "SteamP" == str(this._UserInputto)
                and FirebaseStorage.isElectron() == 1:
                i = randomInt(0, 960)
                e = save.OtherPlayers
                DropSomething("EquipmentPendant18", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(e[UserInfo_entry].ActorEvents_20._PlayerNode)))
    elif "Guild" == this._ChannelText:
        FirebaseStorage.sendGuildMessage(str(this._UserInputto))
    else:
        if save.Tasks[5][0] == 19:
            TaskProgress(0, 8, "total", 1)
        this._DummyTexto = str(cache.DNSM.ChatChnlSEL)
    this._UserInputto = ""
```

**Uses:** `CreateMonster`, `DropSomething`, `FriendsListREALz`, `Player`, `TaskProgress`, `getAnimation`, `getID`, `getXCenter`, `getXVelocity`, `getYVelocity`, `setAnimation`  
**Reads:** `CustomLists`, `DNSM`, `NONdummies`, `OtherPlayers`, `PlayerMoveMaps`, `Tasks`, `TimeAway`, `UserInfo`, `displayData`  
