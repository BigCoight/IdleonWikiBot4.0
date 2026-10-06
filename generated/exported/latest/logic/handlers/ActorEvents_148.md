# ActorEvents_148

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customBlock_CastAttack2](#_customblock_castattack2)

---

### _customBlock_CastAttack2

**Inputs:** `e`

**Tables:** `MapAFKtarget[*]`, `NinjaInfo[40]`, `NonAFKmonsters`

```python
UserInfo_entry = str(save.UserInfo[0])
MapAFKtarget_entry = str(CustomLists.MapAFKtarget[floor(save.CurrentMap)])
if e == 450:
    save.WeaponType = 12
    i = getActorType(7)
    s = save.dummyActor[0].getX()
      + (save.dummyActor[0].ActorEvents_1._Monster0ffsetX - 14)
    r = save.NodeY
    temp = save.OtherPlayers
    createRecycledActor(i, s, r[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)]
      - 40, 1)
    getLastCreatedActor().growTo(
        2, 2, 0.01, Easing.linear
    )
elif e == 451:
    save.WeaponType = 11
    i = getActorType(7)
    temp = save.OtherPlayers
    s = temp[UserInfo_entry].getX() + 37
    temp = save.OtherPlayers
    r = s + 12 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
    temp = save.OtherPlayers
    createRecycledActor(
        i, r,
        temp[UserInfo_entry].getY() - -5, 1
    )
    i = getLastCreatedActor()
    temp = save.OtherPlayers
    i.growTo(200 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
      / 100, 2, 0.01, Easing.linear)
    i = getLastCreatedActor()
    temp = save.OtherPlayers
    i.setXVelocity(15 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1))
    if Summoning("VaultUpgBonus", 9, 0) == 1:
        save.WeaponType = 11
        i = getActorType(7)
        temp = save.OtherPlayers
        s = temp[UserInfo_entry].getX() + 37
        temp = save.OtherPlayers
        r = s + 12 * (2 * (1 - temp[UserInfo_entry].ActorEvents_20._PlayerDirection)
          - 1)
        temp = save.OtherPlayers
        createRecycledActor(
            i, r,
            temp[UserInfo_entry].getY() - -5, 1
        )
        i = getLastCreatedActor()
        temp = save.OtherPlayers
        i.growTo(200 * (2 * (1 - temp[UserInfo_entry].ActorEvents_20._PlayerDirection)
          - 1) / 100, 2, 0.01, Easing.linear)
        i = getLastCreatedActor()
        temp = save.OtherPlayers
        i.setXVelocity(15 * (2 * (1
          - temp[UserInfo_entry].ActorEvents_20._PlayerDirection)
          - 1))
elif e == 453:
    temp = save.PlayerMoveMaps[0]
    if temp[UserInfo_entry] != 0:
        temp = save.PlayerMoveMaps[0]
        if temp[UserInfo_entry] != 1:
            temp = save.PlayerMoveMaps[0]
            i = temp[UserInfo_entry] == 5
        else:
            i = true
    else:
        i = true
    if i:
        temp = cache.DNSM
        s = save.NodeX
        r = save.OtherPlayers
        u = s[floor(r[UserInfo_entry].ActorEvents_20._PlayerNode)] - 35
        s = Talent(1, 453 = TELEPORT)
        r = save.OtherPlayers
        i = s * (2 * r[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
        r = save.OtherPlayers
        s = i + r[UserInfo_entry].getX()
        i = save.NodeLength
        r = save.OtherPlayers
        s = round(max(u, min(s, i[floor(r[UserInfo_entry].ActorEvents_20._PlayerNode)]
          - 54)))
        temp.ID453dn = s
        if Dungon() == 2 and getValueForScene(save.SceneEvents_n, "_RoomID") == 33:
            temp = cache.DNSM
            r = save.OtherPlayers
            s = r[UserInfo_entry].getX()
            temp.ID453dn = s
        temp = save.OtherPlayers
        if "0" == temp[UserInfo_entry].getAnimation():
            temp = save.OtherPlayers
            i = temp[UserInfo_entry]
            i.ActorEvents_20._MouseClickX = round((cache.DNSM.ID453dn + 39))
        save.DummyText = "Tele"
        createRecycledActor(
            getActorType(209), 0, 0, 0
        )
        temp = save.OtherPlayers
        temp[UserInfo_entry].setX(cache.DNSM.ID453dn)
elif e == 460:
    AddBuffType(
        460, 60
        * Talent(1, 460 = LOG ON LOGS)
    )
    save.DummyText = "Log"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 465:
    save.WeaponType = 30
    temp = save.OtherPlayers
    s = temp[UserInfo_entry].ActorEvents_20._PlayerDirection
    save.DummyNumber = s
    temp = save.OtherPlayers
    s = temp[UserInfo_entry].ActorEvents_20._PlayerNode
    save.DummyNumber3 = s
    i = getActorType(7)
    s = save.dummyActor[0].getX()
      + (save.dummyActor[0].ActorEvents_1._Monster0ffsetX - 14)
    r = save.NodeY
    temp = save.OtherPlayers
    createRecycledActor(i, s, r[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)]
      - 40, 1)
    i = getLastCreatedActor()
    temp = save.OtherPlayers
    i.growTo(200 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
      / 100, 2, 0, Easing.linear)
elif e == 466:
    save.WeaponType = 29
    for index in range(round(2 * Talent(1, 466 = FLOOR IS LAVA))):
        save.DummyNumber = floor(index / 2)
        temp = save.OtherPlayers
        s = temp[UserInfo_entry].ActorEvents_20._PlayerNode
        save.DummyNumber3 = s
        i = getActorType(7)
        r = save.OtherPlayers
        s = r[UserInfo_entry].getXCenter()
          + -10 + 73 * (1 + floor(index / 2))
          * (2 * (index - 2 * floor(index / 2)) - 1)
        r = save.NodeY
        u = save.OtherPlayers
        createRecycledActor(i, s, r[floor(u[UserInfo_entry].ActorEvents_20._PlayerNode)]
          - 28, 1)
        temp = getLastCreatedActor()
        u = save.OtherPlayers
        temp.growTo(200 * (2 * u[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
          / 100, 2, 0, Easing.linear)
elif e == 467:
    save.WeaponType = 31
    temp = save.OtherPlayers
    s = 2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1
    save.DummyNumber = s
    temp = save.OtherPlayers
    s = temp[UserInfo_entry].ActorEvents_20._PlayerNode
    save.DummyNumber3 = s
    i = getActorType(7)
    temp = save.OtherPlayers
    s = temp[UserInfo_entry].getX() + 37
    temp = save.OtherPlayers
    r = s + 40 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
    s = save.NodeY
    temp = save.OtherPlayers
    createRecycledActor(i, r, s[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)]
      - 41, 1)
    getLastCreatedActor().growTo(
        2, 2, 0.4, Easing.quadIn
    )
elif e == 469:
    AddBuffType(469, 90)
    save.DummyText = "MPHP"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 475:
    AddBuffType(475, 60)
    save.DummyText = "Soul"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
    cache.DNSM["3dSamplDN"] = 0
    e = save.PlayerDATABASE
    e = keys(e)
    l = len(e)
    d = 0
    while d < l:
        i = e[d++]
        temp = cache.DNSM
        temp["3dSamplDN"] = cache.DNSM["3dSamplDN"]
          + save.PlayerDATABASE[str(i)].PlayerStuff[0]
        save.PlayerDATABASE[str(i)].PlayerStuff[0] = 0
    save.PlayerStuff[0] = cache.DNSM["3dSamplDN"]
elif e == 480:
    save.DummyText = "TracerParabolaPlayer"
    i = getActorType(114)
    temp = save.OtherPlayers
    s = temp[UserInfo_entry].getXCenter()
    temp = save.OtherPlayers
    createRecycledActor(
        i, s,
        temp[UserInfo_entry].getYCenter(), 0
    )
    save.DummyText = "PotChoice"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
    save.DummyText = "Concoction"
    i = getActorType(114)
    temp = save.OtherPlayers
    s = temp[UserInfo_entry].getXCenter()
    temp = save.OtherPlayers
    createRecycledActor(
        i, s,
        temp[UserInfo_entry].getYCenter(), 0
    )
elif e == 481:
    save.WeaponType = 21
    for index2 in range(floor(Talent(2, 481 = AUSPICIOUS AURA))):
        i = getActorType(7)
        temp = save.OtherPlayers
        s = temp[UserInfo_entry].getX() + 56
            * (index2 - floor(Talent(2, 481 = AUSPICIOUS AURA)) / 2)
        r = save.OtherPlayers
        r = round(63 + (s + 9 * (2 * r[UserInfo_entry].ActorEvents_20._PlayerDirection
          - 1)))
        temp = save.NodeY
        u = save.OtherPlayers
        createRecycledActor(i, r, temp[floor(u[UserInfo_entry].ActorEvents_20._PlayerNode)]
          - 29, 1)
elif e == 482:
    save.WeaponType = 22
    temp = save.OtherPlayers
    s = 2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1
    save.DummyNumber = s
    temp = save.OtherPlayers
    s = temp[UserInfo_entry].ActorEvents_20._PlayerNode
    save.DummyNumber3 = s
    i = getActorType(7)
    temp = save.OtherPlayers
    s = temp[UserInfo_entry].getX() + 30
    temp = save.OtherPlayers
    r = s + 37 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
    s = save.NodeY
    temp = save.OtherPlayers
    createRecycledActor(i, r, s[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)]
      - 70, 1)
    i = getLastCreatedActor()
    temp = save.OtherPlayers
    i.growTo(150 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
      / 100, 1.5, 0.01, Easing.linear)
elif e == 490:
    save.MenuType2TabSelected = 0
    AddBuffType(
        490,
        (
            Talent(2, 490 = CRANIUM COOKING)
            + cache.DNSM.BoxRewards.CookTime
        )
        * (1 + min(cache.DNSM.AlchBubbles.AlchemyACTIVE, 75) / 100)
    )
    save.DummyText = "Cauldron"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 495:
    for index3 in range(floor(Talent(2, 495 = METEOR SHOWER))):
        save.DummyList = []
        i = save.DummyList
        temp = save.OtherPlayers
        i.push(temp[UserInfo_entry].ActorEvents_20._PlayerNode)
        s = save.DummyList
        r = save.OtherPlayers
        temp = UserInfo_entry
        s.push(r[temp].ActorEvents_20._PlayerNode)
        r = save.DummyList
        u = save.OtherPlayers
        r.push(u[UserInfo_entry].ActorEvents_20._PlayerNode)
        for index4 in range(floor(getValueForScene(save.SceneEvents_n, "_NumberOfNodes"))): # walks save.NodeX[0..floor(getValueForScene(save.SceneEvents_n, "_NumberOfNodes")) - 1], save.NodeLength[0..floor(getValueForScene(save.SceneEvents_n, "_NumberOfNodes")) - 1], save.NodeY[0..floor(getValueForScene(save.SceneEvents_n, "_NumberOfNodes")) - 1]
            temp = (
                save.NodeX[index4]
                + save.NodeLength[index4]
            ) / 2
            u = save.OtherPlayers
            u = u[UserInfo_entry].getXCenter()
            i = save.OtherPlayers
            if DistanceEqn(temp, save.NodeY[index4], u, i[UserInfo_entry].getYCenter()) < 400:
                save.DummyList.push(index4)
        save.DummyNumber = save.DummyList[randomInt(0, len(save.DummyList) - 1)]
        s = Engine.engine
        temp = save.OtherPlayers
        i = 2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1
        save.DummyNumber2 = i
        save.WeaponType = 12
        save.DummyNumber3 = index3
        createRecycledActor(
            getActorType(575),
            randomInt(
                floor(min(save.NodeX[floor(save.DummyNumber)]
                  + 45, save.NodeLength[floor(save.DummyNumber)]
                  - 46)),
                floor(
                    save.NodeLength[floor(save.DummyNumber)] - 45
                )
            ),
            save.NodeY[floor(save.DummyNumber)] - 39, 1
        )
elif e == 496:
    save.DummyNumber3 = 0
    for index5 in range(len(save.MapMonstersList)):
        if Hitscanning(index5, save.dummyActor[0].getXCenter(), save.dummyActor[0].getYCenter(), 100) == 1
            and save.DummyNumber3 < Talent(2, 496 = LIGHTNING BARRAGE):
            save.DummyNumber3 += 1
            save.WeaponType = 35
            save.DummyNumber = index5
            createRecycledActor(
                getActorType(7),
                save.MapMonstersList[index5].getX()
                + (save.MapMonstersList[index5].ActorEvents_1._Monster0ffsetX - 14),
                save.NodeY[floor(save.MapMonstersList[index5].ActorEvents_1._MonsterNODE)]
                  - 51, 1
            )
            getLastCreatedActor().growTo(
                2, 2, 0.01, Easing.linear
            )
elif e == 497:
    s = []
    save.dummyActor = s
    save.dummyActor.push(null)
    save.DummyNumber4 = 799
    for index6 in range(len(save.MapMonstersList)):
        temp = save.OtherPlayers
        i = temp[UserInfo_entry].getXCenter()
        r = save.OtherPlayers
        temp = UserInfo_entry
        if Hitscanning(index6, i, r[temp].getYCenter(), 900) == 1:
            s = save.MapMonstersList[index6].getXCenter()
            r = save.MapMonstersList[index6].getYCenter()
            u = save.OtherPlayers
            temp = u[UserInfo_entry].getXCenter()
            u = save.OtherPlayers
            g = UserInfo_entry
            if DistanceEqn(s, r, temp, u[g].getYCenter()) < save.DummyNumber4:
                g = Engine.engine
                s = save.MapMonstersList[index6].getXCenter()
                u = save.MapMonstersList[index6].getYCenter()
                i = save.OtherPlayers
                i = i[UserInfo_entry].getXCenter()
                temp = save.OtherPlayers
                s = DistanceEqn(
                    s, u, i,
                    temp[UserInfo_entry].getYCenter()
                )
                save.DummyNumber4 = s
                save.dummyActor[0] = save.MapMonstersList[index6]
    save.WeaponType = 14
    i = getActorType(575)
    temp = save.OtherPlayers
    s = temp[UserInfo_entry].getX() + 37
    temp = save.OtherPlayers
    r = s + 12 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
    temp = save.OtherPlayers
    createRecycledActor(
        i, r,
        temp[UserInfo_entry].getY() - -5, 1
    )
elif e == 498:
    if "SewerD" not in getCurrentSceneName()
        and "uAquaA6" not in getCurrentSceneName()
        and "wLavaAhole" not in getCurrentSceneName()
        and "Colosseum" not in getCurrentSceneName()
        and "zDesertMummy" not in getCurrentSceneName()
        and "boss" not in getCurrentSceneName().toLowerCase()
        and "BOSS" not in getCurrentSceneName()
        and "Town" not in getCurrentSceneName()
        and "Dungeon" not in getCurrentSceneName()
        and "ySnowD3" not in getCurrentSceneName()
        and save.NONdummies[46] == 0
        and save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] == -1:
        temp = save.MonsterDefinitionsGET
        if "Monster" == temp[MapAFKtarget_entry].Type:
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[83] = 0
            save.WeaponType = 13
            save.DummyNumber2 = Talent(2, 498 = DIMENSIONAL WORMHOLE) - 2
            temp = save.OtherPlayers
            s = temp[UserInfo_entry].ActorEvents_20._PlayerNode
            save.DummyNumber3 = s
            i = getActorType(575)
            s = save.NodeX
            temp = save.OtherPlayers
            r = s[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)] + 10
            temp = save.OtherPlayers
            s = max(r, temp[UserInfo_entry].getX() + 8)
            r = save.NodeY
            temp = save.OtherPlayers
            createRecycledActor(i, s, r[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)]
              - 45, 1)
            AddBuffType(
                498,
                Talent(2, 498 = DIMENSIONAL WORMHOLE)
            )
elif e == 499:
    if randomFloat() < 0.45:
        s = str(CastAttackofID1(451))
    elif randomFloat() < 0.6:
        s = str(CastAttackofID1(466))
    else:
        s = str(CastAttackofID1(467))
    save.DummyText2 = s
elif e == 525:
    AddBuffType(
        525,
        Talent(1, 525 = CHEMICAL WARFARE)
    )
    save.DummyText = "PoisonVial"
    i = getActorType(114)
    temp = save.OtherPlayers
    s = temp[UserInfo_entry].getXCenter()
    temp = save.OtherPlayers
    createRecycledActor(
        i, s,
        temp[UserInfo_entry].getYCenter(), 0
    )
elif e == 526:
    save.DummyText3 = "PetSummonSpawn"
    save.DummyNumber2 = Talent(1, 526 = FLATULENT SPIRIT)
    temp = save.OtherPlayers
    i = temp[UserInfo_entry].ActorEvents_20._PlayerNode
    temp = save.OtherPlayers
    CreateMonster(
        "pghost", i,
        temp[UserInfo_entry].getXCenter()
    )
elif e == 527:
    save.WeaponType = 4
    i = getActorType(575)
    s = save.dummyActor[0].getX()
      + (save.dummyActor[0].ActorEvents_1._Monster0ffsetX - 37)
    r = save.NodeY
    temp = save.OtherPlayers
    createRecycledActor(i, s, r[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)]
      - 59, 1)
    getLastCreatedActor().growTo(
        2, 2, 0.01, Easing.linear
    )
elif e == 529:
    for index7 in range(len(save.MapMonstersList)):
        if save.MapMonstersList[index7].ActorEvents_1._TempMonster == 0
            and DistanceEqn(save.MapMonstersList[index7].getXCenter(), save.MapMonstersList[index7].getYCenter(), Player("actor")[0].getXCenter(), Player("actor")[0].getYCenter()) < Talent(1, 529 = RAISE DEAD):
            temp = save.MonsterDefinitionsGET
            if "a" not in str(temp[save.MapMonstersList[index7].ActorEvents_1._MonsterType].SpecialType):
                save.MonsterRespawnTime[floor(save.MapMonstersList[index7].ActorEvents_1._MonsterID
                  + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies"))] = 0
    save.DummyText = "Zombie"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 585:
    if not isTransitioning():
        Teleport(-992)
        if ArcaneType("TesseractArcanist", 0, 0) == 1:
            AddBuffType(585, 2)
        else:
            save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[100] = 2
            AddBuffType(585, 999999999)
        save.DummyText = "Arcanist"
        createRecycledActor(
            getActorType(209), 0, 0, 0
        )
        temp = cache.DNSM.TotStatMAP
        if cache.DNSM.TotStatMAP.Defence is set:
            g = cache.DNSM.TotStatMAP
            if cache.DNSM.TotStatMAP.Defence is set:
                deleteg.Defence
elif e == 586:
    save.MenuType2 = 81
elif e == 588:
    save.WeaponType = 19
    temp = save.OtherPlayers
    s = temp[UserInfo_entry].ActorEvents_20._PlayerNode
    save.DummyNumber3 = s
    if save.NodeLength[floor(save.DummyNumber3)] - save.NodeX[floor(save.DummyNumber3)] < 200:
        save.DummyText = "etcPixelDropLol"
        save.dummyDamageDealt = 0
        save.dummyDisplayPopup = "platform_too_small"
        save.dummyDisplayEXPTYPE = "Null"
        createRecycledActor(
            getActorType(34), 8, 457, 2
        )
        save.dummyDisplayEXPTYPE = "Null"
    else:
        temp = save.MonsterDefinitionsGET
        if MapAFKtarget_entry not in save.MonsterDefinitionsGET
            or "Nothing" == CustomLists.MapAFKtarget[floor(save.CurrentMap)]
            or "Z" == CustomLists.MapAFKtarget[floor(save.CurrentMap)]
            or getCurrentSceneName() in CustomLists.NinjaInfo[40]:
            save.DummyText = "etcPixelDropLol"
            save.dummyDamageDealt = 0
            save.dummyDisplayPopup = "no_arcane_energy_here"
            save.dummyDisplayEXPTYPE = "Null"
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
            save.dummyDisplayEXPTYPE = "Null"
        else:
            temp = save.MonsterDefinitionsGET
            if "FIGHTING" != temp[MapAFKtarget_entry].AFKtype:
                save.DummyText = "etcPixelDropLol"
                save.dummyDamageDealt = 0
                save.dummyDisplayPopup = "no_arcane_energy_here"
                save.dummyDisplayEXPTYPE = "Null"
                createRecycledActor(
                    getActorType(34), 8, 457, 2
                )
                save.dummyDisplayEXPTYPE = "Null"
            else:
                i = getActorType(575)
                s = save.NodeX
                temp = save.OtherPlayers
                r = s[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)] + 10
                temp = save.OtherPlayers
                s = max(r, temp[UserInfo_entry].getX() + 8)
                r = save.NodeY
                temp = save.OtherPlayers
                createRecycledActor(i, s, r[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)]
                  - 47, 1)
elif e == 623:
    save.DummyText = "ROLL_DA_DICE"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 626:
    save.PixelHelperActor[5].ActorEvents_232._GenINFO[68] = 1
elif e == 634:
    e = 0
    l = getActorsOfType(getActorType(44))
    while e < len(l):
        d = l[e]
        e += 1
        if not (null == d or d.dead or d.recycled):
            recycleActor(d)
    for d in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1]
        save.OptionsListAccount[34] = 0
        if "DungWeapon" not in str(save.InventoryOrder[d])
            and "DungEquipment" not in str(save.InventoryOrder[d])
            and "LockedInvSpace" != str(save.InventoryOrder[d])
            and "Blank" != str(save.InventoryOrder[d]):
            save.DummyPixelType = 2.01
            save.DummyNumber = round(d - 16 * save.InventorySelected)
            createRecycledActor(
                getActorType(38),
                getMouseX(),
                getMouseY(), 0
            )
elif e == 635:
    if save.PixelHelperActor[8].ActorEvents_481._GenINFO[51] == 0
        and "Nothing" != save.AFKtarget:
        temp = CustomMaps.NonAFKscreens
        s = str(save.CurrentMap) not in CustomMaps.NonAFKscreens
    else:
        s = false
    if s:
        temp = save.OtherPlayers
        i = temp[UserInfo_entry].getXVelocity() == 0
    else:
        i = false
    if i:
        cache.DNSM["3dSamplDN"] = 0
        cache.DNSM["3dSamplDT"] = "Error"
        save.DummyText = "no"
        temp = save.OtherPlayers
        if null == temp[UserInfo_entry].ActorEvents_20._TargetEnemy:
            save.DummyText = "yes"
        else:
            temp = save.OtherPlayers
            if temp[UserInfo_entry].ActorEvents_20._TargetEnemy.ActorEvents_1._MonsterType == save.AFKtarget:
                save.DummyText = "yes"
        if save.AFKtarget in CustomLists.NonAFKmonsters
            or len(save.MapMonstersList) == 0
            or "no" == save.DummyText
            or save.CurrentMap == 216
            or save.CurrentMap == 166:
            if "no" == save.DummyText:
                save.dummyDisplayPopup = "error;_you_dropped_the_sample_"
            elif "no" == save.DummyText:
                save.dummyDisplayPopup = "error;_the_hole_objects_to_your_your_sample_based_culture_"
            else:
                save.dummyDisplayPopup = "error;_this_cannot_be_sampled_"
            save.DummyText = "etcPixelDropLol"
            save.dummyDamageDealt = 0
            save.dummyDisplayEXPTYPE = "Null"
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
        else:
            temp = save.MonsterDefinitionsGET
            if "FIGHTING" == temp[save.AFKtarget].AFKtype:
                cache.DNSM["3dSamplDT"] = "Error"
                e = 0
                while e < 4:
                    d = e++
                    temp = CustomMaps.MonsterDrops
                    if "N/A" == temp[save.AFKtarget][d][3]:
                        r = CustomMaps.MonsterDrops
                        s = "COIN" != r[save.AFKtarget][d][0]
                    else:
                        s = false
                    if s:
                        u = CustomMaps.MonsterDrops
                        i = "Cards" not in str(u[save.AFKtarget][d][0])
                    else:
                        i = false
                    if i:
                        u = cache.DNSM
                        i = CustomMaps.MonsterDrops
                        u["3dSamplDT"] = i[save.AFKtarget][d][0]
                        temp = cache.DNSM
                        e = CustomMaps.MonsterDrops
                        temp["3dSamplDN2"] = e[save.AFKtarget][d][1]
                        break
                if "Error" != cache.DNSM["3dSamplDT"]:
                    temp = cache.DNSM
                    temp["3dSamplDN"] = floor(HourlyKillRate("Fighting")
                      * AFKgainrates("Fighting")
                      * (HourlyKillRate("SurvivabilityPCT") / 100))
                        * cache.DNSM["3dSamplDN2"]
                        * ArbitraryCode("Drop_Rarity")
                    if RunCodeOfTypeXforThingY("OverkillStuffs", "3") == 1:
                        temp = cache.DNSM
                        temp["3dSamplDN"] = cache.DNSM["3dSamplDN"]
                            * (1 + WorkbenchStuff("MultiKillTOTAL", 0, 0) / 100)
            else:
                temp = save.MonsterDefinitionsGET
                if "Nothing" == temp[save.AFKtarget].AFKtype:
                    cache.DNSM["3dSamplDT"] = "Error"
                else:
                    temp = save.MonsterDefinitionsGET
                    if "MINING" == temp[save.AFKtarget].AFKtype:
                        temp = cache.DNSM
                        temp["3dSamplDT"] = save.AFKtarget
                        temp = cache.DNSM
                        temp["3dSamplDN"] = HourlyKillRate("Mining")
                            * AFKgainrates("Mining")
                            * (1 + SkillStats("MiningMultiOre") / 100)
                            * SkillStats("MiningOreValue")
                    else:
                        temp = save.MonsterDefinitionsGET
                        if "CHOPPIN" == temp[save.AFKtarget].AFKtype:
                            temp = cache.DNSM
                            temp["3dSamplDT"] = save.AFKtarget
                            temp = cache.DNSM
                            temp["3dSamplDN"] = HourlyKillRate("Choppin")
                                * AFKgainrates("Choppin")
                                * (1 + SkillStats("ChoppinMultiOre") / 100)
                                * SkillStats("ChoppinOreValue")
                        else:
                            temp = save.MonsterDefinitionsGET
                            if "FISHING" == temp[save.AFKtarget].AFKtype:
                                temp = cache.DNSM
                                temp["3dSamplDN2"] = randomInt(0, 3)
                                e = 0
                                while e < 25
                                    and (e++, FishingToolkit("Pct" + round(cache.DNSM["3dSamplDN2"] + 1)) < 0.01):
                                    temp = cache.DNSM
                                    temp["3dSamplDN2"] = randomInt(0, 3)
                                temp = cache.DNSM
                                s = HourlyKillRate("Fishing")
                                    * AFKgainrates("Fishing")
                                    * (1 + SkillStats("FishingMultiOre") / 100)
                                    * SkillStats("FishingOreValue")
                                    * (
                                        FishingToolkit(
                                            "Pct"
                                            + round(cache.DNSM["3dSamplDN2"] + 1)
                                        ) / 100
                                    )
                                temp["3dSamplDN"] = s
                                if cache.DNSM["3dSamplDN"] > 0:
                                    temp = cache.DNSM
                                    r = CustomMaps.FishPools
                                    s = r[save.AFKtarget][0][floor(cache.DNSM["3dSamplDN2"])]
                                    temp["3dSamplDT"] = s
                            else:
                                temp = save.MonsterDefinitionsGET
                                if "CATCHING" == temp[save.AFKtarget].AFKtype:
                                    temp = cache.DNSM
                                    temp["3dSamplDT"] = save.AFKtarget
                                    temp = cache.DNSM
                                    temp["3dSamplDN"] = HourlyKillRate("Catching")
                                        * AFKgainrates("Catching")
                                        * (1 + SkillStats("CatchingMultiOre") / 100)
                                        * SkillStats("CatchingOreValue")
                                else:
                                    temp = save.MonsterDefinitionsGET
                                    if "SPELUNKING" == temp[save.AFKtarget].AFKtype:
                                        temp = cache.DNSM
                                        temp["3dSamplDT"] = save.AFKtarget
                                        temp = cache.DNSM
                                        temp["3dSamplDN"] = HourlyKillRate("Spelunking")
                                            * AFKgainrates("Spelunking")
                                            * (1 + Spelunk("SpelunkingMultiOre", 0, 0)
                                              / 100)
                                            * Spelunk("SpelunkingOreValue", 0, 0)
                                            * Spelunk("SampleRedux", 0, 0)
            temp = cache.DNSM
            s = cache.DNSM["3dSamplDN"]
                * WorkbenchStuff("SampleSizeBONUS", 0, 0)
            temp["3dSamplDN"] = s
            if cache.DNSM["3dSamplDN"] <= 0:
                cache.DNSM["3dSamplDT"] = "ErrorZero"
            save.GetPlayersUsernames.indexOf(save.UserInfo[0])
            save.TowerInfo[0]
            if "Error" in str(cache.DNSM["3dSamplDT"]):
                save.DummyText = "etcPixelDropLol"
                save.dummyDamageDealt = 0
                if "Error" == cache.DNSM["3dSamplDT"]:
                    save.dummyDisplayPopup = "error;_no_sample_found_"
                elif "ErrorZero" == cache.DNSM["3dSamplDT"]:
                    save.dummyDisplayPopup = "error;_insufficient_sample_size_"
                elif "ErrorLocked" == cache.DNSM["3dSamplDT"]:
                    save.dummyDisplayPopup = "error;_player_slot_not_unlocked_on_printer_"
                else:
                    save.dummyDisplayPopup = "sample_swam_away;_try_again_"
                save.dummyDisplayEXPTYPE = "Null"
                createRecycledActor(
                    getActorType(34), 8, 457, 2
                )
            else:
                e = 0
                while e < 10:
                    d = e
                    e += 1
                    if d < 5:
                        if save.Printer[5 + 2 * d + 14 * save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == cache.DNSM["3dSamplDT"]:
                            if cache.DNSM["3dSamplDN"] > save.Printer[6 + 2 * d + 14 * save.GetPlayersUsernames.indexOf(save.UserInfo[0])]:
                                save.Printer[6 + 2 * d
                                  + 14 * save.GetPlayersUsernames.indexOf(save.UserInfo[0])] = cache.DNSM["3dSamplDN"]
                            break
                    elif save.PrinterXtra[2 * (d - 5) + 10 * save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == cache.DNSM["3dSamplDT"]:
                        if cache.DNSM["3dSamplDN"] > save.PrinterXtra[1 + 2 * (d - 5) + 10 * save.GetPlayersUsernames.indexOf(save.UserInfo[0])]:
                            save.PrinterXtra[1 + 2
                              * (d - 5) + 10 * save.GetPlayersUsernames.indexOf(save.UserInfo[0])] = cache.DNSM["3dSamplDN"]
                        break
                    if d == 9:
                        l = 0
                        while l < floor(WorkbenchStuff("PrinterSampleSlots", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0)):
                            b = l
                            l += 1
                            if b < 5:
                                if "Blank" == save.Printer[5 + 2 * b + 14 * save.GetPlayersUsernames.indexOf(save.UserInfo[0])]:
                                    save.Printer[5 + 2
                                      * b + 14 * save.GetPlayersUsernames.indexOf(save.UserInfo[0])] = cache.DNSM["3dSamplDT"]
                                    save.Printer[6 + 2
                                      * b + 14 * save.GetPlayersUsernames.indexOf(save.UserInfo[0])] = cache.DNSM["3dSamplDN"]
                                    break
                                if b == round(WorkbenchStuff("PrinterSampleSlots", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0) - 1):
                                    cache.DNSM["3dSamplDT"] = "fullsamplez2"
                            else:
                                if "Blank" == save.PrinterXtra[2 * (b - 5) + 10 * save.GetPlayersUsernames.indexOf(save.UserInfo[0])]:
                                    save.PrinterXtra[2
                                      * (b - 5) + 10 * save.GetPlayersUsernames.indexOf(save.UserInfo[0])] = cache.DNSM["3dSamplDT"]
                                    save.PrinterXtra[1
                                      + 2 * (b - 5) + 10
                                      * save.GetPlayersUsernames.indexOf(save.UserInfo[0])] = cache.DNSM["3dSamplDN"]
                                    break
                                if b == round(WorkbenchStuff("PrinterSampleSlots", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0) - 1):
                                    cache.DNSM["3dSamplDT"] = "fullsamplez2"
                if "fullsamplez2" != cache.DNSM["3dSamplDT"]:
                    save.OptionsListAccount[125] = 0
                    save.OptionsListAccount[323] = 0
                    save.OptionsListAccount[479] = 0
                    if save.QuestComplete.Hoggindaz5 == 0:
                        save.QuestStatus.Hoggindaz5[0] += 1
                    save.DummyText = "etcPixelDropLol"
                    if "Quest15" == cache.DNSM["3dSamplDT"]:
                        save.dummyDamageDealt = Dreamstuff("CloudProgressTOTAL,29", 1)
                    if "OakTree" == cache.DNSM["3dSamplDT"]
                        and cache.DNSM["3dSamplDN"] > save.OptionsListAccount[211]:
                        save.OptionsListAccount[211] = cache.DNSM["3dSamplDN"]
                    if "Copper" == cache.DNSM["3dSamplDT"]
                        and cache.DNSM["3dSamplDN"] > save.OptionsListAccount[212]:
                        save.OptionsListAccount[212] = cache.DNSM["3dSamplDN"]
                    if "Grasslands1" == cache.DNSM["3dSamplDT"]
                        and cache.DNSM["3dSamplDN"] > save.OptionsListAccount[213]:
                        save.OptionsListAccount[213] = cache.DNSM["3dSamplDN"]
                    if "Fish1" == cache.DNSM["3dSamplDT"]
                        and cache.DNSM["3dSamplDN"] > save.OptionsListAccount[214]:
                        save.OptionsListAccount[214] = cache.DNSM["3dSamplDN"]
                    if "Bug1" == cache.DNSM["3dSamplDT"]
                        and cache.DNSM["3dSamplDN"] > save.OptionsListAccount[215]:
                        save.OptionsListAccount[215] = cache.DNSM["3dSamplDN"]
                    save.dummyDamageDealt = 0
                    if cache.DNSM["3dSamplDN"] > 100000000000:
                        s = round(cache.DNSM["3dSamplDN"] / 1000000000) + "B_"
                    elif cache.DNSM["3dSamplDN"] > 100000000:
                        s = round(cache.DNSM["3dSamplDN"] / 1000000) + "M_"
                    else:
                        s = round(cache.DNSM["3dSamplDN"]) + "temp"
                    temp = save.ItemDefinitionsGET
                    save.dummyDisplayPopup = s
                      + (temp[str(cache.DNSM["3dSamplDT"])].displayName + "s_sampled")
                    if save.QuestComplete.Yondergreen3 == 0:
                        temp = save.ItemDefinitionsGET
                        if "Pen" == temp[str(cache.DNSM["3dSamplDT"])].displayName:
                            save.QuestStatus.Yondergreen3[0] = cache.DNSM["3dSamplDN"]
                    save.dummyDisplayEXPTYPE = "Null"
                    save.DummyText2 = "sampleImgInst$" + cache.DNSM["3dSamplDT"]
                    createRecycledActor(
                        getActorType(34), 8, 457, 2
                    )
                    save.DummyText2 = "null"
                else:
                    save.DummyText = "etcPixelDropLol"
                    save.dummyDamageDealt = 0
                    save.dummyDisplayPopup = "error;_no_open_sample_space"
                    save.dummyDisplayEXPTYPE = "Null"
                    createRecycledActor(
                        getActorType(34), 8, 457, 2
                    )
        save.dummyDisplayEXPTYPE = "Null"
elif e == 639 and Dungon() == -1:
    UnlockHint(2, 10)
    save.PixelHelperActor[8].ActorEvents_481._GenINFO[25] = 1
```

**Uses:** `AFKgainrates`, `AddBuffType`, `ArbitraryCode`, `ArcaneType`, `CastAttackofID1`, `CreateMonster`, `DistanceEqn`, `Dreamstuff`, `Dungon`, `FishingToolkit`, `Hitscanning`, `HourlyKillRate`, `Player`, `RunCodeOfTypeXforThingY`, `SkillStats`, `Spelunk`, `Summoning`, `Talent`, `Teleport`, `UnlockHint`, `WorkbenchStuff`, `getAnimation`, `getX`, `getXCenter`, `getXVelocity`, `getY`, `getYCenter`, `growTo`, `indexOf`, `push`, `setX`, `setXVelocity`, `toLowerCase`  
**Reads:** `AFKtarget`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyList`, `DummyNumber`, `DummyNumber2`, `DummyNumber3`, `DummyNumber4`, `DummyPixelType`, `DummyText`, `DummyText2`, `DummyText3`, `GetPlayersUsernames`, `InventoryOrder`, `InventorySelected`, `InventorySlotsOwned`, `ItemDefinitionsGET`, `MapMonstersList`, `MenuType2`, `MenuType2TabSelected`, `MonsterDefinitionsGET`, `MonsterRespawnTime`, `NONdummies`, `NodeLength`, `NodeX`, `NodeY`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `PlayerDATABASE`, `PlayerMoveMaps`, `PlayerStuff`, `Printer`, `PrinterXtra`, `QuestComplete`, `QuestStatus`, `SceneEvents_n`, `TowerInfo`, `UserInfo`, `WeaponType`, `dummyActor`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  
