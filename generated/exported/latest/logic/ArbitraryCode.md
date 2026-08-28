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
if ("Lava_Flame2" == save.DummyList[1] and FirebaseStorage.getServerVarLoad("LavaHacks") == 1):
    save.NONdummies[8] = 12
    save.UserInfo
    if save.OptionsListAccount[102] < 10:
        if ("a" == save.DummyList[2]):
            t = n.__cast(
                save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
            )._PlayerNode
            CreateMonster(
                "babaMummy", t,
                save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
            )
            save.OptionsListAccount[102] += 1
        elif ("b" == save.DummyList[2]):
            t = n.__cast(
                save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
            )._PlayerNode
            CreateMonster(
                "babayaga", t,
                save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
            )
        elif ("c" == save.DummyList[2]):
            t = n.__cast(
                save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
            )._PlayerNode
            CreateMonster(
                "babaHour", t,
                save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
            )
            save.OptionsListAccount[102] += 1
        elif ("d" == save.DummyList[2]):
            e = 0
            for (e < 3):
                e++
                t = n.__cast(
                    save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
                )._PlayerNode
                CreateMonster(
                    "Crystal0", t,
                    save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
                )
                s = n.__cast(
                    save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
                )._PlayerNode
                CreateMonster(
                    "Crystal1", s,
                    save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
                )
                _ = n.__cast(
                    save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
                )._PlayerNode
                CreateMonster(
                    "Crystal2", _,
                    save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
                )
            save.OptionsListAccount[102] += 1
        elif ("e" == save.DummyList[2]):
            t = n.__cast(
                save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
            )._PlayerNode
            CreateMonster(
                "poopBig", t,
                save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
            )
        elif ("f" == save.DummyList[2]):
            e = 0
            for (e < 10):
                e++
                t = str(CustomLists.RANDOlist[5 = AddChatMessage][randomInt(0, len(CustomLists.RANDOlist[5 = AddChatMessage])
                  - 2)])
                s = n.__cast(s[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode
                CreateMonster(
                    t, s,
                    save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
                )
        elif ("g" == save.DummyList[2]):
            e = 0
            for (e < 25):
                e++
                t = randomInt(0, 960)
                DropSomething(
                    "PremiumGem", 1, 0, 0, 0, 0, 0, t,
                    randomInt(
                        0,
                        floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
                    )
                )
            save.OptionsListAccount[102] += 1
        elif ("h" == save.DummyList[2]):
            e = 0
            for (e < 50):
                e++
                t = randomInt(0, 960)
                DropSomething(
                    "PremiumGem", 2, 0, 0, 0, 0, 0, t,
                    randomInt(
                        0,
                        floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
                    )
                )
            save.OptionsListAccount[102] += 1
        elif "i" == save.DummyList[2]:
            t = n.__cast(
                save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
            )._PlayerNode
            CreateMonster(
                "mini3a", t,
                save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
            )
            save.OptionsListAccount[102] += 1
        elif "j" == save.DummyList[2]:
            t = n.__cast(
                save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
            )._PlayerNode
            CreateMonster(
                "mini4a", t,
                save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
            )
            save.OptionsListAccount[102] += 1
        elif "k" == save.DummyList[2]:
            save.OptionsListAccount[102] += 1
            if randomFloat() < 0.17:
                t = n.__cast(
                    save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
                )._PlayerNode
                CreateMonster(
                    "babaHour", t,
                    save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
                )
            elif randomFloat() < 0.1:
                t = n.__cast(
                    save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
                )._PlayerNode
                CreateMonster(
                    "babaMummy", t,
                    save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
                )
            elif randomFloat() < 0.11:
                t = n.__cast(
                    save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
                )._PlayerNode
                CreateMonster(
                    "mini4a", t,
                    save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
                )
            elif randomFloat() < 0.23:
                t = n.__cast(
                    save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
                )._PlayerNode
                CreateMonster(
                    "poopBig", t,
                    save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
                )
            elif randomFloat() < 0.2:
                t = n.__cast(
                    save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
                )._PlayerNode
                CreateMonster(
                    "mini3a", t,
                    save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
                )
            elif randomFloat() < 0.35:
                t = n.__cast(
                    save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
                )._PlayerNode
                CreateMonster(
                    "babayaga", t,
                    save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
                )
            else:
                t = n.__cast(
                    save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
                )._PlayerNode
                CreateMonster(
                    "mushG", t,
                    save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
                )
        elif "l" == save.DummyList[2]:
            save.OptionsListAccount[102] += 1
            if save.TimeAway.GlobalTime % 200 == 1:
                t = randomInt(0, 960)
                DropSomething(
                    "Timecandy6", 1, 0, 0, 0, 0, 0, t,
                    randomInt(
                        0,
                        floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
                    )
                )
            elif save.TimeAway.GlobalTime % 200 < 10:
                t = randomInt(0, 960)
                DropSomething(
                    "Timecandy5", 1, 0, 0, 0, 0, 0, t,
                    randomInt(
                        0,
                        floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
                    )
                )
            elif save.TimeAway.GlobalTime % 200 < 30:
                t = randomInt(0, 960)
                DropSomething(
                    "Timecandy4", 1, 0, 0, 0, 0, 0, t,
                    randomInt(
                        0,
                        floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
                    )
                )
            elif save.TimeAway.GlobalTime % 200 < 75:
                t = randomInt(0, 960)
                DropSomething(
                    "Timecandy3", 1, 0, 0, 0, 0, 0, t,
                    randomInt(
                        0,
                        floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
                    )
                )
            else:
                t = randomInt(0, 960)
                DropSomething(
                    "Timecandy2", 1, 0, 0, 0, 0, 0, t,
                    randomInt(
                        0,
                        floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
                    )
                )
        elif "n" == save.DummyList[2]:
            save.OptionsListAccount[102] += 1
            save.Holes[11][64] = 0
            t = randomInt(0, 960)
            DropSomething(
                "Quest71", 1, 0, 0, 0, 0, 0, t,
                randomInt(
                    0,
                    floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
                )
            )
            t = randomInt(0, 960)
            DropSomething(
                "Quest71", 1, 0, 0, 0, 0, 0, t,
                randomInt(
                    0,
                    floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
                )
            )
            t = randomInt(0, 960)
            DropSomething(
                "Quest71", 1, 0, 0, 0, 0, 0, t,
                randomInt(
                    0,
                    floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
                )
            )
            t = randomInt(0, 960)
            DropSomething(
                "Quest71", 1, 0, 0, 0, 0, 0, t,
                randomInt(
                    0,
                    floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
                )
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
                if null == r = _ = e = 0:
                    r = 0
                if null == _:
                    _ = 0
                if null == e:
                    e = 0
                s = createFadeOut(1, e << 16 | _ << 8 | r)
                if null == r = _ = e = 0:
                    r = 0
                if null == _:
                    _ = 0
                if null == e:
                    e = 0
                switchScene(
                    t, s,
                    createFadeIn(1, e << 16 | _ << 8 | r)
                )
        elif "SteamC" == save.DummyList[2]:
            save.OptionsListAccount[102] += 1
            if FirebaseStorage.isElectron() == 1:
                t = randomInt(0, 960)
                DropSomething(
                    "Timecandy7", 1, 0, 0, 0, 0, 0, t,
                    randomInt(
                        0,
                        floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
                    )
                )
        elif "SteamP" == save.DummyList[2]:
            save.OptionsListAccount[102] += 1
            if FirebaseStorage.isElectron() == 1:
                t = randomInt(0, 960)
                DropSomething(
                    "EquipmentPendant18", 1, 0, 0, 0, 0, 0, t,
                    randomInt(
                        0,
                        floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
                    )
                )
        elif "Die_Noob" == save.DummyList[2]:
            Engine.engine.gameAttributes.PlayerHP = 0
        elif save.DummyList[2] == "Ban_" + save.UserInfo[0]:
            FirebaseStorage.cleanMarkedFiles(true)
            save.OptionsListAccount[26] = 4
            t = GameModel.get().scenes[15].getID()
            if null == r = _ = e = 0:
                r = 0
            if null == _:
                _ = 0
            if null == e:
                e = 0
            s = createFadeOut(1, e << 16 | _ << 8 | r)
            if null == r = _ = e = 0:
                r = 0
            if null == _:
                _ = 0
            if null == e:
                e = 0
            switchScene(
                t, s,
                createFadeIn(1, e << 16 | _ << 8 | r)
            )
        elif save.DummyList[2] == "Kick_" + save.UserInfo[0]:
            t = GameModel.get().scenes[15].getID()
            if null == r = _ = e = 0:
                r = 0
            if null == _:
                _ = 0
            if null == e:
                e = 0
            s = createFadeOut(1, e << 16 | _ << 8 | r)
            if null == r = _ = e = 0:
                r = 0
            if null == _:
                _ = 0
            if null == e:
                e = 0
            switchScene(
                t, s,
                createFadeIn(1, e << 16 | _ << 8 | r)
            )
if str(save.DummyList[1]) in save.OtherPlayers:
    if n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._ChatTextLAST != save.DummyList[2]:
        n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._ChatText = str(save.DummyList[2])
        n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._ChatTextLAST = str(save.DummyList[2])
        FriendsListREALz(
            "Map",
            str(save.DummyList[1]),
            str(save.DummyList[2])
        )
return 1
```

**Uses:** `CreateMonster`, `DialogueETC`, `DropSomething`, `FriendsListREALz`, `ResearchStuff`, `__cast`, `getBehavior`, `getID`, `getXCenter`  
**Reads:** `CustomLists`, `DummyList`, `Holes`, `NONdummies`, `OptionsListAccount`, `OtherPlayers`, `Research`, `TimeAway`, `UserInfo`  

**Engine residue:** `engine-behavior`, `engine-cast`, `post-increment`, `uncounted-loop`

### AddNewPlayer

```
s = Engine.engine
s.gameAttributes.DummyText = str(save.DummyList[1])
if save.DummyText != save.UserInfo[0]:
    str(save.DummyList[1]) in save.OtherPlayers or (save.OtherPlayers = Engine.engine
    save.OtherPlayers.gameAttributes.dummyMonsterNODE = save.DummyList[2].moveData.destinationNode
    save.dummyMonsterNODE >= 0 and save.dummyMonsterNODE <= round(len(save.NodeNeighbors)
      - 1) or Engine.engine.gameAttributes.dummyMonsterNODE = 0
    save.PlayerMoveMaps[2][save.DummyText] = save.dummyMonsterNODE
    save.PlayerMoveMaps[0][save.DummyText] = 1
    save.PlayerMoveMaps[1][save.DummyText] = 0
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
    n.__cast(getLastCreatedActor().behaviors.getBehavior("ActorEvents_20"), z)._MouseClickX = max(save.NodeX[floor(save.dummyMonsterNODE)], min(save.DummyList[2].moveData.destinationX, save.NodeLength[floor(save.dummyMonsterNODE)]))
    save.OtherPlayers[save.DummyText] = getLastCreatedActor()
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
    createRecycledActor(getActorType(24), max(save.NodeX[floor(save.dummyMonsterNODE)], min(-47
      + save.DummyList[2].moveData.destinationX, save.NodeLength[floor(save.dummyMonsterNODE)])), save.NodeY[floor(save.dummyMonsterNODE)]
      - 49, 1))
return 1
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `DummyList`, `DummyText`, `NodeLength`, `NodeNeighbors`, `NodeX`, `NodeY`, `OtherPlayers`, `PlayerMoveMaps`, `UserInfo`, `dummyMonsterNODE`  

**Engine residue:** `engine-behavior`, `engine-cast`

### AtkCooldownDEC

```
if Dungon() == -1 then 1 + (
    Talent(1, 289 = WOAH, THAT WAS FAST!)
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
if null != save.AFKtarget and s = CustomMaps.MonsterDrops
save.AFKtarget in s:
    e = 0
    for (e < len(n.__cast(CustomMaps.MonsterDrops[save.AFKtarget], Array))):
        s = n.__cast(s[save.AFKtarget], Array)[e]
        ++e
        if "Cards" in str(s[0]):
            cache.DNSM.CCdal3DN = s[1]
            break
return cache.DNSM.CCdal3DN
```

**Uses:** `__cast`  
**Reads:** `AFKtarget`, `CustomMaps`, `DNSM`  

**Engine residue:** `engine-cast`, `uncounted-loop`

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
if (save.DummyList[1] != save.UserInfo[0] and (s = save.OtherPlayers
_ = str(save.DummyList[1])
if _ in s:
    Engine.engine.gameAttributes.dummyMonsterNODE = save.DummyList[2].moveData.destinationNode
    save.dummyMonsterNODE >= 0 and save.dummyMonsterNODE <= round(len(save.NodeNeighbors)
      - 1) or Engine.engine.gameAttributes.dummyMonsterNODE = 0
    if "moveData" in save.DummyList[2]:
        t = "destinationNode" in save.DummyList[2].moveData
    else:
        t = false
    if t:
        save.PlayerMoveMaps[2][str(save.DummyList[1])] = save.dummyMonsterNODE
    if "moveData" in save.DummyList[2]:
        t = "destinationX" in save.DummyList[2].moveData
    else:
        t = false
    if t:
        _ = str(save.DummyList[1])
        _ = min(
            save.DummyList[2].moveData.destinationX,
            save.NodeLength[floor(save.dummyMonsterNODE)]
        )
        n.__cast(save.OtherPlayers[_].behaviors.getBehavior("ActorEvents_20"), z)._MouseClickX = max(save.NodeX[floor(save.dummyMonsterNODE)], _)
    "displayData" in save.DummyList[2])):
    if "PlayerEquipmentOrder" in save.DummyList[2].displayData and save.DummyList[1] != save.UserInfo[0]:
        save.DummyList[2].displayData.PlayerEquipmentOrder[2] = []
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        for i in range(len(save.DummyList[2].displayData.PlayerEquipmentOrder)):
            Engine.engine.gameAttributes.DummyNumber = i
            for o in range(len(save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)])):
                if str(save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][o]) in save.ItemDefinitionsGET:
                    if "Lava_Flame2" != save.DummyList[1] and save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][o] in CustomLists.RANDOlist[64 = ChangeExistingPlayer]:
                        save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][o] = "Blank"
                else:
                    save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][o] = "Blank"
        n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerEquipmentOrder = save.DummyList[2].displayData.PlayerEquipmentOrder
    if "P0" in save.DummyList[2].displayData and save.DummyList[1] != save.UserInfo[0]:
        n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._Pinfo[0] = save.DummyList[2].displayData.P0
    if "GN" in save.DummyList[2].displayData:
        t = "Gi" in save.DummyList[2].displayData
    else:
        t = false
    if t:
        if null != save.DummyList[2].displayData.GN:
            n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._Pinfo[2] = save.DummyList[2].displayData.GN
            n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._Pinfo[3] = save.DummyList[2].displayData.Gi
        else:
            n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._Pinfo[2] = ""
            n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._Pinfo[3] = 0
    if "SAWLFstats" in save.DummyList[2].displayData:
        if save.DummyList[2].displayData.SAWLFstats[5] > 0:
            n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._Pinfo[1][5] = round(max(1, min(50, save.DummyList[2].displayData.SAWLFstats[5])))
        else:
            n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._Pinfo[1][5] = 1
