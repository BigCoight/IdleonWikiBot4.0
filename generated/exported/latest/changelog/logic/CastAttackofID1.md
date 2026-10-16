# CastAttackofID1

1.22 → 1.23. *1 changed.*

### `CastAttackofID1`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
UserInfo_entry = str(save.UserInfo[0])
<s>NodeY_entry2 = save.NodeY[floor(save.DummyNumber)]</s>
<s>NodeY_entry = save.NodeY[floor(save.DummyNumber2)]</s>
if e == 315
    or e == 3150:
    <i>save.DummyNumber4</i> = 1
    if e == 315
        and Talent(1, 422 = SPIRIT BALLISTA) &gt; 0.1:
        <i>save.DummyNumber4</i> = 3
    for r in range(floor(save.DummyNumber4)):
        <i>save.DummyNumber2</i> = r
        if r == 0:
            <i>save.DummyNumber3</i> = 1
        else:
            if r == 2:
                temp = save.OtherPlayers
… 7 unchanged lines
                g = o[UserInfo_entry].ActorEvents_20._PlayerDirection == 1
            else:
                g = false
            <i>save.DummyNumber3</i> = if g then 0 else 2<s>d = Engine.engine</s>
        b = 20 * save.DummyNumber3 + 65
        g = randomInt(85, 95)
        o = save.OtherPlayers
        b += g + 180 * (1 - o[UserInfo_entry].ActorEvents_20._PlayerDirection)
        <i>save.DummyNumber</i> = b
        if save.DummyNumber4 == 1:
            d = Engine.engine
            b = 20 * save.DummyNumber3 + 65
            g = randomInt(65, 115)
            temp = save.OtherPlayers
            r = b + (g + 180 * (1 - temp[UserInfo_entry].ActorEvents_20._PlayerDirection))
            <i>save.DummyNumber</i> = r
        d = save.OtherPlayers
        b = UserInfo_entry
        if d[b].ActorEvents_20._PlayerDirection == 0:
            <i>save.DummyText</i> = &quot;Bow2&quot;
            b = getActorType(114)
            g = save.OtherPlayers
            N = g[UserInfo_entry].getX() + 37
… 5 unchanged lines
                r[UserInfo_entry].getY() - 15 + -20
                * (save.DummyNumber3 - 2), 0
            )
            <i>save.DummyText</i> = &quot;Arrow2&quot;
            r = getActorType(114)
            d = save.OtherPlayers
            d = d[UserInfo_entry].getX() + 37
… 6 unchanged lines
                * (save.DummyNumber3 - 2), 0
            )
        else:
            <i>save.DummyText</i> = &quot;Bow2&quot;
            r = getActorType(114)
            d = save.OtherPlayers
            d = d[UserInfo_entry].getX() + 37
… 5 unchanged lines
                b[UserInfo_entry].getY() - 15 + 20
                * save.DummyNumber3, 0
            )
            <i>save.DummyText</i> = &quot;Arrow2&quot;
            r = getActorType(114)
            d = save.OtherPlayers
            d = d[UserInfo_entry].getX() + 37
… 7 unchanged lines
            )
if e == 1500000
    and getMouseY() &lt; 473:
    <i>save.DummyText</i> = &quot;TracerParabolaPlayer&quot;
    g = getActorType(114)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getXCenter()
    temp = save.OtherPlayers
    createRecycledActor(
        g, u,
        temp[UserInfo_entry].getYCenter(), 0
    )
    <i>save.DummyText</i> = &quot;Basketball&quot;
    g = getActorType(114)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getXCenter()
    temp = save.OtherPlayers
    createRecycledActor(
        g, u,
        temp[UserInfo_entry].getYCenter(), 0
    )
if e == 15:
    <i>save.WeaponType</i> = 23
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 37
… 8 unchanged lines
    temp = save.OtherPlayers
    g.growTo(200 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1) / 100, 2, 0, Easing.linear)
