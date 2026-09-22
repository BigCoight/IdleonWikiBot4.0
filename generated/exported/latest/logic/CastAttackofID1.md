# CastAttackofID1

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CastAttackofID1](#castattackofid1)

---

### CastAttackofID1

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e` (read, then reused as a counter)

```python
UserInfo_entry = str(save.UserInfo[0])
NodeY_entry2 = save.NodeY[floor(save.DummyNumber)]
NodeY_entry = save.NodeY[floor(save.DummyNumber2)]
if e == 315 or e == 3150:
    Engine.engine.gameAttributes.DummyNumber4 = 1
    if e == 315 and Talent(1, 422 = SPIRIT BALLISTA) > 0.1:
        Engine.engine.gameAttributes.DummyNumber4 = 3
    for r in range(floor(save.DummyNumber4)):
        Engine.engine.gameAttributes.DummyNumber2 = r
        if r == 0:
            Engine.engine.gameAttributes.DummyNumber3 = 1
        else:
            if r == 2:
                temp = save.OtherPlayers
                u = temp[UserInfo_entry].ActorEvents_20._PlayerDirection == 0
            else:
                u = false
            if u:
                g = true
            elif r == 1:
                o = save.OtherPlayers
                g = o[UserInfo_entry].ActorEvents_20._PlayerDirection == 1
            else:
                g = false
            Engine.engine.gameAttributes.DummyNumber3 = if g then 0 else 2
        d = Engine.engine
        b = 20 * save.DummyNumber3 + 65
        g = randomInt(85, 95)
        o = save.OtherPlayers
        b += g + 180 * (1 - o[UserInfo_entry].ActorEvents_20._PlayerDirection)
        d.gameAttributes.DummyNumber = b
        if save.DummyNumber4 == 1:
            d = Engine.engine
            b = 20 * save.DummyNumber3 + 65
            g = randomInt(65, 115)
            temp = save.OtherPlayers
            r = b + (g + 180 * (1 - temp[UserInfo_entry].ActorEvents_20._PlayerDirection))
            d.gameAttributes.DummyNumber = r
        d = save.OtherPlayers
        b = UserInfo_entry
        if d[b].ActorEvents_20._PlayerDirection == 0:
            Engine.engine.gameAttributes.DummyText = "Bow2"
            b = getActorType(114)
            g = save.OtherPlayers
            N = g[UserInfo_entry].getX() + 37
            r = save.OtherPlayers
            u = N + 75 * (2 * r[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
            r = save.OtherPlayers
            createRecycledActor(
                b, u,
                r[UserInfo_entry].getY() - 15 + -20
                * (save.DummyNumber3 - 2), 0
            )
            Engine.engine.gameAttributes.DummyText = "Arrow2"
            r = getActorType(114)
            d = save.OtherPlayers
            d = d[UserInfo_entry].getX() + 37
            b = save.OtherPlayers
            d += 75 * (2 * b[UserInfo_entry].ActorEvents_20._PlayerDirection - 1) + 30
            b = save.OtherPlayers
            createRecycledActor(
                r, d,
                b[UserInfo_entry].getY() - 15 - 15 + -20
                * (save.DummyNumber3 - 2), 0
            )
        else:
            Engine.engine.gameAttributes.DummyText = "Bow2"
            r = getActorType(114)
            d = save.OtherPlayers
            d = d[UserInfo_entry].getX() + 37
            b = save.OtherPlayers
            d += 75 * (2 * b[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
            b = save.OtherPlayers
            createRecycledActor(
                r, d,
                b[UserInfo_entry].getY() - 15 + 20
                * save.DummyNumber3, 0
            )
            Engine.engine.gameAttributes.DummyText = "Arrow2"
            r = getActorType(114)
            d = save.OtherPlayers
            d = d[UserInfo_entry].getX() + 37
            b = save.OtherPlayers
            d += 75 * (2 * b[UserInfo_entry].ActorEvents_20._PlayerDirection - 1) + 30
            b = save.OtherPlayers
            createRecycledActor(
                r, d,
                b[UserInfo_entry].getY() - 15 - 15 + 20
                * save.DummyNumber3, 0
            )
if e == 1500000 and getMouseY() < 473:
    Engine.engine.gameAttributes.DummyText = "TracerParabolaPlayer"
    g = getActorType(114)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getXCenter()
    temp = save.OtherPlayers
    createRecycledActor(
        g, u,
        temp[UserInfo_entry].getYCenter(), 0
    )
    Engine.engine.gameAttributes.DummyText = "Basketball"
    g = getActorType(114)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getXCenter()
    temp = save.OtherPlayers
    createRecycledActor(
        g, u,
        temp[UserInfo_entry].getYCenter(), 0
    )
if e == 15:
    Engine.engine.gameAttributes.WeaponType = 23
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 37
    temp = save.OtherPlayers
    b = u + 75 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
    temp = save.OtherPlayers
    createRecycledActor(
        g, b,
        temp[UserInfo_entry].getY() - -15, 1
    )
    g = getLastCreatedActor()
    temp = save.OtherPlayers
    g.growTo(200 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
      / 100, 2, 0, Easing.linear)
if e == 16:
    Engine.engine.gameAttributes.DummyText = "Pig"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
    i = 0
    s = getActorsOfType(getActorType(44))
    while i < len(s):
        r = s[i]
        i += 1
        if not (null == r
            or r.dead
            or r.recycled
            or "COIN" != r.ActorEvents_44._DropType):
            g = r.ActorEvents_44._DropAmount
            r.ActorEvents_44._DropAmount = g * Talent(1, 16 = BREAKIN' THE BANK)
            if r.ActorEvents_44._DropAmount < 100:
                r.setAnimation("1")
            elif r.ActorEvents_44._DropAmount < 10000:
                r.setAnimation("2")
            elif r.ActorEvents_44._DropAmount < 1000000:
                r.setAnimation("3")
            elif r.ActorEvents_44._DropAmount < 100000000:
                r.setAnimation("4")
            elif r.ActorEvents_44._DropAmount < 100000000000:
                r.setAnimation("5")
            elif r.ActorEvents_44._DropAmount < 100000000000000:
                r.setAnimation("6")
            elif r.ActorEvents_44._DropAmount < 100000000000000000:
                r.setAnimation("7")
            elif r.ActorEvents_44._DropAmount < 100000000000000000000:
                r.setAnimation("8")
            elif r.ActorEvents_44._DropAmount < 100000000000000000000000:
                r.setAnimation("9")
            else:
                r.setAnimation("10")
if e == 19:
    AddBuffType(
        19, 60
        * Talent(2, 19 = GIMME GIMME)
    )
    Engine.engine.gameAttributes.DummyText = "Bag"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
if e == 25:
    Engine.engine.gameAttributes.DummyText = "Gift"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 30:
    if getMouseY() < 473:
        Engine.engine.gameAttributes.DummyText = "TracerParabolaPlayer"
        g = getActorType(114)
        temp = save.OtherPlayers
        u = temp[UserInfo_entry].getXCenter()
        temp = save.OtherPlayers
        createRecycledActor(
            g, u,
            temp[UserInfo_entry].getYCenter(), 0
        )
        Engine.engine.gameAttributes.DummyText = "CoinToss"
        g = getActorType(114)
        temp = save.OtherPlayers
        u = temp[UserInfo_entry].getXCenter()
        temp = save.OtherPlayers
        createRecycledActor(
            g, u,
            temp[UserInfo_entry].getYCenter(), 0
        )
elif e == 32:
    Engine.engine.gameAttributes.DummyText = "Print"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 40:
    AddBuffType(40, 600)
elif e == 45:
    AddBuffType(
        45,
        round(1 + Talent(1, 45 = VOID TRIAL RERUN))
    )
    b = []
    d = Engine.engine
    Engine.engine.gameAttributes.KillsLeft2Advance = b
    temp = CustomLists
    temp.MapDetails = CustomLists.MapDetails()
    for index in range(len(CustomLists.MapDetails)):
        Engine.engine.gameAttributes.DummyNumber3 = index
        Engine.engine.gameAttributes.DummyList = []
        for index2 in range(len(CustomLists.MapDetails[floor(save.DummyNumber3)][0])):
            save.DummyList.push(CustomLists.MapDetails[floor(save.DummyNumber3)][0][index2])
        save.KillsLeft2Advance.push(save.DummyList)
    if save.Lv0[13] > 1:
        save.KillsLeft2Advance[150][0] = 0
    b = []
    d = Engine.engine
    Engine.engine.gameAttributes.DummyList = b
    save.NONdummies[54] = []
    save.NONdummies[55] = 0
    Teleport(1)
elif e == 46:
    if GetBuffBonuses(45, 1) > 0:
        AddBuffType(46, 20)
    Engine.engine.gameAttributes.DummyText = "Vman"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
    Engine.engine.gameAttributes.DummyNumber3 = 0
    for index3 in range(len(save.MapMonstersList)):
        temp = save.OtherPlayers
        g = temp[UserInfo_entry].getXCenter()
        o = save.OtherPlayers
        if Hitscanning(index3, g, o[UserInfo_entry].getYCenter(), Talent(1, 46 = VOID RADIUS)) == 1
            and save.DummyNumber3 < 100:
            d = Engine.engine
            d.gameAttributes.DummyNumber3 = save.DummyNumber3 + 1
            Engine.engine.gameAttributes.DummyNumber5 = 1
            g = []
            d = Engine.engine
            Engine.engine.gameAttributes.DummyList = g
            if Talent(1, 18 = TWO PUNCH MAN) > 0:
                Engine.engine.gameAttributes.DummyNumber5 = 2
                if Talent(1, 33 = TRIPLE JAB) > 0:
                    Engine.engine.gameAttributes.DummyNumber5 = 3
                    if Talent(1, 48 = QUAD JAB) > 0:
                        Engine.engine.gameAttributes.DummyNumber5 = 4
            g = Engine.engine
            g.gameAttributes.DummyText2 = str(CreateDmgPixel(save.DummyNumber5, save.MapMonstersList[index3], save.DummyList))
if e == 90:
    Engine.engine.gameAttributes.WeaponType = 10
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 37
    temp = save.OtherPlayers
    b = u + 30 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
    temp = save.OtherPlayers
    createRecycledActor(
        g, b,
        temp[UserInfo_entry].getY() - 20, 1
    )
    g = getLastCreatedActor()
    temp = save.OtherPlayers
    g.growTo(-200 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
      / 100, 2, 0.01, Easing.linear)
elif e == 91:
    Engine.engine.gameAttributes.WeaponType = 13
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 32
    temp = save.OtherPlayers
    createRecycledActor(
        g, u,
        temp[UserInfo_entry].getY() - -15, 1
    )
elif e == 94:
    AddBuffType(
        94, 60
        * Talent(2, 94 = FIRMLY GRASP IT)
    )
    Engine.engine.gameAttributes.DummyText = "Dmg"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 100:
    temp = save.OtherPlayers
    if "5" == temp[UserInfo_entry].getAnimation():
        temp = save.OtherPlayers
        if null != temp[UserInfo_entry].ActorEvents_20._TargetEnemy:
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[51] = 2
            Engine.engine.gameAttributes.WeaponType = 17
            g = getActorType(7)
            temp = save.OtherPlayers
            u = temp[UserInfo_entry].ActorEvents_20._TargetEnemy.getX() + -3
            temp = save.OtherPlayers
            createRecycledActor(
                g, u,
                temp[UserInfo_entry].ActorEvents_20._TargetEnemy.getY() - 20, 1
            )
elif e == 105:
    Engine.engine.gameAttributes.WeaponType = 7
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 37
    temp = save.OtherPlayers
    b = u + 30 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
    temp = save.OtherPlayers
    createRecycledActor(
        g, b,
        temp[UserInfo_entry].getY() - 50, 1
    )
    if save.CharacterClass == 14:
        g = getLastCreatedActor()
        temp = save.OtherPlayers
        g.growTo(400 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
          / 100, 4, 0.01, Easing.linear)
    else:
        g = getLastCreatedActor()
        temp = save.OtherPlayers
        g.growTo(200 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
          / 100, 2, 0.01, Easing.linear)
elif e == 106:
    i = 0
    while i < floor(min(3, round(1 + 3 * Talent(1, 197 = SENTINEL AXES)))):
        i += 1
        Engine.engine.gameAttributes.WeaponType = 100
        d = Engine.engine
        temp = save.OtherPlayers
        b = 2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1
        d.gameAttributes.DummyNumber3 = b
        g = getActorType(7)
        o = save.OtherPlayers
        u = o[UserInfo_entry].getX() + 30
        o = save.OtherPlayers
        b = u + 37 * (2 * o[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
        temp = save.OtherPlayers
        createRecycledActor(
            g, b,
            temp[UserInfo_entry].getY() - 30, 1
        )
elif e == 107:
    AddBuffType(
        107,
        Talent(2, 107 = MOCKING SHOUT)
    )
    Engine.engine.gameAttributes.DummyText = "Shout"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 108:
    AddBuffType(108, 120)
    Engine.engine.gameAttributes.DummyText = "Heart"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 115:
    temp = save.OtherPlayers
    if "7" == temp[UserInfo_entry].getAnimation()
        and randomFloat() < Talent(1, 115 = WORMING UNDERCOVER) / 100:
        d = Engine.engine
        d.gameAttributes.ActionTimer = -1 * SkillStats("FishingSpeed") + 0.5
    Engine.engine.gameAttributes.DummyText = "Worm"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 135:
    if GetBuffBonuses(135, 1) <= 0.5:
        Engine.engine.gameAttributes.DummyText = "Fire"
        createRecycledActor(
            getActorType(209), 0, 0, 0
        )
    AddBuffType(
        135,
        Talent(1, 135 = FIRED UP)
    )
elif e == 136:
    if GetBuffBonuses(135, 1) > 0:
        Engine.engine.gameAttributes.WeaponType = 3
        g = getActorType(575)
        temp = save.OtherPlayers
        u = temp[UserInfo_entry].getX() + 15
        temp = save.OtherPlayers
        createRecycledActor(
            g, u,
            temp[UserInfo_entry].getY() - -5, 1
        )
        Engine.engine.gameAttributes.DummyNumber = 0
        for index4 in range(len(save.MapMonstersList)): # walks save.MonsterAlive[1..len(save.MapMonstersList)]
            if save.DummyNumber < 15
                and save.MonsterAlive[index4 + 1] == 1
                and save.MapMonstersList[index4].ActorEvents_1._PetStatus == 0
                and 400 * (1 + Talent(2, 199 = DETONATION) / 100) > DistanceEqn(save.MapMonstersList[index4].getX(), save.MapMonstersList[index4].getY(), Player("actor")[0].getXCenter(), Player("actor")[0].getYCenter())
                and not (save.CurrentMap == 216 and save.MapMonstersList[index4].getYCenter() > 950):
                save.dummyActor[0] = save.MapMonstersList[index4]
                Engine.engine.gameAttributes.DummyList = []
                save.DummyList.push(
                    Talent(1, 136 = COMBUSTION) / 500
                )
                d = Engine.engine
                d.gameAttributes.DummyText = str(CreateDmgPixel(randomInt(4, 6), save.MapMonstersList[index4], save.DummyList))
                g = Engine.engine
                g.gameAttributes.DummyNumber = save.DummyNumber + 1
                Engine.engine.gameAttributes.WeaponType = 11
                createRecycledActor(
                    getActorType(7),
                    save.MapMonstersList[index4].getXCenter(),
                    save.MapMonstersList[index4].getYCenter(), 1
                )
                getLastCreatedActor().setCurrentFrame(11)
elif e == 137:
    Engine.engine.gameAttributes.WeaponType = 2
    g = getActorType(575)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 8
    temp = save.OtherPlayers
    createRecycledActor(
        g, u,
        temp[UserInfo_entry].getY() - -15, 1
    )
elif e == 145:
    for index5 in range(10): # walks save.Cooking[0..9]
        if save.Cooking[index5][0] == 3 and save.Cooking[index5][10] > 1:
            save.PixelHelperActor[21].ActorEvents_510._GenINFO[89] = 1
            save.PixelHelperActor[21].ActorEvents_510._GenINFO[62] = index5
            save.PixelHelperActor[21].ActorEvents_510._DL2 = []
            save.PixelHelperActor[21].ActorEvents_510._DL2.push(CookingR("PossibleRecipes", 0, 0))
            save.PixelHelperActor[21].ActorEvents_510._DL2 = save.PixelHelperActor[21].ActorEvents_510._GenINFO[69]
            save.PixelHelperActor[21].ActorEvents_510._TRIGGEREDtext = "z"
            save.PixelHelperActor[21].shout("_customEvent_CookingThing")
    save.PixelHelperActor[21].ActorEvents_510._GenINFO[62] = -1
    save.PixelHelperActor[21].ActorEvents_510._GenINFO[63] = -1
    save.PixelHelperActor[21].ActorEvents_510._GenINFO[68] = -1
    Engine.engine.gameAttributes.DummyText = "Tongue"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 120:
    Engine.engine.gameAttributes.WeaponType = 24
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 37
    temp = save.OtherPlayers
    b = u + 40 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
    temp = save.OtherPlayers
    createRecycledActor(
        g, b,
        temp[UserInfo_entry].getY() - -10, 1
    )
    g = getLastCreatedActor()
    temp = save.OtherPlayers
    g.growTo(200 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
      / 100, 2, 0.01, Easing.linear)
elif e == 121:
    Engine.engine.gameAttributes.WeaponType = 102
    Engine.engine.gameAttributes.DummyNumber5 = 0
    d = Engine.engine
    temp = save.OtherPlayers
    b = 2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1
    d.gameAttributes.DummyNumber3 = b
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 10
    temp = save.OtherPlayers
    b = u + 10 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
    temp = save.OtherPlayers
    createRecycledActor(
        g, b,
        temp[UserInfo_entry].getY() - -20, 1
    )
elif e == 122:
    AddBuffType(122, 10)
    Engine.engine.gameAttributes.DummyText = "Wall"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 124:
    AddBuffType(124, 240)
elif e == 130:
    for index6 in range(round(min(2, 1 + floor(save.Refinery[0][0] / 3)))):
        save.Refinery[0][index6 + 1] += Talent(1, 130 = REFINERY THROTTLE)
            * Refinery("CycleInitialTime", index6)
    Engine.engine.gameAttributes.DummyText = "Ref"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 165:
    Engine.engine.gameAttributes.WeaponType = 7
    g = getActorType(575)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 8
    b = save.NodeY
    temp = save.OtherPlayers
    createRecycledActor(g, u, b[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)]
      - 46, 1)
elif e == 167:
    AddBuffType(167, 60)
elif e == 168:
    if "BOSS" not in getCurrentSceneName():
        save.PixelHelperActor[8].ActorEvents_481._GenINFO[77] = 0
        d = Engine.engine
        d.gameAttributes.DummyNumber2 = Talent(1, 168 = ORB OF REMEMBRANCE)
          + Talent(1, 228 = ORB OF VERISIMILITUDE)
        d = Engine.engine
        temp = save.OtherPlayers
        b = temp[UserInfo_entry].ActorEvents_20._PlayerNode
        d.gameAttributes.DummyNumber3 = b
        if Talent(1, 228 = ORB OF VERISIMILITUDE) > 0:
            Engine.engine.gameAttributes.WeaponType = 21
            g = getActorType(575)
            temp = save.OtherPlayers
            u = temp[UserInfo_entry].getX() + 8
            b = save.NodeY
            temp = save.OtherPlayers
            createRecycledActor(g, u, b[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)]
              - 53, 1)
        else:
            Engine.engine.gameAttributes.WeaponType = 8
            g = getActorType(575)
            temp = save.OtherPlayers
            u = temp[UserInfo_entry].getX() + 8
            b = save.NodeY
            temp = save.OtherPlayers
            createRecycledActor(g, u, b[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)]
              - 38, 1)
        AddBuffType(
            168,
            round(
                Talent(1, 168 = ORB OF REMEMBRANCE)
                + Talent(1, 228 = ORB OF VERISIMILITUDE) + 12
            )
        )
elif e == 195:
    if Summoning("GrimoireWraith", 0, 0) == 1:
        AddBuffType(195, 1)
    else:
        save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[100] = 2
        AddBuffType(195, 999999999)
        Engine.engine.gameAttributes.DummyText = "Wraith"
        createRecycledActor(
            getActorType(209), 0, 0, 0
        )
    temp = cache.DNSM.TotStatMAP
    if cache.DNSM.TotStatMAP.Defence is set:
        d = cache.DNSM.TotStatMAP
        if cache.DNSM.TotStatMAP.Defence is set:
            deleted.Defence
elif e == 196:
    Engine.engine.gameAttributes.MenuType2 = 71
elif e == 198:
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
        and save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] == -1
        and (temp = save.MonsterDefinitionsGET, o = str(CustomLists.MapAFKtarget[floor(save.CurrentMap)]), "Monster" == temp[o].Type):
        save.PixelHelperActor[8].ActorEvents_481._GenINFO[125] = 0
        save.PixelHelperActor[8].ActorEvents_481._GenINFO[126] = -1
        Engine.engine.gameAttributes.WeaponType = 16
        Engine.engine.gameAttributes.DummyNumber2 = 285
        d = Engine.engine
        temp = save.OtherPlayers
        b = temp[UserInfo_entry].ActorEvents_20._PlayerNode
        d.gameAttributes.DummyNumber3 = b
        g = getActorType(575)
        u = save.NodeX
        temp = save.OtherPlayers
        b = u[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)] + 10
        temp = save.OtherPlayers
        u = max(b, temp[UserInfo_entry].getX() + 8)
        b = save.NodeY
        temp = save.OtherPlayers
        createRecycledActor(g, u, b[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)]
          - 41, 1)
        AddBuffType(198, 300)
        i = 0
        while i < randomInt(16, 25):
            i += 1
            Engine.engine.gameAttributes.WeaponType = 17
            Engine.engine.gameAttributes.DummyNumber2 = 285
            d = Engine.engine
            b = getValueForScene(
                save.SceneEvents_n, "_NumberOfNodes"
            ) - 1
            temp = save.OtherPlayers
            g = min(b, max(0, temp[UserInfo_entry].ActorEvents_20._PlayerNode
              + randomInt(-2, 2)))
            d.gameAttributes.DummyNumber3 = g
            createRecycledActor(
                getActorType(575),
                randomInt(
                    floor(
                        save.NodeX[floor(save.DummyNumber3)] + 15
                    ),
                    floor(max(save.NodeX[floor(save.DummyNumber3)]
                      + 15, save.NodeLength[floor(save.DummyNumber3)]
                      - 35))
                ),
                save.NodeY[floor(save.DummyNumber3)] - 32, 1
            )
elif e == 225:
    Teleport(43)
elif e == 226:
    Engine.engine.gameAttributes.MenuType2 = 106
elif e == 227:
    Engine.engine.gameAttributes.WeaponType = 20
    d = Engine.engine
    temp = save.OtherPlayers
    b = temp[UserInfo_entry].ActorEvents_20._PlayerNode
    d.gameAttributes.DummyNumber3 = b
    g = getActorType(575)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 8
    b = save.NodeY
    temp = save.OtherPlayers
    createRecycledActor(g, u, b[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)]
      - 70, 1)
elif e == 234:
    Engine.engine.gameAttributes.MenuType2 = 107
elif e == 270:
    Engine.engine.gameAttributes.WeaponType = 14
    d = Engine.engine
    temp = save.OtherPlayers
    b = 2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1
    d.gameAttributes.DummyNumber = b
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX()
    temp = save.OtherPlayers
    b = u + (24 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1) + 35)
    temp = save.OtherPlayers
    createRecycledActor(
        g, b,
        temp[UserInfo_entry].getY() - -6, 1
    )
    g = getLastCreatedActor()
    temp = save.OtherPlayers
    g.growTo(150 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
      / 100, 1.5, 0.01, Easing.linear)
    if Summoning("VaultUpgBonus", 8, 0) == 1:
        Engine.engine.gameAttributes.WeaponType = 14
        d = Engine.engine
        temp = save.OtherPlayers
        b = 2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1
        d.gameAttributes.DummyNumber = b
        g = getActorType(7)
        temp = save.OtherPlayers
        u = temp[UserInfo_entry].getX()
        temp = save.OtherPlayers
        b = u + (11 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
          + 35)
        temp = save.OtherPlayers
        createRecycledActor(
            g, b,
            temp[UserInfo_entry].getY() - -21, 1
        )
        g = getLastCreatedActor()
        temp = save.OtherPlayers
        g.growTo(150 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
          / 100, 1.5, 0.01, Easing.linear)