return 1
```

**Uses:** `__cast`, `getBehavior`, `push`  
**Reads:** `CustomLists`, `DummyList`, `DummyNumber`, `ItemDefinitionsGET`, `NodeLength`, `NodeNeighbors`, `NodeX`, `OtherPlayers`, `PlayerMoveMaps`, `UserInfo`, `dummyMonsterNODE`  

**Engine residue:** `engine-behavior`, `engine-cast`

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
if prayersReal(5, 0) > 5 then if save.OptionsListAccount[57] < 5 then 1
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
_ = str(save.UserInfo[0])
if null != n.__cast(save.OtherPlayers[_].behaviors.getBehavior("ActorEvents_20"), z)._TargetEnemy:
    _ = str(save.UserInfo[0])
    cache.DNSM.arbAcc4 = save.MonsterDefinitionsGET[n.__cast(n.__cast(save.OtherPlayers[_].behaviors.getBehavior("ActorEvents_20"), z)._TargetEnemy.behaviors.getBehavior("ActorEvents_1"), C)._MonsterType]
else:
    cache.DNSM.arbAcc4 = save.MonsterDefinitionsGET[save.AFKtarget]
cache.DNSM.arbAcc2 = cache.DNSM.arbAcc4.Defence
if cache.DNSM.arbAcc3 != 0.444:
    cache.DNSM.arbAcc2 = cache.DNSM.arbAcc3
cache.DummyNumbersStatManager.arbAcc1 = PlayerAccTot()
    / cache.DNSM.arbAcc2
return if "Monster" == cache.DNSM.arbAcc4.Type then if cache.DummyNumbersStatManager.arbAcc1 >= 0.5 then floor(min(100
  * (0.95 * cache.DummyNumbersStatManager.arbAcc1 - 0.425), 100)) else 0
    else if cache.DummyNumbersStatManager.arbAcc1 >= 0.25 then floor(min(6
      * (cache.DummyNumbersStatManager.arbAcc1 - 0.174)
      / (cache.DummyNumbersStatManager.arbAcc1 - 0.17 + 9.04)
      * 100, 100)) else 0
```