if e == 16:
    <i>save.DummyText</i> = &quot;Pig&quot;
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
… 33 unchanged lines
        19, 60
        * Talent(2, 19 = GIMME GIMME)
    )
    <i>save.DummyText</i> = &quot;Bag&quot;
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
if e == 25:
    <i>save.DummyText</i> = &quot;Gift&quot;
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 30:
    if getMouseY() &lt; 473:
        <i>save.DummyText</i> = &quot;TracerParabolaPlayer&quot;
        g = getActorType(114)
        temp = save.OtherPlayers
        u = temp[UserInfo_entry].getXCenter()
        temp = save.OtherPlayers
        createRecycledActor(
            g, u,
            temp[UserInfo_entry].getYCenter(), 0
        )
        <i>save.DummyText</i> = &quot;CoinToss&quot;
        g = getActorType(114)
        temp = save.OtherPlayers
        u = temp[UserInfo_entry].getXCenter()
        temp = save.OtherPlayers
        createRecycledActor(
            g, u,
            temp[UserInfo_entry].getYCenter(), 0
        )
elif e == 32:
    <i>save.DummyText</i> = &quot;Print&quot;
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
… 4 unchanged lines
        45,
        round(1 + Talent(1, 45 = VOID TRIAL RERUN))
    )
    <i>save.KillsLeft2Advance</i> = []<s>d = Engine.engine</s>
    <s>Engine.engine.gameAttributes.KillsLeft2Advance = b</s>
    temp = CustomLists
    temp.MapDetails = CustomLists.MapDetails()
    for index in range(len(CustomLists.MapDetails)):
        <i>save.DummyNumber3</i> = index
        <i>save.DummyList</i> = []
        for index2 in range(len(CustomLists.MapDetails[floor(save.DummyNumber3)][0])):
            save.DummyList.push(CustomLists.MapDetails[floor(save.DummyNumber3)][0][index2])
        save.KillsLeft2Advance.push(save.DummyList)
    if save.Lv0[13] &gt; 1:
        save.KillsLeft2Advance[150][0] = 0
    <i>save.DummyList</i> = []<s>d = Engine.engine</s>
    <s>Engine.engine.gameAttributes.DummyList = b</s>
    save.NONdummies[54] = []
    save.NONdummies[55] = 0
    Teleport(1)
elif e == 46:
    if GetBuffBonuses(45, 1) &gt; 0:
        AddBuffType(46, 20)
    <i>save.DummyText</i> = &quot;Vman&quot;
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
    <i>save.DummyNumber3</i> = 0
    for index3 in range(len(save.MapMonstersList)):
        temp = save.OtherPlayers
        g = temp[UserInfo_entry].getXCenter()
        o = save.OtherPlayers
        if Hitscanning(index3, g, o[UserInfo_entry].getYCenter(), Talent(1, 46 = VOID RADIUS)) == 1
            and save.DummyNumber3 &lt; 100:
            <s>d = Engine.engine</s>
            <s>d.gameAttributes.DummyNumber3 =</s>save.DummyNumber3 +<s>1</s>
            <s>Engine.engine.gameAttributes.DummyNumber5</s>= 1
            <b>save.DummyNumber5 = 1</b>
            g = []
            d = Engine.engine
            <i>save.DummyList</i> = g
            if Talent(1, 18 = TWO PUNCH MAN) &gt; 0:
                <i>save.DummyNumber5</i> = 2
                if Talent(1, 33 = TRIPLE JAB) &gt; 0:
                    <i>save.DummyNumber5</i> = 3
                    if Talent(1, 48 = QUAD JAB) &gt; 0:
                        <i>save.DummyNumber5</i> = 4
            g = Engine.engine
            <i>save.DummyText2</i> = str(CreateDmgPixel(save.DummyNumber5, save.MapMonstersList[index3], save.DummyList))
if e == 90:
    <i>save.WeaponType</i> = 10
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 37
… 8 unchanged lines
    temp = save.OtherPlayers
    g.growTo(-200 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1) / 100, 2, 0.01, Easing.linear)