elif e == 271:
    Engine.engine.gameAttributes.WeaponType = 18
    d = Engine.engine
    temp = save.OtherPlayers
    b = 2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1
    d.gameAttributes.DummyNumber = b
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 35
    temp = save.OtherPlayers
    b = u + 42 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
    temp = save.OtherPlayers
    createRecycledActor(
        g, b,
        temp[UserInfo_entry].getY() - -23, 1
    )
    g = getLastCreatedActor()
    temp = save.OtherPlayers
    g.growTo(200 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
      / 100, 2, 0.01, Easing.linear)
elif e == 273:
    AddBuffType(
        273, 60
        * Talent(2, 273 = STRAFE)
    )
    Engine.engine.gameAttributes.DummyText = "Spd"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 285:
    temp = cache.DNSM
    temp.Cast285 = Talent(1, 285 = HOMING ARROWS)
    for index7 in range(floor(cache.DNSM.Cast285)):
        Engine.engine.gameAttributes.WeaponType = 101
        Engine.engine.gameAttributes.dummyDamageDealt = index7
        g = getActorType(7)
        temp = save.OtherPlayers
        u = temp[UserInfo_entry].getXCenter() + -36
        o = save.OtherPlayers
        createRecycledActor(
            g, u,
            o[UserInfo_entry].getY() - 60, 1
        )
