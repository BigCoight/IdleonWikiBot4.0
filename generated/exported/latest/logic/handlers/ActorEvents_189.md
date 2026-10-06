# ActorEvents_189

3 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customBlock_5sec](#_customblock_5sec)
- [_customBlock_DropSomething](#_customblock_dropsomething)
- [_customBlock_Teleport](#_customblock_teleport)

---

### _customBlock_5sec

**Tables:** `DeathNoteMobs[*]`, `DeathNoteMobs[*][*]`, `MapAFKtarget`, `MapDetails[*][0][0]`

```python
if save.MenuType2 == 6:
    for index in range(floor(save.ChestSlotsOwned)): # walks save.ChestOrder[0..floor(save.ChestSlotsOwned) - 1], save.ChestQuantity[0..floor(save.ChestSlotsOwned) - 1]
        ChestOrder_entry = save.ChestOrder[index]
        ChestQuantity_entry = save.ChestQuantity[index]
        if "Copper" == ChestOrder_entry and ChestQuantity_entry == 500:
            Reg_ach_add_status(6, 1)
        elif "OakTree" == ChestOrder_entry and ChestQuantity_entry == 1500:
            Reg_ach_add_status(8, 1)
        elif "Iron" == ChestOrder_entry and ChestQuantity_entry == 2000:
            Reg_ach_add_status(16, 1)
        elif "TreeInterior1" == ChestOrder_entry and ChestQuantity_entry == 20000:
            Reg_ach_add_status(22, 1)
        elif "ForestTree" == ChestOrder_entry and ChestQuantity_entry == 20000:
            Reg_ach_add_status(23, 1)
        elif "Gold" == ChestOrder_entry and ChestQuantity_entry == 30000:
            Reg_ach_add_status(26, 1)
        elif "Plat" == ChestOrder_entry and ChestQuantity_entry == 200000:
            Reg_ach_add_status(34, 1)
        elif "StumpTree" == ChestOrder_entry and ChestQuantity_entry == 500000:
            Reg_ach_add_status(42, 1)
        elif "Void" == ChestOrder_entry and ChestQuantity_entry == 1000000:
            Reg_ach_add_status(45, 1)
        elif "Fish1" == ChestOrder_entry and ChestQuantity_entry == 1500:
            Reg_ach_add_status(77, 1)
        elif "Fish3" == ChestOrder_entry and ChestQuantity_entry == 6000:
            Reg_ach_add_status(101, 1)
        elif "Fish4" == ChestOrder_entry and ChestQuantity_entry == 100000:
            Reg_ach_add_status(111, 1)
        elif "Bug1" == ChestOrder_entry and ChestQuantity_entry == 2500:
            Reg_ach_add_status(78, 1)
        elif "Bug3" == ChestOrder_entry and ChestQuantity_entry == 50000:
            Reg_ach_add_status(102, 1)
        elif "Bug4" == ChestOrder_entry and ChestQuantity_entry == 1000000:
            Reg_ach_add_status(113, 1)
        elif "DesertA1b" == ChestOrder_entry and ChestQuantity_entry == 15:
            Reg_ach_add_status(79, 1)
        elif "Critter1" == ChestOrder_entry and ChestQuantity_entry == 250:
            Reg_ach_add_status(143, 1)
        elif "Soul1" == ChestOrder_entry and ChestQuantity_entry == 1000:
            Reg_ach_add_status(144, 1)
        elif "Soul2" == ChestOrder_entry and ChestQuantity_entry == 10000:
            Reg_ach_add_status(159, 1)
        elif "Critter4" == ChestOrder_entry and ChestQuantity_entry == 60000:
            Reg_ach_add_status(162, 1)
        elif "Soul3" == ChestOrder_entry and ChestQuantity_entry == 250000:
            Reg_ach_add_status(176, 1)
        elif "Critter9" == ChestOrder_entry and ChestQuantity_entry == 1000000:
            Reg_ach_add_status(179, 1)
        elif "SnowC4a" == ChestOrder_entry and ChestQuantity_entry == 500:
            Reg_ach_add_status(180, 1)
        elif "GalaxyA2" == ChestOrder_entry and ChestQuantity_entry == 75000:
            Reg_ach_add_status(211, 1)
        elif "GalaxyB1" == ChestOrder_entry and ChestQuantity_entry == 800000:
            Reg_ach_add_status(212, 1)
        elif "GalaxyC2" == ChestOrder_entry and ChestQuantity_entry == 10000000:
            Reg_ach_add_status(213, 1)
        elif "Tree9" == ChestOrder_entry and ChestQuantity_entry == 200000:
            Reg_ach_add_status(280, 1)
        elif "LavaB3" == ChestOrder_entry and ChestQuantity_entry == 5000000:
            Reg_ach_add_status(281, 1)
        elif "LavaC2" == ChestOrder_entry and ChestQuantity_entry == 100000000:
            Reg_ach_add_status(282, 1)
        elif "Bug12" == ChestOrder_entry and ChestQuantity_entry == 250000:
            Reg_ach_add_status(351, 1)
        elif "Tree13" == ChestOrder_entry and ChestQuantity_entry == 5000000:
            Reg_ach_add_status(352, 1)
        elif "SpiD3" == ChestOrder_entry and ChestQuantity_entry == 100000000:
            Reg_ach_add_status(353, 1)
        elif "SpiB2b" == ChestOrder_entry and ChestQuantity_entry == 1337:
            Reg_ach_add_status(354, 1)
elif save.MenuType2 == 28:
    if WorkbenchStuff("CogBuildClaims", 1, 0) >= 4:
        Reg_ach_add_status(146, 1)
    if WorkbenchStuff("CogBuildClaims", 0, 0) >= 16:
        Reg_ach_add_status(171, 1)
    cache.DNSM["5secDN"] = 0
    cache.DNSM["5secDN2"] = 0
    cache.DNSM["5secDN3"] = 0
    for i in range(96):
        if "Cog0" in str(save.CogOrder[i]):
            n = cache.DNSM
            n["5secDN"] = cache.DNSM["5secDN"] + 1
        elif "Cog1" in str(save.CogOrder[i]):
            r = cache.DNSM
            r["5secDN2"] = cache.DNSM["5secDN2"] + 1
        elif "Cog3" in str(save.CogOrder[i]):
            i = cache.DNSM
            i["5secDN3"] = cache.DNSM["5secDN3"] + 1
    if cache.DNSM["5secDN"] >= 20:
        Reg_ach_add_status(153, 1)
    if cache.DNSM["5secDN2"] >= 40:
        Reg_ach_add_status(163, 1)
    if cache.DNSM["5secDN3"] >= 78:
        Reg_ach_add_status(173, 1)
    cache.DNSM["5secDN"] = 0
    for i in range(27): # walks save.TowerInfo[0..26]
        n = cache.DNSM
        n["5secDN"] = cache.DNSM["5secDN"] + max(save.TowerInfo[i], 0)
    if cache.DNSM["5secDN"] >= 50:
        Reg_ach_add_status(154, 1)
    if cache.DNSM["5secDN"] >= 250:
        Reg_ach_add_status(155, 1)
    if cache.DNSM["5secDN"] >= 900:
        Reg_ach_add_status(170, 1)
elif save.MenuType2 == 34:
    save.DummyNumber2 = 0
    cache.DNSM["5secDN2"] = 0
    for index2 in range(3):
        cache.DNSM["5secDN3"] = 1
        cache.DNSM["5secDN"] = index2
        for index3 in range(len(CustomLists.DeathNoteMobs[floor(cache.DNSM["5secDN"])])):
            s = CustomLists.MapAFKtarget.indexOf(CustomLists.DeathNoteMobs[floor(cache.DNSM["5secDN"])][index3])
            save.DummyNumber3 = s
            save.DummyNumber4 = 0
            if save.DummyNumber3 >= 0:
                save.DummyNumber4 = CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                  - save.KillsLeft2Advance[floor(save.DummyNumber3)][0]
                n = save.PlayerDATABASE
                s = keys(n)
                temp = len(s)
                o = 0
                while o < temp:
                    n = s[o++]
                    if save.UserInfo[0] != n:
                        save.DummyNumber4 += (
                            CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                            - save.PlayerDATABASE[str(n)].KillsLeft2Advance[floor(save.DummyNumber3)][0]
                        )
            if WorkbenchStuff("DeathNoteRank", save.DummyNumber4, 0) >= 5:
                n = cache.DNSM
                n["5secDN2"] = cache.DNSM["5secDN2"] + 1
            if WorkbenchStuff("DeathNoteRank", save.DummyNumber4, 0) >= round(2 + 2 * cache.DNSM["5secDN"]):
                if index3 == round(len(CustomLists.DeathNoteMobs[floor(cache.DNSM["5secDN"])]) - 1)
                    and cache.DNSM["5secDN3"] == 1:
                    if cache.DNSM["5secDN"] == 0:
                        Reg_ach_add_status(147, 1)
                    elif cache.DNSM["5secDN"] == 1:
                        Reg_ach_add_status(158, 1)
                    elif cache.DNSM["5secDN"] == 2:
                        Reg_ach_add_status(168, 1)
            else:
                cache.DNSM["5secDN3"] = 0
    if save.QuestComplete.Nebulyte1 == 0:
        save.QuestStatus.Nebulyte1[0] = cache.DNSM["5secDN2"]
        save.QuestStatus.Nebulyte1[1] = 1
elif save.MenuType2 == 26:
    if save.Refinery[4][1] >= 1:
        Reg_ach_add_status(150, 1)
    if save.Refinery[5][1] >= 3:
        Reg_ach_add_status(166, 1)
    if save.Refinery[3][1] >= 10:
        Reg_ach_add_status(169, 1)
elif save.MenuType2 == 27:
    cache.DNSM["5secDN"] = 0
    for index4 in range(24): # walks save.PrayersUnlocked[0..23]
        if save.PrayersUnlocked[index4] > 0.5:
            n = cache.DNSM
            n["5secDN"] = cache.DNSM["5secDN"] + 1
    if cache.DNSM["5secDN"] > 3.5:
        Reg_ach_add_status(151, 1)
elif save.MenuType == 1:
    if "EquipmentHats17" == save.EquipmentOrder[0][0]
        and "EquipmentShirts11" == save.EquipmentOrder[0][2]:
        Reg_ach_add_status(10, 1)
    elif "EquipmentHats18" == save.EquipmentOrder[0][0]
        and "EquipmentShirts12" == save.EquipmentOrder[0][2]
        and "EquipmentPants3" == save.EquipmentOrder[0][4]:
        n = save.ItemDefinitionsGET
        if "iron" in str(n[str(save.EquipmentOrder[1][0])].displayName).toLowerCase():
            Reg_ach_add_status(21, 1)
        n = save.ItemDefinitionsGET
        if "iron" in str(n[str(save.EquipmentOrder[1][1])].displayName).toLowerCase():
            Reg_ach_add_status(21, 1)
        n = save.ItemDefinitionsGET
        if "iron" in str(n[str(save.EquipmentOrder[1][2])].displayName).toLowerCase():
            Reg_ach_add_status(21, 1)
        n = save.ItemDefinitionsGET
        if "iron" in str(n[str(save.EquipmentOrder[1][3])].displayName).toLowerCase():
            Reg_ach_add_status(21, 1)
    elif "EquipmentHats28" != save.EquipmentOrder[0][0]
        or "EquipmentShirts13" != save.EquipmentOrder[0][2]
        or "EquipmentPants4" != save.EquipmentOrder[0][4]
        or "EquipmentShoes3" != save.EquipmentOrder[0][6]
        or "EquipmentRings11" != save.EquipmentOrder[0][5]
        and "EquipmentRings11" != save.EquipmentOrder[0][7]:
        if "EquipmentHats22" == save.EquipmentOrder[0][0]
            and "EquipmentShirts18" == save.EquipmentOrder[0][2]
            and "EquipmentPants17" == save.EquipmentOrder[0][4]
            and "EquipmentShoes20" == save.EquipmentOrder[0][6]:
            Reg_ach_add_status(41, 1)
        elif "EquipmentHats52" != save.EquipmentOrder[0][0]
            or "EquipmentShirts26" != save.EquipmentOrder[0][2]
            or "EquipmentPants20" != save.EquipmentOrder[0][4]
            or "EquipmentShoes21" != save.EquipmentOrder[0][6]
            or "ObolEfauntA" not in save.ObolEquippedOrder[0]
            and "ObolEfauntA" not in save.ObolEquippedOrder[1]:
            if "Trophy6" == save.EquipmentOrder[0][10]:
                if "Trophy6" in save.InventoryOrder:
                    Reg_ach_add_status(44, 3)
            elif "Trophy11" == save.EquipmentOrder[0][10]
                and "Trophy11" in save.InventoryOrder:
                Reg_ach_add_status(109, 3)
        else:
            Reg_ach_add_status(114, 1)
    else:
        cache.DNSM["5secDN"] = 0
        for index5 in range(5):
            n = save.ItemDefinitionsGET
            if "gold" in str(n[str(save.EquipmentOrder[1][index5])].displayName).toLowerCase():
                r = cache.DNSM
                r["5secDN"] = cache.DNSM["5secDN"] + 1
        if cache.DNSM["5secDN"] >= 2:
            Reg_ach_add_status(40, 1)
elif save.MenuType2 == 21:
    cache.DNSM["5secDN"] = 0
    cache.DNSM["5secDN2"] = 0
    cache.DNSM["5secDN3"] = 0
    for i in range(len(save.CauldronInfo[4])):
        if save.CauldronInfo[4][i] >= 4:
            n = cache.DNSM
            n["5secDN"] = cache.DNSM["5secDN"] + 1
        if save.CauldronInfo[4][i] >= 7:
            r = cache.DNSM
            r["5secDN2"] = cache.DNSM["5secDN2"] + 1
        if save.CauldronInfo[4][i] >= 9:
            i = cache.DNSM
            i["5secDN3"] = cache.DNSM["5secDN3"] + 1
    if cache.DNSM["5secDN"] >= 3:
        Reg_ach_add_status(81, 1)
    if cache.DNSM["5secDN2"] >= 6:
        Reg_ach_add_status(96, 1)
    if cache.DNSM["5secDN3"] >= 10:
        Reg_ach_add_status(112, 1)
    if save.CauldronInfo[4][20] >= 1:
        Reg_ach_add_status(116, 1)
elif save.MenuType2 == 5:
    cache.DNSM["5secDN"] = 0
    cache.DNSM["5secDN2"] = 0
    for i in range(len(save.ObolEquippedOrder[0])):
        if "Silver" in str(save.ObolEquippedOrder[0][i]):
            n = cache.DNSM
            n["5secDN"] = cache.DNSM["5secDN"] + 1
        if "Gold" in str(save.ObolEquippedOrder[0][i]):
            r = cache.DNSM
            r["5secDN2"] = cache.DNSM["5secDN2"] + 1
    for i in range(len(save.ObolEquippedOrder[1])):
        if "Silver" in str(save.ObolEquippedOrder[1][i]):
            n = cache.DNSM
            n["5secDN"] = cache.DNSM["5secDN"] + 1
        if "Gold" in str(save.ObolEquippedOrder[1][i]):
            r = cache.DNSM
            r["5secDN2"] = cache.DNSM["5secDN2"] + 1
    if cache.DNSM["5secDN"] >= 10:
        Reg_ach_add_status(83, 1)
    if cache.DNSM["5secDN2"] >= 15:
        Reg_ach_add_status(99, 1)
```

**Uses:** `Reg_ach_add_status`, `WorkbenchStuff`, `indexOf`, `toLowerCase`  
**Reads:** `CauldronInfo`, `ChestOrder`, `ChestQuantity`, `ChestSlotsOwned`, `CogOrder`, `CustomLists`, `DNSM`, `DummyNumber2`, `DummyNumber3`, `DummyNumber4`, `EquipmentOrder`, `InventoryOrder`, `ItemDefinitionsGET`, `KillsLeft2Advance`, `MenuType`, `MenuType2`, `ObolEquippedOrder`, `PlayerDATABASE`, `PrayersUnlocked`, `QuestComplete`, `QuestStatus`, `Refinery`, `TowerInfo`, `UserInfo`  

### _customBlock_DropSomething

**Inputs:** `e`, `t`, `i`, `n`, `s`, `r`, `_`, `o`, `m`

**Tables:** `TalentOrder[*]`

```python
save.dummyDisplayPopup = e
if t > 2000000000
    and (e.indexOf("Bone") == 0 or e.indexOf("Dust") == 0 or e.indexOf("Tach") == 0)
    and len(e) == 5:
    save.DummyNumber = t
else:
    save.DummyNumber = round(min(2000000000, t))
save.DummyNumber2 = i
save.DummyList2 = save.dummyActor.slice()
save.dummyActor = []
save.dummyActor.push(n)
save.dummyActor.push(s)
save.dummyActor.push(m)
save.dummyActor.push(temp)
if "TalentBook" in save.dummyDisplayPopup:
    save.DummyNumber2 = str(save.DummyNumber).substring(floor(str(save.DummyNumber).charAt(0)
      + 1), len(str(save.DummyNumber))
      + 1)
    save.DummyNumber = CustomLists.TalentOrder[floor(str(save.DummyNumber).substring(1, floor(str(save.DummyNumber).charAt(0)
      + 1)))]
createRecycledActor(
    getActorType(44), o,
    save.NodeY[floor(m)] - 36, 0
)
save.dummyActor = save.DummyList2
```

**Uses:** `charAt`, `indexOf`, `push`, `slice`, `substring`  
**Reads:** `CustomLists`, `DummyList2`, `DummyNumber`, `DummyNumber2`, `NodeY`, `dummyActor`, `dummyDisplayPopup`  

### _customBlock_Teleport

**Inputs:** `e`

**Tables:** `MapName[*]`, `RiftStuff[6][*]`

```python
UserInfo_entry = str(save.UserInfo[0])
if save.QuestComplete.Picnic_Stowaway7 == 0:
    save.QuestStatus.Picnic_Stowaway7[2] = 0
if not isTransitioning():
    if e == -99 or e == -991 or e == -992:
        t = save.OtherPlayers
        s = t[UserInfo_entry]
        t = save.OtherPlayers
        r = t[UserInfo_entry].getX()
        s.ActorEvents_20._MouseClickX = r + 55
        t = save.PlayerMoveMaps[2]
        i = UserInfo_entry
        s = save.OtherPlayers
        r = UserInfo_entry
        s = s[r].ActorEvents_20._PlayerNode
        t[i] = s
        if e == -99 or e == -991:
            s = GameModel.get().scenes[3].getID()
            i = 33
            t = 36
            r = createFadeOut(1.5, 7 << 16 | t << 8 | i)
            i = 34
            t = 34
            if null == t:
                t = 0
            switchScene(
                s, r,
                createFadeIn(1.5, 7 << 16 | t << 8 | i)
            )
        elif e == -992:
            s = GameModel.get().scenes[3].getID()
            i = 45
            t = 25
            r = createFadeOut(2, 43 << 16 | t << 8 | i)
            i = 45
            t = 22
            switchScene(
                s, r,
                createFadeIn(1.5, 41 << 16 | t << 8 | i)
            )
    else:
        save.NONdummies[66] = 0
        if not (GetBuffBonuses(45, 1) > 0 or e == 43):
            save.MenuType = 0
            save.MenuType2 = 0
        clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton1"))
        clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton2"))
        clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton3"))
        clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton4"))
        clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton5"))
        t = save.OtherPlayers
        s = t[UserInfo_entry]
        t = save.OtherPlayers
        r = t[UserInfo_entry].getX()
        s.ActorEvents_20._MouseClickX = r + 55
        t = save.PlayerMoveMaps[2]
        i = UserInfo_entry
        s = save.OtherPlayers
        s = s[UserInfo_entry].ActorEvents_20._PlayerNode
        t[i] = s
        save.WeaponType = 16
        s = getActorType(7)
        t = save.OtherPlayers
        r = t[UserInfo_entry].getX()
        t = save.OtherPlayers
        r += 2 * (2 * t[UserInfo_entry].ActorEvents_20._PlayerDirection - 1) + 35
        t = save.OtherPlayers
        createRecycledActor(
            s, r,
            t[UserInfo_entry].getY() - -6, 1
        )
        if GetBuffBonuses(45, 1) > 0:
            getLastCreatedActor().setFilter([createSaturationFilter(0)])
        elif e == 43:
            getLastCreatedActor().setFilter([createHueFilter(-70)])
        elif e == 166:
            if CustomLists.RiftStuff[6][floor(save.Rift[0] / 5)] != 0:
                getLastCreatedActor().setFilter([createHueFilter(round(310
                  + CustomLists.RiftStuff[6][floor(save.Rift[0] / 5)]))])
            else:
                getLastCreatedActor().setFilter([createHueFilter(310)])
        elif e == 120:
            getLastCreatedActor().setFilter([createHueFilter(275)])
        t = GameModel.get().scenes
        s = t[getIDForScene(str(CustomLists.MapName[floor(e)]))].getID()
        i = 0
        t = 0
        e = 0
        if null == t:
            t = 0
        if null == e:
            e = 0
        r = createFadeOut(1.5, e << 16 | t << 8 | i)
        i = 0
        t = 0
        e = 0
        if null == t:
            t = 0
        if null == e:
            e = 0
        switchScene(
            s, r,
            createFadeIn(0.8, e << 16 | t << 8 | i)
        )
```

**Uses:** `GetBuffBonuses`, `getID`, `getValue`, `getX`, `getY`, `setFilter`  
**Reads:** `CustomLists`, `MenuType`, `MenuType2`, `NONdummies`, `OtherPlayers`, `PixelHelperActor`, `PlayerMoveMaps`, `QuestComplete`, `QuestStatus`, `Rift`, `UserInfo`, `WeaponType`  