elif e == 91:
    <i>save.WeaponType</i> = 13
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 32
… 7 unchanged lines
        94, 60
        * Talent(2, 94 = FIRMLY GRASP IT)
    )
    <i>save.DummyText</i> = &quot;Dmg&quot;
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 100:
    temp = save.OtherPlayers
    if &quot;5&quot; == temp[UserInfo_entry].getAnimation():
        temp = save.OtherPlayers
        if null != temp[UserInfo_entry].ActorEvents_20._TargetEnemy:
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[51] = 2
            <i>save.WeaponType</i> = 17
            g = getActorType(7)
            temp = save.OtherPlayers
            u = temp[UserInfo_entry].ActorEvents_20._TargetEnemy.getX() + -3
            temp = save.OtherPlayers
            createRecycledActor(
                g, u,
                temp[UserInfo_entry].ActorEvents_20._TargetEnemy.getY() - 20, 1
            )
elif e == 105:
    <i>save.WeaponType</i> = 7
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 37
… 16 unchanged lines
    i = 0
    while i &lt; floor(min(3, round(1 + 3 * Talent(1, 197 = SENTINEL AXES)))):
        i += 1
        <i>save.WeaponType</i> = 100<s>d = Engine.engine</s>
        temp = save.OtherPlayers
        b = 2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1
        <i>save.DummyNumber3</i> = b
        g = getActorType(7)
        o = save.OtherPlayers
        u = o[UserInfo_entry].getX() + 30
… 9 unchanged lines
        107,
        Talent(2, 107 = MOCKING SHOUT)
    )
    <i>save.DummyText</i> = &quot;Shout&quot;
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 108:
    AddBuffType(108, 120)
    <i>save.DummyText</i> = &quot;Heart&quot;
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 115:
    temp = save.OtherPlayers
    if &quot;7&quot; == temp[UserInfo_entry].getAnimation()
        and randomFloat() &lt; Talent(1, 115 = WORMING UNDERCOVER) / 100:
        <i>save.ActionTimer</i> = -1 * SkillStats(&quot;FishingSpeed&quot;) + 0.5
    <i>save.DummyText</i> = &quot;Worm&quot;
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 135:
    if GetBuffBonuses(135, 1) &lt;= 0.5:
        <i>save.DummyText</i> = &quot;Fire&quot;
        createRecycledActor(
            getActorType(209), 0, 0, 0
        )
    AddBuffType(
        135,
        Talent(1, 135 = FIRED UP)
    )
elif e == 136:
    if GetBuffBonuses(135, 1) &gt; 0:
        <i>save.WeaponType</i> = 3
        g = getActorType(575)
        temp = save.OtherPlayers
        u = temp[UserInfo_entry].getX() + 15
        temp = save.OtherPlayers
        createRecycledActor(
            g, u,
            temp[UserInfo_entry].getY() - -5, 1
        )
        <i>save.DummyNumber</i> = 0
        for index4 in range(len(save.MapMonstersList)): # walks save.MonsterAlive[1..len(save.MapMonstersList)]
            if save.DummyNumber &lt; 15
                and save.MonsterAlive[index4 + 1] == 1
                and save.MapMonstersList[index4].ActorEvents_1._PetStatus == 0
                and 400 * (1 + Talent(2, 199 = DETONATION) / 100) &gt; DistanceEqn(save.MapMonstersList[index4].getX(), save.MapMonstersList[index4].getY(), Player(&quot;actor&quot;)[0].getXCenter(), Player(&quot;actor&quot;)[0].getYCenter())
                and not (save.CurrentMap == 216 and save.MapMonstersList[index4].getYCenter() &gt; 950):
                save.dummyActor[0] = save.MapMonstersList[index4]
                <i>save.DummyList</i> = []
                save.DummyList.push(
                    Talent(1, 136 = COMBUSTION) / 500
                )
                d = Engine.engine
                <i>save.DummyText</i> = str(CreateDmgPixel(randomInt(4, 6), save.MapMonstersList[index4], save.DummyList))
                g = Engine.engine
                <s>g.gameAttributes.DummyNumber =</s>save.DummyNumber +<b>=</b> 1
                <i>save.WeaponType</i> = 11
                createRecycledActor(
                    getActorType(7),
                    save.MapMonstersList[index4].getXCenter(),
                    save.MapMonstersList[index4].getYCenter(), 1
                )
                getLastCreatedActor().setCurrentFrame(11)