elif e == 286:
    temp = save.OtherPlayers
    o = UserInfo_entry
    if null != temp[o].ActorEvents_20._TargetEnemy
        and (g = save.dummyActor, temp = save.OtherPlayers, o = UserInfo_entry, g[0] = temp[o].ActorEvents_20._TargetEnemy, temp = save.OtherPlayers, o = UserInfo_entry, temp[o].ActorEvents_20._PlayerNode == save.dummyActor[0].ActorEvents_1._MonsterNODE):
        save.dummyActor[1] = save.dummyActor[0]
        Engine.engine.gameAttributes.WeaponType = 8
        createRecycledActor(
            getActorType(7), save.dummyActor[0].getX()
            + save.dummyActor[0].ActorEvents_1._Monster0ffsetX, save.dummyActor[0].getY()
            + save.dummyActor[0].ActorEvents_1._Monster0ffsetY, 1
        )
        cache.DNSM.Cast286 = 0
        for index8 in range(len(save.MapMonstersList)): # walks save.MonsterAlive[1..len(save.MapMonstersList)]
            if save.MapMonstersList[index8] != save.dummyActor[0]
                and cache.DNSM.Cast286 < Talent(1, 286 = MAGIC SHORTBOW)
                and save.MonsterAlive[index8 + 1] == 1
                and DistanceEqn(save.MapMonstersList[index8].getX(), save.MapMonstersList[index8].getY(), save.dummyActor[1].getX(), save.dummyActor[1].getY()) < 50:
                save.dummyActor[0] = save.MapMonstersList[index8]
                Engine.engine.gameAttributes.WeaponType = 8
                createRecycledActor(
                    getActorType(7), save.dummyActor[0].getX()
                    + save.dummyActor[0].ActorEvents_1._Monster0ffsetX, save.dummyActor[0].getY()
                    + save.dummyActor[0].ActorEvents_1._Monster0ffsetY, 1
                )
                temp = cache.DNSM
                temp.Cast286 = cache.DNSM.Cast286 + 1