**Uses:** `PlayerAccTot`, `__cast`, `getBehavior`  
**Reads:** `AFKtarget`, `DNSM`, `DummyNumbersStatManager`, `MonsterDefinitionsGET`, `OtherPlayers`, `UserInfo`  

**Engine residue:** `engine-behavior`, `engine-cast`

### InitializeNewAwayTime

```
"DailyRewards" in save.TimeAway or save.TimeAway.DailyRewards = 0
"BookLib" in save.TimeAway or save.TimeAway.BookLib = 0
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
return if RunCodeOfTypeXforThingY("OverkillStuffs", "3") == 1 then max(1, MainframeBonus(4))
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
if (save.save.SceneEvents_n == 1):
    for i in range(len(save.KillsLeft2Advance[floor(save.CurrentMap)])):
        if save.Lv0[1] >= save.KillsLeft2Advance[floor(save.CurrentMap)][i]:
            save.KillsLeft2Advance[floor(save.CurrentMap)][i] = 0
elif (save.save.SceneEvents_n == 4):
    for i in range(len(save.KillsLeft2Advance[floor(save.CurrentMap)])):
        if save.Lv0[4] >= save.KillsLeft2Advance[floor(save.CurrentMap)][i]:
            save.KillsLeft2Advance[floor(save.CurrentMap)][i] = 0
return 1
```