elif e == 137:
    <i>save.WeaponType</i> = 2
    g = getActorType(575)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 8
… 16 unchanged lines
    save.PixelHelperActor[21].ActorEvents_510._GenINFO[62] = -1
    save.PixelHelperActor[21].ActorEvents_510._GenINFO[63] = -1
    save.PixelHelperActor[21].ActorEvents_510._GenINFO[68] = -1
    <i>save.DummyText</i> = &quot;Tongue&quot;
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 120:
    <i>save.WeaponType</i> = 24
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 37
… 8 unchanged lines
    temp = save.OtherPlayers
    g.growTo(200 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1) / 100, 2, 0.01, Easing.linear)
elif e == 121:
    <i>save.WeaponType</i> = 102
    <i>save.DummyNumber5</i> = 0<s>d = Engine.engine</s>
    temp = save.OtherPlayers
    b = 2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1
    <i>save.DummyNumber3</i> = b
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 10
… 6 unchanged lines
    )
elif e == 122:
    AddBuffType(122, 10)
    <i>save.DummyText</i> = &quot;Wall&quot;
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 124:
    AddBuffType(124, 240)
elif e == 130:
    for index6 in range(round(min(2, 1 + floor(save.Refinery[0][0] / 3)))):
        save.Refinery[0][index6 + 1] += Talent(1, 130 = REFINERY THROTTLE)
            * Refinery(&quot;CycleInitialTime&quot;, index6)
    <i>save.DummyText</i> = &quot;Ref&quot;
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 165:
    <i>save.WeaponType</i> = 7
    g = getActorType(575)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 8
… 5 unchanged lines
elif e == 168:
    if &quot;BOSS&quot; not in getCurrentSceneName():
        save.PixelHelperActor[8].ActorEvents_481._GenINFO[77] = 0
        <i>save.DummyNumber2</i> = Talent(1, 168 = ORB OF REMEMBRANCE) + Talent(1, 228 = ORB OF VERISIMILITUDE)<s>d = Engine.engine</s>
        temp = save.OtherPlayers
        b = temp[UserInfo_entry].ActorEvents_20._PlayerNode
        <i>save.DummyNumber3</i> = b
        if Talent(1, 228 = ORB OF VERISIMILITUDE) &gt; 0:
            <i>save.WeaponType</i> = 21
            g = getActorType(575)
            temp = save.OtherPlayers
            u = temp[UserInfo_entry].getX() + 8
            b = save.NodeY
            temp = save.OtherPlayers
            createRecycledActor(g, u, b[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)] - 53, 1)
        else:
            <i>save.WeaponType</i> = 8
            g = getActorType(575)
            temp = save.OtherPlayers
            u = temp[UserInfo_entry].getX() + 8
… 13 unchanged lines
    else:
        save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[100] = 2
        AddBuffType(195, 999999999)
        <i>save.DummyText</i> = &quot;Wraith&quot;
        createRecycledActor(
            getActorType(209), 0, 0, 0
        )
    temp = cache.DNSM.TotStatMAP
    if cache.DNSM.TotStatMAP.Defence is set:
        d = cache.DNSM.TotStatMAP
        if cache.DNSM.TotStatMAP.Defence is set:
            deleted.Defence
elif e == 196:
    <i>save.MenuType2</i> = 71
elif e == 198:
    if &quot;SewerD&quot; not in getCurrentSceneName()
        and &quot;uAquaA6&quot; not in getCurrentSceneName()
