# DealDmgToPlayer

1.22 → 1.23. *1 changed.*

### `DealDmgToPlayer`

- **Retuned** `Engine.engine.gameAttributes.dummyCritDmgMulti  ->  save.dummyCritDmgMulti, in 2 places`
- **Retuned** `Engine.engine.gameAttributes.dummyDamageDealt  ->  save.dummyDamageDealt, in 5 places`
- **Removed** `t = Engine.engine t.gameAttributes.PlayerHP =`
- **Added** `=`
- **Removed** `Engine.engine t.gameAttributes.TakeDmgTimer =`
- **Added** `save.TakeDmgTimer = i`
- **Retuned** `Engine.engine.gameAttributes.PlayerHP  ->  save.PlayerHP, in 3 places`
- **Added** `i = [] t = cache.DNSM`
- **Added** `i, in 2 places`
- **Retuned** `Engine.engine.gameAttributes.DummyText  ->  save.DummyText, in 2 places`
- **Retuned** `t = Engine.engine t.gameAttributes.DummyText  ->  save.DummyText, in 2 places`
- **Removed** `Engine.engine i =`
- **Retuned** `t.gameAttributes.TakeDmgTimer  ->  save.TakeDmgTimer`
- **Retuned** `t = Engine.engine t.gameAttributes.PlayerMP  ->  save.PlayerMP`
- **Removed** `t = Engine.engine, in 3 places`
- **Retuned** `t.gameAttributes.PlayerHP  ->  save.PlayerHP, in 3 places`
- **Retuned** `t = Engine.engine t.gameAttributes.dummyDamageDealt  ->  save.dummyDamageDealt, in 5 places`

<details><summary>the whole rule</summary>

<pre>
… 5 unchanged lines
        cache.DNSM.HurtPlayerDN = 1
    if Dungon() != -1:
        if e &gt; 0:
            <i>save.dummyCritDmgMulti</i> = -1
            <i>save.dummyDamageDealt</i> = e
            if DungeonCalc(&quot;TraitBonus&quot;, 24) == 1:
                <i>save.dummyDamageDealt</i> = 1
            t = cache.DNSM
            t.blockStackVAL = cache.DNSM.blockStackVAL + 1
            if TotalStats(&quot;Defence&quot;) &gt; 100 * randomFloat():
                if save.PixelHelperActor[9].ActorEvents_498._GenINFO[96] == 11:
                    DungAction(&quot;Dungeon3&quot;, 1, 11)
                <i>save.dummyDamageDealt</i> = 0
                if getValueForScene(save.SceneEvents_n, &quot;_RoomID&quot;) == 30:
                    save.PixelHelperActor[9].ActorEvents_498._GenINFO[54] = 10000
            else:
… 8 unchanged lines
                        save.PixelHelperActor[9].ActorEvents_498._GenINFO[54] = 0
                    elif getValueForScene(save.SceneEvents_n, &quot;_RoomID&quot;) == 12:
                        save.PixelHelperActor[9].ActorEvents_498._GenINFO[1] = 0
            <s>t = Engine.engine</s>
            <s>t.gameAttributes.PlayerHP =</s>save.PlayerHP -<b>=</b> save.dummyDamageDealt
            e = getActorType(10)
            t = save.OtherPlayers
            s = t[str(save.UserInfo[0])].getXCenter()
            t = save.OtherPlayers
            createRecycledActor(
                e, s,
                t[str(save.UserInfo[0])].getY() + -5, 0
            )
            <i>i</i> = ActionWaitTime(&quot;Invuln&quot;)
            <b>save.TakeDmgTimer = i</b>
            if save.PlayerHP &lt; 0:
                <i>save.PlayerHP</i> = 0
            if &quot;DmgOwieOwieOffOuch4530983&quot; == save.DummyText:
                if save.dummyDamageDealt == 0:
                    cache.DNSM.blokcritretDUNG = 1
                else:
                    cache.DNSM.blokcritretDUNG = -5
                <i>i</i> = []
                <b>t = cache.DNSM</b>
                <b>cache.DNSM.BlCrDungDL = i</b>
                cache.DNSM.BlCrDungDL.push(
                    cache.DNSM.DungeonStats.retaliate / 100
                )
                <i>save.DummyText</i> = &quot;nonn&quot;
                <i>save.DummyText</i> = str(CreateDmgPixel(1, save.DummyList[0], cache.DNSM.BlCrDungDL))
                cache.DNSM.blokcritretDUNG = 0
    elif MonsterDamage(e * cache.DNSM.HurtPlayerDN) &gt; 0:
        save.PixelHelperActor[2].ActorEvents_167._GeneralInfo[17] = 1
        if not (save.Tasks[1][1][6] != 6
            and save.Tasks[1][2][6] != 6):
            save.PixelHelperActor[2].ActorEvents_167._GeneralInfo[22] = 1
        <s>t = Engine.engine</s>
        i = ActionWaitTime(&quot;Invuln&quot;)
        <i>save.TakeDmgTimer</i> = i
        if GetBuffBonuses(469, 1) != 0:
            t = cache.DNSM
            t.HurtPlayerDN2 = MonsterDamage(e * cache.DNSM.HurtPlayerDN) - min(MonsterDamage(e * cache.DNSM.HurtPlayerDN) * (GetBuffBonuses(469, 1) / 100), save.PlayerMP)
            <i>save.PlayerMP</i> = max(
                save.PlayerMP
                - MonsterDamage(
                    e
                    * cache.DNSM.HurtPlayerDN
                )
                * (GetBuffBonuses(469, 1) / 100), 0
            )
            <s>t = Engine.engine</s>
            i = save.PlayerHP - cache.DNSM.HurtPlayerDN2
        else:
            <s>t = Engine.engine</s>
            i = save.PlayerHP - MonsterDamage(
                e
                * cache.DNSM.HurtPlayerDN
            )
        <i>save.PlayerHP</i> = i
        <i>save.dummyCritDmgMulti</i> = -1
        <i>save.dummyDamageDealt</i> = MonsterDamage(
            e
            * cache.DNSM.HurtPlayerDN
        )
        if save.dummyDamageDealt &gt; 9999999:
            <i>save.dummyDamageDealt</i> = 9999999
        e = getActorType(10)
        t = save.OtherPlayers
        s = t[str(save.UserInfo[0])].getXCenter()
        t = save.OtherPlayers
        createRecycledActor(
            e, s,
            t[str(save.UserInfo[0])].getY() + -5, 0
        )
        if save.PlayerHP &lt; 0:
            <i>save.PlayerHP</i> = 0
return &quot;done&quot;
</pre>

</details>