elif e == 288:
    AddBuffType(
        288, 120 + 60
        * Talent(2, 288 = EXTENDO RANGEO) / 7
    )
    Engine.engine.gameAttributes.DummyText = "Range"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 300:
    Engine.engine.gameAttributes.WeaponType = 26
    d = Engine.engine
    temp = save.OtherPlayers
    b = temp[UserInfo_entry].ActorEvents_20._PlayerNode
    d.gameAttributes.DummyNumber3 = b
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 37
    temp = save.OtherPlayers
    b = u + 40 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
    temp = save.OtherPlayers
    createRecycledActor(
        g, b,
        temp[UserInfo_entry].getY() - -10, 1
    )
    g = getLastCreatedActor()
    temp = save.OtherPlayers
    g.growTo(200 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
      / 100, 2, 0.01, Easing.linear)
elif e == 301:
    Engine.engine.gameAttributes.WeaponType = 27
    Engine.engine.gameAttributes.DummyNumber3 = 0
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getXCenter() + -9
    b = save.NodeY
    temp = save.OtherPlayers
    o = UserInfo_entry
    createRecycledActor(g, u, b[floor(temp[o].ActorEvents_20._PlayerNode)] - 26, 1)
    for r in range(round(Talent(1, 301 = BEAR TRAP) - 1)):
        d = Engine.engine
        b = randomInt(
            0,
            round(
                getValueForScene(
                    save.SceneEvents_n, "_NumberOfNodes"
                ) - 1
            )
        )
        d.gameAttributes.DummyNumber = b
        d = Engine.engine
        temp = save.OtherPlayers
        o = UserInfo_entry
        g = temp[o].ActorEvents_20._PlayerNode
        d.gameAttributes.DummyNumber2 = g
        for temp in range(20):
            u = save.NodeLength[floor(save.DummyNumber)]
            b = NodeY_entry2
            o = save.OtherPlayers
            if DistanceEqn(u, b, o[UserInfo_entry].getXCenter(), NodeY_entry) < 275:
                g = true
            else:
                N = save.NodeX[floor(save.DummyNumber)]
                u = NodeY_entry2
                o = save.OtherPlayers
                g = DistanceEqn(
                    N, u,
                    o[UserInfo_entry].getXCenter(), NodeY_entry
                ) < 275
            if g or save.DummyNumber == save.DummyNumber2:
                Engine.engine.gameAttributes.WeaponType = 0
                for index9 in range(len(save.MapMonstersList)):
                    if save.DummyNumber == save.MapMonstersList[index9].ActorEvents_1._MonsterNODE:
                        Engine.engine.gameAttributes.WeaponType = 1
                        break
                if save.WeaponType == 1:
                    break
                e = Engine.engine
                e.gameAttributes.DummyNumber = randomInt(
                    0,
                    round(
                        getValueForScene(
                            save.SceneEvents_n, "_NumberOfNodes"
                        ) - 1
                    )
                )
            else:
                g = Engine.engine
                b = randomInt(
                    0,
                    round(
                        getValueForScene(
                            save.SceneEvents_n, "_NumberOfNodes"
                        ) - 1
                    )
                )
                g.gameAttributes.DummyNumber = b
                if temp == 19:
                    e = Engine.engine
                    temp = save.OtherPlayers
                    b = temp[UserInfo_entry].ActorEvents_20._PlayerNode
                    e.gameAttributes.DummyNumber = b
        Engine.engine.gameAttributes.WeaponType = 27
        Engine.engine.gameAttributes.DummyNumber3 = 2 * r + 2
        e = Engine.engine
        e.gameAttributes.DummyNumber2 = randomInt(
            floor(save.NodeX[floor(save.DummyNumber)]),
            floor(
                save.NodeLength[floor(save.DummyNumber)] - 38
            )
        )
        r = getActorType(7)
        d = save.OtherPlayers
        d = d[UserInfo_entry].getXCenter() - 300
        g = save.OtherPlayers
        createRecycledActor(
            r,
            max(
                d,
                min(
                    g[UserInfo_entry].getXCenter() + 300,
                    save.DummyNumber2
                )
            ), NodeY_entry2 - 26, 1
        )