**Reads:** `CurrentMap`, `KillsLeft2Advance`, `Lv0`, `SceneEvents_n`, `save.SceneEvents_n`  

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
    * (1 + (Talent(1, 657 = CASH MONEY)
      + cache.DNSM.AlchVials.MonsterCash
      + (EtcBonus("3" = % MONEY) + (CardBonus(11 = +{% Money from Monsters) + 7 * RunCodeOfTypeXforThingY("CardLv", "w5b1") + (Talent(1, 22 = CHACHING!) + (FlurboShop(4 = Supersource Talent) + (ArcadeBonus(10 = +{% Cash from Mobs) + ArcadeBonus(11 = +{% Cash from Mobs)) + (cache.DNSM.BoxRewards["13c"] + (GuildBonuses(8 = Coin Supercharger) * (1 + floor(save.CurrentMap / 50)) + (TalentCalc(643 = COINS FOR CHARON) + (TalentCalc(644 = AMERICAN TIPPER) + (GoldFoodBonuses("MonsterCash") + Summoning("VaultUpgBonus", 17, 0) * getLOG(save.OptionsListAccount[340]) + (5 * AchieveStatus(235 = Zero G Scorin') + (10 * AchieveStatus(350 = Valley Visitor) + (20 * AchieveStatus(376 = Summoning IM) + (Summoning("VaultUpgBonus", 2, 0) + (Summoning("VaultUpgBonus", 14, 0) * Summoning("VaultKillzTotal", 4, 0) + (Summoning("VaultUpgBonus", 31, 0) * Summoning("VaultKillzTotal", 7, 0) + (save.OptionsListAccount[420] + Summoning("VaultUpgBonus", 70, 0) * Stuff2("CardsCollected", 0, 0))))))))))))))))))
      / 100)
```

**Uses:** `AchieveStatus`, `ArbitraryCode`, `ArcadeBonus`, `Breeding`, `CardBonus`, `Companions`, `Divinity`, `EtcBonus`, `FarmingStuffs`, `FlurboShop`, `GetSetBonus`, `GoldFoodBonuses`, `GuildBonuses`, `Holes`, `MainframeBonus`, `MealBonus`, `Ninja`, `ResearchStuff`, `RunCodeOfTypeXforThingY`, `Sailing`, `Stuff2`, `Summoning`, `SushiStuff`, `Talent`, `TalentCalc`, `Thingies`, `TotalStats`, `getLOG`, `getbonus2`, `prayersReal`  
**Reads:** `BundlesReceived`, `CurrentMap`, `DNSM`, `OptionsListAccount`  

### PctMPperSec

```
cache.DNSM.ManaRegen = 0
for i in range(floor(save.FoodSlotsOwned)):
    if "Blank" != save.EquipmentOrder[2][i] and save.EquipmentQuantity[2][i] != 0:
        cache.DNSM.ManaRegenM = save.ItemDefinitionsGET[str(save.EquipmentOrder[2][i])]
        if "ManaRegenBoosts" == cache.DNSM.ManaRegenM.Effect:
            cache.DNSM.ManaRegen += cache.DNSM.ManaRegenM.Amount
                * FoodBonuses(
                    cache.DNSM.ManaRegenM.Effect + "EffectBonus"
                )
return if Dungon() != -1 then (cache.DNSM.ManaRegen = 0
if save.DungItems[46] > 0:
    cache.DNSM.ManaRegen = -85
if cache.DNSM.DungeonStats.manaGodU > 1:
    0
else:
    3.8 * (1 + (CardBonus(73 = +{% Dungeon MP regen)
      + (cache.DNSM.ManaRegen + Labb("SigilBonus", "Blank", 5, 0)))
      / 100)) else (1 + (cache.DNSM.ManaRegen
      + Labb("SigilBonus", "Blank", 5, 0))
      / 100) * (1 + (Talent(1, 629 = PULSATION)
      + (Talent(2, 469 = MANA IS LIFE)
      + CardBonus(51 = +{% MP regen rate)))
      / 100)
```

**Uses:** `CardBonus`, `Dungon`, `FoodBonuses`, `Labb`, `Talent`  
**Reads:** `DNSM`, `DungItems`, `EquipmentOrder`, `EquipmentQuantity`, `FoodSlotsOwned`, `ItemDefinitionsGET`  

### PlayerMoveMapsYOU

```
save.PlayerMoveMaps[0][str(save.UserInfo[0])] = 1
save.PlayerMoveMaps[1][str(save.UserInfo[0])] = 0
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
if (save.DummyList[1] != save.UserInfo[0] and s = save.OtherPlayers
_ = str(save.DummyList[1])
_ in s):
    if null != n.__cast(
        save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z
    )._HelmetActor:
        recycleActor(n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._HelmetActor)
    if null != n.__cast(
        save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z
    )._WeaponActor:
        recycleActor(n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._WeaponActor)
    if null != n.__cast(
        save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z
    )._CapeActor:
        recycleActor(n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._CapeActor)
    if null != n.__cast(
        save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z
    )._ShirtActor:
        recycleActor(n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._ShirtActor)
    if null != n.__cast(
        save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z
    )._PetActor:
        recycleActor(n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._PetActor)
    recycleActor(save.OtherPlayers[str(save.DummyList[1])])
    _ = str(save.DummyList[1])
    if _ in save.OtherPlayers:
        deletes[_]
    for i in range(len(save.PlayerMoveMaps)):
        _ = str(save.DummyList[1])
        if _ in save.PlayerMoveMaps[i]:
            _ = str(save.DummyList[1])
            if _ in save.PlayerMoveMaps[i]:
                deletes[_]
return 1
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `DummyList`, `OtherPlayers`, `PlayerMoveMaps`, `UserInfo`  

**Engine residue:** `engine-behavior`, `engine-cast`

### ShowOffscreenPortals

```
if RunCodeOfTypeXforThingY("KillroyRoom", "0") == 0 and Thingies("ReliquariumInPosession", 0, 0) == 0 and Windwalker("CompassTempest", 0, 0) == 0 and ArcaneType("TesseractArcanist", 0, 0) == 0 and save.OptionsList[22] == 1 and save.CurrentMap != 37 and Dungon() == -1 and n.__cast(save.PixelHelperActor[7].behaviors.getBehavior("ActorEvents_340"), ma)._GenINFO[8] == -1 then 1 else 0
```

**Uses:** `ArcaneType`, `Dungon`, `RunCodeOfTypeXforThingY`, `Thingies`, `Windwalker`, `__cast`, `getBehavior`  
**Reads:** `CurrentMap`, `OptionsList`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### StatueOnyxOwned

```
if (save.OptionsListAccount[69] < 2):
    return 0
cache.DNSM.StatueOnyxOwned = 0
for i in range(len(save.StatueG)):
    if save.StatueG[i] >= 2:
        cache.DNSM.StatueOnyxOwned += 1
return cache.DNSM.StatueOnyxOwned
```

**Reads:** `DNSM`, `OptionsListAccount`, `StatueG`  

### StatueZenithOwned

```
if (save.OptionsListAccount[69] < 3):
    return 0
cache.DNSM.StatueZenithOwned = 0
for i in range(len(save.StatueG)):
    if save.StatueG[i] >= 3:
        cache.DNSM.StatueZenithOwned += 1
return cache.DNSM.StatueZenithOwned
```

**Reads:** `DNSM`, `OptionsListAccount`, `StatueG`  