… 6 unchanged lines
        and &quot;Dungeon&quot; not in getCurrentSceneName()
        and &quot;ySnowD3&quot; not in getCurrentSceneName()
        and save.NONdummies[46] == 0
        and save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] == -1<i>:</i>
        temp = save.MonsterDefinitionsGET
        <i>if &quot;Monster&quot; == temp[</i>str(CustomLists.MapAFKtarget[floor(save.CurrentMap)])<s>, &quot;Monster&quot; == temp[o</s>].Type<s>)</s>:
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[125] = 0
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[126] = -1
            <i>save.WeaponType</i> = 16
            <i>save.DummyNumber2</i> = 285<s>d = Engine.engine</s>
            temp = save.OtherPlayers
            b = temp[UserInfo_entry].ActorEvents_20._PlayerNode
            <i>save.DummyNumber3</i> = b
            g = getActorType(575)
            u = save.NodeX
            temp = save.OtherPlayers
… 7 unchanged lines
            i = 0
            while i &lt; randomInt(16, 25):
                i += 1
                <i>save.WeaponType</i> = 17
                <i>save.DummyNumber2</i> = 285
                d = Engine.engine
                b = getValueForScene(
                    save.SceneEvents_n, &quot;_NumberOfNodes&quot;
                ) - 1
                temp = save.OtherPlayers
                g = min(b, max(0, temp[UserInfo_entry].ActorEvents_20._PlayerNode + randomInt(-2, 2)))
                <i>save.DummyNumber3</i> = g
                createRecycledActor(
                    getActorType(575),
                    randomInt(
… 7 unchanged lines
elif e == 225:
    Teleport(43)
elif e == 226:
    <i>save.MenuType2</i> = 106
elif e == 227:
    <i>save.WeaponType</i> = 20<s>d = Engine.engine</s>
    temp = save.OtherPlayers
    b = temp[UserInfo_entry].ActorEvents_20._PlayerNode
    <i>save.DummyNumber3</i> = b
    g = getActorType(575)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 8
    b = save.NodeY
    temp = save.OtherPlayers
    createRecycledActor(g, u, b[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)] - 70, 1)
elif e == 234:
    <i>save.MenuType2</i> = 107
elif e == 270:
    <i>save.WeaponType</i> = 14<s>d = Engine.engine</s>
    temp = save.OtherPlayers
    b = 2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1
    <i>save.DummyNumber</i> = b
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX()
… 8 unchanged lines
    temp = save.OtherPlayers
    g.growTo(150 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1) / 100, 1.5, 0.01, Easing.linear)
    if Summoning(&quot;VaultUpgBonus&quot;, 8, 0) == 1:
        <i>save.WeaponType</i> = 14<s>d = Engine.engine</s>
        temp = save.OtherPlayers
        b = 2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1
        <i>save.DummyNumber</i> = b
        g = getActorType(7)
        temp = save.OtherPlayers
        u = temp[UserInfo_entry].getX()
… 8 unchanged lines
        temp = save.OtherPlayers
        g.growTo(150 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1) / 100, 1.5, 0.01, Easing.linear)
elif e == 271:
    <i>save.WeaponType</i> = 18<s>d = Engine.engine</s>
    temp = save.OtherPlayers
    b = 2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1
    <i>save.DummyNumber</i> = b
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 35
… 12 unchanged lines
        273, 60
        * Talent(2, 273 = STRAFE)
    )
    <i>save.DummyText</i> = &quot;Spd&quot;
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 285:
    temp = cache.DNSM
    temp.Cast285 = Talent(1, 285 = HOMING ARROWS)
    for index7 in range(floor(cache.DNSM.Cast285)):
        <i>save.WeaponType</i> = 101
        <i>save.dummyDamageDealt</i> = index7
        g = getActorType(7)
        temp = save.OtherPlayers
        u = temp[UserInfo_entry].getXCenter() + -36
… 4 unchanged lines
        )
