# ArbitraryCode

31 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AddChatMessage](#addchatmessage)
- [AddNewPlayer](#addnewplayer)
- [AllStat](#allstat)
- [AllStatPCT](#allstatpct)
- [AtkCooldownDEC](#atkcooldowndec)
- [CardChanceDaily](#cardchancedaily)
- [CardChanceMulti](#cardchancemulti)
- [CatchProwess](#catchprowess)
- [ChangeExistingPlayer](#changeexistingplayer)
- [ChopProwess](#chopprowess)
- [CrystalEmbiggener](#crystalembiggener)
- [CrystalSpawn](#crystalspawn)
- [CrystalSpawnCAP](#crystalspawncap)
- [FishProwess](#fishprowess)
- [FoodNOTconsume](#foodnotconsume)
- [GiantMob](#giantmob)
- [HitChancePCT](#hitchancepct)
- [InitializeNewAwayTime](#initializenewawaytime)
- [KillPerKill](#killperkill)
- [LevelReqPortals](#levelreqportals)
- [MakeNewPlayerMap](#makenewplayermap)
- [MiningProwess](#miningprowess)
- [MonsterCash](#monstercash)
- [PctMPperSec](#pctmppersec)
- [PlayerMoveMapsYOU](#playermovemapsyou)
- [QuestEXP](#questexp)
- [RemoveExistingPlayer](#removeexistingplayer)
- [ShowOffscreenPortals](#showoffscreenportals)
- [StatueOnyxOwned](#statueonyxowned)
- [StatueZenithOwned](#statuezenithowned)
- [TotalQuestsComplete](#totalquestscomplete)

---

### AddChatMessage

```python
UserInfo_entry = str(save.UserInfo[0])
if "Lava_Flame2" == save.DummyList[1]
    and FirebaseStorage.getServerVarLoad("LavaHacks") == 1:
    save.NONdummies[8] = 12
    save.UserInfo
    if save.OptionsListAccount[102] < 10:
        if "a" == save.DummyList[2]:
            r = save.OtherPlayers
            i = r[UserInfo_entry].ActorEvents_20._PlayerNode
            r = save.OtherPlayers
            CreateMonster(
                "babaMummy", i,
                r[UserInfo_entry].getXCenter() - 16
            )
            save.OptionsListAccount[102] += 1
        elif "b" == save.DummyList[2]:
            r = save.OtherPlayers
            i = r[UserInfo_entry].ActorEvents_20._PlayerNode
            r = save.OtherPlayers
            CreateMonster(
                "babayaga", i,
                r[UserInfo_entry].getXCenter() - 16
            )
        elif "c" == save.DummyList[2]:
            r = save.OtherPlayers
            i = r[UserInfo_entry].ActorEvents_20._PlayerNode
            r = save.OtherPlayers
            CreateMonster(
                "babaHour", i,
                r[UserInfo_entry].getXCenter() - 16
            )
            save.OptionsListAccount[102] += 1
        elif "d" == save.DummyList[2]:
            e = 0
            while e < 3:
                e += 1
                r = save.OtherPlayers
                i = r[UserInfo_entry].ActorEvents_20._PlayerNode
                temp = save.OtherPlayers
                CreateMonster(
                    "Crystal0", i,
                    temp[UserInfo_entry].getXCenter() - 16
                )
                r = save.OtherPlayers[UserInfo_entry].ActorEvents_20._PlayerNode
                i = save.OtherPlayers
                CreateMonster(
                    "Crystal1", r,
                    i[UserInfo_entry].getXCenter() - 16
                )
                i = save.OtherPlayers
                o = i[UserInfo_entry].ActorEvents_20._PlayerNode
                i = save.OtherPlayers
                CreateMonster(
                    "Crystal2", o,
                    i[UserInfo_entry].getXCenter() - 16
                )
            save.OptionsListAccount[102] += 1
        elif "e" == save.DummyList[2]:
            r = save.OtherPlayers
            i = r[UserInfo_entry].ActorEvents_20._PlayerNode
            r = save.OtherPlayers
            CreateMonster(
                "poopBig", i,
                r[UserInfo_entry].getXCenter() - 16
            )
        elif "f" == save.DummyList[2]:
            e = 0
            while e < 10:
                e += 1
                i = str(CustomLists.RANDOlist[5 = AddChatMessage][randomInt(0, len(CustomLists.RANDOlist[5 = AddChatMessage])
                  - 2)])
                r = save.OtherPlayers
                r = r[UserInfo_entry].ActorEvents_20._PlayerNode
                temp = save.OtherPlayers
                CreateMonster(
                    i, r,
                    temp[UserInfo_entry].getXCenter() - 16
                )
        elif "g" == save.DummyList[2]:
            e = 0
            while e < 25:
                e += 1
                i = randomInt(0, 960)
                r = save.OtherPlayers
                DropSomething("PremiumGem", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(r[UserInfo_entry].ActorEvents_20._PlayerNode)))
            save.OptionsListAccount[102] += 1
        elif "h" == save.DummyList[2]:
            e = 0
            while e < 50:
                e += 1
                i = randomInt(0, 960)
                r = save.OtherPlayers
                DropSomething("PremiumGem", 2, 0, 0, 0, 0, 0, i, randomInt(0, floor(r[UserInfo_entry].ActorEvents_20._PlayerNode)))
            save.OptionsListAccount[102] += 1
        elif "i" == save.DummyList[2]:
            r = save.OtherPlayers
            i = r[UserInfo_entry].ActorEvents_20._PlayerNode
            r = save.OtherPlayers
            CreateMonster(
                "mini3a", i,
                r[UserInfo_entry].getXCenter() - 16
            )
            save.OptionsListAccount[102] += 1
        elif "j" == save.DummyList[2]:
            r = save.OtherPlayers
            i = r[UserInfo_entry].ActorEvents_20._PlayerNode
            r = save.OtherPlayers
            CreateMonster(
                "mini4a", i,
                r[UserInfo_entry].getXCenter() - 16
            )
            save.OptionsListAccount[102] += 1
        elif "k" == save.DummyList[2]:
            save.OptionsListAccount[102] += 1
            if randomFloat() < 0.17:
                r = save.OtherPlayers
                i = r[UserInfo_entry].ActorEvents_20._PlayerNode
                r = save.OtherPlayers
                CreateMonster(
                    "babaHour", i,
                    r[UserInfo_entry].getXCenter() - 16
                )
            elif randomFloat() < 0.1:
                r = save.OtherPlayers
                i = r[UserInfo_entry].ActorEvents_20._PlayerNode
                r = save.OtherPlayers
                CreateMonster(
                    "babaMummy", i,
                    r[UserInfo_entry].getXCenter() - 16
                )
            elif randomFloat() < 0.11:
                r = save.OtherPlayers
                i = r[UserInfo_entry].ActorEvents_20._PlayerNode
                r = save.OtherPlayers
                CreateMonster(
                    "mini4a", i,
                    r[UserInfo_entry].getXCenter() - 16
                )
            elif randomFloat() < 0.23:
                r = save.OtherPlayers
                i = r[UserInfo_entry].ActorEvents_20._PlayerNode
                r = save.OtherPlayers
                CreateMonster(
                    "poopBig", i,
                    r[UserInfo_entry].getXCenter() - 16
                )
            elif randomFloat() < 0.2:
                r = save.OtherPlayers
                i = r[UserInfo_entry].ActorEvents_20._PlayerNode
                r = save.OtherPlayers
                CreateMonster(
                    "mini3a", i,
                    r[UserInfo_entry].getXCenter() - 16
                )
            elif randomFloat() < 0.35:
                r = save.OtherPlayers
                i = r[UserInfo_entry].ActorEvents_20._PlayerNode
                r = save.OtherPlayers
                CreateMonster(
                    "babayaga", i,
                    r[UserInfo_entry].getXCenter() - 16
                )
            else:
                r = save.OtherPlayers
                i = r[UserInfo_entry].ActorEvents_20._PlayerNode
                r = save.OtherPlayers
                CreateMonster(
                    "mushG", i,
                    r[UserInfo_entry].getXCenter() - 16
                )
        elif "l" == save.DummyList[2]:
            save.OptionsListAccount[102] += 1
            if save.TimeAway.GlobalTime % 200 == 1:
                i = randomInt(0, 960)
                r = save.OtherPlayers
                DropSomething("Timecandy6", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(r[UserInfo_entry].ActorEvents_20._PlayerNode)))
            elif save.TimeAway.GlobalTime % 200 < 10:
                i = randomInt(0, 960)
                r = save.OtherPlayers
                DropSomething("Timecandy5", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(r[UserInfo_entry].ActorEvents_20._PlayerNode)))
            elif save.TimeAway.GlobalTime % 200 < 30:
                i = randomInt(0, 960)
                r = save.OtherPlayers
                DropSomething("Timecandy4", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(r[UserInfo_entry].ActorEvents_20._PlayerNode)))
            elif save.TimeAway.GlobalTime % 200 < 75:
                i = randomInt(0, 960)
                r = save.OtherPlayers
                DropSomething("Timecandy3", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(r[UserInfo_entry].ActorEvents_20._PlayerNode)))
            else:
                i = randomInt(0, 960)
                r = save.OtherPlayers
                DropSomething("Timecandy2", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(r[UserInfo_entry].ActorEvents_20._PlayerNode)))
        elif "n" == save.DummyList[2]:
            save.OptionsListAccount[102] += 1
            save.Holes[11][64] = 0
            i = randomInt(0, 960)
            r = save.OtherPlayers
            DropSomething("Quest71", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(r[UserInfo_entry].ActorEvents_20._PlayerNode)))
            i = randomInt(0, 960)
            r = save.OtherPlayers
            DropSomething("Quest71", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(r[UserInfo_entry].ActorEvents_20._PlayerNode)))
            i = randomInt(0, 960)
            r = save.OtherPlayers
            DropSomething("Quest71", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(r[UserInfo_entry].ActorEvents_20._PlayerNode)))
            i = randomInt(0, 960)
            r = save.OtherPlayers
            DropSomething("Quest71", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(r[UserInfo_entry].ActorEvents_20._PlayerNode)))
        elif "p" == save.DummyList[2]:
            if save.OptionsListAccount[102] < 10:
                save.OptionsListAccount[29] = 0
            save.OptionsListAccount[102] += 11
            save.DummyText3 = "KillDialogueEarly"
            save.DummyNumber = 15
            save.DummyText2 = str(DialogueETC("Lava_Flame2", "I_just_reset_your_Event_progress!_Go_collect_50_gifts_again,_and_get_+1_Event_Plays_for_doing_so!", 480, 50))
        elif "q" == save.DummyList[2]:
            if save.OptionsListAccount[102] < 10:
                save.Research[7][2] = ResearchStuff("RollsPerDay", 0, 0)
            save.OptionsListAccount[102] += 6
            save.DummyText3 = "KillDialogueEarly"
            save.DummyNumber = 15
            save.DummyText2 = str(DialogueETC("Lava_Flame2", "I_just_reset_your_daily_Research_Observation_Attempts!_Good_luck!", 480, 50))
    elif len(str(save.DummyList[2])) == 1:
        save.DummyText3 = "KillDialogueEarly"
        save.DummyNumber = 5
        save.DummyText2 = str(DialogueETC("Lava_Flame2", "You've_already_gotten_enough_rewards_today!", 480, 50))
    if "fillerTexto" != save.DummyList[2]:
        if "m" == save.DummyList[2]:
            if "JungleGAME" != getCurrentSceneName():
                i = GameModel.get().scenes[48].getID()
                temp = 0
                o = 0
                e = 0
                if null == o:
                    o = 0
                if null == e:
                    e = 0
                r = createFadeOut(1, e << 16 | o << 8 | temp)
                temp = 0
                o = 0
                e = 0
                if null == o:
                    o = 0
                if null == e:
                    e = 0
                switchScene(
                    i, r,
                    createFadeIn(1, e << 16 | o << 8 | temp)
                )
        elif "SteamC" == save.DummyList[2]:
            save.OptionsListAccount[102] += 1
            if FirebaseStorage.isElectron() == 1:
                i = randomInt(0, 960)
                r = save.OtherPlayers
                DropSomething("Timecandy7", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(r[UserInfo_entry].ActorEvents_20._PlayerNode)))
        elif "SteamP" == save.DummyList[2]:
            save.OptionsListAccount[102] += 1
            if FirebaseStorage.isElectron() == 1:
                i = randomInt(0, 960)
                r = save.OtherPlayers
                DropSomething("EquipmentPendant18", 1, 0, 0, 0, 0, 0, i, randomInt(0, floor(r[UserInfo_entry].ActorEvents_20._PlayerNode)))
        elif "Die_Noob" == save.DummyList[2]:
            save.PlayerHP = 0
        elif save.DummyList[2] == "Ban_" + save.UserInfo[0]:
            FirebaseStorage.cleanMarkedFiles(true)
            save.OptionsListAccount[26] = 4
            i = GameModel.get().scenes[15].getID()
            temp = 0
            o = 0
            e = 0
            if null == o:
                o = 0
            if null == e:
                e = 0
            r = createFadeOut(1, e << 16 | o << 8 | temp)
            temp = 0
            o = 0
            e = 0
            if null == o:
                o = 0
            if null == e:
                e = 0
            switchScene(
                i, r,
                createFadeIn(1, e << 16 | o << 8 | temp)
            )
        elif save.DummyList[2] == "Kick_" + save.UserInfo[0]:
            i = GameModel.get().scenes[15].getID()
            temp = 0
            o = 0
            e = 0
            if null == o:
                o = 0
            if null == e:
                e = 0
            r = createFadeOut(1, e << 16 | o << 8 | temp)
            temp = 0
            o = 0
            e = 0
            if null == o:
                o = 0
            if null == e:
                e = 0
            switchScene(
                i, r,
                createFadeIn(1, e << 16 | o << 8 | temp)
            )
r = save.OtherPlayers
if str(save.DummyList[1]) in save.OtherPlayers:
    r = save.OtherPlayers
    if r[str(save.DummyList[1])].ActorEvents_20._ChatTextLAST != save.DummyList[2]:
        r = save.OtherPlayers
        i = r[str(save.DummyList[1])]
        i.ActorEvents_20._ChatText = str(save.DummyList[2])
        r = save.OtherPlayers
        i = r[str(save.DummyList[1])]
        i.ActorEvents_20._ChatTextLAST = str(save.DummyList[2])
        FriendsListREALz(
            "Map",
            str(save.DummyList[1]),
            str(save.DummyList[2])
        )
return 1
```

**Uses:** `CreateMonster`, `DialogueETC`, `DropSomething`, `FriendsListREALz`, `ResearchStuff`, `getID`, `getXCenter`  
**Reads:** `CustomLists`, `DummyList`, `DummyNumber`, `DummyText2`, `DummyText3`, `Holes`, `NONdummies`, `OptionsListAccount`, `OtherPlayers`, `PlayerHP`, `Research`, `TimeAway`, `UserInfo`  

**Engine residue:** `uncounted-loop`

### AddNewPlayer

```python
save.DummyText = str(save.DummyList[1])
if save.DummyText != save.UserInfo[0]:
    r = save.OtherPlayers
    o = str(save.DummyList[1])
    if o not in save.OtherPlayers:
        save.dummyMonsterNODE = save.DummyList[2].moveData.destinationNode
        if not (save.dummyMonsterNODE >= 0
            and save.dummyMonsterNODE <= round(len(save.NodeNeighbors) - 1)):
            save.dummyMonsterNODE = 0
        r = save.PlayerMoveMaps[2]
        o = save.DummyText
        r[o] = save.dummyMonsterNODE
        r = save.PlayerMoveMaps[0]
        r[save.DummyText] = 1
        r = save.PlayerMoveMaps[1]
        r[save.DummyText] = 0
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
        r = save.OtherPlayers
        o = save.DummyText
        r[o] = getLastCreatedActor()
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

### AllStat

```python
floor(
    cache.DNSM.BoxRewards["20a"]
    + MealBonus("Stat")
    + GuildBonuses(1 = Stat Runes)
)
```

**Uses:** `GuildBonuses`, `MealBonus`  
**Reads:** `DNSM`  

### AllStatPCT

```python
0.1
    * floor(
        10
        * (
            cache.DNSM.AlchVials.AllStatPCT
            + 15 * Companions(0 = King Doot) * Holes("CosmoBonusQTY", 2, 0)
            + MainframeBonus(104)
            + StampBonus("AllStatPct")
            + CardBonus(82 = +{% All Stat)
            + Summoning("WinBonus", 18, 0)
            + cache.DNSM.FamBonusQTYs[72]
            + Sailing("ArtifactBonus", 28, 0)
            + GoldFoodBonuses("AllStatz")
            + AchieveStatus(309 = Seaworthy Captain)
            + min(
                15,
                getLOG(save.OptionsListAccount[172])
                * Talent(1, 653 = DUMMY THICC STATS)
            )
            + AchieveStatus(362 = Science Post Doc)
            + 10 * floor((98 + save.OptionsListAccount[232]) / 100)
            + FarmingStuffs("LankRankUpgBonus", 19, 0)
            + Summoning("VotingBonusz", 2, 0)
            + GetSetBonus("MARBIGLASS_SET", "Bonus", 0, 0)
        )
    )
```

**Uses:** `AchieveStatus`, `CardBonus`, `Companions`, `FarmingStuffs`, `GetSetBonus`, `GoldFoodBonuses`, `Holes`, `MainframeBonus`, `Sailing`, `StampBonus`, `Summoning`, `Talent`, `getLOG`  
**Reads:** `DNSM`, `OptionsListAccount`  

### AtkCooldownDEC

```python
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

```python
cache.DNSM.CCdal3DN = 0
if null != save.AFKtarget:
    r = CustomMaps.MonsterDrops
    if save.AFKtarget in CustomMaps.MonsterDrops:
        e = 0
        r = CustomMaps.MonsterDrops
        i = r[save.AFKtarget]
        while e < len(i):
            r = i[e]
            e += 1
            if "Cards" in str(r[0]):
                cache.DNSM.CCdal3DN = r[1]
                break
return cache.DNSM.CCdal3DN
```

**Reads:** `AFKtarget`, `CustomMaps`, `DNSM`  

**Engine residue:** `uncounted-loop`

### CardChanceMulti

```python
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

### CatchProwess

```python
cache.DNSM.BoxRewards.CatchProw / 100 * 0.1
    / (
        cache.DNSM.BoxRewards.CatchProw / 100 + 10
    ) + cache.DNSM.ProwessALL
```

**Reads:** `DNSM`  

### ChangeExistingPlayer

```python
if save.DummyList[1] != save.UserInfo[0]:
    r = save.OtherPlayers
    o = str(save.DummyList[1])
    if o in save.OtherPlayers:
        save.dummyMonsterNODE = save.DummyList[2].moveData.destinationNode
        if not (save.dummyMonsterNODE >= 0
            and save.dummyMonsterNODE <= round(len(save.NodeNeighbors) - 1)):
            save.dummyMonsterNODE = 0
        r = save.DummyList[2]
        if "moveData" in save.DummyList[2]:
            r = save.DummyList[2].moveData
            i = "destinationNode" in save.DummyList[2].moveData
        else:
            i = false
        if i:
            r = save.PlayerMoveMaps[2]
            o = str(save.DummyList[1])
            r[o] = save.dummyMonsterNODE
        r = save.DummyList[2]
        if "moveData" in save.DummyList[2]:
            r = save.DummyList[2].moveData
            i = "destinationX" in save.DummyList[2].moveData
        else:
            i = false
        if i:
            r = save.OtherPlayers
            i = r[str(save.DummyList[1])]
            r = save.NodeX[floor(save.dummyMonsterNODE)]
            i.ActorEvents_20._MouseClickX = max(
                r,
                min(
                    save.DummyList[2].moveData.destinationX,
                    save.NodeLength[floor(save.dummyMonsterNODE)]
                )
            )
        r = save.DummyList[2]
        if "displayData" in save.DummyList[2]:
            r = save.DummyList[2].displayData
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
                    save.DummyNumber = index
                    for index2 in range(len(save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)])):
                        r = save.ItemDefinitionsGET
                        if str(save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][index2]) in save.ItemDefinitionsGET:
                            if "Lava_Flame2" != save.DummyList[1]
                                and save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][index2] in CustomLists.RANDOlist[64 = ChangeExistingPlayer]:
                                save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][index2] = "Blank"
                        else:
                            save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][index2] = "Blank"
                r = save.OtherPlayers
                i = r[str(save.DummyList[1])]
                i.ActorEvents_20._PlayerEquipmentOrder = save.DummyList[2].displayData.PlayerEquipmentOrder
            r = save.DummyList[2].displayData
            if "P0" in save.DummyList[2].displayData
                and save.DummyList[1] != save.UserInfo[0]:
                r = save.OtherPlayers
                r[str(save.DummyList[1])].ActorEvents_20._Pinfo[0] = save.DummyList[2].displayData.P0
            r = save.DummyList[2].displayData
            if "GN" in save.DummyList[2].displayData:
                r = save.DummyList[2].displayData
                i = "Gi" in save.DummyList[2].displayData
            else:
                i = false
            if i:
                if null != save.DummyList[2].displayData.GN:
                    r = save.OtherPlayers
                    r[str(save.DummyList[1])].ActorEvents_20._Pinfo[2] = save.DummyList[2].displayData.GN
                    r = save.OtherPlayers
                    r[str(save.DummyList[1])].ActorEvents_20._Pinfo[3] = save.DummyList[2].displayData.Gi
                else:
                    r = save.OtherPlayers
                    r[str(save.DummyList[1])].ActorEvents_20._Pinfo[2] = ""
                    r = save.OtherPlayers
                    r[str(save.DummyList[1])].ActorEvents_20._Pinfo[3] = 0
            r = save.DummyList[2].displayData
            if "SAWLFstats" in save.DummyList[2].displayData:
                if save.DummyList[2].displayData.SAWLFstats[5] > 0:
                    r = save.OtherPlayers
                    r[str(save.DummyList[1])].ActorEvents_20._Pinfo[1][5] = round(max(1, min(50, save.DummyList[2].displayData.SAWLFstats[5])))
                else:
                    r = save.OtherPlayers
                    r[str(save.DummyList[1])].ActorEvents_20._Pinfo[1][5] = 1
return 1
```

**Uses:** `push`  
**Reads:** `CustomLists`, `DummyList`, `DummyNumber`, `ItemDefinitionsGET`, `NodeLength`, `NodeNeighbors`, `NodeX`, `OtherPlayers`, `PlayerMoveMaps`, `UserInfo`, `dummyMonsterNODE`  

### ChopProwess

```python
cache.DNSM.BoxRewards.ChopProw / 100 * 0.1
    / (
        cache.DNSM.BoxRewards.ChopProw / 100 + 10
    ) + cache.DNSM.ProwessALL
```

**Reads:** `DNSM`  

### CrystalEmbiggener

```python
max(
    1,
    ArbitraryCode("CrystalSpawn")
    / ArbitraryCode("CrystalSpawnCAP")
)
```

**Uses:** `ArbitraryCode`  

**Follows on to:** [CrystalSpawnCAP](#crystalspawncap), [CrystalSpawn](#crystalspawn)

### CrystalSpawn

```python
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
            + JellyOperation("RoG_BonusQTY", 8, 0)
        ) / 100
    )
    * (1 + Talent(1, 619 = CRYSTALS 4 DAYYS) / 100)
    * (1 + StampBonus("CrySpawn") / 100)
    * (1 + CardBonus(14 = +{% Crystal Mob Spawn Chance) / 100)
) / 2000
```

**Uses:** `CardBonus`, `Companions`, `JellyOperation`, `Shrine`, `StampBonus`, `Summoning`, `Talent`  
**Reads:** `DNSM`  

### CrystalSpawnCAP

```python
0.1
```

### FishProwess

```python
cache.DNSM.BoxRewards.FishProw / 100 * 0.1
    / (
        cache.DNSM.BoxRewards.FishProw / 100 + 10
    ) + cache.DNSM.ProwessALL
```

**Reads:** `DNSM`  

### FoodNOTconsume

```python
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

```python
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

```python
r = save.OtherPlayers
o = str(save.UserInfo[0])
if null != r[o].ActorEvents_20._TargetEnemy:
    r = cache.DNSM
    temp = save.MonsterDefinitionsGET
    o = str(save.UserInfo[0])
    r.arbAcc4 = temp[save.OtherPlayers[o].ActorEvents_20._TargetEnemy.ActorEvents_1._MonsterType]
else:
    r = cache.DNSM
    temp = save.MonsterDefinitionsGET
    r.arbAcc4 = temp[save.AFKtarget]
r = cache.DNSM
r.arbAcc2 = cache.DNSM.arbAcc4.Defence
if cache.DNSM.arbAcc3 != 0.444:
    r = cache.DNSM
    r.arbAcc2 = cache.DNSM.arbAcc3
r = cache.DNSM
r.arbAcc1 = PlayerAccTot()
    / cache.DNSM.arbAcc2
if "Monster" == cache.DNSM.arbAcc4.Type:
    return if cache.DNSM.arbAcc1 >= 0.5
        then floor(min(100 * (0.95 * cache.DNSM.arbAcc1 - 0.425), 100)) else 0
elif cache.DNSM.arbAcc1 >= 0.25:
    return floor(min(6 * (cache.DNSM.arbAcc1 - 0.174)
      / (cache.DNSM.arbAcc1 - 0.17 + 9.04)
      * 100, 100))
else:
    return 0
```

**Uses:** `PlayerAccTot`  
**Reads:** `AFKtarget`, `DNSM`, `DummyNumbersStatManager`, `MonsterDefinitionsGET`, `OtherPlayers`, `UserInfo`  

### InitializeNewAwayTime

```python
if "DailyRewards" not in save.TimeAway:
    save.TimeAway.DailyRewards = 0
if "BookLib" not in save.TimeAway:
    save.TimeAway.BookLib = 0
return 1
```

**Reads:** `TimeAway`  

### KillPerKill

```python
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

**Follows on to:** [AGI](TotalStats.md#agi), [STR](TotalStats.md#str), [WIS](TotalStats.md#wis)

**Engine residue:** `index-search`

### LevelReqPortals

```python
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

```python
save.OtherPlayers = new StringMap()
return 1
```

**Reads:** `OtherPlayers`  

### MiningProwess

```python
if str(save.CurrentMap) in "3 25 33 34 35 44 45".split(" ") then -0.17
    else cache.DNSM.BoxRewards.MinProw / 100 * 0.1
    / (
        cache.DNSM.BoxRewards.MinProw / 100 + 10
    ) + cache.DNSM.ProwessALL
```

**Uses:** `split`  
**Reads:** `CurrentMap`, `DNSM`  

### MonsterCash

```python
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
        + Thingies("FriendBonusStatz", 5, 0) / 100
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

**Follows on to:** [AGI](TotalStats.md#agi), [STR](TotalStats.md#str), [WIS](TotalStats.md#wis)

### PctMPperSec

```python
cache.DNSM.ManaRegen = 0
for s in range(floor(save.FoodSlotsOwned)):
    if "Blank" != save.EquipmentOrder[2][s] and save.EquipmentQuantity[2][s] != 0:
        cache.DNSM.ManaRegenM = save.ItemDefinitionsGET[str(save.EquipmentOrder[2][s])]
        if "ManaRegenBoosts" == cache.DNSM.ManaRegenM.Effect:
            s = cache.DNSM
            s.ManaRegen = cache.DNSM.ManaRegen + cache.DNSM.ManaRegenM.Amount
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

```python
r = save.PlayerMoveMaps[0]
r[str(save.UserInfo[0])] = 1
r = save.PlayerMoveMaps[1]
r[str(save.UserInfo[0])] = 0
return 1
```

**Reads:** `PlayerMoveMaps`, `UserInfo`  

### QuestEXP

```python
1 + StampBonus("QuestExp") / 100
```

**Uses:** `StampBonus`  

### RemoveExistingPlayer

```python
DummyList_entry = str(save.DummyList[1])
if save.DummyList[1] != save.UserInfo[0]:
    r = save.OtherPlayers
    o = DummyList_entry
    if o in save.OtherPlayers:
        r = save.OtherPlayers
        if null != r[DummyList_entry].ActorEvents_20._HelmetActor:
            r = save.OtherPlayers
            recycleActor(r[DummyList_entry].ActorEvents_20._HelmetActor)
        r = save.OtherPlayers
        if null != r[DummyList_entry].ActorEvents_20._WeaponActor:
            r = save.OtherPlayers
            recycleActor(r[DummyList_entry].ActorEvents_20._WeaponActor)
        r = save.OtherPlayers
        if null != r[DummyList_entry].ActorEvents_20._CapeActor:
            r = save.OtherPlayers
            recycleActor(r[DummyList_entry].ActorEvents_20._CapeActor)
        r = save.OtherPlayers
        if null != r[DummyList_entry].ActorEvents_20._ShirtActor:
            r = save.OtherPlayers
            recycleActor(r[DummyList_entry].ActorEvents_20._ShirtActor)
        r = save.OtherPlayers
        if null != r[DummyList_entry].ActorEvents_20._PetActor:
            r = save.OtherPlayers
            recycleActor(r[DummyList_entry].ActorEvents_20._PetActor)
        r = save.OtherPlayers
        recycleActor(r[DummyList_entry])
        r = save.OtherPlayers
        o = DummyList_entry
        if o in save.OtherPlayers:
            deleter[o]
        for index in range(len(save.PlayerMoveMaps)):
            r = save.PlayerMoveMaps[index]
            o = DummyList_entry
            if o in save.PlayerMoveMaps[index]:
                o = DummyList_entry
                r = save.PlayerMoveMaps[index]
                if o in save.PlayerMoveMaps[index]:
                    deleter[o]
return 1
```

**Reads:** `DummyList`, `OtherPlayers`, `PlayerMoveMaps`, `UserInfo`  

### ShowOffscreenPortals

```python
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

```python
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

```python
if save.OptionsListAccount[69] < 3:
    return 0
cache.DNSM.StatueZenithOwned = 0
for index in range(len(save.StatueG)):
    if save.StatueG[index] >= 3:
        cache.DNSM.StatueZenithOwned += 1
return cache.DNSM.StatueZenithOwned
```

**Reads:** `DNSM`, `OptionsListAccount`, `StatueG`  

### TotalQuestsComplete

```python
if cache.DNSM.TomeQTY is set
    then cache.DNSM.TomeQTY[4]
    else if null != save.PixelHelperActor[1].ActorEvents_116._GeneralINFO
    then len(save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[12]) else 0
```

**Reads:** `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`
