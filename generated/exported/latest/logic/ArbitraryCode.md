# ArbitraryCode

24 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AddChatMessage](#addchatmessage)
- [AddNewPlayer](#addnewplayer)
- [AtkCooldownDEC](#atkcooldowndec)
- [CardChanceDaily](#cardchancedaily)
- [CardChanceMulti](#cardchancemulti)
- [ChangeExistingPlayer](#changeexistingplayer)
- [CrystalEmbiggener](#crystalembiggener)
- [CrystalSpawn](#crystalspawn)
- [CrystalSpawnCAP](#crystalspawncap)
- [FoodNOTconsume](#foodnotconsume)
- [GiantMob](#giantmob)
- [HitChancePCT](#hitchancepct)
- [InitializeNewAwayTime](#initializenewawaytime)
- [KillPerKill](#killperkill)
- [LevelReqPortals](#levelreqportals)
- [MakeNewPlayerMap](#makenewplayermap)
- [MonsterCash](#monstercash)
- [PctMPperSec](#pctmppersec)
- [PlayerMoveMapsYOU](#playermovemapsyou)
- [QuestEXP](#questexp)
- [RemoveExistingPlayer](#removeexistingplayer)
- [ShowOffscreenPortals](#showoffscreenportals)
- [StatueOnyxOwned](#statueonyxowned)
- [StatueZenithOwned](#statuezenithowned)

---

### AddChatMessage

```
if "Lava_Flame2" == save.DummyList[1]
    and FirebaseStorage.getServerVarLoad("LavaHacks") == 1:
    save.NONdummies[8] = 12
    save.UserInfo
    if save.OptionsListAccount[102] < 10:
        if "a" == save.DummyList[2]:
            s = save.OtherPlayers
            t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
            s = save.OtherPlayers
            CreateMonster(
                "babaMummy", t,
                s[str(save.UserInfo[0])].getXCenter() - 16
            )
            save.OptionsListAccount[102] += 1
        elif "b" == save.DummyList[2]:
            s = save.OtherPlayers
            t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
            s = save.OtherPlayers
            CreateMonster(
                "babayaga", t,
                s[str(save.UserInfo[0])].getXCenter() - 16
            )
        elif "c" == save.DummyList[2]:
            s = save.OtherPlayers
            t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
            s = save.OtherPlayers
            CreateMonster(
                "babaHour", t,
                s[str(save.UserInfo[0])].getXCenter() - 16
            )
            save.OptionsListAccount[102] += 1
        elif "d" == save.DummyList[2]:
            e = 0
            while e < 3:
                e += 1
                s = save.OtherPlayers
                t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                r = save.OtherPlayers
                CreateMonster(
                    "Crystal0", t,
                    r[str(save.UserInfo[0])].getXCenter() - 16
                )
                s = save.OtherPlayers[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                t = save.OtherPlayers
                CreateMonster(
                    "Crystal1", s,
                    t[str(save.UserInfo[0])].getXCenter() - 16
                )
                t = save.OtherPlayers
                temp = t[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                t = save.OtherPlayers
                CreateMonster(
                    "Crystal2", temp,
                    t[str(save.UserInfo[0])].getXCenter() - 16
                )
            save.OptionsListAccount[102] += 1
        elif "e" == save.DummyList[2]:
            s = save.OtherPlayers
            t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
            s = save.OtherPlayers
            CreateMonster(
                "poopBig", t,
                s[str(save.UserInfo[0])].getXCenter() - 16
            )
        elif "f" == save.DummyList[2]:
            e = 0
            while e < 10:
                e += 1
                t = str(CustomLists.RANDOlist[5 = AddChatMessage][randomInt(0, len(CustomLists.RANDOlist[5 = AddChatMessage])
                  - 2)])
                s = save.OtherPlayers
                s = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                r = save.OtherPlayers
                CreateMonster(
                    t, s,
                    r[str(save.UserInfo[0])].getXCenter() - 16
                )
        elif "g" == save.DummyList[2]:
            e = 0
            while e < 25:
                e += 1
                t = randomInt(0, 960)
                s = save.OtherPlayers
                DropSomething(
                    "PremiumGem", 1, 0, 0, 0, 0, 0, t,
                    randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
                )
            save.OptionsListAccount[102] += 1
        elif "h" == save.DummyList[2]:
            e = 0
            while e < 50:
                e += 1
                t = randomInt(0, 960)
                s = save.OtherPlayers
                DropSomething(
                    "PremiumGem", 2, 0, 0, 0, 0, 0, t,
                    randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
                )
            save.OptionsListAccount[102] += 1
        elif "i" == save.DummyList[2]:
            s = save.OtherPlayers
            t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
            s = save.OtherPlayers
            CreateMonster(
                "mini3a", t,
                s[str(save.UserInfo[0])].getXCenter() - 16
            )
            save.OptionsListAccount[102] += 1
        elif "j" == save.DummyList[2]:
            s = save.OtherPlayers
            t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
            s = save.OtherPlayers
            CreateMonster(
                "mini4a", t,
                s[str(save.UserInfo[0])].getXCenter() - 16
            )
            save.OptionsListAccount[102] += 1
        elif "k" == save.DummyList[2]:
            save.OptionsListAccount[102] += 1
            if randomFloat() < 0.17:
                s = save.OtherPlayers
                t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                s = save.OtherPlayers
                CreateMonster(
                    "babaHour", t,
                    s[str(save.UserInfo[0])].getXCenter() - 16
                )
            elif randomFloat() < 0.1:
                s = save.OtherPlayers
                t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                s = save.OtherPlayers
                CreateMonster(
                    "babaMummy", t,
                    s[str(save.UserInfo[0])].getXCenter() - 16
                )
            elif randomFloat() < 0.11:
                s = save.OtherPlayers
                t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                s = save.OtherPlayers
                CreateMonster(
                    "mini4a", t,
                    s[str(save.UserInfo[0])].getXCenter() - 16
                )
            elif randomFloat() < 0.23:
                s = save.OtherPlayers
                t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                s = save.OtherPlayers
                CreateMonster(
                    "poopBig", t,
                    s[str(save.UserInfo[0])].getXCenter() - 16
                )
            elif randomFloat() < 0.2:
                s = save.OtherPlayers
                t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                s = save.OtherPlayers
                CreateMonster(
                    "mini3a", t,
                    s[str(save.UserInfo[0])].getXCenter() - 16
                )
            elif randomFloat() < 0.35:
                s = save.OtherPlayers
                t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                s = save.OtherPlayers
                CreateMonster(
                    "babayaga", t,
                    s[str(save.UserInfo[0])].getXCenter() - 16
                )
            else:
                s = save.OtherPlayers
                t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                s = save.OtherPlayers
                CreateMonster(
                    "mushG", t,
                    s[str(save.UserInfo[0])].getXCenter() - 16
                )
        elif "l" == save.DummyList[2]:
            save.OptionsListAccount[102] += 1
            if save.TimeAway.GlobalTime % 200 == 1:
                t = randomInt(0, 960)
                s = save.OtherPlayers
                DropSomething(
                    "Timecandy6", 1, 0, 0, 0, 0, 0, t,
                    randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
                )
            elif save.TimeAway.GlobalTime % 200 < 10:
                t = randomInt(0, 960)
                s = save.OtherPlayers
                DropSomething(
                    "Timecandy5", 1, 0, 0, 0, 0, 0, t,
                    randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
                )
            elif save.TimeAway.GlobalTime % 200 < 30:
                t = randomInt(0, 960)
                s = save.OtherPlayers
                DropSomething(
                    "Timecandy4", 1, 0, 0, 0, 0, 0, t,
                    randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
                )
            elif save.TimeAway.GlobalTime % 200 < 75:
                t = randomInt(0, 960)
                s = save.OtherPlayers
                DropSomething(
                    "Timecandy3", 1, 0, 0, 0, 0, 0, t,
                    randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
                )
            else:
                t = randomInt(0, 960)
                s = save.OtherPlayers
                DropSomething(
                    "Timecandy2", 1, 0, 0, 0, 0, 0, t,
                    randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
                )
        elif "n" == save.DummyList[2]:
            save.OptionsListAccount[102] += 1
            save.Holes[11][64] = 0
            t = randomInt(0, 960)
            s = save.OtherPlayers
            DropSomething(
                "Quest71", 1, 0, 0, 0, 0, 0, t,
                randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
            )
            t = randomInt(0, 960)
            s = save.OtherPlayers
            DropSomething(
                "Quest71", 1, 0, 0, 0, 0, 0, t,
                randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
            )
            t = randomInt(0, 960)
            s = save.OtherPlayers
            DropSomething(
                "Quest71", 1, 0, 0, 0, 0, 0, t,
                randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
            )
            t = randomInt(0, 960)
            s = save.OtherPlayers
            DropSomething(
                "Quest71", 1, 0, 0, 0, 0, 0, t,
                randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
            )
        elif "p" == save.DummyList[2]:
            if save.OptionsListAccount[102] < 10:
                save.OptionsListAccount[29] = 0
            save.OptionsListAccount[102] += 11
            Engine.engine.gameAttributes.DummyText3 = "KillDialogueEarly"
            Engine.engine.gameAttributes.DummyNumber = 15
            s = Engine.engine
            s.gameAttributes.DummyText2 = str(DialogueETC("Lava_Flame2", "I_just_reset_your_Event_progress!_Go_collect_50_gifts_again,_and_get_+1_Event_Plays_for_doing_so!", 480, 50))
        elif "q" == save.DummyList[2]:
            if save.OptionsListAccount[102] < 10:
                save.Research[7][2] = ResearchStuff("RollsPerDay", 0, 0)
            save.OptionsListAccount[102] += 6
            Engine.engine.gameAttributes.DummyText3 = "KillDialogueEarly"
            Engine.engine.gameAttributes.DummyNumber = 15
            s = Engine.engine
            s.gameAttributes.DummyText2 = str(DialogueETC("Lava_Flame2", "I_just_reset_your_daily_Research_Observation_Attempts!_Good_luck!", 480, 50))
    elif len(str(save.DummyList[2])) == 1:
        Engine.engine.gameAttributes.DummyText3 = "KillDialogueEarly"
        Engine.engine.gameAttributes.DummyNumber = 5
        s = Engine.engine
        s.gameAttributes.DummyText2 = str(DialogueETC("Lava_Flame2", "You've_already_gotten_enough_rewards_today!", 480, 50))
    if "fillerTexto" != save.DummyList[2]:
        if "m" == save.DummyList[2]:
            if "JungleGAME" != getCurrentSceneName():
                t = GameModel.get().scenes[48].getID()
                if null == r = temp = e = 0:
                    r = 0
                if null == temp:
                    temp = 0
                if null == e:
                    e = 0
                s = createFadeOut(1, e << 16 | temp << 8 | r)
                if null == r = temp = e = 0:
                    r = 0
                if null == temp:
                    temp = 0
                if null == e:
                    e = 0
                switchScene(
                    t, s,
                    createFadeIn(1, e << 16 | temp << 8 | r)
                )
        elif "SteamC" == save.DummyList[2]:
            save.OptionsListAccount[102] += 1
            if FirebaseStorage.isElectron() == 1:
                t = randomInt(0, 960)
                s = save.OtherPlayers
                DropSomething(
                    "Timecandy7", 1, 0, 0, 0, 0, 0, t,
                    randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
                )
        elif "SteamP" == save.DummyList[2]:
            save.OptionsListAccount[102] += 1
            if FirebaseStorage.isElectron() == 1:
                t = randomInt(0, 960)
                s = save.OtherPlayers
                DropSomething(
                    "EquipmentPendant18", 1, 0, 0, 0, 0, 0, t,
                    randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
                )
        elif "Die_Noob" == save.DummyList[2]:
            Engine.engine.gameAttributes.PlayerHP = 0
        elif save.DummyList[2] == "Ban_" + save.UserInfo[0]:
            FirebaseStorage.cleanMarkedFiles(true)
            save.OptionsListAccount[26] = 4
            t = GameModel.get().scenes[15].getID()
            if null == r = temp = e = 0:
                r = 0
            if null == temp:
                temp = 0
            if null == e:
                e = 0
            s = createFadeOut(1, e << 16 | temp << 8 | r)
            if null == r = temp = e = 0:
                r = 0
            if null == temp:
                temp = 0
            if null == e:
                e = 0
            switchScene(
                t, s,
                createFadeIn(1, e << 16 | temp << 8 | r)
            )
        elif save.DummyList[2] == "Kick_" + save.UserInfo[0]:
            t = GameModel.get().scenes[15].getID()
            if null == r = temp = e = 0:
                r = 0
            if null == temp:
                temp = 0
            if null == e:
                e = 0
            s = createFadeOut(1, e << 16 | temp << 8 | r)
            if null == r = temp = e = 0:
                r = 0
            if null == temp:
                temp = 0
            if null == e:
                e = 0
            switchScene(
                t, s,
                createFadeIn(1, e << 16 | temp << 8 | r)
            )
s = save.OtherPlayers
if str(save.DummyList[1]) in save.OtherPlayers:
    s = save.OtherPlayers
    if s[str(save.DummyList[1])].ActorEvents_20._ChatTextLAST != save.DummyList[2]:
        s = save.OtherPlayers
        t = s[str(save.DummyList[1])]
        t.ActorEvents_20._ChatText = str(save.DummyList[2])
        s = save.OtherPlayers
        t = s[str(save.DummyList[1])]
        t.ActorEvents_20._ChatTextLAST = str(save.DummyList[2])
        FriendsListREALz(
            "Map",
            str(save.DummyList[1]),
            str(save.DummyList[2])
        )
return 1
```

**Uses:** `CreateMonster`, `DialogueETC`, `DropSomething`, `FriendsListREALz`, `ResearchStuff`, `getID`, `getXCenter`  
**Reads:** `CustomLists`, `DummyList`, `Holes`, `NONdummies`, `OptionsListAccount`, `OtherPlayers`, `Research`, `TimeAway`, `UserInfo`  

**Engine residue:** `uncounted-loop`

### AddNewPlayer

```
s = Engine.engine
s.gameAttributes.DummyText = str(save.DummyList[1])
if save.DummyText != save.UserInfo[0]:
    s = save.OtherPlayers
    temp = str(save.DummyList[1])
    if temp not in save.OtherPlayers:
        s = Engine.engine
        s.gameAttributes.dummyMonsterNODE = save.DummyList[2].moveData.destinationNode
        if not (save.dummyMonsterNODE >= 0
            and save.dummyMonsterNODE <= round(len(save.NodeNeighbors) - 1)):
            Engine.engine.gameAttributes.dummyMonsterNODE = 0
        s = save.PlayerMoveMaps[2]
        temp = save.DummyText
        s[temp] = save.dummyMonsterNODE
        s = save.PlayerMoveMaps[0]
        s[save.DummyText] = 1
        s = save.PlayerMoveMaps[1]
        s[save.DummyText] = 0
        createRecycledActor(
            getActorType(20),
            max(
                save.NodeX[floor(save.dummyMonsterNODE)],
                min(
                    -47
                    + save.DummyList[2].moveData.destinationX,
                    save.NodeLength[floor(save.dummyMonsterNODE)]
                )
            ),
            save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1
        )
        getLastCreatedActor().ActorEvents_20._MouseClickX = max(
            save.NodeX[floor(save.dummyMonsterNODE)],
            min(
                save.DummyList[2].moveData.destinationX,
                save.NodeLength[floor(save.dummyMonsterNODE)]
            )
        )
        s = save.OtherPlayers
        temp = save.DummyText
        s[temp] = getLastCreatedActor()
        createRecycledActor(
            getActorType(31),
            max(
                save.NodeX[floor(save.dummyMonsterNODE)],
                min(
                    -47
                    + save.DummyList[2].moveData.destinationX,
                    save.NodeLength[floor(save.dummyMonsterNODE)]
                )
            ),
            save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1
        )
        createRecycledActor(
            getActorType(24),
            max(
                save.NodeX[floor(save.dummyMonsterNODE)],
                min(
                    -47
                    + save.DummyList[2].moveData.destinationX,
                    save.NodeLength[floor(save.dummyMonsterNODE)]
                )
            ),
            save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1
        )
return 1
```

**Reads:** `DummyList`, `DummyText`, `NodeLength`, `NodeNeighbors`, `NodeX`, `NodeY`, `OtherPlayers`, `PlayerMoveMaps`, `UserInfo`, `dummyMonsterNODE`  

### AtkCooldownDEC

```
if Dungon() == -1
    then 1 + (
        Talent(1, 289 = WOAH THAT WAS FAST!)
        + cache.DNSM.BoxRewards.cooldown
    )
    / 100
    else 1 + (
        cache.DNSM.DungeonStats.abilityCD + 120
        * floor(cache.DNSM.DungeonStats.manaGodU / 1.9)
    ) / 100
```

**Uses:** `Dungon`, `Talent`  
**Reads:** `DNSM`  

### CardChanceDaily

```
cache.DNSM.CCdal3DN = 0
if null != save.AFKtarget
    and s = CustomMaps.MonsterDrops, save.AFKtarget = save.AFKtarget, save.AFKtarget in s:
    e = 0
    s = CustomMaps.MonsterDrops
    while e < len(s[save.AFKtarget]):
        s = s[save.AFKtarget][e]
        e += 1
        if "Cards" in str(s[0]):
            cache.DNSM.CCdal3DN = s[1]
            break
return cache.DNSM.CCdal3DN
```

**Reads:** `AFKtarget`, `CustomMaps`, `DNSM`  

**Engine residue:** `uncounted-loop`

### CardChanceMulti

```
1.2 + (
    GetBribeBonus("10" = Five Aces in the Deck)
    + cache.DNSM.StarSigns.pctCardDrop
    + CardBonus(12 = +{% Card Drop Chance)
    + cache.DNSM.AlchVials.CardDrop
    + StampBonus("CardDrop")
    + Talent(1, 28 = CARDS GALORE)
    + GuildBonuses(12 = C2 Card Spotter)
    + EtcBonus("26" = % CARD DROP CHANCE)
    + cache.DNSM.AlchBubbles.CardDropz
) / 100
    * (1 + Talent(1, 628 = CARDIOVASCULAR!) / 100)
```

**Uses:** `CardBonus`, `EtcBonus`, `GetBribeBonus`, `GuildBonuses`, `StampBonus`, `Talent`  
**Reads:** `DNSM`  

### ChangeExistingPlayer

```
if save.DummyList[1] != save.UserInfo[0]
    and (s = save.OtherPlayers, temp = str(save.DummyList[1]), temp in s and (s = Engine.engine, r = save.DummyList[2].moveData.destinationNode, s.gameAttributes.dummyMonsterNODE = r, save.dummyMonsterNODE >= 0 and save.dummyMonsterNODE <= round(len(save.NodeNeighbors) - 1) or Engine.engine.gameAttributes.dummyMonsterNODE = 0, s = save.DummyList[2], if "moveData" in s then s = save.DummyList[2].moveData, t = "destinationNode" in s else t = false, t and s = save.PlayerMoveMaps[2], temp = str(save.DummyList[1]), r = save.dummyMonsterNODE, s[temp] = r, s = save.DummyList[2], if "moveData" in s then s = save.DummyList[2].moveData, t = "destinationX" in s else t = false, t and s = save.OtherPlayers, temp = str(save.DummyList[1]), t = s[temp], s = save.NodeX[floor(save.dummyMonsterNODE)], temp = min(save.DummyList[2].moveData.destinationX, save.NodeLength[floor(save.dummyMonsterNODE)]), t.ActorEvents_20._MouseClickX = max(s, temp), s = save.DummyList[2], "displayData" in s)):
    s = save.DummyList[2].displayData
    if "PlayerEquipmentOrder" in save.DummyList[2].displayData
        and save.DummyList[1] != save.UserInfo[0]:
        save.DummyList[2].displayData.PlayerEquipmentOrder[2] = []
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        for index in range(len(save.DummyList[2].displayData.PlayerEquipmentOrder)):
            Engine.engine.gameAttributes.DummyNumber = index
            for index2 in range(len(save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)])):
                s = save.ItemDefinitionsGET
                if str(save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][index2]) in save.ItemDefinitionsGET:
                    if "Lava_Flame2" != save.DummyList[1]
                        and save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][index2] in CustomLists.RANDOlist[64 = ChangeExistingPlayer]:
                        save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][index2] = "Blank"
                else:
                    save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][index2] = "Blank"
        s = save.OtherPlayers
        t = s[str(save.DummyList[1])]
        t.ActorEvents_20._PlayerEquipmentOrder = save.DummyList[2].displayData.PlayerEquipmentOrder
    s = save.DummyList[2].displayData
    if "P0" in save.DummyList[2].displayData and save.DummyList[1] != save.UserInfo[0]:
        s = save.OtherPlayers
        s[str(save.DummyList[1])].ActorEvents_20._Pinfo[0] = save.DummyList[2].displayData.P0
    s = save.DummyList[2].displayData
    if "GN" in save.DummyList[2].displayData:
        s = save.DummyList[2].displayData
        t = "Gi" in save.DummyList[2].displayData
    else:
        t = false
    if t:
        if null != save.DummyList[2].displayData.GN:
            s = save.OtherPlayers
            s[str(save.DummyList[1])].ActorEvents_20._Pinfo[2] = save.DummyList[2].displayData.GN
            s = save.OtherPlayers
            s[str(save.DummyList[1])].ActorEvents_20._Pinfo[3] = save.DummyList[2].displayData.Gi
        else:
            s = save.OtherPlayers
            s[str(save.DummyList[1])].ActorEvents_20._Pinfo[2] = ""
            s = save.OtherPlayers
            s[str(save.DummyList[1])].ActorEvents_20._Pinfo[3] = 0
    s = save.DummyList[2].displayData
    if "SAWLFstats" in save.DummyList[2].displayData:
        if save.DummyList[2].displayData.SAWLFstats[5] > 0:
            s = save.OtherPlayers
            s[str(save.DummyList[1])].ActorEvents_20._Pinfo[1][5] = round(max(1, min(50, save.DummyList[2].displayData.SAWLFstats[5])))
        else:
            s = save.OtherPlayers
            s[str(save.DummyList[1])].ActorEvents_20._Pinfo[1][5] = 1
return 1
```

**Uses:** `push`  
**Reads:** `CustomLists`, `DummyList`, `DummyNumber`, `ItemDefinitionsGET`, `NodeLength`, `NodeNeighbors`, `NodeX`, `OtherPlayers`, `PlayerMoveMaps`, `UserInfo`, `dummyMonsterNODE`  

### CrystalEmbiggener

```
max(
    1,
    ArbitraryCode("CrystalSpawn")
    / ArbitraryCode("CrystalSpawnCAP")
)
```

**Uses:** `ArbitraryCode`  

**Follows on to:** [CrystalSpawnCAP](#crystalspawncap), [CrystalSpawn](#crystalspawn)

### CrystalSpawn

```
(
    5
    * Summoning("EventShopOwned", 42, 0)
    + (1 + Talent(1, 26 = CMON OUT CRYSTALS) / 100)
    * (
        1
        + (
            cache.DNSM.BoxRewards.CrystalSpawn
            + Shrine(6 = Crescent Shrine)
            + Companions(171 = Armadillo)
            + CardBonus(14 = +{% Crystal Mob Spawn Chance)
        ) / 100
    )
    * (1 + Talent(1, 619 = CRYSTALS 4 DAYYS) / 100)
    * (1 + StampBonus("CrySpawn") / 100)
) / 2000
```

**Uses:** `CardBonus`, `Companions`, `Shrine`, `StampBonus`, `Summoning`, `Talent`  
**Reads:** `DNSM`  

### CrystalSpawnCAP

```
0.1
```

### FoodNOTconsume

```
min(
    min(
        90
        + 5 * MainframeBonus(108), 98
        + min(cache.DNSM.AlchBubbles.nonFoodACTIVE, 1)
    ),
    max(1, MainframeBonus(108))
    * (
        Talent(1, 458 = FREE MEAL)
        + cache.DNSM.BoxRewards.NonConsume
        + CardBonus(16 = +{% To not consume Food)
        + cache.DNSM.StarSigns.NoConsumeFood
        + cache.DNSM.AlchBubbles.nonFoodACTIVE
    )
)
```

**Uses:** `CardBonus`, `MainframeBonus`, `Talent`  
**Reads:** `DNSM`  

### GiantMob

```
if prayersReal(5, 0) > 5
    then if save.OptionsListAccount[57] < 5 then 1
    / (
        (100 + 50 * pow(save.OptionsListAccount[57] + 1, 2))
        * (1 + prayersReal(18, 1) / 100)
    )
    * (
        1
        + (
            Shrine(6 = Crescent Shrine)
            + cache.DNSM.AlchVials.GiantMob
        ) / 100
    ) else 1
    / (
        2
        * pow(save.OptionsListAccount[57] + 1, 1.95)
        * (1 + prayersReal(18, 1) / 100)
        * pow(
            save.OptionsListAccount[57] + 1, 1.5
            + save.OptionsListAccount[57] / 15
        )
    )
    * (
        1
        + (
            Shrine(6 = Crescent Shrine)
            + cache.DNSM.AlchVials.GiantMob
        ) / 100
    ) else 0
```

**Uses:** `Shrine`, `prayersReal`  
**Reads:** `DNSM`, `OptionsListAccount`  

### HitChancePCT

```
s = save.OtherPlayers
temp = str(save.UserInfo[0])
if null != s[temp].ActorEvents_20._TargetEnemy:
    s = cache.DNSM
    r = save.MonsterDefinitionsGET
    temp = str(save.UserInfo[0])
    s.arbAcc4 = r[save.OtherPlayers[temp].ActorEvents_20._TargetEnemy.ActorEvents_1._MonsterType]
else:
    s = cache.DNSM
    r = save.MonsterDefinitionsGET
    s.arbAcc4 = r[save.AFKtarget]
s = cache.DNSM
s.arbAcc2 = cache.DNSM.arbAcc4.Defence
if cache.DNSM.arbAcc3 != 0.444:
    s = cache.DNSM
    s.arbAcc2 = cache.DNSM.arbAcc3
s = cache.DummyNumbersStatManager
s.arbAcc1 = PlayerAccTot()
    / cache.DNSM.arbAcc2
if "Monster" == cache.DNSM.arbAcc4.Type:
    return if cache.DummyNumbersStatManager.arbAcc1 >= 0.5
        then floor(min(100 * (0.95 * cache.DummyNumbersStatManager.arbAcc1
          - 0.425), 100)) else 0
elif cache.DummyNumbersStatManager.arbAcc1 >= 0.25:
    return floor(min(6 * (cache.DummyNumbersStatManager.arbAcc1 - 0.174)
      / (cache.DummyNumbersStatManager.arbAcc1 - 0.17 + 9.04)
      * 100, 100))
else:
    return 0
```

**Uses:** `PlayerAccTot`  
**Reads:** `AFKtarget`, `DNSM`, `DummyNumbersStatManager`, `MonsterDefinitionsGET`, `OtherPlayers`, `UserInfo`  

### InitializeNewAwayTime

```
if "DailyRewards" not in save.TimeAway:
    save.TimeAway.DailyRewards = 0
if "BookLib" not in save.TimeAway:
    save.TimeAway.BookLib = 0
return 1
```

**Reads:** `TimeAway`  

### KillPerKill

```
cache.DNSM.KpKDumm = 0
if save.CurrentMap >= 100 and save.CurrentMap < 150:
    cache.DNSM.KpKDumm = EtcBonus("68" = % KILLS IN WORLD 3)
elif save.CurrentMap >= 150 and save.CurrentMap < 200:
    cache.DNSM.KpKDumm = EtcBonus("69" = % KILLS IN WORLD 4)
elif save.CurrentMap >= 50 and save.CurrentMap < 100:
    cache.DNSM.KpKDumm = EtcBonus("70" = % KILLS IN WORLD 2)
elif save.CurrentMap >= 200 and save.CurrentMap < 250:
    cache.DNSM.KpKDumm = EtcBonus("73" = % KILLS IN WORLD 5)
elif save.CurrentMap >= 250 and save.CurrentMap < 300:
    cache.DNSM.KpKDumm = EtcBonus("90" = % KILLS IN WORLD 6)
elif save.CurrentMap >= 300 and save.CurrentMap < 350:
    cache.DNSM.KpKDumm = Spelunk("BigFishBonuses", 3, 0)
      + EtcBonus("105" = % KILLS IN WORLD 7)
if save.CurrentMap >= 300:
    cache.DNSM.KpKDumm2 = 0
else:
    cache.DNSM.KpKDumm2 = Talent(1, 141 = CHARRED SKULLS)
        * (TotalStats("STR") / 1000)
          + (Talent(1, 366 = STACKED SKULLS)
          * (TotalStats("AGI") / 1000)
          + Talent(1, 531 = MEMORIAL SKULLS)
          * (TotalStats("WIS") / 1000))
return if RunCodeOfTypeXforThingY("OverkillStuffs", "3") == 1
    then max(1, MainframeBonus(4))
    * (1 + Companions(14 = Rift Jocund))
    * (1 + RoyalG("StatueBon", 2, 0) / 100)
    * (1 + 0.2 * Companions(168 = Crystal Glunko))
    * (1 + Companions(29 = Squirrel))
    * (1 + Companions(154 = Glimbo))
    * (1 + EtcBonus("96" = % BONUS KILLS) / 100)
    * (1 + EtcBonus("103" = % MORE KILLS) / 100)
    * (
        1
        + (
            cache.DNSM.KpKDumm
            + cache.DNSM.FamBonusQTYs[28]
            + Summoning("VotingBonusz", 5, 0)
        ) / 100
    )
    * max(
        1, 1
        + Divinity(
            "Bonus_MAJOR",
            save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 7
        )
    )
    * (
        1
        + (
            cache.DNSM.KpKDumm2
            + Talent(1, 109 = MONSTER DECIMATOR)
            + WorkbenchStuff("MultiKillTOTAL", 0, 0)
            + cache.DNSM.AlchBubbles.kpkACTIVE
            + prayersReal(13, 0)
            + Ninja("PristineBon", 6, 0)
            + FarmingStuffs("ExoticBonusQTY", 56, 0)
            + Thingies("LegendPTS_bonus", 16, 0)
            + Bubbastuff("BubbaRoG_Bonuses", 5, 0)
            + Summoning("VaultUpgBonus", 64, 0)
            + Thingies("FriendBonusStatz", 6, 0)
        ) / 100
    )
    else max(1, MainframeBonus(4))
    * (1 + Companions(14 = Rift Jocund))
    * (1 + RoyalG("StatueBon", 2, 0) / 100)
    * (1 + 0.2 * Companions(168 = Crystal Glunko))
    * (1 + Companions(29 = Squirrel))
    * (1 + Companions(154 = Glimbo))
    * (1 + EtcBonus("96" = % BONUS KILLS) / 100)
    * (1 + EtcBonus("103" = % MORE KILLS) / 100)
    * (
        1
        + (
            cache.DNSM.KpKDumm
            + cache.DNSM.FamBonusQTYs[28]
            + Summoning("VotingBonusz", 5, 0)
        ) / 100
    )
    * max(
        1, 1
        + Divinity(
            "Bonus_MAJOR",
            save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 7
        )
    )
    * (
        1
        + (
            cache.DNSM.KpKDumm2
            + Talent(1, 109 = MONSTER DECIMATOR)
            + cache.DNSM.AlchBubbles.kpkACTIVE
            + prayersReal(13, 0)
            + Ninja("PristineBon", 6, 0)
            + FarmingStuffs("ExoticBonusQTY", 56, 0)
            + Thingies("LegendPTS_bonus", 16, 0)
            + Bubbastuff("BubbaRoG_Bonuses", 5, 0)
            + Summoning("VaultUpgBonus", 64, 0)
            + Thingies("FriendBonusStatz", 6, 0)
        ) / 100
    )
```

**Uses:** `Bubbastuff`, `Companions`, `Divinity`, `EtcBonus`, `FarmingStuffs`, `MainframeBonus`, `Ninja`, `RoyalG`, `RunCodeOfTypeXforThingY`, `Spelunk`, `Summoning`, `Talent`, `Thingies`, `TotalStats`, `WorkbenchStuff`, `indexOf`, `prayersReal`  
**Reads:** `CurrentMap`, `DNSM`, `GetPlayersUsernames`, `UserInfo`  

**Engine residue:** `index-search`

### LevelReqPortals

```
if getValueForScene(save.SceneEvents_n, "_DefaultExpType") == 1:
    for index in range(len(save.KillsLeft2Advance[floor(save.CurrentMap)])):
        if save.Lv0[1] >= save.KillsLeft2Advance[floor(save.CurrentMap)][index]:
            save.KillsLeft2Advance[floor(save.CurrentMap)][index] = 0
elif getValueForScene(save.SceneEvents_n, "_DefaultExpType") == 4:
    for index2 in range(len(save.KillsLeft2Advance[floor(save.CurrentMap)])):
        if save.Lv0[4] >= save.KillsLeft2Advance[floor(save.CurrentMap)][index2]:
            save.KillsLeft2Advance[floor(save.CurrentMap)][index2] = 0
return 1
```

**Reads:** `CurrentMap`, `KillsLeft2Advance`, `Lv0`, `SceneEvents_n`  

### MakeNewPlayerMap

```
Engine.engine.gameAttributes.OtherPlayers = new StringMap()
return 1
```

### MonsterCash

```
(
    1
    + (
        cache.DNSM.AlchBubbles.CashSTR * floor(
            TotalStats("STR") / 250
        )
        + cache.DNSM.AlchBubbles.CashAGI * floor(
            TotalStats("AGI") / 250
        )
        + cache.DNSM.AlchBubbles.CashWIS * floor(
            TotalStats("WIS") / 250
        )
    ) / 100
)
    * (1 + min(4, Companions(24 = Cool Bird)))
    * Stuff2("CoinDropMulti", 0, 0)
    * (1 + min(4, Companions(45 = Equinox Broadbass)))
    * (1 + min(4, Companions(159 = Potluck)))
    * (1 + 0.5 * Summoning("EventShopOwned", 9, 0))
    * (1 + 0.6 * Summoning("EventShopOwned", 20, 0))
    * (1 + EtcBonus("77" = % BONUS MONEY) / 100)
    * (1 + SushiStuff("RoG_BonusQTY", 18, 0) / 100)
    * (1 + SushiStuff("RoG_BonusQTY", 37, 0) / 100)
    * (
        1
        + (
            ResearchStuff("Grid_Bonus", 149, 0)
            + ResearchStuff("Grid_Bonus", 169, 0)
        ) / 100
    )
    * (1 + EtcBonus("100" = % EXTRA MONEY) / 100)
    * (1 + GetSetBonus("GOLD_SET", "Bonus", 0, 0) / 100)
    * (1 + Holes("GambitBonuses", 7, 0) / 100)
    * (1 + 250 * save.BundlesReceived.bun_y / 100)
    * (
        1
        + max(1, getbonus2(1, 433, -1))
        * getLOG(save.OptionsListAccount[362]) / 100
    )
    * (
        1
        + (
            MealBonus("Cash")
            + Sailing("ArtifactBonus", 1, 0)
            + Summoning("RooBonuses", 6, 0)
            + Summoning("VotingBonusz", 34, 0)
        ) / 100
    )
    * (
        1
        + 0.5 * Breeding("PetArenaBonus", "0", 5, 0)
        + Thingies("FriendBonusStatz", 5, 0)
        + Breeding("PetArenaBonus", "0", 14, 0)
        + ArbitraryCode("StatueBonusGiven19") / 100
    )
    * (
        1
        + (
            MainframeBonus(9)
            + Summoning("VaultUpgBonus", 34, 0) * Summoning("VaultKillzTotal", 8, 0)
            + Summoning("VaultUpgBonus", 37, 0) * Summoning("VaultKillzTotal", 9, 0)
        ) / 100
    )
    * (1 + Ninja("PristineBon", 16, 0) / 100)
    * (1 + prayersReal(8, 0) / 100)
    * (
        1
        + (
            Divinity("Bonus_Minor", -1, 3)
            + FarmingStuffs("CropSCbonus", 4, 0)
        ) / 100
    )
    * (
        1
        + (
            Talent(1, 657 = CASH MONEY)
            + cache.DNSM.AlchVials.MonsterCash
            + EtcBonus("3" = % MONEY)
            + CardBonus(11 = +{% Money from Monsters)
            + 7 * RunCodeOfTypeXforThingY("CardLv", "w5b1")
            + Talent(1, 22 = CHACHING!)
            + FlurboShop(4 = Supersource Talent)
            + (
                ArcadeBonus(10 = +{% Cash from Mobs)
                + ArcadeBonus(11 = +{% Cash from Mobs)
            )
            + cache.DNSM.BoxRewards["13c"]
            + GuildBonuses(8 = Coin Supercharger) * (1 + floor(save.CurrentMap / 50))
            + TalentCalc(643 = COINS FOR CHARON)
            + TalentCalc(644 = AMERICAN TIPPER)
            + GoldFoodBonuses("MonsterCash")
            + Summoning("VaultUpgBonus", 17, 0) * getLOG(save.OptionsListAccount[340])
            + 5 * AchieveStatus(235 = Zero G Scorin')
            + 10 * AchieveStatus(350 = Valley Visitor)
            + 20 * AchieveStatus(376 = Summoning IM)
            + Summoning("VaultUpgBonus", 2, 0)
            + Summoning("VaultUpgBonus", 14, 0) * Summoning("VaultKillzTotal", 4, 0)
            + Summoning("VaultUpgBonus", 31, 0) * Summoning("VaultKillzTotal", 7, 0)
            + save.OptionsListAccount[420]
            + Summoning("VaultUpgBonus", 70, 0) * Stuff2("CardsCollected", 0, 0)
        ) / 100
    )
```

**Uses:** `AchieveStatus`, `ArbitraryCode`, `ArcadeBonus`, `Breeding`, `CardBonus`, `Companions`, `Divinity`, `EtcBonus`, `FarmingStuffs`, `FlurboShop`, `GetSetBonus`, `GoldFoodBonuses`, `GuildBonuses`, `Holes`, `MainframeBonus`, `MealBonus`, `Ninja`, `ResearchStuff`, `RunCodeOfTypeXforThingY`, `Sailing`, `Stuff2`, `Summoning`, `SushiStuff`, `Talent`, `TalentCalc`, `Thingies`, `TotalStats`, `getLOG`, `getbonus2`, `prayersReal`  
**Reads:** `BundlesReceived`, `CurrentMap`, `DNSM`, `OptionsListAccount`  

### PctMPperSec

```
cache.DNSM.ManaRegen = 0
for index in range(floor(save.FoodSlotsOwned)):
    if "Blank" != save.EquipmentOrder[2][index]
        and save.EquipmentQuantity[2][index] != 0:
        cache.DNSM.ManaRegenM = save.ItemDefinitionsGET[str(save.EquipmentOrder[2][index])]
        if "ManaRegenBoosts" == cache.DNSM.ManaRegenM.Effect:
            index = cache.DNSM
            index.ManaRegen = cache.DNSM.ManaRegen + cache.DNSM.ManaRegenM.Amount
                * FoodBonuses(
                    cache.DNSM.ManaRegenM.Effect + "EffectBonus"
                )
if Dungon() != -1:
    cache.DNSM.ManaRegen = 0
    if save.DungItems[46] > 0:
        cache.DNSM.ManaRegen = -85
    return if cache.DNSM.DungeonStats.manaGodU > 1 then 0 else 3.8
        * (
            1
            + (
                CardBonus(73 = +{% Dungeon MP regen)
                + cache.DNSM.ManaRegen
                + Labb("SigilBonus", "Blank", 5, 0)
            ) / 100
        )
else:
    return (
        1
        + (
            cache.DNSM.ManaRegen
            + Labb("SigilBonus", "Blank", 5, 0)
        ) / 100
    )
        * (
            1
            + (
                Talent(1, 629 = PULSATION)
                + Talent(2, 469 = MANA IS LIFE)
                + CardBonus(51 = +{% MP regen rate)
            ) / 100
        )
```

**Uses:** `CardBonus`, `Dungon`, `FoodBonuses`, `Labb`, `Talent`  
**Reads:** `DNSM`, `DungItems`, `EquipmentOrder`, `EquipmentQuantity`, `FoodSlotsOwned`, `ItemDefinitionsGET`  

### PlayerMoveMapsYOU

```
s = save.PlayerMoveMaps[0]
s[str(save.UserInfo[0])] = 1
s = save.PlayerMoveMaps[1]
s[str(save.UserInfo[0])] = 0
return 1
```

**Reads:** `PlayerMoveMaps`, `UserInfo`  

### QuestEXP

```
1 + StampBonus("QuestExp") / 100
```

**Uses:** `StampBonus`  

### RemoveExistingPlayer

```
if save.DummyList[1] != save.UserInfo[0]
    and s = save.OtherPlayers, temp = str(save.DummyList[1]), temp in s:
    s = save.OtherPlayers
    if null != s[str(save.DummyList[1])].ActorEvents_20._HelmetActor:
        s = save.OtherPlayers
        recycleActor(s[str(save.DummyList[1])].ActorEvents_20._HelmetActor)
    s = save.OtherPlayers
    if null != s[str(save.DummyList[1])].ActorEvents_20._WeaponActor:
        s = save.OtherPlayers
        recycleActor(s[str(save.DummyList[1])].ActorEvents_20._WeaponActor)
    s = save.OtherPlayers
    if null != s[str(save.DummyList[1])].ActorEvents_20._CapeActor:
        s = save.OtherPlayers
        recycleActor(s[str(save.DummyList[1])].ActorEvents_20._CapeActor)
    s = save.OtherPlayers
    if null != s[str(save.DummyList[1])].ActorEvents_20._ShirtActor:
        s = save.OtherPlayers
        recycleActor(s[str(save.DummyList[1])].ActorEvents_20._ShirtActor)
    s = save.OtherPlayers
    if null != s[str(save.DummyList[1])].ActorEvents_20._PetActor:
        s = save.OtherPlayers
        recycleActor(s[str(save.DummyList[1])].ActorEvents_20._PetActor)
    s = save.OtherPlayers
    recycleActor(s[str(save.DummyList[1])])
    s = save.OtherPlayers
    temp = str(save.DummyList[1])
    if temp in save.OtherPlayers:
        deletes[temp]
    for index in range(len(save.PlayerMoveMaps)):
        s = save.PlayerMoveMaps[index]
        temp = str(save.DummyList[1])
        if temp in save.PlayerMoveMaps[index]:
            temp = str(save.DummyList[1])
            s = save.PlayerMoveMaps[index]
            if temp in save.PlayerMoveMaps[index]:
                deletes[temp]
return 1
```

**Reads:** `DummyList`, `OtherPlayers`, `PlayerMoveMaps`, `UserInfo`  

### ShowOffscreenPortals

```
if RunCodeOfTypeXforThingY("KillroyRoom", "0") == 0
    and Thingies("ReliquariumInPosession", 0, 0) == 0
    and Windwalker("CompassTempest", 0, 0) == 0
    and ArcaneType("TesseractArcanist", 0, 0) == 0
    and save.OptionsList[22] == 1
    and save.CurrentMap != 37
    and Dungon() == -1
    and save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] == -1 then 1 else 0
```

**Uses:** `ArcaneType`, `Dungon`, `RunCodeOfTypeXforThingY`, `Thingies`, `Windwalker`  
**Reads:** `CurrentMap`, `OptionsList`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### StatueOnyxOwned

```
if save.OptionsListAccount[69] < 2:
    return 0
cache.DNSM.StatueOnyxOwned = 0
for index in range(len(save.StatueG)):
    if save.StatueG[index] >= 2:
        cache.DNSM.StatueOnyxOwned += 1
return cache.DNSM.StatueOnyxOwned
```

**Reads:** `DNSM`, `OptionsListAccount`, `StatueG`  

### StatueZenithOwned

```
if save.OptionsListAccount[69] < 3:
    return 0
cache.DNSM.StatueZenithOwned = 0
for index in range(len(save.StatueG)):
    if save.StatueG[index] >= 3:
        cache.DNSM.StatueZenithOwned += 1
return cache.DNSM.StatueZenithOwned
```

**Reads:** `DNSM`, `OptionsListAccount`, `StatueG`  