elif e == 286:
    temp = save.OtherPlayers
    <s>o = UserInfo_entry</s>if null != temp[<i>UserInfo_entry</i>].ActorEvents_20._TargetEnemy<i>:</i>
        g = save.dummyActor
        <s>,</s>temp = save.OtherPlayers
        <s>, o = UserInfo_entry,</s>g[0] = temp[<i>UserInfo_entry</i>].ActorEvents_20._TargetEnemy
        <s>,</s>temp = save.OtherPlayers
        <i>if</i> temp[<i>UserInfo_entry</i>].ActorEvents_20._PlayerNode == save.dummyActor[0].ActorEvents_1._MonsterNODE<s>)</s>:
            save.dummyActor[1] = save.dummyActor[0]
            <i>save.WeaponType</i> = 8
            createRecycledActor(
                getActorType(7), save.dummyActor[0].getX()
                + save.dummyActor[0].ActorEvents_1._Monster0ffsetX, save.dummyActor[0].getY()
… 6 unchanged lines
                    and save.MonsterAlive[index8 + 1] == 1
                    and DistanceEqn(save.MapMonstersList[index8].getX(), save.MapMonstersList[index8].getY(), save.dummyActor[1].getX(), save.dummyActor[1].getY()) &lt; 50:
                    save.dummyActor[0] = save.MapMonstersList[index8]
                    <i>save.WeaponType</i> = 8
                    createRecycledActor(
                        getActorType(7), save.dummyActor[0].getX()
                        + save.dummyActor[0].ActorEvents_1._Monster0ffsetX, save.dummyActor[0].getY()
… 6 unchanged lines
        288, 120 + 60
        * Talent(2, 288 = EXTENDO RANGEO) / 7
    )
    <i>save.DummyText</i> = &quot;Range&quot;
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 300:
    <i>save.WeaponType</i> = 26<s>d = Engine.engine</s>
    temp = save.OtherPlayers
    b = temp[UserInfo_entry].ActorEvents_20._PlayerNode
    <i>save.DummyNumber3</i> = b
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 37
… 8 unchanged lines
    temp = save.OtherPlayers
    g.growTo(200 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1) / 100, 2, 0.01, Easing.linear)
elif e == 301:
    <i>save.WeaponType</i> = 27
    <i>save.DummyNumber3</i> = 0
    g = getActorType(7)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getXCenter() + -9
    b = save.NodeY
    temp = save.OtherPlayers
    o = UserInfo_entry
    createRecycledActor(g, u, b[floor(temp[o].ActorEvents_20._PlayerNode)] - 26, 1)
    for r in range(round(Talent(1, 301 = BEAR TRAP) - 1)):
        <s>d = Engine.engine</s>
        b = randomInt(
            0,
            round(
                getValueForScene(
                    save.SceneEvents_n, &quot;_NumberOfNodes&quot;
                ) - 1
            )
        )
        <i>save.DummyNumber</i> = b<s>d = Engine.engine</s>
        temp = save.OtherPlayers
        o = UserInfo_entry
        g = temp[o].ActorEvents_20._PlayerNode
        <i>save.DummyNumber2</i> = g
        for temp in range(20):
            u = save.NodeLength[floor(save.DummyNumber)]
            b = <i>save.NodeY[floor(save.DummyNumber)]</i>
            o = save.OtherPlayers
            if DistanceEqn(u, b, o[UserInfo_entry].getXCenter(), <i>save.NodeY[floor(save.DummyNumber2)]</i>) &lt; 275:
                g = true
            else:
                N = save.NodeX[floor(save.DummyNumber)]
                u = <i>save.NodeY[floor(save.DummyNumber)]</i>
                o = save.OtherPlayers
                g = DistanceEqn(
                    N, u,
                    o[UserInfo_entry].getXCenter(),
                    <i>save.NodeY[floor(save.DummyNumber2)]</i>
                ) &lt; 275
            if g
                or save.DummyNumber == save.DummyNumber2:
                <i>save.WeaponType</i> = 0
                for index9 in range(len(save.MapMonstersList)):
                    if save.DummyNumber == save.MapMonstersList[index9].ActorEvents_1._MonsterNODE:
                        <i>save.WeaponType</i> = 1
                        break
                if save.WeaponType == 1:
                    break
                e = Engine.engine
                <i>save.DummyNumber</i> = randomInt(
                    0,
                    round(
                        getValueForScene(
… 11 unchanged lines
                        ) - 1
                    )
                )
                <i>save.DummyNumber</i> = b
                if temp == 19:
                    e = Engine.engine
                    temp = save.OtherPlayers
                    b = temp[UserInfo_entry].ActorEvents_20._PlayerNode
                    <i>save.DummyNumber</i> = b
        <i>save.WeaponType</i> = 27
        <i>save.DummyNumber3</i> = 2 * r + 2
        e = Engine.engine
        <i>save.DummyNumber2</i> = randomInt(
            floor(save.NodeX[floor(save.DummyNumber)]),
            floor(
                save.NodeLength[floor(save.DummyNumber)] - 38
… 12 unchanged lines
                    save.DummyNumber2
                )
            ),
            <i>save.NodeY[floor(save.DummyNumber)]</i> - 26, 1
        )