elif e == 302:
    AddBuffType(
        302,
        ceil(30 * (1 + Talent(1, 424 = SOME COMMANDMENTS) / 100))
    )
    Engine.engine.gameAttributes.DummyText = "Wolf"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 303:
    for index10 in range(len(save.MapMonstersList)): # walks save.MonsterAlive[1..len(save.MapMonstersList)]
        if save.MonsterAlive[index10 + 1] == 1
            and DistanceEqn(save.MapMonstersList[index10].getX(), save.MapMonstersList[index10].getY(), Player("actor")[0].getXCenter(), Player("actor")[0].getYCenter()) < Talent(1, 303 = STOP RIGHT THERE)
            and save.MapMonstersList[index10].ActorEvents_1._PetStatus == 0:
            save.dummyActor[0] = save.MapMonstersList[index10]
            Engine.engine.gameAttributes.WeaponType = 28
            createRecycledActor(
                getActorType(7),
                save.dummyActor[0].getXCenter() + -14,
                save.NodeY[floor(save.dummyActor[0].ActorEvents_1._MonsterNODE)] - 18, 1
            )
            AddStatusToMonster(
                "StatusNoMove",
                save.dummyActor[0],
                Talent(2, 303 = STOP RIGHT THERE)
            )
            save.dummyActor[0].setXVelocity(0)
            g = getLastCreatedActor()
            temp = save.OtherPlayers
            g.growTo(200 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection
              - 1) / 100, 2, 0.01, Easing.linear)