elif e == 302:
    AddBuffType(
        302,
        ceil(30 * (1 + Talent(1, 424 = SOME COMMANDMENTS) / 100))
    )
    <i>save.DummyText</i> = &quot;Wolf&quot;
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
elif e == 303:
    for index10 in range(len(save.MapMonstersList)): # walks save.MonsterAlive[1..len(save.MapMonstersList)]
        if save.MonsterAlive[index10 + 1] == 1
            and DistanceEqn(save.MapMonstersList[index10].getX(), save.MapMonstersList[index10].getY(), Player(&quot;actor&quot;)[0].getXCenter(), Player(&quot;actor&quot;)[0].getYCenter()) &lt; Talent(1, 303 = STOP RIGHT THERE)
            and save.MapMonstersList[index10].ActorEvents_1._PetStatus == 0:
            save.dummyActor[0] = save.MapMonstersList[index10]
            <i>save.WeaponType</i> = 28
            createRecycledActor(
                getActorType(7),
                save.dummyActor[0].getXCenter() + -14,
… 9 unchanged lines
            temp = save.OtherPlayers
            g.growTo(200 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1) / 100, 2, 0.01, Easing.linear)
elif e == 310:
    <i>save.MenuType2</i> = 32
elif e == 360:
    <i>save.WeaponType</i> = 10<s>d = Engine.engine</s>
    temp = save.OtherPlayers
    b = temp[UserInfo_entry].ActorEvents_20._PlayerDirection
    <i>save.DummyNumber5</i> = b
    g = getActorType(575)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 13
… 8 unchanged lines
    temp = save.OtherPlayers
    g.growTo(300 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1) / 100, 3, 0.01, Easing.linear)
elif e == 316:
    <i>save.WeaponType</i> = 11<s>d = Engine.engine</s>
    temp = save.OtherPlayers
    b = temp[UserInfo_entry].ActorEvents_20._PlayerDirection
    <i>save.DummyNumber5</i> = b
    g = getActorType(575)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getX() + 13
… 9 unchanged lines
    g.growTo(200 * (2 * temp[UserInfo_entry].ActorEvents_20._PlayerDirection - 1) / 100, 2, 0.01, Easing.linear)
elif e == 317:
    AddBuffType(317, 18)
    <i>save.DummyText</i> = &quot;FireBomb&quot;
    g = getActorType(114)
    temp = save.OtherPlayers
    u = temp[UserInfo_entry].getXCenter()
… 4 unchanged lines
    )
elif e == 318:
    save.PixelHelperActor[8].ActorEvents_481._GenINFO[79] = 0
    <i>save.WeaponType</i> = 9
    <i>save.DummyNumber2</i> = 358
    g = getActorType(575)
    u = save.NodeX
    temp = save.OtherPlayers
… 5 unchanged lines
    createRecycledActor(g, u, b[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)] - 45, 1)
    AddBuffType(318, 360)
elif e == 361:
    <i>save.DummyText3</i> = &quot;PetSummonSpawn&quot;<s>d = Engine.engine</s>
    b = Talent(1, 361 = BOAR RUSH)
    <i>save.DummyNumber2</i> = b
    temp = save.OtherPlayers
    g = temp[UserInfo_entry].ActorEvents_20._PlayerNode
    temp = save.OtherPlayers
… 19 unchanged lines
                min(u, r + temp[UserInfo_entry].getXCenter())
            )
elif e == 362:
    <i>save.DummyNumber</i> = 0
    for index11 in range(len(save.MapMonstersList)): # walks save.MonsterAlive[1..len(save.MapMonstersList)]
        if save.DummyNumber &lt; Talent(1, 362 = WHALE WALLOP) + 25 * TalentEnh(362 = WHALE WALLOP)
            and save.MonsterAlive[index11 + 1] == 1
            and save.MapMonstersList[index11].ActorEvents_1._PetStatus == 0
            and 420 + 500 * TalentEnh(362 = WHALE WALLOP) &gt; DistanceEqn(save.MapMonstersList[index11].getX(), save.MapMonstersList[index11].getY(), Player(&quot;actor&quot;)[0].getXCenter(), Player(&quot;actor&quot;)[0].getYCenter())
            and not (save.CurrentMap == 216 and save.MapMonstersList[index11].getYCenter() &gt; 950):
            save.dummyActor[0] = save.MapMonstersList[index11]
            <i>save.WeaponType</i> = 1
            <i>save.DummyNumber2</i> = save.MapMonstersList[index11].ActorEvents_1._MonsterNODE
            <i>save.DummyText2</i> = &quot;none&quot;
            createRecycledActor(
                getActorType(575),
                save.MapMonstersList[index11].getXCenter() - 40,
                <i>save.NodeY[floor(save.DummyNumber2)]</i> - randomInt(80, 125), 1
            )
            d = Engine.engine
            <s>d.gameAttributes.DummyNumber =</s>save.DummyNumber +<b>=</b> 1
elif e == 363:
    <i>save.DummyText3</i> = &quot;PetSummonSpawn&quot;
    <i>save.DummyNumber2</i> = 2
    temp = save.OtherPlayers
    g = temp[UserInfo_entry].ActorEvents_20._PlayerNode
    temp = save.OtherPlayers
… 23 unchanged lines
        370, 60
        * Talent(1, 370 = ARENA SPIRIT)
    )
    <i>save.DummyText</i> = &quot;Wolf&quot;
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
… 5 unchanged lines
        else:
            save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[100] = 2
            AddBuffType(420, 999999999)
        <i>save.DummyText</i> = &quot;Tempest&quot;
        createRecycledActor(
            getActorType(209), 0, 0, 0
        )
        temp = cache.DNSM.TotStatMAP
        if cache.DNSM.TotStatMAP.Defence is set:
            d = cache.DNSM.TotStatMAP
            if cache.DNSM.TotStatMAP.Defence is set:
                deleted.Defence
elif e == 421:
    <i>save.MenuType2</i> = 76
elif e == 423:
    if &quot;SewerD&quot; not in getCurrentSceneName()
        and &quot;uAquaA6&quot; not in getCurrentSceneName()
… 11 unchanged lines
        temp = save.MonsterDefinitionsGET
        if &quot;Monster&quot; == temp[str(CustomLists.MapAFKtarget[floor(save.CurrentMap)])].Type:
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[132] = 0
            <i>save.WeaponType</i> = 18
            <i>save.DummyNumber2</i> = 285<s>d = Engine.engine</s>
            temp = save.OtherPlayers
            b = temp[UserInfo_entry].ActorEvents_20._PlayerNode
            <i>save.DummyNumber3</i> = b
            g = getActorType(575)
            u = save.NodeX
            temp = save.OtherPlayers
… 5 unchanged lines
            createRecycledActor(g, u, b[floor(temp[UserInfo_entry].ActorEvents_20._PlayerNode)] - 47, 1)
            AddBuffType(423, 300)
elif e == 429:
    <i>save.MenuType2</i> = 77
else:
    CastAttack2(e)
return &quot;a&quot;
</pre>

</details>