elif e == 310:
    Engine.engine.gameAttributes.MenuType2 = 32
elif e == 360:
    Engine.engine.gameAttributes.WeaponType = 10
    d = Engine.engine
    temp = save.OtherPlayers
    b = temp[UserInfo_entry].ActorEvents_20._PlayerDirection
    d.gameAttributes.DummyNumber5 = b
    g = getActorType(575)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 13
    temp = save.OtherPlayers
    b = u + -73 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
    temp = save.OtherPlayers
    createRecycledActor(
        g, b,
        temp[UserInfo_entry].getY() - -5, 1
    )
    g = getLastCreatedActor()
    temp = save.OtherPlayers
    g.growTo(300 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
      / 100, 3, 0.01, Easing.linear)
elif e == 316:
    Engine.engine.gameAttributes.WeaponType = 11
    d = Engine.engine
    temp = save.OtherPlayers
    b = temp[UserInfo_entry].ActorEvents_20._PlayerDirection
    d.gameAttributes.DummyNumber5 = b
    g = getActorType(575)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 13
    temp = save.OtherPlayers
    b = u + -61 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
    temp = save.OtherPlayers
    createRecycledActor(
        g, b,
        temp[UserInfo_entry].getY() - -5, 1
    )
    g = getLastCreatedActor()
    temp = save.OtherPlayers
    g.growTo(200 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1)
      / 100, 2, 0.01, Easing.linear)
elif e == 317:
    AddBuffType(317, 18)
    Engine.engine.gameAttributes.DummyText = "FireBomb"
    g = getActorType(114)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getXCenter()
    temp = save.OtherPlayers
    createRecycledActor(
        g, u,
        temp[UserInfo_entry].getYCenter(), 0
    )
elif e == 318:
    save.PixelHelperActor[8].ActorEvents_481._GenINFO[79] = 0
    Engine.engine.gameAttributes.WeaponType = 9
    Engine.engine.gameAttributes.DummyNumber2 = 358
    g = getActorType(575)
    u = save.NodeX
    temp = save.OtherPlayers
    b = u[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)] + 10
    temp = save.OtherPlayers
    u = max(b, temp[UserInfo_entry].getX() + 8)
    b = save.NodeY
    temp = save.OtherPlayers
    createRecycledActor(g, u, b[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)]
      - 45, 1)
    AddBuffType(318, 360)
elif e == 361:
    Engine.engine.gameAttributes.DummyText3 = "PetSummonSpawn"
    d = Engine.engine
    b = Talent(1, 361 = BOAR RUSH)
    d.gameAttributes.DummyNumber2 = b
    temp = save.OtherPlayers
    g = temp[UserInfo_entry].ActorEvents_20._PlayerNode
    temp = save.OtherPlayers
    o = UserInfo_entry
    CreateMonster(
        "Pet2", g,
        temp[o].getXCenter()
    )
    for r in range(2):
        if randomFloat() < Talent(2, 424 = SOME COMMANDMENTS) / 100 - r:
            temp = save.OtherPlayers
            g = temp[UserInfo_entry].ActorEvents_20._PlayerNode
            u = save.NodeX
            o = save.OtherPlayers
            b = u[floor(o[UserInfo_entry].ActorEvents_20._PlayerNode)] + 50
            N = save.NodeLength
            o = save.OtherPlayers
            u = max(b, N[floor(o[UserInfo_entry].ActorEvents_20._PlayerNode)] - 50)
            r = randomInt(-150, 150)
            temp = save.OtherPlayers
            CreateMonster(
                "Pet2", g,
                min(u, r + temp[UserInfo_entry].getXCenter())
            )
elif e == 362:
    Engine.engine.gameAttributes.DummyNumber = 0
    for index11 in range(len(save.MapMonstersList)): # walks save.MonsterAlive[1..len(save.MapMonstersList)]
        if save.DummyNumber < Talent(1, 362 = WHALE WALLOP) + 25 * TalentEnh(362 = WHALE WALLOP)
            and save.MonsterAlive[index11 + 1] == 1
            and save.MapMonstersList[index11].ActorEvents_1._PetStatus == 0
            and 420 + 500 * TalentEnh(362 = WHALE WALLOP) > DistanceEqn(save.MapMonstersList[index11].getX(), save.MapMonstersList[index11].getY(), Player("actor")[0].getXCenter(), Player("actor")[0].getYCenter())
            and not (save.CurrentMap == 216 and save.MapMonstersList[index11].getYCenter() > 950):
            save.dummyActor[0] = save.MapMonstersList[index11]
            Engine.engine.gameAttributes.WeaponType = 1
            d = Engine.engine
            d.gameAttributes.DummyNumber2 = save.MapMonstersList[index11].ActorEvents_1._MonsterNODE
            Engine.engine.gameAttributes.DummyText2 = "none"
            createRecycledActor(
                getActorType(575),
                save.MapMonstersList[index11].getXCenter()
                  - 40, NodeY_entry - randomInt(80, 125), 1
            )
            d = Engine.engine
            d.gameAttributes.DummyNumber = save.DummyNumber + 1
elif e == 363:
    Engine.engine.gameAttributes.DummyText3 = "PetSummonSpawn"
    Engine.engine.gameAttributes.DummyNumber2 = 2
    temp = save.OtherPlayers
    g = temp[UserInfo_entry].ActorEvents_20._PlayerNode
    temp = save.OtherPlayers
    o = UserInfo_entry
    CreateMonster(
        "Pet5", g,
        temp[o].getXCenter()
    )
    for r in range(2):
        if randomFloat() < Talent(2, 424 = SOME COMMANDMENTS) / 100 - r:
            temp = save.OtherPlayers
            g = temp[UserInfo_entry].ActorEvents_20._PlayerNode
            u = save.NodeX
            o = save.OtherPlayers
            b = u[floor(o[UserInfo_entry].ActorEvents_20._PlayerNode)] + 75
            N = save.NodeLength
            o = save.OtherPlayers
            u = max(b, N[floor(o[UserInfo_entry].ActorEvents_20._PlayerNode)] - 75)
            r = randomInt(-250, 250)
            temp = save.OtherPlayers
            CreateMonster(
                "Pet5", g,
                min(u, r + temp[UserInfo_entry].getXCenter())
            )
elif e == 370:
    AddBuffType(
        370, 60
        * Talent(1, 370 = ARENA SPIRIT)
    )
    Engine.engine.gameAttributes.DummyText = "Wolf"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 420:
    if not isTransitioning():
        Teleport(-99)
        if Windwalker("CompassTempest", 0, 0) == 1:
            AddBuffType(420, 2)
        else:
            save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[100] = 2
            AddBuffType(420, 999999999)
        Engine.engine.gameAttributes.DummyText = "Tempest"
        createRecycledActor(
            getActorType(209), 0, 0, 0
        )
        temp = cache.DNSM.TotStatMAP
        if cache.DNSM.TotStatMAP.Defence is set:
            d = cache.DNSM.TotStatMAP
            if cache.DNSM.TotStatMAP.Defence is set:
                deleted.Defence
elif e == 421:
    Engine.engine.gameAttributes.MenuType2 = 76
elif e == 423:
    if "SewerD" not in getCurrentSceneName()
        and "uAquaA6" not in getCurrentSceneName()
        and "Rift" not in getCurrentSceneName()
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
        if "Monster" == temp[str(CustomLists.MapAFKtarget[floor(save.CurrentMap)])].Type:
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[132] = 0
            Engine.engine.gameAttributes.WeaponType = 18
            Engine.engine.gameAttributes.DummyNumber2 = 285
            d = Engine.engine
            temp = save.OtherPlayers
            b = temp[UserInfo_entry].ActorEvents_20._PlayerNode
            d.gameAttributes.DummyNumber3 = b
            g = getActorType(575)
            u = save.NodeX
            temp = save.OtherPlayers
            b = u[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)] + 10
            temp = save.OtherPlayers
            u = max(b, temp[UserInfo_entry].getX() + 8)
            b = save.NodeY
            temp = save.OtherPlayers
            createRecycledActor(g, u, b[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)]
              - 47, 1)
            AddBuffType(423, 300)
elif e == 429:
    Engine.engine.gameAttributes.MenuType2 = 77
else:
    CastAttack2(e)
return "a"
```

**Uses:** `AddBuffType`, `AddStatusToMonster`, `CastAttack2`, `CookingR`, `CreateDmgPixel`, `CreateMonster`, `DistanceEqn`, `GetBuffBonuses`, `Hitscanning`, `Player`, `Refinery`, `SkillStats`, `Summoning`, `Talent`, `TalentEnh`, `Teleport`, `Windwalker`, `getAnimation`, `getX`, `getXCenter`, `getY`, `getYCenter`, `growTo`, `push`, `setAnimation`, `setCurrentFrame`, `setXVelocity`, `shout`, `toLowerCase`  
**Reads:** `CharacterClass`, `Cooking`, `CurrentMap`, `CustomLists`, `DNSM`, `DummyList`, `DummyNumber`, `DummyNumber2`, `DummyNumber3`, `DummyNumber4`, `DummyNumber5`, `KillsLeft2Advance`, `Lv0`, `MapMonstersList`, `MonsterAlive`, `MonsterDefinitionsGET`, `NONdummies`, `NodeLength`, `NodeX`, `NodeY`, `OtherPlayers`, `PixelHelperActor`, `Refinery`, `SceneEvents_n`, `UserInfo`, `WeaponType`, `dummyActor`  

**Follows on to:** [FishingSpeed](SkillStats.md#fishingspeed)

**Engine residue:** `engine-behavior`, `engine-namespace`, `uncounted-loop`
